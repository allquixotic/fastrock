# Fastrock 0.5.13

Fastrock now embeds [Goose 1.64.0](https://github.com/aaif-goose/goose/releases/tag/v1.64.0). Post-tool hooks can read tool results and failure details. Goose also fixes document names sent to Bedrock and preserves the OpenAI encrypted reasoning setting when applying request parameters.

For Bedrock Responses profiles with model IDs Goose doesn't recognize, Goose still sends your chosen effort and preserves any explicit reasoning summary setting. It no longer adds an automatic summary by default for those IDs.

Seven direct Rust dependencies were updated. The [dependency report](https://github.com/allquixotic/fastrock/blob/v0.5.13/docs/benchmarks/0513-dependencies-2026-12-21.json) lists the versions and explains why `git2` and the Codex support crates remain on their current versions.

To upgrade, choose **Quit** in the previous version’s tray menu, extract the Windows x64 ZIP, and launch `fastrock.exe`. Fastrock uses your existing Goose configuration and credentials.
