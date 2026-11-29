# HalloMinute pilot generation requests

Status as of 2026-11-29. Draft for approval. No generation requests have been submitted under this plan. Source documents are the [storyboard](storyboard.md), [timed voiceover](voiceover.md), [subtitle draft](subtitles.srt), and [hybrid edit plan](hybrid-render-plan.md).

## fal reference images

Use `fal-ai/flux/schnell` with `image_size={"width":1080,"height":1920}` and `num_images=1` for each row. Estimated USD $0.0062208 each using the authenticated $0.003 per megapixel rate. Use the returned images as the named sources below after visual approval.

| ID | Exact prompt |
|---|---|
| cafe | Original friendly stylized 3D educational animation. Eye-level vertical view from the queue of a cozy modern German café, with soft daylight, rounded forms and matte materials. A navy #122238 counter spans the frame, with a single unbranded yellow #FFCE46 lidded cup at its right end. Small red #F34B4B accent, warm white #FFFFFF walls and a simple espresso machine. Empty café. Keep the lower middle visually quiet. No text, logos or graphics. |
| maya | Original friendly stylized 3D educational animation, soft daylight, rounded forms and matte materials. Full-body eye-level three-quarter character reference of Maya, a young adult café customer with short dark curls, expressive eyes and a relaxed smile. Yellow #FFCE46 cardigan, white #FFFFFF top, navy #122238 trousers and simple shoes. Complete silhouette and both hands visible, plain warm-white background. One person, no props, writing, logos or graphics. |
| jonas | Original friendly stylized 3D educational animation, soft daylight, rounded forms and matte materials. Full-body eye-level three-quarter character reference of Jonas, a friendly adult café barista with close-cropped brown hair and expressive eyes. Red #F34B4B apron, white #FFFFFF shirt, navy #122238 trousers and simple shoes. Complete silhouette and both hands visible, plain warm-white background. One person, no props, writing, logos or graphics. |

## fal reference-guided stills

Use `fal-ai/nano-banana/edit` with `aspect_ratio="9:16"` and `num_images=1`. Pass the approved `image_urls` in the listed order. Each output is $0.0398. Every prompt is the following shared text, a single space, and the exact shot sentence in the table.

> Use the supplied references to preserve the original character faces, hair, clothing, café layout and brand palette. Friendly rounded matte 3D animation with soft daylight. Keep the lower-middle band clean for captions. No text, logos or graphics.

| ID | Inputs | Shot sentence |
|---|---|---|
| hook-still | cafe, maya, jonas | Eye-level medium shot from the queue, Maya approaching the navy counter with a wallet held low, Jonas softly visible behind the counter, clear space above Maya’s shoulder. |
| maya-still | cafe, maya | Eye-level medium close-up of Maya on the customer side, facing screen right toward Jonas with hands and wallet low and room beside her for pronunciation labels. |
| jonas-still | cafe, jonas | Eye-level reverse medium close-up of Jonas behind the café counter, facing screen left toward Maya with a welcoming expression. |
| handoff-still | cafe, maya, jonas | Eye-level two-shot, Maya at frame left and Jonas at frame right on opposite sides of the navy counter, one yellow lidded cup resting by Jonas’s hands. |
| closing-still | cafe, maya | Vertical medium close-up of Maya smiling softly with a single yellow lidded cup held at chest level, open upper-center space for the end card. |

## fal motion clips

Use `fal-ai/bytedance/seedance/v1/pro/fast/image-to-video`, `resolution="1080p"`, `aspect_ratio="9:16"`, `duration="5"`, and one output each. Use the corresponding still as `image_url`. Estimated USD $0.243 per clip at $1 per million tokens using the provider's 24 fps pricing example. Use the replacement speech track in assembly.

| Clip | Input | Exact prompt |
|---|---|---|
| hook | hook-still | Make a gentle push toward Maya as she looks toward Jonas. Keep her face, yellow cardigan, wallet and café counter consistent. Ease into a stable final pose. Preserve the upper title space and clean lower-middle caption band. No text. |
| handoff | handoff-still | Jonas slides the single yellow lidded cup gently forward and Maya reaches to accept it. Preserve both character identities, hand proportions and screen positions. Use steady framing, minimal mouth motion and a calm final hold. No text. |
| closing | closing-still | Maya lifts the yellow lidded cup slightly, smiles and settles naturally by the fourth second. Keep the camera steady and preserve the open space for the end card and captions. No text. |

## ElevenLabs speech

Use `eleven_flash_v2_5`, API output `mp3_44100_128`, and provider-default voice settings. Proposed IDs pending audition and approval are Emily (`hIeZTI5MhkBWhnOGZtY9`) for Maya, Christian (`sfvr7YvLiUzfCQofFm6n`) for Jonas, and Alice (`Xb7hH8MSUJpSbSDYk0k2`) for the narrator. The German voices are shared library candidates and may need to be added to the account before use.

Submit one request for each of the 19 rows in the [timed voiceover](voiceover.md). Use the recording-copy cell verbatim, without Markdown table padding. Set `language_code="de"` for German-only rows, `"en"` for English-only rows, and `null` for rows with both languages. Confirm the narrator's German and the pronunciation cues in the initial samples before proceeding with the remaining speech. Leave 00:59–01:02 and 01:10–01:12 silent.

## Budget and approval

The visual estimate is approximately **$0.947 USD** for 11 outputs. The 19 speech requests contain 595 source characters. Budget **595 ElevenLabs credits** provisionally using the authenticated model cost factor of 1.0 as a planning assumption. Verify exact billing, including rounding and selected voice rates, before reserving. The observed Free plan had 10,000 available credits and no overages. A commercial pilot requires speech generated under a qualifying paid plan. No plan change or purchase is part of this generation proposal.

Before any generation, confirm the fal balance and queue eligibility, confirm ElevenLabs voice access and usage rights, and refresh payable estimates. Ask for explicit approval of the run caps and the exact requests. Follow the dependency order of references, edited shots, and clips; pin each actual input URL when obtaining approval for a dependent request. Start speech with one existing line per role and count those samples toward the 19 requests if accepted. Stop for review on an unexpected outcome or cost change. Preserve the original script and time cues through local assembly.
