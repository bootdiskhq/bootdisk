# Repository reconciliation — 6 December 2026

## Verified publication and repository state

The public snapshot has **103 CDs and 4,645 source posts**. The latest supplement
changed 36 posts: 34 menu images, 33 newly supplied descriptions and one corrected
placeholder description. 4,609 posts stayed unchanged. The release was checked over
HTTPS against local file hashes, including all 38 final data/register files and the
image objects. This is publication evidence, not proof of complete CD coverage.

Checked main heads before this maintenance work:

| Repository | Main commit | State |
| --- | --- | --- |
| bootdisk | d9010e39616ad7e3fbbda2b8a9a8b766390d85d3 | Source PDF intake merged; roadmap lagged behind production |
| bootdisk-web | b46de748d1e571c6d55df09577349dd7fc042fd1 | About/contact feature merged; current design work is separate |
| bootdisk-ingest | 1e836e2d45499b02b7011f4abb86f49a6d4fe5ee | Local late-DTX and workshop-introduction additions not merged |
| bootdisk-catalog | 64b39184bce982b67cd6e5967535667e49a7d1c5 | HTML version support merged; late-DTX replay not merged |
| bootdisk-publish | 4a56effcf9eaf4241ca33d31e67bb3645dd47716 | Existing embedded-image publisher used for the supplement |

No repository main is being called a complete reproduction of production until
the recovery additions below are reviewed and integrated. Production data and
immutable media are not indiscriminately copied into a source-code repository.

## Maintenance branches

- Ingest `maintenance/preserve-late-dtx`: bounded Knuser/Quiz/repeated-section
  observations already used for 13/2001, 14/2001 and 4/2002.
- Catalog `maintenance/preserve-late-dtx`: independent replay of those preserved
  DTX observations. Remove the accidental runtime import of Ingest so Catalog's
  tests and ordinary installation remain self-contained.
- Ingest `maintenance/preserve-workshop-introductions`: the explicit, experimental
  Director introduction reader used for the latest recovery. It is not enabled
  in the default intake pipeline. Title checks and channel/length heuristics are
  not general proof of program identity; a positive candidate flag is not approval.
- Project `maintenance/reconcile-published-state`: current status, backlog,
  release recovery evidence and the Knuser duplicate-profile guard.

These are review branches, not silently merged fixes. The two Ingest branches
must be tested together before enabling combined orchestration. Design changes
are isolated on Web `design/kcd-original-menu-prototype`; that branch is not
modified by this cleanup.

## Local work classified without discarding it

A local inventory and backup of tracked diffs and untracked source/test files was
made before changes. Original worktrees and media are retained.

- Image-only extraction code and its tests already match current Ingest main.
- The earlier HTML menu parser fix already matches current Ingest main.
- Earlier HTML Catalog work lacks the newer version projection; do not overwrite
  main with that old whole-file copy. The new maintenance patch preserves it.
- Earlier archive work predates the CD-menu links. Copying its archive.js over
  main would remove that feature. It is retained as historical review work.
- Old rc26/rc27 VERSION changes are release history, not a reason to downgrade main.
- The serial-intake image-only switch is already on project main. Only the later
  Knuser duplicate guard needs review.

This audit covers registered worktrees of these five repositories and the known
latest publication supplement. It does not certify every unrelated file under
an operator's working directory or delete old worktrees.

## Remaining gaps, explicitly open

1. Five of the 39 image gaps in the last three-CD batch remain unresolved.
2. PropertiesPlus on 13/2001 and 14/2001 points to Diskspace wording. That recovery
   candidate is withheld; do not manufacture a replacement description.
3. The pre-recovery full-archive audit found 54 empty menu descriptions; 33 have
   now been added. The other 21 still need source investigation. This metric does
   not detect all possible placeholder or incorrect descriptions.
4. Recovery scripts must become a supported, tested Catalog/intake integration
   before the next batch can be called automatically equivalent to this recovery.
5. The latest supplemented snapshot and its update register must be the next
   publication baseline; rebuilding from the preceding three-CD batch alone
   would lose these corrections.
6. Private contact configuration is not established by Git state. Do not claim
   mail delivery/CAPTCHA readiness based only on the merged frontend.

## Recovery record

The code snapshots in `recovery/2026-12-06/` preserve the exact one-off preparation,
normalization and HTTPS-check logic used for the supplement. They are audit text,
not supported pipeline commands. They assume the prior local batch layout and
must not be executed as a fresh production release recipe. There are no private
credentials, media payloads or customer configuration in those snapshots.

See proposed [ADR-0011](adr/0011-publication-recovery-ledger.md) for the follow-up
release-record contract. A maintenance draft does not retroactively make an
unreviewed process an accepted architectural decision.

## Validation in this maintenance round

| Scope | Discovered | Passed | Skipped | Evidence |
| --- | ---: | ---: | ---: | --- |
| Ingest late DTX | 235 | 175 | 60 | Original three-CD replay enabled; raw and normalized fields match all 205 prior observations |
| Ingest introductions | 241 | 181 | 60 | Original three-CD recovery regression enabled |
| Catalog standalone | 192 | 184 | 8 | No Ingest runtime dependency; local service tests passed |
| Project coordinator | 21 | 21 | 0 | Existing checkpoint/intake tests |

Optional skipped tests are not successes. Catalog source context and readiness
were also replayed against all 205 original entries. No production files were
changed during this Git maintenance round.
