# Automatic screenshot intake — 10 December 2026

The full ordinary coordinator, without a separate recovery command or manual data edits, was exercised on three original CDs:

| Medium | Posts | File screenshots | Lesson screenshots | Unresolved |
|---|---:|---:|---:|---:|
| K-CD 13/2001 | 71 | 34 | 30 | 7 |
| K-CD 14/2001 | 71 | 70 | 0 | 1 |
| K-CD 4/2002 | 63 | 62 | 1 | 0 |
| Total | 205 | 166 | 31 | 8 |

The screenshots match the 31 visually checked original-source selections from the preceding recovery. These qualified selections are reused automatically using source hashes, while general discovery is separately tested on synthetic cases and original lesson frames. The generic search without reviewed overrides finds 21 images on these CDs; the reviews resolve aliases and ambiguous compositions without repeating human work.

`tools/intake.py` invokes the screenshot stage automatically for `dtx`, `dtx-workshop` and `html` inputs. Unsupported lesson-container absence preserves ordinary file images and produces coverage outcomes. Unexpected parser or resource failures block the CD. Both the primary and supplemental branches verify that a selected screenshot survives the same Catalog source and entry through final assembly.

Test configuration uses a local three-disc collection registry without references to K-CD 15/2001, which is outside this isolated acceptance set. No production registry was edited. Test outputs are local and are not a replacement publication of existing curated posts.

Evidence under `local-results/automatic-lesson-images/`: source-pinned plan, per-stage commands and receipts, full reports, preview and test logs. Unit suites include original-media checks when explicitly enabled. Tests skipped for other unavailable media are not counted as passed.

Remaining source cases: 13/2001 K7, I15, I24, I27, I29, I30, I37 and 14/2001 I15. They remain documented exceptions, not silently missing images. Further OCR/composited-scene reconstruction and arbitrary new menu-format support are outside this change.
