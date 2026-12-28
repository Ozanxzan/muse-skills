# Host sensitive backups safely

This amendment corrects file_hosting for backups and archives whose contents can carry secrets. The base skill still supplies the choice of host and the general sharing rules.

## Classify the contents before any upload

- List what is inside the archive before you upload it, and treat config files, database dumps, password hashes, salts, tokens and private keys as secrets even when the archive name looks harmless.

- Check who can open the destination link without signing in, since a password on the listing page does not protect a short link that anyone can open.

- Stop and ask the user before uploading a secret-bearing archive in plain form to anyone-with-the-link storage, and offer encryption before upload or a private destination instead.

- Check the upload credential scope before you schedule a recurring backup, and confirm a working delete path and a retention limit so old copies do not pile up beyond reach.

## Encrypt, test and clean up

- Encrypt the archive on this machine before upload when the destination is link-based, using a maintained tool such as age, and upload only the encrypted file.

- Keep the private key out of the uploaded archive and out of chat, memory and logs, store it with tight file permissions, and keep a second copy in a separate encrypted backup the user already trusts.

- Run one encrypt and decrypt round trip on a small test file before the first real upload, and say plainly that losing the key makes the backup unreadable.

- Verify the remote file name and size match the encrypted file you sent, then delete the plain local copy.

## Prove deletion by the link, not the listing

- Fetch the old link itself after a deletion, with a small range request when the host supports it, because a file can vanish from the listing while its link still serves the contents.

- Report a deletion as done only when the link no longer returns the file, and report a leftover listing entry separately from live contents.

- Recheck every earlier plain copy the same way when a backup scheme changes, since fixing tomorrow's run leaves today's exposed copies live.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Prefer named-person access with an expiry over encryption when the host truly enforces it and the user does not want the key custody burden, and verify that access as an outsider would.

- Exclude secret files from the archive when the backup still restores without them, and name what was left out so the restore is not a surprise.
