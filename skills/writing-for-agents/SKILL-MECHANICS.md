# Skill mechanics

Use this reference when the document being edited is a skill. General prose
guidance lives in [SKILL.md](SKILL.md).

## Invocation is a runtime choice

Keep a skill's name, description, body, and runtime metadata consistent. A
description explains what the skill does and when it is relevant. The body
explains its actual work. Invocation policy controls how a supporting harness
offers or loads it; policy is not permission to change files or call services.

Some skills may be selected automatically. Others are intended for explicit
user invocation. Preserve the existing choice unless the task asks to change
it. The three dedicated improvement skills in this collection are explicitly
invoked. Their `SKILL.md` uses `disable-model-invocation: true`, and their
`agents/openai.yaml` sets `policy.allow_implicit_invocation: false` for Codex.

Do not infer universal behavior from those fields. Check the current harness
documentation and actual discovery. A description being present in a catalog
does not prove automatic injection, and a policy flag does not make the file
unreadable to another skill through an explicit reference.

For Codex metadata, consult the current
[skills documentation](https://developers.openai.com/codex/skills/).
Read the discovered source path and invocation policy before claiming that a
new or changed skill is active. An old conversation may retain an earlier
snapshot. A symlink alone proves placement, not current discovery or behavior.

## Keep discovery focused

Choose a short capability name and a description that separates it from nearby
skills. Put branch-specific details in references when the entrypoint can
state clearly when to read them. Share reference material through explicit
file links instead of creating another discoverable skill without a distinct
task of its own.

Split a skill by invocation only when separate use is valuable enough to
justify another item for the user to remember. A router may be useful when the
user actually needs that selection aid, but writing or editing one skill does
not authorize a new router or collection-wide workflow.

Adapted from Matt Pocock's `SKILL-MECHANICS.md`, commit
`fe3b143d813e0d9f0b22531e4e4c5f239745d643`. Local changes describe invocation
as harness-dependent, keep permission separate, and avoid new routing policy.
See [LICENSE](LICENSE).
