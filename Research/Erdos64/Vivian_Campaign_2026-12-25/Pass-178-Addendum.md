# Pass 178 addendum — cubic-to-noncubic strict vertex reductions

The earlier cubic-only bank scan found zero smaller cubic replacements. A cross-bank scan gives a different answer.

Queried all 16,631 cubic bank representatives of order at most 31 (17,216 total) against the 53,221 general bank representatives, inserting general representatives in lexicographic cost order only after the equal-cost query batch. The combined bank had 70,437 states. Five exact strictly smaller physical replacements were found, one at five ports and four at six ports:

| Cubic state ID | General replacement ID | Cut | Old order/edges | Replacement order/edges |
|---|---:|---:|---:|---:|
| 3273 | 29641 | 5 | 19 / 26 | 18 / 25 |
| 4479 | 40162 | 6 | 20 / 27 | 19 / 26 |
| 6236 | 44314 | 6 | 20 / 27 | 19 / 26 |
| 10334 | 44295 | 6 | 20 / 27 | 19 / 26 |
| 12713 | 44294 | 6 | 20 / 27 | 19 / 26 |

The certificate file uses unified IDs, cubic ID + 53,221, general IDs unchanged. Each old graph has all full degrees exactly 3. Each replacement has exactly one vertex of full degree 4 and all others degree 3. Each is smaller by one vertex and one internal edge; root partition remains finer and even the stronger per-matching raw inclusion holds. Hence these five cubic shores, if avoiding the genuine defect, are impossible in a least unrestricted one-defect counterexample by actual physical substitution. **This is important because it rules out cubic fragments without assuming a cubic-only smaller graph exists.** It does not show occurrence is unavoidable or that an arbitrary cubic graph can be reduced this way.

Reconstructed the 49 ancestor profiles needed for these five maps, verified stored raw and canonical signature hashes, and from literal adjacency computed 10 graphs, 10,765 path masks, 29,187 disjoint-family completions, and 770 cycle tests, all exact. The independent adjacency-only connected-price verifier also passed all five maps. Max order 20. No dyadic scale cutoff is involved, since all physical path-family prices are below 32. All map data and source are attached. Unrestricted #64 remains open; no Lean certification.

Replay: `node CrossBankCubicReplacementScan.js` (uses the saved general checkpoint chain and CubicCarvingSix17216.json). Independent physical check: `node ConnectedFiniteReplacementVerifier.js CrossBankCubicReplacementCertificates.json`.
