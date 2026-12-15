# Synthetic station architecture

The system of interest is `Fixture::context::station` in [System.sysml](model/System.sysml).
Its reusable types belong to [Concepts.sysml](model/Concepts.sysml). Native documentation owns the
intent; this entry provides a reading route for the bounded qualification.

The station owns two independent consumers, a primary resource, a spare and an adapter. Both inputs
reference the same primary occurrence. Its provider reaches the adapter, whose upstream reference
reaches a context-owned external resource. External ownership stays outside the station boundary.
Reciprocal peer references supply a static cycle for traversal checks; they do not model execution.

Follow the [qualification guide](../README.md) for positive, refusal, corrected, layout and variant
checks. No generated diagram or modeling server is required for this native fixture.
