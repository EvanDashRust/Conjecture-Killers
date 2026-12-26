# Pass 221 — A conditional upper bound and induced high-degree switch fans

**Status:** Erdős #64 remains open. The first part gives a genuine (non-effective) upper bound on the order of a least obstruction in terms of a deletion parameter, including a ceiling for the principal's bounded-excess bipartite exterior cases. It is **not** a numerical ceiling for the unrestricted problem. The second part continues the high-degree geometry of Pass 220.

Principal update [54a49e0](https://github.com/EvanDashRust/Conjecture-Killers/commit/54a49e0e511366d852cdb925e6a8f142d2ae45d4) develops finite tight bipartite projections: [high_opposite.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/54a49e0e511366d852cdb925e6a8f142d2ae45d4/Research/Erdos64/work/astra63/high_opposite.md), [three_high.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/54a49e0e511366d852cdb925e6a8f142d2ae45d4/Research/Erdos64/work/astra63/three_high.md), and [one_high.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/54a49e0e511366d852cdb925e6a8f142d2ae45d4/Research/Erdos64/work/astra63/one_high.md). A side with at most three high vertices (and at least one) forces all high vertices opposite it to have degree four; exactly one high vertex in the genuine bipartite exterior forces one on the other side, both degree four. Those arguments give lower restrictions, not an unrestricted upper order bound. We give a complementary reduction below.

## 1. One constant from the bounded-degree linear-loss theorem

Let H be a least one-defect witness of order N, as in [terminal_comparison.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/54a49e0e511366d852cdb925e6a8f142d2ae45d4/Research/Erdos64/work/astra63/terminal_comparison.md): dyadic-free, minimum degree at least two, at most one bivalent. It is 2-connected. If there is no such witness, the original conjecture holds. All comparisons below are strictly smaller-order comparisons whenever stated as contradictions.

Use the principal's written [linear loss theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/54a49e0e511366d852cdb925e6a8f142d2ae45d4/Research/Erdos64/work/astra63/linear_loss.md): for each fixed Delta there is a constant C_Delta such that any dyadic-free subgraph G of a simple 3-connected host, of maximum degree at most Delta, has |G|<=C_Delta(1+z), where z counts sites of G missing host incidences. This theorem does not require the host to be dyadic-free or bounded degree. Its proof uses asymptotic local-law arguments and gives no certified numerical value of C_Delta. We treat it as the cited written input. Write C=C_3.

## 2. A bipartite small-shore descent with two contacts

First note the following genuine descent. A nonempty connected bipartite dyadic-free graph K of order k, minimum degree at least two and at most two bivalent vertices, gives a dyadic-free one-defect witness of order at most 2k-1. If zero or one bivalent occurs, K itself is a witness. In the two-defect case let its bivalent vertices be a,b. Make two copies, identify the a vertices, and join the two b vertices by one edge. The merged a has degree four and each b now has degree three. All other degrees remain at least three; the graph is simple. A crossing simple cycle must use the new b-to-b edge and the common a once, taking one a-to-b path in each copy. Since K is bipartite, the two path lengths have the same parity, so adding the one edge gives an odd length. All remaining cycles lie in a copy. Therefore no new dyadic is created. This elementary parity construction is similar to the known bipartite two-copy reductions; the present order comparison is in the one-defect minimum.

**Shore lemma.** Suppose Z is a nonempty set of H containing its possible bivalent vertex. Put X=H-Z and P=N_H(Z)∩V(X). If U is a nonempty connected component of X-S, |S|<=2, disjoint from P, and X is bipartite, then

    N <= 2|U|+3.                                                     (1)

Indeed no neighbor of U is in Z, and its other neighbors lie in S. H is 2-connected, so the boundary has exactly two distinct sites p,r, with at least one edge from each to U (a one-site separator would isolate U from the nonempty Z). In K=H[U∪{p,r}] all U degrees are at least three. Only p,r can have degree below three; both have degree at least one. This K is connected and bipartite. It has a cycle, because the sum of degrees is at least 3|U|+2, so the edge count is strictly greater than |U|+1. Repeatedly prune leaves. Its nonempty 2-core remains connected; at every step the count of surviving degree-below-three sites is at most two, since deleting one low site can lower the degree of only its sole neighbor. Thus the retained graph has minimum degree two and at most two bivalents. Apply the parity construction (or the direct witness if fewer bivalents) to get a witness of order at most 2(|U|+2)-1. Minimality gives (1). The use of a possibly adjacent p,r is harmless; the double identifies one terminal only, and its other two copies are distinct.

This is an actual smallest-order comparison, not a lower bound on the order of every arbitrary degree-two region. It uses the full-degree interior and bipartiteness.

## 3. A small cap or a 3-connected augmentation

Keep Z,X,P as above but initially do not assume X bipartite. Suppose X has maximum degree <= Delta. The following elementary cap argument applies generally; bipartiteness enters only when invoking (1).

If no such socket-free U exists after deleting at most two X sites, augment X by a fresh triangle and connect every vertex of P to all three triangle sites. (If X is empty the order bound is immediate.) The resulting simple host J is 3-connected. After deleting any two sites, at least one new triangle site survives. Every surviving X component has a surviving member of P, by the assumed absence of socket-free components after deleting at most two X sites. Thus all surviving components join in the host. The number of X sites missing incidences in this host is at most |P|. The linear-loss theorem gives

    |X| <= C_Delta(1+|P|).                                           (2)

Otherwise take such a U of smallest order, among **all** components of X-S disjoint from P for |S|<=2. Its boundary is again exactly {p,r}. Form J on U∪{p,r}, adding the cap edge pr if absent. This graph is 3-connected. For detail, if deleting at most two J sites disconnects it, the surviving poles, if any, lie in a common component (the cap edge joins them when both survive). Any other component misses both surviving poles and is itself a component of X after deleting those same sites, because U has no other exterior incidences. It misses P. It must be a strict subset of U: if it were all of U, every surviving pole would still see it, or if no pole survived J would be connected on U. This contradicts the smallest choice of U. The graph has at least four vertices, since one interior vertex alone cannot have degree at least three with only two distinct exterior neighbors in a simple graph.

Use only U, with its physical internal edges, as the target subgraph of J. Its order is bounded by linear loss, since only vertices adjacent to p or r lose incidences from J, at most 2Delta. The cap edge is outside this target. Thus

    |U| <= C_Delta(1+2Delta).                                        (3)

This result also holds for a nonbipartite X. In that setting it supplies a bounded-order full-interior two-pole, rather than a global ceiling.

If X is bipartite, (1) and (3) combine, and if there is no U use (2). Altogether

    N <= max{ |Z| + C_Delta(1+|P|),  2 C_Delta(1+2Delta)+3 }.       (4)

This is a genuine order upper bound in the stated conditional class. There is no assumption on degrees of Z or original H. It follows from a bounded-degree theorem only on X and on explicitly constructed 3-connected hosts. In particular simply applying linear loss to H-q without the cap/augmentation proof would not have been justified.

## 4. A ceiling linear in excess and odd-cycle deletion size

Let Z contain the possible defect, all high sites of H (degree at least four), and any further sites O which make X=H-Z bipartite. Include one arbitrary site if Z would otherwise be empty. Now Delta=3. Define e=∑_{v:deg_H(v)>=4}(deg_H(v)-3) and k the number of those high sites (k<=e). Let o count the additional nonhigh marked sites including the defect or fallback site. Then |Z|=k+o and |P|<=3k+e+3o, since this is at most the sum of original degrees of deleted sites. Applying (4),

    N <= max{ k+o+C(1+3k+e+3o), 14C+3 }
      <= max{ e+o+C(1+4e+3o), 14C+3 }.                           (5)

Thus any least witness above the fixed threshold must have the sum of high-degree excess and additional odd-cycle-deletion budget linear in N. This is an upper bound on N in terms of those parameters and makes no upper-degree hypothesis on H. In particular, in the cubic case a bounded number of odd-cycle-deletion sites would give a fixed ceiling, even if the graph has separating pairs. It does **not** establish that the necessary odd-cycle deletion number or excess is bounded in an arbitrary minimum.

Specialize to the principal's genuine defect with nonadjacent neighbors s,t and tight bipartite exterior X_0=H-{q,s,t}. Denote the common excess on each color side by E and total number of high exterior sites by k<=2E. Delete those high sites along with q,s,t. The residual X is bipartite of maximum degree three. The three removed defect sites have just four edges into the exterior; all removed high sites together have degree sum 3k+2E. Consequently |Z|=3+k, |P|<=4+3k+2E. Formula (4) gives the more precise

    N <= max{ 3+k+C(5+3k+2E), 14C+3 }
      <= max{ 3+2E+C(5+8E), 14C+3 }.                              (6)

For example the new principal theorem with at most three high sites on each side forces E<=3 (and the subcubic case has been excluded separately); then

    N <= max{9+29C,14C+3} = 9+29C.

For the one-high-on-each-side case E=1, k=2 the bound is max{5+13C,14C+3}. These are ceilings independent of n, conditional on the specified tight exterior/profile. C is not evaluated, so (6) is **not** a numerical stopping rule for exhaustive search. Replace C by any explicit justified constant if the linear-loss proof is made quantitative. The current gap toward a global ceiling is to control the excess/odd-cycle deletion parameter or avoid the parity restriction in the small-shore descent.

Without bipartiteness, the argument still says that choosing Z to remove the high vertices and defect gives either (2) (an upper bound) or an actual full-interior minimal two-pole of order at most 7C+2 (including its poles). If N>14C+3 that pole cannot be bipartite, by the double construction. One can thus focus infinite descent on the finite set of such nonbipartite bounded-size two-poles in the degree-three residual, but no replacement preserving the exact cycle constraints has yet been supplied.

### It suffices to hit bounded odd cycles

This last observation improves the hypothesis in (5). Set L=ceil(7C+2). It is enough for X to have **no odd cycle of length at most L**, rather than to be bipartite. If there is no unmarked small-separator shore we already have (2). Otherwise the minimal U with its two poles has order at most 7C+2 by (3), so its physical graph before inserting the cap is bipartite: an odd cycle there would have length at most its order. Apply the parity double to this bipartite K exactly as in section 2. This justifies (4) and (5) with bounded-odd-cycle deletion instead of an odd-cycle transversal. More generally the fixed threshold for Delta is ceil(C_Delta(1+2Delta)+2).

For a quantitative consequence, after deleting all high vertices and the possible defect (add one arbitrary site if necessary), let r be the maximum number of mutually disjoint odd cycles of length at most L in the residual. Delete the union of such a maximum family, which has at most Lr vertices and hits every remaining odd cycle up to L. Apply (5) with o<=1+Lr. Unless N<=14C+3, it gives

    N <= (1+4C)(e+1) + (1+3C)Lr.                                  (7)

In particular at bounded or sufficiently small linear high-degree excess a large least witness must contain linearly many vertex-disjoint bounded-length odd cycles in its degree-three residual. The bound L and the constant of proportionality are not numeric because the linear-loss constant is non-effective. This is a bounded-pattern supply for a descent approach, independent of the bipartite-exterior hypothesis. It does not ensure an odd cycle has a removable or switchable local form.

## 5. High-degree witnesses: clean induced fans

Independently, take the Pass 220 high-degree physical returns or one-terminal cycles and their Ω(m) centers, with k uniformly diverging private length-two spokes per center, missing all record supports and A except their centers. Reduce to fixed k chosen slowly. The following sharpening was suggested by a separate audit of the witness geometry; the details are given here.

Choose an independent constant fraction of the centers by the hereditary linear edge bound: the center graph is bounded-degenerate. Keep all k spokes at those centers and write n for their number. Spoke vertices other than the center are pairwise distinct. In the induced graph on the n+2kn selected vertices, a conflict is an edge between noncenter vertices of different spokes (even if from the same owner), or an edge from a spoke's noncenter vertex to a foreign center. The total conflict degree on spokes (count each inter-spoke conflict at both ends, each foreign-center conflict once) is at most 2c(n+2kn)<=6ckn by the hereditary edge bound c. At least n/2 owners have at least k/2 spokes with combined conflict degree at most ceil(24c), by discarding at most nk/4 high-conflict spokes.

Use independent fair bits for every center and every spoke. A low-degree spoke survives if its own center and own bit are set, all foreign conflicting center bits are unset, and all conflicting spoke bits are unset. Its probability is at least p=2^(-2-ceil(24c))>0. Among the eligible owners the expected number of surviving spokes is at least pk/2, bounded by k; the probability of at least pk/4 is at least p/4. Some outcome therefore leaves Ω(n) owners of Ω(k) surviving spokes apiece. Drop all other owners (and their spokes). Between different retained spokes the induced graph has no edges except through their own centers. Likewise no edges go from a spoke to a foreign center, and centers are independent. A retained spoke y-v-w may or may not have the extra edge yw. Thus after a majority-type restriction per center and then a constant fraction among centers, we have either clean induced subdivided stars or clean induced triangle fans. Record supports outside these induced fan vertices may still have extra edges. The fact that all selected vertices form a clean induced subgraph does not mean that it contains the full original stars.

## 6. Triangle fans admit private physical unit-switch ports

In the triangle alternative of section 5, each triangle y,v,w has both noncenter vertices off A and all original record supports. At least one of v,w has another neighbor in the original bare core outside this triangle, because otherwise the nonempty set {v,w} would have just one outside neighbor y, contrary to the return-core property. Choose such a leaf v and one neighbor z other than y,w. Since the whole fan system is induced and clean, z lies outside every selected fan and center. Thus the two routes from y to z

    y-v-z             (length 2),
    y-w-v-z           (length 3)

are actual simple alternatives. Both have the same chosen port. There is no need to assume either triangle vertex is original bivalent, or to assign a synthetic price to a hanging body.

We can retain Ω(m) fan centers with uniformly diverging many such ports apiece, with all selected ports distinct and outside the entire retained packing/record/fan system except their attachment leaf.

* For z in T distinct from its center (automatic, since z is outside the fan system), use the path y-v-z of length two projected on centers∪T. The v are distinct, and any duplicate pair would be a four-cycle. The logical graph is dyadic-free, so the number of such petals is O(m). Remove these; all but o(m) owners have lost a negligible fraction of their uniform diverging petal count.
* Shorten each physical record within itself and its private fan leaves, preserving its high center and original terminal(s), using a shortest cycle through the specified root and center in the one-terminal case. Every fan leaf is a neighbor of its center, so the shortened record can use at most two fan leaves by the chord shortcut test. Remove those at most two petals. If an untouched petal has port z on its own new record beyond distance two from the center on its branch, substitute the path y-v-z to shorten the record while preserving the marked site and endpoints, impossible. There are at most four nearby sites z, each sees at most one selected leaf of that center by four-cycle exclusion. Thus remove at most four more petals. All enlargements used for this shortening have disjoint open supports. The new record avoids the leaves of untouched petals; any chosen z already avoids all system fan leaves.
* Each remaining z can meet at most one other record's open interior and is off T. Independently retain records with probability 1/4. Conditional on its retention, a given owner expects at most one quarter of its chosen ports blocked by other retained records. Markov and averaging leave Ω(m) owners each with a uniformly diverging private pool of candidate petals whose ports miss every retained record.
* The logical bipartite graph of center-to-port length-two paths has private v interiors, with no port in that interior set or in the centers, and no parallel pairs by square exclusion. Dyadic cycles lift. If each center now has L petals, for any subset B of centers we have L|B|<=c(|B|+|N(B)|). Hall with floor(L/c-1) demand copies per center assigns distinct ports globally to a uniformly diverging number of petals per center. Keep only those petals.

The resulting physical records and private port gadgets retain one private designated A source or root per record as in Pass 220. A second conflict thinning, exactly as in section 5 but with three noncenter vertices v,w,z per petal, makes different port petals anticomplete off their center and foreign centers. The hereditary bound is still linear in the number of gadgets, since they have fixed size, so a constant fraction of owners and a constant fraction of petals per owner survive. Within a petal, the selected induced graph has just the triangle and edge vz: an extra yz would close y-z-v-w-y, and an extra wz would close y-v-z-w-y, both squares. Thus it consists of clean induced short switch petals, each realized by unit-change alternatives from its center to a private external port.

This conclusion differs from claiming an adjustable **A-return**. The induced private switch ports are off the packing and record system; we have not linked them back to distinct packing sources with diverging price. The clean subdivided-star alternative remains, as do repeated terminal labels. In particular no parity assumption on the original H was used in sections 5–6, and these sections do not feed into (4) unless an additional projection is established.

## 7. Replay

The native JavaScript `SmallShore221.js` checks all 1,024 labelled five-vertex graphs and 31,744 nonempty marked-set placements. Among placements satisfying the two-neighbor condition on unmarked separator components, it checks minimal capped shores and the three-vertex augmentation by all vertex deletions up to two. It also checks pruning the two-pole degree deficiencies and literal cross-copy cycle parity on every five-vertex bipartite graph with every two distinct named roots. The receipt records 920 cap checks, 3,744 augmentation checks, 920 pruning checks, 3,760 copy constructions and 5,670 actual new-edge cycle routes; no failure. The cap, parity and induced-fan arguments are written deductions valid at arbitrary sizes under their hypotheses, not extrapolations from these finite controls. The remaining unrestricted problem is open.
