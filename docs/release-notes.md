# Fastrock 0.5.12

Select **GPT-6.3 Astra** in Model options. New conversations and model switches start at **High** reasoning unless you saved another default for that provider and model. Existing conversations keep their settings.

Direct OpenAI and Bedrock Responses send the selected effort. Goose's built-in Bedrock Converse route saves the choice locally but omits it from GPT requests. See the [Astra setup guide](https://github.com/allquixotic/fastrock/blob/main/docs/goose-acp.md#gpt-63-astra) for exact model IDs and endpoint settings.

Fastrock now embeds unmodified Goose 1.63.0 and updates five direct dependencies. All 61 direct registry crates resolve to the latest stable versions checked on December 14.

To upgrade, choose **Quit** in the previous version’s tray menu, extract the Windows x64 ZIP, and launch `fastrock.exe`. Fastrock uses your existing Goose configuration and credentials.
