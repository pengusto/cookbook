---
name: make-it-happen-again
description: Reduce a user-facing bug report to the smallest verified steps or a concrete test handoff. Use for vague, intermittent or environment-specific symptoms, screenshots and incomplete reproduction steps.
---

# Make It Happen Again

Separate the observed result, the expected result and possible causes. Read supplied screenshots and logs for facts. State whose observation it is and whether you saw it yourself. Record only conditions that might affect the result, such as the build, OS or runtime, flags, input, account state and relevant app or service versions.

Use the normal entry point in an authorized, isolated setup with synthetic or vetted data. If the reported environment or device is unavailable, say what you can verify here. Use a safe dry run or test environment for a flow that can change persistent or external state. Recreate the original path first, then vary one relevant condition at a time. Keep the smallest fixture and sequence that still shows the same observed failure.

Repeat a successful reproduction where practical. For a sporadic failure, report hits and attempts under the tested conditions. Record any useful negative control. A successful run without the symptom leaves reproduction open. A mocked or substitute path only proves what it exercises.

Deliver a copyable brief with environment, prerequisites, numbered steps, expected and actual behavior, observations and uncertainty. Attach small redacted evidence when useful. If you could not reproduce it, give the smallest decisive test with the exact missing device, data or access, and identify who can run it. Stop at the brief unless diagnosis or repair was requested. Keep external posting within separate authorization. Once the brief reproduces the failure, point the user to `$find-the-bad-ingredient` to find the cause; if the bug is in someone else's tool, point to `$can-i-cook-this` to decide whether to take it upstream.
