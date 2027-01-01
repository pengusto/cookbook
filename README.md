# Cookbook by Pengusto

Project: **Cookbook by Pengusto** · GitHub repository: [`pengusto/cookbook`](https://github.com/pengusto/cookbook).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/cookbook-banner-storybook-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="assets/readme/cookbook-banner-storybook-v3.png">
  <img alt="AI illustration: the Cookbook penguin cooking in a cream-and-wine-red kitchen rising from an open cookbook, beside workflow recipe cards." src="assets/readme/cookbook-banner-storybook-v3.png">
</picture>

[![MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](README.md#build-and-verify) [![Beta](https://img.shields.io/badge/status-experimental_Beta-orange)](docs/public-release-review.md) [![CI](https://img.shields.io/badge/CI-launch_checks-grey)](https://github.com/pengusto/cookbook/actions/workflows/check.yml)

[English](README.md) · [Deutsch](docs/readme/README.de.md) · [简体中文](docs/readme/README.zh-CN.md) · [日本語](docs/readme/README.ja.md) · [Español](docs/readme/README.es.md) · [한국어](docs/readme/README.ko.md) · [Português (Brasil)](docs/readme/README.pt-BR.md) · [Français](docs/readme/README.fr.md)

**A recipe for the next step in your coding chat.**

Cookbook gives developers using Codex or Claude Code 31 focused workflows: plan a project, check progress, recover context after a break, review before sharing, and close with a useful handoff. Pick a recipe when you need it; your host and model carry out the work.

Choose **Plain questions** or **Kitchen names**. Both are built from the same maintained instructions; install one naming style per host.

**Experimental public beta · 0.14.1.** [Browse the recipes](https://pengusto.github.io/cookbook/cookbook.html) · [Plain](https://pengusto.github.io/cookbook/cookbook-plain.html)

## Quickstart: choose one naming style

Install and sign in to Codex and/or Claude Code first. The examples install Kitchen; use `--ref plain` for Plain in Codex. Both naming styles share one plugin identity, so install one at a time. Building packages does not change host installations.

Codex — no local build required:

```sh
codex plugin marketplace add pengusto/cookbook --ref kitchen
codex plugin add cookbook-by-pengusto@cookbook-by-pengusto-local
```

After installation, start a fresh Codex session and try:

```text
$ask-the-chef Explain Cookbook and recommend a workflow for returning to a project after a long break.
```

Ask the Chef explains Cookbook, gives advice and recommends workflows. It runs a recommended workflow only when you ask. For Plain, use `--ref plain` during installation and `$how-would-you-handle-this` in the chat.

Claude Code — first run the build and verification commands below:

```sh
claude plugin marketplace add ./dist/kitchen/claude --scope user
claude plugin install cookbook-by-pengusto@cookbook-by-pengusto-local --scope user
```

Before switching styles, back up the installed package, natively uninstall only the Cookbook plugin, remove only its marketplace registration, then register the other style. Avoid unintended duplicate installations. Existing standalone aliases are not automatically removed.

Individual installation is supported; the destination must be empty for this workflow. This creates close-the-kitchen; plain creates can-we-finish.

```sh
python3 scripts/cookbook.py install kill-the-todos --variant kitchen --dest /empty/local/skills
```

Codex: `$close-the-kitchen` · Claude Code: `/cookbook-by-pengusto:close-the-kitchen`

`skills/<stable-id>/` → `catalog.json` → `dist/{plain,kitchen}/{codex,claude}` · `site/downloads/`: 4 plugin ZIPs + 62 individual ZIPs + `SHA256SUMS`.

## Build and verify

Python 3.10+ and Git are required to build; no Python packages are needed. Install and sign in to Codex and/or Claude Code separately. Run these commands from the repository root.

```sh
git clone https://github.com/pengusto/cookbook.git
cd cookbook
python3 scripts/launch_check.py
```

## The recipe menu

Every dish with its ingredients is listed in [RECIPES.md](RECIPES.md).

| Plain | Kitchen | What it does | Why it helps |
|---|---|---|---|
| How Would You Handle This? | Ask the Chef | Explains Cookbook, gives advice on your current situation and suggests skills in a sensible order. | One place to start, whether you are new or stuck mid-task. |
| Find Our Work | Find the Recipe | Finds an earlier chat, repository or file when you no longer know where it is. | Lost work turns up with a verified source. |
| Where Does This Chat Belong? | Find the Kitchen | Suggests which project a chat belongs to and moves it on request. | Your chats stay organized by project. |
| Sort and Triage | Sort the Ingredients | Sorts a pile of emails, files, tasks or links by relevance and next action. | You see what matters first. |
| Catch Me Up | Back to the Kitchen | Brings you back into a project after a break and compares the last state with today. | You know where to restart without rereading everything. |
| Where Were We? | What Was I Cooking? | Recovers what you originally asked for in this chat and what has drifted. | You can tell whether the work still matches your goal. |
| Untangle This Chat | Split the Menu | Summarizes an overloaded chat and splits independent topics into separate chats. | Long chats become manageable again. |
| Help Me Focus | One Dish at a Time | Switches replies to a short, action-first style. | Answers are easier to read and to start on. |
| How Do I Start? | Prep the Kitchen | Turns an idea into a small first plan, explains existing code or compares options. | Projects start with a clear, small first step. |
| Finish My Prompt | Finish My Order | Completes a half-written prompt as an editable draft. | You get a well-formed request without writing it all yourself. |
| Which Name Wins? | Name That Dish | Suggests names for a product, project or skill, including paired Cookbook names. | You get comparable name options with reasons. |
| Which One Wins? | Best on the Menu | Grades options such as products, tools or offers per criterion with German school grades and a weighted overall grade. | You see at a glance which option wins and why. |
| You Got This | You’re the Chef | Carries out a project goal on its own and checks the actual result. | You can hand over a bigger goal and get a verified outcome. |
| Set Up ai-dev | Open the Test Kitchen | Makes a repository ready for autonomous agent work on a shared ai-dev branch with tests, a test build and one PR to main after your Go. | Later requests to work on ai-dev run safely without repeating the setup rules. |
| Am I Making Progress? | Are We Cooking? | Checks whether the current task is really moving forward. | Stalled work and side quests get noticed early. |
| Why Is It Broken? | Find the Bad Ingredient | Diagnoses a current bug or failing check and fixes it when asked. | You find the cause instead of guessing. |
| Reproduce This Bug | Make It Happen Again | Turns a vague bug report into minimal, verified reproduction steps or a test handoff. | A bug becomes something others can check and fix. |
| Can We Simplify? | Trim the Recipe | Finds unnecessary complexity in a change and proposes smaller alternatives. | Code stays easier to read and maintain. |
| Review My Changes | Taste Before Serving | Reviews a diff or pull request for real defects and regressions. | Problems surface before you share the change. |
| Did I Leak? | Keep the Recipe Secret | Scans a repository and its Git history for secrets and private data. | You avoid publishing credentials or personal data. |
| Will They Sue Me? | Can I Serve This? | Checks an app or website for privacy, consumer-rights, accessibility and licensing gaps. | Launch risks become concrete, scoped tasks. |
| Am I Ready to Share? | Ready to Serve | Prepares a repository and README for sharing and checks that a release is actually live. | Others can understand and use what you share. |
| What Did We Change? | What’s New on the Menu? | Writes user-facing release notes from verified changes. | Release notes match what really changed. |
| Can We Finish? | Close the Kitchen | Wraps up a chat by checking promises, finishing authorized work and preparing a handoff. | Nothing agreed gets lost at the end. |
| Here We Go Again | Why Did It Burn? | Looks back at past work for recurring failures and their causes. | The same mistakes stop repeating. |
| Should I Contribute? | Can I Cook This? | Checks whether a bug or idea in an existing tool is worth an upstream contribution and testable for you. | You only start a PR when it has a real chance. |
| Draft My PR | Plate the Dish | Prepares the patch and a local PR draft using the project template, tests, screenshots and a privacy check. | Maintainers get a contribution that is easy to review. |
| Handle My PR Feedback | Touch Up the Dish | Picks up an open PR, sorts review comments and CI, and makes requested fixes. | Review rounds go faster and nothing is overlooked. |
| Clean Up After My PR | Wash Up After Cooking | Checks what landed upstream and removes leftover branches, builds and, with approval, the fork. | Your machine and GitHub stay tidy after a contribution. |
| Catch Up With Upstream | Keep the Recipe Fresh | Checks what changed in a project your work builds on and sorts your own changes into upstreamed, still needed, needs adapting or broken. | Patches, forks, plugins and translations keep working after upstream updates. |
| Rotate the Stack | Check the Fridge | Reviews installed tools, checks maintenance and alternatives, and recommends what to update, replace or remove. | Your tool setup stays current, secure and easy for agents to work with. |

[macOS profiles](skills/rotate-the-stack/macos.md)

Additional modes: `$prep-the-kitchen explain <flow>` explains existing code; `$prep-the-kitchen choose <decision>` compares suitable options; `$open-the-test-kitchen check` inspects an existing `ai-dev` setup without changing anything; `$ready-to-serve verify-live <target>` checks actual delivery; `$close-the-kitchen handoff <destination>` prepares a targeted handoff. Plain uses `$how-do-i-start`, `$set-up-ai-dev`, `$am-i-ready-to-share` and `$can-we-finish` with the same arguments. Explanation, comparison, inspection and verification alone do not authorize changes; a prepared handoff is not a completed transfer.

Ask for a second opinion with `$ask-the-chef` (Kitchen) or `$how-would-you-handle-this` (Plain). It offers advice, an available skill or a short sequence based on where you are. For upstream work, use **Can I Cook This?** to assess a contribution, **Plate the Dish** to prepare a local draft using the project template, then **Wash Up After Cooking** to verify what landed and assess what can be removed.

Choose by situation: [workflow guide](docs/choosing-workflow.md). For a current failure use `$find-the-bad-ingredient` (Kitchen) or `$why-is-it-broken` (Plain). To exercise a real user journey, use `$youre-the-chef usertest <flow>` or `$you-got-this usertest <flow>`; this reports findings without automatic repairs and is not research with human participants.

Use `$youre-the-chef <goal>` (Kitchen) or `$you-got-this <goal>` (Plain) to delegate implementation through a checked result. `gauntlet` adds a finite critique loop; `plan` discusses the remaining work and scope; `audit` reports findings without broad implementation. This differs from prompt completion, which only drafts the request. A skill invocation does not start a timer: for multi-turn work, an explicitly requested Codex Goal can continue at idle boundaries; a requested recurring schedule uses a separate host automation.

## Update

```sh
git status --short
git pull --ff-only
python3 scripts/launch_check.py
```

Commit or separately back up your changes before pulling. A rebuild updates local packages, not an installed plugin cache. Back up the installed package and use native uninstall/reinstall to refresh it. See the detailed Mac setup guide. [Mac setup](docs/mac-setup.md).

## Website

DE/EN landing pages support the system light/dark preference. Website language and naming style switch independently; website translations do not translate skill instructions. Start the local preview and open the printed URL. The website is published on GitHub Pages; Store submission is separate.

```sh
python3 scripts/cookbook.py serve --port 8767
```

`index.html` / `kitchen.html` (DE), `index-en.html` / `kitchen-en.html` (EN). [Website details](docs/landing-page.md).

## Limits and status

Package, hash, link and portable rebuild checks are automated. The maintainer confirmed the twelve-skill 0.4.0 Desktop picker and closing guide; 0.5.0 separately tested the new introduction in a fresh native Codex invocation. These are dated checks, not full visual acceptance of 0.6.0 or Store approval. The visual Cookbook offers 12 UI languages and system/light/dark themes; UI language does not translate workflow instructions. The optional local MCP sidebar is a separate package.

Security and legal review recipes guide checks; they provide no guarantees. Repository and website publication are separate from Store submission. Imported Git histories and their attribution remain preserved, including maintainer-approved historical contact pages; the four superseded GitHub repositories were removed with maintainer approval. [0.5.0 acceptance](docs/acceptance-0.5.0.md) · [Release review](docs/public-release-review.md).

## Contributing and licenses

Report issues or send focused pull requests. Edit only the shared skills source and keep all eight READMEs aligned. Original code and skills are MIT; third-party icons retain MIT/ISC notices and artwork is AI-generated.

[Contributing](CONTRIBUTING.md) · [MIT](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Maintenance](docs/maintenance.md).

Existing Cookbook logo: Cormorant Garamond outlines under SIL OFL. Recipe illustrations are AI-generated; no screenshot or host acceptance is implied. [Asset provenance and licenses](THIRD_PARTY_NOTICES.md) · [Logo guide](assets/brand/GUIDE.md).

## Support development

If Cookbook is useful to you, you can [support my open-source work](https://github.com/sponsors/pengusto).
