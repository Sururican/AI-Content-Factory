# Ordering Coffee in German hybrid render plan

Use the existing [brief](brief.md), [storyboard](storyboard.md), [timed voiceover](voiceover.md), and [subtitle draft](subtitles.srt). The final cut is 72 seconds at 1080 × 1920, with H.264 video and AAC audio. Use a single timeline frame rate of 24 fps and normalize all incoming clips to it before assembly.

## Asset preparation

Create three approved FLUX.1 schnell references for the café, Maya, and Jonas using the pilot reference prompts and channel palette. Use those references to make five Nano Banana Edit compositions.

| Still | Composition | Use |
|---|---|---|
| Café wide | Eye-level queue view, Maya approaching the navy counter | Hook clip and final frame hold as needed |
| Maya at counter | Medium close-up, yellow cardigan and short dark curls | Customer lines and pronunciation |
| Jonas at counter | Reverse angle, red apron and close-cropped brown hair | Barista lines and dialogue reactions |
| Cup handoff | Two-shot, one yellow lidded cup and both characters in consistent positions | Handoff clip; crop as needed for cup inserts |
| Maya with cup | Medium close-up, open upper-center area for brand title | Closing cup-lift clip and end hold |

Generate one 5-second Seedance 1.0 Pro Fast clip from each of the café wide, cup handoff, and Maya with cup stills. Use the original storyboard's motion direction, retaining the approved color palette, clothing, screen direction, and cup. Use only the replacement speech track and any locally supplied, cleared ambience in the final mix.

## Edit and overlay timing

| Time | Picture and instruction |
|---|---|
| 00–06 | Play the five-second café push-in and hold its last frame for one second. Place the hook title above Maya's shoulder. |
| 06–23 | Alternate Maya and Jonas on the dialogue beats. Allow the five-second handoff clip at 16–21 seconds, then return to Maya for the final reaction. Keep mouth motion out of focus during speech if it does not match the recording. |
| 23–36 | Crop the café or cup plate for the vocabulary cards. Hold on each phrase long enough to read it. |
| 36–49 | Use Maya's close-up and a cup insert. Add the storyboard's syllable highlights and keep the frame stable during pronunciation practice. |
| 49–66 | Use a stable café plate and equal-weight answer cards. Preserve the 59–62 second silent response window and reveal answer B at 62 seconds. |
| 66–72 | Use the cup-lift clip from 66 seconds. Select a take with settled motion by 70 seconds, then hold the 70-second frame through the end card. Leave 70–72 seconds free of speech. |

Synthesize the existing 19 speech beats with approved German and English voice IDs. Cue the takes on the timed voiceover and check the two German stress targets. Keep German speech captions in a lower-middle navy band with white text. Place English dialogue translations in a distinct band above. Keep the edited SRT as a sidecar and derive styled ASS overlays for burned-in captions, vocabulary cards, quiz, and CTA. Apply transitions within the scene windows so overlaps preserve the 72-second runtime.

Save local media and the render under the ignored `outputs/ch-001/ordering-coffee-in-german/` directory. Record source assets, licenses, model and voice IDs, exact request settings, provider request IDs, actual charges, and output metadata. Verify file readability, width, height, frame rate, codecs, audio alignment, caption placement, quiz timing, and brand consistency before approval.
