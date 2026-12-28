# Pass 326 — Absolute dyadic closure along bounded wrappers and an explicit decomposition-rank ceiling

28 December 2026 UTC. **Written upper-side theorem with independently run arithmetic controls.** Long terminal progressions alone can miss every power of two. The new observation is that in a nested two-terminal decomposition we can close the *same* adjustable terminal bank against actual bypasses at successive ancestor levels. Their absolute prices shift by bounded amounts; consequently their even cycle intervals overlap across scales, and a power must occur. Combining this with the aligned-rail exclusion for stretches without adjustment gives a computable bound on the size of a block when its reduced decomposition skeletons and branching rank are bounded. The unrestricted ceiling remains open; the new premises on decomposition complexity are not established for every minimum.

## 1. An even interval from heterogeneous bounded menus

Let L≥2 be an integer. Consider K=16L² sets A_i⊆{0,…,L}, each containing zero and a positive element, with gcd of its elements equal to one or two. No short step or repeated full menu is assumed. Then the sum of selected entries contains an interval on the even grid
```
                  u + 2{0,…,2L+1},                     (1)
```
with u even and 0≤u≤L²+1. This is a bounded **increment over the actual chosen minima**, not a purely modular assertion.

Proof. Some maximum q occurs in at least 16L menus. Reserve 8L+8 of those, using only their 0 or q options; since L≥2, this is possible. In the remaining menus greedily add one when it strictly enlarges the available residue set modulo q. At most q−1 additions occur. There remains at least one unreserved, unused menu: K−(8L+8)−(q−1)>0. If no unused menu enlarges the set, each of its increments translates that set onto itself (since zero belongs to the menu and the set is finite). Its increments generate a subgroup containing the even residues modulo q, because their gcd is one or two. The achieved residues therefore include every even residue, and each has a representative sum at most (q−1)L from the at most q−1 actually used menus.

Take u to be the least even integer ≥(q−1)L. For any even x in [u,u+4L+2], choose its representative y. Then x≥y, x−y is a nonnegative multiple of q, and x≤(q+3)L+3≤(8L+8)q. The reserved copies supply that multiple exactly. Fix every unused menu at zero. The bound on u and (1) follow.

This variant of the bounded-residue method of [fixed_shore_transfer.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/fixed_shore_transfer.md) is useful here because the seed bank is selected once, from transit choices through ancestor wrappers. We do not need to invoke a full maximum-to-minimum interval or a common terminal price across wrappers. Pass 324's linear-size bank applies when actual differences one or two are present; this result needs only gcd one or two.

## 2. The physical nested bypass lemma

Take nested actual two-terminal pieces X_0⊂X_1⊂…⊂X_h, with distinct poles s_i,t_i. For each step i from 1 through h, retain the child X_{i−1} and choose transit systems in the parent outside its open child interior. A transit system is a pair of simple vertex-disjoint paths from the two parent poles to the two child poles in either pairing, permitting trivial paths at a shared pole. Apart from their prescribed endpoints, the paths avoid the child completely and each other. Therefore for EVERY inner simple child path, appending the transit paths gives one simple parent-terminal path. The choice of entering the child in one orientation or the other has no effect on its price. Physical wrappers at different nesting levels have private interiors, with the two authorized interfaces as their only touching sites when used.

We assume the following concrete data.

* The bottom piece has two actual terminal paths, one of either parity, of lengths at most L.
* Every step has a fixed actual transit cost a_i in [0,L]. An adjustable step has a nonconstant menu of such transit costs, with minimum a_i and normalized gcd one or two. All costs are bounded by L. The comparison uses only actual simultaneous transit linkages.
* At a bypass level j there is an actual simple path of length r_j, 1≤r_j≤L, between the CHILD poles, avoiding the child's open interior. It lies inside X_j, and meets the child only at its poles. Thus it closes any path in X_{j−1} to a genuine physical cycle. We do not require the bypass to be disjoint from that level's transit paths, since they are never used together for this cycle.
* Consecutive bypass levels are separated by at most two steps, with one in the last two steps of any chain suffix of length at least two. No two consecutive fixed transit costs are zero.
* Every consecutive run without an adjustable step has length at most R (including initial and terminal runs).

These hypotheses are phrased entirely on actual nested parts; arbitrary unrelated path lengths cannot be inserted. Let
```
K = 16L²,
U = [K(R+1)+4]L + L² + 1,
H = 4U+4.
```
**Theorem.** If h≥H, the graph contains a dyadic cycle.

Proof. Within the first K(R+1) steps there are at least K adjustable steps. Install the seed bank (1) from those K transit menus. At every other step fix its minimum-cost transit. From then on, at each bypass level j after the seed, combine that same bank and all preceding transits with a bottom path; choose the bottom parity that makes the actual length
```
p_j = bottom_price + sum_{i<j} a_i + r_j + u
```
even. Every length in [p_j,p_j+4L+2] on the even grid is realized on a real cycle using the bypass at j. These are not merely possible terminal-path lengths: the entire receiver path is inside X_{j−1}, and the bypass is outside that child's interior. Nesting also guarantees independent compatibility of the transit choices. The bottom parity can change when a different bypass is used because each is a separately constructed cycle.

For two successive bypass levels after installation, the difference between their starts has absolute value at most 4L: at most two transit costs are newly included (≤2L), the bypass price changes by at most L, and the bottom parity choice changes the cost by at most L. The intervals therefore overlap or abut on the even grid. Their union fills every even integer between the smallest of their lower ends and the largest of their upper ends.

There is a first usable bypass by K(R+1)+2; its start is at most U by u≤L²+1. There is a last usable bypass at level at least h−1. At least floor((h−2)/2) of its preceding transits cost at least one, so its start is at least floor((h−2)/2)≥2U+1. Thus the union fills an even interval from the first start to at least twice that start. Since the first start is an even length of a real simple physical cycle, it is at least four. The interval therefore contains a power of two at least four. This gives the actual dyadic.

The important feature is the **overlap of closed intervals at different ancestor levels**. It would be incorrect simply to invoke a large interval of terminal path lengths at one level and assume that interval covers a power. Here the bounded change of the actual bypass closure prices is what forces absolute scale coverage.

## 3. Apply the ladder to bounded-rank reduced terminal decompositions

Use the actual one-defect order minimum N (order, then size, then prefer a bivalent). In the genuine-defect branch let B_i be any nonbridge block of H−q as in [Pass 325](Pass-325.md). It is a proper two-terminal block, both poles bivalent, every interior site of full original degree. Take its rooted reduced SPQR decomposition at a virtual terminal edge, permitting a parallel root edge when necessary. We use the physical piece and comparison facts in Mabel's [canopy discussion](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/canopy.md) and their finite transfer in [terminal progressions](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/terminal_progressions.md#assembling-the-finite-graph). We state the dependencies explicitly, since this is a finite bound under those written inputs, not a new verification of the decomposition and two-mark gcd theorem.

The properties used are:

1. Each expanded link is a physical piece with full original interior degrees and distinct poles with exterior incidences. A nonbare piece has a chain of nonbridge blocks between its poles, each with bivalent ends and all other degrees at least three. Its two pole degrees in the piece are one or two; all other degrees are full. The component comparison is at strictly smaller order than N, hence every nonbare piece has both terminal parities and a unit (or at least one- or two-) step, by fixing the other passages in a proper two-terminal block.
2. At an R node, for its actual parent edge and any chosen nonbare child link, there is a family of transit systems through that child whose **total outside-child prices** have differences of gcd one or two. This is exactly the physical menu-increase assertion of canopy, §Every rigid parent adds a menu: if another nonbare link can lie on a common skeleton cycle, vary its two-terminal passage with the rest fixed; otherwise the incident, two-mark, or three-edge-cut calculations supply the gcd-one/two variations. The child may be traversed in either direction on each such system. One only needs the gcd result, not a near-minimum or near-maximum step. Every actual transit remains outside the chosen child and has disjoint paths because it comes from a simple physical skeleton passage with fixed expansions. The finite version uses the local comparisons below N; no limiting theorem is used in the new ladder argument.
3. A P node has at most two non-parent alternatives (both poles have at most two incidences within the physical piece), and any nonbare alternative begins and ends with distinct unit bridges, with a full two-terminal chain between the bridge ends. A reduced S node has no consecutive S child; an S section consisting entirely of bare links on each side of its chosen nonbare link cannot have two consecutive bare links on either side (their unmarked internal joint would be bivalent). The reduced decomposition has no consecutive P nodes.
4. The numeric [aligned bank bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/ac9416e5b321b8320608e8c85cddacd714039373/Research/Erdos64/work/astra63/power_extras.md#banks-with-bare-positions), equation (6): on two disjoint unit rails with corresponding positions carrying mutually private crossings that are either bare edges or powers 2c_i≥4, if a power C bounds all c_i then for 2m positions, with H-type pair count h_H,
```
h_H≤2C−2,    m<8C+(64/3)(2h_H+1) sqrt(log2(8C)).
```
This is a finite prohibition of long bounded-cost rows, not an assumption on the order of the whole graph.

These properties also suffice as direct hypotheses on any given finite physical decomposition with the indicated comparisons. We require the following two uniform structural parameters for the branch ceiling:
* All R and S skeletons have at most M vertices, where M≥4. The P nodes have at most two children as above.
* The rooted decomposition tree has Strahler rank at most r. We count a bare edge as a rank-zero leaf. At an internal node take the maximum rank of its children, increasing it by one if that maximum is attained at least twice. Thus a node of positive rank has at most one child of its own rank. Each internal skeleton has at most M² children (including the bare leaves); no actual nonbare node consists of just one bare edge.

The result bounds the order of every piece by an explicit recurrent B_r. Start B_0=2. Given B_{r−1}, put
```
L = M + M²(B_{r−1}+1),
C = least power of two ≥ L,
R = 1000 C²,
K = 16L²,
U = [K(R+1)+4]L + L² + 1,
H = 4U+4,
B_r = (H+1)L.                                             (2)
```
One may replace B_r in this recurrence by the simpler upper bound 300,000 L^6, since C≤2L, R≤4000L² and L≥2. This is a finite integer recursion, not an evaluation of the maximum possible size of a true piece.

### Proof of the recurrence

Induct on r. A rank-zero bare edge has order two. At positive rank follow the unique same-rank child until none exists. Every side child along this descent has lower rank and by induction bounded order B_{r−1}. The bottom node has only lower-rank children. Its expanded size is at most L: count the ≤M skeleton vertices and at most M² child contributions of at most B_{r−1} each, overcounting shared poles. The same L bounds the whole wrapper outside the open selected child at every step. In particular all genuine transit and bypass costs using those wrappers are at most L. The bottom node is nonbare (it has positive rank). Choose its two actual terminal paths of opposite parity as in input 1; both have length at most L.

Read the same-rank descent upward, from bottom to outermost piece. At every R step mark it adjustable, using input 2. The bounded side expansions ensure that both the absolute minimum transit and its normalized gcd-one/two menu are paid entirely in the wrapper. At every S step with a nonbare side link mark it adjustable by varying that link and keeping all other real segments fixed. At all other steps keep one actual transit. P steps can use the two trivial terminal links into the selected child, of total cost zero; S and R have cost at least one because a simple series or rigid skeleton has more than the two designated edges. No consecutive P nodes means no two consecutive zero-cost transits.

P and R steps supply actual bypasses avoiding their selected child interiors. At P choose the other alternative. At R choose a path between the selected child-edge endpoints in its skeleton after deleting both parent and child edges. Such a path exists by 3-edge-connectivity. Fix real expansions of its other edges. It meets the child only at its actual poles and costs at most L. Both kinds of bypass lie entirely in their own parent piece. Every S step may lack a bypass, but consecutive S nodes are excluded, so bypass gaps have length at most two and any suffix of two steps contains a bypass.

It remains to bound consecutive nonadjustable steps. They have no R steps and no S step with a nonbare side link. Consequently the reduced tree on any such stretch alternates P and S. Between successive P nodes the S child of the outer P is a series alternative, with a leading and a trailing bridge because its poles have degree one within the alternative. Since its only nonbare link is the next P and consecutive bare links would introduce a bivalent interior, there is precisely one unit edge on each side. Thus the P nodes of the stretch give two disjoint physical unit rails, with corresponding unused alternatives as actual private crossings. At any nonbare unused alternative, strip its first and last unit bridge. The remaining connected terminal graph has distinct ends of degree at least two, other degrees at least three. Append a fresh bivalent apex joined to those ends. The comparison is of order below N, since even the two outer P poles are outside the remaining graph. Its forced dyadic must use this apex; replacing the apex incidences by the two actual outer bridge edges gives a physical crossing of dyadic length at most L. Bare alternatives give unit crossings. All crossings are private at distinct levels by the decomposition.

Use input 4 with the power C≥L. Take the largest even number of P positions in the stretch and discard at most one leftover. With sqrt(log2(8C))≤2C, the displayed bank inequality gives m<175C²; hence at most 350C²+1 P positions. Alternation adds at most one more S position than P positions. The resulting stretch length is <1000C²=R, irrespective of the size of the continuing main child at the end of the stretch. This last independence is important: we do not use an aligned-tree estimate that requires the bottom main child itself to have bounded size.

All hypotheses of the nested bypass lemma in Section 2 now hold. The same-rank chain has fewer than H steps or the actual graph contains a dyadic. Its size is at most the bottom size L plus L per wrapper, giving B_r. The induction proves the asserted branch bound. The argument does not assume that arbitrary individual cycle-price choices across a shared high vertex are compatible. The only concatenated paths are through a single nested physical piece and its disjoint actual outside-child links.

## 4. Consequence for a hard finite search (conditional structural parameters)

Let N be the actual genuine-defect minimum and retain the two global hypotheses on its nonbridge blocks: every R/S torso order ≤M and every rooted decomposition Strahler rank ≤r. All their block orders are at most B_r by Section 3, hence all terminal menu widths are at most B_r−2. The quadratic serial-chain theorem of Pass 325, under its cited margin-three and unit-step inputs, gives
```
                    N ≤ 1+B_r(B_r−3)^2.                 (3)
```
The no-defect branch is already subject to Mabel's effective embedded-loss ceiling. Thus a uniform bound on these two decomposition parameters across the actual minimum would suffice for a finite search in the unrestricted problem via m≤2N−1. Neither a uniform M nor a uniform r is asserted.

The result says more than that a bounded torso sequence supplies many terminal lengths: it excludes arbitrarily long thin, same-rank nesting chains through actual by-pass closures across successive scales. If a hypothetical minimum is sufficiently large with M fixed, it must have genuine unbounded branching rank in some block, not just a very deep chain of small wrappers above a bounded piece. With the polynomial recurrence one obtains a (weak) necessary growth of r of order log log N for fixed M. Conversely the new bound is conditional: growing rank can make the side subpieces arbitrarily large, and their price jumps are exactly where the ladder cannot yet be applied.

A local form does not require a global rank bound. In any nested chain with bounded side expenses and a bottom piece of bounded parity-pair price, arbitrarily long adjustable nesting, separated by the bounded aligned-rail stretches, is impossible. This is a concrete geometric target for the next pass, where more general branching must be controlled or a path bank must be assembled across sibling pieces.

## 5. Verification and status

[Pass326Control.js](Pass326Control.js) and [receipt](Pass326Control.json): 8,451 repeated-menu residue checks and 749,092 explicit attainable even increments; 378 heterogeneous menu banks with 9,828 exact residue-and-reserve witnesses; 20 aligned-bank arithmetic bounds; 500 nested interval fixtures with 80,089 adjacent-closure intervals and 1,414,561 checked exact seed prices. These are mathematical controls of the new arithmetic and recurrence, not direct verification of the entire SPQR or two-mark physical input. The latter are cited written theorems. The recurrence was evaluated through ranks one to three for skeleton bounds 4,5,8,10,12; its constants are large and no numeric unrestricted ceiling is claimed.

Start heads main ee58141, Mabel ac9416e, Eastern 55ced8d, Clarence 83e9975. No user Codex computation. The unrestricted Erdős #64 conjecture stays open.
