# Supervise parallel subagents, watchdogs, hardening bounds and CI push holds

## Set the stuck threshold before you spawn

- Record the start time, the scope, and the expected finish for each worker before you spawn it, so you can tell a slow track from a stuck one.

- Treat 10 minutes without new progress as the stuck threshold for any worker, even when the whole job is expected to take longer.

- Put a time bound in every brief for shell work that can hang, and tell the worker to wrap unusual file reads and long commands in `timeout`.

- Tell workers not to use `rev` in this shell, where the POSIX locale makes it loop on multibyte UTF-8, and to read a line tail with `tail -c` or Python instead.

- Ask each worker to report partial findings when a command hits its `timeout` bound instead of retrying it, so a stopped worker still leaves usable evidence.

## Check the stragglers when a sibling finishes

- Check every remaining worker with `subagent.list` as soon as the first sibling finishes, instead of waiting for all of them to report.

- Compare each remaining worker against its expected finish using its running time and its last activity, and look for fresh output files or log lines as proof of progress.

- Treat a worker as stuck when it crosses 10 minutes with no new activity and no fresh output, and do not wait for the user to ask why it is taking so long.

- Tell the user only when a worker crosses that threshold or looks stuck, and keep routine progress silent so supervision does not burn tokens on status reports.

## Close, verify, and take over

- Close a stuck worker with `subagent.close` once the threshold and the lack of progress agree, and note what it had and had not finished.

- Verify the stuck work really stopped before you redo it, by checking the process list for the command it was running and looking for partial files or uncommitted changes it may have left.

- Finish the stuck track yourself or respawn it with a narrower brief, and keep the finished sibling results instead of redoing work that already succeeded.

- Report the cost plainly with numbers when you have them, separating CPU time burned by a hung command from tokens, since a model waiting on a hung tool burns no tokens per minute while the rework does cost tokens.

- Say plainly when a per worker token count is not visible instead of chasing it through records that cost more tokens to read.

## Keep a scheduled watchdog inside its own budget

- Write the watchdog completion contract into the scheduled job body itself when you create or repair the job, because the worker follows that body and may never open this skill. Put the active coordinator rule, the no fetch rule, the pending push note rule and the completed check wording in the body in plain words, and remove any body step that orders push verification on every run.

- When the same watchdog keeps being recorded failed while its reports say work is active and nothing needs the user, read the job body before tightening this skill again. If the body still orders the check that keeps failing or never states the completion contract, propose the exact body edit to the user in the same reply that handles that failed run, with a tappable approval choice, and apply it only after approval, since guidance the run never reads cannot fix the run. Do not stay silent on that run just because the underlying work is healthy, because silence leaves the body unchanged and guarantees the next run fails the same way.

- Treat a scheduled monitor as a checker, not the worker, so one run only verifies activity and repository state, then spawns a fresh coordinator when the work has stalled and ends. Push proof belongs to a run where no coordinator is actively integrating, not to every run.

- Never let the monitor run do the recovered batches itself, because a run that integrates work inside its own time budget can time out mid batch and leave the next run to rediscover the same half integrated state.

- Put the recovery limits in the coordinator brief before it starts, including a low parallel build job count such as `CARGO_BUILD_JOBS=1` or `2` on a small machine and integrating one batch alone before spawning parallel workers, so integration does not die out of memory.

- Check for duplicate coordinators and uncommitted leftovers before spawning a replacement, and record the exact commit, branch and dirty files the replacement inherits.

- Verify the remote state after a fetch when no coordinator is actively integrating, by ancestry for an ordinary push route and by tree hash when the route rewrites the commit on the way out, since a different remote commit with an identical tree and message is a landed push that ancestry checks will call diverged forever. Report a diverged local and remote head with its tree difference instead of assuming a push landed or forcing one during active work.

- Prove that tree match without running git inside the active repository, by taking the local head from the repository files and the local tree from the coordinator record when it carries one, and the remote head through `git ls-remote` from outside the repository with its tree through the host API, so the checker does not trip an execution risk gate or fetch into a tree a coordinator is integrating.

- Do not fetch at all while a coordinator is active and recent, not even into a separate monitor ref, because the fetch can time out against the same network and turn a healthy check into a failed run while proving nothing the next run cannot prove.

- Treat different local and remote heads during an active batch as the expected mid batch state rather than a divergence finding, and record both heads without claiming the relationship between them until the coordinator stops or finishes.

- End a watchdog run as a normal silent check when the coordinator is active and recent, even when push proof is still pending, and record the pending commit as a note for the next run instead of reporting the check unfinished or asking the user for a fresh approval each hour. Word the report as a completed check with no blocker for the user, since calling the finding unfinished is what marks the run failed. The one exception to that silence is a body edit or retire the check proposal owed under the rules in this section, which goes to the user in that same reply.

- Escalate a pending push only when the same commit is still unproven after the coordinator has stopped or finished its batch, or when a replacement spawn is actually needed and blocked, because that is when the gap can lose work.

- Retire the check when its reason ends. When the user decides to leave a service stopped, or the watched work is declared complete or stopped for good, propose disabling or pausing its scheduled check, or the exact body edit that removes the now pointless verification step, in the same reply that reports that decision, with a tappable approval choice. A check left running after that decision only accumulates failed runs against a state the user already accepted, and reporting each failure again without the proposal changes nothing.

## Bound open ended hardening and audit work

- Write the finishing rule into the coordinator brief before open ended hardening or audit work starts, including what counts as a finished territory, how many repair rounds a territory gets before it counts as done with small leftovers recorded, and which failures still reopen it, such as a red workflow notice. Without that rule each round finds new leftovers in the same territory and the work has no reachable end.

- Apply a round cap the user sets to every territory in that work at once and recount finished against total under the new rule in the same reply, instead of relaunching coordinators that keep hunting leftovers past the cap.

- Report progress as finished count against total count in plain words first, then the percentage, because a map of partly touched territories reads as no progress at all and invites the user to chase a number that was never defined.

## Hold new pushes behind a red workflow

- Treat a user approved CI gate as a push hold, not only a counting rule. Once the main workflow is red, workers keep building and committing locally, but only CI fix commits go out until one full run of that workflow succeeds on the fix commit.

- Name the exact workflow that must go green in the coordinator brief, and do not count a different workflow, a single green job, or a green run on an older commit as the gate passing.

- Mirror the workflow checks before every push while the gate is red, covering every manifest, crate, package and target the workflow builds, not only the main workspace. A check that skips a secondary manifest will keep rediscovering its failures one pushed commit at a time.

- Note which workflow jobs cannot be mirrored locally, such as another operating system, and read those job logs first after a fix push instead of assuming the local pass covers them.

- Tell the user plainly when the hold starts and when the full green run lands, with the run link, because each push into a red workflow sends another failure notice and the user feels that cost before seeing any progress.

- Resume ordinary pushes only after that full green run, and if the next ordinary push turns the workflow red again, restart the hold and say so instead of letting new work pile onto the new failure.

## Resolve a bare stop before closing anything

- List every active work across the main chat and side chats with `subagent.list` before acting on a stop that names no object, including browser tasks and coordinators, since the work the user means may be running in another chat.

- Match the stop to the work the user last interacted with or that just hit a blocker in any chat, and name that match back when you confirm, instead of closing the largest or most visible coordinator in the current chat.

- Ask one tappable choice naming each active work when two or more matches stay plausible, and close nothing until the user picks, because restarting a wrongly stopped coordinator costs more than one tap.

- Restart and verify any work closed by a mistaken stop before reporting the corrected stop, and check its uncommitted changes first so the restart inherits the state the stop interrupted.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Run the tracks one at a time yourself when each track is small, since supervision overhead can cost more than the parallelism saves.

- Give the longest track to yourself and delegate the short tracks, so the first sibling finish prompts your check while you are already working.
