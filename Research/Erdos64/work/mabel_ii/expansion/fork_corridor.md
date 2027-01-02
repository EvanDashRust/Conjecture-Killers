# Many large rival slots at a common scale and with small intervening cost

2 January 2027 UTC. The [binary rank test](fork_rank.md) keeps two downward choices. For a different consequence, charge the relative maximum of the competing raw on **one** ray, then group by relative price before using any shifts. This gives a necessary configuration involving whole terminal sets on one physical derivation. It includes an order requirement at each selected rival, and uses both contacts of a genuine three-edge cut. We use the strict ordinary decomposition and the finite three-edge inputs of the rank test.

## 1. A finite form

Take a strict ordinary body with V physical vertices, top terminal maximum P, and slot-count exponent B of [the finite test](fork_rank.md#1-two-quantities-on-a-finite-derivation). Use
\[
     D=\ln V/\ln(2P),\qquad
     b=2\lceil B\rceil+2,\qquad q=2b+2,\qquad 1\le U\le V .
\]
Use natural logarithms. Pick \(0<\delta\le1/4\). Put
\[
                      E=\frac{\ln(V/U)}{\ln(2P)}-q-12 .
\]
If \(E>0\), some descent in the derivation has a list with **at least** \(c\delta^2 E\) entries for an absolute constant \(c>0\). At each entry it continues into a child i of price \(p_i>p/2\), where p is that parent's true maximum. At a rigid opening the rival slot g is the unique one excluded together with the chosen slot by the marker cut. At a parallel decision it is the other alternative.

For one integer \(s\ge1\), the following hold.

* The **whole rival maxima** \(p_g\) all lie in \([s,(1+\delta)s]\). Every listed g contains a genuine raw child of order at least U. Those child interiors are pairwise disjoint.
* We may retain the same lifted choices on one path from an initial port to a free end which traverses every listed rival at its maximum. The descent continues into the indicated child after passing the rival. No simultaneous cycle visit to the entire list is required.
* There are strictly increasing integer coordinates \(x_i\) in list order of total span through \(\delta s\). For every two listed positions \(i<j\) the **entire** sum
\[
                   A_{g_i}+A_{g_j}+x_j-x_i                     \tag{1}
\]
is realized by simple physical cycles, where each A is the actual menu of its slot. The coordinates involve no shift at either rival. For each pair the supports of its two choices are compatible on a single cycle. Different pairs are tested separately.

The notation \(s\ge1\) accommodates a short finite list. At any growing list size s necessarily diverges since the coordinates are distinct. Section 4 gives the stronger estimate for the price of the large-order child in each slot.

## 2. Weighted branching on a tree truncated by physical order

Keep only the raw occurrences of order at least U. This is a rooted tree containing the original root, since occurrence order decreases strictly on descent. At a retained parent v write
\[
                  W_v=\sum_{i\ {\rm retained\ child}}(p_i/p)^q .
\]
Pay at v its own uncovered sites and the **entire mass of all discarded immediate subtrees**. There are at most \(p(2p)^B\) children by the bound on each serial list and on the number of slots. Thus by [the same pricing of uncovered sites](fork_rank.md#3-charging-just-the-necessary-exceptions) the total cost at v is at most \(3U p^q\), with overcount allowed.

Assign each child probability weight \((p_i/p)^q/\max(1,W_v)\). It sums to at most one. Let
\[
                    A=\max_{\rm ray}\sum_v (\ln W_v)_+,
\]
using zero for the term at a leaf. At a fixed depth the retained nodes have total \(p_v^q\) at most \(P^q\exp(A)\) by multiplying these weights. Thus \(V\le3 U P^{q+1}\exp(A)\).

Take a maximizing ray. At nodes with no child above half, \(W_v\le1\) by [the slot moment](fork_rank.md#2-finite-inequality). At every node \(W_v\le 2\), even if the heaviest retained child has lower price than a discarded one. Indeed whenever there is a retained child above half, all contributions except those in its possible rival slot sum to at most one by exactly the same calculation. The rival slot itself contributes at most one by serial additivity. On this ray a move to a child through half price occurs at most \(\log_2 P\) times. Omit them. For the remaining steps let \(m_v\) be the largest maximum of a retained child in the rival slot, taking zero for an absent competitor. Then
\[
       (\ln W_v)_+\le (W_v-1)_+
          \le \sum_{i\ {\rm retained\ in}\ g}(p_i/p)^q
          \le (m_v/p)^{q-1}\le(p_g/p)^{q-1}.                    \tag{2}
\]
The sum of the first term over the remaining steps is at least \(\ln(V/U)- (q+2)\ln(2P)-\ln 3\). No cost for all possible descent rays was taken.

## 3. Coordinates that do not charge an extra approach

At every step along the chosen ray fix one real parent traversal through the indicated child, leaving the particular child price free. Let u be its cost **outside** that child, \(F_v\) the accumulated sum of earlier such u. At a step with child i, \(1\le u\le p-p_i\). Choose the following reference when (2) is used with a positive rival.

In a rigid step denote the chosen slot by f. The cut e,f,g has its two shores, each a singleton or 2-connected with the three distinct contacts, as in [the ordinary cut description](../../astra63/general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). In each nonsingleton shore use a simple path from the e contact to the f contact **through the g contact**. It exists by two disjoint first approaches, or by the two-fan lemma. Restore each link by a fixed physical traversal. Use the trivial path at a singleton. Connect across f including the actual flanks to the chosen child. Thus u includes both whole side paths and the flanks. In a parallel decision the two side paths are trivial and u includes the flanks, with their two true outer leads.

Let d be the sum of the lengths from the e contacts up to the g contacts on those paths. The upper passage through g is available at all prices \(A_g+d\). The outside closure at the chosen child through the suffixes and flanks has prices \(A_g+u-d\). In particular the two contacts are reached **on the reference paths themselves**. In the notation of [the cap argument](../../astra63/general_pole_geometry.md#bounded-advance-positions-on-a-clock) the extra approach cost there can be set to zero. The disjoint shores, the cut directions and the real flanks ensure that this closure uses no interior of the child. An identification costs zero and needs no repeated visit.

Put \(x_v=F_v+d\). For two such steps in ray order, open the later passage to the earlier child by all the fixed intermediate movements, then close with the earlier outside closure. Costs add to (1) exactly. The physical construction proves simplicity at each substitution, without requiring a terminal passage through two incompatible slots in the same opening. The \(x_v\)'s lie in successive closed intervals \([F_v,F_v+u]\), so at most two coincide. A free path visiting **all** the selected rival maxima, on a separate choice, is supplied by [the one-way crossing](fork_rank.md#4-independent-test-of-the-rank-by-a-single-long-path). That path need not use the reference tracks of (1).

### Two distinct rails for the free path

There is a strengthening of the last construction in this exact setting. At each selected cut the suffix from the g contact to the entering port of the chosen child has length at least one on **both** sides. In a nonsingleton shore the contacts of g and f are distinct. In a singleton shore the corresponding f contact is the incoming marker port. Its unexpanded degree in the body is two, so a nonbare slot uses a real lead into the child chain there. A parallel step has its two leads explicitly. Thus \(d\le u-2\) and the selected coordinates are strictly increasing without thinning.

The fixed tracks through the nested chosen slots form two disjoint paths by concatenation toward the deepest child, orienting at each new pair according to the arriving tracks. Each pair of rival tips is strictly later on **both** paths than every preceding pair, by the positive suffixes. Each rival is private off its own two tips. For any nonempty sublist one can therefore use its successive rivals as crossings on one simple path, following the intervening segments on alternating rails. All choices in those rival menus remain independent on that free path. A last contact of one segment is used just once in concatenating to the next. This is a path with free ends. The cycle calculation (1) uses just two crossings and both rail segments.

If abstract coordinate data permit stationary tips on one rail, even strict increase of **the summed coordinate** would not suffice for this extra conclusion. Two successive crossings with the same left tip, the second farther down the right rail, give a repeated left tip when crossing first from the left and then back. The controls include these degenerate pairs for the cycle identity only, with a separate strictly ordered sublist for the free path.

## 4. Select one bounded spread of positions

Omit steps with \(m_v<p^{1-2/(q-1)}\), losing at most \(\sum_{p\ge1}p^{-2}<2\) by (2) and strict decrease. The remaining steps still pay at least \(E\ln(2P)\). On each the large-order rival child realizing \(m_v\) has maximum at least
\[
                        p^{1-2/(q-1)}\ge p_g^{1-2/(q-1)}.       \tag{3}
\]
One may use any larger integer q than stated in §1, redefining E accordingly.

Let M be the largest list size in §1 including (3). Group by dyadic parent bands \([a,2a)\). Within one, all coordinates are in an interval of length at most \(2a\), since the sum of advances in this band is at most the entering price. Use rival price bands \([t,2t)\) with \(t=a/2^j,\ j\ge0\), down to \(t=1\). Subdivide a rival band into intervals of length \(\delta t\) and its coordinate range into intervals of the same length. At most \(8\cdot 2^j/\delta^2\) cells are used, taking either endpoint convention consistently. Inside a cell retain one step per different coordinate. Use the least whole rival maximum there for s. This gives an admissible list since \(s\ge t\), so the original cell holds at most \(2M\) steps. By (2) the total charge in a parent band is at most
\[
            16M\delta^{-2}\sum_{j\ge0}
                          2^j\min(1,2^{1-j})^{q-1}
                        \le 80 M\delta^{-2}.
\]
There are at most \(\ln(2P)/\ln2\) parent bands. Thus one may take \(c=1/200\). This grouping has just one logarithm in P. No density premise on A was used.

## 5. What an escape at a growing physical order entails

Consider a sequence with \(P=V^{o(1)}\), so \(D\to\infty\). Suppose \(B=o(D)\) in the **whole** derivation. Put
\[
   a=\max\{\sqrt{(B+1)/D},D^{-1/4}\},\quad
   U=V^{1-a},\quad
   q=2b+2+\lceil\sqrt{aD}\rceil,\quad
   \delta=(aD)^{-1/4}.
\]
Then \(q=o(aD)\) and \(q\to\infty\). The assumptions above hold for all sufficiently large D. Thus there is a list of order at least \(c'\sqrt{aD}\) with

1. strictly increasing coordinates of span \(o(s)\), and every maximum between s and \(s+o(s)\),
2. one actual rival child **in each** of order at least \(V^{1-o(1)}\) and price at least \(s^{1-o(1)}\),
3. all the pair tests (1) and the separate free path through every maximum.

Since the free path is a real one, in particular \(s\le L/(c'\sqrt{aD})\) at free path cap L. This restriction does not compare s with a fixed power of V.

Moreover the same alternative may be repeated in **every** one of the selected children using the original order to measure the losses. Fix the displayed a, q and \(\delta\) once for the family. At each further stage set the cutoff to the current order raised to \(1-a\). Through
\[
                               h=\lfloor 1/\sqrt a\rfloor
\]
generations every selected child has order at least \(V^{(1-a)^h}=V^{1-o(1)}\). Its maximum does not exceed P and its exponent in (1) of the rank test is at most B. Thus E in §1 is still at least \(aD/2\) uniformly. This forces a tree of actual rival families of growing depth and growing branching. An arbitrarily long ray is not needed as an assumption. The prices s and the coordinates can change at different nodes. The supports in two different children of one list are private off their poles. One simple cycle using any two children permits a full choice on each child's own through path. No assertion is made that a traversal through a child can turn it into a cycle through two more children lower down.

For the actual one-defect minimum on [the guarded path inputs](four_landings.md), in the bivalent case the chain in [the minimum reduction](fork_rank.md#6-unrestricted-reduction-at-the-numerical-minimum) has at most L terms and some term has \(V\ge (N-1)/L=N^{1-o(1)}\). We may apply this result there. If B is not \(o(D)\), on a subsequence one obtains the other obstruction of a [large price layer with forced fans](fork_rank.md#5-what-an-unbounded-count-exponent-requires), with a possibly different positive coefficient of D in the exponent. The dichotomy can be imposed at any such large strict body. In the absence of the layer obstruction it includes the additional conclusion about **relative physical order** in every rival family. All order comparisons are still made strictly below N.

## 6. Synchronizing the scales through all generations

In fact in the small-B case one can choose the initial body so that **all** the prices in this hierarchy have the same logarithmic scale. No hypothesis on order as a function of price is required beyond the one in §5.

In the initial body at \(D=\ln V/\ln(2P)\to\infty\), with \(B=o(D)\), take
\[
        \theta=\sqrt{(1+B)D},\qquad
        \xi=\sqrt{(1+B)/\theta}.
\]
Thus \(\theta\to\infty,\ B=o(\theta),\ \theta=o(D),\
\xi=o(1),\ B=o(\xi\theta)\). Select a raw occurrence of order W and maximum Q maximizing \(W/Q^\theta\) over the entire derivation. Then
\[
 W\ge V/P^\theta = V^{1-o(1)},\qquad
         \frac{V'}W\le (P'/Q)^\theta                         \tag{4}
\]
for **every** further occurrence of order \(V'\) and maximum \(P'\). We have \(Q\to\infty\). Indeed at bounded Q every node has at most \(Q(2Q)^B\) children by (1) of the rank test and bounded depth, and contributes at most \(2Q(2Q)^B\) sites outside the children. Thus \(\ln W=O_Q(B+1)=o(\ln V)\), impossible.

In §1 take \(q=2b+2+\lceil\sqrt{\xi\theta}\rceil\), \(\delta=(\xi\theta)^{-1/4}\), fixed throughout the hierarchy. At a current occurrence with parameters \(V',P'\) set
\[
                      U=V'/(2P')^{\xi\theta}.
\]
At every stage \(E=\xi\theta-q-12\ge\xi\theta/2\), so we can take at least \(c'\sqrt{\xi\theta}\) rivals. Use the retained large-order child in each as the new parent. At depth through \(h=\lfloor1/\sqrt{\xi}\rfloor\) every order is at least \(W/(2Q)^{h\xi\theta}=V^{1-o(1)}\), in particular all uses have \(U\ge1\). Formula (4) shows that every such child price is at least
\[
                      Q/(2Q)^{h\xi}=Q^{1-o(1)} .
\]
These children actually occur in the listed rivals. The containing slot maximum, and every intervening parent maximum on the way to that occurrence, are therefore between \(Q^{1-o(1)}\) and Q. This synchronizes the whole tree, including all sublists at the last level. It does not make the ratio of two such prices bounded.

The same calculation permits other choices with \(h\to\infty,\ h\xi=o(1)\). When \((1+B)\ln(2P)=o(D)\), we may even require **all prices between \((1-o(1))Q\) and Q**. Choose \(\theta=o(D)\) with \((1+B)\ln(2P)=o(\theta)\), then choose \(\xi\) with \(B+1=o(\xi\theta)\) and \(\xi\ln(2P)=o(1)\). Choose \(h\to\infty\) sufficiently slowly that \(h\xi\ln(2P)=o(1)\). Equation (4) gives the asserted stronger conclusion. The argument charges physical order and true price separately. A largest ray solely by height, or a maximum chosen afresh after each restriction, would not supply (4) for all the final leaves.

## 7. Individual widths in a compact list

Here add the signed interval estimate for a [single whole slot](../../astra63/signed_global_tradeoff.md#4-closing-the-terms) with that slot's own maximum as price scale and the actual [vanishing-gap inputs](../../astra63/vanishing_gaps.md#theorem). Use them only with their stated local and comparison guards. The conclusion below applies already to any pair from the list with \(s\to\infty,\ \delta=o(1)\).

For those two slots A and B let d be minimum, w longest interval width, G the largest gap between consecutive prices and E the best signed excess. There is an absolute \(\gamma>0\) with
\[
           E_A\ge\gamma d_A-o(s),\qquad E_B\ge\gamma d_B-o(s).
\]
Together with (1), \(E_A+E_B<x_j-x_i\), so
\(d_A+d_B=o(s)\). Also \(G_A+G_B=o(s)\). For the latter, on the true serial list vary one term at a time at increasing prices, keeping the completed terms at their maxima and the untouched ones at minima. Every price jump is an individual block gap. At bounded block maxima the estimate is trivial and otherwise the cited gap result applies at that strict block order with only its two possible low sites.

If \(w_A\ge G_B\), add a longest interval of A to the prices of B and the fixed shift. Its starting price is at most \(\max A-w_A+d_B+x_j-x_i\). The ending price minus twice the starting price is at least
\[
           2w_A-\max A+\max B-2d_B-(x_j-x_i).
\]
Thus \(w_A=o(s)\) by dyadic avoidance. For \(w_A<G_B\) this holds directly. The other bound follows by interchange. These conclusions are uniform on the list by selecting any two entries.

In particular, in the last regime of §6 every selected large-order child has terminal width \(o(Q)\), since its menu translates into the rival's menu. There is an additional near-equality test that costs no order ratio. For any fixed \(r_0\) and fixed \(\sigma>0\), on [the prefix run inputs](../prefix_runs.md), each rival has a linear number of starts of \(r_0\) consecutive integers below \(\sigma s\), since its minimum is \(o(s)\). Sublinear width is compatible with this count. The [numerical short-row obstruction](../obstructions.md#5-short-dense-stars-can-survive-the-numerical-tests) cautions against deducing a power in (1) just from approximate density. No extension of that example to a compatible family of actual bodies is asserted.

[Controls](fork_corridor_check.py) and [receipt](fork_corridor_check.txt) test the coordinate construction, simultaneous alternatives for one pair, loss summation and scale selection. No numerical value for the external interval and gap constants is used.
