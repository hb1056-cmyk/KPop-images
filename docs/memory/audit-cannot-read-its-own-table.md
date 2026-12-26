---
name: audit-cannot-read-its-own-table
description: An audit that reads the same table the generator reads can never disagree with it; the expected values must be stated independently.
metadata:
  type: feedback
---

An audit must not get its expected values from the same place the code under
test gets them. On 2026-11-18 the background-clash check read `clauses.CLASH` —
the same table `bgof()` reads — so emptying an entry made the generator stop
substituting **and** made the check stop objecting. It could not disagree with
the thing it was auditing.

**Why:** it looks like a real check, it passes, and it is decorative. Only the
negative test found it, by deleting a CLASH entry and watching the audit stay
green.

**How to apply:** write the expected table out again inside the audit and assert
the two match, so a change has to be made in both places and stated. More
generally, when a perturbation of a constant does not fail the check, ask
whether the check is reading that same constant. Related: [[checks-fail-wrong-as-often]],
[[predicates-expire]].
