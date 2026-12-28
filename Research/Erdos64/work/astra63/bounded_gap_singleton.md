# Bounded relative gaps at a first failed singleton

Let N be the one-defect minimum, allowing infinity. Use actual ordinary bodies and slots as in [physical decomposition](general_pole_geometry.md#physical-bodies-and-decomposition). The singleton test in this note is
\[
              2+L(P)\supseteq [a,2a+1]\quad\text{for some }a ,
                                                                    \tag{W}
\]
where \(L(P)\) is the set of actual through lengths. Equivalently the raw through menu contains \([l,2l+3]\). This is a unit **additive** condition. It is different from a prescribed positive proportion of the true maximum in [the fixed-data procedure](realized_grammar.md).

Suppose some admissible body of order strictly below N fails (W). Choose a least-order such X. All proper constituents of its actual derivation pass. In particular each nonbare outgoing slot throughout that derivation supplies a true interval \([\ell,2\ell+1]\). Indeed a chain of k bodies with at most \(k+1\) ordinary joins has excess at least \(3k-(k+1)\ge1\). The terminals of X are nonadjacent and its opening is rigid. At a parallel node two nonbare alternatives, or a nonbare one with a direct edge, would give a true cycle interval reaching at least twice its lower endpoint. Two direct edges are excluded by simplicity. The same argument excludes parallel nodes at every earlier stage.

Fix \(R\ge1\). Say that a positive finite menu is **R-bounded** when consecutive sorted elements \(x<x'\) satisfy \(x'-x\le Rx\). Here is the finite alternative to be used throughout.

1. A raw through menu of X or of an individual body in its derivation has a gap \(x'-x>Rx\). This is a gap in a real ordinary body below N. The smaller-body hypothesis holds for every strictly smaller ordinary body needed under it. One can apply [the distant-exit theorem](refined_price_shortcut.md) when R is at least its stated constant.
2. Otherwise every one of those raw through menus is R-bounded. Then so is **every slot menu**. To see this, start with an actual representation of a value below the maximum in the sum of raw menus plus nonnegative ordinary join costs. Increase one nonmaximal coordinate to its successor. The increase is at most R times the current total. The next actual sum costs no more. No monotonicity of the gap test under taking subsets is needed.

The rest of this note concerns the second case. It suffices for the estimates themselves to check the slot gap and interval hypotheses. No large gap is postulated in the least failure.

## Only logarithmically many unabsorbed true maxima on a route

Take any simple circuit in any of the opened atoms, or any simple terminal route at the root X. More generally, expose any real choices of inner logical routes on it, leaving other passages as whole private slots. In this last description use a list of j positive terms, counting every fixed ordinary edge as one bare term and omitting identifications. Require the substitutions in the list to be independent in **that same** simple route or circuit. For example the stopping set can be an antichain of occurrences along a prescribed derivation of a longest through path.

Write \(d_i,p_i\) for the least and greatest actual costs in term i. On every nonbare term choose \(I_i=[\ell_i,2\ell_i+1]\) and write \(w_i=\ell_i+1\). Use \(I_i=\{1\},w_i=0\) on bare edges. Put
\[
        q_R(j)=1+\left\lceil
           \log_{1+1/(4R)}\big(4R(j+3)\big)\right\rceil .
\]
There is a set E of at most \(q_R(j)\) terms such that
\[
               \sum_{i\notin E}(p_i-2d_i)\le 2 .                \tag{1}
\]
In fact every unexceptional term can be added with its **entire span** to an actual interval in the sum. Bare terms contribute minus one in (1). With the [charged margin](first_body_pressure.md#a-simultaneous-small-term-allowance) \(\gamma>0\), one obtains
\[
                 \sum_{i\notin E}p_i
                       \le ((1+\gamma)j+2)/\gamma .             \tag{2}
\]
For (1) neither a numerical detour margin nor a skeleton-order cutoff is required. For rational R compute the logarithm ceiling by integer comparisons of powers. One may also use the bigger, easily evaluated bound
\[
  \bar q_R(j)=1+\lceil4R\rceil\lceil\log_2(4R(j+3))\rceil ,
\]
since \((1+1/(4R))^{\lceil4R\rceil}\ge2\).

Every integer interval inside the independent sum has excess at most two. For a circuit it is at most minus three by strict dyadic avoidance. For a terminal route it is at most two by failure of (W) after the two-unit shift. These bounds continue to hold after any given independent refinement. Conversely every untouched nonbare term can contribute at least one to excess, and every term can contribute at least minus one. Thus in forming the sum, if one nonbare contribution exceeds \(j+2\) while the other terms contribute at least minus one, we already have a contradiction.

If every edge is bare take \(E=\varnothing\). Otherwise start the sum with a term of maximum chosen width \(w_0\), using its interval, and put it in E. Maintain an actual interval of width w. Process the remaining terms in any order.

* If every consecutive difference in the next term is at most \(w+1\), its translates of the current interval overlap or abut. Use all of it. This increases width by \(p_i-d_i\) and excess by \(p_i-2d_i\). Keep this term outside E.
* Otherwise let x be the lower endpoint of the first gap exceeding \(w+1\). We have \(x>w/R\). Add this term to E. If \(d_i\le w/(4R)\), add its entire initial segment through x. This contributes width \(x-d_i>3w/(4R)\) and excess \(x-2d_i>w/(2R)\). If \(d_i>w/(4R)\), add \(I_i\) instead, contributing width at least \(d_i\) and excess one.

Thus each exception after the first increases the running width by a factor of at least \(1+1/(4R)\). Once \(w\ge4R\max(w_0,j+3)\), no further exception is possible. In fact every nonbare \(d_i\le w_0\), so an exception would contribute more than \(2(j+3)\) in excess, impossible. Since the threshold divided by the starting width is at most \(4R(j+3)\), this proves the count. The contributions in E are nonnegative, proving (1). The slot margin \(p_i-2d_i\ge\gamma p_i-(1+\gamma)\) now proves (2).

In particular, after sorting the true maxima on the route, even removing just the largest \(q_R(j)\) of them suffices for (2). No claim is made that these sorted exceptions are the same as those constructed for the interval.

## A width bound on the whole opened atom

Let M be the logical circumference of the particular opened rigid atom, without its marker. It need not be maximal over descendants. Use \(0<\gamma\le1\) as above and \(C=(1+\gamma)/\gamma\). We claim that **every** qualifying nonbare interval \([\ell,2\ell+1]\) in this atom satisfies
\[
                          \ell+1\le400R C M .                    \tag{3}
\]
One can choose the widest such interval in each actual menu. A longer upper range with the same lower endpoint can also be tested by taking the last possible subinterval of this form.

Choose any such intervals, and let e have largest width W. Suppose \(W>400RCM\), and designate as links all edges of width above \(W/(4R)\). For each other nonbare slot f there is a simple circuit containing e and f, since the opened rigid atom is 2-connected. With e reserved, \(d_f\le w_f\le W/(4R)\). In the preceding argument any gap on f exceeding \(W+1\) now yields excess greater than \(W/(2R)\) from f alone, impossible since all other terms on the circuit can be added at excess at least minus one. So the whole actual menu of f can be absorbed. In particular
\[
                   p_f-2d_f\le M-1,\qquad p_f\le C M .
\]
For the second bound, use the stronger circuit accounting \(p_f-2d_f\le M-4\) obtained by the excess cap minus three and at most \(M-1\) remaining terms, then the slot margin. The same price bound is immediate on bare edges.

On **any** simple logical circuit with links, use the chosen intervals on all links. Their summed width exceeds \(100CM\). Add the whole menus of all other edges there, since every such maximum is at most \(CM\). All those spans are absorbed at once. By the circuit excess cap and the margin,
\[
                  \sum_{f\ {\rm on\ circuit,\ not\ link}}p_f
                    \le C\,|\text{circuit}|\le CM .              \tag{4}
\]
This statement is on complete real slots, including prices much larger than a previously chosen low interval.

Restore the full physical interiors of all nonlinks, keeping a single edge for each link. Every simple circuit meeting a link projects to a simple circuit of the opened atom, traversing each nonlink on it at an actual price. It cannot enter a private interior and return to the same anchor. Therefore its whole real light cost is at most \(CM\), including on every longest lift of a simple projected circuit after contracting the light components. The [whole-circuit lower theorem](whole_circuit_width.md) supplies the strict lower comparison on every simple circuit meeting the links. On a simple projected circuit all light turns together cost at most \(CM\), so even the longest lift keeps the same band and satisfies the upper comparison for [component offsets](component_offsets.md#statement).

The graph used here is simple and 2-connected by the [real slot lifting argument](connected_exterior.md). All sites except possibly the marker ends are full, the light components have order below N, and every edge cut separating original anchors has size at least three after the marker is restored. Indeed each edge of the restored rigid skeleton has a private realization, so the anchor partition forces that many independent cut edges. The component-offset contradiction applies with the two marker ends, including the strict one-link case. This proves (3).

### A numerical version without the multiplicative margin

If the atom has q logical edges, the following weaker but wholly specified bound uses **no** value of \(\gamma\):
\[
                    \boxed{\ \max w_i\le (1000RM)^{q+1}\ }.      \tag{5}
\]
In fact put \(B=1000RM\), and suppose the maximum W exceeds \(B^{q+1}\). Among the q bands \((B^j,B^{j+1}]\) for \(1\le j\le q\), at least one contains no width since the largest slot was not counted. Use as links all widths above \(B^{j+1}\). The remaining widths are at most \(B^j\le W/(4R)\), so the first part of the argument using e still gives \(p_f-2d_f\le M\), independent of any multiplicative margin. Consequently \(p_f\le2B^j+M\), also valid for a bare term. Every simple circuit meeting a link has light cost at most \(M(2B^j+M)\), while every link width exceeds one hundred times that quantity. The same final contradiction proves (5).

## What has to be bounded next

A bounded gap ratio thus controls the chosen qualifying intervals at a fixed opening, and separately the true prices off a logarithmic exceptional list on **any** of the indicated independent expansions. In (5) the quantities q and M are local skeleton data. It is not a bound on q, nor does it price an exceptional true maximum. No fixed slope \(\delta\) may be inferred from (3) or (5) by using the chosen upper cost in place of the true maximum. If the root is at a prescribed proportional-slope failure rather than a (W) failure, the excess cap for terminal routes may exceed two. The circuit and opening estimates only require the stated child hypotheses, but the terminal estimate then needs the corresponding larger threshold.

## Follow-through and finite controls

[The exceptional price bound](exceptional_price_bound.md) handles the remaining terms by a height argument and an antichain count **across the actual derivation**. It uses the maximum of M over all opened atoms. See [the numerical parameter audit](bounded_gap_cutoff.md) for the resulting order calculation and the missing logical implication.

Run `python -B check_bounded_gap_singleton.py` and compare the [receipt](check_bounded_gap_singleton.txt). The control enumerates 33,101 synthetic sumsets at four rational gap thresholds, checks shifts and interval construction on padded failing routes, tests sixteen extra cases needing an initial segment, and checks the empty-band calculation. Only the numerical estimates are exercised. These sets are not claimed to be ordinary graph menus. There is no new formal proof.
