# A linear degree is necessary for a fixed relative gap at the top

2 January 2027 UTC. This strengthens [the off-cycle price test](shared_fat_exact.md) and [the rigid fan conclusion](radial_rigid_fans.md). The number of actual hubs can be **bounded independently of order** at bounded upper tail, and the arms they serve have length proportional to the maximum. We give a quantitative version for growing upper tails. It works for both longest cycles and terminal paths, without assuming a cubic graph, an order-minimal host, or a strict order comparison on that entire host.

## 1. Result

Let G be simple dyadic-free, of order \(n\le2N\) for the one-defect test strictly below N. Use either of the following price lists.

* All lengths of simple cycles, with maximum m.
* Lengths of simple paths between two prescribed connected vertices, with maximum m.

In either case let \(m\to\infty\), with \(z=o(m)\) sites of degree below three in G. Suppose there is no price with saving strictly between W and H from the maximum, with
\[
                   0\le W=o(m),\qquad
           \epsilon m\le H\le m,\qquad B=W+1,
\]
for a fixed \(\epsilon>0\). Then under the finite deficit, power-service and geometric inputs below, the maximum degree satisfies
\[
                   \boxed{\qquad \Delta(G)\gtrsim_\epsilon m/B^3 .\qquad}   \tag{1}
\]
The high degree in the nontrivial regime occurs **on the prescribed longest path or cycle**, chosen arbitrarily. In particular if \(\Delta=o(m)\) the previous distinct price is \(m-o(m)\). If \(\Delta\) is bounded, a gap to a price at most \((1-\epsilon)m\) needs \(W\gtrsim_\epsilon m^{1/3}\), with a dependence also on the degree bound.

More precisely there is a set of \(O_\epsilon(B^2)\) actual sites on the longest route, with
\[
                        \Omega_\epsilon(m)-O_\epsilon(B^3)     \tag{2}
\]
other different starts on it offering simple arms of price \(\Omega_\epsilon(m/B)\) to that set. These paths meet the route only at their own ends. One can retain \(\Omega_\epsilon(m/B)\) of the arms, when \(B^3=o(m)\), with private open interiors and different starts avoiding all final labels. At bounded W a single prescribed-by-selection hub receives linearly many arms of linear price. Neither using more than two of its arms simultaneously on a cycle nor closing a path by a second visit to that hub is justified.

## 2. The off-rail test for a terminal path

First take a simple longest terminal path P of length m. At least \(c_\epsilon m\) **different P sites** meet components off P admitting a proper P-ear of price at least \(c_\epsilon m/B\). Here and in the next sections a proper ear through a component has distinct tips and nonempty open part in the component. A chord is considered separately. At these sites an ear of at least half that price can be required to start at the specified site. Indeed from that site attach through the component to the first hit on an open site of the long ear, then use a longer side toward an end. If the site is already an endpoint, take the original ear.

Here are all changes to [the exact window proof](shared_fat_exact.md). Suppose the displayed site assertion fails, and choose \(r\to\infty,\ r=o(m/B)\) such that sites meeting components with a proper ear of price at least r number \(o(m)\). One can choose such a sequence by the same diagonal procedure as in that proof. A proper P-ear has price at most its linear span. Call it crossing at saving at least H. Partition the path into a fixed number of bins of equal orders up to rounding, each of length less than \(H/20\). The [ordered forest argument](central_gap.md#3-only-linearly-many-contacts-in-each-noncrossing-component) gives \(O_\epsilon(B)\) total contacts per component. This remains true for a component meeting only one site.

Use exactly the [rich-pair test](shared_fat_exact.md#2-a-single-rail-and-tests-on-each-component), now between linear bins. Two ears in increasing order on two bins reverse the middle segment, retaining the initial and final flanks of P. This gives one terminal path of the prohibited saving. For two alternating rich bin pairs, in the notation there take P up to \(a_1\), then in order
\[
                       a_1,b_1,d_2,c_2,b_2,a_2,c_1,d_1 ,
\]
and continue on the final flank from \(d_1\). Precisely the same four within-bin intervals are omitted. Thus this is also one simple terminal path, with the same forbidden saving. A shortest rich bin pair in linear index distance has a strictly intermediate bin with no rich incidence. If no rich pair exists any bin works. The single-representative argument in that proof gives a fixed list of real off-bin P labels for all crossing options at all but \(o(m)\) sites in the chosen bin.

Here **no initial estimate on inactive sites is needed**. Take as good every site of the bin outside the preceding exceptions, off the original low sites, away from the two ends and not seeing a component with a long ear. Each good site has a third incidence. All contacts of a retained component at such a site are either nearby in the bin or on the fixed list, by the same gap test. Use the positive-saving discard of §2 there: disjoint closed intervals produce one terminal path by retaining the rest of P. The charge is \(O(W(r+2))=o(m)\). All remaining local transit prices are exact. Sections 3–8 of that proof apply unchanged. In particular the reversal excluding alternating exact intervals is a terminal **path** with the old flanks, and a path that lengthens a short block would lengthen P. A hanging part without any exit and with no low site is excluded only within a successful strict-order comparison. All actual label projections are tested as cycles in the original G. The final restored arms are on the new rail and the same two-image contradiction applies. This proves the site assertion.

For a longest cycle S remove one of its edges \(st\) and prescribe s,t as terminals. Every path in the resulting graph between those terminals closes simply with \(st\), and their maximum is \(m-1\). Their savings are genuine cycle savings, so the asserted gap holds. This costs at most two additional low sites. No hypothesis on 2-connectivity of the original graph is needed. Adding the edge back is used only for this initial transfer.

## 3. A bounded-width menu has a short maximum even above N

Consider a connected two-terminal network J, all of whose edges and vertices lie on terminal paths. Write P for its maximum price in this paragraph, w for the difference between maximum and minimum, and j for its number of low sites off the two ends. Use order \(|J|\le2N\). Then
\[
                             P\le 12w+6j+9 .                    \tag{3}
\]
To see this take a longest terminal path. Every component off it has at least two contacts, and every ear saves between zero and w. For one such component Z and its extreme contacts, let s be their span and \(\sigma\) the saving of their shortest ear through Z. For \(|Z|+2<N\), [the offset and deficit calculation](central_gap.md#4-the-whole-span-is-paid-by-the-saving-of-one-ear) gives
\[
                             s+1\le 5(\sigma+j_Z)
\]
where \(j_Z\) counts original low sites in Z. Here every low site has degree two in J, since every site is on a terminal path. For positive \(\sigma\) the total deficit on the reduced network in that calculation is at most \(\sigma+1+j_Z\). At zero loss there are only two contacts, giving \(s\le2+\lfloor3j_Z/2\rfloor\) by [site deficit](../../astra63/site_deficit.md). If \(j_Z=0\) this would force \(s=2\) and a square. Chord intervals satisfy the same charge with zero defects. Take a minimal subcover of the intervals. Its depth is at most two. Each disjoint sublist saves at most w in total by substitution, so the covered vertices cost at most \(10w+5j\).

There are at most four omitted components with \(|Z|+2\ge N\) at \(N\ge4\), and the contact count at each is at most \(w/2+2\). Every other internal path vertex is low, proving (3). For smaller N the order bound is enough. At strict order, a network with \(w=j=0\) is just a single edge by this same proof without any omitted component. In particular no one-defect comparison at order N or above is required in (3).

## 4. The deepest occurrence

We can pass to the union of terminal paths of the selected terminal host, keeping the maximum, its chosen path and all prices. In the block-cut forest this is the chain of whole blocks between the terminals, with bridges allowed. Each newly low internal site loses a hanging part containing an old low site or of order at least \(N-1\), by restoring its sole joint and pruning a leaf if needed. The resulting internal low count is \(o(m)\). The possible artificial edge used to describe terminal completion is never used physically.

Decompose as in the [two-terminal construction](../../astra63/rigid_connector_budget.md#three-possible-operations), but keep whole child networks, without any claim about bivalent ports. At a cutvertex split into the terminal series chain. In a 2-connected network with adjacent terminals or disconnected open interior, use parallel branches given by the actual components and possibly the direct edge. All children retain their entire open stars. An ordinary edge is a leaf. In the remaining case the simple 3-connected skeleton after marker addition uses only the [maximal interior construction](../../astra63/rigid_connector_budget.md#direct-construction-in-the-rigid-case). We spell out the scope since no order test is available on a general large child.

Indeed in the connected open interior I take the maximal nonempty proper subsets with at most two exterior sites. Each has exactly two and cannot see both terminals by connectivity of I. The [union argument](../../astra63/rigid_connector_budget.md#direct-construction-in-the-rigid-case) uses only 2-connectivity, absence of the terminal edge and connectivity of I. Overlap implies a two-neighbor union by submodularity, and adjacency has the same consequence by absorbing neighbors. A union equal to I would put all neighbors of one terminal in a single member, separating that member and terminal from the other terminal at one site. Thus the maximal sets are disjoint and nonadjacent with distinct pairs of poles. Replace each by an edge, including an old direct pole edge in its expansion. The remaining skeleton is 2-connected by path projection and has at least four vertices since the terminals are nonadjacent. Adding the marker gives 3-connectivity: a separating pair other than the two terminals leaves a component missing the surviving terminals. Restoring its incident openings gives a proper subset of I with at most two neighbors containing a retained nonterminal, impossible. Deleting just the two terminals preserves connectivity by projecting in I. The whole expansion of each edge has 2-connected completion and is a child network. Each decomposition step decreases the edge count, even on deleting only a parallel direct edge.

Follow the chosen maximum terminal path and consider the slots and subpaths actually traversed. At each visited occurrence every saving lifts with the remaining path frozen. Its own traversal is longest there. Its diameter in prices is therefore either at most W or at least H. At the root it is at least H by (3), since \(m\to\infty,\ W+z=o(m)\). Choose a deepest visited occurrence with diameter at least H, let its chosen terminal path be R and its length be \(P\ge H\). The internal low count at this occurrence is \(o(m)\), since a parent terminal never becomes private in a child. Every traversed child has diameter at most W and these diameters sum to at most W. Otherwise substitutions on those disjoint slots can first pass W by a saving at most \(2W<H\).

A series occurrence is therefore impossible. At a parallel occurrence the chosen child has maximum \(P\ge H\), contradicting (3). Thus the occurrence is rigid. The sum of prices on the nonbare slots visited by R is \(O(W+z+1)=o(m)\) by (3): their internal low counts add, and every nonbare slot of strict order must have at least one unit of diameter or one internal low site. Only \(O(1)\) nonbare slots can reach order N as their open parts are private. Thus only \(o(m)\) positions of R are not skeleton sites.

## 5. The price and degree bill in the rigid occurrence

Apply §2 at R in this occurrence with \(P\asymp_\epsilon m\). There are \(\Omega_\epsilon(m)\) different sites incident to components supporting proper R-ears of price at least \(d=c_\epsilon m/B\), decreasing \(c_\epsilon\) to allow the half-price attachment to a prescribed site. Drop all such components meeting a nonskeleton position of R. They lie wholly inside individual traversed nonbare slots: leaving one of those openings requires reaching a pole, already on R. All their contacts, including possible poles, lie in the combined \(o(m)\) positions of those slots. We still have \(\Omega_\epsilon(m)\) different sites with long offers to **other skeleton sites**. Their interiors are disjoint from the whole original longest path or cycle, since the occurrence has no exterior except its two terminals and the original path visits it in one through segment.

Take a maximal packing of these long ears with distinct tips and distinct open components. Its size is \(O_\epsilon(B^2)\), as follows. Every physical simple path between skeleton sites in this occurrence costs at most \(5P\) by [the weighted ten-cycle argument](radial_rigid_fans.md#2-a-price-bound-on-arbitrary-physical-paths-between-skeleton-sites). It applies to our general slots: every simple passage between skeleton sites projects to whole transits. A cycle in the completed skeleton has total weight at most \(2P\), putting zero on the marker and each true maximum on its own link. For a cycle avoiding the marker, two disjoint approaches in the unmarked skeleton give either arc on a terminal path. For a cycle through the marker, remove just the marker. The [path-cover result](shared_mark_torso.md#3-counting-the-marks-inside-one-block) is used on the simple 3-connected completion alone.

Cut R into \(O(P/d)\) consecutive bins of width below \(d/4\) and give each ear the **sum of its two bin indices**. Its two bins differ since its price is at least d and at most its span. For a single bin pair the ears are nested. Interleaving tips would give a terminal path of length above P by reversing the middle rail segment: the two omitted gaps sum to less than \(d/2\) and the ears together cost at least \(2d\). Across distinct bin pairs of one fixed index sum, the left bins increase as the right bins decrease, every left bin preceding every right bin. Hence **the entire class is nested**. Zigzag through all these ears, joining successive right tips in order on R, then successive left tips, alternating. The rail connectors are disjoint and meet only the required tips. The resulting simple path between skeleton sites costs at least d times the class size, which is therefore at most \(5P/d\). There are \(O(P/d)\) possible sums. This proves the packing bound without discarding single-occupancy pairs or paying a logarithm.

The used components account for \(O_\epsilon(B^3)\) starts by the \(O_\epsilon(B)\) contact bound per component. Every remaining start outside the \(O_\epsilon(B^2)\) selected tips must have its long partner among those tips by maximality. This proves (2). Keep at most one per remaining component. When \(B^3\le c'_\epsilon m\) with sufficiently small fixed \(c'_\epsilon\), at least \(c''_\epsilon m/B\) arms survive, and their last incidences are different even at a shared partner. Hence \(\Delta(G)\gtrsim_\epsilon m/B^3\). In the complementary case the trivial positive degree bound suffices. This proves (1).

The surviving high-degree branch is genuine. No result here bounds the degree by a sublinear function of the circumference in a general minimum, and no passage prices of the exterior alternatives have been inserted into the original skeleton as single units.

[Finite controls](shared_fat_check.py) and [receipt](shared_fat_check.txt) test 5,005 alternating four-ear routes, 3,845 rigid openings, 59,436 two-site tests, 797 nested paths by index sum and 85 temporary label restorations. They test the interfaces without assuming the fixtures pass the asymptotic or degree hypotheses.
