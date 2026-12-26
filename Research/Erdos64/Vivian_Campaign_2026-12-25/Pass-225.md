# Pass 225 — Degree-eight near-bipartite rigidity, forced odd-cycle pairs, and two seven-column cases

**Status: OPEN.** This pass adds a finite necessary condition at the actual least two-defect witness M, an effective conditional order ceiling in its degree-eight equality regime, and two exclusions in the seven-high-column Ramsey reduction. Neither the unrestricted problem nor the full seven-column opposite-degree bound is closed. The principal's newer [paired endblock result](https://github.com/EvanDashRust/Conjecture-Killers/blob/4a4f3c82e8f8fc998ccba6ce280f64f3d3d50d32/Research/Erdos64/work/astra63/paired_endblocks.md) remains a separate growing-regime result; no such regime is assumed here.

## 1. One deleted site must have at least eight deficient neighbors

Use M, J and the nonadjacent bivalent sites s,t as in [Pass 223](Pass-223.md). In particular J+st is a simple 3-connected graph. Use the independently reported M>=24 (the larger M>=28 bound in [Pass 203](Pass-203.md) also uses the principal's ordinary-link lower bound). The deficit of a graph is the sum of max(3-degree,0) over its vertices.

The deficit comparison of Pass 223 section 4 applies more generally to **any** bipartite dyadic-free graph X of order at least 20 whose two parts each have fewer than M sites. Indeed the comparisons in [incidence_packing.md, equation (8)](https://github.com/EvanDashRust/Conjecture-Killers/blob/4a4f3c82e8f8fc998ccba6ce280f64f3d3d50d32/Research/Erdos64/work/astra63/incidence_packing.md) use only the smaller order of the projected graph, not physical containment of X in J; the four-column shadow and one-/two-free-column degree bounds still hold. Thus X has deficit at least eight. At equality, in every trim of either side to degree at most three, all vertices on the other side have degree at least two. (If the deficit is at most eight, the one-free bounds first guarantee that both parts have at least nine sites; the stated equality proof then applies.)

Suppose B=J-{s,t,w} is bipartite. Fix any proper two-coloring of B. Write D for its deficit, c_1,c_2 for the numbers of actual w-neighbors in the two colors which have degree below three in B, and r=c_1+c_2. Every deficit unit in B is charged to one of the at most four removed s,t incidences or to an incidence from w at such a deficient site. Hence

    8 <= D <= 4+r.

Put k=max(c_1,c_2). Restore w with just the k actual edges to deficient neighbors in the majority color, placing it in the opposite color. This is a bipartite subgraph of J of order M-2. Its deficit is D-k+max(3-k,0), again at least eight. If r<4 the first inequality already fails. For r=4,5,6,7 the maximum restored deficits are respectively 7,6,7,7, using k>=ceil(r/2). Thus **r>=8**, in particular deg_J(w)>=8. This supersedes both the degree-three exclusion and the putative degree-four equality target of Pass 223. It uses partial actual reinsertion; no fold or parity double is needed.

If deg_J(w)=8, the only possible profile is (c_1,c_2,D)=(4,4,12). Each restored orientation has deficit exactly eight. Every one of the twelve removed incidences from s,t,w goes to B, every one is charged, and every inward site is originally cubic (a lost incidence at a high site uses up some excess degree). These sites are all distinct: otherwise at least one remains of degree at most one in one of the two restored orientations, contradicting the equality trim property. In particular there are twelve distinct bivalent sockets in B. Each of s,t has one socket of each color. If either had both of its sockets in one color, one could restore it on the opposite side of either already restored bipartite graph; both its sockets still have degree two, so total deficit falls from eight to seven. This contradicts the comparison.

These conclusions hold for **every** proper two-coloring of B. The two s sockets must be in the same component, since one could flip only one component otherwise. Every component of B has all of s,t,w in its boundary: if at most two are its neighbors, deleting those sites from the 3-connected J+st would separate the component from at least one surviving site of {s,t,w}. Consequently B is connected. Each part contains exactly six sockets (four incident to w, one each to s,t). Write its part sizes a,b. After restoring w as a row adjacent to four of the a-side sockets, the deficit on the (b+1)-side is six. Equality in (8) gives 6=2((b+1)-a)+4, so a=b, and

    M=2a+3.                                                       (1)

In particular M is odd. The twelve sockets have no high neighbor inside B: each is bivalent in at least one of the two equality graphs, and trimming away a high neighbor's incidence would leave degree at most one. Similarly two original high vertices in one part of B cannot share a neighbor: trimming both incidences would leave that originally cubic neighbor of degree below two. J's high sites are independent by edge-minimality. Thus the high vertices of B have disjoint neighborhoods within the opposite part's ordinary nonsocket sites.

## 2. Effective numerical ceilings in the equality regime

The finite incidence-tag packing inequality (3) of the same principal note yields a useful numerical bound beyond the non-effective ceiling of Pass 223. For d>=4 put K(d)=2^ceil(log_2(d+1)). Let A_h and B_h be the original high sites remaining in the equal parts of B, and let h=|A_h|+|B_h|; this excludes w. No high site of B lost any incidence when forming B. All other vertices are cubic except the six sockets per side. The total original high excess E_A=sum_{x in A_h}(deg(x)-3) equals E_B by equality of the two B degree sums. The disjoint high neighborhoods give

    sum_{x in A_h} deg(x) <= a-6-|B_h|,
    sum_{x in B_h} deg(x) <= a-6-|A_h|.                            (2)

For a high site x write d_x=deg_J(x). Restore w with the four edges to its A-side sockets and treat it as a row in the (a+1)-side. The column side has two bivalents and otherwise cubic or high sites. The row side has six bivalents, the degree-four w, and the original remaining cubic/high sites. In the left-hand ratio of (3), numerator is 4^a times the factors K(d_x)/4 from A_h. Denominator is 4^a/16 times the factors d_y/4 from B_h. The original row-list exceptional/basic ratio for w is 7/4. Therefore

    16 prod_{x in A_h}(K(d_x)/4) prod_{y in B_h}(4/d_y)
      >= a+19/4 + sum_{x in A_h}(K(d_x)-1-d_x)
                   + sum_{y in B_h}((d_y-3)/2 + 1/d_y).          (3)

The other restoration gives the expression with colors reversed. Every added summand is nonnegative. Multiplying the two inequalities and using K(d)/d<=2 proves

    (a+19/4)^2 <= 256 prod_{x in A_h union B_h} K(d_x)/d_x
                <= 256*2^h,
    M <= 32*2^(h/2) - 13/2.                                       (4)

This is an **effective finite order ceiling**, conditional on the degree-eight near-bipartite configuration, and depending only on the number of other high sites. No unknown bounded-degree constant occurs.

If h=0 then M<=25, hence M=25 under the independent M>=24, and this case is excluded by the conditional M>=28 comparison of Pass 203. If h=1, the same nonzero excess cannot occur in both parts, so that case is impossible without any larger numerical premise. If h=2 there is one high site per part, both of the same degree d. By (2), a>=d+7; by (3),

    a <= 16 K(d)/d - 19/4 - (K(d)-1-d) - ((d-3)/2+1/d).

Even replacing K(d)/d by 2 and dropping the unused-vector penalty shows d<=14. The exact integer bounds, also using a>=11 from M>=24, are:

| Common high degree d | Possible a by these tests | Possible M by these tests |
|---:|---:|---:|
| 4 | 11--23 | 25--49, odd |
| 5 | 12--17 | 27--37, odd |
| 6 | 13 | 29 |
| 8 | 15--17 | 33--37, odd |

All other d in [4,14] fail. The M>=28 premise removes a=11,12 as applicable. These are only candidate ranges, not constructed examples or complete finite exclusions. In particular the degree-eight regime with at most two other high sites has a numerical ceiling of 49, independent of the principal's non-effective constants.

## 3. The split forces a robust pair of physical odd cycles

Still in the degree-eight equality case, make a new bipartite graph S from B by adding two separate clones of w, one in each color, each joined to the four original opposite-color w sockets. This is a simple graph of order M-1. Each clone has degree four and precisely the four s,t sockets remain bivalent. Thus total deficit is four, and both part sizes are below M.

S cannot be dyadic-free, by the general form of the deficit comparison at the start of section 1. Every dyadic cycle of S uses both clones: a cycle using at most one projects injectively to an actual dyadic cycle in J. The two segments of such a cycle between the clones have odd lengths because the clones lie in opposite bipartite colors. Merging just their endpoints at the physical w gives two genuine odd cycles through w, both avoiding s,t, with disjoint other vertices and with lengths summing to a power of two. Their lengths are at least three. Each uses one w-neighbor from each color. This is a forced pair of odd cycles, **not** itself a simple dyadic in J.

In fact the pair is robust. All the following operations on S still leave order at least 20, parts below M, and deficit strictly below eight, so the same argument supplies the two odd cycles in the resulting graph:

* Delete any single vertex of degree at most three outside the clones. Removing a site of degree d changes deficit by at most d-(3-d), hence by at most three.
* Delete any subset of up to three of the four terminal sockets (each originally bivalent, so even after previous deletions the deficit increase per socket is at most one).
* Delete any single edge (increase at most two), or any two edges at the clones. In the latter case the lost socket contributions total at most two, and the clone contributions total at most one, even if both edges are at the same clone.

In particular for every choice of three of the four available neighbors in each color, there is such an odd-cycle pair using only the chosen neighbors, and the same holds for any two neighbors in one color and all four in the other. It also holds after excluding any specified ordinary cubic site. This is actual physical route supply at fixed M, without a growing packing assumption. The unresolved issue is joining or exchanging those physical odd cycles into a simple dyadic, or finding a smaller two-defect witness. The split operation alone is not a descent because its own dyadic cycles necessarily merge at w.

## 4. A sharper five-block obstruction, and a new six-block obstruction

Retain the exact code setup and notation of [Pass 224](Pass-224.md). For each original block map f into even subsets define q(f) as the quadratic used there (q=1 at every actual edge). Only that implication is needed; q is not assumed to indicate edges exactly. On a binary linear space of dimension d', if every nonzero input has at least two actual edge blocks among v maps, then for every choice of v-1 of the maps the product of the factors (1+q(f)) is the indicator of zero. It has degree at least d'. If the chosen ranks are r_i, its degree is at most sum min(2,r_i): for rank one a quadratic restricted to one binary variable is linear, and for rank zero the factor is constant.

On a subspace C' where all original L blocks are nonedges, Pass 224 gives both at least two zeros and at least two actual edges in V at every nonzero input. Thus the expected total number of zero V blocks on a uniform input is at least 2+(v-2)/2^d', strictly greater than two.

**v=5, d'>=5 impossible.** If at least two maps have rank zero, choose four factors including two of them, degree at most four. If no map has rank zero, zero expectation above two forces at least four rank-one maps, again degree at most four. If exactly one rank-zero map and at least two rank-one maps, choose those three plus one other, degree at most four. With exactly one rank zero and no rank one the zero expectation is at most 1+4/4=2. Only one rank zero and one rank one remain. Outside the rank-one kernel, the other three maps (rank at least two) must supply a zero, since the single rank-zero map gives only one. Each of their kernels occupies at most one-quarter of this affine half-space: if contained in the rank-one kernel it misses the half-space entirely, otherwise the sizes are proportional. Three such quarters cannot cover the half-space. This sharpens the five-block dimension obstruction in Pass 224 from six to **five**.

**v=6, d'>=8 impossible.** At least two rank-zero maps allow a product of five factors of degree at most six. Exactly one rank zero and at least one rank one allow degree at most seven. If no rank zero, zero expectation above two forces at least three rank-one maps, again allowing degree at most seven. The remaining case is one rank zero and five other maps of rank at least two. At least four of them must have rank two, because three rank-two maps and two of higher rank give zero expectation at most 1+3/4+2/8=2. Any common kernel of three of these four rank-two maps has dimension at least d'-6. On this intersection four V blocks are zero, so both remaining maps take actual edges at every nonzero input. Either map is injective there and its nonzero images form an edge-only linear subspace, of dimension at most two. Thus d'=8 and any three of the rank-two maps have joint rank six (any pair has joint rank four).

Their four kernels each have size 64 in the 256-point space; pair intersections have size 16, triple intersections size four. The number of inputs outside all four kernels is

    256-(4*64-6*16+4*4-|intersection of all four|) >=81.

But every such input needs a zero from the fifth nonzero-rank map, whose kernel has size at most 64. Contradiction. This excludes the six-block case at dimension eight and above, independently of the symbol-space dimensions.

## 5. Seven high columns: only v=4 with three L blocks still open

For t=7 the kernel C has dimension 10 by the same projection calculation. Use a homogeneous family of size 100,000 rather than 20,000: the excluded symbol count in the free-index trick is at most 7(5+10*1024)=71,715. All other arguments of Pass 224 sections 1--3 remain valid. For instance q=2^(7*(1024+1)) and q^(100000q+2) suffice for a fixed Ramsey threshold. The cases v=2,3,7 are eliminated exactly as before. For v=6 there is one L block and the affine cover forces its rank at most two. Its kernel has dimension at least eight, contradicted by the six-block obstruction in section 4.

For v=5 there are two L blocks; write the affine edge predicates as in (A) of Pass 224. If neither is full, one is half-dense and has rank at most four. On a false coset of its kernel the other affine map has all-edge image, hence restricted rank at most two. If the sum of these two ranks is at most five, the joint original kernel has dimension at least five, contradicting the sharpened five-block obstruction. In the remaining (4,2) case, Pass 224's rank-four false-set affine spanning and uniqueness of the all-edge plane coset imply that the second affine predicate is full, again reducing to the following case.

Suppose one affine predicate is full. Restrict to C_0, the kernel of its original L map, of dimension d_0>=8. The remaining L map can be avoided on a subspace of dimension >=5 by the edge-avoidance subspace lemma of Pass 224 if d_0>=9, or if d_0=8 and its restricted rank is at most seven. So only d_0=8 and the remaining L map having rank eight are outstanding. Denote this injective map by g. It takes an actual edge at at most binom(9,2)=36 inputs in C_0, by the linear-space edge count. The original kernel test implies at least two true edge blocks among the five V maps and g at each nonzero input. The pair test implies at least two zero V blocks except when g is an edge, when it still implies at least one: that remaining L map can supply at most one active block. Hence the expected count of zero V blocks is at least 2-36/256 = 1.859375.

If at least two V ranks are zero, a choice of five of the six quadratic factors including them has degree at most six, impossible in dimension eight. If exactly one rank zero and at least one rank one, degree at most seven is possible and impossible for the same reason. If no rank zero, at most two rank ones give zero expectation at most 2/2+3/4=1.75, so there must be at least three rank ones, again giving degree at most seven. Thus exactly one rank zero and all four other V ranks at least two. At least three are rank two (otherwise zero expectation at most 1+2/4+2/8=1.75).

The common kernel of any three of these rank-two maps has dimension at least two, and on its nonzero inputs only the fifth V map and g can give edges. Both must do so, forcing dimension exactly two by the edge-only linear subspace bound. Hence any triple has joint rank six, any pair rank four. If exactly three rank-two maps, 108 inputs are outside their kernels (256-3*64+3*16-4). Each needs either the remaining V map to be zero or g to be an edge, since otherwise it has only one V zero. At most 32+36=68 inputs meet these alternatives. If all four are rank two, at least 81 inputs are outside their kernels by section 4, with at most 36 g edges to supply the missing active block. Both cases contradict the pair test. This completes the v=5 exclusion.

**Remaining seven-high case:** v=4 and three L predicates. Merely having three affine predicates cover the kernel does not yet yield a simultaneous original edge-avoiding subspace of dimension three. For example two independent rank-four linear K5 edge systems can each require their projected nonedge subspace to have rank at most one. Thus avoiding both on an eight-dimensional direct sum need not allow dimension three. Additional information from the original pair/edge tests is required, and no seven-high opposite-degree or order ceiling is asserted until that case closes.

## 6. Verification and handoff

The new `DeficitSplit225.js` reproduces the small integer profiles and the numerical degree ranges; it enumerates rank profiles surviving the expectation and polynomial-degree tests for sections 4--5 before applying the written intersection/coverage contradictions. It also exhausts the 512 bipartite graphs on fixed parts of size three with all nonempty neighbor subsets for both clones (25,088 cases), checking actual simple dyadic cycles in the split versus the unsplit graph. Among 8,110 unsplit dyadic-free instances, 36 split instances have a dyadic; all 36 literal cycles lift to disjoint-except-center odd pairs of lengths three and five. This is an independent small physical control, not a replacement for the general proof.

The immediate finite next targets are converting the robust odd-pair supply into a smaller witness, improving the effective near-bipartite ceiling beyond h-conditioned bounds, and closing the last three-predicate case at t=7. The latest principal source on paired endblocks addresses a different regime and is not being conflated with a global contradiction. No Lean certification or unrestricted result is claimed.
