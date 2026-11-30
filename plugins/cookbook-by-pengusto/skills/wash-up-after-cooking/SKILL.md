---
name: wash-up-after-cooking
description: Close out a merged, closed, superseded or manually integrated pull request. Verify what landed upstream, clean up contribution-specific local artifacts and branches, and assess whether the fork is still needed.
---

# Wash Up After Cooking

Read the PR, related follow-ups and maintainer comments. Fetch the actual target branch and compare the intended behavior or content with the target. Account for squash, rebase, manual integration and subsequent changes. A Closed badge or ancestry alone is insufficient. If the contribution was rejected, partially integrated or remains unclear, keep unique work and state the unresolved part.

Inventory only this contribution's worktrees, branches, builds, captures, temporary app profiles and other outputs. Check staged, unstaged, untracked and relevant ignored content, unique commits and dependencies from open or stacked PRs and active worktrees. Preserve regular app profiles, review evidence and uncertain work. If removing a worktree with submodules requires force, first verify all referenced submodule commits exist on their remotes. Prefer existing recovery points and verify a backup before relying on it.

Remove only verified disposable task-created material and integrated branches within the user's authorization. Recheck the remote and current PR state before deleting a remote branch. Verify that intended files and refs are gone and retained work is still reachable.

For a whole fork, check open PRs, unique branches and tags, releases and attachments, and links, workflows or other known consumers. A merged PR alone is insufficient. Prefer keeping a shared or still useful fork and pruning only its completed branch. Report when no remaining use is evident and obtain explicit authorization before deleting the fork. Keep the fork if the checks are incomplete.

Summarize what landed, what was removed, what remains and why, including any cleanup that still needs a decision.
