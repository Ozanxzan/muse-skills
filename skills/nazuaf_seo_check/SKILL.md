# Check nazuaf.com SEO and Search Console indexing

## Find the new articles

- List the posts published today in Indonesian and in English through the WordPress Direct connector, and work from that list.

- Check only the articles published today, and skip the report when no article was published today.

- Keep the Indonesian and English versions as separate checks, since each one has its own slug, excerpt and SEO fields.

## Check each field and fix what is missing

- Check slug, tags, categories, excerpt, SEO title, meta description, focus keyword, Open Graph fields and featured image for every new article, and fill each empty field directly.

- Never set a canonical from get_permalink() on a draft, because a draft permalink is ?p= followed by the post id and that value poisons the canonical.

- Set a canonical only when the post is published, and only to the live permalink of the published post.

- Scan drafts for any canonical that contains ?p= and clear it, then recheck the drafts until none remain.

- Give an English draft its own slug when the Indonesian article already uses that slug, and add an -en suffix to the draft slug instead of touching the published Indonesian slug.

- When a featured image is missing, create a relevant AI image as WebP quality 85 with no text, set it as the featured image, set the Open Graph and Twitter images to the same WebP URL, and verify the result live.

## Verify the live page, not only the API

- Open the live article page and confirm the featured image renders as an img element in the page, because a present og:image alone does not prove the featured image renders.

- When og:image is empty even though a featured image is set, check the stored Yoast Open Graph and Twitter image meta for a value that points to a deleted attachment.

- Fix that case by setting the Yoast Open Graph image and Twitter image meta directly to the live image URL and removing the dead Yoast image id meta, then verify og:image and twitter:image live.

- When REST media upload returns HTTP 500, do not retry it blindly, and use the manual wp-admin upload or the images.nazuaf.com upload plus the External Featured Image plugin instead.

- After a mass featured image replacement, refresh the R2 backups and rebuild the m.nazuaf.com index, because the mirror reads its images from the backups and stale backups return 404.

- Check that internal links on m.nazuaf.com use the /artikel/<slug>/ form, since the mirror only serves that form and the plain /<slug>/ form returns 404 there.

## Get a subdomain indexed in Search Console

- Establish which Search Console properties already exist and which type each one is before telling the user to create or verify anything, because an already verified domain property changes every later step.

- Read the exact property name shown on the user's screenshot before diagnosing a failed verification, and name that property back, since a screen for the root domain and a screen for a subdomain look alike and call for opposite fixes.

- Never copy a verification TXT token from the root domain onto a subdomain record or the reverse, because the token belongs to the property and method on screen and a copied token verifies nothing.

- Choose a separate URL-prefix property for the subdomain when its sitemap must be submitted and reported on its own, and verify it with the HTML file or meta tag method when you can deploy that file or tag yourself.

- Stop retrying a subdomain sitemap from the root domain property once Search Console rejects it there, and move to the matching URL-prefix property instead of changing DNS records.

- Verify the sitemap and robots.txt live before submission, submit the sitemap from the property that matches its host, and record the discovered page count Search Console reports, keeping the later indexing lag distinct from a submission failure.

## Keep the established report format

- Keep the scheduled report in its established id, title and result format, and do not add a permalink to every report or change that format without the user choosing the change, because the user declined that addition on 2026-12-20 and asked for the report to stay as it was.

- Carry the live permalink of each checked article in the worker report or log even when the user facing report omits it, so a later request for the link can be answered at once without a second lookup.

- Send the live permalink immediately when the user asks for the link, for the exact language version named in the report they replied to.

## Available connectors

- [WordPress Direct](~/workspace/custom-connectors/custom.wordpress-direct/CONNECTOR.md) for listing posts, reading post fields and Yoast meta, and updating posts through the direct REST API.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Run the check in small batches when many articles published at once, and verify each batch live before moving to the next one.

- Recheck every draft after a plugin update that touches canonicals or Open Graph output, since a plugin change can reintroduce a poisoned value.
