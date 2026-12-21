# SPEC

## §G GOAL
Fastrock 0.4.0: stable T3 UI/orchestration in native Slint/Rust, unmodified embedded Goose, embedded compressed vwork and full Rally support.
Broader GUI contract: repository `GUI.md`.

## §C CONSTRAINTS
- 2026-11-25 stable 0.5.8 authorized with unmodified Goose 1.61.0. Signed Windows x64 ZIP through CI, Mac compile-only, guarded games comparison.
- 2026-11-25 stable 0.5.7 authorized for pasted images. Signed Windows x64 ZIP through CI, Mac compile-only, guarded games comparison.
- 2026-11-20 stable 0.5.6 authorized with unmodified Goose 1.60.2 and GPT-6.2 model tuning. Signed Windows x64 ZIP through CI, Mac compile-only, guarded games verification.
- 2026-11-18 explicit stable 0.5.5 authorized: restore editable Bedrock effort for inference profiles, signed Windows x64 CI release, guarded games benchmark, and Mac compile-only.
- 2026-11-17 explicit stable 0.5.4 authorized: MAI Code 2 Flash through Foundry project with Azure CLI SSO plus GPT-6.2 Sol and GPT-6.2 Astra through Bedrock; signed Windows x64 CI release and Mac compile-only.
- 2026-11-16 explicit stable 0.5.3 authorized: same as 0.5.2, unmodified upstream Goose 1.59.2 at `9da692fde8ac69ec385b5e7d68b92cc7101a509a`; retain vwork 0.4.2. Follow-up Windows/AVD open-draft save failure repair included. Commit/push main, signed Windows x64 ZIP through CI after verification; Mac compile-only. Games stopped; retain 0.5.2 verification scope without claiming games acceptance or benchmark.
- 2026-11-13 explicit stable 0.5.2 authorized: embedded vwork 0.4.2 prices temporary copies by change (shared history packs by hard link, packed refs, metadata-filled index, pooled trees, rename release). Commit to main, micro bump, signed Windows x64 ZIP through CI; Mac compile-only. Games VMs stopped: no games benchmark or native acceptance claimed; Windows evidence is upstream Windows CI plus the signed-release Windows test job.
- 2026-11-10 explicit stable 0.5.1 authorized: remove conversation recovery review/Resume; fail interrupted tools through unchanged Goose public storage, preserve history without replay. Persist composer text/cursor/undo/redo; ordinary Send activates saved chats. Supersedes earlier conversation Resume/review clauses (schedules and storage migration retain their own pause controls). Signed Windows x64 ZIP, full games acceptance/scale and Mac compile-only.
- 2026-11-09 explicit stable 0.5.0 authorized: latest direct dependencies, unmodified Goose 1.58.0, native context report/viewer and opt-in collapse-thinking preference. Windows x64 ZIP through signed CI; games acceptance/scale guards and Mac compile-only retained.
- 2026-11-04 explicit stable 0.4.1 release authorized: ordinary Fjall changes buffered in RAM, OS flush in background, permanent journal target within 60s; explicit saves/recovery intents/shutdown sync before success. Tests/signing/benchmark gates retained; private live-profile feedback remains unavailable, not a new publication gate for this authorized version.
- 2026-11-04: latest stable Fjall 3.1.13 replaces vwork redb; configure LZ4 in engine, no direct entropy compression in Fastrock/vwork except legacy migration decoding. Git delta support, shared immutable objects, independent workspace/conversation transaction keys. Automatic preserved-source migration, native progress, explicit migration menu; no source loss or silent overwrite.
- Fastrock derives from pinned allquixotic/codex-gui; Apache-2.0 and Slint attribution preserved.
- 2026-10-29 authorization supersedes external-backend rules: Goose/vwork/core orchestration in-process; configured MCPs/hooks/credential helpers and user/LLM tools may spawn. No Goose fork, Codex backend or remote agent servers.
- Preserve Goose configuration/OS credentials. Bedrock/direct OpenAI/direct Anthropic, tools/hooks/recipes/code mode; no local inference or voice. Required model routes block final release; unsupported effort levels do not.
- Application/dependencies opt=2, debug=0, LTO="off" including local ThinLTO, 256 codegen units, incremental, no stripping/packing; build scripts opt=0. Explicit 2026-10-29 authorization.
- Native Slint controls/layouts. Repository projects; permanent Rally virtual project, closable horizontal documents/boards, no conversation binding. On-demand temporary Rally assistant retains human Apply.
- All applicable stable T3 features including scheduling; exclude every quota feature. Native diff/review/files/terminal/palette/checkpoints; browser web previews.
- Exclusive embedded vwork ownership; no standalone-client compatibility requirement. Preserve existing stores, compressed source, tool leases, hooks, revisions and explicit exports.
- Close-to-tray; explicit Quit stops work. Restart restores drafts/queues but requires Resume; no uncertain tool replay. Isolated delegated workspaces; explicit integration.
- Named independent provider/endpoint/AWS profile/region/credential/model/effort profiles where unchanged Goose permits. Display supported reasoning levels; accept custom saved levels only through supported Goose APIs.
- Codex histories untouched on disk, absent from UI. Goose history retained; one current search summary backfilled per existing conversation.
- One latest compaction-length keyword-focused summary per conversation; each completed user-facing turn replaces it asynchronously. Compressed summary shares vwork redb; no historical summaries; original conversation retained. Settings identify cheap profile, else Bedrock GPT-6 Luna; unavailable means deterministic search only.
- 2026-11-03 memory authorization: conservative automatic learning after completed turns, bounded recall, idle maintenance in vwork redb; vwork may change, Goose remains unchanged. User accepts model-initiated in-process recall tool instead of unsupported transient ACP injection; learning must yield to foreground work.
- 2026-11-03 user authorizes next memory release candidate, 0.4.0-rc.10, through the configured signed GitHub Actions pipeline.
- Search performs immediate case-insensitive title/current-summary matching, then bounded multithreaded fuzzy search over current summaries. No model call per query; cancel obsolete searches.
- Track Mac/games free space; clean identified stale build junk only when needed.
- Native Slint 1.19.1; bound transcript memory; no idle repaint polling.
- 2026-10-30 supersedes milestone publication: no further 0.4.0 binaries published before feature-complete, verified release-candidate readiness. Source commits/pushes and local fixture builds continue. Signed Windows x64 ZIP via CI; Mac compile only. Final requires full acceptance; prior releases historical.
- Commit/push main directly; no draft PR workflow. CI builds/signs/verifies/publishes releases with persistent incremental caches; no unsigned fallback.
- Never run GUI tests or launch this project's GUI on Sean's Mac unless the user explicitly says "test the GUI on this Mac"; use Windows hosts.
- Publish only after development verification passes. Explicit 0.2.0 exception: official profile optimizes at level 1 with full debug info, packed symbols, LTO off; fast defaults remain.
- Stable 0.3.0 is authorized with the fast profile and Windows x64 ZIP publication only; compile the Mac build but do not publish it.
- Verify GitHub asset digest before deleting local build outputs.
- Games benchmark: 1,000 stored conversations, eight active streams, 10,000-message conversation; compare 0.3.x memory/scroll/switch latency. Stop fixture process at 32,000,000,000 bytes, reduce workload tenfold; low host/guest headroom also stops tests. Never risk host OOM.

- 2026-12-08 authorization: 0.5.10, unmodified latest released Goose, refresh direct Cargo dependencies, pin newest Rust nightly. Windows guarded acceptance and signed x64 ZIP through CI. Mac compile only.
- 2026-12-09 authorization: release 0.5.11 for transcript Copy Link. Publish the signed Windows x64 ZIP through CI. The user waived remaining local verification for this release. macOS compile only.
- 2026-12-14 authorization for 0.5.12 covers Goose, direct dependencies and GPT-6.3 Astra with High reasoning by default. Retain guarded games acceptance and signed Windows x64 CI publication.
- 2026-12-21 authorization for 0.5.13 covers the latest stable Goose and direct dependencies. Verify on games with memory guards, compile macOS and publish the signed Windows x64 ZIP through CI.

## §I INTERFACES
- I.scroll: wheel, scrollbar, Jump to latest in conversation pane.
- I.paint: Windows restore, remote desktop exposure, existing redraw events.
- I.questions: synchronous server-request forms; asynchronous message forms and ordinary send/steer/queue replies.
- I.speed: provider-catalog speed picker; thread/settings/update and turn/start.
- I.summaries: sidebar titles/tooltips, resize handle; GUI-only persistent cache, ephemeral fast-model requests.
- I.distribution: Azure Authenticode, Developer ID Application, Apple notarization/stapling, GitHub artifact attestations.
- I.links: glyph hover, Copy link, Open in browser, Open file.
- I.goose: embedded stable Goose public Rust APIs; session lifecycle/streaming/permissions/profiles/extensions, no HTTP/stdio hop to external Goose.
- I.vwork: embedded vwork Engine and public tool API, exclusive existing redb owner; workspace browser/editor/compaction and compressed current search summaries share database.
- I.orchestration: persistent threads/runs/queues/lineage/mailboxes/schedules; delegate/message/wait/interrupt/fork/model switch/explicit merge/recovery; no quota features.
- I.search: immediate deterministic substring plus bounded parallel fuzzy search; background cheap-model current-summary replacement and backfill.
- I.memory: completed-turn learning, bounded in-process recall tool, compressed facts/tombstones, native memory controls.
- I.checkpoints: per-turn/manual snapshots, native file review, guarded file restore and Goose conversation rewind; retained interrupted-restore backup, current state kept automatically.
- I.lifecycle: close-to-tray, explicit Quit, restart drafts/undo and safe cancellation.
- I.context: native context-window report/viewer using unchanged Goose public ACP APIs, explicit read-only refresh.
- I.composer-history: native Undo/Redo menu and Ctrl/Cmd+Z, Ctrl+Y/Cmd+Shift+Z; per-chat durable delta history and cursor.
- I.thinking: GUI-only collapse-thinking default, native settings and per-block expansion.

## §R REFERENCES
R1: T3 Code v0.1.5, 6d450a4284852af137b2f3407fddd89eb76e7644; UI/orchestration-v2 reference, MIT attribution; https://github.com/pingdotgg/t3code/releases/tag/v0.1.5.
R2: Goose v1.57.0, 30bba95105e59bc3e7df624cf6b4d433690cfe12; unmodified public Agent/extension APIs; https://github.com/aaif-goose/goose/releases/tag/v1.57.0.
R3: Ghostty v1.4.0, 83fb95624b0439ee660c2679b43b38c8b63769cd; idle incremental LZ4 page compression/on-demand restoration; Windows requires portable adaptation; https://github.com/ghostty-org/ghostty/blob/v1.4.0/src/terminal/compress/Page.zig.
R5: vwork 0.3.4, c53cea4879bc0e12735ae1c89bd7d5ca3e9b1910; public Engine/protocol, redb 4.4, zstd level/config retained; https://github.com/allquixotic/vwork.
R6: Goose 1.57.0 hooks accept command actions only; Agent hook manager is private. Authorized hook exception permits Fastrock helper mode using vwork protocol::hook, no separate vwork install.
R7: Goose Bedrock construction uses process-global config/environment; independent concurrent AWS credential/region profiles need a supported upstream API. ACP supports upstream effort values, not arbitrary custom strings. User authorizes fixture-only development and will validate live profiles on own machine.
R8: Goose 1.57.0 public secret setters can fall back to plaintext files; no public vault-only writer. Named OpenAI/Anthropic profiles instead use its public declarative command-auth API and Fastrock’s bundled OS-vault helper; original credential entries remain unchanged.
R4: AWS Runtime supports Converse/InvokeModel and OpenAI-compatible APIs; Runtime/Mantle routes differ; exact model/profile must preserve installed working configuration; https://docs.aws.amazon.com/bedrock/latest/userguide/endpoints.html.

R9: AWS Bedrock GPT-6.1 Sol/GPT-6 Astra model cards: Standard/Ultrafast via Responses; GPT-6 Luna/GPT-6 Sol Standard only; no Fast/Priority. https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-1-sol.html and model-card-openai-gpt-6-luna.html. Goose public SessionManager ModelConfig.request_params supports service_tier without patches.

R10: Microsoft MAI Code 2 model card documents Foundry Responses API for Flash (limited-access preview) and lists both models in Copilot. https://microsoft.ai/pdf/MAI-Code-2-And-MAI-Code-2-Flash-Model-Card.pdf?v=2. Foundry project Responses route and Entra audience: https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api.

R11: AWS announced GPT-6.2 Sol and Astra GA on 2026-11-17 and documents Astra Ultrafast in launch announcement; launch detail lacks model/region/API matrix. Use exact account-visible IDs and existing Bedrock endpoints; no new region/speed claims. https://aws.amazon.com/about-aws/whats-new/2026/11/openai-gpt-6-2-astra-sol-amazon-bedrock/.

## §V INVARIANTS
V1–V14 retain the imported upstream behavior/history. V10 describes its historical signed distributions; current Fastrock prereleases follow V15/V22.
V1: Upward user scroll ! detach tail-following before virtual row measurement; small idle scroll ! persist; automatic height/offset adjustment ! preserve live tail following.
V2: Lost Windows surface pixels ! repaint next frame without resize; idle ! schedule no polling frames.
V3: Link hit ! match shaped glyph and clipping; wrapped web/file links ! retain exact destination. Right press ! capture destination before native popup, independent of hover. Verify menu presence, activation and clipboard on Windows; plain text ! clear previous link.
V4: Copy/tooltip ! preserve file line and resolve relative path; browser action ! encode file URL.

V5: Speed choices and actual request tiers ! follow provider catalog and feature requirements; Standard ! send explicit default; model switch ! reset unsupported tier; resume/fork ! preserve reported tier.

V6: Async questions ! show choices + free text; no send before Submit; exact message/index reply identity; turn end ! retain unanswered fields; rejected send ! preserve drafts; history replay ! deduplicate; transcript ! render question once.

V7: Purpose inference ! consume only completed user requests, never assistant/tool context; one turn ! return title + plain-text tooltip; completed request ! also satisfy initial cache-missing scheduling; ephemeral ! no listed thread/rollout; fast model failure ! retry normal model.

V8: Cache ! survive restart under resolved CODEX_HOME; any manual rename ! permanently protect title; tooltip ! remain generated; resize ! debounce ten seconds, visible rows only, cached tooltips only; title ! fit actual row without ellipses; stale result ! never replace newer context/width/name.

V9: Conversation selection ! match rendered rich/plain glyphs and UTF-8 graphemes; pointer drag + Shift/arrows ! select; Ctrl/Cmd+C and menu Copy ! selected plain text; links and markdown ! preserve; tab change ! clear; selected scene ! remain bounded.

V10: Mac native payload ! contain arm64 + x86_64 slices, verified by actual Apple tools before signing; dynamic dependencies ! Apple system libraries only. Release ! sign every native payload with expected identity + secure timestamp; Mac ! harden runtime, restrict V8 entitlements to code-mode helper; execute IPC on both slices, staple accepted app before DMG construction, accept both Apple logs, validate DMG + mounted app. Attestation ! bind final package bytes to exact successful source/workflow; temporary Mac runner ! manual main only, no GUI, remove after job.

V11: Composer Enter ! queue after entire active turn; Shift+Enter ! steer as soon as possible; Alt+Enter ! newline; explicit Queue and Steer coexist while busy; per-message intent ! survive startup and image preparation.

V12: Every sidebar tooltip ! remain fully inside conversation-pane bounds at all window sizes and pointer positions; wrapped text ! remain readable without blocking sidebar rows. Generated titles ! use natural spaced words, representative font-width budget and measured final fit without ellipses. Tooltip purpose ! directly describe work, never narrate the requester.

V13: Viewing/resuming/reading ! never advance thread activity; user/agent/tool changes ! advance it. Read state ! persist independently of activity; blue filled ! unread or running, empty ! visited/read idle, absent ! unvisited idle, warning ! needs input, red ! failure.

V14: Pending-message pencil ! edit or delete local unsent input and server queue entries; preserve non-text attachments; queue update/delete ! atomic backend boundary; consumed input ! never silently rewrite history; failed/racing edits ! retain draft.

V15: Default dev/release/test application ! opt-level=0, debug=0, LTO="off", codegen-units=256; explicit rendering/text dependency allowlist ! opt=2 only; build scripts/CI ! no environment overrides. Verify: dev/check-build-policy.py.
V16: Startup ! launch installed external Codex after first frame; inherited env/config; process cancellation/restart/disconnect ! retain unsent drafts. Verify: transport::tests plus Windows mock-process smoke.
V17: Rally tokens ! OS vault only, no logs/prompts/settings; refs ! same-origin WSAPI; HTTP ! loopback only; mutation ! never auto-retry. Verify: rally::client::tests.
V18: Query/search/filter/preset/types/export ! retain selected scope, paging and loaded-only totals; metadata ! per-workspace/type. Verify: rally::view::tests and fixture integration.
V19: Writes ! review/revision/scope guards; dirty/conflict drafts retained; batch failure ! exact completed count; no claimed atomic transaction. Verify: rally::editor::tests, rally::assistant::tests.
V20: Every inventory capability R01–R22 ! Rust implementation plus named fixture/Windows evidence before marked complete; native Slint UI only. Verify: docs/RALLY-INVENTORY.md ledger and dev/windows-rally-smoke.py.
V21: Personal settings/views/session ! migrate legacy names and independent snapshots; vault service ! fastrock. Verify: rally::store::tests.
V22: Windows prerelease ! fast profile, exact source/asset metadata; tests ! fixture-only, software renderer; Mac GUI ! never launched. Verify: workflow/policy audit and Windows smoke.
V23: Release ! commit/push main, tag, CI only; exact source/run/unsigned input hashes verified before signing; Windows ! expected publisher + RFC3161 timestamp + fixture acceptance of signed bytes; Mac ! pinned Developer ID + Accepted app/DMG logs + stapling + Gatekeeper including mounted app. Cache ! persistent, no per-release archive wait; no PR. Verify: release.yml, signing receipts and GitHub attestations.
V24: Rally AttributeDefinition AllowedValues ! preserve all enum choices with shared literal "null", JSON null or absent refs; complete first unpaged catalog ! normalize StartIndex=0. Persisted duplicate identities and partial/unexpected pages ! still fail closed. Verify: rally::client::tests::v24_* and realistic Windows metadata fixture; Broadcom KB 57584.

V25: Explicit stable 0.2.0 ! official profile opt=1, debug=2, packed symbols, LTO="off" (including local ThinLTO), strip=none, 256 codegen units, incremental; build scripts ! fast. Stable tag ! GitHub official/latest release, matching PDB GUID/age and dSYM UUID, symbol archives with hashes/source/run/attestations. Prereleases ! retain V15/V22. Verify: dev/test-release-policy.py, CI receipts, native signed Windows fixture and symbol checks.

V26: Default ! one installed Goose ACP process; concurrent sessions ! independent prompt/cancel/permission routing; prompt ! no short RPC deadline; shutdown/disconnect ! stop owned tasks/process and retain drafts. No Goose dependencies. Verify: goose::tests::concurrent_sessions_and_cancel, goose::tests::disconnect_fails_pending, build policy.
V27: ACP history/config/permissions ! server capabilities and values; session IDs ! backend namespace; missing feature ! explicit error, never fabricated success; unknown notifications ! tolerated. Rally tools ! scoped loopback MCP bridge, no credentials, human Apply unchanged. Verify: goose::tests and dev/windows-goose-smoke.py.
V28: Virtual controls ! absent without configured vwork; multiple stores/repos/workspaces, bounded lists and UTF-8 editor. IO ! background tasks. Saved bytes/mode ! retained, revision conflict/stale callbacks/config removal ! preserve drafts. Extension rename ! stable store identity. Daemon credentials ! never GUI/log/persistence. Verify: virtual_workspaces::browser_tests and fastrock-workspaces HTTP/config fixtures.
V29: Stable 0.3.0 ! GitHub non-prerelease/latest, retained fast profile, signed/verified/attested Windows ZIP. Provider and app tests ! run on Windows; no Mac GUI or release binary. Verify: release_config, CI receipts and public downloads.
V30: Vwork compaction UI ! selected store only, native menu/button, background authenticated daemon call; progress/outcome ! accurate; drafts/provider-removal guards preserved; no direct DB access or daemon restart. Verify: virtual_workspaces::browser_tests::v30_compaction_preserves_drafts, provider HTTP fixtures, Windows vwork smoke.

V31: Windows software frames ! retain private framebuffer; unchanged scene ! no rerasterization; every existing redraw ! fully restore presentation pixels despite false buffer age; resize/scale/recreation ! correct; idle ! no polling. Verify: window_runtime::tests and games scroll/recovery fixture.
V32: Large transcript tables/tool output/diffs ! bounded rows in native ListView; shared column widths, source order, copy, links, expand/collapse ! preserved. Verify: transcript virtualization tests and games fixtures.
V33: 0.3.2 ! games before/after frame timing with same fixture, Windows tests, Mac compile, signed/verified CI Windows ZIP. Rendering optimization ! exact dependency receipt, LTO off.
V34: Installed-Goose timing ! isolated config/local provider, successful extension activation and observed MCP initialization; unknown fixture RPC ! method-not-found; replay timing ! matching session text events. Reload tool catalog may be cached. Verify: dev/windows-goose-benchmark.py on games.

V35: Shared vwork MCP ! 127.0.0.1 listeners only; authenticated daemon, exact Host, no Origin/proxy/redirect; preserve per-request workspace, installed tools, timeout, restricted-session boundaries and restart recovery; warm conversation open ! zero vwork client spawns. Custom transports retain stdio. Verify: v35 fixtures + installed stack on games.
V36: Compact ! entire selected redb, independent of workspace/catalog selection; multiple stores ! explicit selector; drafts and stale-response guards preserved. Verify: v36 browser fixture + Windows native smoke.
V37: Conversation selection ! accept drags beginning in adjacent horizontal padding, preserve shaped offsets, links, keyboard and Copy; expanded tool/command details ! selectable full arguments/command and visible results, including no-output calls; Copy All ! retain complete details across virtual chunks. Verify: v37 render regressions and dev/windows-selection-smoke.py on games/CI.

0.4.0 overrides conflicting historical transport/storage/build/summary/distribution clauses in V7/V8/V15/V16/V22/V26–V30/V33–V35. Other correctness and attribution requirements remain.
V38: Core ! one process, unmodified pinned Goose/public APIs plus vwork; no external Goose/Codex/vwork dependency or loopback core-service hop. Configured tool/extension/hook/credential subprocesses allowed. Verify: embedded backend/provider/extension fixtures and process-tree smoke.
V39: Required Bedrock Runtime Sol/Luna and US cross-region Bedrock Opus routes ! preserve configured IDs/endpoints/auth; explicit model IDs ! accepted through public Goose model-switch API independent of catalog coverage; effort values ! Goose-supported/custom-public-API only; profiles ! isolated concurrently; no secret logging. Verify: route/request-body/stream/tool/cancel/resume fixtures, explicit-model/default-effort fixture, controlled working-profile smoke.
V40: Vwork ! single embedded Engine, completed database close before next owner opens, preserved source compression/revision/lease/compaction behavior. Summary ! same redb, atomic replace by monotonically newer completed turn; no summary history or secret material. Verify: embedded store reopen/conflict/summary-replacement/stale-generation tests and v40_reopen_waits_until_previous_owner_has_closed.
V41: Orchestration ! durable queues/lineage/messages/schedules, isolated child workspaces, explicit merge; restart ! awaiting Resume, uncertain tools ! never automatically replay. No quota feature. Verify: orchestration lifecycle/crash recovery/delegation/schedule fixtures.
V42: T3 visual/interaction parity ! native Slint; project ! repository with workspace-bound chats; Rally project ! permanent, independent closable docs/boards, no conversation context. Last closed Rally document ! release retained row/card/editor/assistant models. Rally assistant ! temporary/on-demand/human Apply. Web previews ! system browser. Verify: native games UI fixtures plus Rally inventory.
V43: Huge history ! lossless compressed cold pages, bounded resident/render caches, asynchronous prefetch/restore, stable anchors/selection/copy/export; no whole-history layout or UI-thread IO. Verify: compressed-history roundtrip/random-jump/selection/stream-boundary fixtures.
V44: Search ! deterministic local immediate case-insensitive title/summary matches, bounded parallel fuzzy continuation and cancellation. Every user-facing completed turn ! cheap-model compaction-length keyword summary replaces old summary off UI thread; no recursive summarizing of summary jobs. Backfill ! one latest per old Goose conversation. Cheap profile visible; no expensive fallback. Verify: search ordering/cancellation/budget and summary scheduling/replacement/backfill fixtures.
V45: Games workload ! 1,000 threads/eight streams/10,000 messages; benchmark watchdog stops fixture at 32 GB process memory or inadequate host/guest headroom, records abort, retries at tenfold lower scale. Kernel memory cap ! include owned child processes; unavailable/stale host monitoring ! fail closed. Never terminate unrelated app/VM or exhaust host. Verify: watchdog fixtures and measured games comparison.
V46: 0.4.0 application/dependencies ! opt=2, debug=0, LTO="off", 256 codegen units, incremental, no strip; Windows signed CI ZIP only, Mac compile only. Further prerelease ! V54 feature-complete RC; stable ! all acceptance and required routes. Verify: build/release policy tests, signed receipts and Windows acceptance.
V47: Last window close ! tray continuation, explicit Quit ! cancel/save/exit, restart ! restore chats/drafts/settings without executing pending work. Uncertain local sends ! review-only; malformed session snapshot ! preserved without overwrite; draft attachment files ! retained. Verify: native close/tray/Quit and recovery fixtures.

V48: Native windows ! one embedded backend/store owner; callbacks, timers, async results and server requests route to owning window. Rally moves preserve drafts/recovery without starting a process. Verify: scoped routing tests and native two-window transfer/interaction fixture.

V49: Explicit workspace integration ! review source/target changes, preserve source and checkout, guard both reviewed heads under exclusive owner lock; stale review/conflicts ! no merge writes. Incomplete review ! Apply disabled; successful dispatch consumes review. Verify: v49 integration/browser tests and native vwork merge fixture.

V50: Bound conversation ! persisted workspace default and separate scratch cwd; native open ! clean draft/current response. Fork ! unchanged Goose public storage, isolated vwork revision, exact message boundary, preserved parent/history/tools, no inherited schedule or automatic run. Partial fork ! hidden until bindings saved; restart ! original bindings. Verify: v50 workspace/browser/fork-storage tests and native fork/restart fixture.

V51: Project ! registered repository; workspace chats group by repository while retaining actual scratch cwd. Native repository open ! in-process import of committed HEAD, reuse registration, preserve dirty/untracked source. Empty registered projects ! remain visible outside search. Verify: v51 repository/sidebar tests and native registration/grouping fixture.

V52: Graphical Goose defaults ! public config APIs, known non-secret keys only, background IO, preserve credentials/extensions/other providers. Stale forms ! reject; invalid endpoint/secret field ! no writes. Partial save ! explicit reload; shared AWS settings/restart/environment precedence ! visible. Verify: v52 setup tests and native provider-defaults/restart fixture.

V53: Historical viewport ! at most 100 indexed entries and their turn metadata, bounded decoded cache; arbitrary ordinal ! no scan/layout of preceding history. New activity ! retain reading position; Latest/send ! restore current tail with live-event deduplication. Stale async result ! discard; failed jump ! retain current page; selection ! clear on page replacement; full export ! unchanged. Verify: v53 indexed-window/state tests and games old/middle/latest/stream/export fixture.

V54: Further 0.4.0 publication ! feature-complete verified spec and RC/final version only; incomplete/missing implementation tasks ! reject before CI build/publication. RC may await live-profile acceptance; final ! all 0.4.0 tasks complete. Verify: ReleasePolicy.test_v54_publication_requires_feature_complete_spec.

V55: App delegation ! fresh task context, inherited Goose permission/provider config, isolated copies of every explicit vwork binding and durable parent/task identity before dispatch. Repeated task identity ! same child, no automatic resend; failed setup ! retained idle/hidden child. Delegate tools ! own children only; parent interruption ! stop descendants and pause queues. Built-in shared-workspace delegation ! unavailable in Fastrock sessions; Goose source/config files unchanged. Verify: v55 delegation identity/fresh-context/filter tests and native local-provider delegation/restart fixture.

V56: Schedules ! in-process timer, durable occurrence claim before isolated fresh-context dispatch, one active run per task, stale-edit guards, bounded input. Restart ! all schedules paused; unresolved occurrence ! review-only, no automatic replay or catch-up burst. Pause ! future runs only; Stop ! cancel current descendants; Quit ! exclude new dispatch before closing sessions. Invalid/unwritable state ! preserve evidence and disable dispatch. Local daily time ! once per day across repeated clock times; nonexistent times skipped. Verify: v56 date/state/recovery tests and native scheduled-run/pause/edit/crash fixture.

V57: Embedded session creation/restoration/provider switching ! validate Bedrock/OpenAI/Anthropic scope before Goose agent construction; current default alias ! revalidated; excluded choices ! absent from native provider picker. Rejected selection ! preserve existing configuration/history. Verify: v57 provider policy tests and native provider-selection refusal/continued-stream fixture.

V58: Webhook schedules ! in-process loopback listener, bounded requests, HMAC-SHA256 before acceptance, vault-only signing keys, no auth headers in model context. Accepted delivery/replay identity ! durable before dispatch; coalescing ! retain receipts; restart ! paused pending work and review-only uncertain runs. Expired deliveries ! skipped; stale edits/rotation ! guarded. Verify: v58 signature/template/filter/delivery tests and native webhook/vault/restart fixture.

V59: Named direct-provider profiles ! unchanged Goose public declarative APIs and isolated vault-only credentials via bundled command-auth helper. Endpoint/key replacement ! new credential identity before config commit; stale edits ! reject. Helper path ! repaired after app move without changing foreign helpers/legacy credentials. Supported custom engines ! native defaults/session/cheap-model choices; credential values ! absent from args/config/logs and cleared from editor after submit. Verify: v59 profile validation and native two-endpoint/key-isolation/profile-restart fixture.

V60: Native command palette ! cached commands/projects/chats, bounded deterministic matching and virtual rows; keyboard/pointer actions ! existing guarded handlers; Escape ! close overlay without interrupting background work; draft/focus ! retained. Verify: v60 palette bounds/ranking test and native keyboard/draft/running-turn fixture.

V61: Native terminal ! explicit user launch, owned process lifecycle, bounded VT scrollback and coalesced changed-cell updates. Bound workspace ! renewable vwork copy; import ! named paths and expected revision; close ! stop owned processes and preserve unimported source through vwork recovery. Restart ! no automatic shell/command replay. Verify: v61 VT/input/bounds tests and native PTY/resize/scroll/copy/lease/recovery/process-exit fixture.

V62: Checkpoints ! immutable turn/manual metadata compressed in owning vwork redb; file revisions ! pinned through public vwork commit API, survive squash/GC. Review ! bounded, read-only, exact source/current revisions; incomplete/stale review ! no restore. Restore ! new virtual revision, original checkout and prior history unchanged. Verify: v62 capture/reopen/GC/review/stale-head tests and native checkpoint panel fixture.

V63: Conversation rewind ! unchanged Goose public storage API, completed-message boundary, idle/isolated ownership and stale-content guard. Combined restore ! durable original conversation/revision before mutation; interruption ! review-only, queues paused, no automatic replay; steering ! remains in interrupted turn for uncertain-tool checks. Recoverable backup ! retained; unrelated profiles/settings/history ! preserved. Verify: v63 boundary/journal/failure/restart tests and native file/conversation restore/recovery fixture.

V64: Native Goose capabilities ! public APIs, off-UI IO, bounded catalog, idle-session edits, immutable Fastrock tool bindings, including custom vwork aliases. Extension/plugin defaults ! atomic guarded edits preserving unknown fields/credentials; new definitions ! no inline secret fields. Hook edits ! explicit Save, bounded valid schema, stale guard and retained backup; bundled vwork policy ! protected. Code mode ! public in-process platform extension. Verify: v64 config preservation/validation/stale tests and native extension/tool/code-mode/hook fixture.

V65: Native Goose startup/settings writes ! reject malformed or oversized writable config before public APIs can recover it as empty. Original bytes ! retained; parser diagnostics ! never expose credential-bearing lines. Verify: v65_malformed_goose_config_is_preserved_before_capability_edits.

V66: Native recipes ! unchanged Goose validation/render/storage APIs, bounded documents/parameters, stale-save/delete guards and original-byte backups. Prepare ! registered isolated workspace, supported provider checked before activation, mandatory embedded tool bindings retained; no automatic prompt or restart run. Parameter rendering ! no silent second interpretation. Verify: v66 recipe render/stale/backup tests and native recipe/edit/parameter/provider/workspace/restart fixture.

V67: Native repository identity ! stable across display labels; generated IDs ! absent from project selectors/header. New ordinary chats ! immediately visible before first completed turn, retain project grouping through list refresh, never enter archived view; ephemeral/delegate chats ! remain excluded. IO ! off UI thread. Verify: dev/windows-sidebar-smoke.py first-stream/project/header/search/archive/age/title fixture.

V68: Sidebar pin/settle/snooze/order ! durable GUI metadata, separate from Goose history; shared-window edits ! serialized, acknowledged after atomic save, invalid existing file ! preserved. Snooze deadline ! one wake timer, no agent dispatch; explicit new input, new request/failure ! wake/unsettle. Pinned metadata beyond catalog page one ! visible without loading agent/history. Project filters and batch selection ! stable IDs; selection ! visible rows only. Status changes ! incremental row/group updates, no provider reload per stream chunk. Auto-settle ! configurable inactivity deadline, pinned/working/attention exemptions, per-chat opt-out, new activity/wake resets; no agent dispatch. Grouping/Working section ! native persisted preferences. Native pointer drop ! atomic group/order update; Escape/outside release ! no metadata mutation or agent interruption. Verify: v68 state/store/order/reopen/malformed/metadata/drop tests, dev/windows-organization-smoke.py, dev/windows-organization-catalog-smoke.py and dev/windows-sidebar-drag-smoke.py and dev/windows-sidebar-policy-smoke.py.

V69: Explicit title regeneration ! designated cheap Goose profile, tool-free bounded current-summary input, at most two provider requests process-wide, no agent load. Pending/retrying summary ! reject before generation; completion queues replacement before Idle. Invalid/unavailable/timeout ! preserve existing title; commit ! unchanged session identity/name/history/summary under session gate. Native batch ! sequential, visible progress, cancel remaining, no restart dispatch. Verify: v69 title validation/snapshot tests and dev/windows-titles-smoke.py.

V70: Queue reorder ! exact current pending ID permutation, attachments preserved, stale/duplicate lists reject atomically. Explicit native Resume & send ! selected pending item first, durable claim before provider, busy/uncertain-tool guards; uncertain records never eligible. Automatic cross-chat delivery ! preserve recovery pause; failed dispatch ! pause before any later enqueue. Verify: v70 queue state/typed-route tests and dev/windows-queue-smoke.py.

V71: Virtual @ file mentions ! bound workspace metadata through shared in-process owner, no checkout/blob reads/provider calls; path cache ! refresh on revision change, scope by workspace. Queries ! latest-only worker, bounded path/query/result memory, canceled/stale results ignored, deterministic exact-before-fuzzy ranking and original Unicode character highlights. Files/directories ! native popup and ordinary mention completion; compressed image paths ! source references, never scratch-directory attachments. Verify: v71 matcher/revision tests and dev/windows-mentions-smoke.py.


V72: Native Review ! in-process repository catalog and bounded exact-target patch, compressed workspace/revision identity, no checkout or source mutation. Uncommitted/base/commit/custom ! preserve semantics, root commits supported; oversized inputs/output ! explicit refusal, binary omission ! explicit. Start ! canonical typed route, existing Goose session/queue/checkpoint safeguards, no restart replay. Verify: v72 local/virtual/limit/typed-route tests and dev/windows-review-smoke.py.


V73: Explicit ! commands ! owned bounded-output process, unchanged Goose public storage, durable intent before spawn, no provider call for execution. Busy/recovery ! reject; Stop/Quit ! stop descendants and retain uncertain evidence; restart ! never replay. Compressed source ! renewable temporary lease and preserved recovery edits, no implicit import. Verify: v73 output/process tests and dev/windows-shell-smoke.py.


V74: Deletion ! reserve a higher hidden Goose ID before removing history; later sessions never inherit retained bindings through ID reuse. Verify: v74_deleted_highest_id_cannot_reuse_retained_bindings.

V75: Side chats ! hidden recoverable Goose sessions, isolated workspace/directory, inherited history reference only with a persisted agent-only boundary before load; exclude unfinished inherited turn and app delegation tools. Quit/restart ! preserve open chat/draft and require Resume; explicit close ! discard history. Boundary injection ! idempotent exact control message only. Verify: v75 storage/boundary/recovery tests and dev/windows-side-smoke.py.

V76: Window recovery ! original chat groups, child Rally registry, logical size, reachable position and active chat/document; preclaim child registries off UI thread before retired-document recovery. Saved child creation failure ! preserve its snapshot; delayed Rally load ! never override restored selection or save empty drafts. Recovery ! no agent dispatch, including temporary side chats. Verify: v76 snapshot/registry/writer tests and dev/windows-window-recovery-smoke.py.

V77: Permanent deletion ! unchanged Goose public API, durable intent, reserved identity and no source/workspace deletion. Busy agents, local drafts, pending/uncertain queue records, schedules, children, leases and pending restores ! guarded. Remove history/current summary/checkpoint backups and cached UI content; stale summary completion ! cannot resurrect deleted data. Interrupted deletion ! block new work; resume cleanup only when Goose history is already absent, otherwise explicit Delete retry. Batch ! retain failed targets and newly typed drafts. Verify: v77 deletion/storage/guard tests and dev/windows-delete-smoke.py.

V78: Sidebar cache loading ! background IO; delayed hydration ! preserve newer names/read decisions/deletions and defer saves until loaded. File mentions/log-folder creation ! no UI-thread file IO. Verify: v78 hydration race tests and native sidebar/summary/mention fixtures.

V79: Project defaults ! same embedded store, validated registered Git references, revision-guarded saves, isolated new workspaces and explicit one-off branch override; source checkout ! unchanged. Native editor ! background IO/stale-response guards; sidebar copy/filter ! repository identity, complete bounded history. Native acceptance ! bounded load/save/close state waits before dependent input or assertions. Verify: v79_project_defaults_are_guarded_persistent_and_select_isolated_bases and dev/windows-projects-smoke.py.

V80: Visible commands ! supported embedded routes; Goose model/permission controls ! Goose options, MCP/hooks ! capability editor, New ! isolated project workspace, Changes ! bounded in-process diff without model dispatch. Unsupported commands ! absent from suggestions and preserve manually entered drafts. Temporary close ! durable discard intent, metadata cleanup after queue synchronization, no late completion resurrection. Verify: v80_goose_palette_excludes_unsupported_policies_and_keeps_workflows, dev/windows-commands-smoke.py and expanded dev/windows-side-smoke.py.

V81: Restore legacy Goose session with absent tool selection ! materialize inherited defaults through public storage before activation/mutation; explicit empty/restricted selection ! unchanged; malformed state ! fail without widening tools; unrelated extension state ! preserved. Verify: v81 persistence regression and seeded native history restore.

V82: Search summaries/backfill ! yield immediately to any foreground session setup or user turn across windows; canceled request ! requeue once, resume only after last foreground guard drops; tool notifications ! never enqueue summaries; incomplete tool turns ! excluded from backfill. Diagnostics ! bounded last/peak phase timings available without logging subscriber, no provider payloads. Verify: queue, stalled HTTP, multi-tool native fixtures.

V83: Goose parameter edits/plugin registration ! preserve YAML comments, quoting, unchanged fields and disabled entries. Compute changes through public Goose APIs in private draft; verify semantic equivalence before atomic commit; rejected/stale edits ! original bytes untouched; credentials ! real OS vault only. Verify: commented/flow/anchor/malformed config fixtures.

V84: Existing enabled user-wide vwork policy ! reused; RC2-owned duplicate action ! removed, custom hooks/matchers/failure policy ! preserved; migrated helper ! follows installed executable; first hook backup ! retained. Verify: hook migration, duplicate cleanup and native first-start fixtures.

V85: Manual Compact menu/palette/slash actions ! unchanged Goose session/prompt command, active provider/profile, visible busy/completion/failure and cancellation. Disabled Goose slash commands ! explicit refusal, no ordinary inference fallback. Original transcript ! preserved, next prompt ! compacted context; restart ! same context. Busy/recovery/steering guards ! retained; restored UI ! Resume before Compact; manual compaction ! no search-summary enqueue. Verify: v85 typed adapter test and native compaction/persist/restart/error/disabled-command fixture, including in-band summarization and a tool reply falling back to standalone summarization without executing the tool.

V86: Windows 11 24H2+/Server 2025 Goose shell and ordinary command hooks ! no visible console/focus flash; retain stdout/stderr, exit status, hook payload/policy and redirected app logs. Existing caller consoles ! untouched; helpers/CLI ! bypass GUI console setup; Goose source ! unchanged. Older Windows ! dynamic API detection, no startup/import failure; unsupported windowless hooks ! diagnostic. Verify: windows-console-smoke real shell/hooks/window observation, shell/capability/native terminal regression.

V87: Store opening ! shared across callers, cancellation-safe and retained by core service; health/read deadlines ! start after initialization. Clean redb reopen ! no full snapshot/integrity scan or redundant schema commits; interrupted/corrupt stores ! pre-repair evidence, verified recovery and no replacement. Startup/chat diagnostics ! bounded phase timings/open counters without paths or secrets. Verify: v87_cancelled_open_is_shared, v87_pool_retains_owner, vwork V25/V30, large-store native startup/I/O fixture.

V88: Project grouping ! each folder once, status categories nested inside; preserve distinct roots and every conversation, no UI-thread filesystem IO. Settled ! collapsed by default, including search; only explicit expansion reveals threads, persisted independently per project. Preserve ungrouped status view, paging, ordering and drag status without moving repositories. Verify: v88_projects_appear_once_and_settled_requires_expansion, v88_settled_default_and_explicit_expansion_survive_reload, native sidebar fixture.

V89: Conversation provider picker ! locally configured credentials/model/endpoint only; disabled/blank configurations hidden. Preserve command-auth, vault, AWS profiles/SSO/IAM and setup choices. Readiness refresh ! off UI thread; no network/helper execution on picker open. Verify: local readiness and native picker fixtures.

V90: Speed ! separate session option after effort; only officially supported model/route tiers. Bedrock Responses 6.1 Sol/6 Astra ! Standard/Ultrafast; no unsupported Fast. Persist via unchanged Goose public model config, preserve effort/params; idle gate, restore/fork/isolation and actual wire payload verified.

V91: Model selector button/dropdowns ! left-aligned, labels immediately before their fields; action buttons ! compact; content-sized with narrow-window bounds; native Slint. App-owned visible captions ! no Goose brand; preserve protocol/config identifiers, attribution and user/model content. Verify: native control bounds and UI text fixtures.

V92: Automatic memory ! completed non-ephemeral, non-delegated user turns only; user-authored evidence required, no tool/assistant inference or history backfill. Cheap-model extraction ! bounded, cancellable, idle only; unchanged Goose public APIs. Recall ! public builtin MCP over in-process streams, in-memory try-lock, host-supplied repository/global scope, max 2,048 UTF-8 bytes of facts per user turn, no database/network/learning waits. Model chooses recall; ordinary tool result enters history. Transient system injection blocked by private ACP provider manager. Verify: actual provider/tool fixture, turn budget/session binding, foreground cancellation/cache contention tests.

V93: Memories ! dedicated zstd-compressed state in owning vwork redb, <=512 facts/96 per scope, revision guards, evidence/source provenance, pinned manual edits, deterministic expiry/eviction and deduplication. Forget ! durable hashed tombstones; stale learners cannot resurrect; clear ! generation invalidation. Native settings ! independent learning/recall controls, inspect/edit/pin/forget/reset. No source-table scans, Goose config edits or mandatory memory availability. Verify: memory store lifecycle/concurrency/restart tests and native memory controls.

V94: Windows relaunch ! activate existing profile owner and forward folder/resume requests; explicit Quit ! release ownership; helpers ! bypass GUI ownership. MCP registration/discovery ! no redb open, recovery or cleanup; actual workspace tools ! exclusive owner and normal validation. Embedded open ! defer expired-tree cleanup; lock conflict ! no backup/corruption advice. History browsing ! independent of checkpoint recovery; explicit Resume ! await recovery check without deadline; unavailable journal ! read-only saved history, paused queues and retry before work (V100 supersedes earlier two-second probe). Restore timeout ! backend-neutral label and active stage diagnostics. Verify `v94_failed_activation_preserves_read_only_history_and_retry`, `v94_unavailable_journal_keeps_history_read_only_and_retryable`, `v94_relaunch_forwards_and_quit_releases_profile`, `v94_tool_discovery_does_not_open_a_locked_store`, vwork V31 and native relaunch/old-thread fixtures.

V95: Fjall ! sole live virtual-workspace/search/memory/checkpoint store; LZ4 configured in engine including cold scrollback, no direct application entropy compression. Legacy decoding migration-only; no Goose changes. Verify vwork V32–V36, summary/checkpoint/memory regressions and `v95_engine_compresses_pages_and_releases_them`.
V96: Existing redb ! automatic resumable migration on worker with native determinate stage progress; UI remains responsive, requests wait for migration rather than short startup timeout. Original retained; validation/durable activation before service; explicit menu migrates selected legacy store into unused destination, never overwrites active work. Verify `v96_migration_progress_and_manual_destination`, native migration/restart/cancel fixtures and full games acceptance.
V97: Windows provider-config replacement ! bounded retry for access/sharing violations only, recheck original bytes before each attempt; persistent lock/concurrent edit ! preserve existing file. Mutation callbacks, credentials/tools ! never replayed. Errors ! safe stage/numeric OS code, no configuration values. Verify `v97_*` config guard tests and native effort/capability fixtures.
V98: Ordinary workspace writes ! buffered journal, OS flush cadence 1s, non-debounced durable sync target 30s with 60s maximum healthy-storage age; dedicated worker independent of tool/runtime pool. Failure/overdue ! reject writes, preserve readable state, expose diagnostics. Explicit Save, manual memory/project edits, restore intent, migration activation and clean Quit ! durable barrier before success. Dispose-only scrollback may buffer without permanent guarantee. Verify vwork `v37_*`, native save/quit/restore and `v98_*` integration tests.
V99: New session/fork bindings ! sync every referenced workspace store before durable session identity/dispatch; absent workspace fails before publication. Deduplicate by canonical home; unbound stores and existing-session restore stay lazy. Verify `v99_new_session_binding_syncs_workspace_and_skips_unbound_stores` + native delegation forced-crash recovery with no replay.

V100: Saved conversation browsing ! public shared Goose storage only, no agent/provider/extension/workspace activation; preserve structured history during failed or slow explicit Resume. Session open/create/activation, native workspace operations and history requests ! no fixed app deadline; terminal errors ! native Retry, waits remain visible. Reuse Goose shared session manager instead of reopening SQLite pools. Explicit queued Resume & send ! activate first, preserve queue on failure; automatic dispatch ! never activate restored sessions. History pause ! preserve interrupted-send evidence; cached queue reads ! republish recovery without recursive change notifications. Cold page cache ! RAM-first, disk creation/spill on background worker; failed cache retains messages. Verify `v100_*` transport/projection/retry tests and native slow/offline history acceptance.
V101: New virtual workspace ! commit/revision references only, no full tree enumeration or per-file copies/links. Point reads ! ancestor overlays then requested Git path; full manifests deferred to operations requiring enumeration, shared by base. Preserve guards/dedup/isolated changes and existing manifests. Verify vwork `v38_*` lazy creation/point reads and native project/workspace regression.
V102: Bulk workspace calls ! admission before general workers, at most four of eight slots; cancellation retains permits until started work completes. Diagnostics ! fixed operation categories separating store/admission/worker waits from execution, plus new-session recovery persistence; no arguments/paths/results. Limited Git logs ! incremental traversal; temporary Git history ! bounded streamed packs with full refs/objects and independent leases. Verify `v102_*`, vwork `v39_*`, Windows monorepo comparison and existing recovery/isolation acceptance.


V103: Accessibility focus ! node present in published tree or current full rebuild; new/delegated focus waits at root until structure published. Reentrant item registration/destruction ! coalesced deferred rebuild, no dropped notification or retained dying ItemTreeRef. Preserve accessibility and stable live identities. Verify `v103_*` real AccessKit consumer regressions and native UI Automation state-change/focus fixture on Windows.

V104: 0.5.0 ! latest audited stable direct dependencies and unchanged Goose 1.58.0; preserve credential identities, config/history, required routes and patched Slint behavior; default cheap Luna ! US Bedrock Runtime inference-profile ID, saved choices retained. Context report ! real upstream counts/components, honest estimates/unknowns, read-only off-UI request, bounded viewer, no model turn or activation of restored sessions; stale results cannot replace another chat. Verify `v104_*`, embedded provider fixture, `dev/windows-context-smoke.py`, full Windows suite and Mac compile.
V105: Collapse thinking ! opt-in false default in persisted GUI preferences; new/live/history reasoning respects setting, explicit per-block choice survives deltas and setting changes. Reasoning remains inspectable/copyable without changing backend context; native settings applies without restart. Verify `v105_*` and `dev/windows-context-smoke.py` restart/stream/history fixture.

V106: Goose hook snapshots ! scoped to activated conversation and repository; new chats/explicit reopen see saved edits, active chats retain their snapshot. Global tool permissions ! shared public PermissionManager across connections; project plugin discovery ! native path separators. Multiplexed public connections ! namespace server-request IDs, preserve wire order, share public storage, release only after successful close; no provider/tool replay. Verify `v106_*`, embedded fixture and native tools/hooks multi-project regression.

V107: Conversation restart ! no review/Resume gate. Browse ! no agent activation/inference/tools; unmatched tool/approval requests ! failed responses persisted before public Goose activation, original messages preserved, idempotent and no replay. Ordinary Send/Compact/Review/shell/context/settings ! lazy activation, retry real failures without losing history. Interrupted dispatch/local sends ! never resubmitted; accepted queued items ! retained for normal queue Send. Interrupted restore ! keep durable current state plus original undo backup. Supersedes conversation recovery clauses in V41,V47,V63,V70,V73,V75,V85,V94,V100. Verify v107 regressions, native checkpoints/queue/compaction/context and crash fixtures.

V108: Composer ! text/cursor/undo/redo persisted per chat across process death/restart, tab/window switch and clean Quit; UTF-8 edits, selection replacement, paste, deletion and Send clearing undoable. Bounded 512-edit/2MiB delta history (one oversized last edit retained); background atomic sync within 200ms coalescing plus IO, no UI-thread disk IO. Cursor-only changes ! no undo edit; new edit after Undo ! discard redo; stale malformed deltas ! never alter unrelated text. Verify v108 state/disk tests and native draft-history crash/restart fixture.

V109: Repository fetch ! upstream vwork packed negotiation refs and metadata-only duplicate reuse; preserve full branch/tag history, private commits and pinned workspaces. Successful tool result ! phase timings and decoded/reused object counts. Verify upstream V40/V26 tests plus independent identical-source Windows fetch comparison under host/guest/process guards; no work-PC speed claim from synthetic fixtures.

V110: Independent repository fetch/clone ! bounded overlap up to four, lower configured copy limit honored, same-repository work serialized. Active transfer guards survive caller cancellation and exclude reaping until cleanup; cleanup intents durable before receiver creation. Shared-object imports retry pure bounded storage batches without replaying transport. Verify upstream V41 controlled HTTP overlap/capacity/reaping tests, concurrent imports, V40 zero-pack/zero-blob-read fixture and Windows/macOS CI; fixtures synthetic only.

V111: Temporary copy (terminal/tool lease) cost ! proportional to change, not repository size. Upstream vwork V42: permanent history exported once into shared immutable packs, hard-linked per lease, packed refs, metadata-filled index. V43: reuse/recovery by one listing per tracked directory against recorded file metadata; strict read-back optional. V44: released trees pooled within the copy limit, adopted pristine, expired; release by rename. Lease/revision/recovery protocol, `active` lease listing and copy bounds unchanged for Fastrock callers. Tool result ! `timings_ms` and `work` receipt. Verify upstream V42–V44 tests and Windows/macOS CI; measurements synthetic, no work-PC speed claim.

V112: Release workflow Mac job ! skipped for every authorized Windows-only stable version; authorizing a version without extending the skip condition ! policy test failure before tagging. Verify `test_v112_windows_only_versions_skip_mac_publication`.

V113: Atomic local saves ! close synced temporary handle before replacement; Windows transient access/sharing/lock denial ! bounded replacement-only retry on blocking worker. Persistent denial ! preserve prior bytes, attempt temporary cleanup, report save stage/path/OS error for open-chat drafts. No target deletion, in-place truncation or ACL changes. Verify `v113_windows_atomic_save_*`, existing writer recovery/flush and native draft-history acceptance.

V114: Named Foundry SSO profile ! HTTPS Azure project endpoint, deployment alias, subscription UUID; signed-in Azure CLI obtains Foundry-audience bearer token on demand through Goose command auth. Token only in process memory or CLI-managed cache. Picker ! local readiness without token requests. Project Responses stream/tool calls ! unchanged Goose. Verify `v114_*` and embedded Foundry route fixture.

V115: Explicit Bedrock GPT-6.2 IDs ! accepted independent of pinned catalog. Runtime inference profile ID ! unchanged through native settings and Converse/Responses route; Mantle model ID ! existing Responses profile, exact wire value. ! Preserve prior AWS routes and speed policy. Verify embedded Goose and native model-options fixtures.

V116: Native profile fixtures ! allow queued form reset after New or Edit to finish before entering values. Verify Foundry and direct profiles against signed Windows executable.

V117: Bedrock effort with multiple Goose choices ! retain picker. No usable choices ! offer native text entry and preserve committed effort across restart and per-profile defaults. Built-in Bedrock ! validate through Goose vocabulary; named Bedrock Responses ! forward exact typed effort. Preserve exact model ID and route. Verify `v117_*`, signed effort and model-options fixtures.

V118: GPT-6.2 Sol/Astra working defaults ! exact recognized IDs and OpenAI/Bedrock engines only; one stable named Goose prompt extra reconciled before foreground dispatch, including restored/forked sessions and model switches. Preserve base/user/recipe prompts, model parameters, effort defaults, permission and stop behavior; no automatic continuation or background-summary tuning. Verify `v118_*` and embedded Converse/Responses prompt fixture. Integration evidence does not establish live-model behavioral improvement.

V119: Pasted images ! retain ordered pixel data through normal, queued and steered model input and slash-skill expansion. Known text-only models ! explicit error. Unknown deployment ! submit image to selected provider. Original slash invocation ! visible in saved history. Verify generated PNGs on provider wire.

V120: Text selection ! opaque blue for read-only content and teal for editable controls in both themes, including rich transcript and native widget inputs. Selected glyph contrast ! at least 4.5:1. Selection fill against text surface ! at least 3:1. Verify rendered Windows snapshots in dev/windows-selection-smoke.py.
V121: GPT-6.3 Astra uses exact direct OpenAI and Bedrock IDs. New conversations and model changes default to High unless an exact saved default exists. Verify the native picker, scoped overrides and Responses payloads with dev/windows-astra-smoke.py. Disclose the upstream Converse limitation.

## §T TASKS
id|status|task|cites
T77|x|Update direct dependencies to latest stable; adapt unchanged Goose 1.58.0 public services, preserve credentials/storage/provider routes and Slint patches|V38,V39,V95,V103,V104,V106,I.goose,I.vwork
T78|x|Native context-window report/viewer with explicit refresh, bounded details and stale-session guards|V104,I.goose,I.context
T79|x|Opt-in persisted collapse-thinking setting, streaming/history defaults and independent per-block toggles|V105,I.thinking
T80|x|0.5.0 prepublication acceptance passed: 868 Windows Rust tests, 42 native cases, migration/catalog, full guarded 1,000/eight/10,000 comparison with 0.3.4, Mac compile only and workflow lint; signed CI 42726340065 passed 868 Rust tests, 42 native cases and migration/catalog/scroll checks; stable v0.5.0 published, downloaded checksum/provenance/publisher/timestamp verified. docs/benchmarks/050-games-2026-11-09.json; docs/benchmarks/050-release-ci-2026-11-09.json|V23,V45,V104,V105,I.distribution
T76|x|0.4.3 AccessKit focus/structure repair; four red/green consumer tests, 861 games Rust tests, four native cases and full-scale 0.3.4 comparison passed; Mac compile only, workflow lint passed. Signed CI 42700164850 passed 861 Rust tests, 41 native cases and migration/catalog/scroll checks; stable v0.4.3 published, downloaded checksum/provenance/signature verified. docs/ACCESSIBILITY-043.md|V103,V45,I.distribution

T75|x|0.4.2 explicit Git frontier, packed materialization, reserved worker capacity and phase diagnostics; upstream Windows/macOS CI, 857 games Rust tests, nine native regressions, virtual cold/warm starts and full-scale 1,000/eight/10,000 comparison passed; Mac compile only. Signed CI 42681807135 passed 857 tests and 40 native cases; stable v0.4.2 published, download/provenance/signature verified; docs/PERFORMANCE-042.md|V102,V101,V99,V45,I.vwork,I.distribution
T74|x|Show history independently of agent startup; unbounded lifecycle waits, native retry, shared session storage and lazy workspace files|V100,V101,V94,V99,V63,I.goose,I.vwork,I.ui
T71|x|Buffered workspace durability, explicit save/shutdown barriers, 60s deadline and stable 0.4.1 packaging; Windows/hosted Mac storage tests, 848 app/workspace tests, native regressions and full-scale games benchmark passed|V98,V95,V96,V63,V47,I.vwork,I.lifecycle,I.distribution
T72|x|Durable new-session/fork workspace references before cross-store identity publication; lazy restore retained; 849 Windows Rust tests, five native cases including forced crash, full-scale guarded benchmark passed|V99,V98,V35,I.vwork,I.goose
T73|x|Checkpoint native acceptance waits for async restore/list/review completion; 849 Windows Rust tests and three native 14-check runs passed|V23,V98,I.ui
T70|x|Fjall storage integration, engine-owned scrollback compression, automatic/manual migration GUI and concurrent workload acceptance|V95,V96,V40,V43,V92,V93,V94,I.vwork,I.memory
T1|x|Fix small-scroll tail feedback|V1,I.scroll
T2|x|Recover Windows retained surface; Auto uses CPU in RDP|V2,I.paint
T3|x|Shared link menus and hover tooltips|V3,V4,I.links
T4|x|Verify, commit, push, publish Windows package, clean outputs|V1,V2,V3,V4; GUI.md §16

T5|x|Add catalog-driven inference speed and verify upstream migration|V5,I.speed

T6|x|Extract standalone GUI, pin latest stable, verify Windows CI, commit/push/release|GUI.md §19

T7|x|Fix asynchronous question forms, reply delivery, history replay and Windows interaction verification|V6,I.questions

T8|x|Persistent background purpose summaries, manual-title protection and resizable sidebar; verify and ship next release|V7,V8,I.summaries

T9|x|Selectable user/assistant conversation text, keyboard/clipboard/context menu; verify and ship with T8|V9,I.links

T10|x|Build, sign, notarize/staple and attest 0.3.1 Windows/Mac packages; verify exact bytes, publish and remove temporary runner|V10,I.distribution; GUI.md §25

T11|x|Integrate stable 0.162.0; replace Astra patches with minimal upstream Sol catalog backport|V5
T12|x|Explicit queue/steer input and key routing, including delayed input|V11,I.questions
T13|x|Bound sidebar tooltips, readable summaries and persistent activity/read state|V7,V8,V12,V13,I.summaries
T14|x|Verify Windows software/GPU interactions; sign, attest and publish 0.4.0 for Windows/Mac|V10,I.distribution

T15|x|Edit/delete pending messages from transcript, preserving delivery intent and attachment data; verify Windows races|V14,I.questions

T16|x|Inventory Go Rally and import pinned codex-gui source without losing history|V20
T17|x|Enforce fastest build profiles/scripts and prerelease pipeline|V15,V22
T18|x|Replace embedded runtime with installed Codex stdio transport|V16
T19|x|Port WSAPI/security/vault/preferences/query/schema services|V17,V18,V21
T20|x|Native Rally pages/boards/tables/filter/saved-view UI|V18,V20,V21
T21|x|Native details/rich fields/relations/attachments/conflicts/bulk editing|V19,V20
T22|x|Port scoped assistant tools/proposals/human Apply|V17,V19,V20
T23|x|Complete fixture/headless/Windows interaction checks and prerelease|V15,V16,V17,V18,V19,V20,V21,V22
T24|x|Land port directly on main; fast cached CI signs/verifies/publishes Windows and Mac prerelease|V15,V22,V23,I.distribution
T25|x|Fix enum metadata mistaken for duplicate Rally records; verify and publish signed prerelease|V17,V18,V23,V24
T26|x|Publish official optimized/debuggable 0.2.0 with LTO off and matching debug symbol archives|V15,V22,V23,V25,I.distribution
T27|x|External Goose ACP default, concurrent sessions, native conversation/config/permission UI, Rally MCP bridge, fixture verification; retain Codex option|V6,V11,V14,V16,V17,V19,V20,V26,V27,I.goose
T28|x|Verify Windows/Mac builds, Windows tests and signed CI prerelease; document Goose architecture/capability limits|V15,V22,V23,V26,V27,I.distribution,I.goose
T29|x|Port vwork provider/browser onto current Goose/Rally architecture; verify and publish stable 0.3.0 Windows ZIP, mirror with ship-to-aws|V15,V23,V28,V29,I.vwork,I.distribution
T30|x|Native vwork storage compaction control, preserve drafts, verify Fastrock 0.3.1 Windows fast CI release and explicit S3 upload; Mac compatibility compile|V15,V23,V28,V30,I.vwork,I.distribution

T31|x|Retained Windows presentation, optimized render/text dependencies, finer transcript rows, games benchmark and 0.3.2 CI release|V15,V31,V32,V33,I.scroll,I.paint,I.distribution
T32|x|Measure signed 0.3.2 opening on games/CI; installed Goose 1.57.0 local-provider/extension timing on games; confirm activation gates history, record unprofiled copy/UI candidates and real-config limits|V27,V33,V34,I.distribution,I.goose
T33|x|Shared localhost vwork MCP, database-level compaction, actual Goose/games comparison, signed 0.3.3 CI release|V15,V27,V34,V35,V36,I.vwork,I.goose,I.distribution
T34|x|Widen text selection hit areas, selectable tool/command details, Windows interaction/scroll checks, Mac compile and signed Fastrock 0.3.4; no vwork changes|V9,V15,V23,V32,V37,I.distribution
T35|x|Record accepted 0.4.0 contract, optimized profiles and Windows-only release policy; policy audit passed, games ReleasePolicy 3 passed/1 Apple-only skipped|V46,I.distribution
T36|~|Embedded session/prompt/close and three Runtime routes verified on games fixtures; live profiles require user validation|V38,V39,I.goose
T37|x|Embedded Goose and provider scope; native defaults, vault-backed direct profiles, saved efforts and explicit model IDs verified; legacy tools restored without widening explicit selections; unchanged upstream AWS isolation constraint R7 documented|V38,V39,V52,V57,V59,I.goose,V81
T38|x|In-process vwork Engine/tools/browser/compaction, guarded workspace integration, isolated branch defaults and compressed current summaries verified|V40,V49,V50,I.vwork
T39|x|Native isolated delegation, messaging/wait/interruption, durable queues, timed and authenticated webhook scheduling verified; no quotas|V41,V50,V55,V56,V58,I.orchestration
T40|x|Native T3 main UI/sidebar/panels and repository projects, independent Rally project, scheduling/provider editors, commands, diagnostics, terminals and checkpoints verified|V42,V51,V60,I.questions,I.links
T41|x|Background per-turn summary replacement/backfill and immediate bounded deterministic search|V40,V44,I.search,I.summaries
T42|x|Lossless cold transcript compression, bounded decoded/rendered caches and arbitrary indexed history verified at 1,000 conversations/eight streams/10,000 messages; comparison recorded without blanket scrolling-speedup claim|V1,V9,V32,V37,V43,V53,I.scroll
T43|x|Tray continuation, explicit Quit, original-window restoration and restart Resume verified|V41,V47,I.lifecycle
T44|~|Full games comparison, Windows tests, Mac compile and signed RC4 publication verified; final 0.4.0 awaits live-profile acceptance T36|V23,V38–V47,V54,I.distribution
T45|x|In-process Rally windows and scoped UI/backend routing|V38,V42,V47,V48
T46|x|Native command palette with bounded matching, keyboard/pointer navigation and retained drafts|V42,V60
T47|x|Native interactive terminal panels with isolated user-requested processes, bounded scrollback and lifecycle checks|V38,V42,V43,V47,V61
T48|x|Conversation checkpoint/review/restore workflows over guarded vwork revisions|V40,V41,V42,V49,V62,V63,I.checkpoints
T49|x|Saved profile effort defaults through supported Goose APIs and native selection|V39,V52,V59
T50|x|Native Goose tools/hooks/recipes/code-mode integration and acceptance|V38,V39,V42,V64,V65,V66
T51|x|T3 interaction/visual audit complete; candidate profile/summary/recovery acceptance passed; historical B142 not reproduced, original cause unproven and diagnostics retained|V42,V44,V67,V78
T52|x|Native pin/active/working/snoozed/settled groups, repository scope/settings/default reference, batch controls and persisted drag ordering verified|V42,V67,V68,V79
T53|x|Restore original native windows and temporary-session state without automatic dispatch|V41,V47,V48,V75,V76
T54|x|Connect native individual/batch deletion to Goose public delete API with active-run, queue, schedule and retained-state guards|V38,V41,V42,V63,V74,V77
T55|x|Honor temporary side-fork semantics and boundary insertion through public Goose APIs; preserve restart state without replay|V38,V41,V42,V63,V74,V75
T56|x|Native queue start/reorder, compressed-source mentions, Review, explicit shell, Goose slash commands and local Changes verified|V38,V40,V41,V42,V70,V71,V72,V73,V80
T57|x|RC2 summary priority/config/hook fixes; 781 tests, eight native cases and guarded full-scale games workload passed; provider routes fixture-verified|V38,V39,V44,V65,V82,V83,V84
T58|x|Bounded native effort-control completion passed on games and signed RC4; 34 native cases, Rust suites, package/attestation/signature verified|V39,V54,V83,I.distribution

T59|x|Restore manual compaction; games lifecycle/history/failure/scale and signed RC5 35-case matrix passed; Mac compile, package/attestation/signature verified|V38,V39,V41,V44,V63,V85
T60|x|Windowless Goose hook inheritance; signed RC7 zero-popup/output regression, guarded scale and independent signature/provenance passed|V38,V40,V44,V65,V73,V84,V86
T61|x|Project fixture bounded native load/save/close waits; games and all 36 signed RC7 native cases passed|V79,V86
T62|x|Remove repeated large-store startup IO and false cold-open deadlines; shared retained owners, diagnostics and realistic native performance/recovery tests; Windows suite, vwork native CI and guarded 2.50GiB fixture passed (rc8-startup-games-2026-11-03.json)|V38,V40,V44,V47,V82,V87
T63|x|Group projects once with nested status categories and explicitly expanded Settled threads; V88 unit tests and native organization/drag fixtures passed (rc8-regressions-games-2026-11-03.json)|V42,V51,V68,V79,V88
T64|x|Filter conversation providers by local readiness; preserve setup and existing credential routes|V89
T65|x|Add persisted support-aware Bedrock Speed through public session APIs|V90
T66|x|Content-sized native model controls and remove app-owned Goose branding|V91
T67|x|RC9 Windows/Mac compile, fixture/native/scale acceptance and signed-CI publication gate|V39,V44,V45,V89,V90,V91
T68|x|Conservative automatic memories, bounded recall tool, redb maintenance and native controls; 834 Rust tests, embedded fixtures, native memory/capabilities and Mac compile pass; docs/benchmarks/memory-games-2026-11-03.json|V38,V40,V44,V82,V92,V93,I.goose,I.vwork
T69|x|Repair old-thread restoration and tray ownership; verify 838 Rust tests, native recovery fixtures, guarded scale/startup and Mac compatibility; prepare RC12 signed-CI inputs|V38,V40,V44,V87,V94

T81|x|0.5.1 prepublication acceptance passed: remove recovery gates, persist draft undo/redo, 869 Windows Rust tests, 43-case native coverage with corrected-case reruns, migration/catalog, full guarded 1,000/eight/10,000 comparison and Mac compile-only; signed CI 42883853934 passed 869 Rust tests and 43 native cases plus migration/catalog/scroll; stable v0.5.1 published, downloaded checksum/provenance/publisher/timestamp verified; docs/benchmarks/051-games-2026-11-10.json; docs/benchmarks/051-release-ci-2026-11-10.json|V107,V108,V39,V45,I.composer-history,I.lifecycle
T82|x|Upstream 9b5c268 fetch bounds/diagnostics pinned; guarded games unchanged/update/repeat 2332/5432/4006ms→148/970/228ms, 49 native tests and Mac compile passed; CI 42893961204 Windows/macOS strict lint/full tests/repeated races passed; docs/benchmarks/fetch-games-2026-11-10.json; unreleased source update|V109,V39,I.vwork
T83|x|Pin upstream 649ace6 bounded transfers/shared-object retries; synthetic HTTP overlap 1→4, cleanup/capacity and unchanged zero-pack/zero-blob-read checks passed; 56 native Windows checks plus 24 final-revision reruns, Mac compile/strict upstream lint, final Windows/macOS CI 42906549113 passed; docs/benchmarks/fetch-concurrency-games-2026-11-10.json; unreleased source update|V110,V109,V98,I.vwork
T84|x|Pin upstream afec4b2 (vwork 0.4.2): shared temporary history, metadata reuse, pooled trees; upstream macOS full tests, strict lint for macOS and Windows targets and Windows/macOS CI 43480552510 passed; Fastrock Mac workspace compile and release policy checks passed. Mac 874MB/197,819-object/963-ref fixture: temporary 153.8s and 1.31GB written → 23.9s once, then 0.32s new tree / 0.047s reused; release 902→45ms. Games VMs stopped: no guarded games benchmark or native acceptance. Signed CI 43482169620 build and Windows jobs passed 869 Rust tests and 43 native cases plus migration/catalog/scroll on the signed executable and published v0.5.2; Mac job cancelled per B321; no independent download verification; docs/PERFORMANCE-TEMPORARY.md, docs/benchmarks/052-release-ci-2026-11-13.json|V111,V112,V109,I.vwork
T85|x|Release 0.5.3 with unmodified Goose 1.59.2 and Windows atomic draft-save retry/diagnostics; vwork and all other locked dependencies unchanged. Mac compile and Windows all-targets check passed; signed CI 43895021538 passed 872 Rust tests including three real lock/readonly regressions, 43 native cases plus migration/catalog/scroll. Latest stable ZIP published; public checksums, exact binary/signing receipts and online/bundled provenance verified. Games stopped and work AVD cause unconfirmed; docs/benchmarks/053-release-ci-2026-11-16.json|V113,V112,V23,V39,V45,V46,I.goose,I.lifecycle,I.distribution
T86|x|Native MAI Code 2 Flash profile uses Foundry project Responses and Azure CLI SSO. Four Rust regressions plus native profile save/restart, fake CLI and direct-provider compatibility passed on games; corrected Foundry reset ordering passed again after CI caught race. Mac compiled. Document preview and US compute setup|V38,V39,V59,V89,V114,V116,I.goose
T87|x|GPT-6.2 Astra/Sol exact IDs passed native model-options and embedded Bedrock Runtime/Responses HTTP fixtures on games. Full guarded 1,000/eight/10,000 comparison against 0.3.4 passed. docs/benchmarks/054-games-2026-11-17.json|V38,V39,V45,V115,I.goose,I.distribution
T88|x|Add manual Bedrock effort entry, validation, per-profile defaults, and request-format coverage. Built-in Converse still depends on Goose's serializer for model-specific effort fields|V39,V117,I.goose
T89|x|Release 0.5.6 with unmodified Goose 1.60.2 and model-specific GPT-6.2 working defaults. Windows identity and embedded Converse/Responses fixtures passed on games across model switches, restore and fork|V118,I.goose,I.distribution
T90|x|Preserve pasted images through ordinary prompts, slash skills, queues and steers. Generated Windows clipboard and provider fixtures passed. Reject declared text-only models before sending|V119,V39,I.goose,I.distribution
T91|x|Embed unmodified Goose 1.61.0 at 043d1be. Native model options, tools, hooks, context, saved sessions and clipboard passed on games. Guarded 1,000/eight/10,000 comparison passed against 0.3.4. docs/benchmarks/058-games-2026-11-25.json|V39,V45,V119,I.goose,I.distribution
T92|x|High-contrast selection in both themes across transcript, editors, file viewer and terminal. Games passed all 12 rendered contrast checks and the guarded 1,000/eight/10,000 comparison with 0.3.4. docs/benchmarks/059-games-2026-11-25.json|V37,V45,V120,I.distribution
T93|x|Goose 1.62.0, 61 direct registry crates at latest stable, compatible Codex 0.170.0 and nightly-2026-12-08. Games passed 878 Rust tests, all 44 native cases including close-to-tray and relaunch, and the guarded 1,000/eight/10,000 comparison against 0.3.4. docs/benchmarks/0510-games-2026-12-08.json|V37,V39,V45,V120,I.goose,I.distribution
T94|x|Restored Copy Link for conversation URLs and file references. The Windows regression test passed. The signed release workflow exercises the native menu and clipboard|V3,V4,V37,V45,I.links
T95|x|Goose 1.63.0, latest compatible direct dependencies and GPT-6.3 Astra with High reasoning by default. Windows passed 881 Rust tests, 46 native cases and the guarded 1,000/eight/10,000 comparison against 0.3.4. macOS compiled. docs/benchmarks/0512-games-2026-12-14.json|V37,V39,V45,V121,I.goose,I.distribution
T96|x|Goose 1.64.0 and seven direct crate upgrades. Verify manual Responses effort with and without explicit summaries. Games passed 881 Rust tests, 46 native cases and the guarded 1,000/eight/10,000 comparison against 0.3.4. macOS compiled. docs/benchmarks/0513-games-2026-12-21.json|V37,V39,V45,V117,I.goose,I.distribution

[0.5.13 release verification](docs/benchmarks/0513-release-ci-2026-12-21.json) records 881 Rust tests and 46 native cases on Windows. The public ZIP passed checksum and provenance verification. Windows verified its publisher and timestamp, and the downloaded executable passed the Astra fixture on games. [CI 50754115653](https://github.com/allquixotic/fastrock/actions/runs/50754115653)

[0.5.12 release verification](docs/benchmarks/0512-release-ci-2026-12-14.json) records the signed Windows x64 ZIP, 881 Rust tests, 46 native cases, the public download's Astra fixture, signature, timestamp, checksum and provenance. [CI 49335370166](https://github.com/allquixotic/fastrock/actions/runs/49335370166)

0.5.11 candidate verification on games reproduced the missing Copy Link item on 0.5.10 source. The same right-click test and all 878 Windows Rust tests passed on the fix. macOS compiled. The user waived the games desktop checks for this release. CI covers the native clipboard. [Windows regression results](docs/benchmarks/0511-copy-link-2026-12-09.json)

0.5.11 release acceptance: [CI 48391580701](https://github.com/allquixotic/fastrock/actions/runs/48391580701) verified the Windows publisher signature and timestamp, exercised Copy Link on the signed executable, and published the [Windows x64 ZIP](https://github.com/allquixotic/fastrock/releases/tag/v0.5.11%2Bbuild.1).

0.5.10 release acceptance: CI 48131311218 compiled macOS, passed 878 Windows Rust tests, 44 native signed-executable cases, migration, catalog and scroll. Public ZIP checksum, Authenticode publisher and timestamp, both attestations and 12 downloaded contrast checks passed. docs/benchmarks/0510-release-ci-2026-12-08.json.

0.5.9 release acceptance: CI 45721108874 attempt 3 compiled macOS and passed 878 Windows Rust tests, 44 signed native cases, migration, catalog and scroll. Verified public ZIP digest, Authenticode publisher and timestamp, online and bundled attestations, and 12 native contrast captures on the downloaded binary. docs/benchmarks/059-release-ci-2026-11-26.json.

0.5.8 release acceptance passed in CI 45676605418 on v0.5.8+build.1 with 878 Windows Rust tests, 44 signed native cases, migration, catalog and scroll. Verified public package digest, online and bundled attestations, downloaded Authenticode signature and timestamp, and generated Windows clipboard input on the local GPT-6.2 Sol route. docs/benchmarks/058-release-ci-2026-11-25.json.

0.5.7 development acceptance: guarded games comparison against 0.3.4 passed at 1,000 conversations, eight streams and 10,000 messages. Native Ctrl+V delivered exact PNG bytes on direct, queued and steered slash-skill turns. docs/benchmarks/057-games-2026-11-25.json.

0.5.7 release acceptance: CI 45573068158 attempt 2 passed 878 Windows Rust tests, 44 signed native cases, migration, catalog and scroll. Public ZIP digests, online and bundled provenance, downloaded signature, timestamp and native clipboard verified. docs/benchmarks/057-release-ci-2026-11-25.json.

0.5.6 development acceptance: Mac compiled. Native model options, tools and hooks, context viewer, and guarded full-scale comparison against 0.3.4 passed on games. docs/benchmarks/056-games-2026-11-20.json.

0.5.6 release acceptance: CI 44868012018 passed 878 Windows Rust tests, 44 signed native cases, migration, catalog and scroll. Public ZIP checksums, online and bundled attestations, and downloaded executable signature on games matched the tagged CI evidence. docs/benchmarks/056-release-ci-2026-11-21.json.

0.5.5 development acceptance: Windows reproduced the off-only profile in 0.5.4. Candidate passed native effort and model-options fixtures and the exact Responses payload regression. Guarded games comparison against 0.3.4 passed at 1,000 chats, eight streams and 10,000 messages. Mac compiled. docs/benchmarks/055-games-2026-11-18.json.

0.5.5 release acceptance: signed CI 44348660614 passed 877 Windows Rust tests, 44 signed native cases, migration, catalog and scroll. Public ZIP, signature and secure timestamp receipts, exact binary match, digests and online/bundled provenance verified. docs/benchmarks/055-release-ci-2026-11-18.json.

0.5.4 release acceptance: signed CI 44181235729 for `v0.5.4+build.1` passed 876 Rust tests, 44 native cases, migration, catalog and scroll. Windows publisher/timestamp, published ZIP and asset digests, binary match and online/bundled provenance verified. Mac compile-only. Foundry and Bedrock inference verified with local fixtures. docs/benchmarks/054-release-ci-2026-11-17.json.

Sidebar drag verification, 2026-10-30: 752 application tests, isolated renderer and native pointer fixture passed on games; native organization regression passed. Atomic group/order, snooze wake, Escape without agent interruption, outside cancellation and restart verified. Mac compile/static policy checks passed. SHA-256 `101d411f6a43af4395010357713448ded6aa812ed7e15720041c83b7e1c57bdf`, peak 151,629,824 bytes; receipt `docs/benchmarks/sidebar-drag-games-2026-10-30.json`. T52 audit/recovery/deletion/full acceptance remain open. No release tag.

Sidebar policy verification, 2026-10-30: 753 application tests, isolated renderer, native switch/SpinBox/working-group/opt-out/restart fixture and drag regression passed on games. Auto-settle boundary/exemption/wake tests passed. Mac compile/static checks passed. SHA-256 `641ae5bdf4916bc16abe497e202c5df019e64ccac4925cf299cdd054c7edd84c`, peak 136,871,936 bytes; receipt `docs/benchmarks/sidebar-policy-games-2026-10-30.json`. T52/title audit and recovery/deletion/full acceptance remain open. No tag.

Title verification, 2026-10-30: 756 application tests, renderer, native cheap-title/single/batch/stale-name/invalid-output/pending-summary/cancel/restart fixture and three-turn summary/navigation/three-window/tray regression passed on games. Mac compile/static checks passed. SHA-256 `6bbda0224855008b99843fcfa7f831c7c682c77489bff1786acc65ad5d524f93`, peak 141,082,624 bytes; receipt `docs/benchmarks/titles-games-2026-10-30.json`. Canonical typed Rename route fixed. Remaining T52–T56/full acceptance open; no tag.

Queue verification, 2026-10-30: 759 application tests, renderer, native reorder/busy/restart/selected-Resume/provider-order/uncertain-preservation fixture and interrupted-send summary recovery regression passed on games. Mac compile/static checks passed. SHA-256 `c8c75f5fefa559c44e71762f24e7ebec718c8b1d142e83610ff4faf7a9db9756`, peak 147,021,824 bytes; receipt `docs/benchmarks/queue-games-2026-10-30.json`. T56 review/shell/file mentions and full acceptance remain open; no tag.

File-mention verification, 2026-10-30: 761 application tests, renderer and native compressed-source exact/fuzzy/Unicode/folder/keyboard/scope/cancel/local/restart fixture passed on games with no provider requests. Cache revision changes preserve original source and scratch directory. Mac compile/static checks passed. SHA-256 `b4bc216b072df13dbef7bccc4fec16dc885fab7bf49f186455c2e38a5b912de8`, peak 111,112,192 bytes; receipt `docs/benchmarks/mentions-games-2026-10-30.json`. T56 review/shell and full acceptance remain open; no tag.

V53 verification, 2026-10-29: games 708 application + one renderer + 17 workspace tests and standalone embedded Goose fixture passed; native history navigation/selection/stream/export passed. Full 1,000/eight/10,000 workload passed, 217,894,912 peak process bytes; arbitrary 100-entry pages restored in 4–6 ms. Recent-frame p95 10.380 ms exceeds earlier 0.3.4 baseline 8.487 ms; no general scrolling-speedup claim. Mac compile only passed. Evidence: docs/PORT-VERIFICATION.md and docs/benchmarks/scale-history-games-2026-10-29.json. T42/T44 remain open for remaining acceptance.

Port acceptance: v0.2.0-alpha.3, source 97a2ef394b1591ba9e0421a2cf376055899ece30; 676 Mac headless tests; games native mouse/picker, 82 fixture requests/13 writes, late drafts/restart/window transfer; both OS binaries unoptimized; no Mac GUI or real Rally writes. ZIP SHA-256 a6f56551249d377e292db78735622e4af59d0e9c2947f79478cba299ab5d0d75. Hosted run 38036468741: 667 Windows tests + callback UI/package/cache passed on alpha.2 source. Detailed evidence: docs/PORT-VERIFICATION.md.

Signed release acceptance: v0.2.0-alpha.4, source 32ab8aeb93dcd7401c32fc3392a19178daf01286, CI 38048069773 all jobs passed. Build 5m26s; 676 headless tests; signed Windows callback + games physical mouse each 82 requests/13 fixture writes; expected Authenticode publisher/timestamp; Mac pinned Developer ID, both Apple logs Accepted, app/DMG stapling and mounted Gatekeeper passed. Published checksums + attestations independently verified. Direct main push; temporary runners removed; no Mac GUI or real Rally writes. Full receipt: docs/PORT-VERIFICATION.md.


Embedded foundation verification, 2026-10-29: games Rust application 689 passed plus one isolated native rendering test; workspace 5 embedded and 7 historical HTTP/config fixture tests passed; legacy real-daemon test skipped. Standalone unchanged Goose fixture passed initialization, session creation, prompt, assistant text, close and Runtime Converse routes for all three required model-name fixtures. No live provider/Rally calls. Mac `cargo check --locked --lib` passed, no Mac tests/GUI. Build policy and formatting/diff audits passed. T36–T38 remain open for live profile acceptance, graphical configuration, recipe/session migration and full workspace integration. No release tag.

Search verification, 2026-10-29: games application 693 tests passed; workspace 2 bounded-search, 5 embedded-store and 7 historical fixture tests passed. Standalone Goose/Bedrock fixture verified Luna-only summary backfill/replacement, original-message preservation and restart deduplication. Native Windows smoke `dev/windows-summary-smoke.py` found a case-insensitive keyword present only in compressed summary, rejected absent keyword, saved visible cheap profile; exactly one Sol conversation request plus one Luna summary request, no query-time model call. Peak process memory 155,545,600 bytes; smoke stopped above 2 GB, not full V45 workload. Binary SHA-256 `48568ac6d90cbd8c721c91d777041e019bdab89110b4ab48a9c89c8588a1121b`; receipt on games `C:\Users\SeanMcNamara\fastrock-040-policy\summary-native-1\acceptance.json`. Mac library check, Windows app build, formatting and build-policy checks passed; no Mac execution or live model/Rally calls. T42/T44 performance acceptance remains open.

Scrollback foundation verification, 2026-10-29: cold LZ4 pages, 16-page/8-MiB decoded-cache budget, direct item/turn indexing and append-stable cursors. Games application 694 tests passed; workspace 4 search/scrollback plus 12 embedded/historical fixtures passed. Roundtrip/random-page fixture covers 10,950 items, UTF-8/tool arguments, live append, empty turns and oversized cache bypass. Native three-turn export retained every question/answer exactly once, no search-summary leakage; six local provider requests, 147,087,360 peak process bytes. Binary SHA-256 `95b1a7c1590a679c765813909d04d5eccb302fae597460927621b4113dce5e34`; games receipt `C:\Users\SeanMcNamara\fastrock-040-policy\scrollback-native-1\acceptance.json`. Mac compile passed. T42 remains open for full large-history GUI acceptance and T44 comparison; this smoke is not the full V45 workload.

Navigation foundation verification, 2026-10-29: native T3 sidebar/header adaptation, separate Rally document strip and permanent Rally project; same-area bulk close preserves dirty Rally documents. Games 694 application tests, one rendering regression, 16 workspace fixtures and standalone embedded Goose fixture passed. Native three-turn smoke also verified independent Rally selection/return/close/reopen, draft retention and navigation through an injected backend failure overlay; only GET requests to local Rally fixture, six local model calls, 162,045,952 peak process bytes. Binary SHA-256 `156cf30c6935f41c21463455f10bf433ae8bf4176196c2ac00ba37d67be47d91`; games receipt `C:\Users\SeanMcNamara\fastrock-040-policy\sidebar-native-2\acceptance.json`. Mac compile and static audits passed. T40 remains open for repository/workspace binding, composer/panel parity and complete orchestration UI; no release tag.

Core startup audit, 2026-10-29: removed automatic login-shell PATH probing and renderer subprocess relaunch. Mac compile passed; Windows library compiled and 693 application tests passed (obsolete relaunch test removed), workspace and embedded Goose fixtures passed. Static audit finds no process launch in src/lib.rs or src/platform.rs. Rally window process migration remains open under T37/T40/T43.

Native-window foundation verification, 2026-10-29: one shared embedded backend, explicit UI ownership for native callbacks/timers/async and blocking tasks, single-target tool/permission routing, per-window input queues, one ordered mailbox writer, and durable same-process Rally handoff. Games 699 application tests, one renderer test, 16 workspace fixtures and standalone Goose fixture passed. Native three-turn plus second-window conversation smoke preserved separate exports, found both current summaries, moved unsaved Rally name/filter drafts out and back, and observed both owner records under PID 1580. Eight local provider calls, local Rally GETs only; peak process memory 176,660,480 bytes. Binary SHA-256 `1c0dab9c60888b7c785a481716871dd9b1360d5994ce5628a65c558efe3602c5`; games receipt `C:\Users\SeanMcNamara\fastrock-040-policy\windows-native-2\acceptance.json`. Mac compile/static audits passed; no Mac execution. Last-window tray continuation and restart recovery remain T43/T45 acceptance work; no release tag.

Tray lifecycle verification, 2026-10-29: native Slint tray, last-window close preserves active work, restore retains conversation state, native menu Quit flushes asynchronous preferences and stops the shared runtime. Games 700 application tests, one renderer test, 16 workspace fixtures and standalone embedded Goose fixture passed. Combined three-turn/two-window/Rally navigation and draft-transfer fixture passed with eight local model calls, local Rally GETs only and 179,818,496 peak process bytes. Binary SHA-256 `9d00955e020a3d93ce9a75f6a23d94cc77e831d1a5a17e8c2d38fcc493b5ebfb`; games receipt `C:\Users\SeanMcNamara\fastrock-040-policy\tray-native-8\acceptance.json`. Both document owners share PID 6468; native window count includes the tray popup. Mac compile, build policy, formatting and diff checks passed. T43 remains open for restart Resume/draft recovery; T44 full-scale comparison and release remain open. No Mac execution or release tag.

Terminal verification, 2026-10-30: 735 application tests, 18 workspace tests, renderer, standalone embedded Goose and full native terminal fixture passed on games. Guarded import/stale revision/recovery, VT/input bounds, final-output retention, closed-history scroll/resize, native copy/paste/Ctrl+C, Escape/palette focus during streaming, detached output anchoring, process ownership, chat/Quit cleanup and no restart replay verified. Native palette and three-turn/two-window/Rally/tray regressions passed. Mac compile/static audits passed, no Mac execution. Terminal peak 163,041,280 bytes; SHA-256 `890b9fd23e6ec191f0b19b3e96877b41519be4cc2509fc551bc019014c5708e2`; receipt `docs/benchmarks/terminal-games-2026-10-30.json`. T47 complete; checkpoints/capability/T3 acceptance remain open. No release tag.

Checkpoint verification, 2026-10-30: 738 application tests, 24 workspace tests, renderer, standalone Goose and native checkpoint fixture passed on games. Exact boundary/config preservation, GC pins, concurrent capture, stale/incomplete review, leases, file/conversation restore, durable partial-restore recovery and approved uncertain-tool read-only loading verified. Terminal/palette/summary/two-window/Rally/tray regressions passed. Mac compile/static checks passed. SHA-256 `83c72f8add308112b3e7c32628c24f59f440bcbd09912703a6e2e3ca89a69989`, peak 150,126,592 bytes; receipt `docs/benchmarks/checkpoints-games-2026-10-30.json`. T48 complete; T50/T51/full acceptance open. No release tag.

Capability controls verification, 2026-10-30: 745 application tests and standalone embedded Goose passed on games. Native extension defaults/add, permission persistence, actual in-process code-mode MCP call, idle mutation guard, new disabled hook plugin, validated/backup hook save, actual Stop hook execution, closed-selection recovery, credential preservation and restart without foreground replay passed. Background summary backfill remains authorized. Native layout screenshot inspected; Mac compile passed. SHA-256 `4c2a33b212a944f5b83369a83f74f7f32336341a43efe3d06dca548243387c2c`, peak 143,155,200 bytes. T50 remains open for recipes; T51/full acceptance open. No release tag.

Recipe verification, 2026-10-30: 748 application tests, standalone embedded Goose, native recipe fixture and capability regression passed on games. Native library create/edit/backup/delete, stale external edit preservation, typed/file parameters, provider rejection, recipe model, prepared prompt, actual embedded workspace tool call, no restart dispatch, and explicit Resume after library deletion verified. Mac compile/static checks passed. SHA-256 `d3a1e714e0806b7e1acf86398ac478160d99b5e99a78b1b8ad9532fbcaa74093`, peak 144,539,648 bytes; receipt `docs/benchmarks/recipes-games-2026-10-30.json`. T50 complete; T51/full acceptance remain open. No release tag.

Review verification, 2026-10-30: games 760 application tests, three repository-review tests, isolated renderer and native compressed/local Review fixture passed. Uncommitted/base/root-commit/custom targets, no source mutation, draft preservation, recovery/busy guards and no restart replay verified. Mac compile only passed; formatting/build/release policy checks passed. SHA-256 `f89c4f4d81d0c8479d257d8300576a2e4d9371cc510c58e0a8e30b09d441a289`; peak 152,690,688 bytes. Receipt `docs/benchmarks/review-games-2026-10-30.json`. T56 shell and full acceptance remain open; no release tag.


Shell verification, 2026-10-30: games 762 application tests, isolated renderer, native !command fixture and interactive-terminal regression passed. Quoted shell syntax/exit codes, timeout/Stop, bounded output, retained rejected drafts, public Goose history/next-turn context, vwork recovery edits and Stop/Quit/forced-crash descendant cleanup verified. Restart never replayed commands; execution made no model request. Mac compile only passed; formatting/build/release policy checks passed. SHA-256 `ba7fda5fa5757a02d7bbb5b2f247bdae37356a72d6d43a27ec62f23f0ed86844`; peak 143,089,664 bytes. Receipt `docs/benchmarks/shell-games-2026-10-30.json`. No release tag.


Side-chat verification, 2026-10-30: games 765 application tests, isolated renderer, native side fixture, delegation and shell regressions passed. Parent streaming, reference boundary, isolated vwork edit, hidden storage, excluded delegation, ordinary isolated directory, draft/Quit/crash recovery, explicit discard and safe ID reservation verified. Mac compile only and static checks passed. SHA-256 `9002f7fe367e2e170caa4f63a84f0b1abbf734174e95f86306da6624e17fe8d7`; peak 153,800,704 bytes; receipt `docs/benchmarks/side-games-2026-10-30.json`. T55 complete; original-window recovery and full acceptance remain open. No release tag.

Window recovery verification, 2026-10-30: games 767 application tests, isolated renderer, original-window native fixture and full native Rally regression passed. Window grouping/geometry, removed-monitor fallback, active chat/document, side and Rally drafts, registry ownership and Quit/crash recovery without dispatch or document flattening verified. Mac compile only and static policy/format checks passed. SHA-256 `1edba0f4bac2f612be38a2b8a2314fc644800a3347067f87e2c05fd818b8613d`; peak 160,894,976 bytes; receipt `docs/benchmarks/window-recovery-games-2026-10-30.json`. T53 complete; guarded deletion/UI audit/full acceptance remain open. No release tag.

RC preparation acceptance, 2026-10-30: 775 Windows application tests, renderer, 30 workspace tests, embedded Goose fixture and Mac compile passed. Native core matrix 33/33 passed; final UI project/command/200%-scale selection checks passed. Full 1,000/eight/10,000 comparison passed without scale reduction; candidate peak process 228,163,584 bytes, tree commit 166,637,568 bytes. Final local SHA-256 `3284f028eb47250efe5ed17fe47556a61c1d3ae3f6813170f3f547ec593ca009`. Exact signed CI matrix remains publication gate; live AWS profiles/final release remain T36/T44. Evidence: docs/benchmarks/rc1-acceptance-games-2026-10-30.json and rc1-scale-{baseline,candidate}-games-2026-10-30.json.

RC2 publication, 2026-10-30: source d2bb0434c4aa38078f26d68ab69cec6913c755c3; CI 41099188723 attempt 2 passed 775 application/one renderer/30 workspace tests, embedded Goose, policy/watchdog and 33 signed native cases plus catalog/scroll. Windows ZIP/checksum/attestation published; independent source/tag/workflow provenance and games Authenticode/timestamp passed. Mac compile only; temporary runner removed. GitHub incident delayed status; cancelled attempt 1 excluded from acceptance. Receipt docs/benchmarks/rc2-release-ci-2026-10-30.json. RC complete; T36/T44 final acceptance remain open.


## §B BUGS
id|date|cause|fix
B1|2026-10-06|32px tail threshold and height-estimate callbacks pull upward scroll back to bottom|V1
B2|2026-10-06|Retained surface pixels assumed valid across Windows remote-display exposure; missing full invalidation|V2
B3|2026-10-06|Slint overwrites link hit with each wrapped-line rectangle instead of accumulating hits|V3; pinned core patch
B4|2026-10-06|Treating automatic content-y corrections as user gestures disables following during streamed row updates|V1; detach on input, never on offset alone
B5|2026-10-06|TouchArea moved fires only during dragging; stopping on hover movement without restarting loses tooltips|V3; handle pointer move and reset the stationary delay

B6|2026-10-07|Upstream protocol migration adds required fields and replaces skill PathBuf with LegacyAppPathString; clean Git merge still fails compilation|Adapt typed paths and protocol constructors; one-time migration, no new invariant

B7|2026-10-07|Development-main protocol fields and path wrappers differ from stable 0.161.0|Adapt release constructors and optional wire capabilities; one-time migration

B8|2026-10-07|Async question metadata rendered as duplicate passive markdown; no input form or ordinary reply route|V6; retained form and upstream question reply envelope

B9|2026-10-07|Extraction omitted workspace Clippy test settings; copied deny lints reject existing test assertions|Own minimal Clippy config retains test assertions and lock-guard checks; one-time migration

B10|2026-10-07|Windows Cargo checkout contains a 266-character upstream snapshot path even when TUI is not linked|Short Cargo cache path plus Git core.longpaths in Windows CI; environment constraint, no new invariant

B11|2026-10-07|Stable Bedrock catalog normalization clears all speed tiers; GUI-only fixtures miss loss of native Astra Ultrafast|V5; minimal provider catalog backport and native Mantle/Runtime/custom Sol regression

B12|2026-10-07|Nine inherited Windows test failures use Unix-only absolute paths, file URLs or displayed separators|Use upstream native test paths and platform-correct URL/display expectations; existing path invariants suffice

B13|2026-10-07|Stable core request builder independently discards all Bedrock tiers even after catalog normalization is fixed|V5; minimal core expression backport and actual HTTP-body regression for Mantle/Runtime, native/future models and unsupported tiers

B14|2026-10-07|Global/posted keys fail to activate guest native menus; GW_OWNER does not identify their owning window|V9; GetGUIThreadInfo ownership + IAccessible default action; standalone native-popup regression

B15|2026-10-07|Pristine stable workspace Cargo.lock requires resolution changes when building helpers; --locked stops packaging after GUI build|Consumer helper manifest compiles unchanged stable entrypoints with the GUI root lockfile and exact Git dependencies, retaining setup asInvoker metadata; stable pin/package invariant covers recurrence

B16|2026-10-07|Mock model catalog omitted the canonical instruction template required by stable Codex; real GUI server never became ready|Add minimal model_messages.instructions_template, parse fixture with upstream schema before Windows smoke, and retain startup logs; existing stable API migration policy covers recurrence

B17|2026-10-07|Rich shaping gave every paragraph range 0..0, clamping cursor geometry and suppressing paint; native user-text right clicks were grabbed before the parent menu; synthetic Ctrl chords used uppercase text|V9; assign rich plain-text byte ranges, explicitly open native text menus, normalize unshifted primary chords, and assert real cursor progression/round-trip plus drag/clipboard/menu behavior

B18|2026-10-07|Completed-turn summary scheduling did not mark the initial missing-cache attempt, allowing sidebar refresh to invalidate and duplicate in-flight inference|V7; share queue bookkeeping and verify exactly two purpose calls for two processed requests on software and GPU renderers

Release evidence: v0.3.0, commit e3494e5943458e61b5209ba7761bdbd02f4922e1; hosted workflow 37697823119 passed all 629 Windows tests and interaction/package gates. The exact ZIP passed software/GPU and question-form smoke tests on games, helper dispatch/startup/manifest checks, and GitHub digest verification. Mac: 638 headless tests and clean Clippy; no GUI launch. See GUI.md §24.

B19|2026-10-07|Installed Apple lipo rejects combined two-architecture -verify_arch invocation even with input-first order|V10; verify slices independently and add real clang/lipo universal-positive plus single-slice-negative headless packaging gate

B20|2026-10-07|allow-jit alone works on arm64 but signed x86_64 V8 traps during code-range setup; unsigned control passes and stable upstream already includes allow-unsigned-executable-memory|V10; reuse exact upstream helper entitlements, keep GUI unentitled, force both architectures through signed IPC/JIT regression before notarization

B21|2026-10-07|Native lzma-sys pkg-config discovery links MacPorts liblzma and adds its search path, also selecting MacPorts libiconv in the ARM GUI|V10; use supported LZMA_API_STATIC build switch, check dependencies before packaging, and test rejection with a real temporary dylib

Release evidence: v0.3.1, source 084b9f8271a61abee6e22630df91f3c8265062dc; Windows run 37721517380 passed 629 tests, interaction gates, Azure signing and attestation. The exact signed ZIP passed signatures/timestamps, helper checks, question forms and software/GPU purpose/selection tests on games. Mac run 37721517143 passed 638 headless tests, dual-architecture signed helper IPC/JIT, both Accepted notarizations, staples and Gatekeeper including the mounted app. Both online/bundled attestations and all eight GitHub upload digests verified. Temporary Mac runner deregistered and removed; no Mac GUI launched. See GUI.md §25.

B22|2026-10-08|Sidebar tooltips use native cursor-relative popups that can leave the screen and cover neighboring rows|V12; single bounded conversation-pane overlay
B23|2026-10-08|Widest-glyph character budget severely underfills normal prose; summary prompt permits compressed labels and requester narration|V12; representative width, measured final fit and explicit natural-language prompts
B24|2026-10-08|Sidebar uses generic update time and open-tab phase as activity/read status; resume writes look like conversation progress|V13; meaningful turn timestamps and separate persistent read state

B25|2026-10-08|Stable 0.162 adds turn lineage, subagent model telemetry and string skill paths|Adapt typed constructors and skill paths; stable API migration, no new invariant

B26|2026-10-08|New pencil tooltip passed plain string to styled-text Slint property|Use explicit markdown conversion; compile-time regression

B27|2026-10-08|Glob protocol import shadows std Result and fixture uses obsolete image field|Explicit imports and current image/detail shape

B28|2026-10-08|New automation measurement borrows an existing item reference; activity read condition nests a collapsible branch|Remove redundant borrow and collapse condition; mechanical lint cleanup, no new invariant

B29|2026-10-08|Preparation validates restored generated-crate provenance before replacing an older upstream cache|Validate source pins first, regenerate, then enforce provenance; verified with deliberately stale cache

B30|2026-10-08|Pending-message smoke used the legacy automation send default, which steers; its first edit scenario did not exercise Queue|Drive the actual composer Queue action for queue edit/delete/race coverage; existing V11/V14

B31|2026-10-08|Independent certificate extraction passed codesign an optional prefix as a separate argument|Use --extract-certificates=PREFIX; exact downloaded certificate and both architectures verified, no product change

B32|2026-10-08|Helper consumer retained windows-sys 0.52 after stable upstream adopted 0.61.2 and pointer handles|Inherit workspace bindings, refresh the lockfile and validate inheritance before builds; existing V10 stable-helper invariant

B33|2026-10-08|Automation inspected only styled-text items, so compiled plain sidebar labels and pencil glyphs were invisible to hit testing|Handle Slint simple, complex and styled text; require a measured thread label in every tooltip fixture; existing V12/V14

B34|2026-10-08|Narrow sidebar drawer was painted after the tooltip, putting its dimming layer above the popup|Paint the pane-bounded tooltip after drawers; existing V12

B35|2026-10-08|Steer-edit fixture assumed slow streaming retains pending input, but native steering immediately interrupts inference; reruns also inherited request logs|Hold a real tool open, require the original steer editor, clear request logs before each run; existing V14

B36|2026-10-08|Legacy upstream recency_at can equal rollout file mtime, which resume advances without conversation work|Use creation plus actual turn timestamps and live work notifications; Windows reopen regression records both caches; existing V13

B37|2026-10-08|Resume emits goal snapshots, including goal-cleared for threads with no goal; GUI treats snapshots as live mutations|Use goal updated_at and ignore clear without a known goal; snapshot/update/clear unit regression and Windows reopen check; V13

B38|2026-10-08|Hosted runner shared IP exhausts anonymous GitHub API quota before stable-version check|Use workflow read-only token only for api.github.com requests; stable check retained

B39|2026-10-08|GPU editor opens after fixed 400ms fixture delay, so automation types before the real form exists|Wait for settled editor open/closed state instead of elapsed time; V14

B40|2026-10-08|Narrow-hover fixture keeps pointer inside a recreated drawer row and assumes its tooltip is ready after 800ms|Enter from outside the row and wait for actual tooltip content before bounds assertions; V12

Imported upstream release evidence (does not verify this Rust/Rally migration): v0.4.0, source 1b512fecad7e28826ef98538a69dd9b05327275a; Windows run 37874908459 passed 633 tests, interaction gates, Azure signatures and attestation. Exact signed ZIP passed question forms, software/GPU purpose/selection and conversation tests on games, including pending edits/deletes/races and stable reopen activity; all signatures/timestamps and native helper IPC verified. Mac run 37874969609 passed 642 headless tests, signed helper IPC/JIT on both architectures, both Accepted notarizations, staples and Gatekeeper including mounted app. Strict Clippy passed; no Mac GUI launched. Online/bundled attestations and all eight public asset digests verified. Temporary Mac runner deregistered and removed. See GUI.md §26 and docs/releases.md.

B41|2026-10-10|Inherited CI/Mac scripts override root codegen units with 16|V15; audit every entrypoint, remove optimization overrides

B42|2026-10-10|External transport migration retained embedded facade/config field assumptions|V16; replace transport types and readonly config snapshot, compile all targets

B43|2026-10-10|New Rally UI assumed unsupported dynamic markup macro and Slint properties|V20; use Rust StyledText projections, supported selection offsets, and compiler-check native controls

B44|2026-10-10|Feedback fixture hardcoded imported client name after Fastrock rebrand|V16; fixture checks Fastrock external client identity

B45|2026-10-10|New proposal test omitted required summary; quit guard reached private migration fields|V19/V20; valid tool fixture, controller-owned quit/write guard, headless + Windows checks

B46|2026-10-10|Automation sampled Rally before queued native callbacks ran, bypassing settled write waits|V20/V22; yield a native event-loop turn after each Rally command; assert dirty/save and rich-write evidence

B47|2026-10-10|Saved-view search used an unsupported nested repeater/conditional expression|V20; conditional child layout and typed Rust predicate callback

B48|2026-10-10|Keyboard FocusScope wrapper inherited a Rectangle background declaration|V20; keep visual properties on Rectangle and compile native focus controls

B49|2026-10-10|Expanded automation was copied before the matching executable finished building|V22; serialize build completion and deploy, record executable hash with fixture evidence

B50|2026-10-10|Board restore compared a partial later page's length to the collection total|V18/V20; compare absolute page end and retain the loaded working set across refresh/restore

B51|2026-10-10|User picker assumed Name; fixture conflated current-user GET and paged User query, hiding an open empty picker|V18/V20; DisplayName/UserName labels/order/search, distinguish fixture endpoints, assert picker closes and no view errors

B52|2026-10-10|Create fixture expected the restored board working set to grow automatically to its new total|V18/V20; wait for retained loaded window, assert create payload/state and updated server totals separately

B53|2026-10-10|Bulk form was declared after its reference picker and intercepted picker clicks|V20/V22; place picker above parent form; real native User-button click must close it

B54|2026-10-10|Changing board group retained later-page cursor, so reload appended duplicate records; screenshot check caught missing error assertion|V18/V20; reset cursor before grouped reload, retain resident working set, assert settled swimlane errors and row count

B55|2026-10-10|All toolbar rows plus fixed 260px narrow assistant exhausted the document height at 900x700|V20/V22; bound toolbar height with native ScrollView and size bottom dock to viewport, inspect narrow document/assistant screenshot

B56|2026-10-10|Selected Rust cache action exports CARGO_INCREMENTAL=0 and discards incremental artifacts despite workflow env=1|V15/V22; use ordinary Actions cache for dependencies and full target, retain incremental setting, policy gate checks runtime environment

B57|2026-10-10|Save replaced entire editor with mutation response, losing omitted fields, complete collections and edits typed while request ran; reload omitted selection hydration|V19/V20; merge acknowledged snapshots, preserve late field/comment drafts, hydrate reload selections, fixture sparse responses and delayed writes

B58|2026-10-10|Generic validation/session error cleared busy during an unrelated in-flight mutation|V19/V20; preserve busy until owning write callback finishes; delayed-write invalid-input fixture checks busy and retained draft

B59|2026-10-10|Fixture created lower-case _type, hiding new artifacts from its case-sensitive mixed query|V18/V20; use canonical payload type, page beyond retained window, assert created row is present

B60|2026-10-10|Hosted OS mouse gesture failed to reach DragArea although Rust tests/build and remaining native callback scenarios ran|V20/V22; hosted callback mode with honest receipt; retain actual mouse requirement on games and upload failure evidence

B61|2026-10-10|Save-and-continue consumed pending navigation after acknowledgement even when a later draft remained dirty|V19/V20; continue only after clean acknowledgement; retain draft/intent and re-show guard; delayed-navigation fixture asserts editor remains open

B62|2026-10-10|Delayed-navigation fixture reset Name to its acknowledged baseline, so no dirty Save-and-continue path existed|V22; use a distinct delayed title and assert later draft remains in the open editor

B63|2026-10-10|GitHub runner config contains UTF-8 BOM; registration succeeded but plain JSON decode stopped listener startup|V23; read utf-8-sig, verify/resume this offline runner, remove registration after its one job

B64|2026-10-10|Generic collection guard treats AllowedAttributeValue _ref="null" as shared object identity; documented unpaged catalog also uses StartIndex=0; simplified fixtures omitted both real WSAPI forms|V24; narrow metadata normalization, retained object guards, headless and Windows regressions

B65|2026-10-10|Symbol fixture linked and deleted temporary object before dsymutil; UUID-only check accepted dSYM without debug sections|V25; retain fixture object, require nonempty DWARF info/line sections and reject empty matching-UUID symbols

B66|2026-10-10|Cargo keeps hash-suffixed link filename inside dSYM after exposing public fastrock binary; filename-based symbol check rejects valid matching UUID|V25; resolve sole DWARF file by UUID and verify sections, hashed-filename regression; preserve failed tag and use stable +build.1 packaging tag
B67|2026-10-25|Goose queue drain and prompt completion formed recursive opaque async Send types|V26; boxed queue scheduling boundary, concurrent/queued prompt fixture and Windows compile

B68|2026-10-25|ACP live item projections omitted mandatory UI lifecycle timestamps; replay-only coverage missed event deserialization|V26; stamp millisecond item lifecycle events and deserialize every live event kind in Windows regression

B69|2026-10-25|Queue persistence referenced an undeclared hash crate|V26; reuse existing base64 path encoding; no new hashing dependency

B70|2026-10-25|UI summary reused Codex permission labels and unfiltered child-thread lookup showed the parent as its own sub-agent|V27; Goose-owned permission summary, live model/provider refresh, reject unsupported child enumeration

B71|2026-10-26|Rally child window dropped explicit CLI backend selection and defaulted to Goose during Codex acceptance|V27; forward connection address/token-variable name to child; native fixtures exercise both backends
B72|2026-10-26|Hosted Windows runner lacked PSGallery registration, preventing Azure signing module installation|Register default repository before signing; preserve failed tag and use stable +build.1; existing V29 signing gate retained
B73|2026-10-26|Setup guidance omitted virtual/host file and skill/instruction boundaries, allowing deliberately disabled Developer to be mistaken for missing ACP capability|Document vwork-only workflow, host-side global instruction setup and 1.56.0 hint loading; no runtime defect established, no new invariant

B74|2026-10-26|Unconditional Windows full-window invalidation, opt=0 raster/text dependencies and monolithic table/tool rows amplify scrolling cost|V31,V32,V33; retained framebuffer, authorized dependency optimization, bounded native rows, same-fixture benchmark

B75|2026-10-26|Replacing shorthand padding while retaining explicit left override produced duplicate Slint binding|Use one binding per edge; compile-time regression, existing V20
B76|2026-10-29|Goose history pages clone whole store; replay builds then discards presentation events; UI waits for activation despite received history|T32; signed 0.3.2 Windows baselines and installed-Goose delayed-MCP reproduction recorded in docs/PORT-VERIFICATION.md; optimization pending, user's severe delay not reproduced with clean config
B77|2026-10-29|Startup benchmark returned empty success for unknown MCP discovery, masking extension failure; reload check assumed uncached tool-list fetch|V34; method-not-found response, activation/initialize/replay assertions, cached catalog allowed; repaired full Windows benchmark passed

B78|2026-10-29|Each Goose activation launches stdio vwork bridge despite persistent database daemon|V35; forward same-name MCP extension through localhost Fastrock route to authenticated daemon
B79|2026-10-29|Compaction targeted whole database but UI required selected workspace|V36; independent database selector and explicit whole-database action
B80|2026-10-29|Manual Windows test launch omitted FASTROCK_TEST_PYTHON; eight embedded Goose fixtures failed before startup|Use installed Python path, matching CI setup; rerun passed 706 tests
B81|2026-10-29|End-to-end MCP probe used internal workspace_info operation instead of advertised vwork_workspace_info tool|V35; use native MCP name; daemon correctly rejected unknown tool
B82|2026-10-29|Selection touch areas stop at text bounds; adjacent layout padding never starts a drag|V37; horizontal selection gutters with unchanged glyph geometry and Windows pointer regression
B83|2026-10-29|Tool results use passive labels; full arguments and single-line commands are absent from expanded details, and copy retains only results|V37; selectable detail text, complete call copy source, retain bounded virtual rows
B84|2026-10-29|Shared-to-native selection focus cleanup resets the TextInput anchor after its pointer event|V9,V37; clear shared state while preserving the newly focused native selection; gutter-to-glyph Windows regression
B85|2026-10-29|0.3.x lock pins shared chrono/uuid below embedded Goose 1.57.0 minimums; individual updates expose next locked conflict|T36; refresh compatible dependency resolution with upstream Git revisions pinned; migration-only, no new invariant

B86|2026-10-29|Optional Goose symbol parser and retained Codex UI protocol link incompatible tree-sitter ABIs|T36; disable optional Goose tree-sitter feature; tools/code mode retained, Goose unchanged
B87|2026-10-29|Broad resolver update chose transitive Rama crates requiring newer Rust than available toolchain|T36; declare Goose minimum Rust 1.94.1 and use compatible-version fallback
B88|2026-10-29|Cargo strips host proc-macro debug symbols despite parent strip=none; rust-objcopy emits macOS 27-invalid LINKEDIT alignment|V46; explicit build-override strip=none, retain unoptimized build scripts; Rust issue 157750
B89|2026-10-29|Embedded workspace fixture compared line-oriented MCP preview with byte-exact file content|T38; verify round-trip via editor read API; fixture-only correction, no new invariant
B90|2026-10-29|Bedrock fixture selected optional Axum OriginalUri extractor absent from minimal build|T36; use standard HTTP Uri extractor; fixture API correction, no new invariant

B91|2026-10-29|Temporary Windows runner used invalid PowerShell variable colon syntax and lost completed process exit codes|Use explicit variable delimiters and Process handle before waiting; fixture harness only
B92|2026-10-29|Historical virtual UI test forbade redb after authorized embedded storage migration|Replace obsolete dependency assertion with queued background compaction contract; V38,V40
B93|2026-10-29|Customized legacy vwork entries could silently retain external stdio fallback|Reject unmappable vwork configuration before activation; embedded discovery fixture; V38
B94|2026-10-29|Session restore passed owned cwd into new borrowed discovery parameter|Borrow cwd at call site; compiler mechanical fix
B95|2026-10-29|Graceful-close request made shutdown fail after a known disconnect|Always abort/join owned tasks after bounded close attempt; disconnect_fails_pending regression; V38,V47

B96|2026-10-29|Shared Slint ContextMenuArea collided with inherited close function, then compiler inlining panicked with Menu plus children slot|Keep native menus inline and pair accessibility labels with roles; retain compile oracle; V1
B97|2026-10-29|Shared Close other tabs crossed Rally/conversation areas and bypassed Rally write/draft guards|Scope bulk close to same kind; reject bulk close while Rally writes/drafts need handling; native navigation fixture; V19,V42
B98|2026-10-29|Backend status overlay covered the permanent Rally sidebar project|Limit overlay to conversation pane; native injected failure still permits Rally navigation; V42
B99|2026-10-29|Inherited startup code launched a login shell and Linux renderer replacement process|Remove startup probes/relaunch; inherit environment and report renderer failures in process; V38

B100|2026-10-29|Multiwindow compile used immutable method as mutable controller callback and lacked ComponentHandle import|Use closure adapter and import trait; V48
B101|2026-10-29|New native windows exposed singleton callback routing, duplicate mailbox writers and Rally assistant registration/close races|Window-scoped callbacks/tasks/input, shared ordered mailbox writer, attach-before-prompt and temporary-session cleanup; V48,V42
B102|2026-10-29|Weak mailbox registry could replace an actor while its last writes drained|Retain sender through runtime shutdown; dropped-handle reattachment regression; V48
B103|2026-10-29|Window-close path saved UI preferences synchronously on the Slint thread|One coalescing background writer, flush on explicit shutdown, latest-save/error regression; V47
B104|2026-10-29|Slint tray attempted its one-time native initialization before the async icon arrived, leaving no tray|Construct tray only after decoding its initial icon; native close/background/restore/menu-Quit fixture; V47
B105|2026-10-29|Tray fixture treated Winit's transparent WS_VISIBLE event target as a user window and destroyed callback delivery with WM_CLOSE|Exclude internal event window from native window enumeration; retain timeout diagnostics; V47,V48
B106|2026-10-29|Synthetic End/Return did not activate the native tray menu, repeating B14's modal-menu driver limitation|Use process-owned IAccessible default action on the verified Quit Fastrock item; V47
B107|2026-10-29|Queue dequeue and dispatch evidence used separate files; restart could expose an uncertain send as pending and a later add could drain it|One atomic queue/dispatch record; recover pending work paused and quarantine uncertain sends; v41 queue crash-boundary fixtures and explicit Resume UI; V41,V47
B108|2026-10-29|Native fixture captured clipboard before its deferred Copy callback executed|Yield after native Copy before capture; recovery fixture verifies copied record; V41
B109|2026-10-29|Goose replay changes turn/user IDs; retained live projection duplicated interrupted prompt|Replace server projection on reattachment; retain pending/unsent input and notes; v41_goose_reload_replaces_live_ids_and_keeps_pending_and_unsent plus native visible-history export; V41,V43
B110|2026-10-29|Failed completion persistence retained a dispatch claim that Resume could not clear|Quarantine the in-memory record; disk evidence remains recoverable; v41_failed_completion_save_remains_reviewable_and_resumable; V41,V47
B111|2026-10-29|Recovery fixture expected live unpaused state after explicit Quit had closed the session|Assert persisted unresolved evidence is paused for next launch; native recovery fixture; V41,V47
B112|2026-10-29|Slint globals retained rows/cards/editors after document switches and closing|Clear obsolete document models and assistant buffers; native navigation fixture checks detached editor models, zero retained rows after close and successful reopen; V42

B113|2026-10-29|Open chats/drafts existed only in memory; backend reattachment dispatched pre-start inputs automatically|Atomic coalesced session snapshots, explicit Resume, review-only recovered local sends and durable attachment paths; V41,V47
B114|2026-10-29|Snapshot capture moved non-Copy reasoning choices from borrowed state|Clone optional reasoning choices; compile oracle; no new invariant
B115|2026-10-29|Native recovery fixture decoded UTF-8 dumps with Windows locale encoding|Read JSON explicitly as UTF-8; source/recovered files preserved identical Unicode; V47
B116|2026-10-29|Composer cleared input before backend rejected a send to a recovered paused queue|Check local/backend recovery pause before changing the draft; native recovery send-refusal check; V41,V47
B117|2026-10-29|Process-recovery fixture used a fixed delay for asynchronous summary completion|Wait on the shared worker becoming idle after turn completion; V44,V47

B118|2026-10-29|Release GUI fixtures still selected removed external ACP backends|Exercise embedded Goose against isolated local Bedrock/MCP fixtures; preserve native Rally/selection/scroll coverage and memory caps; V38,V39,V42,V46
B119|2026-10-29|Local provider fixture compared prompts including Fastrock turn-context metadata|Strip the appended turn-context before choosing deterministic fixture responses; native embedded streaming/cancellation fixture; V39

B120|2026-10-29|Workspace project module inherited sha2 from nonexistent workspace dependency entry|Declare matching direct dependency; manifest/compile oracle; no new invariant
B121|2026-10-30|Recovery fault test expected Stop success despite new durable pause write failure|Assert explicit save error, actual cancellation and retained uncertain dispatch; V41,V55
B122|2026-10-30|Fixture assumed Bedrock toolResult status preserves MCP isError; unchanged Goose returns refusal text with success status|Assert actual ownership refusal and absent effects; fixture-only correction; V55
B123|2026-10-30|Delegation fixture used terminal /stop command instead of conversation Stop|Click native Stop; assert child stream ended before Quit; V55
B124|2026-10-30|Recovery fixture parsed Goose synthetic interrupted-tool text as a current JSON tool reply|Treat combined new user prompt as turn start; preserve interrupted history; fixture-only correction; V55
B125|2026-10-30|Crash fixture inspected lazy child queue before opening that child|Open restored child without Resume; assert paused native state, uncertain dispatch and no repeated provider call; V41,V55
B126|2026-10-30|Native dump reported only local draft pause, hiding authoritative Goose queue pause|Dump the same combined recovery predicate used by composer; crashed-child native fixture; V41,V55
B127|2026-10-30|Goose settings nav id was absent from accepted page catalog, preventing return from another page|Register Goose/Schedules pages; native schedule navigation fixture; V42,V56
B128|2026-10-30|Schedule delete callback held a Slint global borrow while resetting the controller form|Reset form before borrowing the global; compiler verification; V56
B129|2026-10-30|Schedule Stop used metadata revision and storage availability, so publication/save failure could reject cancellation of the same run|Guard Stop by occurrence identity; retain cancellation after storage errors; v56 stop-identity test; V56
B130|2026-10-30|Schedule UI fixture changed fields before deferred New/Edit callbacks reset the form|Yield after native callbacks before typing; fixture correction; V56
B131|2026-10-30|Queue persistence test counted scheduler state as another conversation queue|Exclude scheduler metadata while retaining pending-input assertion; V41,V56
B132|2026-10-30|Weekly schedule lookup stopped after seven days, losing the next occurrence after a DST gap|Look through following week; v56 missing-Sunday date fixture; V56
B133|2026-10-30|Restored schedule source absent from session cache could leave editor pointing at another conversation|Include retained schedule sources in native selector; V56
B134|2026-10-30|Goose ACP session paths use internal provider registry instead of host factory, bypassing factory-only provider restrictions|Validate before new/load/switch and filter native choices; V38,V57
B135|2026-10-30|Passing validated default provider explicitly makes Goose choose registry model instead of saved default|Validate default without changing ACP selection semantics; native saved-Luna route fixture; V52,V57
B136|2026-10-30|New provider tests edited legacy GOOSE_PROVIDER after Goose migrated it to active_provider|Use public provider setter and current fixture schema; V52,V57

B137|2026-10-30|Webhook wiring used parent-only listener visibility and compared String to SharedString|Expose listener to Goose module and compare string slices; compiler verification; V58
B138|2026-10-30|Receipt validation omitted paused/idle outcomes used by delegated runs|Map uncertain terminal outcomes to review-only receipts; receipt recovery test; V56,V58
B139|2026-10-30|Webhook saturation could exceed snapshot size at write time and disable existing schedules|Reject oversized proposed snapshots before storage mutation; v58 capacity-preservation test; V56,V58

B140|2026-10-30|Standalone embedded Goose fixture did not include the provider-policy dependencies added to cheap profiles|Compile the same policy/setup modules in the standalone fixture; V44,V57,V59
B141|2026-10-30|Goose model metadata HashMap order could spuriously invalidate an unchanged profile revision|Canonicalize nested object order before hashing; v59 revision-order test; V59
B142|2026-10-30|One moved-app native fixture timed out waiting for summaries; four subsequent diagnostic runs passed; cause remains unresolved|Retain phase/count-only diagnostics and fixture provider observations; do not treat as RC acceptance; V44,V59

B143|2026-10-30|Vwork native fixture selected catalog row 1 after a fork, which could be the child instead of the parent|Select the task workspace through the native catalog filter; preserve explicit integration checks; V49,V50

B144|2026-10-30|Palette navigation removed focused composer; Rally had no focus target for subsequent global keys|Focus shared chrome before new view focus; native Rally→palette roundtrip; V60
B145|2026-10-30|Palette used only sidebar snapshots, omitting current title of unfinished first turns|Merge live chats before cached rows, deduplicate by identity; native running-chat navigation; V60

B146|2026-10-30|Native palette fixture read selection before injected arrow event reached UI loop|Yield after key dispatch before snapshot; fixture correction; V60

B147|2026-10-30|Weak store owner expired before Engine destructor released redb file lock; overlapping reopen failed|Per-home ownership slot waits for explicit completed close; deterministic failure reproduced before fix, passes after; V40

B148|2026-10-30|Fastrock treated Goose model catalog as allowlist; custom Opus ID vanished after switching models|Use public Goose model-switch API for bounded explicit IDs; native model field and switch-back regression; effort/provider constraints retained; V39

B149|2026-10-30|Effort fixture compared raw model URL with unescaped ID; AWS correctly encoded colon|Decode fixture path before exact ID comparison; verify low/high effort in actual request bodies; V39

B150|2026-10-30|Terminal component root referenced parent geometry outside its scope; Slint compile rejected it|Use bounded preferred panel height; V61
B151|2026-10-30|Terminal layout inferred minimum from its parent-dependent height; compile also rejected String error propagation|Preferred/max height with fixed minimum avoids parent sizing cycle; explicit error conversion; V61
B152|2026-10-30|Terminal clipboard fixture captured before posted native Copy callback ran|Wait for event-loop callback before observing clipboard; B146/V61
B153|2026-10-30|Terminal focused during initialization before deferred has-focus tracker sampled it; global Escape handler saw false and interrupted model|Initialize focus state and use synchronous gained/lost callbacks; native active-stream Escape regression; V61
B154|2026-10-30|Terminal chat-close fixture invoked nonexistent thread tab action, then toggled retained terminal off|Use actual close-tab command; inspect owned PID before checking exit; V61
B155|2026-10-30|Global terminal visibility made first toggle on a different chat hide an absent panel|Open a terminal whenever selected chat has none; V61
B156|2026-10-30|Terminal output reset detached scrollback offset after vt100 advanced its anchor|Preserve parser anchoring; delayed-output native viewport regression; V61
B157|2026-10-30|Palette always returned focus to composer, losing the newly added terminal focus target|Retain terminal origin through palette dismissal; active-stream native regression; V60/V61
B158|2026-10-30|Checkpoint fixture treated git2 0.21 reference name Result as Option|Use is_ok_and; compile oracle; V62
B159|2026-10-30|Upstream session/load activates pending or already-approved tool continuations; ordinary restore/restart could replay uncertain work|Read public stored history without activating an agent while tools or restore are unresolved; explicit safe checkpoint/fork required; v63_uncertain_history_is_read_only_without_activating_tools; V41/V63
B160|2026-10-30|Recovery projection moved non-Copy Role; test used Value for JsonObject and Display for Vec|Borrow role, use object map and JSON serialization; compile oracle; V63
B161|2026-10-30|Native recovery fault was compiled out because application profile disables debug assertions|Gate deliberate interruption on explicit UI automation plus fixture flag; rerun identical application bytes; V63
B162|2026-10-30|Turn became idle before durable queue settlement and completion notification; restore could race the old completion event|Keep active until settled and emit completion under the state lock; deterministic queue-barrier test failed before fix; v63_turn_remains_busy_until_completion_is_durable_and_emitted; V41/V63

B163|2026-10-30|Added direct regex dependency but metadata --no-deps did not refresh lockfile; locked build refused|Resolve offline once, then verify locked builds; V46

B164|2026-10-30|Capability entry declared row, colliding with inherited Slint grid property|Use item property; native compile/fixture; V42

B165|2026-10-30|Capability fixture hashed pre-migration input, but Goose adds platform defaults on read/write; first hash-order diagnosis was incomplete|Take revision from public loaded snapshot; canonicalize object order separately; v64 preservation/stale fixture; V64
B166|2026-10-30|Capability fixture clicked conditional action in same event turn as row selection|Wait for native layout after selection; V42

B167|2026-10-30|Goose public config read skips malformed YAML and write path can replace it as empty|Validate bounded writable config before startup/native edits; preserve bytes and redact parser details; V65

B168|2026-10-30|Standalone Goose fixture imports shared settings modules by path and lacked new config guard dependency|Import guard in standalone harness; keep guard tests independent of app-only modules; V65

B169|2026-10-30|New hook-plugin button was wired to a controller action absent from its dispatch match|Add explicit dispatch and native create/persist regression; V64

B170|2026-10-30|Capability page ScrollView distributed spare height into oversized buttons and selector|Use preferred content height and top alignment; inspect native screenshot; V42

B171|2026-10-30|Capability restart fixture counted authorized background summary backfill as foreground replay after cancellation|Assert no non-summary provider dispatch, retain all captured requests; V44,V47

B172|2026-10-30|Capability protection used displayed names only; custom vwork alias could detach workspace tools|Protect configured vwork commands and persisted session binding aliases, exact tool prefix; V64

B173|2026-10-30|New recipe page referenced nonexistent Theme.panel/bg properties|Read theme tokens and use Theme.surface; compile native Slint before fixture; V42

B174|2026-10-30|Recipe fixture changed dirty state before queued New pointer event, disabling New before dispatch; waiting after content was too late|Wait immediately after New pointer event, before setting content; V66

B175|2026-10-30|Saving a newly created recipe opened its document but left library rows stale|Refresh catalog after document reload; native saved-library/deletion fixture; V66

B176|2026-10-30|New chat sidebar waited for completed-turn catalog; project selectors/header exposed generated store/workspace IDs|Cache new ordinary chats until catalog catches up; persist project identity separately from display label; V67

B177|2026-10-30|Visible question/empty-state/help/tool text retained Codex branding after removing Codex backend|Use agent/Fastrock wording and Fastrock documentation; expose new Goose pages in palette; V42

B178|2026-10-30|Fresh Goose session projected absent lastMessageAt as epoch zero; live sidebar retained empty preview during first stream|Use creation time before first message and update cached preview on first send; native age/title assertions; V67

B179|2026-10-30|New sidebar section rows omitted from visible-title budget height match|Account for section height in virtual viewport; exhaustive compile check; V68

B180|2026-10-30|Broad automation match anchor inserted sidebar callbacks into PendingMessageState handler|Move callbacks under explicit Step::Sidebar anchor; compile fixture interface; V68

B181|2026-10-30|Organization fixture searched an older prompt keyword absent from title/current snippet and its synthetic summary|Wait for summaries, search the actual fixture summary keyword; collapsed-group assertion unchanged; V44,V68

B182|2026-10-30|Audit found native Delete exposed ThreadDelete while embedded adapter had no matching route|T54: add guarded public Goose deletion and native fixture before RC; V42

B183|2026-10-30|Goose failed turns return runtime to Idle, bypassing SystemError-only snooze wake and failure dot|Wake on failed TurnCompleted and show retained last_error while idle; native delayed HTTP failure fixture; V13,V68

B184|2026-10-30|Delayed HTTP-500 fixture assumed one request but unmodified AWS SDK retried three times|Allow bounded upstream HTTP retries; assert resulting native failure/wake and no timer/restart dispatch instead; V68

B185|2026-10-30|Native drag fixture helper lacked Slint Model trait import and initially matched Pending dump instead of Sidebar|Scope automation edits to explicit Step::Sidebar, import Model, compile before native acceptance; V68

B186|2026-10-30|Pinned chats fetched outside catalog page one lacked rename/archive/delete lookup and retained-title refresh|Include retained metadata in actions; update retained titles from name events; V68,V69

B187|2026-10-30|Title unit passed ambiguous into() to Goose generic name setter|Pass string directly; Windows workspace compile; V69

B188|2026-10-30|Turn completion could publish Idle before summary replacement was queued|Queue summary before Idle; reject title generation while its summary is pending/retrying; V44,V69

B189|2026-10-30|Last title completion could empty pending rows before final batch acknowledgment, allowing old completion to clear a new batch|Keep explicit running state through final UI acknowledgment; V69

B190|2026-10-30|Native Rename serialized thread/name/set while adapter only matched thread/setName, exposed by stale-title race fixture|Handle canonical typed method, retain legacy alias; typed rename unit and native stale-name fixture; V69

B191|2026-10-30|Audit found side-chat forks ignored ephemeral/developerInstructions and their boundary injection route was absent|T55 before temporary-session recovery acceptance; V41,V42,V63

B192|2026-10-30|Native queue reorder/send actions had no embedded canonical routes|V70: implement exact-list reorder and guarded explicit selected dispatch; typed/native fixtures
B193|2026-10-30|Automatic queue start failure left queue unpaused, allowing later enqueue to retry without a new decision|Pause failed queue starts and preserve pending/dispatch evidence; V41,V70

B194|2026-10-30|Legacy cross-chat delivery explicitly started interrupted queues; a UI pause check could race backend recovery events|Remove automatic explicit-start path; embedded queue/add alone decides automatic dispatch under backend gate; V41,V70

B195|2026-10-30|Removing legacy queue auto-start left a missing match-arm comma|Fix syntax; formatter then locked workspace compile before fixtures; V70

B196|2026-10-30|Queue fixture assumed repeated-label click selected first row; native helper deliberately selects last|Keep chosen message last; verify exact provider order after real native Resume & send click; V70

B197|2026-10-30|Native @ search walked virtual conversation scratch directory, omitting compressed source and risking wrong local image lookup|Use revision-aware bounded vwork metadata search; virtual paths remain source mentions; V40,V71

B198|2026-10-30|Review picker invoked Git subprocess helpers and canonical review/start had no embedded route|Use in-process Git/vwork reads and guarded Goose turn; V38,V72
B199|2026-10-30|Review catalog assumed pre-0.21 git2 string accessors; installed API returns Result|Propagate explicit string errors; locked Windows compile; V72
B200|2026-10-30|Removed legacy review constants while picker detail still referenced COMMIT_LIMIT|Use accurate local-HEAD/virtual-base detail; locked compile; V72
B201|2026-10-30|Review fixture assumed Git initial branch master; games config selects main|Explicit fixture feature branch; recovery test requires explicit Resume after interruption; V72
B202|2026-10-30|Legacy Review response unconditionally set Running after asynchronous turn notifications, potentially resurrecting a completed turn|Use authoritative turn events; reply only reports errors; V41,V72

B203|2026-10-30|Native !command submitted unsupported thread/shellCommand and named Codex in confirmation|Connect explicit owned shell, public Goose history, durable recovery and bounded output; V38,V41,V61,V73
B204|2026-10-30|Portable PTY CRT argument escaping corrupted cmd.exe inner quotes; child command failed before Stop fixture could find Resume|Direct raw shell launch, Windows suspended start then job assignment before resume; retain PTY only for interactive terminal; V61,V73

B205|2026-10-30|Public Goose ID allocator uses daily maximum; deleting its highest session permits ID reuse against retained Fastrock state|Reserve higher empty hidden ID before public deletion; V74
B206|2026-10-30|Side forks ignored ephemeral flag and boundary route; restart discarded side state and pending first questions|Hidden isolated side storage, persisted boundary, safe recovery and retained failed input; V75

B207|2026-10-30|Side fork inherited parent goal/TODO and unbound vwork/app MCP routes; failed retry could create an ordinary conversation|Clear active goal/TODO via public state API, retain only isolated vwork bindings, retry canonical side fork; V75

B208|2026-10-30|Side native fixture requested hold prompts with nonstreaming provider config|Enable fixture streaming for cancellation/crash checks; V75

B209|2026-10-30|Bedrock merges adjacent hidden boundary and user question; fixture interpreted their combined text as its command|Ignore exact control-message block only in fixture command parser; assert full provider body preserves boundary; V75

B210|2026-10-30|Open-chat restore flattened every native window into MAIN; Rally retired-store recovery could also flatten child documents before ownership restoration|Restore window groups and geometry, preclaim child registries, persist active selection after both stores load; V76

B211|2026-10-30|Window capture assumed Slint position returned Result; pinned API returns PhysicalPosition directly|Capture concrete position; locked Windows compile; V76

B212|2026-10-30|New window fixture had an unmatched closing parenthesis|Compile fixture before native execution; V76

B213|2026-10-30|Native permanent-delete action had no embedded Goose route or batch control; app sidecars could outlive deleted history|Guarded public deletion, durable cleanup and native batch results; V74,V77

B214|2026-10-30|Deletion state added to Adapter but omitted from completion-race test fixture|Initialize fixture state; locked Windows test compile; V77

B215|2026-10-30|Deletion UI assumed sidebar index stored summaries and accessed private selection state|Read summary list; use organization-owned deselection; locked Windows compile; V77

B216|2026-10-30|Late-draft preservation moved non-Copy effort from a borrowed tab|Clone provider effort into fresh draft; locked Windows compile; V77

B217|2026-10-30|Deletion fixture assumed ordinary chats persist a virtual-workspace binding|Locate durable queue instead; native fixture retry; V77

B218|2026-10-30|Deletion batch handler was attached to per-thread organization dispatch; native Delete did nothing|Attach handler to batch dispatch; native pointer acceptance; V77

B219|2026-10-30|GUI cache save merged removed manual titles back from disk; interrupted deletion could leave cached content after restart|Persist title tombstones and reconcile completed deletion IDs on startup; V77

B220|2026-10-30|Deletion fixture decoded the UTF-8 recovery snapshot with Windows locale encoding|Read JSON as UTF-8; native late-draft round trip; V77

B221|2026-10-30|Sidebar cache startup, image mention validation and Open logs performed filesystem IO on the Slint thread|Background hydration with race guards; attachment-worker validation and async log creation; V67,V78

B222|2026-10-30|Startup deletion reconciliation persisted caches and organization per ID; early organization load could reject cleanup|Batch each bounded page and permit owner-serialized Forget before hydration; V77,V78

B223|2026-10-30|Temporary explicit close deleted Goose history but retained queue/binding metadata; late completion could rewrite it|Durable temporary discard and queue synchronization before owned-sidecar removal; V80

B224|2026-10-30|Visible slash commands used Codex-only pickers/routes, New reused compressed workspace scratch directory, Changes depended on unavailable Goose diff notifications|Goose-aware command availability/routing, isolated project creation and explicit native diff preview; V79,V80

B225|2026-10-30|Combined native matrix omitted supported output arguments; reused old fixture directories before app launch|Unique per-case evidence paths, explicit seed executable and optional Rally output; V45,V54

B226|2026-10-30|Project modal focused disabled loading input and lacked capture-phase Escape; branch chooser defaulted to HEAD regardless of saved value|Focus modal while loading, focus ready input, capture Escape, restore editor focus and synchronize branch index; native close assertion; V79

B227|2026-10-30|Visible Diagnostics retained Codex-only configuration controls/names and synchronously created folders|Goose-aware diagnostics, runtime wording and background folder creation; native commands fixture; V38,V78,V80

B228|2026-10-30|New project fixture compared Windows verbatim-path spelling; command fixture invoked text-only Copy All on diff tab and read stale clipboard|Compare filesystem identity, use native Copy diff control, simplify displayed repository path; V79,V80

B229|2026-10-30|Project branch binding used Slint std-widget-internal index-of unavailable to application models|Pure Rust callback over bounded branch model; retain native saved/invalid-ref coverage; V79

B230|2026-10-30|Commands fixture captured clipboard before deferred native Copy diff events ran|Yield after pointer dispatch before reading clipboard; V80

B231|2026-10-30|Legacy Goose sessions inherited tools for listing, but public removal started from absent/empty stored selection; Summon restriction erased defaults then failed restore|Materialize inherited tools before activation with public SessionManager API; preserve explicit restrictions/corruption; V81

B232|2026-10-30|Slint ComboBox model initialization replaced current-index binding; typed/saved reference changed while branch label stayed HEAD|Explicit index synchronization plus native rendered-label selection regression; V79

B233|2026-10-30|Active help/transcript/settings browser launchers could block Slint; restart toast still named Codex|Shared background launcher, preserved native-link fixture routing and Goose restart text; V38,V42,V78

B234|2026-10-30|RC1 Windows CI inherited Git core.autocrlf=true; checkpoint fixture committed LF but expected original CRLF|Pin repository-local autocrlf=false against synthetic global true; verify seed blob bytes; seven games tests passed; no application change; RC1 signing/publication skipped; V23,V62,V63

B235|2026-10-30|Startup backfill ran provider requests during foreground turns; atomic cancellation flag only checked between potentially 120s requests; reported three-minute live delay not yet attributed|Shared foreground guards, cancel in-flight future, requeue after whole turn; V82

B236|2026-10-30|Goose plugin discovery registers missing entries by serializing entire YAML; startup discarded user comments|Register directories losslessly before public discovery; staged public setters preserve native settings comments too; V83

B237|2026-10-30|Hook setup always installed managed policy then migrated existing user policy to same executable; each shell call ran both|Reuse existing user policy and remove owned duplicate action; preserve custom actions and original backup; V84

B238|2026-10-30|Lossless YAML integration inserted document CST nodes into mapping values; semantic guard rejected edits and preserved source|Insert typed flow value nodes from wrapper mapping; existing and new settings regressions; V83

B239|2026-10-30|Goose parameter setters also migrate/remove legacy provider keys; syntax-node copying ignored destination flow style|Diff normalized private drafts to exclude incidental migrations; insert flow CST values and verify effective config through Goose before commit; V83

B240|2026-10-30|YAML data-map builder ignored flow context, producing invalid nested values despite semantic conversion|Use JSON-compatible flow CST nodes for changed Goose parameters; retain semantic equivalence guard; V83

B241|2026-10-30|Tracing-only latency records had no installed subscriber in GUI process|Expose bounded atomic last/peak timings in native Diagnostics independently of tracing; V82

B242|2026-10-30|Review found top-level draft replacement could lose fields absent from Goose normalization; later fixture failure had separate numeric serialization cause|Apply requested deltas recursively to original YAML; unknown nested plugin fields regression; V83

B243|2026-10-30|Mutable JSON indexing could panic on malformed user hook shapes during migration|Use checked shape access; reject malformed managed hooks without rewriting original; V65,V84

B244|2026-10-30|Unified serde_json arbitrary_precision serializes numbers as private marker objects through Goose generic YAML setters|Convert JSON-valued parameters via JSON text to YAML values before public setters; preserve numeric unknown fields; V83

B245|2026-10-30|Native provider fixture assumed block YAML and migrated active_provider key; lossless preservation broke test-only scalar replacement|Accept current/legacy provider scalar in both YAML styles; V52,V83

B246|2026-10-30|Signed RC3 effort fixture sampled Clear after fixed 600ms while sessionChanging=true; later new conversation correctly used cleared default|Bounded wait for Goose controls before dependent actions/assertions; preserve timing evidence; V39,V83

B247|2026-10-30|New automation readiness predicate called ModelRc::row_count without Model trait import|Import Slint Model; Windows/Mac compile gate

B248|2026-11-02|Compact still dispatched retired _goose/unstable/session/compact; embedded Goose 1.57 only offers slash-command compaction and native acceptance omitted it|Route through session/prompt with full turn lifecycle; add typed and real embedded native compaction regression; V85

B249|2026-11-02|Compaction fixture assumed snake_case visibility fields; Goose stores camelCase metadata|Use upstream userVisible/agentVisible schema; product compaction already succeeded; V85

B250|2026-11-02|Restart fixture omitted explicit Resume; normal Send stayed paused while Compact bypassed native restored-chat guard|Require Resume for Compact like Send; fixture exercises refusal then explicit Resume before context-continuation check; V41,V47,V85

B251|2026-11-02|Compaction steering refusal did not match native cannot-steer classification, preventing automatic queue fallback|Use recognized refusal wording and assert typed steering guard; V85

B252|2026-11-02|Disabled-command fixture exported backend history, omitting the UI-only pre-dispatch refusal|Assert visible transcript export for refused command; retain complete-history exports for real compactions; V85

B253|2026-11-02|Goose hides Developer shell but command hooks spawn sh without no-window flag; GUI process supplies no inheritable console, so vwork pre-tool hook opens window|Allocate windowless console via documented Windows API before threads; preserve stdio and Goose source; native hook/shell visibility regression; V86

B254|2026-11-02|Console fixture assumed MCP-style __shell suffix for public platform tool|Resolve shell from actual provider tool catalog and retain request evidence; V86

B255|2026-11-02|Console fixture returned empty JSON with block-on-failure, so real Goose correctly rejected shell calls|Return explicit allow decision; observed old SessionStart/PreToolUse/Stop consoles confirm regression; V86

B256|2026-11-02|Console fixture confused Bedrock tool-result transport status with shell exit status; Goose delivers exit 7 in result text|Assert actual shell output/exit report without changing upstream provider semantics; V86

B257|2026-11-02|Signed RC6 project fixture sampled after fixed one-second load delay; captured busy=true/ready=false, later saved/restored correct state|Bounded native project load/save/close waits; preserve all assertions and failed CI evidence; RC6 unpublished; V79

B258|2026-11-03|Vwork copied/fsynced entire healthy redb and checked all data on every Engine open; no-op schema/table commits repeated|Clean probe before snapshot; snapshot/full check only before recovery, preserve V25 corruption guarantees; vwork V30, V87

B259|2026-11-03|Three-second health deadline included cold Engine open; cancellation discarded OnceCell initializer, while temporary Connections could repeatedly close/reopen store|Shared independent opening completion, core-owned pool and initialization outside operation deadlines; V87

B260|2026-11-03|Status-first sidebar repeated identical project paths across categories; Settled displayed threads by default|Project-first layout, independent persisted category expansion and hidden-by-default Settled; V88

B261|2026-11-03|Targeted Cargo update reselected unrelated Windows dependency edges while enabling local vwork patch, causing broad rebuild|Preserve existing lock dependency edges; change only Fastrock/vwork package identity, validate with --locked before CI; V39

B262|2026-11-03|Large-store baseline safely aborted on unreadable host heartbeat; generic error discarded cause although monitor stayed healthy; tenfold reduced comparison passed|Bound transient missing/permission read retries to 40ms, retain freshness/reserve checks and report error category; watchdog regression; V45,V87

B263|2026-11-03|Large fixture seeding filled redb default 1GiB cache and hit the hypervisor reserve cap before app measurement|Seed payload with a 32MiB cache; app cache unchanged; keep guard and tenfold fallback; V45,V87

B264|2026-11-03|Conversation picker filtered engine scope only, exposing providers with blank credentials/model configuration|Cache local readiness off UI thread; preserve valid credential helpers and setup choices; V89

B265|2026-11-03|Selector button and ComboBoxes stretched across composer; backend branding exposed throughout captions|Content-sized native layouts and functional text; V91

B266|2026-11-03|Slint rejects explicit width together with explicit min-width on one component|Use content-bounded width alone, which fixes both layout bounds; V91 compile gate

B267|2026-11-03|Explicit-width children retained Slint automatic centering, putting labels after fields and centering the model button; user rejected screenshot|Anchor labels/button at x=0 and fields at fixed label offset; prevent action row stretching; native alignment assertions; V91

B268|2026-11-03|Text visitor omits ComboBox popup trees and End is not a supported selection key; global pointer driver is desktop-size dependent|Use native control click and supported DownArrow selection; preserve actual widget coverage; V91

B269|2026-11-03|Local unit-driver job assignment raced a zero-test executable exiting successfully|Accept already-completed zero exit; kill/fail any live uncontained process; benchmark watchdog unchanged

B270|2026-11-03|Branding cleanup capitalized leading Cannot steer, breaking case-sensitive queue fallback (existing V85 regression caught it)|Retain recognized cannot steer phrase in functional session wording; V85

B271|2026-11-03|Native fixture read UTF-8 UI dumps with Windows locale encoding, losing the triangle glyph; alignment assertion omitted button padding|Use explicit UTF-8 and compare padded text origin with label origin; actual speed selection passed; V91

B272|2026-11-03|Memory first compile omitted redb ReadableTable and used a dev-only async-trait in production decorator|Import public trait and promote existing macro dependency; V93 build verification

B273|2026-11-03|Memory native cancellation fixture assumed a six-second wait drained three debounced jobs|Isolate stalled-request scenario after restart with one pending turn; V92

B274|2026-11-03|ACP provider factory decorates inventory, not conversational providers; unit decorator checks missed absent model context|Actual provider fixture required; use public in-process builtin recall tool, document transient injection blocker; V92

B275|2026-11-03|Restore migration treated public extension-state Option as Result|Convert missing state to descriptive error; compile checks

B276|2026-11-03|Native fixture invoked Forget before queued Slint row selection reached controller; sent empty fact ID|Wait for selection event before destructive fixture action; V93

B277|2026-11-03|Memory migration recognized developer by name alone, including filtered or external tools|Require unrestricted builtin/platform developer; restricted-selection regression; V92

B278|2026-11-03|Selected memory editor stretched action buttons vertically|Bound action row to native control height and keep editor unstretched; native screenshot; V93

B279|2026-11-03|Release benchmark launched in SSH service session; scrolling dispatched but native presentation captured zero frames|Existing frame-count gate rejected run; document desktop/asuser requirement and rerun with live memory guard; V33,V45

B280|2026-11-03|Legacy summary fixture classified idle memory extraction as a foreground answer, breaking request counts/numbering; priority/console fixtures shared assumption|Separate memory accounting and valid empty extraction response, force learning during summary regression; retain failed RC10 tag and publish corrected fixtures under RC11; V44,V92

B281|2026-11-03|RC11 hosted Windows runner failed PowerShell Gallery registration with missing NuGet -source value after Rust tests passed|Retry failed Windows job on fresh runner with identical source/build inputs; repository setup and signing passed on attempt 2; all publication gates retained; no application change

B282|2026-11-03|Every thread restore opened redb to inspect the checkpoint journal before displaying history; static MCP registration also probed redb; embedded open waited for expired-tree cleanup; relaunch could create a second process beside the tray owner; lock conflicts falsely advised backup restoration|V94; bounded checkpoint probe with fail-closed readable history and explicit Resume recheck, lazy static discovery, deferred cleanup, profile activation pipe, typed ownership guidance and active restore diagnostics. These are verified code defects; precise work-PC timeout cause still requires its timing evidence.

B283|2026-11-03|Windows heartbeat reader briefly denied atomic file replacement; receiver exited and guarded benchmark correctly stopped on stale heartbeat|V45; bounded writer retry keeps original receipt time, persistent denial still fails closed; deterministic transient/permanent denial tests

B284|2026-11-04|Optional strict lint found redundant borrow/conditions in Fjall integration; two older session.rs collapsible-if warnings remain outside this change|Simplify touched code, retain compile/native suite gates; no behavior invariant needed

B285|2026-11-04|Signed RC13 capabilities fixture sampled extension-default save after fixed 800ms while busy=true; subsequent snapshot showed correctly saved default|Bounded native capability-completion wait before dependent actions/assertions; retain failed RC13 tag/evidence, publish corrected fixture under RC14; V23

B286|2026-11-04|RC14 hosted effort clear reported generic save failure; exact YAML transform and 200 complete save cycles passed on games, so underlying hosted cause remains unconfirmed. Error discarded failed stage; atomic replacement lacked transient Windows sharing handling|V97; bounded replacement-only retry with source rechecks, safe stage/OS diagnostics, real temporary/permanent reader and concurrent-edit regressions; preserve RC14 failure evidence, no publication

B287|2026-11-04|Stable 0.4.1 CI killed a delegated agent before background sync; durable child binding survived but RAM-only fork workspace did not, so restore failed before uncertain-send review|V99; sync bound stores before publishing new session/fork identities. Preserve failed v0.4.1 tag/evidence; no binaries published. Corrected stable build uses additive tag without rewriting history.

B288|2026-11-04|Task-local Windows validation launched a zero-test executable that exited before memory-job assignment|Keep guard fail-closed; compute budget before launch and use an owned delayed launcher so containment attaches before tests; resume remaining checks. No product change or weakened memory limit.

B289|2026-11-04|Stable build 2 checkpoint fixture selected next row after fixed 1300ms without waiting for restore/list refresh; selection ignored and snapshot had completed restore but no review|V23; bounded native checkpoint completion waits, explicit reviewed-state wait and fail-fast selection assertions. Preserve failed build-2 tag/evidence; storage restore succeeded, no publication.

B290|2026-11-04|Saved-thread UI waited for provider/extensions behind 60s ACP and 90s outer deadlines; ordinary activation errors bypassed provisional history, leaving unreadable error tabs without Retry|V100; independent saved-history projection, explicit retryable activation, remove lifecycle deadlines and add slow/offline acceptance.
B291|2026-11-04|Fastrock repeatedly constructed Goose session managers, each with fresh SQLite pool/schema checks; new workspace eagerly imported full first-use Git manifest|V100,V101; reuse public singleton storage, lazy base references and point lookup before enumeration.

B292|2026-11-04|Uncertain-tool detection treated a steering message as a new user turn, hiding earlier unresolved tool calls before explicit Resume|V63,V100; only non-steering user turns reset the recovery scan; v63_uncertain_history_is_read_only_without_activating_tools covers steering.

B293|2026-11-04|Saved-history placeholder recovery erased already-hydrated interrupted sends; cached paused queues did not republish state to the new tab|V100; pause-only event preserves evidence, every queue read publishes recovery without mutation notification, native delegation crash review.

B294|2026-11-04|Native workspace provider retained a 20s operation deadline after store opening; slow creates/reads could still fail or orphan a committed workspace despite removed session deadlines|V100; native workspace calls await completion; only configured tool/fixture transports retain deadlines; real worker-saturation virtual-hour test.

B295|2026-11-04|Native selected Resume & send bypassed new explicit activation path and rejected every restored queued send|V70,V100; activate/recheck before selecting the queue item; native queue restart test preserves exact order and never replays uncertain sends.

B296|2026-11-04|Checkpoint SQL fixture wrote snake_case metadata but Goose requires camelCase, so upstream defaulted visibility and discarded the injected steer flag|V63,V100; seed actual public metadata shape, assert hidden approval stays hidden and steering cannot bypass recovery review.

B297|2026-11-09|Standalone workspace benchmark requested Tokio multithread scheduler without crate feature; full-workspace feature unification hid missing API|V102; current-thread async scheduler with existing parallel blocking-worker pool; compile fixture independently against both revisions.

B298|2026-11-09|Conversation timing fixture used ordinary new_thread automation, bypassing virtual project import/binding|V102; drive native project editor New chat and assert loaded repository; retain ordinary-folder observations separately, require virtual-path rerun.

B299|2026-11-09|Synthetic Git repository seeded by elevated SSH account then opened by unelevated Entra desktop; libgit2 rejected ownership before import|V102; assign only generated fixture root/.git ownership to desktop user, preserve Git ownership checks and failed baseline evidence; use same identity for future seeds.

B300|2026-11-09|Slint dropped item registration while adapter borrowed during partial accessibility update; focus/delegate resolution named unbuilt nodes, AccessKit consumer panicked under abort profile; unchanged in 0.4.2|V103; defer/coalesce structural rebuild, prune expired identities and constrain all focus paths to published nodes; real consumer and native Windows fixture.

B301|2026-11-09|Regression harness initially imported private AccessKit ChangeHandler name and used SSH-account Python from Entra desktop|Use exported TreeChangeHandler and desktop account Python; no production behavior change.

B302|2026-11-09|Games SSH transport interruption ended first Windows suite after checkpoints; heartbeat became unhealthy and no fixture processes remained|Preserve interrupted evidence; verify VM/headroom, restart guard and full suite with SSH keepalives; no application change.

B303|2026-11-09|Latest direct dependencies changed Goose service construction, Codex timestamped item wrappers, Keyring target selection, hash formatting and Markdown variants|V104; adapt public APIs, retain complete item wrappers and explicit legacy vault targets; full Windows fixtures and Mac compilation required.
B304|2026-11-09|Goose thinking used raw-content events while inherited Codex display flags hid raw reasoning; no native default-collapse preference existed|V105; show emitted thinking, persist opt-in collapse default, preserve explicit toggles and export content; streaming/history/settings/restart regressions.

B305|2026-11-09|Goose 1.58 routes bare closed-weight GPT IDs to Mantle; inherited cheap default and loopback fixtures used bare IDs, so background summary failed before HTTP|V104; default Luna and Runtime fixtures use supported us. inference-profile IDs; preserve explicitly saved values and cover required routes with real embedded runtime.

B306|2026-11-09|Goose 1.58 shared services capture hooks only at construction; saving a Stop hook no longer affected new chats and project roots were absent from the snapshot|V106; use public connection/services per activated chat with project-scoped HookManager, shared session storage and bounded in-memory routing; no Goose fork.

B307|2026-11-09|Independent services cached separate permission maps, so control-connection permission edits stayed invisible to active chats; mixed Windows project-plugin separators produced duplicate config entries|V106; share public PermissionManager singleton while retaining per-chat hook snapshots; compose project plugin path with separate native components; strengthened native permission/project-hook fixture.

B308|2026-11-10|Saved-history activation, uncertain tools and queue quarantine all required review/Resume; composer snapshot omitted native undo history|V107,V108; fail interrupted tool results through public Goose storage, lazy normal Send activation, retained checkpoint backup and durable composer deltas

B309|2026-11-10|First 0.5.1 compile found missing Arc import and side-history caller of removed helper|Retain shared unfinished-call predicate and import Arc; compile gate

B310|2026-11-10|Native readiness helper required populated model options even for expected activation errors; removed Resume also left obsolete option waits in history-only fixtures|V23,V107; accept settled activation error and wait for controls only after requested activation

B311|2026-11-10|Interrupted-tool unit fixture omitted required public Goose message metadata|V107; include real visibility metadata; rerun settlement regression and Windows suite

B312|2026-11-10|Failed thread/side setup retained local submissions behind removed Resume control|V107; fail local submissions on setup error; composer Undo retains sent text

B313|2026-11-10|Delegation/schedule fixtures expected child chats paused after restart; ad-hoc unit runner omitted fixture Python path|V107; chats reopen without review, old child work never replays, new follow-up runs once; schedules retain own pause; use configured full-suite runner

B314|2026-11-10|Sidebar fixture checked scope before asynchronous project catalog returned; later snapshots already correct|V23,V67; bounded wait for resolved scope before assertions; preserve nonblocking project loading
B315|2026-11-10|Fetch recreated saved refs as loose files and decoded already stored incoming objects before deduplication; existing diagnostics hid transfer/import/lock phases|V109; upstream V40 packed refs, metadata reuse, phase timings and bounded Windows comparison
B316|2026-11-10|Reusing benchmark source after resetting its branch retained unreachable update objects; candidate registration imported them before fetch and invalidated update timing|V109; independent newly seeded source per binary, one-use fixture marker and assert three decoded update objects; discard contaminated comparison
B317|2026-11-10|Fetch fixture passed ambiguous home.into() to generic Engine::open|Pass Path directly; compile-only correction, V109 fixture retained
B318|2026-11-10|Embedded bulk admission allowed concurrent calls but upstream global transfer mutex serialized independent network fetches through authentication/import/cleanup|V110; guarded bounded transfer ownership, per-repository serialization and retryable shared-object import batches
B319|2026-11-10|Shared Cargo target directory initially reused the same HTTP test artifact across path worktrees|Invalidate duplicate artifact, rebuild baseline and verify distinct hashes/result schemas; comparison runner rejects identical binaries; V109,V110
B320|2026-11-13|Each temporary copy re-encoded all Git history through libgit2 PackBuilder, wrote one loose file per ref and looked up every source file about a dozen times; release read then deleted every file. Opening and closing a terminal on a large repository took minutes under on-access scanning|V111; upstream V42–V44 shared hard-linked history, packed refs, metadata index, listing-based reuse, pooled trees, rename release
B321|2026-11-13|0.5.2 release commit extended the version allowlist but not the workflow's Mac-skip condition; after Windows publication a Mac signing job queued for a runner that must not be started|V112; cancelled the queued job before any signing runner existed, added 0.5.2 to the condition, policy test binds the condition to authorized versions
B322|2026-11-16|Windows/AVD user reports open-chat draft saves denied at startup/runtime; shared atomic writer kept temporary handle open and failed on first denied replacement, without file/stage context. Exact work-profile cause remains unconfirmed|V113; close handle, bounded retry for OS 5/32/33, preserve previous drafts on persistent denial; path/stage/OS diagnostics and real Windows locked/readonly-file regressions
B323|2026-11-17|Foundry native fixture entered profile fields before queued New callback cleared the form on signed CI 44177408438; save saw empty name|V116; settle queued reset as in direct-profile fixture, verify fresh stable build tag
B324|2026-11-18|Unknown Bedrock profile ID yields off-only Goose capability; Fastrock disables single-choice dropdown and rejects unlisted effort|V117; use manual entry and persist through Goose public APIs, retain provider dropdown when choices exist
B325|2026-11-18|Bedrock effort regression fixture picked last open tab after restore reordered tabs, resumed a different conversation|V117; identify exact profile conversation by fixture draft marker
B326|2026-11-24|Goose slash-skill expansion hid the kickoff images and OpenAI-compatible formatters omitted images for unlisted deployments|V119
B327|2026-11-25|Native compaction fixture recognized only standalone summarization. Goose 1.61.0 first requests a summary inside the conversation and archives the raw reply before storing the active summary|V85; verify active context, visibility and tool-free fallback on Windows.
B328|2026-11-25|Rich and plain transcript selection reused the row-selection fill, almost invisible over the message surface. Other inputs mixed tinted surfaces and OS-dependent colors|V120
B329|2026-11-25|The color fixture searched for the forwarding editor before the modal had settled. Wait for the dialog and select through its initial native keyboard focus|V120

B330|2026-12-08|Windows UI Automation during settings replacement reached item index 93 in a one-item tree. The adapter decoded old node IDs against recycled component slots|V103; retain weak references to published items and allocate distinct node IDs across component lifetimes

B331|2026-12-08|Nightly Cargo test replaced the shared target/debug Windows executable after release-profile compilation. Existing CI copied it after both builds|V25,V46; stage Windows executable and matching official PDB before test builds
B332|2026-12-08|Slint 1.19 registers the tray icon on a hidden top-level HWND and retries when the shell returns. Old HWND_MESSAGE probe prevented close to tray|V94; check the current process's Slint HWND and its registered shell icon before hiding the last window
B333|2026-12-08|Sidebar policy fixture used pre-upgrade pixel positions; changed font metrics placed clicks above controls at 125% DPI|V68; click the native controls alongside measured preference rows
B334|2026-12-09|Slint 1.19 ContextMenuArea intercepts right presses before its child TouchArea captures the clicked link; menu opens without link actions|V3,V4; resolve the press in the foreground TouchArea before explicitly opening the native menu
