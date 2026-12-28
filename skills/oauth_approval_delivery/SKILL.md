# Deliver OAuth approval links on a phone

This amendment corrects custom_connector_setup for phone OAuth approval. The base skill still supplies the connection method.

## Use the link the tool returns

- Present only the approval link that credentials.request_api_access returns, then end your reply and wait.

- Never build your own approval URL, redirect page, or download file, and never paste a raw multi-kilobyte spec URL into chat.

- If the link is too long to render as a tap target on a phone, say so briefly, name the provider and scope change, and offer the browser route instead.

- Never send the same approval link a second time after the user says it did not appear or did not work.

## Keep the scope list clean

- Deduplicate the scope list before you request it.

- Verify each scope against the provider docs before you request it.

- If a scope request fails, fix only the scope that failed and request again.

## Offer the browser route when the link fails

- After one failed attempt, stop resending links and offer to open the approval page in the Muse browser while the user takes over.

- Ask the user to tell you what they see, and do not ask them to paste a token or code into chat.

- After the user says they approved, prove access with a harmless read before you claim the reconnect worked.

## Available connectors

- Cloudflare for the OAuth MCP reconnect that showed this failure.

- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Alternatives for better results

- Reconnect with the smallest scope that covers the task.

- When the user is on a phone, prefer the browser takeover route over any link you cannot confirm renders as a tap target.
