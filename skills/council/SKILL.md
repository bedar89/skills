---
name: council
description: Trigger this if the user says 'council'.
---

# Council

Before an audit, address outstanding PR comments, fix known issues, and run
relevant checks. Give council the updated implementation; do not defer known
fixes until reviews return. If the user wants to discard the implementation
and explore new ideas, skip fixes to code being replaced.

Bring in three independent Codex delegates through the subscription. In a Codex
chat, inherit the selected model and reasoning level. Give them different review
angles, such as behavior, maintainability, and failure handling, with the same
whole-task brief. This provides independent reviews from one modelmaker.

Use Claude Opus through OpenRouter only when the user explicitly requests it;
resolve its model ID and effort options from the current runtime catalog. Do not
use Gemini. In T3 Code, follow the runtime's native/delegate routing rules. A
subscription outage or limit does not authorize paid fallback. Report the
unavailable route and preserve completed work.

Give each delegate the request and relevant context. For review or feedback,
keep their work read-only. Share the relevant diff, acceptance criteria, and
evidence paths; do not make every reviewer repeat the coordinator's entire
investigation. For a proposed improvement, have one reviewer compare it with
the current result and identify which causes it addresses and which remain.
Summarize useful findings, disagreements and recommended next steps.
If a simple check could change the recommendation, lead the next steps with
the cheapest such check and explain what to do for each outcome.

Do not wait idle. When a result arrives, check its findings against the code
at once and decide what to fix while the other delegates run. Do not edit
files while a delegate still reviews the same checkout. If the user's
instructions mark a delegate as non-blocking, do not wait for it; treat a
late result as feedback and do not record its score.

For a code review, ask each delegate for a score out of 10.
Ask delegates to name the workflows each score covers. For UI reviews, score
visual quality, icon recognition without tooltips, and usability separately
using actual renders at the user's working size and interaction tests.
Treat each user-specified minimum as a completion condition. Tackle the weakest
failing criterion first and retest until all required scores pass or a concrete
blocker prevents progress. Never average away a failure or treat missing
evidence as a pass.
Count each full review pass as one round.
A fresh review after fixes starts a new round.

If the work ends in a pull request, put the results in the PR description.
Put this section before the model and harness line at the end:

```markdown
## Council review

Rounds: 2

| Delegate | Criterion | Workflows | Evidence round | Score | Remaining gap |
| --- | --- | --- | --- | --- | --- |
| Codex A | Usability | Move and rotate | 1 | 7/10 | Superseded after rotation changed |
| Codex A | Usability | Rotate | 2 | 9/10 | Move still needs a separate score |
| Codex B | Icon recognition | Select | 1 | 10/10 | None, unchanged |
| Codex C | Visual quality | Rotate | 2 | 9/10 | Label clips during drag |
```

If a delegate gives no score, write `no score`. Do not invent one.
Show the criterion, workflows and evidence round for each score. Carry a score
forward only if every workflow it covers is unaffected. Flag remaining gaps
beside the scores so a focused retest cannot imply whole-task approval.
If the PR is open, edit the description. Do not post a comment for this.
If there is no PR, put the same results in the final reply only.

Fix accepted findings, then request a review of those findings and the changed
code. Reopen other areas only when the change affects them. A completed review
does not need another full pass just to repeat its score. If a round repeats
without new evidence or a reviewer cannot deliver, report the unresolved issue
and re-scope it before spending another round.

Do not let repeated reviews result in scope creep. It is your job to fight to
keep scope limited.
