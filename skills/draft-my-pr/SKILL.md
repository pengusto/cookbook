---
name: draft-my-pr
description: Prepare a local pull request draft for an upstream contribution. When asked, implement and verify the focused patch, use the upstream template, capture relevant screenshots and review the exact outgoing material for private data.
---

# {{TITLE}}

Confirm the canonical upstream, target branch, issue or discussion, contribution requirements and AI policy. Select the applicable template from the target repository, including platform-provided defaults when relevant. Preserve headings, required fields, checklist meaning and disclosure requirements. For multiple templates, pick the one matching the change. Use a short summary and test section only when no template applies.

Fetch the target before comparing and record the base and head. Respect existing work. If the user requests implementation, reuse an appropriate checkout and use a focused branch or worktree. Keep a short local record of task-created paths, test profiles and builds when they will later need cleanup. Draft from the existing patch when asked for drafting alone.

Verify the affected user flow and run proportional checks. In the draft, distinguish observed reproduction, tests of the patch, automated or stubbed coverage, and live checks still open. Claim a checked box only when supported. Use the project's close or reference conventions according to what the patch actually resolves.

For visible changes, capture the same flow before and after with comparable viewport, test data and settings. Use synthetic or vetted data. Label the actual commits or builds, including any backport or mock. Include the images in the template's evidence section or reference local files pending upload. If a capture cannot be made, state what remains. Preserve images needed for the draft and clean task-created intermediate builds and captures that are safe to discard.

Before any authorized external action, inspect the exact outgoing diff, commit range and messages, binary or generated files, PR text, logs and images. Look for credentials, private links or paths, identifiers, account or device details and image metadata. Keep sensitive values out of output. Recheck any corrected artifact and match the reviewed head to the one being shared. A tree-only scan cannot cover commit messages or media contents.

Return the local title and template-filled body with actual evidence and open checks. Keep push, fork creation, uploads and opening a GitHub draft within the user's explicit authorization. A GitHub draft is visible to people with repository access. Once the PR is open and reviews or CI results arrive, point the user to `${{ID:handle-my-pr-feedback}}` for follow-up.
