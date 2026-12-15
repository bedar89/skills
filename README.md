# Bedar's skills

The skills I use to build software, review changes, understand code, and maintain
my own systems. This personal collection contains my own skills and selected
upstream skills. The [sources](#sources) below credit their authors. Skills are
adapted for my workflow, including Forgejo support and model choices.

Each skill has its own folder with instructions and any scripts, references, or
assets it needs. The catalog links open the skill instructions.

Forgejo is the main repository for this collection. The
[public GitHub mirror](https://github.com/bedar89/skills) lets you read the skills
without logging in.

[Use a skill](#use-a-skill) · [Browse the collection](#browse-the-collection) ·
[Install](#install) · [Make changes](#make-changes)

## Use a skill

In Codex, name the skill with `$` and describe the result you want:

```text
$teach Explain how authentication works in this project and why it was built this way.

$better-layout Review this settings screen. Make the grouping and reading order clearer.

$council Review this proposal. Report the findings without changing any files.
```

### Reproduce and fix a bug

The paths in these examples stand for files in your own project.

```text
$poteto-mode src/double.js returns undefined for zero. Reproduce the failure, fix it, and show the same call working afterward. Keep the change local.
```

The [bug-fix route](skills/poteto-mode/playbooks/bug-fix.md) captures the failure, finds its cause, makes the change, and
checks the result. It ends with the change and evidence. Commits and a PR need
a delivery request.

### Investigate architecture before changing it

```text
$improve-codebase-architecture Small account changes touch too many files. Find useful improvements. Do not edit the source.
```

The [architecture scan](skills/improve-codebase-architecture/SKILL.md) returns
supported candidates and a visual report. Choosing a candidate does not start
implementation. For design work before a later implementation owner takes over,
[architect](skills/architect/SKILL.md) can return a design-only package.

### Simplify working code

```text
$code-simplification Simplify src/format-name.js while preserving its outputs, errors, side effects, and ordering. Do not commit.
```

[Code simplification](skills/code-simplification/SKILL.md) reads the callers,
makes the bounded refactor, and compares behavior before and after. Use
[deslop](skills/deslop/SKILL.md) for cleanup of unnecessary additions in the
current branch diff instead.

### Take a change to a PR without merging

```text
$full-stop Finish this change, prove it, open the PR, and address the required checks and review. Leave it ready for me to merge.
```

[Full-stop](skills/full-stop/SKILL.md) includes the commit, push, PR, and review
work for the task. It leaves the PR unmerged and prevents automatic merging.
Use [full-send](skills/full-send/SKILL.md) only when you also want the agent to
merge after its gates pass.

For agent instructions, use
[writing-for-agents](skills/writing-for-agents/SKILL.md):

```text
$writing-for-agents Make this AGENTS.md clearer and remove duplication. Preserve every obligation and permission boundary.
```

The architecture scan, code simplification, and writing-for-agents are explicitly
invoked. Choose the task you need; these examples are independent routes.

If the problem is unclear and the separate `improve:improve` plugin is available,
use it for a broad assessment, starting with your concrete difficulty. It is an
advisor, not the implementation step. For measured performance work, use the
existing `benchmark-checklist`. No additional workflow is required.

Council uses independent Codex subscription reviewers by default. Arena and
architect use two Codex candidates and one fresh judge. These are independent
agents from one modelmaker. Paid Claude Opus through OpenRouter requires an
explicit request. Gemini and automatic paid fallback are disabled.

Choose a skill for the task at hand. Some skills call others: `teach` uses `how`
and `why`, while `full-send` uses `sol-loop`, `file-pr`, and `babysit-pr`.

Project instructions and the scope of the request still apply. For delivery,
`full-stop` ends with a PR ready for review; `full-send` continues through merge.

## Browse the collection

### Plan and build

| Skill | What it does |
| --- | --- |
| [define-goal](skills/define-goal/SKILL.md) | Turn an idea into a concrete goal with measurable success criteria. |
| [in-your-own-words](skills/in-your-own-words/SKILL.md) | Check that the agent understands the goal before work starts. |
| [architect](skills/architect/SKILL.md) | Work out types, interfaces, and module boundaries before implementation. |
| [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) | Survey existing architecture from a concrete pain point and compare proposals without editing source. |
| [arena](skills/arena/SKILL.md) | Compare parallel attempts and combine the strongest parts. |
| [swarm](skills/swarm/SKILL.md) | Split independent work across agents and return one report. |
| [figure-it-out](skills/figure-it-out/SKILL.md) | Develop a verifiable approach for a large or unfamiliar task. |
| [poteto-mode](skills/poteto-mode/SKILL.md) | Apply detailed engineering playbooks for investigation, implementation, and delivery. |

### Design interfaces

| Skill | What it does |
| --- | --- |
| [design-craft](skills/design-craft/SKILL.md) | Carry an interface from design choices through implementation and visual checks. |
| [extract-taste](skills/extract-taste/SKILL.md) | Measure a visual reference and test its style on new content in a local HTML canvas. |
| [refine-taste](skills/refine-taste/SKILL.md) | Turn feedback into a new canvas version and keep earlier versions and decisions. |
| [better-layout](skills/better-layout/SKILL.md) | Improve grouping, alignment, reading order, and responsive structure. |
| [better-ui](skills/better-ui/SKILL.md) | Refine surfaces, icons, shadows, and motion. |
| [show-me](skills/show-me/SKILL.md) | Explain a topic through diagrams, code sketches, or focused HTML artifacts. |

For a consistency review, ask `$design-craft Compare all pages of this app.`
Multi-screen work includes a [local screen overview](skills/design-craft/references/screen-overview.md)
by default. Layout and UI reviews share it. No external design service or
reference is required.

Use these canvases when a reference needs closer study. For example, ask
`$extract-taste Study this screenshot and try its typography on an empty state.`
Then try `$refine-taste Keep the type scale from v1 and make the rows more compact.`
Open the HTML locally and paste comments into chat. The viewer needs no server.
`design-craft` handles the screen alternatives and selection.

### Check code and behavior

| Skill | What it does |
| --- | --- |
| [tdd](skills/tdd/SKILL.md) | Use a failing test to guide a change when requested or when a cheap regression test fits. |
| [typescript-best-practices](skills/typescript-best-practices/SKILL.md) | Apply TypeScript rules when reading or changing TypeScript code. |
| [benchmark-checklist](skills/benchmark-checklist/SKILL.md) | Check what a benchmark measures before trusting its result. |
| [create-verification-skill](skills/create-verification-skill/SKILL.md) | Create a project skill that exercises the app through its real interface. |
| [maintain-verification-skill](skills/maintain-verification-skill/SKILL.md) | Compare a project's verification skill with the source and running app. |
| [constraint-driven-development](skills/constraint-driven-development/SKILL.md) | Define quality requirements and the checks that enforce them. |
| [source-driven-development](skills/source-driven-development/SKILL.md) | Verify version-dependent choices against official docs and the installed runtime. |
| [observability-and-instrumentation](skills/observability-and-instrumentation/SKILL.md) | Add the logs, metrics, or traces needed to understand runtime behavior. |

### Review and learn

| Skill | What it does |
| --- | --- |
| [council](skills/council/SKILL.md) | Gather independent reviews and work through the findings. |
| [sol-loop](skills/sol-loop/SKILL.md) | Repeat review with one reviewer until the findings are resolved. |
| [interrogate](skills/interrogate/SKILL.md) | Challenge a change or design and prove the findings through execution. |
| [deslop](skills/deslop/SKILL.md) | Remove unnecessary additions and style drift from the branch diff. |
| [code-simplification](skills/code-simplification/SKILL.md) | Simplify a chosen working module or diff while preserving observable behavior. |
| [no-comments](skills/no-comments/SKILL.md) | Review comments and look for constraints that belong in code. |
| [correct](skills/correct/SKILL.md) | Prevent a recurring mistake through structure, types, lint, or tests. |
| [reflect](skills/reflect/SKILL.md) | Review a session for lessons that belong in existing skills. |

### Work with pull requests

| Skill | What it does |
| --- | --- |
| [file-pr](skills/file-pr/SKILL.md) | Open a concise PR that explains the problem, change, and proof. |
| [babysit-pr](skills/babysit-pr/SKILL.md) | Follow a PR through CI and review, and address actionable failures. |
| [full-stop](skills/full-stop/SKILL.md) | Finish the work and leave a PR ready for a human to merge. |
| [full-send](skills/full-send/SKILL.md) | Finish, verify, review, publish, monitor, and merge the change. |
| [modernize](skills/modernize/SKILL.md) | Bring an old PR up to date and reassess whether it still belongs. |
| [takeover](skills/takeover/SKILL.md) | Continue an existing PR, branch, or agent thread. |
| [leaving-pr-comments](skills/leaving-pr-comments/SKILL.md) | Format comments posted on Forgejo or GitHub. |

### Explain, write, and hand over

| Skill | What it does |
| --- | --- |
| [how](skills/how/SKILL.md) | Trace how a subsystem works and where responsibilities belong. |
| [why](skills/why/SKILL.md) | Find the history and evidence behind a design decision. |
| [teach](skills/teach/SKILL.md) | Combine how something works with why it was built that way. |
| [bro](skills/bro/SKILL.md) | Restate the last explanation in plain language. |
| [technical-writing](skills/technical-writing/SKILL.md) | Write and review technical documentation. |
| [writing-for-agents](skills/writing-for-agents/SKILL.md) | Improve selected agent instructions, references, and completion criteria without weakening their rules. |
| [unslop](skills/unslop/SKILL.md) | Cut filler, inflated language, and common agent-writing habits. |
| [recall](skills/recall/SKILL.md) | Reconstruct recent work from history and the current state. |
| [handoff-small](skills/handoff-small/SKILL.md) | Save a brief session handoff in a temporary file. |
| [show-me-your-work](skills/show-me-your-work/SKILL.md) | Keep a reviewable record of decisions during long tasks. |

### Personal tools

| Skill | What it does |
| --- | --- |
| [storage-audit](skills/storage-audit/SKILL.md) | Investigate disk usage and prepare evidence-backed cleanup choices. |
| [inbox-triage](skills/inbox-triage/SKILL.md) | Reduce email clutter, keep open tasks visible, and tune filters across mailboxes. |
| [watch-youtube](skills/watch-youtube/SKILL.md) | Discuss a YouTube video using its images, speech, and timestamps. |
| [i-have-adhd](skills/i-have-adhd/SKILL.md) | Adapt replies with clear next actions, numbered steps, and fewer tangents. |

### 3D models and printing

| Skill | What it does |
| --- | --- |
| [3d-file-toolkit](skills/3d-file-toolkit/SKILL.md) | Inspect mesh files and produce exact interactive previews or PNG thumbnails. |
| [solidcraft-modeling](skills/solidcraft-modeling/SKILL.md) | Build parametric parts through SolidCraft MCP or CLI. |
| [solidcraft-editing](skills/solidcraft-editing/SKILL.md) | Modify an existing SolidCraft design through parameters and features. |
| [solidcraft-checking](skills/solidcraft-checking/SKILL.md) | Check SolidCraft geometry, parameter ranges and reference designs. |
| [prusa-mk4-mmu3-print](skills/prusa-mk4-mmu3-print/SKILL.md) | Prepare Prusa MK4/MMU3 prints and inspect actual G-code thumbnails and filament evidence. |

The mesh toolkit requires Python and NumPy. The Prusa preflight helper also
requires Pillow with QOI support. Install SolidCraft separately for its CAD
commands, and PrusaSlicer for slicing. These skills do not install applications
or authorize queue changes. Keep private model files and printer credentials
outside the collection.

### Engineering principles

These focused skills cover recurring decisions. Other skills can load them when
needed, so they remain separate files in the collection.

<details>
<summary>Browse the 24 principles</summary>

| Principle | Apply it when |
| --- | --- |
| [attack-the-premise](skills/principle-attack-the-premise/SKILL.md) | Repeated fixes fail because they share an untested assumption. |
| [boundary-discipline](skills/principle-boundary-discipline/SKILL.md) | Deciding where validation and error handling belong. |
| [build-the-lever](skills/principle-build-the-lever/SKILL.md) | A script or tool can carry out or prove nontrivial work. |
| [encode-lessons-in-structure](skills/principle-encode-lessons-in-structure/SKILL.md) | The same correction keeps returning. |
| [exhaust-the-design-space](skills/principle-exhaust-the-design-space/SKILL.md) | A new interaction or architecture needs competing prototypes. |
| [experience-first](skills/principle-experience-first/SKILL.md) | Weighing user experience against scope and implementation convenience. |
| [explain-the-number](skills/principle-explain-the-number/SKILL.md) | Measuring something or acting on a measurement. |
| [fix-root-causes](skills/principle-fix-root-causes/SKILL.md) | Tracing a symptom back to the first incorrect state. |
| [foundational-thinking](skills/principle-foundational-thinking/SKILL.md) | Choosing core data structures before writing logic. |
| [guard-the-context-window](skills/principle-guard-the-context-window/SKILL.md) | Large outputs and repeated reads consume the working context. |
| [laziness-protocol](skills/principle-laziness-protocol/SKILL.md) | A refactor risks adding unnecessary abstractions or layers. |
| [make-operations-idempotent](skills/principle-make-operations-idempotent/SKILL.md) | An operation must tolerate retries, crashes, or partial completion. |
| [migrate-callers-then-delete-legacy-apis](skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | Replacing an internal API that still has callers. |
| [minimize-reader-load](skills/principle-minimize-reader-load/SKILL.md) | Code requires too many layers or hidden assumptions to follow. |
| [model-the-domain](skills/principle-model-the-domain/SKILL.md) | Stateful logic or repeated branches suggest a missing domain model. |
| [never-block-on-the-human](skills/principle-never-block-on-the-human/SKILL.md) | Considering a permission question for authorized, reversible work. |
| [outcome-oriented-execution](skills/principle-outcome-oriented-execution/SKILL.md) | A migration needs to converge on its target architecture. |
| [prove-it-works](skills/principle-prove-it-works/SKILL.md) | Checking the real result before declaring a task complete. |
| [redesign-from-first-principles](skills/principle-redesign-from-first-principles/SKILL.md) | Integrating a new requirement into an existing design. |
| [separate-before-serializing-shared-state](skills/principle-separate-before-serializing-shared-state/SKILL.md) | Concurrent workers might write to the same state. |
| [sequence-verifiable-units](skills/principle-sequence-verifiable-units/SKILL.md) | Breaking a large change into units with observable results. |
| [subtract-before-you-add](skills/principle-subtract-before-you-add/SKILL.md) | Removing dead code and redundant checks before adding a replacement. |
| [test-behavior-not-implementation](skills/principle-test-behavior-not-implementation/SKILL.md) | Writing or reviewing a test. |
| [type-system-discipline](skills/principle-type-system-discipline/SKILL.md) | Designing types or function signatures in a statically typed language. |

</details>

## Install

To read or copy instructions, browse the skill folders. No installation is needed.

For Codex, clone this repository and place the selected folders from `skills/`
in `~/.agents/skills/`. You can copy the folders or create directory symlinks to
this clone. Keep each complete folder, including any scripts, references, and
assets. Retain the applicable author and license notices from [NOTICE.md](NOTICE.md)
and any license supplied with the skill. Preserve existing skills with the same
name instead of overwriting them.
See the [Codex skills documentation](https://learn.chatgpt.com/docs/build-skills.md)
for discovery locations and installation through the built-in skill installer.

Some skills call others. For example, `teach` needs `how`, `why`, and `unslop`.
`full-send` uses `sol-loop`, `file-pr`, `babysit-pr`, and, when posting review
replies, `leaving-pr-comments`. Install the dependencies named in each invoked
skill too. Installing the complete collection keeps those bundled dependencies
available. Model choices are
written in the relevant skills and do not change the client's model settings.

This collection has no custom installer. Placing the skill folders does not
change global repository instructions or client settings. Configure those separately.
Copying skills creates independent copies; directory links read updates from
this clone. If an update does not appear in Codex, restart it.

Some skills need tools such as Python, Bun, FFmpeg, yt-dlp, `tea` for Forgejo,
or `gh` for GitHub. Their instructions list the requirements. Both Python PR
watchers use Unix file locks and need Linux, macOS, or WSL. They do not run under native Windows Python. The GitHub PR helper
stops when required checks are bound to a specific app. Use the host's full
check tools for that policy.

## Make changes

If you have access to the main Forgejo repository, make changes and open pull
requests there. Use the GitHub mirror for reading. Keep mirror credentials
outside Git.

Edit skills in [skills/](skills/) directly. Keep changes within the requested
scope and retain the original author and license notices for external material.
Keep supporting files beside the instructions they belong to:

```text
skills/<name>/
  SKILL.md       Instructions and when to use the skill
  references/    Supporting material, if needed
  scripts/       Executable helpers, if needed
  assets/        Templates and other files, if needed
```

For a new skill, create a folder with matching frontmatter:

```yaml
---
name: my-skill
description: What the skill does and when to use it.
---
```

Add it to the catalog above. Before renaming or removing a skill,
check which other skills call it and remove its old installation link.
For example, `technical-writing` uses `unslop`, and `full-stop` uses `full-send`.
Keep referenced files together and run a helper's own checks when its behavior changes.

Repository instructions are in [AGENTS.md](AGENTS.md). Original author and license
notices are preserved in [NOTICE.md](NOTICE.md).

There is no automatic upstream update process.

## Checks

The [validation workflow](.forgejo/workflows/validate.yml) checks skill names and
descriptions using a YAML parser and verifies inline and reference-style local
file links outside code examples. It runs the
Python helper scenarios and the Bun watcher and plan tests, plus a strict
TypeScript check. It runs on pull requests and pushes to `main`.

The [credential scan](.forgejo/workflows/secrets.yml) uses Gitleaks to check new
pull-request commits for recognizable tokens and keys. It runs locally on the
CI runner, requires no Gitleaks account or API key, and redacts findings in logs.
It does not identify every kind of personal information.

To test reference capture locally, run `node --test skills/extract-taste/measure.test.mjs`
with Node 18+ and Chromium. Set `CHROME_PATH` for a custom browser location.
The test uses a local page. FFmpeg is optional for video references.

Reading QOI previews in the preflight helper needs Pillow 9.5+. For the mesh
and thumbnail tests, install NumPy, Pillow 11.3+ (QOI saving) and pytest, then run:

```text
python -m pytest skills/3d-file-toolkit/tests -q
python skills/prusa-mk4-mmu3-print/scripts/test_preflight.py
```

The mesh suite omits five optional 3DBenchy cases when that fixture is absent.
SolidCraft checking also includes live CLI tests; see its skill for the optional
STEP comparison dependencies. The recorded Windows 0.56 checks do not require
or modify a user's open design.

These checks do not prove that an agent follows a skill correctly. They do not
execute paid model calls, live media downloads, or the Windows PowerShell tests.
External URLs and links to page sections are not checked automatically. Verify
the affected behavior separately when changing those parts.

## License

Bedar's original code, skills, documentation, and contributions use the
[MIT license](LICENSE). External material retains its original license.
[NOTICE.md](NOTICE.md) preserves author and license notices. The Apache 2.0
license for `define-goal` remains [beside that skill](skills/define-goal/LICENSE.txt).

## Sources

This collection includes skills based on work by:

- [Lauren Tan, pstack](https://github.com/backnotprop/pstack).
- [Theo Browne, tstack](https://github.com/t3dotgg/tstack).
- [OpenAI, skills](https://github.com/openai/skills).
- [Ayoub Ghriss, i-have-adhd](https://github.com/ayghri/i-have-adhd).
- [HumanLayer, skills](https://github.com/humanlayer/skills).
- [Addy Osmani, agent-skills](https://github.com/addyosmani/agent-skills).
- [Matt Pocock, skills](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643).
- [Julien Thibeaut, skills](https://github.com/ibelick/skills/tree/9cbc21ecaadc099e4ba6478b051b615cbe9d066a) and [Neueface, annotate](https://github.com/Neueface/annotate/tree/0cdff15).
- [Jakub Krehel, skills](https://github.com/jakubkrehel/skills).
- [Enrico / KB Rides, 3d-file-toolkit](https://github.com/Kikobuf/3d-file-toolkit/tree/5b23a55d39241a003e5fc4064243c3ad6d30a8c7).
- [SolidCraft contributors, SolidCraft skills](https://github.com/tangency-labs/solidcraft/tree/ab809e22d376cf49f4bfc7e88c0273657f4c1455/skills).
- [Cursor, cursor-team-kit](https://github.com/cursor/plugins/tree/main/cursor-team-kit).

Local adaptations include Forgejo support, model choices written per skill,
and removal of a separate observability checklist. This is a personal
collection, maintained independently of those upstream projects.
