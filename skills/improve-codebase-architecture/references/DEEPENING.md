# Deepening a group of modules

Use the vocabulary in [CODEBASE-DESIGN.md](CODEBASE-DESIGN.md). A survey
proposes the structure and verification; implementation needs its own task
scope. Classify dependencies before choosing where an interface belongs.

## Dependency categories

### In-process

Pure calculation or in-memory state has no external I/O dependency. Related
logic can often sit behind one interface and be tested directly. Check that
the proposed grouping still has one coherent responsibility.

### Local-substitutable

A dependency has a practical local stand-in, such as a test database or
in-memory filesystem. Test the behavior with that stand-in through the proposed
interface. Keep an internal test seam internal instead of exposing it to every
caller.

### Remote but owned

For services the project owns, a port can express the dependency while a
transport adapter performs HTTP, RPC, or queue work. A production adapter and
an in-memory test adapter can let business behavior stay in one place. Justify
both before introducing the extra structure.

### External service

For a third-party service, an injected dependency and test adapter can isolate
the project's own behavior. State which external behavior is simulated and what
still needs integration evidence. A mock does not prove the real service.

## Seam discipline

One adapter can indicate a speculative abstraction. Two justified adapters are
evidence of real variation. Decide from observed usage, not a requirement to
create more adapters. Distinguish the interface callers use from internal
seams used by the implementation's tests.

## Preserve behavior coverage

Test observable results through the useful interface. Existing tests may be
replaced only within an authorized refactor, after equivalent behavior coverage
exists. Preserve unique error, ordering, and edge-case assertions. Do not lower
a quality threshold or delete tests merely because a new interface exists.

Tests should survive internal changes that preserve behavior. If a test changes,
check whether it observes an implementation detail or a real caller contract
before replacing it. During a scan, report that distinction and edit nothing.

Adapted from Matt Pocock's `skills/engineering/codebase-design/DEEPENING.md`,
commit `fe3b143d813e0d9f0b22531e4e4c5f239745d643`. The local version bounds
test replacement by behavior coverage and the authorized task.
See [LICENSE](../LICENSE).
