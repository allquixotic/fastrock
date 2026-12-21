# Fastrock Rust / Slint port

Based on allquixotic/codex-gui; upstream identity in codex-gui-base.json.
Preserve upstream conversation features, Slint patches, licenses and attribution.
All newly written UI must use native Slint controls/layouts; no canvas renderer.
0.4.0 authorization, 2026-10-29: embed unmodified stable Goose and vwork in
Fastrock; no installed backend, external core service, or Codex connection.
Configured extensions, hooks, credential helpers and user/LLM tools may spawn
processes. Use supported Goose APIs; report upstream blockers, never fork Goose.
Preserve Goose configuration/credential entries; support Bedrock, direct OpenAI
and direct Anthropic, tools/hooks/recipes/code mode. Exclude local inference,
voice, remote agent servers and all T3 quota-related features.
Required routes: Bedrock Runtime OpenAI GPT-6.1 Sol/GPT-6 Luna and Bedrock
Anthropic Claude Opus 5.5 with US cross-region inference. Preserve working routes;
reasoning choices follow Goose, including custom saved values if supported.
Port pinned stable T3 UI/orchestration into native Slint/Rust. Include scheduling,
isolated child vwork workspaces, explicit merge, durable queues and recovery.
Restart restores drafts/history without review or Resume; interrupted tools fail, never replay.
Projects represent repositories. Permanent Rally virtual project contains
closable horizontal document tabs/boards without conversation binding. Retain
on-demand temporary Rally assistance and human Apply. Web previews use browser.
Close last window to tray; explicit Quit stops work and exits.
Vwork exclusively owns its store in-process; preserve compressed virtual source,
leases, revision guards and hooks. Search keeps one compressed compaction-length
summary per conversation in the same redb, replaced after each completed user
turn; backfill one current summary per old Goose conversation. Search is local,
case-insensitive substring first then bounded parallel fuzzy search. Cheap model:
explicit profile, else Bedrock GPT-6 Luna; unavailable means text search only.
Codex conversation files stay untouched and disappear from the UI.
Authorized 2026-10-29: application/dependencies opt-level=2, lto="off" including
local ThinLTO, debug=0, 256 codegen units, incremental, no stripping/packing.
Build scripts stay unoptimized. 2026-10-30 supersedes milestone publication:
no further released binaries until the complete spec is implemented and verified
as a release candidate. Continue source commits/pushes and local fixture builds;
do not tag/publish incomplete milestones. Final release requires full acceptance.
Windows x64 ZIP only; Mac compile only.
Benchmark on games before releases: 1,000 conversations, eight streaming agents,
10,000-message history against 0.3.x. Stop test at 32 GB process memory, then
reduce workload tenfold; monitor host/guest headroom and preserve VM availability.
Stable 0.3.0 and 0.3.1 are explicitly authorized with the existing fast profile and Windows
x64 ZIP publication only; compile Mac for compatibility but skip its release job.
Explicit exception: official 0.2.0 uses profile official, opt-level=1, debug=2,
packed PDB/dSYM symbols, lto="off", no stripping; keep 256 codegen units and
incremental builds. Publish matching verified symbol archives with the release.
Always commit, push to main and release through CI; never create PRs.
Release assets must be built, signed, verified and published by CI. Include Windows
Authenticode/timestamping and Mac Developer ID/notarization/stapling; no unsigned
fallback. Temporary Mac runners handle trusted release tags only and run no GUI.
Windows x64 first; macOS supported. Never launch GUI/tests on Sean's Mac.
Use games via `ssh games`; read C:\Users\SeanMcNamara\AGENTS.md first.
Keep network, filesystem and keyring I/O off Slint's UI thread.
Tokens only in OS credential vaults; preserve legacy fastrock service/endpoint keys.
Use local HTTP/process fixtures for tests. Never perform real Rally writes in tests.
Preserve existing Git history/unrelated changes; no force pushes.
Use supported RTK filters when useful; exact-output commands run directly.
Agentlocks retired. Delegate only when requested; one writer per shared file.
Check Mac and games free space before builds. If low, remove only identified stale,
regenerable build outputs; preserve active incremental caches and release evidence.
Migration acceptance checklist: docs/RALLY-INVENTORY.md. SPEC.md tracks work.
2026-11-04 storage authorization supersedes redb/application compression clauses:
Fjall latest stable, configured LZ4, concurrent optimistic writers; application
Git deltas only. Preserve redb during automatic/manual validated migration with
native progress UI; preserve deduplication, revisions, leases and history.

2026-11-04: user explicitly authorizes stable 0.4.1. Ordinary Fjall writes may
remain buffered for up to 60 seconds; explicit saves/recovery intents and clean
shutdown sync first. Keep CI signing/verification and games memory guards.

2026-11-09: user explicitly authorizes stable Fastrock 0.4.2 for the vwork
performance fixes, Windows x64 ZIP via GitHub Actions after verification.

2026-11-09: user explicitly authorizes stable Fastrock 0.4.3 to fix the confirmed
Slint/AccessKit focus crash, Windows x64 ZIP via GitHub Actions after verification.

2026-11-09: user explicitly authorizes stable Fastrock 0.5.0, latest direct
dependencies including unmodified Goose 1.58.0, native context report/viewer and
opt-in collapse-thinking setting. Windows x64 ZIP via signed CI after verification.

2026-11-10: user explicitly authorizes stable Fastrock 0.5.1. Remove conversation
recovery review/Resume; settle interrupted tools as failed without replay. Persist
composer drafts and undo/redo across crashes. Signed Windows x64 ZIP through CI
after full verification; Mac compile-only and games memory guards retained.

2026-11-13: user explicitly authorizes stable Fastrock 0.5.2 for the vwork
temporary-copy fix: shared history packs, single-file refs, recorded file
metadata, pooled trees and rename release. Commit to main, micro version bump,
signed Windows x64 ZIP through CI. Games VMs were stopped: no games benchmark
or native acceptance is claimed for this release; Windows evidence is upstream
vwork CI and the signed-release Windows test job. Mac compile-only retained.

2026-11-16: user explicitly authorizes stable Fastrock 0.5.3: same as 0.5.2,
with unmodified upstream Goose 1.59.2. Commit to main and release the signed
Windows x64 ZIP through CI after verification. Retain 0.5.2's verification scope
while games is stopped; Mac compile-only.
User's same-session Windows/AVD draft-save error report also authorizes repairing
atomic draft persistence in 0.5.3, with Windows lock/readonly regressions.

2026-11-17: user explicitly authorizes stable Fastrock 0.5.4 with MAI Code 2
Flash through a Microsoft Foundry project using Azure CLI SSO. Microsoft
documents only Flash for Foundry API access at launch. Signed Windows x64 ZIP
through CI after verification, Mac compile-only.
Same-session follow-up adds GPT-6.2 Sol and GPT-6.2 Astra via Amazon Bedrock.

2026-11-18: user explicitly authorizes stable Fastrock 0.5.5 for manual
reasoning effort when a Bedrock profile has no usable choices. Preserve
profile IDs and use unmodified Goose. Signed Windows x64 ZIP through CI
after verification, Mac compile-only, games benchmark and memory guards retained.

2026-11-20: user authorizes stable Fastrock 0.5.6 with unmodified Goose 1.60.2
and the local GPT-6.2 Sol/Astra working instructions. Verify on games with
memory guards, compile Mac, and publish the signed Windows x64 ZIP through CI.

2026-11-25: user authorizes stable Fastrock 0.5.7 for pasted image delivery.
Publish the signed Windows x64 ZIP through CI after guarded games verification.
Mac compile-only.

2026-11-25: user authorizes stable Fastrock 0.5.8 with unmodified Goose 1.61.0.
Verify on games under the existing memory guards. Release the signed Windows x64
ZIP through CI. Mac compile-only.

2026-11-25: user authorizes stable Fastrock 0.5.9 for high-contrast text
selection across conversations and text inputs. Verify on games under the
existing memory guards. Release the signed Windows x64 ZIP through CI.
Mac compile-only.

2026-12-08: user authorizes stable Fastrock 0.5.10 with the latest released
Goose, updated direct Cargo dependencies and the latest Rust nightly. Verify
on games with memory guards. Publish the signed Windows x64 ZIP through CI.
Mac compile-only.

2026-12-09: user authorizes stable Fastrock 0.5.11 to restore Copy Link
in conversation context menus. Verify on games and publish the signed Windows
x64 ZIP through CI. Mac compile-only.
For 0.5.11 the user waived further local checks and the games benchmark. Publish through the signed Windows release workflow.

2026-12-14: user authorizes stable Fastrock 0.5.12 with the latest released
Goose and direct dependencies, plus GPT-6.3 Astra with High reasoning by
default. Verify on games under memory guards and publish the signed Windows
x64 ZIP through CI. Mac compile-only.

2026-12-21: user authorizes stable Fastrock 0.5.13 with the latest released
Goose and direct dependencies. Verify on games with memory guards, compile
macOS for compatibility and publish the signed Windows x64 ZIP through CI.
