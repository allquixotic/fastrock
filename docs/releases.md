# Fastrock 0.5.13 stable

Fastrock embeds unmodified [Goose 1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0). Post-tool hooks receive tool output and failure details. This release also improves Bedrock document naming and OpenAI reasoning requests.

Seven direct crates were updated, bringing 60 of 61 direct registry dependencies to their latest stable releases as of December 21. The updates cover `libc`, `notify-rust`, `tokio`, `toml_edit`, `tracing`, `tracing-appender` and `tracing-subscriber`.

Two compatibility constraints remain. Fastrock uses `git2` 0.21.0 because 0.22.0 requires a native Git library incompatible with vwork 0.4.2. The Codex support crates stay at 0.170.0 because newer releases through 0.179.0 pin `image` to 0.25.9, while Slint 1.19.1 requires at least 0.25.10. [Dependency versions and revisions](benchmarks/0513-dependencies-2026-12-21.json)

On games, 881 Rust tests and all 46 native cases passed. The guarded comparison with 0.3.4 ran at full scale with 1,000 conversations, eight simultaneous streams and 10,000 history messages. macOS compiled for compatibility. [Windows verification](benchmarks/0513-games-2026-12-21.json)

[Download the signed Windows x64 ZIP](https://github.com/allquixotic/fastrock/releases/download/v0.5.13/fastrock-0.5.13-windows-x64.zip) · [Release workflow](https://github.com/allquixotic/fastrock/actions/runs/50754115653) · [Verification record](benchmarks/0513-release-ci-2026-12-21.json)

CI passed all 46 native cases on the signed executable. The public ZIP matched the published SHA-256 and both GitHub provenance checks. Windows verified the downloaded executable’s publisher and timestamp. Its Astra fixture passed on games.

# Fastrock 0.5.12 stable

[GPT-6.3 Astra](goose-acp.md#gpt-63-astra) appears in Model options and starts at **High** reasoning. Saved defaults take precedence for their exact provider and model ID. OpenAI and Bedrock Responses send the selected effort. Goose's built-in Bedrock Converse route omits effort for GPT models.

Fastrock embeds [Goose 1.63.0](https://github.com/aaif-goose/goose/releases/tag/v1.63.0). Chrono, Serde, Similar, Tokio and Unicode Segmentation were updated. All 61 direct registry crates use their latest stable releases as of December 14. The Codex support crates remain at 0.170.0 because versions through 0.177.4 pin an image library incompatible with Slint 1.19.1. [Dependency versions and revisions](benchmarks/0512-dependencies-2026-12-14.json)

On games, 881 Rust tests and all 46 native cases passed. The Astra fixture checked the model IDs and reasoning levels in local HTTP requests. The guarded comparison with 0.3.4 completed at 1,000 conversations, eight simultaneous streams and 10,000 history messages. macOS compiled for compatibility. [Windows verification](benchmarks/0512-games-2026-12-14.json)

[Download the signed Windows x64 ZIP](https://github.com/allquixotic/fastrock/releases/download/v0.5.12/fastrock-0.5.12-windows-x64.zip) · [Release workflow](https://github.com/allquixotic/fastrock/actions/runs/49335370166) · [Verification record](benchmarks/0512-release-ci-2026-12-14.json)

CI passed all 46 native cases on the signed executable. The downloaded ZIP matched the published SHA-256 and both provenance attestations. Windows verified the publisher and timestamp, and the downloaded executable passed the Astra fixture on games.

# Fastrock 0.5.11 stable

Right-click a link in a conversation and choose **Copy Link** to copy its destination. This works for wrapped web links, file references with line numbers, and links in tables.

[Signed Windows x64 ZIP](https://github.com/allquixotic/fastrock/releases/download/v0.5.11%2Bbuild.1/fastrock-0.5.11-windows-x64.zip) · [Release workflow](https://github.com/allquixotic/fastrock/actions/runs/48391580701)

# Fastrock 0.5.10 stable

Fastrock embeds Goose 1.62.0 and uses Slint 1.19.1 for the native interface. The Windows x64 build uses Rust nightly-2026-12-08. All 61 direct registry crates resolve to their latest stable versions as of December 8. The Codex protocol and support crates use 0.170.0. Later releases through 0.174.0 require an older image decoder than Slint accepts. [Dependency versions and source revisions](benchmarks/0510-dependencies-2026-12-08.json)

On Windows 11, 878 Rust tests and all 44 native acceptance cases passed, including closing to the tray, finishing a turn while hidden, restoring the original window and quitting from the tray. The guarded benchmark completed at 1,000 conversations, eight concurrent streams and 10,000 history messages. [Windows verification](benchmarks/0510-games-2026-12-08.json)

CI passed 878 Windows Rust tests, 44 native cases on the signed executable, and the migration, catalog and scroll checks. macOS compiled for compatibility. The downloaded Windows ZIP passed checksum and provenance verification. Windows validated the publisher and timestamp, and the downloaded executable passed all 12 text selection contrast checks. [Windows x64 release](https://github.com/allquixotic/fastrock/releases/tag/v0.5.10%2Bbuild.1) · [Signed release verification](benchmarks/0510-release-ci-2026-12-08.json)

# Fastrock 0.5.9 stable

Text selection uses white lettering on blue for read-only content and white on teal for editable fields in both light and dark mode. [Windows x64 release](https://github.com/allquixotic/fastrock/releases/tag/v0.5.9).

Games passed 12 contrast checks on rendered Windows screenshots and the full guarded comparison against 0.3.4 at 1,000 conversations, eight streams, and 10,000 history messages. [Games verification](benchmarks/059-games-2026-11-25.json).

CI passed 878 Windows Rust tests and 44 native acceptance cases on the signed executable. The public ZIP passed checksum, Authenticode publisher, timestamp, and provenance checks. The downloaded executable passed all 12 contrast checks on games. macOS compiled for compatibility. [Signed release verification](benchmarks/059-release-ci-2026-11-26.json).

# Fastrock 0.5.8 stable

Fastrock embeds unmodified Goose 1.61.0 and vwork 0.4.2. This update includes Goose’s catalog lookup for model image support and recovery from thinking-only provider responses. [Windows x64 release](https://github.com/allquixotic/fastrock/releases/tag/v0.5.8%2Bbuild.1) · [Upstream Goose release](https://github.com/aaif-goose/goose/releases/tag/v1.61.0).

The first tag stopped when its test fixture expected Goose’s previous compaction request format. Build 1 verifies both in-conversation compaction and the tool-free fallback. CI passed 878 Windows Rust tests and 44 native cases on the signed executable. On Windows 11, a slash-skill message from the public download delivered the exact pasted PNG bytes to a local GPT-6.2 Sol fixture. The ZIP checksum, publisher, timestamp, and both provenance attestations were verified. [Release verification](benchmarks/058-release-ci-2026-11-25.json) · [Guarded performance comparison](benchmarks/058-games-2026-11-25.json).

# Fastrock 0.5.7 stable

Fastrock delivers pasted images to vision-capable models in regular messages, slash skills, queued messages, and mid-response steering. Explicitly text-only models show an error before sending. [Windows x64 release](https://github.com/allquixotic/fastrock/releases/tag/v0.5.7).

The signed build passed 878 Windows Rust tests and 44 native acceptance cases. On Windows, Ctrl+V delivered the exact generated PNG from the downloaded executable to a local GPT-6.2 Sol endpoint. The ZIP checksum, both provenance attestations, and the executable’s publisher and timestamp matched the CI evidence. [Release verification](benchmarks/057-release-ci-2026-11-25.json) · [Guarded performance comparison](benchmarks/057-games-2026-11-25.json).

# Fastrock 0.5.6 stable

Fastrock 0.5.6 embeds Goose 1.60.2. GPT-6.2 Sol and Astra receive working instructions for task completion, verification, progress updates, and final reporting on supported OpenAI and Bedrock profiles. Fastrock removes its instructions when the conversation switches to another model. Goose now opens legacy Chat sessions in Approve mode.

[Windows x64 release](https://github.com/allquixotic/fastrock/releases/tag/v0.5.6) · [Model tuning and supported IDs](goose-acp.md#gpt-62-task-completion-defaults-056)

CI passed 878 Windows Rust tests and 44 native acceptance cases on the signed executable. Windows verified the downloaded executable’s Authenticode signature and timestamp on games. The package checksum and both provenance attestations matched the release. [Signed release evidence](benchmarks/056-release-ci-2026-11-21.json).

On games, both 0.5.6 and 0.3.4 sustained eight concurrent streams across 1,000 conversations and exported all 10,000 history messages. The model-tuning fixture verified prompt delivery, model switching, restore, and fork against local Converse and Responses endpoints. [Games benchmark and tuning evidence](benchmarks/056-games-2026-11-20.json).

# Fastrock 0.5.5 stable

Fastrock 0.5.5 offers manual thinking effort for Bedrock profiles when Goose
reports no usable choices. The setting survives restart and can be saved for
the exact provider and model ID. Named Bedrock Responses profiles send the
typed value. Goose's built-in Converse formatter still omits effort for GPT
and opaque application inference profiles.

[Fastrock 0.5.5](https://github.com/allquixotic/fastrock/releases/tag/v0.5.5)
is available as a signed Windows x64 ZIP. CI built both platforms, passed
877 Windows Rust tests, and ran 44 native acceptance cases against the signed
executable. The downloaded ZIP, publisher, secure timestamp, checksums, and
online and bundled provenance were verified.
[Release verification](benchmarks/055-release-ci-2026-11-18.json).

Games passed the guarded comparison with 0.3.4 at 1,000 conversations, eight
streams, and 10,000 messages. Both Bedrock UI regressions passed using local
fixtures. macOS was compiled for compatibility.
[Games verification](benchmarks/055-games-2026-11-18.json).

# Fastrock 0.5.4 stable

Fastrock 0.5.4 adds MAI Code 2 Flash through a Microsoft Foundry project with
Azure CLI SSO. It also supports GPT-6.2 Sol and GPT-6.2 Astra on Bedrock using
the model or inference profile ID for the configured route. See the
[Foundry setup guide](goose-acp.md#microsoft-foundry-and-azure-cli) and
[Bedrock setup guide](goose-acp.md#gpt-62-on-amazon-bedrock).

The signed Windows x64 ZIP is built for
[`v0.5.4+build.1`](https://github.com/allquixotic/fastrock/releases/tag/v0.5.4%2Bbuild.1).
The original tag stopped in the Foundry UI fixture before publication. The
fixture now waits for the new-profile form to reset before entering values.
Both tags use application version 0.5.4.

The [release workflow](https://github.com/allquixotic/fastrock/actions/runs/44181235729)
passed 876 Windows Rust tests, 44 native cases, and migration, catalog, and
scrolling checks. CI verified the publisher and secure timestamp. The public
download matched the CI signing and native acceptance receipts, published
checksums, and online and bundled provenance.
[Release verification](benchmarks/054-release-ci-2026-11-17.json).

On games, Fastrock passed the guarded comparison with 0.3.4 at 1,000 chats,
eight streams, and 10,000 messages, plus the native Foundry, named profiles,
and model-options fixtures. Cloud routes were exercised with local fixtures.
macOS was compiled for compatibility.
[Games verification](https://github.com/allquixotic/fastrock/blob/v0.5.4%2Bbuild.1/docs/benchmarks/054-games-2026-11-17.json).

# Fastrock 0.5.3 stable

Explicitly authorized 2026-11-16: 0.5.2 with embedded, unmodified
[Goose 1.59.2](https://github.com/aaif-goose/goose/releases/tag/v1.59.2), pinned to
`9da692fde8ac69ec385b5e7d68b92cc7101a509a`. A same-session Windows/AVD bug report
adds a draft-persistence repair: close the synced temporary file before atomic
replacement, retry transient Windows access/sharing denials on the save worker,
and report the affected path/stage/OS error for persistent failures. Prior saved
bytes survive failed replacement. Windows regressions exercise temporary and
persistent file locks, recovery after unlocking and a read-only destination.
The exact cause on the user's AVD profile remains unconfirmed.

Embedded vwork 0.4.2 and other Fastrock behavior are retained. Provider
configuration, credentials, conversations, workspace history and drafts are
preserved.

[Fastrock 0.5.3](https://github.com/allquixotic/fastrock/releases/tag/v0.5.3)
was published as a stable signed Windows x64 ZIP.
[Release CI](https://github.com/allquixotic/fastrock/actions/runs/43895021538)
passed both platform builds, 872 Windows Rust tests (including all three draft
save regressions), all 43 native cases, migration, catalog and scrolling checks
on the exact signed executable. The expected publisher and secure timestamp
passed Windows verification. Mac publication was skipped and the temporary
build runner was removed.

The public download's checksum, all asset digests, embedded build/signing
metadata and online/bundled source-tag-workflow provenance were independently
verified. Its executable hash matches the signed CI acceptance receipts;
Authenticode verification was performed by CI rather than repeated on a separate
Windows host. See the [release receipt](benchmarks/053-release-ci-2026-11-16.json).

macOS is compile-only. Games remains stopped; no games native acceptance or
guarded benchmark is claimed, matching 0.5.2's verification scope.

Use **Quit** in the previous version's tray menu before launching 0.5.3.

# Fastrock 0.5.2 stable

Explicitly authorized 2026-11-13. Opening a terminal or running a filesystem tool
on a virtual workspace no longer re-encodes the repository's Git history, creates
a file per ref, or reads and deletes every source file on close. Embedded vwork
0.4.2 exports history once into shared packs that each temporary copy hard-links,
writes refs as one file and an index that carries file metadata, reuses the
source tree of a released copy, and releases by rename. See
[temporary copy performance](PERFORMANCE-TEMPORARY.md).

[Fastrock 0.5.2](https://github.com/allquixotic/fastrock/releases/tag/v0.5.2) is a preceding stable Windows x64 ZIP.
In [release CI](https://github.com/allquixotic/fastrock/actions/runs/43482169620) the build and Windows jobs passed: 869 Rust
tests, then all 43 native cases (including `vwork` and `terminal`), migration,
catalog and scrolling checks on the signed executable, with the expected
publisher and secure timestamp. The run itself is recorded as cancelled: 0.5.2
was missing from the workflow's Mac-skip condition, so a Mac signing job queued
after publication and was cancelled before any signing runner existed. No Mac
asset was published and no temporary runners remain; a policy test now ties that
condition to the authorized versions.

Not done for this release: the games VMs were stopped, so there is no guarded
games comparison or games native acceptance, and the published ZIP was not
independently downloaded and re-verified. The embedded engine passed its own
[Windows and macOS CI](https://github.com/allquixotic/vwork/actions/runs/43480552510), 109 tests on each. Temporary-copy timings were
measured on a Mac without security software and do not establish work-machine
latency. See the [release receipt](benchmarks/052-release-ci-2026-11-13.json).

Use **Quit** in the previous version's tray menu before launching 0.5.2.

# Fastrock 0.5.1 stable

Explicitly authorized 2026-11-10. Saved conversations accept normal Send without
checkpoint review or Resume. Interrupted tool calls fail without replay; original
messages and retained checkpoint backups remain available. The composer saves each
chat's text, cursor and bounded undo/redo history to disk, including Undo after
Send. Ctrl+Z undoes; Ctrl+Y or Ctrl+Shift+Z redoes. See the [usage guide](gui.md).

[Fastrock 0.5.1](https://github.com/allquixotic/fastrock/releases/tag/v0.5.1) is a preceding stable Windows x64 ZIP.
[Signed release CI](https://github.com/allquixotic/fastrock/actions/runs/42883853934) passed 869 Rust tests, all 43 native cases,
migration, catalog and scrolling checks on the signed executable. Windows and
Mac compiled; Mac publication was skipped. The downloaded ZIP's checksum, online
and bundled provenance, expected publisher and secure timestamp were independently
verified. See the [release receipt](benchmarks/051-release-ci-2026-11-10.json) and
[guarded games comparison](benchmarks/051-games-2026-11-10.json).

Use **Quit** in the previous version's tray menu before launching 0.5.1.

# Fastrock 0.5.0 stable

Explicitly authorized 2026-11-09. This release updates the direct Rust dependencies,
including unmodified Goose 1.58.0, stable Codex support crates 0.167.0 and the latest
vwork source. The native context viewer reports Goose's token estimates, component
counts and text previews. Settings → Appearance offers an opt-in default to collapse
thinking while preserving individual expansion, copying and exports.

Existing configuration, credential identities, conversations and workspace history
are retained. The default cheap model uses `us.openai.gpt-6-luna` on Bedrock Runtime;
Goose now routes bare closed-weight GPT IDs to Mantle. Explicit saved model choices
remain intact. See [dependency details](DEPENDENCIES-050.md).

[Fastrock 0.5.0](https://github.com/allquixotic/fastrock/releases/tag/v0.5.0) is a
preceding stable Windows x64 ZIP. [Signed release CI](https://github.com/allquixotic/fastrock/actions/runs/42726340065)
passed 868 Rust tests, all 42 native cases, migration, catalog and scrolling checks
on the signed executable. Windows and Mac compiled; Mac publication was skipped.
The downloaded ZIP's checksum, online and bundled provenance, expected Windows
publisher and secure timestamp were independently verified. See the
[release receipt](benchmarks/050-release-ci-2026-11-09.json) and
[guarded games comparison](benchmarks/050-games-2026-11-09.json).

Use **Quit** in an older version's tray menu before starting 0.5.0.

# Fastrock 0.4.3 stable

[Fastrock 0.4.3](https://github.com/allquixotic/fastrock/releases/tag/v0.4.3)
is a stable Windows x64 ZIP, explicitly authorized 2026-11-09. It fixes
the Slint/AccessKit crash when focus moves to newly created controls while UI
Automation or assistive technology is active. Accessibility remains enabled;
Goose and workspace storage are unchanged. See [cause and verification](ACCESSIBILITY-043.md).

[Signed release CI](https://github.com/allquixotic/fastrock/actions/runs/42700164850)
passed 861 Rust tests, all 41 native cases, migration, catalog and scrolling
checks on the published executable. Windows and Mac compiled; Mac publication
was skipped. The downloaded ZIP's checksum, online and bundled provenance,
Windows publisher and secure timestamp were independently verified. See the
[release receipt](benchmarks/043-release-ci-2026-11-09.json).

# Fastrock 0.4.2 stable

[Fastrock 0.4.2](https://github.com/allquixotic/fastrock/releases/tag/v0.4.2)
is the preceding stable Windows x64 ZIP, explicitly authorized 2026-11-09. Short
Git logs traverse a bounded history frontier, temporary checkouts export packed
Git objects, and heavy workspace operations leave worker capacity for small
commands. Diagnostics identifies admission, worker, execution and persistence
waits. Embedded Goose remains unchanged.

On the synthetic games workload, temporary checkout fell from 28.9 to 6.3 seconds,
three-entry history lookup from 23.8 to 0.6 milliseconds, and process write volume
from 206.5 to 8.4 MB. Initial repository import still takes roughly 15 seconds.
These measurements do not establish work-machine security-software latency.
See [performance evidence](PERFORMANCE-042.md).

[Signed release CI](https://github.com/allquixotic/fastrock/actions/runs/42681807135)
passed 857 Rust tests, all 40 native acceptance cases, migration, catalog and
scrolling checks on the published executable. Windows and Mac compiled; Mac
publication was skipped. The downloaded ZIP's checksum, online and bundled
provenance, expected publisher and secure timestamp were independently verified.
See the [release receipt](benchmarks/042-release-ci-2026-11-09.json).

# Fastrock 0.4.1 stable

Explicitly authorized 2026-11-04. Ordinary virtual-workspace changes use bounded
RAM journal buffering, one-second OS flushes and a non-debounced 30-second sync
target within the authorized 60-second durability window. Explicit editor Save,
manual memory/project changes, merge/restore and shutdown sync before success.
Pending age and sync errors appear in Diagnostics; overdue or failed storage
pauses writes. Cross-store recovery and migration retain immediate barriers.
Goose remains unchanged, including its SQLite history/configuration durability.

[Build 4](https://github.com/allquixotic/fastrock/releases/tag/v0.4.1%2Bbuild.4)
separates saved-history browsing from agent activation, removes fixed
session/history request deadlines, and keeps history visible during explicit
Resume with retry after real errors. Shared Goose session storage avoids repeated
SQLite pool initialization; disposable scrollback cache creation runs in the
background. Workspace creation records Git commit references without enumerating
files, and point reads resolve paths lazily. These address verified defects;
the work machine's actual security-software latency remains unmeasured.
Live work-profile validation remains user-owned; publication uses local-provider
fixtures and the automated Windows/Mac-compile/signing gates.

# Stable releases and rapid signed prereleases

## 0.4.0 release candidate

Application code and dependencies use opt-level 2, no LTO or debug information,
256 codegen units, incremental compilation and no stripping. Build scripts remain
at opt-level 0. Goose stays pinned and unmodified; embedded vwork is maintained
with Fastrock. Release archives include their licenses. Existing 0.3.x binaries retain the
historical settings documented below.

[RC15](https://github.com/allquixotic/fastrock/releases/tag/v0.4.0-rc.15) introduces
Fjall storage, engine-managed LZ4, shared Git delta objects and
automatic/manual redb migration with native progress and Pause/Resume. Original
redb files remain intact. See [migration guidance](FJALL-STORAGE.md) and
[verification](PORT-VERIFICATION.md#fjall-storage-and-migration-rc13-2026-11-04).

Binary publication is gated on feature-complete, verified release-candidate
readiness. RC15 passed 846 Windows Rust tests, all 39 native acceptance cases,
migration, catalog and scrolling checks on the signed executable. Both platforms
compiled. The pinned vwork dependency passed 80 tests on each hosted platform
and repeated lifecycle checks. Local acceptance also covered a 2.5 GiB migration,
13 storage-dependent UI regressions, the full guarded scale benchmark, and
repeated native provider-settings checks. Downloaded checksums, provenance and
Windows publisher/timestamp verification passed independently.
Provider-setting saves include safe failure-stage diagnostics and bounded Windows
replacement retries that preserve observed concurrent edits.
See [verification](PORT-VERIFICATION.md#rc15-signed-publication-and-independent-verification) and
[memory behavior and limits](MEMORIES.md).

Use **Quit** in the previous version's tray menu before launching RC15. A window
close leaves the old process running. The original redb is preserved during
migration; back up the complete new Fjall directory while Fastrock is stopped.

Development source is committed and pushed to main; local fixture builds are not
releases. Mac builds check compatibility without publishing Mac assets. Final
0.4.0 also requires the user's live Bedrock profile validation; fixtures do not
establish live access.

The published alpha.1–alpha.3 builds are historical development milestones, not
release candidates. Their [published notes](https://github.com/allquixotic/fastrock/releases/tag/v0.4.0-alpha.3) describe that
older scope. Current completion status and acceptance evidence are tracked in
`SPEC.md` and [verification](PORT-VERIFICATION.md).

## Stable 0.3.4

Conversation text accepts drags from adjacent padding. Tool results support
selection and native clipboard actions across visible virtual rows. Expanded
calls expose complete arguments/commands, including calls without output;
Copy All includes details and retained results. Fastrock-only update with no
vwork changes. Existing optimization/no-LTO settings and Windows signed ZIP
distribution continue, with a Mac compatibility compile.

## Stable 0.3.3

Conversation startup uses shared localhost vwork MCP with vwork 0.3.3 and an
installed Goose advertising HTTP MCP. Eligible opens/reloads no longer spawn
vwork clients. The native compaction action selects an entire database without
requiring a workspace. Both hops bind 127.0.0.1 and reject Origin/unexpected Host;
the daemon keeps bearer authentication. Older/custom transports retain stdio.

The compiler settings and Windows ZIP distribution match 0.3.2: application
opt-level 0, rendering/text allowlist at 2, LTO off, no debug info, 256 codegen
units and incremental builds. Mac compiles for compatibility. The installed
Goose/vwork Windows benchmark ran on games before the CI release; see
[verification](PORT-VERIFICATION.md#shared-vwork-transport-and-whole-database-compaction-2026-10-29).

## Stable 0.3.2

The scrolling performance release keeps application code at opt-level 0 and
optimizes only the explicit rendering/text dependency allowlist at level 2.
All profiles use `lto="off"`, including local ThinLTO. Debug info remains disabled;
256 codegen units, incremental compilation, and unstripped output are retained.
`dev/check-build-policy.py` rejects undeclared overrides. BUILD.json records the
exact optimized dependency list. Windows x64 ZIP publication continues; Mac is
compiled for compatibility only. CI signing, timestamping, tests and attestations
remain mandatory. `dev/windows-scroll-benchmark.py` measures the native software
renderer on games before release and exercises the signed binary in Windows CI.

## Stable 0.3.1

The requested maintenance release keeps the fast compiler profile and Windows x64
ZIP distribution. It adds vwork database compaction in the native UI. Mac is
compiled for compatibility; its release job remains disabled for this release.
Signing, hosted Windows tests, native acceptance and provenance remain mandatory.

## Stable 0.3.0

The user authorized a stable 0.3.0 release with the virtual-workspace feature.
It retains the fast development build profile: stability is independent of
compiler optimization. CI signs, verifies, attests and publishes the Windows
x64 ZIP as a normal latest release. The Mac build is checked but no Mac release
binary is published for 0.3.0. All Rust workspace test executables, including
the storage-neutral provider tests, run on Windows CI.

## Official 0.2.0

Sean explicitly authorized the official **0.2.0** build with optimization and
crash symbols. `cargo build --profile official` selects `opt-level=1`, `debug=2`,
`split-debuginfo="packed"`, `lto="off"`, `strip="none"`, 256 codegen units and
incremental compilation. Build scripts/proc macros retain fast settings. Use
`"off"` because Cargo's `lto=false` can still perform local ThinLTO at nonzero
optimization levels. Other/default build profiles and prereleases stay fast;
new stable version optimizations require explicit authorization.

The v0.2.0+build.1 tag publishes a normal GitHub release marked latest.
The +build.1 suffix identifies a packaging correction, not a prerelease; the
application version is 0.2.0. The original failed v0.2.0 tag is retained. CI chooses the
profile from the version and verifies the declared settings, source and input
hashes before signing. Application filenames omit `-fast` for this release.
Separate `fastrock-0.2.0-windows-x64-symbols.zip` and
`fastrock-0.2.0-macos-arm64-symbols.zip` contain full symbols plus `SYMBOLS.json`.
They have checksums and attestations alongside the application packages.
Windows CodeView GUID/age must match the PDB; Mac Mach-O UUID must match the
dSYM before publication. Missing or mismatched symbols fail the release.

For Windows crash dumps, extract this release's PDB alongside the matching
`fastrock.exe`, or add its directory to WinDbg's symbol search path. In WinDbg,
`.sympath+ C:\path\to\symbols`, `.reload /f fastrock.exe`, and `!analyze -v`
load the matching symbols and inspect the dump. Symbols cover Fastrock and
compiled Rust dependencies; Windows system symbols are separate. Build-source
paths in the PDB can be mapped to a checkout of the `source_commit` recorded in
`SYMBOLS.json`.

For Mac crash reports, preserve the matching `fastrock.dSYM` and executable.
`dwarfdump --uuid` checks their match. LLDB can load the executable and use
`target symbols add /path/to/fastrock.dSYM`; `atos` can symbolicate a report's
addresses using its image load address and the matching dSYM DWARF file.
Optimization can inline functions or eliminate local variables even with full
debug information. No stripped/optimized symbol substitute is generated.

## Current prerelease workflow

Commit and push main, then push the matching prerelease tag. Do not create PRs
or publish locally built assets. For 0.4.0, `.github/workflows/release.yml` builds
both platforms, tests/signs/verifies/attests the Windows x64 ZIP and publishes it.
Mac is compile-only. Tags match Cargo.toml/Cargo.lock; no force pushes or asset
replacement. Existing releases retain their own compiler/distribution policy.

Use `python3 dev/check-build-policy.py` and `cargo build --locked --bin fastrock`.
Mac-to-Windows compilation uses `cargo xwin build --locked --target
x86_64-pc-windows-msvc --bin fastrock`. The software renderer avoids a second GPU
stack. Goose/vwork are embedded pinned dependencies; no installed backend is
required. Application/dependency opt-level is 2, build-script opt-level is 0,
LTO is off, debug info is off, codegen units are 256, incremental is enabled and
stripping is disabled. Environment overrides cannot alter the declared policy.

The temporary Mac build runner uses the persistent target cache, compiles each
platform and Windows test executables, and uploads binaries/receipts without
compressing the multi-GB incremental cache. It runs no tests or GUI. Start only
the build runner for 0.4.0 after pushing its trusted tag:

```sh
python3 scripts/start-release-runner.py build
```

It accepts one trusted release job and removes its registration afterward.
The separate signing runner is only needed for historical Mac-publishing releases;
0.4.0 must not start it. Release source must be on main; PR jobs cannot use these
runners. Preserve active incremental caches and release evidence.

Windows verifies input hashes/source/run, executes Rust and policy/watchdog tests,
uses Azure OIDC signing with SHA-256 and an RFC 3161 timestamp, and verifies the
configured publisher. Embedded Goose/vwork, Rally, selection, scrolling, search,
multiwindow navigation and recovery fixtures run on the exact signed executable.
All provider/Rally calls are loopback fixtures with isolated configuration.
Hosted `--ci` Rally moves use deterministic callbacks; games also supports the
physical mouse-drag fixture. Receipts record each fixture's scope.

Packaging includes BUILD.json, licenses, source pins, signing evidence, checksums
and GitHub attestations bound to the exact source/tag/workflow. No unsigned
fallback or replacement of published asset bytes is permitted.

Before release, run the full-scale comparison on games using
`dev/windows-scale-benchmark.py` and the standalone embedded-Goose seed fixture.
`dev/games-benchmark-monitor.py` supplies a live read-only hypervisor-memory
heartbeat. Native job limits cover only the fixture-owned process tree and stay
below both 32 GB and observed host/guest headroom. Missing/stale monitoring stops
the benchmark; aborts reduce the next workload tenfold. Preserve receipts and
state which workload completed. This benchmark controller does not run Fastrock
or tests on the Mac.

Check `df -h` on the Mac and `Get-PSDrive C` on games before larger builds. Clean
only identified inactive regenerable outputs when needed. Never stop VMs or
unrelated compilers.
