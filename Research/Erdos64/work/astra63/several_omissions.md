# Simultaneous changes at any number of flexible cuts

Use the hypotheses of [second omission](second_omission.md). Take any k distinct flexible cuts
\[
                              \{e,f_i,h_i\}
\]
with k positive and with the \(h_i\) pairwise vertex-disjoint. Here e is the marker, \(f_i\) is flexible and \(h_i\) is the resulting bare crossing. All contacts within a cut are distinct. The nonconsecutive members of any ordered family suffice for the vertex-disjointness requirement, by the nesting and intermediate-cut argument of [linked cut gaps](linked_cut_gaps.md).

**Finite price test.** There is an actual simple terminal path P in B such that, writing r for the number of selected cuts crossed via \(f_i\),
\[
                   |P|+1+2r-k=D,\qquad 2r\ne k+1.               \tag{1}
\]
There is no cap on k. The test is simultaneous in the selected cuts, with a separate witness permitted for each selected subset. If another nonbare slot g has interval \([a,2a+c]\) of width w with
\[
                        c\ge3k-4,\qquad w\ge2k,                \tag{2}
\]
then P can also be required to avoid g.

Use a unit marker, expand one identification to an ordinary join in each \(f_i\), and contract the \(h_i\). Optionally delete g. Reconstruct each changed wire privately. Distinct cuts share only e by three-edge-connectivity, so all the real changes act on different slots. No common neighbor of the two h ends survives in the pre-contraction graph since neither end is incident with another crossing of that cut. Nor can two contracted pairs become joined by parallel edges. Both endpoints of another \(h_j\) lie on the same side of cut i. Therefore any original edge between the two pairs can start at only one of the two i endpoints and, symmetrically, end at only one of the j endpoints. The e edge has neither end among these pairs. This verifies simplicity. The physical order before optional deletion is n, since every expansion and contraction cancel and q disappeared. All sites are full then. With deletion the order is \(n-m_g\), and the two g ends are distinct, possibly merged with other vertices. They are the only sites that could be bivalent.

A simple cycle lifts by expanding only the contracted pairs at which it changes sides. On a cycle avoiding e each selected cut contributes either both changes or neither, hence net zero. On one using e the old terminal path crosses each cut exactly once, since there are just two real crossings. The comparison cost is \(|P|+1+2r-k\). No cycle within a child is new. Thus in the version without deletion, a dyadic exists by N and gives (1). As in [second omission](second_omission.md) one may also take any retained subgraph satisfying the one-defect degree requirement, using its dyadic. The inequality in (1) follows from no hit in B.

For the optional deletion a path between g ends lifts with both ends on the same side of every selected cut. Its increment is zero if e is absent; otherwise it lies in \([-k-1,k-1]\). At a merged root remember the original side for the first or last step. Condition (2) permits
\[
                   [a+k+1,\,2a+c-k+1]
\]
as the common closing interval, since it has nonnegative width and excess \(c-3k-1\ge-5\). As in [cut compensation](cut_compensation.md) the comparison must already have a dyadic. It gives (1) avoiding g.

For \(k=1\) this forces precisely the bare crossing and a power price. For \(k=2\) the three possible prices are \(D+1,D-1,D-3\) in increasing order of r. Condition (2) automatically holds for a different flexible g in this two-cut test. The assertion that all selected flexible slots can be avoided by a **single power path** for general k does not follow from this calculation.
