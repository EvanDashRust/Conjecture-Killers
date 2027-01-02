# Pass 983 — Leviathan: simultaneous spoke folds yield an exact forbidden-phase system

Passes 981–982 produce ordinary complementary poles with a common defect q. Mabel's newly published [path-star result](https://github.com/EvanDashRust/Conjecture-Killers/blob/183f2213e1f34dd7067d42e2abe523aa5914585d/Research/Erdos64/work/mabel_ii/expansion/path_star.md) additionally forces a linear supply of high-ratio original arms in the guarded complete-star regime. Here we use the actual high rigid hub and its good spoke labels from 975/981 to make many **simultaneous** strictly smaller comparisons. This is a finite minimum-order result, independent of the signed-path estimates. It is not a universal chain ceiling.

## 1. Select linearly many genuine repair labels without a degree cap

Let H be the true one-defect minimum with its actual bivalent q. Use the actual disjoint good two-terminal slots V_i at hub x with their distinct other endpoints w_i as in 981. Each open support is nonempty, disjoint from every other, full off its two labels and q-free. Each deletes at most two original x-incidences. By 981,
    
    deg_(H-open(V_i))(w_i)=2.

Assume w_i is not joined directly to x in the exterior (as holds for the nonroot good rigid slots of 975 with minimum >1). Let N_i be its two actual surviving neighbours. They are distinct, neither is x, and neither belongs to the open support of a different slot, by the true two-contact property.

First discard any marked label adjacent to q (at most two). Also discard labels adjacent, via N_i, to an ordinary degree-three neighbour of x. If there are b such distinct neighbours of x, this discards at most 2b additional labels. At every other potential common neighbour t of the labels define the capacity

    c_t=deg_H(t)-2-1_{xt is an actual edge} >=1.

For the remaining m eligible labels, greedily select an inclusion-maximal set S such that no two selected labels are adjacent, and

    #{w in S: t in N_w} <= c_t

at every t. Every selected mark has two actual neighbours. An omitted mark is either adjacent to a selected mark, or blocked by a saturated capacity. The former accounts for at most 2|S| marks. At a saturated t the total number of eligible neighbours is at most deg_H(t)-1_{xt edge}=c_t+2, so at most two omitted marks can be charged there. There are at most 2|S| saturated neighbours (positive capacity, two incidences per selected mark). Thus

    m <= 7|S|.

This uses actual degree of the ordinary neighbour, not a bound on it. In the good internal rigid labels of 975, b<=4: if t is an actual common residual neighbour of x,w_i, then t belongs to the rigid body (w_i is not a root port). If t were internal to a physical slot and adjacent to both labels, that slot would be precisely V_i, contrary to t being a residual neighbour. Thus t is a retained skeleton vertex with a bare x,t slot. Every good x-slot has minimum >1, and at most four x-slots are contaminated in 975. Discard the at most two root labels before this argument. In this guarded rigid setting there is therefore a selected family of size at least (number of good slots - 12)/7. No assertion that all its selected slots are bounded-ratio is needed.

## 2. Every assignment of two different edits is admissible

Form the fixed physical exterior F by deleting exactly the open supports of the slots selected in S. For each w in S make one of the following repairs, independently.

* Phase 1: keep w and insert the actual edge xw.
* Phase 0: identify w with x, reducing duplicate edges to one.

We prove every complete assignment produces a strictly smaller simple admissible graph. The selected w are independent and none is directly adjacent to x in F, so there is no loop or duplicate new shortcut at an unmerged w. Such a w has degree three after its repair. A nonselected ordinary site t retains all its original incidences except for duplicates caused by merging selected neighbours. If k such neighbours are folded, its degree loss is max(0,k-1) when xt is absent, and k when xt is present. The capacity c_t ensures its degree remains at least three; q was excluded from all selected neighbour sets and remains bivalent. Thus a high-multiplicity common neighbour does not in itself prohibit simultaneous folding.

At x, when |S|<=2 the retained original degree is at least 13-4>=3 (the high hub setting of 979/981). When |S|>=3, three edge repairs already give degree three. If at least two labels are folded, their distinct unordered pairs N_i have union of size at least three: equal pairs would form a physical C4 before any deletion. Their neighbours are outside S, so remain distinct after every fold. In the remaining case exactly one folded label contributes two neighbours and at least two edge repairs contribute distinct others. In all cases x stays full. No ordinary site other than x and the selected w had any incidence to a removed open support.

There is a strict order decrease because at least one nonempty open support was deleted; no fresh site is inserted. We require S nonempty. True minimum therefore forces a dyadic cycle in **every** assignment. The comparison graphs need not be connected. This proof only invokes numerical minimum in the original H, not a false minimum hypothesis on the two-defect graph O_i.

## 3. Exact multi-label path clauses

Give x fixed phase 0. In F consider all actual simple paths P with distinct ends a,b in {x} union S, with x never internal. Let I(P) be the set of selected labels internal to P. For a complete assignment f:S->{0,1}, the repaired graph has a forbidden cycle if and only if at least one such path satisfies

    f(w)=1 for every w in I(P),
    |P| + f(a)+f(b) = 2^j,   j>=2,    f(x)=0.              (1)

For the forward direction any forbidden cycle must contain the repaired x (a cycle avoiding it is an old subgraph of H). Remove that vertex from the cycle, interpreting the two end incidences as follows. A synthetic edge to a retained w supplies a unit lead. An edge from a folded label or the original x supplies a zero lead, with its original endpoint. If a duplicate arose at a common neighbour, choose any available original preimage for the edge. When both original endpoints coincide and both leads cost zero, the reconstructed old cycle would itself be dyadic, impossible. Thus choose distinct actual labels, and lift the intervening simple path to F. No folded label can occur internally, and the length is precisely (1). No selection of multiple incompatible actual passages is involved.

Conversely (1) constructs a simple cycle: the internal sites are all retained, neither x nor any folded label is internal, and each endpoint is either collapsed to x or joined to it by its one new edge. The condition 2^j>=4 avoids the degeneracies of loops or two-edge closed walks. This equivalence uses the absence of power cycles in the original H. It works with shared neighbours and repeated incidence owners.

For every path and every endpoint phase combination yielding (1), introduce the exact clause

    (a differs from its prescribed phase) OR
    (b differs from its prescribed phase) OR
    (some w in I(P) is folded).

The x literal is fixed and can be omitted. The conjunction of these clauses is **unsatisfiable**. Indeed any satisfying assignment would by (1) give a strictly smaller admissible dyadic-free physical graph. This is an exact common-exterior feasibility system, not merely one forced dyadic witness per shortening.

A useful cheaper relaxation is to discard the internal-label condition, keeping only the binary or unary endpoint clauses. The resulting formula is still unsatisfiable (a stronger formula); its contradiction can be exhibited as an ordinary two-literal implication certificate. This binary test may include paths unusable in a particular assignment and is not equivalent to the physical system. When I(P) is empty the two clauses coincide. In particular the all-fold assignment alone forces a naked power path in F avoiding **all** selected labels internally; it cannot use an open selected slot or the actual x internally.

For pairs a,b outside x the three possible phase types forbid 00, 01/10, or 11 respectively when the corresponding actual length is a power, power minus one, or power minus two. No assertion that the powers are equal is required. A possible next exact finite test is an implication certificate with every contributing physical path retained, followed by checking the full internal-label clauses.

## 4. Consequences for the original extreme menus

For a path of length p with ends in S, the independent actual original spoke traversals through x close it to an original simple cycle. Denote their actual through price sets by A_a,A_b. Thus, whenever p=2^j-s at s in {0,1,2},

    (A_a+A_b) ∩ {2^k-2^j+s : k>=2} = empty.              (2)

The same assertion with A_x={0} holds when one endpoint is x. Its path uses neither x internally nor any selected open support. In particular the next dyadic excludes 2^j+s from the original actual sumset. Each path witness is separately physical, even when internal labels of different witnesses overlap. If all three phases happen to be witnessed at the same dyadic on a pair, (2) excludes three consecutive original sum prices. But (1) does not force this alignment, and the implication certificate alone is not a simultaneous route packing.

These are new coupled constraints on an actual fixed exterior, including a linear-size family of physical edits in the expensive rigid star. They leave the extreme high-ratio arms of Mabel's latest theorem possible; we have not shown the required path clauses are satisfiable under dyadic avoidance or found a contradiction with (2). No bound on the total order, maximum degree or unknown N is supplied. Pass 804 uniformity is not used by the finite proof. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass983.js) and [receipt](check_pass983.txt) compare literal simultaneous quotients with (1) in all enumerated dyadic-free residual fixtures, including duplicate-neighbour cases, and test the degree-capacity selection. The fixtures are not asserted to be true minima.
