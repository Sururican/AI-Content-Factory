# Topview in Codex

## Preflight

The Windows Codex CLI reports version 0.171.0-alpha.13.2. The local marketplace list showed openai-curated, and the local MCP list reported no configured servers. The workspace has no project-level Codex configuration. This is a Codex-side integration for producing media from the existing pilot package. The Python runtime and pilot files are independent of it.

## Installation and authorization

After explicit approval, run the vendor's two installation commands in the Codex user profile:

    codex plugin marketplace add https://github.com/topviewai/plugins --ref main --json
    codex plugin add topview-browser@topview --json

This registers a Git marketplace that tracks main and installs the plugin's local files and bundled skills. Codex needs access to GitHub and permission to update its local marketplace, plugin cache and user settings. No repository config or Python dependency is needed.

Start browser OAuth with:

    codex mcp login topview-browser

The bundled configuration requests the mcp:tools scope for the Topview HTTP MCP endpoint at https://mcp-browser.topview.ai. Treat that scope as tool access that may include actions that write to Topview or spend credits. Review the actual browser consent before authorizing the intended account. Credentials belong in the Codex-managed OAuth store. Keep tokens, callbacks and sign-in details out of chat and the repository.

Fully restart Codex and start a new task. Inspect the MCP tool catalog and choose a tool whose description confirms a read-only account, balance or model catalog request. Do not create a Canvas merely to verify the connection. Verify that the chosen request succeeds and record the capability names, any account limits the request reveals, and whether cost previews are available. If read-only metadata is unavailable, report that limitation and stop before invoking a generation or mutation tool.

## Documented capabilities and pilot fit

| Capability | Public documentation and pilot fit |
|---|---|
| Image generation | Advertised. A good fit for café and character reference frames. |
| Image-to-video | Advertised at product level. A good candidate for short clips based on the approved reference frames. |
| Text-to-video | Advertised at product level. Suitable for non-dialogue inserts where continuity matters less. |
| Text-to-speech | Product advertises voiceover. Confirm standalone access, German and English voices, and control over pronunciation and timing in the authorized catalog. |
| Voice cloning | Listed on the pricing page. Excluded from this pilot integration check. |
| Character consistency | Canvas advertises reuse of character, prop and location references. Check visual continuity shot by shot during production. |
| Video editing | Canvas advertises trimming, cropping, reordering and replacing material. Confirm precise timeline, caption and overlay support for this pilot. |
| Media export | Pricing lists downloads and plan-dependent watermark-free export. Verify vertical 1080p, file format, subtitle handling and plan terms before relying on export. |
| Credit balance and generation costs | Public example rates are available. Account balance, entitlement, exact job quotes and availability of read-only cost tools require authenticated discovery. |

For the 72-second HalloMinute short, favor separate visual shots, the prepared bilingual voiceover and caption tracks, and a final assembly pass. Use generated imagery without text and add teaching overlays in editing.

Topview lists example rates of 0.2 credits per GPT Image 2.5 1K image and 4 or 8.8 credits per four seconds of Topview T1 at 720p or 1080p respectively on Plus. These are public examples that may change. The advertised five-video and ten-image promotion requires Plus or higher, with T1 samples limited to 720p and 15 seconds and images limited to 1K Medium. The product page says Unlimited excludes Plugin and MCP workflows. No purchase or generation is authorized in this phase.

## Verified connection and catalog

On 2026-11-29, Codex installed topview-browser 1.1.0 and verified five bundled skills. Browser OAuth completed, and a fresh read-only Codex CLI task successfully called Topview. Desktop users should fully quit and reopen their Codex host and start a new task to load the new integration.

The live tools used were topview_get_generation_config, topview_list_voices, topview_list_captions, topview_get_credit and topview_estimate_task_credits. The catalog returned 33 distinct image models, 66 distinct video models, public German and English voices, Qwen3 TTS and 21 avatar caption styles. Model listings do not establish account entitlement.

Canvas schemas expose character reference cards, node updates, Timeline reads, clip appending and MP4 export. The Canvas-specific catalog requires a Canvas ID. Character continuity, editable subtitle tracks, and exact vertical 1080 x 1920 Timeline export remain unverified. Seedance 2.5 lists 9:16 and 1080p generation settings.

The live estimator quoted 0.4 credits for one Nano Banana 2 9:16 1K image, 18.5 credits for one five-second Seedance 2.5 9:16 1080p clip, and 0.1 credits for 100 characters submitted to Qwen3 TTS. These are dated quotes, and no job ran. The account plan, individual model eligibility and export or watermark terms require further verification.

## Sources

- [Topview Codex setup](https://github.com/topviewai/plugins/blob/main/docs/codex.md)
- [Published MCP configuration](https://github.com/topviewai/plugins/blob/main/plugins/topview-browser/.mcp.json)
- [Topview product documentation](https://www.topview.ai/plugin/chatgpt-plugin)
- [Topview pricing](https://www.topview.ai/pricing)