# Codebase design

Design deep modules: useful behavior behind a small interface, located where
callers and tests can use it without knowing its internals. Use this reference
to assess a candidate, not as permission to change code.

## Vocabulary

Keep the project's domain terms. These architecture terms explain a structure;
they do not forbid existing words such as service, API, or boundary.

- **Module:** a function, class, package, or other unit with an interface and
  implementation.
- **Interface:** everything callers must know, including types, invariants,
  ordering, errors, configuration, and relevant performance characteristics.
- **Implementation:** behavior hidden behind that interface.
- **Depth:** useful behavior available per amount of interface callers learn.
  A shallow module exposes nearly as much complexity as it implements.
- **Seam:** a place where behavior can vary without changing its callers.
- **Adapter:** a concrete implementation at such a seam.
- **Leverage:** capability callers gain from learning one interface.
- **Locality:** knowledge, changes, bugs, and verification concentrate in one
  place rather than spreading across callers.

Depth is a property of the interface. A large implementation can contain small
internal parts without exposing those parts to callers. Internal seams used by
tests are different from the external interface.

## The deletion test

Imagine removing a module and updating its callers. If complexity disappears,
it may be an unnecessary forwarding step. If hidden complexity reappears
across callers, the abstraction is earning its place. Check all affected
callers before recommending removal. This is a thought experiment, not a
source edit during a survey.

Do not grade depth by implementation lines divided by interface lines. That
rewards padding. Judge how much useful knowledge the interface keeps out of
callers. A short policy function shared by two callers can be valuable.

## Interface and testing

Callers and behavior tests should exercise the same interface. If the bugs hide
in how extracted helpers are called, isolated helper tests are not sufficient.

Prefer inputs that make dependencies explicit, outputs that can be observed,
and a small set of coherent entry points. Keep pure calculations separate from
effects where that helps the actual task. A refactor must still preserve the
existing effects and their ordering.

Do not add an abstraction solely because a second implementation might exist
later. A real production dependency and a justified test stand-in can warrant
two adapters. A speculative adapter adds indirection without demonstrated use.

Ask whether the interface can have fewer entry points, simpler parameters, or
less hidden caller knowledge. Do not combine unrelated responsibilities just
to make the interface look smaller.

## Further work

Read [DEEPENING.md](DEEPENING.md) to classify dependencies and plan behavior
verification. For a later authorized interface-design task, the existing
[architect](../../architect/SKILL.md) can compare designs using its arena route.
It can proceed to implementation, so it is not part of a read-only scan.

Adapted from Matt Pocock's `skills/engineering/codebase-design/SKILL.md`, commit
`fe3b143d813e0d9f0b22531e4e4c5f239745d643`. Local changes preserve project
terminology and use existing design tooling for an authorized follow-up.
See [LICENSE](../LICENSE).
