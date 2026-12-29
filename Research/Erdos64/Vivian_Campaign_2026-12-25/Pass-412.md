# Pass 412 — one exceptional turn, clone splitting, and phase-mass payment

29 December 2026 UTC. This strengthens the mixed-phase cycle-bank comparison of [Pass 407](Pass-407.md) and the exact connector multiplicities of [Pass 411](Pass-411.md). The key result is that on any short genuine circuit through at least three large-phase parents, **at most one parent can have non-antipodal contacts**. The other contacts are constrained in their actual cumulative price coordinates, not merely in the number of logical steps. A three-sector splitting argument then bounds distinct connected parent pairs by about six times the population, improving the earlier random-sector factor, and uses Alice's verified local return theorem and the exact two-parent multiplicity eight to give a total linear coefficient 51. In the sector-free small-connector-sum case, comparing two complementary actual cycles forces an exact identity between their dyadic phases and the sum of parent phases. The upper shortfalls of the parent cycles must also pay for the actual connector interval uppers. This supplies a new gap-or-small-price restriction on the connectors themselves. It is an upper-vise restriction, not an unrestricted numerical ceiling.

## 1. Sector-free one-bad-turn theorem

Use genuine marked logical cycles C_i, all vertex-disjoint, in the actual opened atom. Each has at most X>=1 generalized marks, as in Pass 409: whole chosen sign <=3X, and absolute chosen arc sign <=3X+1. Their fixed true chosen lower and upper prices are

    A_i=D_i+j_i,   B_i=2D_i-v_i,
    j_i>=1, v_i>=1, 2j_i+v_i<=3X,

with dyadic D_i>=4. The cycles need not have equal phases and may contain high anchors under the generalized marking there. All fixed slot interiors are private.

Take a bank of genuine connecting paths with distinct contacts on each cycle, private open interiors missing every cycle involved and all other connector interiors, and no reused logical or physical edge. A connector's chosen full interval [w,u] has signed cost <=P, P>=1. Its physical lower w and its full price maximum need not be bounded. Put

    Z=3X+1+P,     K>=4,
    D_* = min_i D_i >16KZ.

Any simple projected circuit through k distinct cycles, 3<=k<=K, consists of true paths and the two distinct contacts at each used parent. One can independently choose either of the two real arcs between those contacts on each parent. These choices lift to genuine simple physical cycles. Let a_i<=A_i/2 denote the shorter chosen-lower arc, b_i=A_i-a_i the longer, and

    delta_i=b_i-a_i,     J=floor((kZ-1)/2).

Each resulting cycle has signed cost <=kZ, so if it avoids dyadics, its actual chosen lower is in [E+1,E+J] for a preceding dyadic E>=4. Call a transition bad if delta_i>J, and good otherwise. Good means the two contacts' cumulative chosen coordinates are within J/2 of antipodal, not necessarily equally spaced in the logical graph.

**Claim.** Every such circuit has at most one bad transition.

Select all long arcs. Write L for its genuine lower and E for its preceding dyadic; L<=E+J. Since k>=3 and b_i>=D_i/2, E>=D_* (L>=3D_*/2). If i is bad, toggling it to the short arc strictly lowers L by more than J. The new lower remains >=4 and, by avoidance, must occupy a lower shell, so

    L-delta_i <= E/2+J,
    delta_i >= E/2+1-J.

Since delta_i<=D_i+j_i and E/4>J+j_i under the phase threshold, dyadic rounding gives D_i>=E/2. Its long arc therefore has lower

    b_i=(D_i+j_i+delta_i)/2 >= E/2+1-J/2.

If there are two bad transitions, these two long arcs alone sum to at least E+2-J. A third parent contributes at least D_*/2>2J; actual connectors have positive lower prices. This forces L>E+J, contradiction. The result applies without sector selection and without any constraint on the total connector price. It does not make the same assertion on a parallel pair of parents, where there may be two bad turns and no third arc to pay.

In the common-phase subcase D_i=D, a circuit of length k>=4 has **no** bad transition. Indeed if it had one, delta_i<=D+j_i and the preceding comparison force E<=2D (since E is a power and D+j_i+J<2D). On the other hand L>=kD/2>=2D, so E=2D and delta_i>=D+1-J. Then L>=kD/2+delta_i/2>2D+J, contradiction. For length three the one-bad statement remains the applicable result.

## 2. Split each parent into three sectors, not random single-sector retention

The one-bad theorem has a direct finite graph consequence. Take one genuine connector representative per distinct unordered pair of q>=2 large-phase cycle nodes, so this simple projection has no loops or parallels. All representative contacts at any cycle are distinct, all supports private, and use the same sign and phase assumptions. Let

    K >= 2 ceil(log_2(3q+1))+1.

At each cycle split its cumulative chosen lower coordinate [0,A_i) into three half-open integer bins of width ceil(A_i/3) (the last may be shorter). Make three *formal* clones of that cycle, one per bin. An edge is assigned to the two clones corresponding to its true contacts. This split graph is a counting device only; its edges are not asserted to be new physical slots or its walks actual cycles.

Two different contacts in one clone have linear coordinate difference <A_i/3 (or <=A_i/3), so their shorter arc has lower at most A_i/3. Thus delta_i>=A_i/3>J for any circuit of length at most K. A turn through one clone is necessarily bad.

Suppose the split graph has a simple cycle of length <=K. In the original projection its image is a closed walk with distinct edges, because each representative edge has exactly one clone realization. If this walk repeats an original node internally, take a shortest nonempty closed segment from an original node back to itself. It has no repeated interior original node, and length at least three: a length-one segment would be a loop, and a length-two segment either repeats an edge or uses a parallel pair, none of which exists in the representative projection. If the image is already simple, use it directly. In this real simple projected circuit all of the interior turns of the selected segment occur at one unchanged clone, so they are bad. There are at least two such interior turns since its length is at least three. Its closure at the repeated original parent may use different clones, but the one-bad theorem forbids the two interior bad transitions regardless. This handles the important issue that a cycle of a split graph may revisit an original parent; no fictitious lift is used.

Consequently the split graph on at most 3q sites has girth >K. By the usual breadth-first count it is 2-degenerate: a subgraph of minimum degree three grows too many distinct sites before radius ceil(log_2(3q+1)), without a short collision. Its number of edges is at most 6q-3, giving the improved bound

    #distinct connected cycle pairs <=6q-3.                (1)

This replaces the random-five-sector bound 25(2q-3) of Pass 407 at the slightly enlarged logarithmic phase threshold. Now use the exact generic two-parent multiplicity eight of [Pass 411](Pass-411.md), and Alice's independently verified same-parent cap three from [Pass 410's addendum](Pass-410-Addendum.md). Provided the bank contacts and interiors satisfy the same genuine privacy conditions, the full count, including return paths to one parent, is at most

    8(6q-3)+3q <=51q                                      (2)

for q>=2; for one parent use three. Here the return count assumes the cycles belong to a maximum packing, as does the parallel-pair multiplicity, and is entirely topological. If both paths and cycles meet the high-minimal low-return hypotheses of Pass 411 Section 2, the pair cap on a pair involving any high-containing cycle is instead five. No common phase or physical price cap enters (1) or (2). The sign and large-phase threshold remains necessary for (1); the local multiplicities are unconditional under their packing hypotheses.

## 3. Local theta obstruction and separated-contact projection

The same sector-free theorem gives a useful geometric diagnostic. Suppose the contacts at every selected parent in a representative bank are separated in cyclic chosen coordinates by more than J_K=floor((KZ-1)/2). A given contact can have at most one good partner for any circuit of length <=K: the antipodal coordinate arc of allowed partners has width at most J_K. Hence at a branch node with three distinct connector contacts at most one of the three contact pairs can be good.

A theta here is three internally vertex-disjoint actual projected paths joining two distinct branch nodes. In a simple projection each of its three pairwise circuits has at least three edges. If the total edge count of the theta is <=K, at each branch at least two of the three possible circuit turns are bad. The two branch sets of bad circuits must intersect. That particular real circuit has two bad transitions, contrary to Section 1. Thus no such short theta exists.

For completeness this yields a second graph-count test when contact separation is available. Take r with 4r+2<=K and (4/3)^r>q. In a breadth-first ball of radius i<=r, fundamental cycles from non-tree edges have length <=2i+1. Two distinct fundamental cycles sharing an edge contain a theta of total length at most 4i+2 (an exterior segment of the second between two contacts of the first is a proper ear to it). Thus the fundamental cycles are edge-disjoint. Their rank is at most one third of the edge count, and the induced connected ball has at most 3(|V|-1)/2 edges. If a subgraph of minimum degree four existed, 4|B_{i-1}|<=2|E(B_i)|<=3|B_i|, giving the impossible exponential growth. The representative projection is therefore 3-degenerate under these thresholds. If it is triangle-free, fundamental cycles have length >=4, so e<=4(|V|-1)/3; use (9/8)^r>q to exclude minimum degree three and obtain 2-degeneracy. The contact separation is real; it cannot be inferred simply from a large original slot price.

Without separation, even ten internally vertex-disjoint paths between two branch nodes of total edge count <=K cannot occur in a simple projection. At each branch split its coordinates into the above three sectors. Of ten paths two have the same ordered pair of sectors at their two ends. The circuit they form has a bad turn at both ends, contradiction. With fewer paths or with contacts shared by several paths this pigeonhole proof does not apply. These restrictions describe actual short topology of the parent bank, not a complete high-connectivity theorem.

## 4. Exact dyadic phase mass if the connector sum is small

Return to any genuine circuit of k distinct parents, 3<=k<=K, with the assumptions of Section 1, but no sector or separation requirement. Write W for the sum of the connectors' chosen lowers and U_Q for the sum of their chosen uppers. Assume now the additional small-sum condition

    2W + sum_i j_i + 2J < D_*/2.                          (3)

For instance W<=D_*/8 suffices under D_*>16KZ, since sum j_i<=3Xk/2 and 2J<kZ. This assumption is on the actual chosen interval lowers of the connectors, not on their full price menus.

Take the all-long and all-short actual cycles. By Section 1, at least k-1>=2 of the parents have delta_i<=J, so their short arcs already contribute at least D_*-J; the all-short lower exceeds D_*/2. Both cycles thus have preceding dyadics E_+,E_- divisible by D_*/2. Their true chosen lower sum is exactly

    L_+ + L_- = sum_i(D_i+j_i) + 2W.

Write L_±=E_±+e_± with 1<=e_±<=J. Each D_i is divisible by D_*; consequently

    E_+ + E_- - sum_i D_i
       = sum_i j_i + 2W - e_+ - e_-

is a multiple of D_*/2 of magnitude strictly below D_*/2 by (3). It is zero. We obtain the exact phase-mass identity

    sum_i D_i = E_+ + E_-.                               (4)

If every transition is good, toggle long arcs to short one at a time. Every change is <=J and every resulting lower stays above D_*/2. The allowable dyadic shells at powers >=D_*/2 have separation greater than J, so all choices remain in one shell, E_+=E_-. Hence the sum of the parent phases is itself a dyadic; also sum delta_i<=J. If exactly one bad transition occurs, the two extreme lowers differ by more than J, so E_+>E_-; the phase sum is exactly the sum of two **different** dyadics. In general its binary expansion has at most two ones.

As a consequence, a short circuit with small connector sum cannot use three or more distinct parent phases whose occupied exponent levels are mutually separated by at least ceil(log_2(K+1)). Indeed multiplicity of each phase is <=K, so its positive binary contribution lies entirely in its own disjoint block of exponent positions; three occupied blocks give at least three ones in the sum. In the special case of pairwise distinct phases, ordinary binary addition gives k ones and this is already impossible without any spacing condition. For a common-phase circuit of length at least four, Section 1 gives all good turns, hence k itself must be a power of two. These are exact price constraints on actual arc choices, not a conclusion that a projected dyadic circuit automatically lifts.

## 5. The parent upper shortfalls pay the whole connector interval

There is a stronger price consequence of (4). The sum of the upper prices on the two actual complementary cycles is

    U_+ + U_- = sum_i(2D_i-v_i) + 2 U_Q.

By dyadic avoidance U_±<=2E_±-1. Insert (4) and cancel the exact parent phase sum. This proves

    2 U_Q <= sum_i v_i-2,
    in particular U_Q <= k(3X-2)/2 -1.                   (5)

This is a bound on the **sum of chosen actual connector uppers**, not just on their lowers or their signed costs. The constant P disappears from the payment bound; it was needed only to set the shell-width threshold for the comparison. The two complementary cycles may share their connector paths; the proof compares their inequalities as numbers and does not claim joint vertex-disjointness.

For example consider a simple projection on q large-phase cycle nodes in which every chosen connector lower is in the medium window

    ceil((3X-2)/2) <= w <= D_*/(8K).

For any circuit of length 3<=k<=K its actual connector sum satisfies (3), but U_Q>=W>=k(3X-2)/2 contradicts (5). Thus this medium-window simple graph has girth >K **without sector splitting**. With K>=2ceil(log_2(q+1))+1 it is 2-degenerate. If the original private bank has parallel connectors use one representative per pair and apply the eight-connector cap of Pass 411; under that packing premise their total number is at most 8(2q-3). The medium-window restriction is not a statement about arbitrary large chosen connector lowers outside it.

## 6. The full-menu escape on a cheap circuit lives in a genuine connector

Assume (3) and keep the actual chosen all-long cycle above, with preceding power E=E_+>=D_* and chosen lower and upper [E+e,2E-v'], e,v'>=1. Its sign <=kZ gives 2e+v'<=kZ, so the chosen total width is

    E-e-v' >= E-kZ.

A connector j's own chosen width u_j-w_j is at most U_Q<=k(3X-2)/2-1<kZ/2 by (5). The chosen width of the other actual constituents of this cycle is therefore

    W_other >= D_* - 3kZ/2 > D_*/2.

The full actual connector menu may offer values outside its chosen interval. No full option can lie in

    [u_j+v', u_j+v'+W_other],

since adding the independently available chosen interval on the other constituents would hit 2E. If the connector has any full option beyond u_j+v'-1, there must be a genuine consecutive gap of length at least W_other+2>D_*/2 in its true menu, with earlier positive price at most u_j+v'-1<3kZ/2. Hence one of the following holds for each connector of the circuit:

* its full true maximum is at most 3kZ/2;
* its full true menu has a successive gap >D_*/2, whose earlier positive price is <3kZ/2.

If it is a genuine logical path with full through menu the independent sum of its actual slot menus, the latter gap is inherited by at least one actual slot: the maximum successive gap of an independent finite sum is at most the maximum factor gap. The same applies to a proper child in an active slot's chain, because actual fixed unit joins do not alter gaps. This is an actual large-gap witness **on a connector outside the packed cycle supports**, not a count of internal cycles inside a huge slot.

Under a fixed relative-gap bound R (consecutive gap <=R times its earlier price), if also D_*>3 R K Z, then the latter alternative is impossible and full connector maxima on the cheap circuit are bounded by 3kZ/2. The relative-gap assumption on genuine individual slot menus transfers to the independent sum by moving an actual nonmaximal coordinate to its next value. In the gap-free case retain the escape alternative. Do not substitute the earlier polynomial-in-M upper price bound as a fixed relative ratio.

The parent phase-mass constraint and upper-shortfall payment thus narrow both the moderate chosen-price and enormous hidden-maximum regimes for any real short circuit with cheap chosen connectors. They do not guarantee a circuit with (3) exists in an arbitrary sparse high-degree obstruction.

## 7. Controls and next target

The [standalone controls](Pass412Control.js) and [receipt](Pass412Control.json) independently exercise the mixed-phase one-bad-turn inequality, exact phase sums and complementary upper payment on arbitrary numerical interval fixtures (including thousands of avoiding cases), the forbidden connector annulus, projection of clone cycles back to simple original cycles, and the two-bad-turn theta obstruction. The contact splitting proof used actual simple projected paths and a shortest closed segment; a clone's repeated original vertex was deliberately not counted as a separate physical visit. No new Lean verification or actual minimizing counterexample census is claimed.

The concrete remaining task is to force a sufficiently large bank of real paths through minimally packed cycles with either a short mixed-phase circuit, a compatible dense two-track band, or connector sums in the new payable window. The new bound 51q and phase-mass conditions make the boundary substantially more restrictive without assuming a common phase. Neither the packing cardinality, the high degree surplus, nor the global maximum logical circumference has been capped. **The unrestricted ceiling remains open.**

Branch heads unchanged at start: Mabel 109dba4; Eastern old 55ced8d, Eastern unification fb78a85 (written 28/15 full-minimum density, not yet transferred to a first singleton failure); Clarence 83e9975.
