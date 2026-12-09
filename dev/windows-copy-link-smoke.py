#!/usr/bin/env python3
"""Right-click rendered assistant links and invoke the actual Windows menu."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import threading

from embedded_provider_fixture import ProcessGuard, ProviderFixture
from windows_native_menu import drive_copy_menus

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('binary', type=Path)
parser.add_argument('--output', type=Path, required=True)
parser.add_argument('--scale', type=float)
args = parser.parse_args()
out = args.output.resolve()
out.mkdir(parents=True, exist_ok=False)
binary = args.binary.resolve()
web = 'https://example.com/download?a=1&b=two%20words#notes'
file_url = 'file:///C:/Fastrock%20Fixture/readme.md#L7'
table_url = 'https://example.org/table#entry'
label = 'wrapped link ' * 14 + 'last word'
# The local provider echoes the prompt as Markdown in a real assistant turn.
prompt = (f'Review [{label}]({web}) then [source file]({file_url}) beside plain text.\n\n'
          f'| Name | Reference |\n| --- | --- |\n| One | Visit [table link]({table_url}) |\n\nEnd.')
paragraph = f'Fixture answer for Review {label} then source file beside plain text.'
# The selection fixture resolves UTF-8 offsets to shaped glyph coordinates.
# Its menu action dispatches a right press/release without a preceding hover.
cases = [
    ('wrapped-web', paragraph, paragraph.index('last word') + 2, 'Copy Link', web),
    ('adjacent-file', paragraph, paragraph.index('source file') + 2, 'Copy Link', r'C:\Fastrock Fixture\readme.md:7'),
    ('plain', paragraph, paragraph.index('plain text') + 2, 'Select All', None),
    ('table', 'Visit table link', len('Visit ta'), 'Copy Link', table_url),
]
steps = [{'wait_ready': 30000}, {'resize': [1100, 1000]},
         {'new_thread': str(out / 'project')}, {'wait_idle': 30000},
         {'send': prompt}, {'wait': 350}, {'wait_idle': 30000}, {'wait_summaries': 30000}, {'wait': 500}]
for name, needle, offset, _, destination in cases:
    steps += [{'selection': ['menu', needle, str(offset)]}, {'wait': 400}]
    if destination is not None:
        steps.append({'selection': ['capture', str(out / f'{name}.txt')]})
steps.append({'quit': True})
script = out / 'steps.json'
script.write_text(json.dumps(steps), encoding='utf-8')
provider = ProviderFixture()
menus, errors = [], []
try:
    env = provider.environment(out)
    env['CODEX_GUI_AUTOMATION'] = str(script)
    if args.scale is not None:
        env['SLINT_SCALE_FACTOR'] = str(args.scale)
    with (out / 'app.log').open('w', encoding='utf-8') as log:
        process = subprocess.Popen([str(binary)], env=env, stdout=log, stderr=log)
        driver = threading.Thread(target=drive_copy_menus,
                                  args=(process, menus, errors, [case[3] for case in cases]), daemon=True)
        driver.start()
        def check_menu():
            assert not errors, errors
        try:
            peak = ProcessGuard(process, timeout=60).wait(tick=check_menu)
        finally:
            driver.join(timeout=5)
finally:
    provider.close()
    provider.write_evidence(out)
assert not errors, errors
assert len(menus) == len(cases), menus
observed = {}
for (name, _, _, _, destination), menu in zip(cases, menus):
    assert 'Copy Message as Markdown' in menu, menu
    if destination is None:
        assert 'Copy Link' not in menu and 'Open in browser' not in menu, menu
    else:
        assert 'Copy Link' in menu and 'Open in browser' in menu, menu
        assert ('Open file' in menu) == (name == 'adjacent-file'), menu
        observed[name] = (out / f'{name}.txt').read_text(encoding='utf-8')
        assert observed[name] == destination, (name, observed[name], destination)
assert 'automation: web link activated:' not in (out / 'app.log').read_text(encoding='utf-8')
receipt = dict(result='PASS', binary_sha256=hashlib.sha256(binary.read_bytes()).hexdigest(),
               native_menus=menus, clipboard=observed, plain_text_checked=True, peak_process_bytes=peak)
(out / 'acceptance.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
print('PASS: native Copy Link on a wrapped web link, an adjacent file link and a table cell')
