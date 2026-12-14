#!/usr/bin/env python3
"""Exercise the model picker, stored defaults and actual Goose HTTP requests."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

from embedded_provider_fixture import ProviderFixture, ProcessGuard

DIRECT = 'gpt-6.3-astra'
MANTLE = 'openai.' + DIRECT
US = 'us.' + MANTLE
GLOBAL = 'global.' + MANTLE
EFFORTS = ['low', 'medium', 'high', 'xhigh', 'max']


class AstraFixture(ProviderFixture):
    def respond(self, handler, body):
        if handler.path != '/openai/v1/responses':
            return super().respond(handler, body)
        self.requests.append(dict(path=handler.path, body=body, summary=False))
        self.json_response(handler, dict(
            id='resp_fixture', object='response', created_at=0, status='completed', model=body['model'],
            output=[dict(id='msg_fixture', type='message', role='assistant', status='completed',
                         content=[dict(type='output_text', text='Astra fixture reply', annotations=[])])],
            usage=dict(input_tokens=2, output_tokens=3, total_tokens=5)))


def control(*args):
    return {'settings': ['goose-setup', *args]}


def choose(key, value):
    return [control('choose', key, value), {'wait_goose': 15000}]


def new():
    return [{'new_thread': str(out/'project')}, {'wait_idle': 30000}, {'wait_goose': 15000}]


def dump(name):
    return [{'wait_goose': 15000}, control('dump', str(out/(name+'.json'))), {'wait': 200}]


def send(text):
    return [{'send': text}, {'wait_idle': 30000}, {'wait': 400}]


def option(name, key):
    state = json.loads((out/(name+'.json')).read_text(encoding='utf-8'))
    assert not state['sessionError'] and not state['sessionChanging'], state
    return next(o for o in state['sessionOptions'] if o['id'] == key)


assert os.name == 'nt'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('binary', type=Path)
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
binary, out = args.binary.resolve(), args.output.resolve()
out.mkdir(parents=True, exist_ok=False)
fixture = AstraFixture()
try:
    env = fixture.environment(out)
    env.update(GOOSE_MODEL=US, FASTROCK_WEBHOOK_BIND='127.0.0.1:0', FASTROCK_ASTRA_KEY='fixture',
               HTTP_PROXY=fixture.endpoint, HTTPS_PROXY=fixture.endpoint)
    custom = out/'goose/config/custom_providers'
    custom.mkdir()
    # A named OpenAI engine sends the exact direct and Bedrock IDs to loopback.
    # A second profile only exercises AWS endpoint recognition, with no requests.
    for name, url in [('custom_astra', fixture.endpoint),
                      ('custom_runtime', 'https://bedrock-runtime.us-east-1.amazonaws.com/openai/v1')]:
        profile = dict(name=name, display_name=name, engine='openai', base_url=url,
                       base_path='openai/v1/responses', api_key_env='FASTROCK_ASTRA_KEY',
                       requires_auth=True, supports_streaming=False, dynamic_models=False,
                       models=[dict(name=DIRECT if name == 'custom_astra' else 'us.openai.gpt-6-luna')])
        (custom/(name+'.json')).write_text(json.dumps(profile), encoding='utf-8')
    steps = [
        {'wait_ready': 30000}, {'resize': [1440, 1100]}, *new(),
        {'click_text': US + '  ▾'}, *dump('bedrock'), *send('Native profile ID'),
        *choose('provider', 'custom_runtime'), *dump('runtime-menu'),
        *choose('model', US), *dump('runtime'),
        *choose('provider', 'custom_astra'), *choose('model', DIRECT), *dump('direct'),
        *send('Direct default'), *choose('model', US), *dump('responses'), *send('US default'),
        *choose('thinking_effort', 'xhigh'), control('save-effort'), *dump('saved'),
        *choose('model', GLOBAL), *dump('global'), *send('Independent global default'),
        *choose('model', US), *dump('returned'), *send('Saved US effort'),
        control('clear-effort'), *dump('cleared'), *choose('model', MANTLE), *dump('mantle'),
        *send('Mantle default'), *choose('model', US), *dump('reset'), {'quit': True},
    ]
    script = out/'steps.json'
    script.write_text(json.dumps(steps), encoding='utf-8')
    with (out/'app.log').open('w', encoding='utf-8') as log:
        process = subprocess.Popen([str(binary)], env=dict(env, CODEX_GUI_AUTOMATION=str(script)),
                                   stdout=log, stderr=log)
        peak = ProcessGuard(process, timeout=180).wait()
    assert {US, GLOBAL, MANTLE} <= set(option('bedrock', 'model')['values'])
    assert {US, GLOBAL} <= set(option('runtime-menu', 'model')['values'])
    assert MANTLE not in option('runtime-menu', 'model')['values']
    assert option('bedrock', 'model')['current'] == US
    assert option('bedrock', 'thinking_effort')['current'] == 'high'
    for name in ['runtime', 'direct', 'responses', 'global', 'mantle', 'reset', 'saved', 'returned', 'cleared']:
        effort = option(name, 'thinking_effort')
        assert effort['values'] == EFFORTS, (name, effort)
        assert effort['current'] == ('xhigh' if name in ('saved', 'returned', 'cleared') else 'high'), (name, effort)
        assert option(name, 'speed')['values'] == ['default']
    ordinary = [r for r in fixture.requests if not r['summary']]
    assert not fixture.errors, fixture.errors
    assert ordinary[0]['path'] == f'/model/{US}/converse'
    assert all(r['path'] == '/openai/v1/responses' for r in ordinary[1:])
    sent = [(r['body']['model'], r['body']['reasoning']['effort']) for r in ordinary[1:]]
    assert sent == [(DIRECT, 'high'), (US, 'high'), (GLOBAL, 'high'), (US, 'xhigh'), (MANTLE, 'high')], sent
    receipt = dict(result='PASS', binary_sha256=hashlib.sha256(binary.read_bytes()).hexdigest(),
                   peak_process_bytes=peak, converse_path=ordinary[0]['path'], responses=sent,
                   saved_default_scoped=True, clear_restores_high=True)
    (out/'acceptance.json').write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
    print('PASS: GPT-6.3 Astra picker, High defaults and exact Responses efforts')
finally:
    fixture.close()
    fixture.write_evidence(out)
