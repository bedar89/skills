---
name: arena
description: "Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. Use for /arena, 'arena this', 'throw it in the arena', or when one attempt at a non-trivial artifact would lock in the wrong shape."
---

# Arena

Open a todolist with one entry per phase (Frame, Fan out, Cross-judge, Pick, Graft, Verify) before launching anything.

## Phase A: Frame

Every candidate gets the same prompt, so the prompt is the contract.

1. State the artifact each candidate is producing.
2. Derive the rubric, 3-6 concrete gradeable criteria for what success looks like on *this* task. It is the picker's tool in Phase D. Candidates only see the task. When simplicity matters, judge the steps required for setup and everyday use. For physical designs, walk through the full sequence with existing restraints, available hands and supporting surfaces.
3. Use two independent Codex runners through the subscription by default. In a Codex chat, inherit the selected model and reasoning level. Give the runners genuinely different whole-shape alternatives to explore. Use Claude Opus through OpenRouter only when the user explicitly requests it; resolve IDs and effort options from the current catalog. Do not use Gemini or a paid fallback for subscription limits. Honor a requested candidate count within these model constraints. State the actual modelmakers; several Codex runners are not a multi-model panel.
4. Give each candidate its own output location (a git worktree where possible, otherwise `/tmp/arena-<slug>/candidate-<n>/`), per the **separate-before-serializing-shared-state** principle skill. For design-only work, use separate scratch directories outside the project and read its source in place. Do not create worktrees, branches, refs, or project Git metadata in that mode.

## Phase B: Fan out

Spawn all N subagents with the runtime's supported tool. Give each the task,
the shared grounding, its own output path, a concrete completion condition, and
instructions to produce the artifact with a short rationale. Scope the artifact
so a runner can deliver it before another research or compaction cycle. Persist
a usable draft before optional exploration. Reuse unchanged grounding; repeated
full reads or an output-limit termination require a smaller task before retry.

If a candidate produces no output, proceed with N-1 and note the dropout.

## Phase C: Cross-judge

After all Phase B candidates complete, use one fresh read-only Codex judge
through the subscription. The judge did not author a candidate. This is agent
independence, not modelmaker diversity. Use Opus only if that paid review was
explicitly requested. The judge sees the rubric and completed candidates by
path label and scores each criterion. It recommends a base with rationale or
rejects all candidates if none meets the essential requirements. It runs in
parallel with your reading in Phase D. Do not start another design exploration
inside the judging task. If the judge cannot run, report the missing verdict.

## Phase D: Pick a base

Read every candidate end to end before picking. Score each against the rubric criterion by criterion, not on holistic feel, and compare with the cross-judge when Phase C ran one. Read both rationales before deciding. If no candidate meets the essential requirements, skip grafting and report which requirements each candidate missed.

Pick the base a future maintainer can extend most easily without breaking invariants. When two feel tied, prefer the cleaner boundary or smaller API, per the Laziness Protocol.

## Phase E: Graft

Walk each losing candidate once more for what is worth porting into the base, usually one or two things per candidate, not most of it. Fold each graft in by hand, per the **redesign-from-first-principles** principle skill, so the result stays coherent under one mental model. Don't paste mechanically.

If the candidates converge on a viable shape, note the agreement and proceed to verification without grafting. If they wildly diverge, Phase A was under-specified. Reframe and re-run rather than averaging the divergence.

## Phase F: Verify

If a graft changes behavior or operation, repeat the affected steps and rescore the affected criteria against the original rubric. Verify the synthesized artifact like any other output, per the **prove-it-works** principle skill. If verification finds a problem the arena missed, either Phase A was wrong (re-frame and re-run) or a candidate caught it and you missed the graft (go back to Phase E). Don't paper over it.

## Outputs

When a candidate qualifies, return one synthesized artifact with a short synthesis note alongside naming the base and why, the cross-judge's verdict or that Phase C skipped the judge, each graft with its source candidate, what was rejected and why, any convergence or dropouts, and the verification result.
