# The circumference is at most the maximum degree times a subpower in the short-deletion regime

2 January 2027 UTC. A comparison for the **whole circumference**. We use [the two-path clock](shared_two_track_clock.md) for the logical diameter, [cheap advances on a chain](shared_advances.md) for the passage back to the full price, and [the cycle estimate](expander_puncture_width.md#1-result) at minimum lifts only. No bound on maximum degree is assumed. The main additional hypothesis concerns survival of originally short distances after deletion.

## 1. Statement and inputs

Let G be 2-connected, simple and dyadic-free, of order \(n\le2N\) with the strict numerical comparison below N and minimum degree at least three. Alternatively G may be a least one-defect example of order N with an actual bivalent. Use the second regime of [the finite puncture alternative](puncture_local.md#2-two-regimes), so originally subpower distances stay subpower after deletion of any subpower set whenever finite.

Use the physical, rank, local two-contact and geometric inputs of [the ordinary cycle argument](shared_ordinary_cycle.md), now replacing the subpower degree assumption by this deletion hypothesis. Use [the cycle degree and diameter test](expander_puncture_width.md#1-result) with its stated inputs in this regime, [the ordinary nonplain calculation](shared_advances.md), [the linear count of true terminal prices](../../astra63/linear_terminal_unbounded.md#1-statement), [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) and [the physical mixed ladder count](../../astra63/mixed_aligned.md#counting-lemma). Then with \(p=\operatorname{circ}(G)\) and \(\Delta=\Delta(G)\),
\[
                             \boxed{p\le (1+\Delta)n^{o(1)}.}    \tag{1}
\]
In particular a failure by a fixed positive power in the ordinary minimum yields a polynomial angular geodesic after deleting a connected subpower set on a subsequence, with the lobe convention in §6. We do not assume such geodesics absent for an unrestricted conclusion. Nor does (1) give an order ceiling.

There is a separate logical comparison on the way to (1). It does not use the cycle degree and diameter test or the estimates for square-root gaps. The descent in it requires neither a physical detour margin nor a hypothesis on the interval width of a raw body.

## 2. The logical circumference to be paid

Use the [two-cut tree](shared_ordinary_cycle.md#2-a-tree-of-two-terminal-pieces) of G and, separately, the ordinary derivations of all genuine strict-order bodies in G with full internal stars and true exterior bypass. In the bivalent case we need only the latter, with no bivalent lying in a tested open interior. Define B as the maximum of three and every logical circumference in these tests, including any marker of the ordinary rigid occurrences. All ties, possible derivations and placements can be included.

Every 3-connected node in this list has subpower weighted diameter.

* At a tree node this is exactly [the unrooted calculation](shared_ordinary_cycle.md#3-no-large-circumference-at-a-3-connected-node) up to the diameter conclusion. Its only use of the degree bound before that conclusion was to ensure short surviving distances after two losses. Those are given here. No comparison on a large physical slot is made by using its minimum and short unit pair.
* At a genuine ordinary occurrence this is [the rooted calculation](shared_advances.md#1-physical-setting). In particular the exterior at the marker is genuine and can be taken at its true minimum.

All nonmarker minima, marker bypass minima, and cheap unit pairs in strict slots have a common subpower price bound s, enlarging s as necessary. There is an actual lift of each logical circuit at these minima. Its ambient G-diameter is subpower by the diameter of the node and the individual weight bound, and its order is at least the number of circuit links. If \(B\) grows as a fixed power of n on a subsequence, apply the cycle degree and diameter test to an attaining node. This gives, including also the trivial subpower case,
\[
                               B\le(1+\Delta)n^{o(1)}.           \tag{2}
\]
Uniformity over all nodes follows by selecting a violating sequence of nodes if necessary. In the remaining sections we prove
\[
                                      p\le Bn^{o(1)}              \tag{3}
\]
using the short diameters and inexpensive slot tests, independently of (2).

## 3. Entering a large ordinary body

Suppose \(p\ge Bn^\sigma\) for some fixed \(\sigma>0\). We claim there is a strict-order ordinary body of maximum at least \(p n^{-o(1)}\) with a genuine exterior in G.

First use the minimum-degree-three case. At the [weighted tree center](shared_ordinary_cycle.md#4-a-small-side-orientation-before-comparing-orders) orient the tree outwards and take a longest physical cycle C, descending to the first node where it really crosses on a node circuit. Every crossed slot is traversed at its true maximum. The number of links is at most B. A side with a unit maximum can simply be fixed at cost one.

For a crossed nonunit expansion with closed order strictly below N, take the connected open component used by C. It has full interior stars and precisely the two indicated exterior contacts. Its maximum t is the selected maximum of the expansion. Its through menu has minimum at most s by the parity argument at that component, a unit pair by the ordinary block-chain test and at least \(c t\) **excess cardinality** for one fixed \(c>0\) by [the linear count](../../astra63/linear_terminal_unbounded.md#1-statement). Indeed the comparison including its poles has at most two low vertices. The unit covers bounded values of t, and every pole path there is a proper passage. The same facts hold when that expansion also offers a direct edge, since we are using just the chosen open component.

Call the other nonunit expansions large-order for this paragraph only. There are at most three of these among the outgoing slots of one node at large n, since each uses at least \(N-2\) private open sites. If C spends a positive fraction of p on the strict nonunit expansions then one of them has maximum \(\gtrsim p\). Otherwise assume along a subsequence that the greatest of these maxima is \(o(p)\). Set all large-order expansions at minima. The fixed total with **every** slot at its chosen minimum is at most \(sB=o(p)\). The sum W of widths of the translated strict menus, taking their integer hulls, equals their summed maxima minus the corresponding minimum charge. It is \(\gtrsim p\), and their summed excess K is \(\gtrsim p\) too. Each menu has a unit pair. By [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) the endpoint costs are at most \(12\max t\cdot W/K=o(p)\). There is then an available dyadic length on this single circuit. This is impossible.

If the strict terms do not carry a fixed positive fraction, one large-order term carries \(\gtrsim p\). Descend into that occurrence on C and repeat on its projected pole path. The path uses at most B links by adjoining the incoming marker. This time close **all** choices by one true exterior route of cost at most s at this incoming side, by [the parity test](shared_ordinary_cycle.md#2-a-tree-of-two-terminal-pieces). It misses the open sites and uses no edge of that side. All crossed slots on the path still maximize since they are on the original C, irrespective of which exterior is now chosen for the sumset test. So the same interpolation applies with this extra s. The positive-fraction argument can use subsequences at each step, keeping a fixed positive fraction on the selected subsequence. At most seven further edges of descent are needed to have strict order by the tree center bound. Thus a strict component of maximum \(\gtrsim p\) is obtained.

That component has at most s nonbridge blocks and bridges in series, by its minimum. Off-chain attachments would contradict the strict one-joint comparison, and every nonbridge block has just two bivalent terminals since otherwise it too would contradict the comparison. Some nonbridge body has terminal maximum \(p n^{-o(1)}\). Its exterior is real, using the other portions of the chain and the opposing route.

In the case of a least one-defect G with one bivalent remove that bivalent. Its neighbors x,y give an ordinary chain of strict order as in [the one-defect reduction](shared_subpower_cycle.md#4-at-the-least-one-defect-order). Their distance after deletion is subpower by the short-deletion assumption, so only subpower many blocks occur. If the longest cycle used the bivalent, take a largest-price block on the remaining x,y path. Otherwise the cycle stays inside one block, where a path between the two chain sites can retain at least half of it by two disjoint approaches, stopping at distinct first hits and allowing trivial approaches. Either way there is the required ordinary body, with a true exterior through the original bivalent.

## 4. A frontier of small terms in a maximizing traversal

In the current ordinary body let m denote its through maximum. Initially, and after each of the boundedly many repetitions below,
\[
                        p\ge m\ge p n^{-o(1)} .
\]
The upper bound comes from its true exterior in G. Choose a true maximizing route and its tree of visited ordinary bodies. Each body visit is a complete traversal maximizing at its own poles. Its actual length is the sum of the child lengths and its own bare edges and joins. These payments are disjoint in edges. Every root-to-leaf chain has only \(n^{o(1)}\) nonplain steps by [the advance test](shared_advances.md#4-three-nearby-phases-at-a-power-spacing). The number of children at a node is at most \(Bs\), since there are at most B slots and the minimum of a series string uses all its children. Increase s by a constant as needed. Likewise the actual payment at a node outside its visited children is at most \(O(Bs)\). At a plain step it is exactly two.

Fix \(0<\eta<\sigma/4\). Stop the tree on first reaching a node of maximum through \(m n^{-\eta}\). Call these the frontier bodies. Every other node above them will be called large in **price**, counting the current root. The large nodes with a nonplain outgoing step are at most \(n^{\eta+o(1)}\). Indeed group them according to the number of nonplain steps strictly above them. This has subpower many values. Within a group the nodes are incomparable, so their disjoint chosen sections each cost more than \(m n^{-\eta}\) on the one maximizing path. Every leaf of the original full tree costs at most \(O(Bs)<m n^{-\eta}\), so it cannot itself be large.

The frontier count is \(O(Bs n^{\eta+o(1)})\). For example suppress each plain one-child step in the large tree and count the remaining child edges. The number of maximal runs of plain steps above the frontier is only \(n^{\eta+o(1)}\). Each ends immediately before a different large nonplain node, or its last plain node is a leaf of the large tree. Such last nodes in the second case are incomparable, so there are at most \(n^\eta\) of them. This distinction avoids paying the possibly large B per plain run.

All nonplain payments above the frontier and the cost of the frontier minima together are
\[
                     O(Bs^2 n^{\eta+o(1)})=o(m).
\]
If the total plain payment were at most \(m/100\), keep the choices above the frontier fixed on the maximizing route. Vary just the frontier bodies independently, closing by the real exterior of the current root at cost at most s. The frontier maxima have sum at least \(0.98m\), and every one is at most \(m n^{-\eta}\). As in §3 they supply linear excess at their actual maxima and have unit pairs. The total diameter of the translated menus is at least \(0.97m\) and the endpoint costs in uneven addition are \(o(m)\). The fixed price including their minima is at most \(m/100+o(m)\). Thus a dyadic between \(m/8\) and \(m/2\) is available on one real cycle. This contradiction requires no independent payment between nested nodes.

Hence one genuine plain run has length at least \(m n^{-\eta-o(1)}\). This holds for every sufficiently small fixed \(\eta\) on the **same** full maximizing tree. In particular its longest plain run has length \(p n^{-o(1)}\), by taking fixed exponents arbitrarily small.

## 5. Real disjoint opposite branches exhaust the order

Apply [the mixed ladder count](../../astra63/mixed_aligned.md#counting-lemma) on that run of length l. As in [the smaller-body selection](shared_body_width.md#5-an-early-run-moves-the-comparison-inside-a-much-smaller-body), at least \(l/20\) different opposing branches have maximum at least \(l/128\). The reason is the genuine even power option in each nonunit alternative, by the fresh bivalent closure of its inner chain. Two different such options close with the two segments of unit leads to a single physical cycle. The openings on the opposing branches have disjoint open interiors.

Use one with smallest open order. At most s ordinary chain members occur there by short rank. Thus one genuine child body has maximum at least \(l/(256s)=p n^{-o(1)}\), and its order, including its two poles, is at most \(20/l\) times the current order. Its exterior and all earlier short-diameter and reference properties are true in G. Repeat §§4–5 with this body, taking just one such continuation each time. Since \(p\ge n^\sigma\), each order drop is by at least \(n^{\sigma/2}\) eventually, even after any fixed number of successive choices. Taking at most \(\lceil3/\sigma\rceil+2\) steps is impossible. This proves (3), and (2) proves (1).

## 6. Consequences for minima

For a globally ordinary minimum G with no polynomial angular turn after a connected subpower puncture, the [finite metric lemma](puncture_local.md#1-a-finite-metric-statement) gives the required short-deletion property. At a cutvertex use the [two minimum lobes](shared_ordinary_cycle.md#6-ordinary-minima-with-and-without-a-cutvertex), each having exactly one bivalent. The short-deletion assumption passes to each lobe. A simple path joining lobe sites cannot use the other lobe internally, and this remains true after any further deletion. Thus the same G conclusion holds, taking the larger circumference of its two lobes. No 2-connectivity of an unrestricted ordinary minimum has been assumed here.

In particular outside the short-deletion regime, a power failure \(p\ge(1+\Delta)n^\sigma\) points to the actual polynomial turn and the [large private menu test](radial_time_menus.md) on its additional inputs. This transfer requires no initial hypothesis on width relative to circumference. It does not exclude a concentration of degree on the scale of the circumference.

[Controls](shared_linear_cycle_check.py) and [receipt](shared_linear_cycle_check.txt) check the frontier budgets, lengths of plain runs and the power margins with uneven lists.
