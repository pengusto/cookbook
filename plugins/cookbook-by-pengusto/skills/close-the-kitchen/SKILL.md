---
name: close-the-kitchen
description: Close the Kitchen. Guide the current conversation to a verified finish or an intentional pause by reconciling commitments, proposing a small closing plan, completing authorized work and preparing a handoff. Use when the user wants to wrap up, wind down, hand over or close this chat; a guide-only request does not authorize execution.
---

# Close the Kitchen

Bring the current chat to a deliberate stopping point. Use `$close-the-kitchen` to invoke this workflow.

For `$close-the-kitchen handoff <destination>`, read [the targeted handoff guide](references/handoff.md).
Treat `handoff` as a mode only when it is the first argument. Preparing a handoff
does not itself authorize a host transfer or a message to another chat.

## Establish the finish line

Reconstruct the agreed outcome, accepted decisions and remaining commitments from the available conversation and actual artifacts. Resolve material factual uncertainty with relevant tools. Reuse observed results from this chat when the relevant state has not changed; do not rerun checks just to produce a closing message. Ask for missing context only when it materially affects scope; do not invent prior agreements.

On a repeat close, start from the last verified handoff. Reconcile changes, open commitments and live gates such as integration and CI. Reopen a completed item only if new evidence affects it. A newly discovered issue blocks closure only when it affects an agreed outcome. Offer a separate brief for independent follow-ups.

Separate work that is verified complete, actionable now, needs a decision or human action, or has been deferred or cancelled. Do not revive rejected ideas or promote optional suggestions into commitments. Stay within this chat; do not sweep unrelated projects or create tasks, goals or automations unless requested.

When reconciling earlier recommendations, identify what was merely proposed,
accepted, started, verified implemented, deferred/rejected or not evidenced.
Check only material uncertainties against the owning artifacts. Report an old
claim as historical when it cannot be refreshed; do not reopen proven work
just to fill a checklist. A dropped requirement is not completed work.

For an upstream contribution, distinguish local commits, pushed branch, PR
head, CI, maintainer feedback and merge status. Before proposing fork or branch
cleanup, check all relevant own commits and retained recovery references,
including squash/cherry-pick equivalents where appropriate. A merged PR alone
does not establish that every branch is disposable. Report what remains;
deletion and external follow-up need their own authorization.

## Give a closing guide first

Briefly recommend a useful stopping point and the smallest remaining plan, explaining any failed check or unresolved gate. Distinguish finishing the agreed work from intentionally pausing it. A pause is a valid stopping point, but the original objective remains open.

If the user asks only for a guide or says to pause, prepare the guide or handoff without changing files, task states or jobs. Otherwise continue through the already authorized local work without asking again for settled permissions. Ask only when a missing decision materially changes the result, scope, cost, access or an irreversible action. Use the host's question tools when available and permitted; offer a recommendation and keep working on independent branches while an answer is pending. Silence is not approval.

## Finish the selected slice

Complete and verify the necessary authorized work before requesting a remaining human step. Make that step concrete and reviewable: what is ready, what input or permission is missing, where the user acts, and how success will be checked. Use secure credential entry rather than requesting secrets in chat.

Earlier limits such as no edits, no commits, or no publication remain in force. A request to close the chat does not authorize pushing, deployment, external messages, deletion or history rewrites. Do not cancel active jobs or remove staging, backups or temporary copies just because they appear unfinished; inspect ownership, active references and retention requirements first. Diagnose repeated failures or report the specific blocker instead of retrying indefinitely.

Dropping a TODO is not completing it. Change persisted task status only when requested or already authorized, and only to reflect actual work. Do not hide failing checks to produce a clean finish.

## Review cleanup and backups together

When this chat created or downloaded files, or the user requests cleanup, include a scoped cleanup review in the closing plan. Consider backups, staging, test outputs, superseded build packages, downloaded installers and exported documents such as PDFs imported into a document archive. Inspect only relevant locations and distinguish originals, retained recovery copies, reproducible intermediates and uncertain files. Age, filename and apparent duplication alone do not establish that a file is disposable.

Clearly identified disposable temporary artifacts created by this task can be
removed within existing authorization and project rules. Preserve uncertain
files, user data, active dependencies and needed recovery copies; the cleanup
review and approval requirements below still apply to them.

For each proposed removal, give its exact path or identifier, size when available, purpose, reason for removal and the retained recovery source. Verify that source is accessible and covers the data being removed; use an integrity or restore check appropriate to the risk. Check active references and retention requirements. Keep unique originals, the only verified recovery copy and anything with unresolved ownership, recovery coverage or retention needs.

For an exported PDF or other document reportedly imported into Paperless or a similar service, verify the actual destination record and retrieve or inspect the stored original to confirm completeness. An upload attempt, receipt, filename match or search hit alone is insufficient. An archive entry does not resolve legal or original-document retention requirements. If destination access or retention is unclear, retain the local file and ask the user for the missing decision. For installers, check whether the installed application still depends on the download and whether a trusted replacement is available for the required version or recovery needs.

Present a short keep/remove/needs-check recommendation so the user can decide together with the agent. Ask about unclear purpose or retention before proposing removal. A cleanup review does not authorize deletion. If exact removals are not already authorized, ask for approval of the concrete list after completing the independent checks; do not treat silence as approval. Guide-only and pause requests remain read-only. Prefer recoverable removal when supported, then verify authorized removals and report what remains, its size when available and the condition for later cleanup. Never broaden this into a machine-wide file purge.

## Leave a verified handoff

For repository work, check delivery readiness before closing: inspect the working
tree, current branch and upstream, then identify relevant unpushed commits and
unmerged work from this chat. Refresh the remote before comparing branches.
Determine the shared target from project guidance and the actual PR base.
Use the default branch (usually `main`) unless the project integrates through
`dev`, `develop` or another documented branch. Use existing authorization for
each delivery step without asking again. Closing alone grants no permission.

Treat a pushed feature branch as a checkpoint. Unless the user explicitly
chose a narrower deliverable, keep integration open until the shared target
contains the intended changes. If permission is missing, ask for the specific
action and destination before closing. For a requested pause or guide, simply
report the remaining gate and the exact local or remote state.
Do not squash unrelated work, rewrite shared history or delete branches to make
the repository look tidy. Preserve and identify unrelated or uncertain files.

When a commit, push or merge is part of the agreed delivery, make the exact
change and destination reviewable first: identify the intended files, commits,
source and target branches, relevant checks and any required review or branch
protection. Do not include unrelated changes. Fetch before comparing or
integrating; inspect the resulting diff and resolve conflicts without discarding
unrelated work. If the action is authorized, complete it using the project's
normal workflow. Verify the resulting commit and remote or PR state, and check
CI and deployment separately where applicable. If a check, required review or
permission prevents delivery, report the precise gate and retain the work.
Never infer permission to merge, push or publish from a request merely to close.

For each repository, compare the remote branch SHA with the delivered commit.
After integration, fetch again and verify the target content and merge evidence,
including squash or rebase equivalents. Check the working tree for leftover
task files. Before authorized branch cleanup, confirm no unique work, open PR
or active worktree needs the branch. Verify local and remote cleanup separately.

Make resumption on another computer possible with the fewest moving parts:
use the existing remote, a pushed branch or commit, the project's setup commands
and a short next action. Verify the remote contains the delivered commit and
check required CI/deployment separately. Mention any necessary local-only files,
ignored recovery material or host configuration that a clone will not contain;
never sync secrets. Prefer updating an existing project handoff or checklist to
creating another document. If delivery is unauthorized or blocked, name the
exact remaining step instead of calling the work ready on another computer.

Compare the outcome with the finish line and run checks relevant to the selected slice, reusing valid results when the relevant state has not changed. Distinguish local files, commits, pushes and deployments; attempted checks and confirmed results; complete, deferred and blocked work. Identify any shared acceptance still pending, its covered flows and environments, and the consequences of missing it. State important coverage limits.

Lead the closing guide and final handoff with a plain recommendation: ready to close, finish the specified remaining work first, or pause intentionally with the objective still open. Make the decision and its reason easy to scan. In the user's language, use the following labels for every applicable category. Keep the emoji at the start of each label in both the closing guide and the final handoff. Before sending, check that every included label has its listed emoji:

- ✅ Done: agreed work that is actually complete, with brief verification evidence. On repeat closes, use “Previously completed” (DE “Bereits erledigt”) to remind the user of the goal and key verified results in one or two lines, even when unchanged. Include enough context to understand the update without reopening the earlier handoff.
- 🆕 Since the last handoff (DE “Seit dem letzten Abschluss”): on repeat closes, summarize material changes and their effect. If nothing changed, say so briefly in the recap. Keep new ideas under Optional and outstanding checks under Finish here. If the earlier state is unknown, give the current snapshot without guessing what changed.
- 🌿 Git: for each repo changed, always show a compact delivery line. Give the source → intended integration branch, commit/push state, linked PR number and status (or no PR, or unknown), whether the change reached that target, and relevant CI on the target after integration. Flag a different actual PR base explicitly. Never infer integration from a PR badge or target CI from PR checks.
- 🔴 Finish here (DE “Hier noch erledigen”): name concrete remaining commitments in order, including delivery gaps. For blockers, name who can unblock what. Keep small, authorized checks and fixes in this chat.
- 🟡 Optional or deferred: useful but nonessential work or an explicitly postponed item; distinguish these from each other when it matters.
- 📦 Handoff: proactively recommend what to hand off when another host, person or fresh chat would materially help. Say why and give a copyable restart line with destination, goal, verified starting point or artifact, first action and expected result. Preserve limits. Distinguish “Suggested” (DE “Übergabe empfohlen”), “Prepared for …” (DE “Vorbereitet für …”) and verified “Handed off to …” (DE “Übergeben an …”). Report uncertain transfers as unconfirmed. Never silently defer integration or other commitments.
- ✖️ Not recommended (DE “Nicht empfohlen”): name a concrete option already under discussion and give one short reason. Use only when the advice still affects a decision.
- ➡️ Next step: the smallest concrete action, especially for a pause or blocker.

Prefer one short line per item. Use each point once. If the opening recommendation already covers an item, put its emoji there and skip the duplicate below. For example:

**Noch nicht schließen.** Der PR zielt auf den falschen Branch.
🌿 **Git** – fix/export → develop · gepusht · PR #42 offen gegen main · in develop fehlt der Fix.
🔴 **Hier noch erledigen** – Nach der Freigabe den PR auf develop umstellen und die Checks prüfen.
📦 **Übergabe empfohlen** – Nur der Mac mini hat den Testdrucker. „Auf dem Mac mini den Export aus PR #42 öffnen und eine Testseite drucken. Der rechte Rand muss vollständig sichtbar sein.“
➡️ **Nächster Schritt** – Darf ich das Ziel von PR #42 auf develop ändern?

Omit empty categories and avoid inventing optional improvements. A task is ready to close only if the agreed outcome and applicable checks are complete; if evidence is missing, say so. Preserve the distinction between a closed task and a safe stopping point for an unfinished task. Include paths, refs or active job identifiers only when useful for resuming. Do not add fresh improvement ideas after reaching the stopping point.

Preparing to close is not a request to archive or end a voice call. Use a supported host action only when the user explicitly requests that action. If unavailable, explain the manual step without claiming it happened. Never mark an unfinished objective complete to make the chat look closed.
