# Scientific/editorial revision 01–05 — recorded verification

Date: 2026-12-10. Scope: incremental independent course companion improvements, not a reconstruction of the source book or certification of complete formula-by-formula coverage.

| Chapter | New narrative/derivation blocks | New displayed MathML | HTML bytes added |
|---|---:|---:|---:|
| 01 | 9 | 2 | 10,456 |
| 02 | 11 | 3 | 7,175 |
| 03 | 12 | 3 | 8,272 |
| 04 | 13 | 3 | 8,757 |
| 05 | 19 | 9 | 15,087 |
| Total | 64 | 20 | 49,747 |

Verified by reading the actual committed files via GitHub: all five HTML and editorial-additions SHA-256 values match manifests; each addition occurs once in its intended unit; removing precisely the additions recovers the original SHA-256 of every HTML; embedded script bytes unchanged; all new MathML tags balanced. Tree comparison before QA changes: 620 unchanged blobs, 31 changed/new paths, zero deleted paths. No prior figures, lab scripts, datasets, exercises, quizzes or other assets removed. Updated Chapter 04's existing browser test expected MathML count from 31 to 34 after checking the actual HTML count. Added a reusable pytest static gate for integrity, placement, baseline preservation, syntax and MathML arity.

Reference scope: checked official MIT Press table of contents against existing chapter sections and added original derivations and transitions. Source: https://mitpress.ublish.com/book/understanding-deep-learning . The full source book text, all numbered equations, source notes and problem-level objective mapping have not been independently reviewed. Therefore the scientific completeness gate remains open. Browser runtime, actual offline rendering, fresh rebuilds and new notebook executions have not been run in this session. Historical test reports are retained as historical evidence only. Existing Course CI and Chapter Track CI were queued at the time of this check, not passed. The local execution container cannot resolve github.com, so a local clone was unavailable. The revision is eligible for integration as an incremental static-verified improvement only, not a scientifically final release; outstanding validation remains required before chapter 06 or any final release designation.
