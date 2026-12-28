# Counting large unused ears on a maximum-count path

This is the large-weight part of the total overhead proof. Assume the traversal hypotheses and the polynomial estimate in [packing audit](packing_audit.md). The resulting estimate does not settle bounded-weight ears by itself.

Let the chosen whole path have length \(d=Rm\) at an extremal-ratio subroot, so every chosen **varying** child route has ratio at most R and every such route of count q has ratio \(O(q^2)\). Use the disjoint good unused ears of the rigid branching nodes on the whole chosen path. Exclude seam and parent ends as before. The skeleton sites used as ear ends are internal sites introduced at their own node. They are distinct across nodes. The open ears use unchosen children disjoint from the selected path and from one another across all nodes. This includes all their interior decorations apart from the folded apex. Ears from different nodes have disjoint or nested endpoint intervals on the path, since no endpoint of an ancestor's ear is strictly internal to a retained child. Thus two interleaving ears belong to the same node.

For a dyadic \(L\) sufficiently large, consider ears with weights in \([L,2L)\). Use the q minimal varying occurrences of each ear, \(L\le q<2L\), realized in its own selected varying subroutes. The overhead from its exact good skeleton edges is \(O(q)\). The resulting bare length is at least L and at most
\[
                     C L\min(R,L^2).
\]
If necessary take \(R\ge1\). In each minimal varying occurrence fix a bounded positive change h and a W-free power arm c satisfying \(2^{\nu_2(h)}\mid 2c\), by [varying with w](varying_with_w.md). Use an h occurring at least \(q/H\) times, where H is the fixed bound on minimal shapes and their changes. In one of these use the arm-bearing traversal, and in the others the short side of that h-change. This alters length by at most \(2HL\), so the same bound with a larger C holds and the length still exceeds or equals L. Every such ear now offers independent increments in steps of h with total width at least \(\alpha L\) for a fixed \(\alpha>0\). Its arm costs at most a constant times its own length: the terminal D/V site has a second D/V at another of these bounded shapes, and the two sites have bare distance at most the reference length plus \(2H\). The two approaches giving this distance can use the full bare shapes even when they use different realizations for the changes.

Group the reference lengths in \([DL,2DL)\) with D dyadic from 1 to \(C\min(R,L^2)\). For this group cut the **entire** chosen path into bins of simultaneous bare span at most DL and count-clock span at most \(L/3\). The count clock at an ear endpoint is the number of completed minimal varying occurrences before it along the path. An ear of weight at least L implies \(m\ge L\), since substituting just that ear gives a full terminal path traversing its counted occurrences. There are
\[
              N=O(1+d/(DL)+m/L)
\]
bins, by overlaying the cuts on the two coordinates. No edge links a bin to itself: replacing an intervening path by this ear would increase the count at its own node. For any two bins, the ears between them have reversed orders. Indeed interleaving would occur only at the same node. The two-ear replacement there discards count at most \(2L/3\) and inserts at least \(2L\). The count on each discarded interval is exactly the count-clock difference since both ends are skeleton sites at that node.

We claim that this multigraph of ears has \(O(D(1+\log D)N)\) edges. The constants are independent of all scales. Here are the details.

## No long sequence of colored crossings

Bipartition bins randomly, retaining only crossing edges, and orient the retained ears from the first part to the second for recording their data. Take a most common class of h, the arm price modulo h, and the two distances of the arm base from the ends modulo h. These data have boundedly many choices. Independently select one residue for each bin modulo this h and keep only ears whose two endpoints agree with their bin residues in bare path coordinates. An appropriate choice retains a fixed fraction of the original edges.

Suppose a simple path traverses these ears consecutively, interspersed with disjoint within-bin connectors of length at most DL. Require the passages, connectors and all off-route arm witnesses private except for shared neighboring ends and the common apex. Each connector is a subpath of its bin, so its length is a multiple of h. Directions alternate by bipartiteness. At indices \(1,1+2h,1+4h,\ldots\), arm bases have the same cumulative coordinate modulo h. In fact all ear lengths have the same residue, and these selected traversals have the same orientation and the same base offset residue.

Such a path cannot have \(K D\) consecutive crossings for a sufficiently large fixed integer K. Otherwise retain exactly \(q=KD\) of them. For the selected j-th anchor index \(j>1\), let \(T_j\) be the cost between arms 1 and j on this path, including both arms. All \(T_j\) have a common residue \(2c\bmod h\) attained by arbitrarily large dyadics, since c is a power and \(2^{\nu_2(h)}\mid 2c\). A common constant \(\Lambda\) bounds the multiplicative gaps for all these finitely many residue classes. For a fixed C' we have
\[
       (j-2)DL\le T_j\le (3j+C')DL,\qquad
       |T_{j+2h}-T_j|\le C'DL.
\]
Increasing \(C'\) covers the bounded multiples in the arm endpoints. Each price \(T_j\) can increase by every multiple of h up to width at least \(\alpha(j-2)L\) using the intermediate ears, without changing either terminal anchor.

Choose a small fixed \(\varepsilon<1/(12\Lambda)\). Take the selected j from the first one at least \(\varepsilon q\) through the last at most q. By making K large enough, the widths exceed \(C'DL+h\) and these progressions overlap successively. No monotonicity of the \(T_j\)'s is required. Their union covers a whole interval in the specified residue, containing every member of that residue between twice \(3\varepsilon qDL\) and \(qDL/2\), by the displayed bounds. Increase K once more for the finite orbit thresholds. A dyadic results, proving the claim.

## Multiplicity and the greedy path

The multiplicity of any one bin pair is below KD, since reversed orders give a simple zigzag using every such edge. Group the nonempty bin pairs by multiplicity in \([\mu,2\mu)\) with \(\mu\) dyadic. In such a class the underlying simple graph has degeneracy \(O(D/\mu)\).

Indeed, suppose a nonempty subgraph has minimum degree d'. Until at least \(d'/4\) stages have been performed, at most two previously unused bins per stage have been spent. At a fresh current bin, entered at just one endpoint, take four or more distinct fresh neighbor bins when \(d'\ge12\). For each neighbor choose exactly \(\mu\) of its contacts. At least half these contacts lie on one side of the entry position. Two neighbors agree on that side. Order that side outwards from the entry. For each neighbor keep the first \(\lceil\mu/2\rceil\) positions on this side. Use the neighbor whose retained median comes earlier as an auxiliary bin. Take an even number of its first contacts, ending at or before this median, and traverse those ears in order, returning to the current bin. This gives at least \(\mu/8\) crossings for \(\mu\ge8\), with disjoint connecting intervals since the ordering in the auxiliary bin is reversed. The current bin has been used monotonically outwards. A contact at the other neighbor's median lies strictly later and leads to a fresh next bin. Use it for one last crossing and never use either spent bin again. For \(\mu<8\), just take a single crossing to a fresh neighbor. At the very first bin start on a side of all contacts, or begin with the first chosen contact itself. Each stage consumes a fixed positive multiple of \(\mu\) ears and spends at most two bins. This yields \(d'\mu=O(D)\) by the preceding no-long-sequence result. The smaller d' case uses the bound on one multiplicity.

Thus this class has \(O(DN)\) ears. There are \(O(1+\log D)\) classes. The bounded initial color losses give the asserted edge bound for the entire group.

## Summing

The contribution at L is at most
\[
   O\!\left(\sum_D(1+\log D)
       \big[D+d/L+Dm/L\big]\right)
          =O\!\left(\frac{Rm}{L}(1+\log L)^2\right),
\]
using \(L\le m,\ d=Rm,\ D\le C\min(R,L^2)\). The polynomial bound is what permits the logarithms to be paid at L instead of at R. Summing over dyadic \(L\ge L_0\) gives \(o_{L_0\to\infty}(Rm)\), uniformly even when R is large. No coefficient from a core-depth estimate depending on \(L_0\) should multiply this estimate: use the packing with every varying link marked and deal separately with the ears of bounded weight.
