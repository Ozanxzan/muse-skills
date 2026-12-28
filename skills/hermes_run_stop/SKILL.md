# Stop a Hermes run and verify it

## Name the run before you act

- Repeat the run name and the work it covers back to the user before you stop anything.

- Stop only the run the user named and leave every other Hermes run alone.

- Ask the user to name the run when the request does not name one clearly.

- Tell the user plainly what keeps running when a stop covers only part of the work.

## Verify the stop before you report it

- Record the time you issued the stop and the exact command you used.

- Check the process list with `pgrep -af "hermes -z"` right after the stop and again after a short wait.

- Check the run log and the live feed for new activity after the stop time.

- Treat one empty process check as not enough proof on its own.

- Report the run as still running when a process reappears or the log shows new activity, and name the evidence you saw.

- Report the run as stopped only when the process check stays empty and the log shows no new activity.

- Ask the user before you restart the gateway service to force a stop, because that service also carries other Hermes work.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Pause new work in the same repo while a stop is unverified, so a restarted process does not silently resume the old work.

- Ask the user which run to keep when two runs share a repo and only one should stop.
