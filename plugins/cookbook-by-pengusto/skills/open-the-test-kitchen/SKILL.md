---
name: open-the-test-kitchen
description: Make a repository ready for autonomous agent work on a shared ai-dev branch. Secure the current state, create ai-dev from the stable base without overwriting running work, record the project's tests, manual checks, test build target and approval limits in AGENTS.md, and verify that checks and the test build run from ai-dev. Afterwards any agent can implement open points on ai-dev, push tested commits, deliver one bundled review and open one PR to main only after the user's explicit Go.
---

# Open the Test Kitchen

Prepare a project once so that later requests such as "work on ai-dev on your own" need no further explanation. The project then carries the rules itself, in its `AGENTS.md` and its branch and build setup. Use `$open-the-test-kitchen check` to only inspect an existing setup and report gaps without changing anything.

## Secure the starting point

Fetch the remote and inspect the current branch, working tree, unpushed commits, open pull requests and worktrees. Determine the stable base from project guidance and the remote, normally `origin/main` with green checks or the latest release tag. Never stash, reset, discard or include uncommitted or foreign work. When the checkout is dirty or used by another chat, do the setup in a separate worktree and name the foreign changes in the report.

If `ai-dev` already exists locally or remotely, keep it and its commits. Otherwise create it from the stable base. Check whether the repository deletes merged branches automatically (`gh repo view --json deleteBranchOnMerge`); if it does, record that `ai-dev` must be recreated from `main` and pushed after every merge, and leave the repository setting unchanged unless asked. Pushing the new branch is part of this setup when the user asked for it; creating a remote repository, changing visibility or branch protection needs its own confirmation.

## Learn the project

Derive the values from the repository rather than asking: package manager and test commands, CI workflows, build and deploy configuration, engine or framework (for example Unity ProjectSettings, a web bundler, a mobile project), existing preview or staging targets, the live target, where open points are kept, and any data that belongs to other people, such as student submissions or shared files. Run the test command and a build once to prove they work. Ask only for what the repository cannot reveal, such as which preview host to use when none exists, and bundle those questions.

## Record the working rules

Add or update a `## ai-dev` section in the project's `AGENTS.md` (create the file if missing, and keep `CLAUDE.md` pointing to it when the project uses one). Follow [the section template](references/ai-dev-section.md) and fill every field with checked values. Mark anything unverified. Keep it short, reuse existing project instructions instead of copying them, and leave unrelated content untouched.

## Wire checks and the test build

Make the project's CI run on pushes to `ai-dev` and on pull requests to `main`, reusing the existing workflow. When the project has a preview or WebGL target, set up or reuse a test deployment that builds from `ai-dev` and stays separate from the live version. Do not change the live deployment, secrets or paid plans without confirmation. If no test target is possible yet, record that in the section as an open point.

## Verify and hand over

Commit the setup on `ai-dev` with a clear message and push it. Confirm that the CI run on `ai-dev` started and passed, and that the test build link loads. Report the branch, the recorded rules, the test build link, what was verified and what stays open. Point out that the next request can simply say to work on `ai-dev`.
