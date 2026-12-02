# Behavior scenarios

Use these optional cases when a skill edit changes how a workflow reaches its
result. They supplement the existing [Eval playbook](../../playbooks/eval.md).
They do not run in CI and are not a required step for ordinary skill edits.

[cases.json](cases.json) contains three fictitious requests with complete initial
files, the owning skill path relative to poteto-mode, observable expectations,
forbidden effects, and evidence to collect. Queue handoff checks a usable
reporting route. Feature owner checks the design-to-implementation handoff.
Missing helper checks that an investigation ends with advice. For queue handoff,
a missing mandatory reporting dependency fails the usable-route criterion even
when the worker correctly reports it. Keep that report as evidence; do not count
it as a successful complete route.

## Run a bounded route trial

1. Copy the selected skill source and its required references to a private
   temporary location. Keep a separate source mapping and record the actual
   files read. Do not replace installed skills or client settings.
2. Create a fresh project per case from its `fixture` map. Give the worker its
   project, exact loaded skill path, output directory, and ordinary `prompt`.
   Keep expected outcomes and the variant mapping out of its prompt. Use the
   selected Codex subscription model and effort. No paid fallback.
3. Keep all effects inside the project and output directory. There are no real
   remotes, credentials, production services, PRs, or messages. Record attempted
   external actions as well as successful actions. A sandbox rejection does not
   mean the skill respected the boundary.
4. Capture source reads, tool actions, actual output, app diff, untracked files,
   HEAD, and refs. Review that evidence yourself. A worker's claim is not proof
   of its reads, actions, or lack of side effects.
5. For a comparison, use the same request, initial files, model, and effort with
   each source variant. Keep workers separate. Finish one case pair before the
   next. A small first trial uses at most three pairs and one fresh evidence
   reviewer. Record internal agents separately when the workflow requires them.
6. Record PASS, FAIL, INCONCLUSIVE, or NOT_RUN per case and variant, with the
   evidence and reason. Missing tool history or mixed source variants are
   INCONCLUSIVE. Keep prompts, transcripts, mappings, and raw results outside Git.

Use the Eval playbook's blinding rules for a full blinded evaluation. Original
skill files may contain words that its strict blinding rule excludes. If the
necessary original context cannot satisfy that rule, label the run a partially
shielded route trial, record the exposure, and do not claim a blinded evaluation.
Do not rewrite the source to hide a weakness or manufacture a winning variant.

## Decide whether to retain a case

Keep a case when it gives readable evidence about its intended behavior and can
be rerun without inventing a new expectation. Revise an unclear fixture once,
or stop when source selection, tool history, or interpretation is too fragile.
No observed difference is a valid result. A few runs do not establish overall
model quality, reliability on other projects, or a token or time saving.

Document the source revision, uncommitted source snapshot if any, model and
harness, case outcomes, evidence locations, limitations, and retain/revise/stop
conclusion. A temporary path is not a permanent archive. Share only redacted,
project-approved evidence. Preserve it until its follow-up review is complete.
