# CounterSpec — Specification Review

The shared domain language for examining specifications against intended system behavior, evidence, and explicit human decisions.

## Language

**Specification**:
A coherent collection of explicit statements about an intended system, its expected behavior, constraints, and assumptions. It may be expressed across multiple artifacts and may contain unresolved questions or defects.
_Avoid_: Specification document, spec file (when referring to the whole specification)

**Specification Snapshot**:
An immutable representation of the **Specification** at a particular version. Review observations refer to the snapshot against which they were discovered.
_Avoid_: Current spec (when referring to a reviewed version)

**Review Scope**:
The explicitly bounded portion of a **Specification Snapshot** being examined, together with relevant surrounding context. Review coverage is limited to this scope.
_Avoid_: Whole-spec review (when only a subset is examined)

**Source Statement**:
An original statement in the material expressing a **Specification**, distinct from any meaning subsequently inferred from it.
_Avoid_: Extracted requirement (when the statement has not been interpreted or classified)

**Interpretation**:
A proposed meaning or inference derived from one or more **Source Statements**, distinct from what was explicitly stated. An interpretation does not become an accepted requirement merely because an agent proposes it.
_Avoid_: Requirement (when acceptance has not been established)
