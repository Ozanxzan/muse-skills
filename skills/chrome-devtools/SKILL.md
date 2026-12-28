---
name: chrome-devtools
description: Debug and automate web pages with Chrome DevTools MCP in Muse — navigate, snapshot, click/fill, read console and network, screenshot, performance trace, and Lighthouse — for local pages and locally served sites.
---

# Chrome DevTools in Muse

Use this when pengguna asks to debug, inspect, screenshot, or automate a web
page with Chrome DevTools, or to check a page's console, network,
performance, or Lighthouse result.

Read the connector doc first:
`~/workspace/custom-connectors/custom.chrome-devtools/CONNECTOR.md`.
It has the verified commands, the 33 tools in `tools.json`, and the limits.

## The one rule

**Local pages only.** The local Chrome cannot open public https sites
from this VM (authenticated egress proxy; verified
`ERR_TUNNEL_CONNECTION_FAILED` / `ERR_NO_SUPPORTED_PROXIES`). Use
`file://` URLs or `http://localhost:<port>` pages. For a public site
such as nazuaf.com, use Muse's cloud browser (`browser.browse`) instead
— do not retry the same https URL through this connector.

## Setup (once per VM)

The package (`chrome-devtools-mcp@1.13.0`) and Chrome for Testing 157
are already installed in the workspace. Start the daemon with the
helper's fixed flags — never run the raw `chrome-devtools` binary first,
its implicit start looks for `/opt/google/chrome/chrome` and leaves a
broken daemon behind.

```text
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py start
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py status
```

Stop it when done: `.../client.py stop`.

## Two ways to work

### 1. CLI daemon — interactive, state persists across calls

```text
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py cli -- list_pages
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py cli -- new_page "file:///path/page.html"
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py cli -- take_snapshot 2
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py cli -- click 2 "1_3"
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py cli -- resize_page 2 1280 720
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py cli -- take_screenshot 2 --filePath /tmp/shot.png
```

### 2. Batch — deterministic multi-step in one session

Write a JSON array of `{name, arguments}` calls and run it once. In a
fresh session page 1 is `about:blank`, so navigate page 1 instead of
guessing a new page's number. Screenshots go to `--out-dir` as files,
not base64.

```text
python3 ~/workspace/custom-connectors/custom.chrome-devtools/bin/client.py batch --calls-file <calls.json> --out-dir /tmp/out
```

## Workflow

1. Navigate (`navigate_page` / `new_page`), then `wait_for` if needed.
2. `take_snapshot <pageId>` to get element uids.
3. Interact with uids: `click`, `fill`, `hover`, `press_key`.
4. Inspect: `list_console_messages`, `list_network_requests`,
   `get_css_styles`, `evaluate_script`.
5. Visual: `resize_page <pageId> 1280 720` first, then `take_screenshot`.
6. Performance: `performance_start_trace`, `performance_stop_trace`,
   `performance_analyze_insight`, `lighthouse_audit`.

## If it hangs

`Timeout waiting for daemon response` usually means a screenshot was
taken at the default 3840x2160 viewport. Stop the daemon, start it
again, resize to 1280x720, and retry. Full recovery notes are in
`CONNECTOR.md`.
