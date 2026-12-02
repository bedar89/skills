---
name: writing-for-agents
description: Improve explicitly selected skills, AGENTS.md files, and documents agents follow, with clear references and checkable completion criteria. Preserve the existing instructions and permission boundaries.
disable-model-invocation: true
---

# Writing for agents

Make instructions easier to find and follow. Apply this to a named skill,
`AGENTS.md`, or document reached through an agent-facing reference. This is not
a general audit of whether product or infrastructure documentation is factual.

Read the project's `AGENTS.md` and the owners of the selected documents first.
Use its existing document layout and terminology. A review request produces
findings without source edits. An editing request covers only the named scope.
Preserve obligations and permission boundaries while improving their wording.
Do not create a `CLAUDE.md` or a new general workflow as a side effect.

For skill metadata and invocation choices, read
[SKILL-MECHANICS.md](SKILL-MECHANICS.md). For other agent-facing prose, work
directly through the guidance below.

## Make references precise

A reference tells the agent what a source owns and when to read it. Its wording
determines whether the source is reached. If a required source is often missed,
sharpen the reference before copying its entire content into the entrypoint.

- Put the action or triggering concept first.
- Name distinct situations the source handles. Collapse synonyms for one case.
- Keep the path and its purpose together.
- State required reading as required reading, not an optional suggestion.

For example, replace "see the docs if useful" with "Before changing account
permissions, read `docs/access-policy.md`, which owns the authorization rules."
Use the actual owner and path in the project, not that example by default.

## Balance context and human effort

Always-loaded instructions cost attention on every turn. Documents read only
when needed cost the shorter reference, but the agent must know when to follow
it. Separate material only when the split makes that decision clearer.

Human effort matters too. Adding more skills and pages gives the user more
choices to remember. A shorter entrypoint is not an improvement if it makes
the workflow harder to find or hides a necessary rule.

## Put information where it is needed

Instructions contain steps and reference material. Steps say what to do in
order; reference material supplies definitions and rules consulted along the
way. Keep their reading order visible.

1. Keep common steps and essential constraints in the entrypoint.
2. Keep short shared reference close to the step or concept that needs it.
3. Move substantial branch-specific reference to another file with a precise
   condition for reading it.

Keep a concept's definition, constraints, and caveats together. Scattering one
idea across a document makes the reader reconstruct it. Repeating the whole
idea in multiple places makes future updates drift. Choose one owner and link
to it from the other places.

Preserve hard safety and permission rules at their required visibility. Do not
hide them behind an optional reference to make the entrypoint shorter.

## Give each step an observable finish

A completion criterion tells the agent when the work is actually done. It must
be checkable and cover the required result. "Understand the code" is weaker
than "identify each caller and the error behavior it relies on."

Make the finish precise before adding more procedure. If later steps still
cause a demonstrated rush past an irreducibly fuzzy step, a genuine handoff
can isolate the work. Merely moving later steps lower in the same prompt does
not remove them from context. Do not add a handoff without that need.

Split a document by branch or sequence only when the split earns its extra
files and references. Check both the shortened entrypoint and each path through
the supporting material.

## Use familiar concepts consistently

A familiar, well-defined term can replace repeated explanations and help the
agent connect a request to the right source. Use the project's existing words.
Do not invent shorthand that the reader must learn just to save a few tokens.
Define any new term once and use it consistently.

Prefer a positive description of the desired behavior. Keep explicit
prohibitions when they express a real safety or scope boundary; pair them with
the allowed action where that clarifies the instruction. A pruning pass must
not erase an essential prohibition because it looks repetitive.

## Remove content that adds no guidance

Keep each meaning in one authoritative place. Do not cache facts that are cheap
to obtain from a package manifest, config, directory, or command help. Preserve
the rationale or operational trap that those sources cannot explain.

Check whether each passage is still relevant. Remove stale branches and
instructions that make no difference to the task. An instruction being a no-op
is a claim about a particular model and environment; settle uncertain cases by
observing behavior, not by assuming every model already follows the rule.

If the whole sentence adds nothing, removing it can be better than polishing
its wording. Judge the result by preserved meaning and reliable completion,
not line count or a promised token saving.

## Verify the edit

Read the diff against the original obligations, owners, and user request.
Check moved references and the paths through conditional instructions. Run
the repository's applicable document checks. For a meaningful behavior change,
try a bounded representative request when permitted and report what it shows.
Separate structural checks from evidence that an agent follows the text.

## Source

Adapted from Matt Pocock's
[writing-for-agents](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643/skills/productivity/writing-for-agents).
MIT, see [LICENSE](LICENSE). Local changes keep review read-only, preserve
project owners and permission rules, make invocation explicit, and qualify
harness-dependent mechanics instead of treating them as universal facts.
