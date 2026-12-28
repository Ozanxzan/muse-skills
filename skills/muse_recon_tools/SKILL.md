# Run recon tools from Muse

## Set the proxy before any scan

- Export `HTTP_PROXY` and `HTTPS_PROXY` in the shell before you run any network recon tool, because Go tools such as nuclei and httpx hang without them in this VM.

- Use the egress proxy at `http://hatch-egress-proxy:3128` when the shell environment does not already provide one, and let any proxy credential come from the shell environment.

- Never write a proxy credential or token into a file or a skill.

- Pass the explicit `-proxy` flag to nuclei as well as setting the environment, because the flag plus the environment together made the blocked scan run normally.

- Call each tool by its full path under `~/.local/bin`, such as `~/.local/bin/nuclei`, because those tools are not in the Muse PATH.

## Prove the scan runs before the full scan

- Run a small verbose probe against two hosts first and read its output to confirm requests reach the targets through the proxy.

- Treat a hang with no output as a proxy problem first, and check the proxy settings before you retry with a larger scan.

- Stop after a repeated hang instead of launching the full scan again, and record the exit code and the output size so the next run can tell a hang from a clean zero result.

- Keep the full scan bounded with a rate limit and a host list file, and record the host count, the template count and the duration beside the result.

## Stay in scope and protect the machine

- Run recon only against targets that are in scope for the program and that the user owns or has written authorisation for.

- Include the research header the program requires on every request when the program asks for one.

- Do not run a Muse recon scan at the same time as a Hermes scan on the same target, because RAM is tight and two scans compete for it.

- Check free memory before a large scan and shrink the scan or hand it to Hermes when free memory is low.

- Save the scan output and the report under the hunt workdir, and record whether the result is a verified zero or an inconclusive hang.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Hand a large CVE scan to Hermes when the Muse shell keeps hanging, and verify from its verbose output that requests really reached the targets.

- Reuse a proven host list from an earlier hunt only after you check the new program scope still covers those hosts.
