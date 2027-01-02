# Strict slack when longitudinal passages may lose a fraction

2 January 2027 UTC. The [paired assignment](../../astra63/paired_strip_parity.md#a-path-with-two-sorts-of-segments) has a useful asymmetry. The one-edge longitudinal outputs of its specific table are \(pq,rs,qs\). The output \(pr\) does not occur. This forces at least one entire positive-length piece with no longitudinal loss, even when every piece is paired.

## 1. A finite observation

Use checkpoints \(0,\ldots,k\) and the formal choices of the cited table. Each paired operation has two original edges \(pq,rs\) in path order \(p<q<r<s\). Give both ends of the first the alternative r and both ends of the second the alternative p. Suppress names **exactly** as in the table, after selecting a nonidentity spanning assignment by [parity](../../astra63/gap_parity.md#1-permuting-endpoint-assignments). Call the one-edge uses \(pq,rs,qs\) longitudinal. Every other use of a pair is uncharged. A single segment, even if changed, is also uncharged.

At least one operation is uncharged. The only case requiring proof is a complete pairing with all uses longitudinal. Color a name j by \(c(j)=1\) if it survives suppression, 0 otherwise. Each output end is at one of its two original occurrences for this pair. All original edges are paired. At an internal surviving name the degree needs **both** original occurrences there, while a surviving terminal needs its sole original occurrence. No omitted name is used. Hence for each pair precisely its two selected ends have color 1 among its four occurrences.

From the three longitudinal possibilities,
\[
               c(p)\le c(q),\qquad c(r)\le c(s).
\]
Thus the color is nondecreasing throughout the original path. Since \(c(0)=1\), every color equals one, contradicting a suppression. This argument would fail if both longitudinal diagonals were allowed as formal outputs.

## 2. Paying only the charged pieces

Normalize an immediately higher path P of length b at a gap \(g\to\infty\) by g, with
\[
                            g/b\longrightarrow \Delta>0 .
\]
Use any restricted interval to which [the strip partition](../../astra63/strip_partition.md) applies. Its length in these units is at most \(1/\Delta\). Use the same endpoint and star conventions as [the physical assembly](metric_jump_mesh.md#4-one-simple-physical-path) or [its prescribed-cut extension](metric_jump_cut.md#4-physical-endpoint-check). In the latter, costs of virtual endpoint approaches are \(o(g)\).

For the interior isolated trims it suffices to supply the following weaker longitudinal hypothesis. On a trim whose two lengths sum to W with flat parameter length F, for **any** fixed \(\eta>0\) one can join either end rail at the first side to either end rail at the last, with free choice, at normalized cost
\[
                     [(1-\Delta)W-F-\eta,\ W+\eta] .               \tag{1}
\]
Keep the usual simplicity and endpoint conventions. Permit these paths to use additional off-P sites of positive scaled cost, provided they are private from all required other operations and exterior pieces. One may supply (1) jointly on any fixed finite family of the separated interior trims actually used, after the other short candidates have been specified.

To check the budget let f denote the total length of flats not removed as ordinary segments in the cited finite partition. Arrange a fixed lower bound \(w>0\) for the total uncharged length with \(f<\Delta w/20\), as follows.

* If there is any positive flat, first cut out one of them as in the partition. Its whole positive length w is ordinary, including if subdivided further. Then cut out enough other flats to meet the displayed tolerance.
* If there are no positive flats, \(f=0\). At the end of the finite partition take w to be the smallest length of a single piece or combined length of a paired piece. All lengths thus measured are positive. Section 1 gives the claim regardless of the subsequent formal choice.

Here one can finish the finite piece partition **before** choosing how accurately to fill it by interior trims. In the remaining paired pieces the decomposition into finitely many ordinary flat runs when the maximum contact matching is finite does not depend on a trim tolerance. With infinite matching the paired table is available even with an empty trim family, as in [the original assembly](../../astra63/strip_partition.md). Taking finer trim tolerances introduces no new names in the paired table.

Choose total remaining omission errors, double-turn separations and ordinary changes as small as needed relative to \(\Delta w\). More precisely, prescribe a total unfilled length from the interior trim selection at most \(f+\Delta w/20\). At a paired piece of length V the two-passage choices have zero loss or arbitrarily small fixed positive loss. The single turns \(ps,qr\) can lose at most the local unfilled portion plus an arbitrarily small error, reaching from the checkpoints to a rung just beyond the last or before the first trim as in the cited construction. With no trim the whole V counts as unfilled. The same bounds apply to the longitudinal uses with **at most** the extra loss \(\Delta V\) and the sum of the flat lengths and tolerances in (1). The total F charge is at most f again since the inner trims are disjoint and exclude the flats removed as ordinary segments. Take the total of the double-turn errors, ordinary savings and extra errors below \(\Delta w/4\). The overall normalized saving is then at most
\[
          \Delta(1/\Delta-w)+2f+\Delta w/20+\Delta w/4+o(1)<1 .
\]

It is also strictly positive. For a longitudinal use with at least one interior trim there is a positive omitted end portion even after connecting the trims. The unused entering rail loses an initial portion before any switch, and similarly at exit. Choose the extra switch candidates at fixed strictly interior positions. This supplies a fixed positive allowance from finitely many possibilities, before fixing the tolerances in (1). Take their sum smaller than half the allowance. The other uses keep the original strict-savings checks, including the mixed rule. Thus every changed operation saves a positive amount with only vanishing endpoint errors. Some operation changes, by the nonidentity choice and the cited table. This is the contradiction to the open price gap.

This calculation uses actual charged lengths only once per pair. No second path is needed from a longitudinal piece. The joint support requirement is essential, especially for an interior path which contributes nonvanishing price off the original rails.

[Finite controls](expander_mesh_checks.py) check the three longitudinal rows and the forced color obstruction. [Receipt](expander_mesh_checks.txt).
