# Pass 161 second addendum — general width-four surplus cut theorem and carving frontier

**Theorem (triangles allowed).** Let a finite simple graph of minimum degree at least three be partitioned into two nonempty induced shores, each with treewidth at most four and with all its cut endpoints in one bag. If at most four edges cross the cut, the graph contains a cycle of length 4, 8, 16 or 32. For cut sizes three and four, either a target cycle already lies within a shore or a target cycle can be chosen traversing exactly two cut edges. Cut sizes one and two cannot have two such target-free shores. No positive internal degree, exact degree deficit, or triangle-free assumption is needed.

Regenerate the complete 6,742-state general treewidth-four bank with 32-bit physical path masks, then enumerate all root completions with each actual cut-incidence vector of total 3 or 4, each entry at least max(0,3-internal degree) at its vertex. All cut roots, including surplus and isolated sites, are represented by actual root vertices. The exact order vector is from the previously verified general rooted order rigidity. There are 1,626 configurations yielding seven pair types at d=3 and 202 at d=4. Enumerate every unordered type pair and every labelled bijection between cut stubs; reject duplicate physical cut edges and detect a target from x+y+2 in the exact pair masks. Independent literal lengths and bit-reversal tests with different permutation generators agree.

| d | Types | Type pairs | Bijections | Duplicate rejects | Valid and target-forcing |
|---:|---:|---:|---:|---:|---:|
| 3 | 7 | 28 | 168 | 6 | 162 |
| 4 | 202 | 20,503 | 492,072 | 1,316 | 490,756 |

For d<=2, if a root were internally isolated its deficit would be 3, otherwise the prior general rooted deficit<=2 theorem applies. A nonempty closed minimum-degree-three target-free shore is ruled out by the complete general width-four theorem. This extends the previous exact-incidence small-cut result to arbitrary surplus.

## Incomplete next step: general carving width four

The Pass 161 carving induction suggests trying the general (triangles allowed) version at carving width four. Traffic <=5 can be glued with rooted width four by the same bag-label construction. The only possible high-traffic binary join has (AB, external A, external B)=(2,2,2). Independently enumerate all child port-type assignments from the new exact surplus catalogue, reject duplicate edges and target cycles crossing the two AB edges, and test the co-bag skeleton for width four. The exact frontier has 821 A variants, 1,442 B variants, 1,183,882 pairs, of which 1,097 are twice-cross compatible. Of those, 859 have witnessed skeleton width four and **238 remain**. A second labelled permutation generator and literal conflict table reproduce the full 238-pattern list; all width witnesses are checked by explicit fill. The unresolved patterns involve 27 types with order 5..16 and four distinct degree-deficient boundary vertices. No arbitrary-width or carving-width-four theorem is asserted from this frontier. Physical rooted reconstruction at larger orders remains to be done.

Replay: generate the complete general bank using `node GeneralTreewidthProfiles.js 5 32 > general4.json` with an adequate time cap; then `node GeneralWidthFourSurplusCutAudit.js general4.json`. The catalogue, cut counts and exact unresolved high-split patterns are retained in the JSON. The main carving-width-six result is separate and applies to triangle-free graphs.
