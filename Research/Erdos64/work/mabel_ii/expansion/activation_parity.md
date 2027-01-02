# Reaching adjustable positions from every checkpoint at once

2 January 2027 UTC. We combine the [expansion toward adjustable ears](shared_anchor_local.md) with the [endpoint parity lemma](../../astra63/gap_parity.md#1-permuting-endpoint-assignments). Ordinary links can reach new positions through many steps. We arrange these links to go down a finite list of ranks, so **every nontrivial parity solution must use an adjustable link**. A simplex covering argument chooses the small departure intervals simultaneously.

## 1. Physical conclusion

Use the original physical graph X and path P of m edges of [the local statement](shared_anchor_local.md#1-path-and-price-data), ordinary, avoiding a single marker, or through a genuine two-contact open set. Use its local physical comparison and frontier tests. Write z for the original low count, \(\tau_s\) for the cycle rank missing through price s, and fix \(k\ge1\) and \(0<\eta<1/4\). Take \(R=\lceil C_k s\ln(2n)\rceil\) large enough for the localized wave with its whole support rule. Suppose
\[
              m\to\infty,\qquad 1+z+\tau_s=o(m),\qquad
                                  R^2=o(m).
\]
At bounded z and polynomial m the [all-power estimates](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) supply such s with \(R=n^{o(1)}\).

Call a P ear active if at cost at most R it carries a private network of the local result with k independent unit changes, with all options allowed, and with its entire support off P except at its two tips and of order at most R, increasing \(C_k\) as needed. Call every allowed P ear through R ordinary, including active ones. All parallel alternatives at an active ear are counted as one support.
Assume there is no simple path for the test carrying such a network with all k variations priced in
\[
                          [m-\eta m,m+\eta m].
\]
In particular P itself cannot visit the open part of a bounded private network available off its two ends. Then there is a **strongly separated matching** in the following explicit sense. For every fixed integer l, there is a fixed \(\epsilon_l>0\) such that for large m one can choose l active ears with all \(2l\) tip coordinates pairwise separated by at least \(\epsilon_l m\), and private open supports between the ears. No common cycle assertion is made for the matching. Even allowing unbounded degrees, a bounded collection of hubs cannot by itself account for the absence of the local unit interval.

The same conclusion holds avoiding any previously forbidden set \(Z_0\) of ordinary sites off P with \(R|Z_0|=o(m)\). Our proof uses \(o(m)\) costs on a finite number of disjoint changes after the combinatorial selection. The number l is fixed before taking the limit.

## 2. A sparse loss off the path

For \(Z\supseteq Z_0\) off P, let J be the graph on P positions obtained by including consecutive pairs and all ordinary ear pairs admitting a realization avoiding Z. Mark M consisting of the two extreme sites and all tips of active ears whose **whole** supports avoid Z. If \(R|Z|=o(m)\), then for every \(I\subseteq P-M\),
\[
      |I|\ll_{k,\eta} 1+z+\tau_s+R|Z|+|\partial_J I| .          \tag{1}
\]

Here are details to allow the extra forbidden sites. Make each individual site of Z initially one group. Repeatedly apply [the localized wave with stops](shared_anchor_local.md#2-the-localized-wave), with the initial I less all starts used so far and with the sites of all current groups off P as blocked terminals. Have the open adjustable set avoid all these sites.
The boundary term for this version is at most \(|\partial_J I|\) plus the number of previous starts. Indeed the witnesses counted at other P sites in that wave stop at first arrival in P or any group. They have no old Z site internally. Each new selected offer must hit a group, since hitting P gives an active ear avoiding Z from I. Adjoin its open support to that group. These sites only meet the old groups at the actual arrival, and the new open set stays connected to its group's original site without using P.

If two starts assigned to the same group differ by at most \(\eta m\), use the later offer and continue inside the earlier group back to the old start. This is a true P ear on which all k changes survive, since no earlier group vertex is in the new open support except the arrival. Up to \(O_\eta(1+|Z|)\) steps the total expenditure in the groups is \(O_{k,\eta}(R(1+|Z|))=o(m)\), so the resulting prices give exactly the forbidden activation on the original P. Each group can therefore receive at most \(1+1/\eta\) offers. If (1) failed with a sufficiently large coefficient, the wave threshold would allow strictly more than this many per group in total, proving (1).

It follows that every set of at least \(\delta m\) P positions, with \(\delta>0\) fixed, has \(\Omega_{\delta,k,\eta}(m)\) vertex-disjoint paths in J to M. Otherwise a cut of size \(o(m)\) would leave a reachable I of order at least \(\delta m-o(m)\), contradicting (1). This uses Menger with deletable endpoints, admitting length zero. A positive fraction of the paths have a bounded number of steps by disjointness on P. These are paths **in the position graph**. We next deal with the real supports.

## 3. Keeping enough choices at every limiting position

Normalize positions by m. Take any integer \(b_m\) with
\[
                           R=o(b_m),\qquad R b_m=o(m),
\]
for instance \(\lfloor\sqrt m\rfloor\). For each open rectangle with rational endpoints in the plane, and each of the two ear lists, test whether at most \(b_m\) sites off P hit all eligible supports in that rectangle that avoid \(Z_0\). Include both orders of tips. For an active test use the full variable support, for an ordinary test just an actual path. A direct chord cannot be hit by any set off P.

Pass to a subsequence so each answer is eventually constant. Add to \(Z_0\) actual hitting sets for an increasing initial list of the eventually affirmative tests, increasing so slowly that their union Z satisfies \(R|Z|=o(m)\) and the decisions in use have stabilized. This is possible by taking a diagonal sequence. Define compact symmetric relations \(\mathcal R,\mathcal A\) in the unit square by taking the complements of the open unions of respectively the eventual affirmative rectangles, relative to that square. Add the diagonal to \(\mathcal R\) to include consecutive P positions.

Every limiting J edge lies in \(\mathcal R\), and every limiting active tip pair from the definition of M lies in \(\mathcal A\), by construction. Conversely **any fixed finite list** of distinct-coordinate requests from these relations can be met in X arbitrarily close to its indicated coordinates with private open supports avoiding \(Z_0\), at all sufficiently late indices. Use only nondiagonal pairs here. Indeed in a requested rational box no \(b_m\) sites suffice to hit all eligible choices. At each sequential selection all previous open supports together cost \(O(R)=o(b_m)\). This argument chooses ears in the original host avoiding \(Z_0\), not necessarily the larger exploratory Z.
Every pair in \(\mathcal A\) has span at least \(\eta\), by replacing one P interval, since smaller positive spans or a zero limiting span would give the desired activation. If the matching conclusion fails along a sequence even with \(\epsilon_l\downarrow0\), then \(\mathcal A\) has no matching of size l with distinct real coordinates. Such a fixed matching would have a positive minimum separation and would give the required lifts. Fix H comprising both original ends and the tips of a maximal matching in \(\mathcal A\). This **finite** set covers every pair in \(\mathcal A\).

## 4. Simultaneous choice of collars

Give every point of H an inward side in each adjacent gap of the ordered list H, one at each extreme and two at every other point. Number these directions \(1,\ldots,q\), with repetitions of a point treated as different directions. Choose \(\rho>0\) below \(\eta/20\) and below a tenth of the smallest H spacing. Use the simplex
\[
                  u_i\ge0,\qquad\sum_{i=1}^q u_i=\rho .
\]
For each i let \(I_i\) be the **open** interval of width \(u_i\) in its direction from its H point, empty for zero width. Let D consist of H and their closures. Its length is \(\rho\).

Call i available at u if there is a probability measure on finite tuples of one fixed length \((x_0,\ldots,x_j)\) with the following properties on its compact support.

1. The coordinates are distinct within each tuple. \(x_0\in I_i\) and all later coordinates are off D.
2. Each successive pair belongs to \(\mathcal R\), and \((x_j,h)\in\mathcal A\) for one fixed \(h\in H\) for this measure. The case \(j=0\) is allowed.
3. Each individual coordinate marginal is atomless. No independence of coordinates in a tuple is required.
Availability is open in the relative topology of the simplex, by the positive margins on a compact support. At **every** u some i is available. Indeed take the P sites in D. Use the disjoint paths to M of §2 and retain a linear number of bounded length. Remove the at most two paths finishing at an actual pole. Trim each at its last occurrence in D, keeping the suffix including this occurrence. After selecting one common length and one starting direction there are still \(\Omega(m)\) tuples. Occurrences exactly on the finitely many boundaries cost only \(O(1)\) paths.

Place equal probability on these normalized tuples and pass to a weakly convergent subsequence in their finite-dimensional unit cube. For each coordinate its marginal is bounded by a constant times Lebesgue measure, since an interval of length l has at most \(lm+2\) possible sites on disjoint paths. Thus the limiting tuples have almost surely no coordinate on the fixed finite boundary, and all steps belong to \(\mathcal R\) by §3. Each last coordinate lies in the compact projection of \(\mathcal A\), again by §3. It avoids H almost surely, so at least one of its partners is in H. This use of the limit needs no positive density of **actual ear matchings**.

Restrict to a positive measure subset choosing one common h in H and one fixed equality pattern for the coordinates. Erase loops by passing from each retained position to the position after its last equal occurrence until reaching the last value. This preserves the required ordered adjacencies, and the retained coordinate list is fixed by the pattern. The first value is unchanged. Restrict to a compact positive measure subset on which the inequalities have fixed positive margins, normalize and project to the retained coordinates. Such a restriction exists by using a countable sequence of decreasing margins, since the equalities and relation memberships are closed. Atomlessness persists. This proves availability.
The open sets of availability therefore cover the simplex, and the ith one misses the face \(u_i=0\). By the simplex covering lemma of Knaster, Kuratowski and Mazurkiewicz, **there is a single vector where all directions are available**. Here is the argument in this form. On finer and finer barycentric subdivisions color each vertex by an open set containing it with greatest distance to its complement. This distance has a uniform positive lower bound at the selected colors by compactness. No color absent from a face occurs on that face. Each subdivision has a simplex with all colors: count incidences with faces carrying exactly the first \(q-1\) colors, modulo two. An interior face occurs twice and boundary contributions are odd by induction on the facet missing the last color, starting at a point. A top simplex contributes one if fully colored, two if all those first colors and no last color occur, and zero otherwise. Taking a converging subsequence of fully colored simplices with diameters tending to zero gives a point in all the open sets. This proves the asserted form. Each \(u_i\) there is positive.

## 5. Building the extra checkpoints

Use this vector and one witnessing measure per direction. In each tuple distribution choose a representative tuple, with all coordinates different even across the different directions. This can be done one direction at a time since every marginal is atomless. Choose disjoint small open intervals around all their coordinates, with the first in the required collar and the remaining intervals disjoint from D. Restrict each measure to the product of its intervals and normalize. These events have positive probability since the representatives were chosen in the supports.

Use only tuples with the following property: at each of their coordinates, both arbitrarily small one-sided intervals have positive marginal measure. This holds almost surely by deleting countably many points. Indeed the support of an atomless marginal is compact and points missing accumulation on one side are endpoints of complementary intervals or extremes. The same argument applies after the product restriction.
Start with the H points as depth zero checkpoints. For each of their directions choose a tuple in its product and use \(x_0\) as departure. If \(j=0\) the offered change goes to h by an active ear. Otherwise it leads by an ordinary ear to a **new checkpoint** at \(x_1\). Continue recursively. At a checkpoint in the interval at stage i of this distribution, choose two very close departures, one on each side. Use as each departure the ith coordinate of a new tuple of this distribution. At \(i<j\) offer the ordinary link to that tuple's next coordinate, a further new checkpoint. At \(i=j\) offer the active link to h. Even the last-active alternative uses a different name since these checkpoints are off H. At depth zero the active alternative cannot return to its own hub since its span is at least \(\eta\) while the first departure is within \(\rho<\eta/20\).

Here are explicit simultaneous selection rules.

* Generate all checkpoint positions at a given depth before choosing their departure neighborhoods. They can be chosen distinct. Each new tuple is required only to have its current coordinate within a specified one-sided interval of positive marginal measure, and to avoid finitely many already selected next coordinates in its next coordinate. This is possible by the preceding paragraph and atomlessness.
* Take the new neighborhoods disjoint and inside their stage intervals, with total lengths below \(\rho 2^{-i}\) at depth i greater than zero. Further stages use disjoint stage intervals, so no later checkpoint can land inside a chosen departure neighborhood. The same disjointness holds at the initial collars, since new points lie off D.
* End after the largest of the finitely many j values. The resulting finite ordered checkpoint system has one departure on each inward side, strictly inside its own short neighborhood. The sum of **all** departure offsets is at most \(2\rho\). Ordinary alternatives increase depth by one. Every active alternative terminates at a root in H.

## 6. Why some activation survives

Take the [endpoint assignment lemma](../../astra63/gap_parity.md#1-permuting-endpoint-assignments) on all checkpoints in their true order along P. Each segment can keep its two ends or assign either or both to their respective alternative names. The number of assignments giving one spanning path with the same two extreme ends is even. In particular use a nonidentity assignment of this type.

Every name has the same degree in the assignment as before, including degree one at each extreme. Thus the directed graph of changed ends from old name to alternative name is balanced at every site. It is nonempty. If it used only ordinary offers the sum of depths at the alternative names would strictly exceed that at the old names, contradicting balance. So at least one requested change is active.

Use §3 on the finitely many changes. Their endpoints can be approximated to any sufficiently small fixed tolerance, or to a common \(o(1)\) by a slow diagonal choice. Each uses a genuine ear with all selected open supports disjoint and off P. As in [the physical realization](../../astra63/gap_parity.md#2-a-simple-physical-rerouting), retain each segment between its two departures, using the original part or the selected offer at each end. Inside a sufficiently small joining interval about each name connect the two actual arrivals, or connect one to the unchanged segment there, allowing a trivial join. A single arrival at a global end connects to the true end. The joining intervals may be chosen of order \(o(m)\) and disjoint from all departure sites. Ordered disjoint departure neighborhoods leave a positive limiting part of each segment intact.

This is one simple permitted path. No marker is used. For a proper two-terminal test it stays in the open region between the two contacts and has a nonempty interior. Every choice costs between \(m-2\rho m-o(m)\) and \(m+o(m)\), since the number of operations is fixed and \(R=o(m)\). At the selected active occurrence all its k changes can be made independently, contrary to the band denial. This proves §1.

## 7. Joining convention and checks

At an unchanged endpoint, retain its segment **only to the boundary** of the joining interval. Connect the two actual arrivals within that interval in one pass. Walking all the way to the nominal checkpoint before seeing the other arrival could repeat the last edge when the new arrival is on the same side. The initial synthetic implementation made this mistake. For example arrival from the left at 10 followed by an attempted step back to 9 revisits 9. The corrected [checks](activation_check.py) trim both unchanged stubs first. They test 650 endpoint systems, including changes to repeated names, and the unit-length increments on each surviving active position. The [receipt](activation_check.txt) also covers triangle parity on finite subdivisions, tuple thinnings, root merging and order bounds. These are finite controls, not substitutes for the compactness argument. For a finite count growing as a power see [the quantitative version](activation_matching.md).
