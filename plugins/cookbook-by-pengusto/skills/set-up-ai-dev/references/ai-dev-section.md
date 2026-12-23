# ai-dev section template

Copy into the project's `AGENTS.md`, fill in checked values and remove lines that do not apply.

```markdown
## ai-dev

Autonomous agent work happens on the branch `ai-dev`. The user reviews once and gives an explicit Go before anything reaches `main`.

- Base: `main` (stable state: <green CI on main | latest tag>)
- Open points: <issues with label X | docs/TODO.md | .scratch/handoff.md>
- Tests: <command>
- Check by hand: <levels, scenes, pages or flows to play or click after a change>
- Test build: <command> → <preview URL> (built from ai-dev)
- Live target, never from ai-dev: <URL or branch>
- Always ask before: <student files, shared access, releases, data migrations, paid services>

Working on ai-dev:

1. Fetch, check branch, working tree and open work. Never overwrite running or foreign work; use a separate worktree when the checkout is busy.
2. Implement the clear open points one after another. Make small design and technical decisions yourself and note them.
3. Test each change with the tests above and a real run of the affected flow. Commit one logical change at a time and push only tested work to `ai-dev`. No separate PR per fix.
4. Ask only when stuck, when a step is hard to undo, or when the "always ask" items are affected. Keep working on independent points meanwhile.
5. Update the test build from `ai-dev` and check that it loads.
6. Deliver one bundled review: per point Before → After → How to test (link, starting state, expected result), screenshots where useful, own decisions, and what is open.
7. After the user's explicit Go, open one PR from `ai-dev` to `main`, merge it when checks are green and the content matches the accepted state, then confirm the runs on `main`. If merged branches are deleted automatically, recreate `ai-dev` from `main` and push it.
```
