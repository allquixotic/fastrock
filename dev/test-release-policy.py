#!/usr/bin/env python3
"""V25: exercise policy rejection and actual compiler-generated symbol pairs."""
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from release_config import assert_publishable, build_plan, release_tag, suffix
from debug_symbols import verify_windows, verify_macos


class ReleasePolicy(unittest.TestCase):
    def test_v54_publication_requires_feature_complete_spec(self):
        complete = '\n'.join(f'T{n}|x|verified' for n in range(36, 46))
        assert_publishable('0.4.0-rc.1', complete)
        assert_publishable('0.4.0', complete)
        live_pending = complete.replace('T36|x|', 'T36|~|').replace('T44|x|', 'T44|~|')
        assert_publishable('0.4.0-rc.1', live_pending)
        assert_publishable('0.4.1', live_pending)
        assert_publishable('0.4.2', live_pending)
        assert_publishable('0.4.3', live_pending)
        assert_publishable('0.5.0', live_pending)
        assert_publishable('0.5.1', live_pending)
        assert_publishable('0.5.2', live_pending)
        assert_publishable('0.5.3', live_pending)
        assert_publishable('0.5.4', live_pending + '\nT86|x|Foundry acceptance\nT87|x|Bedrock acceptance')
        previous = live_pending + '\nT86|x|Foundry acceptance\nT87|x|Bedrock acceptance'
        previous_micro = previous + '\nT88|x|manual Bedrock effort'
        assert_publishable('0.5.5', previous_micro)
        tuned = previous_micro + '\nT89|x|model tuning'
        assert_publishable('0.5.6', tuned)
        images = tuned + '\nT90|x|pasted images'
        assert_publishable('0.5.7', images)
        goose = images + '\nT91|x|Goose 1.61.0'
        assert_publishable('0.5.8', goose)
        selection = goose + '\nT92|x|selection contrast'
        assert_publishable('0.5.9', selection)
        dependencies = selection + '\nT93|x|dependency refresh'
        assert_publishable('0.5.10', dependencies)
        links = dependencies + '\nT94|x|Copy Link'
        assert_publishable('0.5.11', links)
        astra = links + '\nT95|x|Astra and dependency refresh'
        assert_publishable('0.5.12', astra)
        assert_publishable('0.5.13', astra + '\nT96|x|Goose and direct dependencies')
        for version, spec in [('0.4.0-alpha.4', complete), ('0.4.0-beta.1', complete),
                              ('0.4.0', live_pending), ('0.4.0-rc.1', ''),
                              ('0.4.0-rc.1', complete.replace('T39|x|', 'T39|~|')),
                              ('0.4.0-rc.1', complete + '\nT46|.|new feature'),
                              ('0.4.1', complete + '\nT71|~|buffered writes'),
                              ('0.4.2', complete + '\nT75|~|performance acceptance'),
                              ('0.4.3', complete + '\nT76|~|accessibility acceptance'),
                              ('0.5.0', complete + '\nT80|~|0.5.0 acceptance'),
                              ('0.5.1', complete + '\nT81|~|0.5.1 acceptance'),
                              ('0.5.2', complete + '\nT84|~|0.5.2 acceptance'),
                              ('0.5.3', complete + '\nT85|~|0.5.3 acceptance'),
                              ('0.5.4', complete),
                              ('0.5.4', complete + '\nT86|x|Foundry acceptance'),
                              ('0.5.4', complete + '\nT86|x|Foundry acceptance\nT87|~|Bedrock acceptance'),
                              ('0.5.8', images),
                              ('0.5.8', images + '\nT91|~|Goose 1.61.0'),
                              ('0.5.13', astra),
                              ('0.5.13', astra + '\nT96|~|Goose and direct dependencies'),
                              ('0.5.13', links + '\nT96|x|Goose and direct dependencies'),
                              ('0.5.12', links),
                              ('0.5.12', links + '\nT95|~|Astra and dependency refresh'),
                              ('0.5.12', dependencies + '\nT95|x|Astra and dependency refresh'),
                              ('0.5.11', dependencies),
                              ('0.5.11', dependencies + '\nT94|~|Copy Link'),
                              ('0.5.10', selection),
                              ('0.5.10', selection + '\nT93|~|dependency refresh'),
                              ('0.5.9', goose),
                              ('0.5.9', goose + '\nT92|~|selection contrast'),
                              ('0.5.7', tuned),
                              ('0.5.7', tuned + '\nT90|~|pasted images'),
                              ('0.5.6', previous_micro),
                              ('0.5.6', previous_micro + '\nT89|~|model tuning'),
                              ('0.5.5', previous),
                              ('0.5.5', previous + '\nT88|~|manual Bedrock effort'),
                              ('0.4.0-rc.1', complete + '\nT39|x|duplicate')]:
            with self.assertRaises(AssertionError):
                assert_publishable(version, spec)

    def test_v46_only_authorized_stable_versions(self):
        self.assertEqual(build_plan('0.2.0')['profile'], 'official')
        self.assertEqual(build_plan('0.2.0')['lto'], 'off')
        self.assertEqual(build_plan('0.2.1-alpha.1')['profile'], 'dev')
        self.assertEqual(build_plan('0.3.0')['profile'], 'dev')
        self.assertFalse(build_plan('0.3.0')['prerelease'])
        self.assertEqual(build_plan('0.3.1')['profile'], 'dev')
        self.assertFalse(build_plan('0.3.1')['prerelease'])
        self.assertFalse(build_plan('0.3.2')['prerelease'])
        self.assertEqual(build_plan('0.3.2')['lto'], 'off')
        self.assertEqual(build_plan('0.3.2')['rendering_dependencies']['parley'], {'opt-level': 2})
        self.assertEqual(build_plan('0.3.3')['lto'], 'off')
        self.assertEqual(build_plan('0.3.4')['lto'], 'off')
        for version in ('0.4.0-alpha.1', '0.4.0-beta.2', '0.4.0-rc.1', '0.4.0', '0.4.1', '0.4.2', '0.4.3', '0.5.0', '0.5.1', '0.5.2', '0.5.3', '0.5.4', '0.5.5', '0.5.6', '0.5.7', '0.5.8', '0.5.9', '0.5.10', '0.5.11', '0.5.12', '0.5.13'):
            plan = build_plan(version)
            self.assertEqual(plan['opt_level'], 2)
            self.assertEqual(plan['lto'], 'off')
            self.assertEqual(plan['debug_info'], 0)
            self.assertEqual(plan['codegen_units'], 256)
            self.assertTrue(plan['incremental'])
            self.assertEqual(plan['strip'], 'none')
            self.assertEqual(suffix(plan), '')
        self.assertFalse(build_plan('0.4.1')['prerelease'])
        self.assertFalse(build_plan('0.4.2')['prerelease'])
        self.assertFalse(build_plan('0.4.3')['prerelease'])
        for version in ('0.2.1', '0.3.5', '0.4.4', '0.5.14', '0.2.0-arbitrary'):
            with self.assertRaises(AssertionError):
                build_plan(version)

    def test_v46_policy_rejects_lto_and_optimization_overrides(self):
        for name, value in [('CARGO_PROFILE_OFFICIAL_LTO', 'false'),
                            ('CARGO_PROFILE_OFFICIAL_DEBUG', '0'),
                            ('CARGO_PROFILE_DEV_OPT_LEVEL', '1'),
                            ('CARGO_PROFILE_DEV_OPT_LEVEL', '0'),
                            ('CARGO_PROFILE_RELEASE_OPT_LEVEL', '3'),
                            ('RUSTFLAGS', '-C lto=thin'), ('RUSTFLAGS', '-C lto=false')]:
            result = subprocess.run([sys.executable, str(ROOT / 'dev/check-build-policy.py')],
                                    env={**os.environ, name: value}, capture_output=True)
            self.assertNotEqual(result.returncode, 0, name)

    def test_v25_build_metadata_preserves_stable_application_version(self):
        from unittest.mock import patch
        stable = __import__("tomllib").loads((ROOT / "Cargo.toml").read_text())
        stable["package"]["version"] = "0.2.0"
        for tag in ('v0.2.0', 'v0.2.0+build.1'):
            with patch.dict(os.environ, GITHUB_REF_NAME=tag), patch('release_config.tomllib.loads', return_value=stable):
                self.assertEqual(release_tag(), tag)
        for tag in ('main', 'v0.2.1', 'v0.2.0-alpha.1', 'v0.2.0+build.0'):
            with patch.dict(os.environ, GITHUB_REF_NAME=tag), patch('release_config.tomllib.loads', return_value=stable):
                with self.assertRaises(AssertionError):
                    release_tag()

    @unittest.skipUnless(sys.platform == 'darwin', 'Uses local Apple and LLVM compilers, no GUI')
    def test_v25_real_pe_pdb_and_macho_dsym_match_and_reject_swapped_symbols(self):
        clang = '/opt/homebrew/opt/llvm/bin/clang'
        linker = '/opt/homebrew/opt/lld/bin/lld-link'
        with tempfile.TemporaryDirectory() as temporary:
            root = pathlib.Path(temporary)
            for n in (1, 2):
                work = root / str(n)
                work.mkdir()
                source = work / 'fixture.c'
                source.write_text(f'volatile int value={n}; int main(void) {{return value;}}\n')
                subprocess.run([clang, '--target=x86_64-pc-windows-msvc', '-g', '-gcodeview', '-O1',
                                '-c', str(source), '-o', str(work / 'fixture.obj')], check=True)
                subprocess.run([linker, '/debug', '/entry:main', '/subsystem:console', '/nodefaultlib',
                                f'/out:{work / "fastrock.exe"}', f'/pdb:{work / "fastrock.pdb"}',
                                str(work / 'fixture.obj')], check=True)
                subprocess.run(['xcrun', 'clang', '-g', '-O1', '-c', str(source), '-o', str(work / 'mac.o')], check=True)
                subprocess.run(['xcrun', 'clang', str(work / 'mac.o'), '-o', str(work / 'fastrock')], check=True)
                subprocess.run(['xcrun', 'dsymutil', str(work / 'fastrock')], check=True)
            first, second = root / '1', root / '2'
            # Cargo retains the hashed link-time filename inside the dSYM.
            dwarf = first / 'fastrock.dSYM/Contents/Resources/DWARF/fastrock'
            dwarf.rename(dwarf.with_name('fastrock-cargohash'))
            self.assertEqual(verify_windows(first / 'fastrock.exe', first / 'fastrock.pdb')['format'], 'PDB')
            self.assertEqual(verify_macos(first / 'fastrock', first / 'fastrock.dSYM')['format'], 'dSYM')
            with self.assertRaisesRegex(AssertionError, 'does not match'):
                verify_windows(first / 'fastrock.exe', second / 'fastrock.pdb')
            with self.assertRaisesRegex(AssertionError, 'does not match'):
                verify_macos(first / 'fastrock', second / 'fastrock.dSYM')
            empty = root / 'empty'
            empty.mkdir()
            subprocess.run(['xcrun', 'clang', str(first / 'fixture.c'), '-o', str(empty / 'fastrock')], check=True)
            subprocess.run(['xcrun', 'dsymutil', str(empty / 'fastrock')], check=True, capture_output=True)
            with self.assertRaisesRegex(AssertionError, 'lacks usable'):
                verify_macos(empty / 'fastrock', empty / 'fastrock.dSYM')

    def test_v112_windows_only_versions_skip_mac_publication(self):
        # Every authorized stable version since 0.3.0 publishes Windows only.
        # A version missing here leaves a Mac signing job queued for a runner
        # that must not be started.
        source = (ROOT / 'scripts/release_config.py').read_text()
        authorized = re.search(r"version in \(([^)]*)\), 'Stable release needs", source).group(1)
        versions = [v for v in re.findall(r"'(\d+\.\d+\.\d+)'", authorized) if v != '0.2.0']
        self.assertIn('0.5.2', versions)
        self.assertIn('0.5.3', versions)
        self.assertIn('0.5.4', versions)
        self.assertIn('0.5.5', versions)
        self.assertIn('0.5.6', versions)
        self.assertIn('0.5.7', versions)
        self.assertIn('0.5.8', versions)
        self.assertIn('0.5.9', versions)
        self.assertIn('0.5.10', versions)
        self.assertIn('0.5.11', versions)
        self.assertIn('0.5.12', versions)
        self.assertIn('0.5.13', versions)
        workflow = (ROOT / '.github/workflows/release.yml').read_text()
        condition = re.search(r'^  macos:\n    if: "([^"]*)"', workflow, re.MULTILINE).group(1)
        for version in versions:
            self.assertIn(f"!startsWith(github.ref, 'refs/tags/v{version}')", condition, version)


if __name__ == '__main__':
    unittest.main()
