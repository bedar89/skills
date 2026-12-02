---
name: improve-codebase-architecture
description: Survey existing code for architectural friction and compare concrete improvements in an offline visual report. Starts from the user's pain point and leaves source files unchanged.
disable-model-invocation: true
---

# Improve codebase architecture

Find places where a simpler interface could hide useful complexity and make a
real change easier. This is a read-only survey, not an implementation command.
Read the [design reference](references/CODEBASE-DESIGN.md) before judging a
candidate. Read [deepening](references/DEEPENING.md) when its dependencies affect
the proposed structure or tests.

## Start with the problem

Use the user's named difficulty and subsystem as the scope. Read the project's
`AGENTS.md`, the complete relevant owners, and their governing decisions first.
Use existing domain language. Glossaries and ADRs can have any project-owned
location; `GLOSSARY.md` and `docs/adr/` are examples, not required files.

When no direction was given, inspect recent commit history for areas that
change together. Start there, then widen only when the evidence warrants it.
State which paths you examined and which areas remain unexamined. This skill
does not establish general security coverage or diagnose a live service.

## Explore friction

Read callers as well as definitions. Look for:

- One concept that requires following many small files.
- An interface nearly as complicated as its implementation.
- Duplicated decisions or assumptions that callers must keep in sync.
- Hidden ordering, configuration, or error rules spread across callers.
- Tests of isolated helpers that miss the behavior of their actual callers.

Apply the deletion test from the design reference. A short wrapper can earn its
place by keeping important knowledge out of callers. Line count alone is not
evidence that it should disappear.

For genuine breadth, one fresh read-only Codex researcher may examine the
bounded scope. Use the current harness's supported native or delegate route,
inherit the selected subscription model and effort, and give it its own output
location. No paid fallback or mandatory review panel. If delegation is
unavailable, inspect the same scope yourself and say so.

Respect accepted decisions. Surface a conflicting proposal only when concrete
friction justifies revisiting the decision, and identify that conflict.

## Compare supported candidates

Present at most five improvements worth considering. For each, include:

- Files and concrete evidence of the current difficulty.
- What would change and what useful behavior must remain.
- How callers, maintainers, and tests would benefit.
- Before and after diagrams, using the project's terms.
- Change risk, dependency strategy, and how to verify the result.
- Recommendation strength: strong, worth exploring, or speculative.

Distinguish observed facts from expected benefits. Do not promise speed or
quality improvements that were not measured. If no candidate has enough value
or evidence, report that rather than inventing a refactor.

Write the report using [HTML-REPORT.md](HTML-REPORT.md), in a fresh directory
under the OS temporary directory. Keep source content as escaped text. All
report resources are inline and work without JavaScript or network access.
Use the current harness's approved HTML presentation route. In T3, use
`html_preview` followed by `html_render` when showing the report. If that route
is absent, link the local file and name the missing visual verification.
Do not start a server, run a desktop-open command, or upload private evidence.

## Hand back a decision

Recommend one candidate when there is one. Ask a single choice question only
if a real product or scope decision is still open. Do not ask the user to
repeat a choice already made or supply facts you can inspect.

A scan creates only the external report. Leave code, tests, glossaries, ADRs,
Git state, and dependencies in the examined repo unchanged. Mention possible
documentation updates as proposals. Choosing a candidate does not itself
authorize its implementation, commits, publication, or deployment.

For a later authorized design task, the existing
[architect](../architect/SKILL.md) can help shape the change. It is not a scan
prerequisite and can proceed to implementation, so load it only within the
actual follow-up scope.

## Source

Adapted from Matt Pocock's
[improve-codebase-architecture](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/engineering/improve-codebase-architecture)
and `codebase-design` at the same commit. MIT, see [LICENSE](LICENSE).
Local changes keep the survey read-only, use existing project owners, correct
the deletion test, bundle design references, use an offline report, and follow
the available harness instead of requiring a particular skill tool.
