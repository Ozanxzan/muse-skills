# Crop a video to one subject only

## Agree the cut before the long render

- Confirm who or what the subject is, whether segments without the subject are dropped, and whether cutaways, overlays, logos and other people count as leakage to remove.

- Confirm how tight the crop should be and where the finished file goes, in chat or as a link, before you start a render that will take more than a few minutes.

- Sample frames across the whole video, at scene changes and at a regular interval, and list the segments you will keep and drop before rendering.

- State the estimate up front from a short test render, covering kept duration, output size, render time and finish time, and say that local rendering costs no AI tokens.

## Prove the width on representative shots

- Render a short preview or contact sheet at the proposed width from a wide shot, a close shot and a shot where another person sits or stands close to the subject.

- Choose a narrower crop than feels necessary when the user asked for the subject only, and name the tradeoff that close shots may clip the subject at the sides.

- Check the preview edges for other people, furniture and overlays, and widen or narrow once from that evidence instead of rendering the full video at each width.

- Track the crop position per shot when the subject moves, instead of using one fixed side crop for the whole video.

## Render once and verify the result

- Render the kept segments joined into one file at the agreed width, and keep the segment list so a width change does not need the sampling done again.

- Report progress from the output file growth rate against the estimate when the user asks, instead of guessing from elapsed time alone.

- Check frames from the start, middle, end, widest shot and closest shot of the finished file for leakage and clipping before you call it done.

- Report the finished duration, resolution and size, and deliver it where the user asked, explaining plainly when the file is too large for chat and a link is used instead.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Offer two widths with preview frames when tightness is a judgement call, so the user picks from evidence before the full render.
