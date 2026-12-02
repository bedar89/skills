---
name: code-simplification
description: Simplify an explicitly chosen working module or diff for clarity while preserving its outputs, errors, side effects, and ordering. Useful for existing complexity beyond branch-only cleanup.
disable-model-invocation: true
---

# Code simplification

Make working code easier to understand, change, and debug while preserving its
behavior. Fewer lines are not the goal. Ask whether a maintainer can follow the
result more easily than the original.

Use this for the named module, pasted code, or current diff. Broaden the scope
only when the user asks. For a review request, report opportunities without
editing. For a simplification request, make the bounded refactor. A skill name
does not authorize commits, PRs, deployments, or repairs to production.

## Understand before changing

Read `AGENTS.md`, the relevant project conventions, neighboring code, and the
affected callers. Check history when it explains a surprising constraint.
Establish:

- The responsibility and interface callers rely on.
- Inputs, outputs, errors, and edge cases that matter to those callers.
- Side effects, their order, and relevant performance constraints.
- Tests and the real interface used to observe that behavior.
- Why existing abstractions or guards exist.

If these are unclear, inspect further before simplifying. Leave already clear
code alone. Do not polish code scheduled for replacement or assume a shorter
implementation is fast enough on a measured critical path.

## Preserve the behavior contract

Keep return types, value shapes, error types, timing semantics, side effects,
and their order unchanged. Existing behavior tests must pass without weakened
assertions. A failure is evidence to diagnose, not a reason to rewrite the
expected result. Treat a discovered behavior bug as separate work unless the
user explicitly includes that fix.

For JavaScript, an async wrapper can turn a synchronous throw from its callee
into a promise rejection. Removing `async` or `await` needs evidence that the
caller-visible contract stays the same. Likewise, replacing an object with a
`Map` changes its type and access semantics. These are not automatic cleanup
rules.

## Find concrete opportunities

| Signal | Possible improvement |
| --- | --- |
| Deep nesting | Guard clauses or a named condition that preserves evaluation order |
| Long function with mixed responsibilities | Coherent internal steps with meaningful names |
| Nested conditional expressions | Explicit branches that are easier to read |
| Repeated business decision | One owner for that decision, after checking callers |
| Misleading name | A name that states actual content or effects |
| Unused or unreachable code | Removal after confirming it has no consumer |
| Wrapper without useful knowledge | Direct use of the existing implementation |
| Redundant cast or boilerplate | Use the project's normal inferred types and conventions |

Treat these as signals, not mechanical thresholds. A short wrapper may name a
useful concept or isolate important policy. Two similar code blocks may have
different responsibilities. Do not merge unrelated logic or remove guards
whose inputs legitimately need validation.

Keep comments that explain a verified external constraint or non-obvious
reason. Comments that merely repeat the code can be removed within the task.
Match project import style, names, error handling, and type annotation depth.

## Apply one coherent change at a time

Run the relevant existing behavior checks before the edit when available.
Make a small change, repeat the checks, and compare the result. If it fails,
repair or undo only your own change. Preserve unrelated work and avoid broad
resets or checkout commands.

Keep refactoring and behavior changes separately reviewable. Do not impose a
new PR for every small step. Commit or publish only when the task authorizes
it. Large repetitive changes may justify a codemod, but do not add tooling or
expand the assignment merely because the diff approaches a line-count rule.

For example, a boolean-returning branch can often be expressed directly:

```js
function isValid(input) {
  return input.length > 0 && input.length < 100;
}
```

The example assumes the same checks already happened in the same order. Check
the actual code rather than applying a generic replacement to different logic.

## Verify the result

- Run applicable tests, build, and lint checks. Preserve existing assertions.
- Exercise the affected interface where tests alone do not prove behavior.
- Compare the before and after results, errors, and effects.
- Read the whole diff for unrelated edits, lost constraints, and leftover code.
- Check that the result follows local conventions and is easier to trace.

Report the actual change and verification. Name a missing check or unresolved
behavioral uncertainty. Do not call a refactor proven just because it compiles.

## Source

Adapted from Addy Osmani's
[code-simplification](https://github.com/addyosmani/agent-skills/tree/e997ac5b9a74eab332d5e9793bb38a38c8cfdd74/skills/code-simplification).
Inspired upstream by Anthropic's
[code-simplifier](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-simplifier/agents/code-simplifier.md).
MIT, see [LICENSE](LICENSE). Local changes keep invocation explicit, preserve
review and publication boundaries, follow project conventions, and remove
the misleading async-wrapper and object-to-Map examples.
