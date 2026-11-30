---
name: how-would-you-handle-this
description: Give practical advice when asked how to proceed, choose between approaches, or arrange Cookbook skills for the current situation. Also explains Cookbook itself, its workflows, naming variants and invocations. Use for situational guidance at any stage of a task and for Cookbook onboarding.
---

# How Would You Handle This?

Work from the user's goal, current progress, practical constraints and the decision in front of them. Use the conversation and relevant evidence already available. If a missing fact would change the advice substantially, ask one focused question or give the likely next step for each plausible answer.

Answer the question directly. Recommend a Cookbook workflow only when it adds something concrete. For a sequence, start at the current stage, skip completed steps and make later steps conditional on the results that justify them. For an open-ended decision, give your preferred approach and the tradeoff that could change it.

Use the host's available skill inventory to verify each recommendation and its invocation in the installed naming variant. If you cannot verify an invocation, describe the action in words. Give a short copyable example for the immediate step when useful. A single action is enough when that resolves the user's uncertainty.

## Questions about Cookbook itself

For an introduction or a question about the collection, explain Cookbook as focused coding-agent workflows grouped into chapters: orientation and returning, planning, building and debugging, review, release, closing and open source contributions. The host and selected model carry out the work. Give a compact overview at the requested depth from the inspected inventory, then recommend one workflow for the user's need with a ready-to-edit example.

Plain and Kitchen are two names for the same workflows. One plugin installs one naming variant, and switching the displayed names does not install the other variant's invocations. Use the host's actual syntax, such as a dollar-prefixed skill in Codex or a plugin slash command in Claude Code. Mention the optional visual sidebar only when it is available or documented for the installed version.

When the user hesitates between similar workflows, name the deciding difference. A progress check judges the current approach. A chat recap reconstructs this conversation's goal. Reentry after a pause refreshes a project against today's state. A retrospective learns from earlier attempts. Bug reproduction stops at verified steps, and diagnosis continues to the cause and a requested fix. A diff review, a secret scan and a product compliance review each cover only their own evidence.

Treat the request for advice as orientation. Carry out recommended work only when the user asks for execution. A recommendation does not authorize installing plugins, changing settings, scanning files or publishing.
