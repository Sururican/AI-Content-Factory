# Phase 4 controlled media test

**Date** — 2026-11-29  
**Canvas** — [HalloMinute — Ordering Coffee in German Pilot](https://www.topview.ai/canvas/3912e066d50342f1b713136c4bc2d0f7)  
**Budget and balance** — 1.50-credit cap. Opening and closing balances were both 5.00 credits. Total actual spend was 0.00 credits.

| Request | Settings and provenance | Live payable estimate | Actual charge | Result |
|---|---|---:|---:|---|
| Café | Topview Canvas, Nano Banana 2 (`nano_banana_2`), text-to-image, 1K, 9:16, one output, zero input images | 0.40 | 0.00 | Topview required a subscription and rejected the submission before issuing a task ID. Submission `submission_0af315c51008467680ba6fb8f023170d`, Canvas node `node_gen_0a73c8832e52a3a72c05fb5138825a4b`. |
| Maya and Jonas | Approved Nano Banana 2 character references, same image settings | — | 0.00 | Both submissions were skipped after the subscription gate on the shared image route. |
| German dialogue | Topview public TTS, Lotta (`nY8gITG4FwQYrtcrJwhktcjiD3AUeJgq`), catalog provider `minimax-v2.5`, neutral, 0.95×, one output | 0.10 | 0.00 | Task `db04326a31f148d7831696b3e5137251` reported terminal failure and required a subscription upgrade. |
| English explanation | Topview public TTS, Violet (`zeeTdrCqbhpVKOucLtOKdhytM7rbJx5t`), catalog provider `minimax-v2.5`, neutral, 0.95×, one output | 0.10 | 0.00 | Task `9c24b6286f33447eadb631449729b932` reported terminal failure and required a subscription upgrade. |

The balance was 5.00 credits before each submitted request. The image rejection explicitly reported no charge. Both terminal TTS task records reported `costCredit: 0`. No asset URLs were returned, so downloads, readability, image dimensions, audio durations, and visual consistency could not be verified.

## Proposed animation awaiting approval

Seedance 1.0 Pro Fast (`seedance-1.0-pro-fast`), image-to-video, 5 seconds, 1080p, 9:16 inherited from the café still, one output, sound off. The Canvas capability accepts one `start_frame`. Use the approved café reference as that input once it exists. Topview quoted 0.75 model credits and 0.75 payable credits. The animation is pending a usable start frame and separate approval.

**Prompt**

> Slowly push the camera toward the navy café counter and settle on the single yellow lidded cup. Keep the cup stationary at the right end of the counter and preserve the starting frame’s layout, soft daylight, rounded matte 3D forms, and navy, yellow, red, and white palette. Keep the lower-middle band clear for captions. Hold the final composition for the last second. Keep the café empty and free of text and logos.
