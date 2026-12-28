# Verify a live site change as every role and against the original

## Capture the before state

- List every role the change can touch before you deploy, including anonymous visitors, regular users, the owner or admin, and any special session shape such as an admin login with no username.

- Record what each role can see and do before the change, with the visible cards, buttons and counts, so a vanished function is detectable afterwards.

- Diff the change against the backup or previous version and name every removed or moved block, because a deleted render block and code restored into a place the browser ignores both pass endpoint checks.

- Treat a security fix as a role change, since tightening a session or permission check can lock out the very role it protects.

## Verify in a real browser as each role

- Open the live site with `browser.browse` and sign in through the page itself as each affected role, instead of inferring the page from API responses, status codes or function names in the source.

- Reload the page after signing in and confirm the session, the greeting or identity, and the role-only sections all survive the reload.

- Scroll the whole page for each role and compare against the before list, confirming owner-only sections are present for the owner and absent for regular users and visitors, and that ordinary functions still work.

- Check the mobile width layout of every section you touched, since buttons that fit on desktop can wrap into a broken stack on a phone.

- Read displayed numbers at their edges, such as a nearly full quota, a small use against a large total, and zero, and confirm rounding and separators cannot make the value read as full or as a far larger number.

- Name the browser surface you tested on when you report, and say which role or view you could not test instead of claiming the whole change works.

## Compare a port or rebuild against the original itself

- Open the original live site and the port or rebuild side by side in a real browser before claiming parity, at mobile width and desktop width, and list what the original shows first. Compare primary navigation, the main platform or section entries, the search box, and the order and visibility of each entry, because a port can pass its own tests while the main entry or the search box is missing from the screen.

- Exercise the core action on the port in your own browser, such as opening a result and playing the media, searching and reading the results layout, and following the main entry, instead of trusting a deploy, a headless check or a phone check alone. Report the exact surface and width where the core action worked, and keep working when it only works on another surface.

- Treat every missing entry, broken layout or dead core action the user finds in a screenshot as a failed parity check, then sweep the neighbouring screens at both widths before reporting the fix, so the next missing piece is found by the sweep and not by the user.

## Prove media playback shows the selected content

- Treat a platform list, search result, ranking or API response answering with real data as list proof only, never as playback proof, because the player can still be black, empty or showing a block screen while every list call succeeds.

- Open one item from the live list in your own browser on the first attempt, press play, and confirm the frames or audio match the selected title and the playback time advances for several seconds. A player that only works on the second open, or a moving warning, region block, login or error screen, is a failed playback check even though something is playing.

- Check the list around the player in the same pass, including how many items actually render against how many the source returned, whether thumbnails or posters load instead of bare titles or a black poster, and whether load more adds new items, because a narrow parser or a hotlink block can silently drop most of the list while the API looks healthy.

- Report the selected title, what you saw or heard, and the playback time you reached for each platform you claim works, and name any platform where only the list was proved instead of calling the whole menu working.

## Audit every language variant, not only its labels

- Treat each language version as its own view in the verification matrix when a site serves more than one language, and open the live page in each language the change or audit touches.

- Check link targets as well as visible labels in header, footer, navigation and call to action areas, because a translated label can still point at the other language version of the page.

- Check the parts a screenshot cannot show, including page title, Open Graph and Twitter title and description, schema description and breadcrumbs, archive titles, share box wording and back to top wording, since leftover source language hides there after the visible page looks clean.

- Sweep the whole language variant once more after fixing what the user or the first pass found, and report any remaining leftover with a tappable choice before applying a further fix the user has not yet approved.

## Prove side effects end to end

- Trigger the real side effect once with a clearly marked test account or test record when a change sends mail, a notification or a webhook, then clean the test record up and confirm the recipient received it.

- Refuse to call a notification installed on the strength of an endpoint answering or rejecting an unauthorised call, because neither proves a message was sent or delivered.

- Ask the user for a screenshot or a manual check only after your own browser attempt fails or a credential you may use is missing, and say exactly what you already saw.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep standing test accounts for each role so the role matrix takes minutes instead of fresh signups, and rotate their credentials through secure storage.

- Script the role matrix as an automated browser check once the same site changes often, and keep the manual scroll for layout and wording the script cannot judge.

- Deploy to a staging copy first when one exists, run the same role matrix there, and repeat the owner and regular user checks on the live site after promotion.
