# Kpop All Day pipeline: instructions for Claude

Read `docs/HANDOFF.md` first. It says what state the work is in, what this clone
does NOT contain, and how to set up. Then read `docs/memory/MEMORY.md`: one line per
rule, learned the hard way. Open the linked note whenever a task touches its topic.

Non-negotiables (details in the notes):
- Never automate a Google sign-in. The user signs in by hand.
- Work by Script ID (KP-NNN). Trust git log and `projects/*/manifest.json`, not the
  sheet's Pipeline Status, which the user updates by hand and may lag.
- Default visual style is style-3 (see `docs/memory/default-style-is-style-3.md`).
- One script at a time for image runs. Read every generated frame, not a sample.
- Run unattended and flag everything at the end. Never block mid-run on the user.
- Never send the user's personal details to an outside service.
