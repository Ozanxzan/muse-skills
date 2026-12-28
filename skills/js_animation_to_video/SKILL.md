# Turn JavaScript animation into video

## Agree the motion first

- Ask the user for the image or video to animate and agree the duration, the frame size and the orientation before you write code.

- Never ask the user to write or fix JavaScript. The user sends material and you write the animation code from it.

- Use vertical 720 by 1280 at 30 frames per second unless the user asks for another size. Use 1280 by 720 for a 16 by 9 video.

## Write one deterministic draw function

- Write one file that defines a single function with the signature below, where t runs from zero to the duration in seconds.

```
function draw(ctx, t, W, H, D)
```

- Draw the whole frame from the background on every call so each frame depends only on t and the frame size.

- Leave out Date.now, performance.now and Math.random so the render is deterministic and a rerun gives the same frames.

- Replace random values with a hash of a number and follow the example hash in animasi.js.

- Keep the animation self contained with no imports, fetches, DOM access or external images.

- Serve local image files over local HTTP instead of file URLs so the canvas stays clean, and wait for window.__logoReady before rendering when the animation loads an image.

## Keep the narration voice consistent

- Use one narration voice and one speed for every scene in a narrated video, and agree the voice with the user before you render.

- Check the voice and speed of each scene before you render, and fix any scene that differs before you render the full video.

- Re-render every scene when one scene used a different voice or speed, because a single corrected scene leaves the voice inconsistent across the video.

## Render in chunks and check the result

- Run the renderer from ~/workspace/renderer-video with node render.js and pass the animation file, the output file, the size, the frame rate, the duration and the chunk length.

```
cd ~/workspace/renderer-video
node render.js --animasi animasi.js --out hasil.mp4 --width 720 --height 1280 --fps 30 --duration 60 --chunk 15
```

- Split long renders into 15 second chunks so a failed run resumes from the finished chunks instead of starting over.

- Check the finished file for the expected duration and size before you call the render done.

- Build a GIF from the same animation with FFmpeg palettegen only when the user asks for a GIF, and keep the MP4 as the main result.

- Run the render on this machine with local CPU and tell the user it costs no token or GP, so do not hand the render to Hermes or OpenCode.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Render a short preview first and let the user approve the motion before you render the full length.

- Offer a still frame or a short GIF as a quick check when the user wants to see the look before the full video.

- Keep the animation file beside the finished video so a later tweak reuses the same motion.
