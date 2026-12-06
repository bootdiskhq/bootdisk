# ADR-0011: Record recoverable publication inputs separately from deployment

- Status: Proposed
- Date: 2026-12-06
- Scope: cross-repository release and source-observation provenance

## Context

The December workshop recovery was published from verified local observations,
but some reader changes and preparation scripts had not reached GitHub. Source
code main, a public deployment and an operator's local snapshot therefore did
not describe the same state. The GitHub-source-of-truth rule needs an explicit
operational check, not a claim that generated media must all be committed.

## Proposed decision

For each release, record component commit IDs, input manifest hashes, the prior
publication baseline, the exact build/verification commands, output hashes,
known exclusions and deployment verification. Keep code/tests and non-secret
release documentation in Git. Keep media, generated artifacts and private
configuration in their designated storage, referenced by identity.

A supplemental source observation must preserve original bytes and original
manifest identity, validate its binding, and use new evidence pointers for newly
supplied wording. It must not replace a value while retaining a pointer to an
unrelated original field. Presentation-only newline normalization must be named
and leave original bytes available.

Publication is not merge approval. A recovery deployed from a local branch must
be explicitly marked as such, preserved promptly in review branches and listed
as integration debt. The next release must carry forward the actual deployed
data baseline rather than silently rebuilding an earlier one.

## Consequences and unresolved details

This would make recovery and review auditable without checking large ISO files,
secret configuration or workstation paths into Git. Existing accepted boundaries
in ADR-0006/0007/0008 remain unchanged.

Before accepting this ADR, define the machine-readable release-ledger schema,
Catalog validation of supplemental descriptions, migration/identity rules for
supplemental manifests, reproducible fixture tests, and the deployment gate.
The one-off December script is evidence of the gap, not the final implementation.
