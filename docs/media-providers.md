# Local media and provider setup

The HalloMinute hybrid pilot uses fal for image and video generation, ElevenLabs for speech, and FFmpeg for local assembly. The application contracts are in `src/content_factory/media.py`. The HTTP adapters use Python's standard library and are invoked explicitly by the caller. Topview remains available as an optional provider through the [existing Codex integration](topview-codex.md).

## Windows renderer

Use the Gyan build linked from the FFmpeg project's [Windows download page](https://ffmpeg.org/download.html). [Gyan's distribution page](https://www.gyan.dev/ffmpeg/builds/) lists WinGet support, and the [Microsoft WinGet manifest repository](https://github.com/microsoft/winget-pkgs) records the package and its installer hash.

```powershell
winget install --id Gyan.FFmpeg --exact --source winget --scope user
ffmpeg -version
ffprobe -version
python scripts/smoke_ffmpeg.py
```

Open a fresh PowerShell after installation if its command search path has not refreshed. The smoke test also accepts `--ffmpeg` and `--ffprobe` executable paths. It renders and decodes a local synthetic MP4 with an SRT subtitle, a zoom, a crossfade, and H.264 and AAC streams.

## fal

Sign in to fal and create an inference API key in the intended workspace. Inject it as `FAL_KEY` into the server-side process. Queue requests authenticate with `Authorization: Key`. Production uses the FLUX.1 schnell image endpoint, Nano Banana Edit for reference-guided compositions, and Seedance 1.0 Pro Fast for short clips. Ensure starting frames are available as fal-supported image inputs. Persist the queue request ID and check its status before any decision to resubmit. Download validated results into the channel's local output directory.

Fal requires prepaid credit for production inference. Confirm account access and obtain an authenticated estimate for the exact model, dimensions, duration, and output count before approval. [Fal API setup](https://fal.ai/learn/tools/how-to-generate-ai-videos-with-an-api) · [Pricing and estimates](https://fal.ai/docs/documentation/model-apis/pricing) · [Queue result API](https://fal.ai/docs/api-reference/inference-api/queue/result)

## ElevenLabs

Sign in to ElevenLabs and create an API key scoped to speech and any read access needed for voice selection. Inject it as `ELEVENLABS_API_KEY`. Requests authenticate with the `xi-api-key` header. Select two existing Standard German voices and one native English narrator, then record their voice IDs, license and any credit multiplier. Supply `de` or `en` per speech segment to the Flash v2.5 adapter. Commercial release requires a qualifying paid plan at generation time. Verify the plan and voice access before approving paid calls. [Speech API](https://elevenlabs.io/docs/api-reference/text-to-speech/convert) · [Voice Library](https://elevenlabs.io/docs/eleven-creative/voices/voice-library) · [Commercial TTS terms](https://elevenlabs.io/docs/overview/capabilities/text-to-speech)

## Credentials and approval

`.env.example` contains empty names for both keys. Use a local secret manager or process-scoped environment injection. Python reads the process environment and does not load `.env` files automatically. Keep any local `.env` outside version control and avoid entering keys in shell history, URLs, logs, and test fixtures. Example test credentials are synthetic.

Paid adapter methods require a `SpendingLedger`, an unused approval ID, and a current estimate supplied by the caller. Use one persistent SQLite ledger in the ignored output directory per channel and approved run. Set a fixed budget per provider, in USD millionths for fal and whole billing credits for ElevenLabs. Record explicit human approval of the provider, exact HTTP URL and JSON payload, and maximum charge before passing the ID to an adapter. Refresh the estimate before submission and round fractional billing units up when entering the quote. The adapter atomically reserves the approved maximum against the provider cap before sending the request. Approvals are single-use, including after a restart.

Record the provider request ID with the run, then reconcile the verified actual charge against its approval. Keep the reservation open when the charge or outcome is unknown. Investigate the original request before seeking approval for any replacement. Read-only metadata and queue status checks consume no application budget. Use the mocked tests during local development. See the [generation request plan](../content/ch-001/ordering-coffee-in-german/generation-plan.md) and [hybrid edit plan](../content/ch-001/ordering-coffee-in-german/hybrid-render-plan.md).

```powershell
$env:PYTHONPATH = 'src'
python -m unittest discover -s tests
```
