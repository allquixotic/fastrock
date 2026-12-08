#!/usr/bin/env bash
# Runs inside Actions on the Mac; compilation only. All tests execute on Windows.
set -euo pipefail
cd "$(dirname "$0")/.."
export CARGO_TARGET_DIR="${FASTROCK_BUILD_CACHE:-${RUNNER_WORKSPACE}/fastrock-target}"
export CARGO_INCREMENTAL=1
python3 dev/check-build-policy.py
python3 -c 'import shutil; free=shutil.disk_usage(".").free; print(f"Mac free space: {free / 2**30:.1f} GiB"); assert free > 10*2**30, "Clean inactive build outputs before continuing"'
mkdir -p build/release-inputs
release_profile=$(python3 -c 'from scripts.release_config import build_plan; print(build_plan()["profile"])')
cargo xwin build --locked --profile "$release_profile" --target x86_64-pc-windows-msvc --bin fastrock
# Cargo test also builds the integration tests' CARGO_BIN_EXE_fastrock and can
# replace the top-level executable with a test-profile build. Stage the release
# and any matching PDB before that happens.
profile_output=$release_profile
if [ "$release_profile" = dev ]; then profile_output=debug; fi
windows_output="$CARGO_TARGET_DIR/x86_64-pc-windows-msvc/$profile_output"
cp "$windows_output/fastrock.exe" build/release-inputs/fastrock.exe
if [ "$release_profile" = official ]; then
    cp "$windows_output/fastrock.pdb" build/release-inputs/fastrock.pdb
else
    rm -f build/release-inputs/fastrock.pdb
fi
cargo build --locked --profile "$release_profile" --bin fastrock
cargo xwin test --locked --workspace --target x86_64-pc-windows-msvc --no-run --message-format=json > build/windows-test-artifacts.jsonl
python3 - <<'PY'
import hashlib,json,os,pathlib,subprocess,tomllib,shutil,zipfile
from scripts.release_config import build_plan
from scripts.debug_symbols import verify_windows,verify_macos
plan=build_plan()
output="debug" if plan["profile"]=="dev" else plan["profile"]
target=pathlib.Path(os.environ["CARGO_TARGET_DIR"])
root=pathlib.Path('build/release-inputs')
for name in ('fastrock','fastrock.dSYM.zip','BUILD-INPUT.json','fastrock-tests.exe'):
    (root/name).unlink(missing_ok=True)
for path in root.glob('fastrock-tests-*.exe'):
    path.unlink()
shutil.copy2(target/output/'fastrock',root/'fastrock')
test_artifacts=[json.loads(line) for line in pathlib.Path('build/windows-test-artifacts.jsonl').read_text().splitlines() if line.startswith('{')]
test_exes=[item['executable'] for item in test_artifacts if item.get('reason')=='compiler-artifact' and item.get('profile',{}).get('test') and item.get('executable')]
assert test_exes
test_names={item['executable']:item['target']['name'] for item in test_artifacts if item.get('reason')=='compiler-artifact' and item.get('profile',{}).get('test') and item.get('executable')}
test_targets={}
for index,executable in enumerate(test_exes):
    shutil.copy2(executable,root/f'fastrock-tests-{index}.exe')
    test_targets[test_names[executable]]=f'fastrock-tests-{index}.exe'
(root/'TEST-TARGETS.json').write_text(json.dumps(test_targets,indent=2)+'\n')
symbols={}
if plan['profile'] == 'official':
    symbols['windows']=verify_windows(root/'fastrock.exe',root/'fastrock.pdb')
    dsym=target/output/'fastrock.dSYM'
    symbols['macos']=verify_macos(root/'fastrock',dsym)
    with zipfile.ZipFile(root/'fastrock.dSYM.zip','w',compression=zipfile.ZIP_STORED) as archive:
        for path in sorted(dsym.rglob('*')):
            if path.is_file(): archive.write(path,path.relative_to(dsym.parent))
assert subprocess.check_output(['git','status','--porcelain','--untracked-files=no'],text=True)==''
metadata={'source_commit':os.environ['GITHUB_SHA'], 'source_dirty':False,
          'workflow_run':os.environ['GITHUB_RUN_ID'], 'release_tag':os.environ['GITHUB_REF_NAME'], 'version':tomllib.load(open('Cargo.toml','rb'))['package']['version'],
          **plan, 'symbols':symbols,
          'rustc':subprocess.check_output(['rustc','--version'],text=True).strip(),
          'binary_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in root.iterdir() if p.is_file() and p.name!='BUILD-INPUT.json'}}
(root/'BUILD-INPUT.json').write_text(json.dumps(metadata,indent=2)+'\n')
PY
