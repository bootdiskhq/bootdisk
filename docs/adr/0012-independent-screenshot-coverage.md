# ADR-0012: Track screenshots independently through intake

## Status

Accepted — 10 December 2026

## Context

An icon was previously enough to end artwork discovery. Real program screenshots were present on later lesson pages but never entered the normal intake. Checking only that a post had an image did not detect this loss.

## Decision

The coordinator runs a separate screenshot stage after file/document projection, for both primary and supplemental workshop entries. Ingest observes source-bound lesson bitmaps independently of icons; Catalog verifies resource occurrences; Publish decodes derivatives. The coordinator joins these to the existing disposable projection without replacing descriptions, icons, documents, identities or curator decisions.

Every entry has a screenshot-coverage outcome. Selected and existing screenshots must survive projection and collection assembly on the same source manifest and entry. An icon cannot satisfy this gate. Missing or incorrectly rebound selected artwork blocks the run; unresolved source evidence remains a visible exception with a reason, not an invented screenshot.

Verified original-source visual reviews may replay automatically only on exact menu/cast/resource evidence. New source layouts use conservative discovery and retain uncertainty. Neither title matching nor a lesson screenshot verifies the executable's version or behavior.

## Consequences

Normal intake requires compatible Ingest, Catalog and Publish checkouts. Old workspaces remain pinned and cannot silently resume with changed code; use a new workspace after upgrading. Source and human-review workspaces remain unchanged. The coordinator still prepares previews; it does not deploy automatically. New unsupported Director profiles may require qualification, but known sources no longer require repeating image curation.

## Acceptance

See [automatic screenshot acceptance](../automatic-screenshot-acceptance.md). The three original problem CDs produce 205 posts, 197 screenshots and eight explicit source exceptions.
