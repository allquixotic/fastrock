# Embedded Goose in Fastrock 0.5.13

Goose 1.64.0 is pinned at `360f14ee4502bc815f57a632632dd516c983e816`.
Its source is unchanged. Fastrock calls the public `StateMachineServices`, `AcpConnection` and `serve`
APIs on its own Tokio runtime, connected to the UI adapter by a bounded memory
stream. There is no Goose process or HTTP/stdio hop to an external Goose service.
Each activated conversation has its own public connection and services so its
hook snapshot uses the correct repository and newly saved settings. Connections
share Goose's public session store; bounded routing separates permission replies
and releases a connection after close and outstanding prompt replies complete.
The adapter preserves native transcript, permission and queue behavior.

On Windows 11 24H2 / Windows Server 2025 and newer, Fastrock prepares a
windowless console before starting worker threads. This is necessary because
Goose 1.58 hides the Developer shell process but starts command hooks through
ordinary `sh -c` processes, which otherwise open a console from a GUI parent.
Fastrock uses the documented
[AllocConsoleWithOptions](https://learn.microsoft.com/en-us/windows/console/allocconsolewithoptions)
API with `ALLOC_CONSOLE_MODE_NO_WINDOW`; it does not patch Goose or intercept
process creation. Hooks inherit that session while their normal pipes continue
to carry input and output. Existing caller consoles and redirected standard
handles are preserved. Credential/vwork helper modes and CLI help exit before
this GUI initialization. The API is resolved dynamically so older Windows can
still load Fastrock, but those versions retain the upstream hook-window
limitation and receive a diagnostic. Explicit new-window tool commands remain
under the user's control.

Goose's built-in extensions use its public built-in registry. The Fastrock tools
and vwork MCP adapters use session-scoped loopback routes inside the same process;
the routes call embedded Rust handlers. They never connect to a vwork daemon.
Configured third-party extensions, hooks, AWS credential helpers and user/LLM
tools retain their authorized ability to launch programs. Startup inherits PATH
without executing login-shell scripts. Configure extension executable paths when
they are outside that inherited PATH. Renderer failures report an error in the
current process instead of launching a replacement Fastrock instance.

Fastrock permits `aws_bedrock`, `openai`, `anthropic`, and supported named
profiles, including Microsoft Foundry. It checks creation,
restoration and switching before dispatch because Goose's ACP provider factory
does not cover every internal session path. Native provider choices follow the
same scope. Goose 1.64.0 opens sessions saved in Chat mode in Approve mode,
which asks before tool calls. Model and reasoning choices come from Goose, with manual Bedrock
effort entry when the model has no usable choices. Rejected provider
selections preserve existing settings and history. The default alias retains the
user's saved model, rather than substituting the provider registry's default.
Existing Goose configuration and credential entries remain authoritative. Codex and remote
agent transports are removed; legacy Codex files are not migrated or deleted.
Account quota panels, snapshot storage and polling are removed. Conversation
context and token-use information remain available independently of account limits.

Settings → Goose → Provider defaults edits the default provider/model, AWS
profile/region, Bedrock Runtime endpoint, OpenAI base URL and Anthropic host.
It uses Goose's public configuration APIs on a worker, preserves unrelated
configuration, and rejects a stale form if another window changed these values.
Blank optional fields remove the saved override. Quit and restart Fastrock after
saving; environment overrides still apply and existing conversations retain their
session configuration. AWS settings are shared across the embedded runtime.

In **Model options → Thinking effort**, enter a value and select **Use effort**
when Fastrock shows a text field. **Save effort default** remembers the applied
value for new conversations on that exact provider and model ID. Named Bedrock
Responses profiles send the exact value. For an unrecognized model ID, Goose
1.64.0 preserves an explicit reasoning summary setting and leaves it unset
otherwise. Built-in Bedrock uses Goose's effort values and its model-specific
request formatter. Goose 1.64.0 serializes
Converse effort for recognized Claude IDs. Its Converse formatter has no
effort field for GPT profiles or opaque application inference profile IDs.

Settings → Schedules creates interval, local weekday/time, and one-time tasks
from a workspace-bound conversation. Each occurrence uses that conversation's
latest Goose settings and permissions, fresh task context, and an isolated copy
of its virtual workspace. Open run shows the child conversation; review and
explicit integration remain separate actions. No Goose scheduler or daemon runs.

Pause affects future occurrences; Stop run cancels the active child and its
descendants. Run now starts a new occurrence, including while paused. Fastrock
persists the occurrence and child identity before dispatch, allows one active
occurrence per schedule, and skips missed times. Restart pauses all schedules;
an interrupted occurrence is retained for review and never automatically replayed.
Daily schedules use the machine's local time: repeated times run once, missing
times are skipped. Schedules require Fastrock to remain running, including in the
tray. Explicit Quit stops scheduling and work.

Webhook schedules use an in-process loopback listener. The native schedule editor
configures HMAC-SHA256 signatures, payload filters, prompt templates, expiry and
coalescing. Signing keys stay in the OS credential vault; authentication headers
never enter the model context. Accepted delivery identities and occurrence claims
are persisted before dispatch. Duplicate deliveries cannot start another run.
Restart pauses pending deliveries, and uncertain runs remain review-only. A
sender outside the machine needs an explicitly configured forwarding route to
the loopback listener; Fastrock does not start a public tunnel or remote service.

Settings → Goose → Named provider profiles creates independent direct OpenAI or
Anthropic endpoints, models and credentials. Credentials are written only to the
OS vault, then read by Goose through its supported command-auth API and Fastrock's
bundled credential helper. There is no separate program to install. Profiles also
appear in conversation options, provider defaults and cheap-model selection.
Editing an endpoint/key creates a new credential identity before updating the
profile; conflicting edits require Reload. Existing Goose credential entries are
preserved. AWS profile/region defaults remain shared, as described below.

## Microsoft Foundry and Azure CLI

MAI Code 2 Flash is a limited-access preview in Microsoft Foundry. The
project is the Azure workspace your team gives you access to. A deployment is
the named instance of the model you send requests to. Ask your Azure team for
preview access and a Flash deployment, the **project endpoint**, the exact
**deployment name**, and the **subscription ID**. Ask them to grant your work
identity the **Foundry User** role or equivalent inference access. Microsoft
lists the full MAI Code 2 in GitHub Copilot and documents Foundry inference for
Flash at launch. [Microsoft model announcement](https://microsoft.ai/news/introducing-mai-code-2-and-mai-code-2-flash/),
[Foundry roles and project endpoints](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/sdk-overview).

If inference must stay within the continental US, ask your Azure team to
confirm a supported deployment type and processing region in the preview.
**US Data Zone Standard** limits inference to the US where that SKU is available.
Have the team confirm it meets your specific geographic requirement. A project
in a US region can still use a **Global Standard** deployment that processes
requests outside the US. Fastrock uses the deployment you provide.
[Foundry deployment types and processing locations](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types).

1. Install [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
   on the Windows computer running Fastrock. In PowerShell, run
   `az login --tenant <work-tenant-id>` with your work account. Run
   `az account list --output table` to check the subscription ID. If you use a
   separate CLI configuration directory, launch Fastrock with the same
   `AZURE_CONFIG_DIR`.
2. Open **Settings → Goose → Named provider profiles → New profile**. Select
   **Microsoft Foundry (Azure CLI SSO)**. Enter a profile name, the project
   endpoint (`https://<resource>.services.ai.azure.com/api/projects/<project>`),
   the deployment name, and the subscription ID. Save the profile.
3. Select the profile in the conversation's **Goose options**, or use it in
   **Provider defaults**. Fastrock gets a short-lived token from Azure CLI on
   demand. If the CLI session expires, sign in again. If Azure returns access
   denied after login, ask your team to check preview access and project
   permissions. [Microsoft Foundry CLI sign-in](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code).

## GPT-6.3 Astra

Open **Model options** above Send and select **GPT-6.3 Astra** for your
provider. You can also paste the exact ID below and choose **Use model ID**.
To start new conversations with Astra, save the appropriate ID in
**Settings → Goose → Provider defaults**.

| Provider or endpoint | Model ID |
| --- | --- |
| Direct OpenAI | `gpt-6.3-astra` |
| Bedrock Runtime, US cross-region | `us.openai.gpt-6.3-astra` |
| Bedrock Runtime, global cross-region | `global.openai.gpt-6.3-astra` |
| Bedrock Mantle in us-east-1 | `openai.gpt-6.3-astra` |

**Thinking effort** starts at **High** when you select Astra or start a new
conversation with it. On OpenAI and Bedrock Responses, choose Low, Medium,
High, XHigh or Max. **Save effort default** overrides High for that provider
and model ID. **Clear effort default** restores High for future selections.
Reopening a conversation keeps its settings.

**Bedrock users who want to control effort** can create a named OpenAI
profile with a Bedrock API key and the request path `openai/v1/responses`.
For US cross-region inference from Northern Virginia, set the base URL to
`https://bedrock-runtime.us-east-1.amazonaws.com/openai/v1` and choose the
US ID above. For Mantle, use
`https://bedrock-mantle.us-east-1.api.aws/openai/v1` and the Mantle ID.
Goose's built-in Bedrock provider uses Converse for US and global IDs. It saves
the selected effort locally but omits it from GPT Converse requests. Bedrock
then controls reasoning. Fastrock keeps the endpoint and inference scope you
selected.

See the [OpenAI model guide](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
and [Bedrock model card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-3-astra.html)
for capabilities and regional availability.

## GPT-6.2 on Amazon Bedrock

GPT-6.2 Sol and Astra are available on Amazon Bedrock. Copy each model's
inference profile ID from the Bedrock console for your AWS source region.
For deployments that support Converse, keep your existing AWS profile in
**Settings → Goose → Provider defaults**. With **Bedrock** selected, paste
the ID into **Exact model or inference profile ID** in the conversation's
**Goose options**, then choose **Use model ID**. This uses Goose's native
Bedrock Runtime path even if the model is absent from the bundled list.
[AWS launch announcement](https://aws.amazon.com/about-aws/whats-new/2026/11/openai-gpt-6-2-astra-sol-amazon-bedrock/),
[AWS model and inference profile discovery](https://docs.aws.amazon.com/bedrock/latest/userguide/models-get-info.html).

For an existing Bedrock **Responses API** profile, use the AWS endpoint and
model ID listed for that route. For Runtime, use the system inference profile
ID. For Mantle, use the Mantle model ID and supported source region. To set up
a Responses profile from scratch, create a named **OpenAI** profile with an
AWS Bedrock API key, the AWS endpoint as the base URL, and
`openai/v1/responses` as the request path when AWS lists the models under
`/openai/v1`. Fastrock 0.5.4 uses the existing speed policy.
[AWS Responses API endpoint and model selection](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-responses-api.html).

## GPT-6.2 task completion defaults (0.5.6)

For recognized GPT-6.2 Sol/Astra model IDs, Fastrock adds working instructions
to carry authorized execution through relevant verification, make reasonable
reversible assumptions, give progress updates, and explain the result and any
remaining blockers. Planning-only and review-only requests retain their scope;
permissions, cancellation and tool limits still apply. Simple questions do not
require a plan, new files or a long answer.

This uses the unchanged Goose `SessionManager::set_system_prompt_extra` API
immediately before a foreground prompt. One stable, named addition is kept
across turns and removed before dispatch to a different model. Saved sessions,
recipe-selected models and forked prompts use the same check. User instructions,
prompt overrides, provider IDs and request settings are preserved. Background
title, memory and search-summary calls do not use these agent instructions.

Matching is exact: `gpt-6.2-sol` / `gpt-6.2-astra`, `openai.` model IDs, and those
Bedrock IDs with `us.`, `global.`, `eu.` or `apac.` prefixes. Built-in OpenAI and
Bedrock and named OpenAI-engine profiles qualify. Other engines, deployment
aliases, opaque inference-profile ARNs and unrecognized suffixes are left alone;
this policy does not establish model availability on any particular route.

Fastrock does not automatically increase reasoning effort, verbosity, token
limits or service tier, and does not send a follow-up after the model ends a turn.
For complex work, choose a higher supported effort in **Goose options** and save
it as the model's default if desired. Existing saved choices take precedence.

Rationale: OpenAI's [GPT-6.2 prompting guidance](https://developers.openai.com/api/docs/guides/latest-model)
recommends explicit task-completion boundaries, adequate final-answer context,
and appropriate verification. Its [Codex prompting guide](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra)
discusses higher effort for longer investigations. These are prompt mitigations,
not a guarantee of model persistence or evidence for the quoted social-media
or benchmark claims. The pinned Goose main prompt has no general brevity rule
to remove. Fastrock applies the tuning through the public Goose session API.

Verification: V118 identity coverage and the standalone embedded Goose fixture
check actual Converse/Responses prompts, repeat sends, model switches, restore,
forks, exact setting preservation and one request per completed fixture turn.
Fixtures verify integration, not live model quality.

## Pasting images

Press **Ctrl+V** in the composer to attach a clipboard image. You can send images on their own, with text, or with a slash skill. Queued messages and mid-response steering keep the attachments in order.

Fastrock sends the image bytes to the selected model. A profile marked text-only shows an error before sending. For a deployment with unknown image support, the provider decides whether it accepts the request.

## Tools, hooks and recipes

Settings → Tools & hooks and Settings → Recipes provide native editors using
Goose's public extension/plugin/recipe APIs. Project plugin discovery uses the
bound repository source root, even though the agent works in a virtual workspace.
Fastrock protects its embedded tool bindings and vwork policy. Code mode uses
Goose's in-process platform extension. Recipes prepare an isolated conversation
and leave the rendered prompt for explicit Send; they do not run automatically.

## Verification and remaining acceptance

The standalone `embedded_goose` test isolates environment/configuration before
starting threads and disables access to the user's Goose keyring. It sends requests
to a local Bedrock Runtime fixture with model IDs `us.openai.gpt-6.1-sol`,
`us.openai.gpt-6-luna`, and `us.anthropic.claude-opus-5-5`. These strings test route
preservation; they do not establish AWS model availability or account access.
Working profiles and final model acceptance are validated by the user.

Unchanged Goose currently has these integration limits:

- Bedrock construction reads process-global Goose/AWS configuration. Independent
  concurrent AWS credential/region profiles cannot be implemented by changing
  environment variables around requests; doing that would race. A supported
  per-provider construction API is needed for that degree of profile isolation.
- ACP reasoning configuration accepts Goose's effort vocabulary. Named Bedrock
  Responses profiles can also use exact effort strings through Goose's public
  model request parameters.
- Public Goose secret setters can fall back to plaintext storage when the OS
  credential vault is unavailable. They expose no vault-only option. The new
  defaults form leaves existing credentials untouched. Named direct-provider
  profiles use Goose’s public command-auth API with Fastrock’s bundled vault
  helper, enabling independent endpoints and keys without plaintext fallback.
  No Goose source is patched.
- Goose hooks are command actions; its agent hook manager is private. Fastrock's
  `--vwork-hook` helper evaluates the original vwork policy without opening a UI
  or database. Setup reuses an enabled user-wide vwork policy when present and
  migrates recognized commands, preserving custom actions, matchers, failure
  policy and a first-migration backup. An RC2-installed duplicate managed action
  is removed. Without an existing policy, Fastrock installs its managed plugin.
  Plugin registration and native parameter edits preserve YAML comments and
  unchanged formatting; changes are computed with public Goose APIs on a private
  draft, verified, then committed atomically. Goose chooses
  its hook discovery directory at construction from process-level state; its
  public API does not support an independent hook root for each live conversation.
  The catalog can inspect project plugins, but does not remove that upstream limit.

Search uses immediate local substring matching, then bounded parallel fuzzy
matching. One background worker calls the pinned public `goose-context-management`
compaction API with no tools. It reuses the previous summary for later turns,
chunks large histories, cancels obsolete work and atomically replaces a single
compressed current record in the embedded vwork database. Startup backfills
missing/stale summaries; unchanged summaries do not cause another model call.
Hidden temporary sessions are excluded, and source conversations are never
rewritten by search. Settings → Goose selects the cheap provider/model using
Goose's existing credentials. Missing configuration or a provider failure preserves
local search and never triggers an expensive fallback.

Summary requests are queued only after ACP reports `end_turn`, never by tool
notifications. A shared foreground guard pauses this worker across all windows
from session setup/Send through the final idle notification. Starting foreground
work cancels an in-flight summary future and requeues its conversation; backfill
resumes after the last active turn ends. Large histories can require multiple
bounded compaction chunks, all during background time. A legacy history ending
in a tool call/result excludes that unfinished turn from backfill.

Goose's opt-in tool title/chain enrichment is explicitly disabled in Fastrock's
client capabilities. Goose's independent session naming and necessary context
compaction remain separate from search summaries and retain Goose configuration.
Settings → Diagnostics shows last and peak elapsed milliseconds this run for
session creation/loading, turn setup and first response, without prompt bodies,
provider errors, credential values or endpoint URLs. The bounded in-memory counters
need no tracing subscriber or file I/O. These distinguish local setup
from the wait after a prompt reaches embedded Goose; they do not establish a live
provider's rate limits or response latency.

The transcript adapter stores older items in a disposable Fjall cache configured
for lossless LZ4 and retains at
most 16 decoded pages within an 8 MiB estimated allocation budget. Oversized items
are restored without admission to that cache. Metadata and item ordinals support
direct page lookup; scrolling no longer clones the whole conversation for each
request. Older-page cursors retain their position when streamed items arrive.
The Slint transcript retains its existing bounded render window and asynchronous
history loader. This adapts Ghostty's cold-page idea to portable GUI data rather
than relying on terminal page mappings. Original Goose sessions remain intact.

**History** opens a snapshot of at most 100 indexed entries. Oldest, Earlier,
Later and the position field navigate without decoding the preceding history.
Incoming activity leaves that page fixed and shows a New activity indicator.
Latest, or sending another message, restores the live tail. Selection clears when
a page is replaced; full conversation export still includes the original history.

The native sidebar/search/footer and active-title header follow T3 Code 0.1.5.
Rally has a permanent sidebar entry and a separate document strip; returning to
Rally selects the last document. Open tabs still exposes child conversations and
files. Pinned, Active, Working, Snoozed and Settled groups, project filters,
drag ordering, batch operations and optional auto-settle use persistent GUI
metadata without changing Goose history. Project settings save a guarded default
Git reference; each new chat gets an isolated virtual workspace. Native panels
cover files, Changes, Review, terminals, checkpoints and the command palette.
Web previews open in the system browser. Quotas and external agent servers are
excluded. See [using Fastrock](gui.md) for the controls and their limits.

All native windows share one backend and store owner. Closing the last window
hides it to the native tray while agents continue. Open Fastrock restores it;
Quit Fastrock saves preferences, stops the backend and exits.

Pending input and the current dispatch share one atomic queue record. After a
backend restart or session close/reopen, interrupted dispatches fail without
replay. Explicitly accepted queued messages remain available through Send, or
follow the next new message after it completes. Unfinished tool calls receive
failed results through public Goose storage before activation; original messages
remain unchanged. There is no conversation recovery review or Resume step.
Invalid records are not overwritten.

Persistent open chats and drafts are saved separately from Goose history in
`fastrock-open-chats.json` under the existing UI settings home. On restart they
reopen in their original native windows and accept normal Send. Local submissions
whose delivery cannot be established are dropped without replay. Each chat's text,
cursor and bounded undo/redo history are saved atomically in the background, with
200 ms coalescing. Sending clears the composer as an undoable edit. Explicit Quit
flushes the snapshot writer;
malformed or newer-format snapshots remain untouched. Image paths are retained
with drafts; their files are no longer deleted on a fixed age limit. Temporary
side chats also restore after Quit or a crash, with their drafts and isolated
workspaces. Explicit close discards their history and owned metadata; it does not
remove source workspaces. Rally documents restore separately and retain their
independent window ownership, drafts and selected document.

Delegated agents receive fresh task context and isolated copies of the parent's
explicit workspace bindings. Parent/child identity, messaging, waits, interruption
and queue state are durable. Integration is an explicit, reviewed operation
guarded by both workspace revisions. Recovery does not replay uncertain tools.

Final acceptance remains tracked in `SPEC.md` and [verification](PORT-VERIFICATION.md).
Fixture checks establish local behavior, not access to the user's live AWS models.
Historical 0.3.x transport details follow for old releases only.

---

# Goose ACP in Fastrock

Fastrock 0.3 uses an installed `goose acp` process by default. One child serves all
conversations in that Fastrock window. Requests have independent JSON-RPC IDs;
streamed updates, permissions, cancellation, and pending tool calls are routed by
ACP session ID. Different windows own different children. Closing Fastrock closes
its child, while Goose retains ordinary conversations in its own session store.

## Why stdio ACP

The architecture was checked against Goose **v1.56.0** (commit
`9949cf926cd42f1d128b9991ed23a496ecace896`, released 2026-10-23), not inferred
from the protocol name. Goose stores multiple active sessions and starts prompt
handlers independently. Its cancel handler identifies the session. A long prompt
therefore does not serialize other conversations in the same process.

Sources: [Goose session and run management](https://github.com/aaif-goose/goose/blob/v1.56.0/crates/goose/src/acp/server.rs),
[concurrent ACP dispatch](https://github.com/aaif-goose/goose/blob/v1.56.0/crates/goose/src/acp/server/dispatch.rs),
and [Goose protocol extension schema](https://github.com/aaif-goose/goose/blob/v1.56.0/crates/goose/acp-schema.json).

`goose serve` exposes the same ACP handler over HTTP/WebSocket. It does not provide
a separate multi-conversation API that stdio lacks. Stdio gives Fastrock a child
lifecycle and needs no daemon authentication or listening agent port. A future
remote-Goose connection can use the HTTP transport without embedding Goose.
The current WebSocket/daemon connection choices are **Codex** connections.

No Goose crate or executable is bundled. Existing Codex protocol/config utility
crates remain as the native UI's presentation types and for optional Codex support;
they do not run the agent. The adapter translates ACP into these existing types.
Axum, already in the dependency graph, is used for the small Fastrock tool bridge.
Updating Goose does not require rebuilding Fastrock for new models, option values,
provider fixes or agent-side tools. New client UI capabilities or breaking changes
to Goose's unstable extensions can still require a Fastrock update.

## Behavior

- Create, list, search, reopen and stream conversations; replay persisted messages,
  thoughts, plans and tool results into the native transcript. ACP load replays the
  whole history before Fastrock presents pages to the existing UI.
- Concurrent prompts use one process. Prompt RPCs have no short completion timeout.
  Other requests have a bounded timeout. Stop and permissions apply to one session.
- Provider, model, mode and thinking choices come from `configOptions`, including
  grouped choices and values unknown when Fastrock was built. Changes apply to the
  selected idle session. Global provider credentials/extensions belong to Goose.
- ACP permission options appear in the native approval UI. Only an exact offered
  option is returned; dismissing or supplying an unrecognized answer cancels it.
  Goose owns tool execution. ACP permission mode is not an operating-system sandbox.
- Queued messages can be edited or deleted before dispatch. Draft queues are saved
  atomically under Fastrock's `goose-queues` directory (inside `FASTROCK_HOME` when
  set). Restored queues are visible when their session is reopened; they do not
  automatically resume after a restart. A `*.last-dispatch.json` recovery record
  retains the latest attempted submission; check the transcript before resending it.
- Rename, archive, unarchive, compact and in-flight steering use Goose extensions.
  Unsupported methods return a visible error. Session IDs are prefixed `goose:`
  inside Fastrock so a Codex conversation cannot be sent to Goose accidentally.

Rally's assistant uses a temporary hidden Goose session with only the Fastrock
MCP tools enabled. Fastrock verifies that restricted extension set and appends the
existing Rally instructions before prompting. It deletes the hidden session when
closed. The MCP listener binds loopback, checks Host/Origin and uses an unguessable
session-specific route. It never holds Rally credentials. Tool calls pass through
the existing native handlers: proposed changes still require the user's Apply.
Namespaced cross-tab tools are translated to MCP names and routed back to their
original namespace. They remain governed by the existing per-tab/user controls.

Fastrock 0.3.3 can replace eligible vwork stdio extensions with a shared localhost
MCP route, eliminating per-conversation vwork client processes. vwork 0.3.3 remains
the sole database owner. See [shared transport and database compaction](VIRTUAL_WORKSPACES.md).

## Current boundaries

Goose owns authentication and global configuration; Codex account, provider and
sandbox settings are hidden on the Goose connection. Configure Goose before
starting Fastrock. Inherited environment configuration follows the installed CLI.
No automatic CLI installation, update, or credential migration occurs.

Codex-specific features such as constrained JSON recap/purpose inference, review
RPCs, turn-boundary forks/side chats, rollback, Codex projects/sections, realtime
voice and server terminal APIs are not emulated. Background purpose inference is
disabled for Goose. Invoking an unsupported action returns an error; choose the
Codex connection for those workflows. Existing Codex data is not converted into
Goose history. Unknown ACP notifications are tolerated, while new client-side
methods return method-not-found rather than pretending to execute them.

## Verification

`src/goose/tests.rs` exercises a separate Python ACP process: simultaneous sessions,
isolated cancellation and permission outcomes, history replay, configuration values,
queue edits/persistence, namespaced MCP routing and disconnect handling. The full
Rust suite runs on Windows. `dev/windows-goose-smoke.py` exercises the native Rally
workflow through Goose ACP plus local HTTP/MCP fixtures. It performs no inference
or production Rally writes. Signed CI packages run both Goose and Codex Rally
fixtures on the exact Windows release executable. macOS only compiles and signs.
These fixtures do not validate a live provider account or make claims about its
availability, speed or model output quality.
