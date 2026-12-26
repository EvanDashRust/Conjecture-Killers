# A single rigid edge can replace a flexible ear at a distant site

Use [the physical interval theorem](physical_intervals.md), including its comparison assumptions. Keep the long arms at dyadic scale D, bins \(U_i,V_i\) of size at most \(D/128\), and the assumed \(O(mL/D)\) ordered pairs with \(L=\log_2(2D)\). As there, this count follows automatically in the three-socket case. Replace each short ear by just **one edge** \(b_iw_i\), with
\[
     \operatorname{dist}_A(a_i,b_i)\le L^K,\qquad
     w_i\notin U_i\cup V_i .
\]
These edges form a matching. For fixed positive integers K,J the number of such records is again less than \(m/L^J\) for large D. No choices of price or extra supports are required on the short edges. The conclusion is asymptotic with the same meaning as in the flexible version. The new ingredients are [the dense unit-edge lemma](unit_bin_core.md) and the elementary identity for three ordered rungs below.

Use the partner argument of the physical interval theorem, losing \(o(m/L^J)\) records. This gives gaps \(o(D/L^c)\) on every surviving arm, for every fixed c, including its first price. Retain one bit of arm minimum plus endpoint coordinates for the [closing rule](physical_intervals.md#bringing-the-circumference-down-to-the-arm-scale). Terms below called savings are the straight segment length minus an alternative and can be **negative**.

Assume a violation. Put
\[
 r=10(J+K+10),\qquad P=100(4r+J+10),\qquad
 R=\lceil L^r\rceil,\qquad t=\lfloor D/L^P\rfloor .
\]
Subdivide every original bin into t-site intervals and these into tiny bins of R sites, allowing final truncations. Discard records with \(a_i,b_i\) in different t-intervals, costing \(O(mL^K/t)\). Color the original bins independently in three colors. Retain a constant fraction with source bin red, long target bin white and short destination bin blue. Thus \(\gtrsim m/L^J\) edges remain. All connector lengths inside the packing will use real path segments.

## Many entries from one interval to the same tiny bin

Call a pair of a red t-interval and a blue tiny bin heavy if at least five retained edges join them. Suppose the heavy pairs account for \(\gtrsim m/L^J\) edges. Choose one heavy pair for each such blue bin. There are \(\gtrsim m/(R L^J)\) choices by matching privacy. Within each keep three edges in monotone order between the two path sections, by Erdős–Szekeres. Name one of their original records the representative.

For a chosen triple put the b coordinates in increasing order \(x_1<x_2<x_3\), and call the other ends \(y_1,y_2,y_3\). For \(i<j\), the two edges and the blue turn give a simple detour with saving
\[
                 s_{ij}=x_j-x_i-2-|y_j-y_i|.
\]
Since the y's are monotone, \(s_{13}-s_{12}-s_{23}=2\). These are three *alternative* changes. They need not be compatible with each other. In particular at least one is nonzero and their gcd divides two.

Group the triples by the representative's ordered pair of original bins \(U,V\). One group has \(\gtrsim D/(R L^{J+1})\) triples. Use the extreme long sources in this group as end arms. Drop the at most \(2t\) triples whose t-interval contains either extreme. Each remaining red interval lies entirely between the two ends. All the blue turns avoid the entire source bin and V, and their tiny bins are distinct. Keep exactly
\[
                    q=\lfloor D/(R L^{J+3})\rfloor
\]
of these triples. On the source segment all routes using each selected blue bin at most once cost at most \(D/128+(R+2)q<D/16\) if each visit uses one of the three indicated detours and the remaining edges lie on the source segment.

Use red t-intervals with at least \(t/(R L^{J+5})\) of the q triples. This discards \(O(D/(R L^{J+5}))=o(q)\) triples. There are at least \(n\gtrsim q/t\) retained intervals, since each has fewer than t triples. On one such interval take the savings set S of simple routes between its ends using the interval and the detours of its own triples. Include the original segment. Its width is at most \(4tR\), and its gcd is one or two. Furthermore, with \(E=2r+J+8\),
\[
                           |3S|\ge t/L^E.                       \tag{1}
\]
Indeed choose one nonzero saving per triple, giving an ear of price at most \(R+2\) with private tips and interior. Retain a most frequent price. Use the [bisection and pivot proof](physical_intervals.md#near-tips). At a pivot the nonpivot signatures \(2(y_j-x_i)-4p\) there are still strictly decreasing and the pivot savings are also strictly decreasing. Each nonempty node at the selected depth has zero and at least one nonzero saving. No sign condition is needed. Each node operation uses at most one visit per involved blue bin since the selected ears come from different triples. This gives a lower bound \(\gtrsim t/(R^2 L^{J+6})\) for (1).

Retain a common gcd on at least half the intervals, divide by it and translate each set to minimum zero. As in the [packet argument](physical_intervals.md#near-tips), packets of \(b=\lceil8\log(2L)\rceil\) intervals give excess cardinality \(\gtrsim t/L^E\) per packet, with maximum packet width at most \(4btR\). The total excess \(\gtrsim nt/(b L^E)\) dominates this maximum since \(n\gtrsim L^{P-r-J-3}\). Apply [uneven sumsets](uneven_sumsets.md). After undoing translations and normalization and using only even total savings, we obtain every second route price of the straight parity over width \(\gtrsim q/(b L^E)\), more than \(D/L^c\) for some fixed c. Distinct intervals have independent routes with the stated price bound. The closing rule gives an actual \(D/2\)-cycle.

## At most four entries per pair

Otherwise use \(\gtrsim m/L^J\) edges at nonheavy pairs. On the tiny bins make a simple bipartite graph Z of red to blue edges, keeping one representative per pair. This loses at most a factor four. Its order is \(O(m/R)\), so it has more than \(4\sqrt R\,|Z|\) edges eventually. Each blue bin has at most four neighbors in any one red t-interval.

Choose disjoint subgraphs F as in [the dense unit-edge lemma](unit_bin_core.md) with \(B=R,\ k=\sqrt R\), deleting each chosen vertex set before the next choice. At termination \(O(m/\sqrt R)=o(m/L^J)\) edges remain. Each step removes at most \(R^{3001}\) edges. Thus there are
\[
                          \gtrsim m/(R^{3001} L^J)
\]
chosen subgraphs. All their tiny bins are disjoint.

In each F choose a red tiny bin X and one incident edge as representative, retaining the edge's original long record. Delete all red bins in X's t-interval, including X. The remaining graph F' is 101-connected by the robustness assertion since each blue bin loses at most four neighbors, and it has minimum degree greater than \(\sqrt R-4\). Choose two edges out of X in F to distinct surviving blue bins A and B. Their tips in X are distinct. We construct a choice of detours between these tips with price differences of gcd one or two, using the two edges and F' only. Write \(H_0=R^{3002}\), an upper bound on all the physical prices below since there are at most \(R^{3000}\) bins of size at most R.

Choose an edge uv of F' avoiding A and B, with at least six further neighbors on each side of its tip in each of u and v. This exists by the minimum degree, since the two exceptional bins cost at most twice the order in edges, and the extreme six tips at either end of the list of a bin cost at most twelve edges per bin. Pick two flanking edges at u, one per side, and similarly at v. Their other bins are to be distinct and different from A and B, possible by the six choices. From each of A and B pick two more edges to four further distinct bins outside all these bins. These eight free ends are different logical vertices.

Delete \(A,B,u,v\) from F'. By [Thomas and Wollan, Corollary 1.3](https://thomas.math.gatech.edu/PAP/klink.pdf#page=2), the remaining graph is 4-linked. Use four disjoint paths to join the two free A ends to one u flank and one v flank, and the two free B ends to the other flanks. Lift using the actual bin turns, including the four disjoint flanks up to the respective tips of uv. Write \(p_u,p_v\) for the costs from X's first tip via A to these central tips, and \(q_u,q_v\) for the costs from X's second tip via B. At A or B these alternatives may overlap. The four prices
\[
               p_u+q_u,\quad p_v+q_v,\quad
               p_u+1+q_v,\quad p_v+1+q_u
\]
are individually simple X-tip connections internally outside the selected t-interval and all white bins. The two straight routes meet at their respective central tips from opposite flanks. The crossed choices use the genuine unit edge. The last two prices sum to the first two plus two.

Thus, on X, using either the original interval between its ends or the two untouched end segments with one detour, the savings contain zero and have gcd one or two. Using the full tiny bin even outside the detour endpoints costs at most \(H_0\). No other site of the source t-interval is used by the detour. Physical independence between chosen subgraphs follows from the original disjoint bin sets.

Group the representatives by source t-interval and original long target bin V, at most \(O(m L/t)\) groups. One group has \(\gtrsim t/(R^{3001} L^{J+1})\) records. Take the extreme two long sources. Drop intermediate choices within \(4R\) of either end, a negligible loss. The remaining selected X bins lie inside the intervening segment since each contains b with \(a,b\) within \(L^K=o(R)\). Retain one gcd on at least half the choices and take
\[
                       q'=\lfloor t/(H_0 L^{J+2})\rfloor
\]
of them. Every chosen route is simple, avoids V, and has cost at most \(t+q'H_0<D/16\). After dividing by the common gcd and translating, the sum of excess cardinalities is at least \(q'\gg H_0\). The uneven sumset bound supplies a whole interval of at least half the total width up to rounding. Thus the original costs give every second price of the straight parity over width \(\gtrsim q'\), again exceeding \(D/L^c\) for some fixed c. The closing rule gives a simple dyadic. This proves the claim.

## Extra distance flexibility

For fixed \(j>0\), one may instead require w to be at distance at least \(D/L^j\) from both the long source and long target along the packing, allowing different paths. Refine the original bins into parts of size \(\lfloor D/(256 L^j)\rfloor\), allowing a shorter last part. First use the original bins for the partner argument. Thereafter take the refined bins as the three color classes' underlying partition. They give \(O(m L^{1+2j}/D)\) ordered pairs by subdivision. All losses in the two counts are covered by using a larger J in the parameter choices and lower bounds, for example \(J+\lceil 2j\rceil+4\) in place of J after the assumed violation. The cost of the earlier boundary and coloring discards is unchanged up to powers of L as indicated. This does not handle a chord to a very close site.

[Checks](check_unit_bins.py) · [receipt](check_unit_bins.txt). The graph conclusions are written arguments using the listed inputs. No numerical threshold or new Lean proof of these graph steps is claimed.
