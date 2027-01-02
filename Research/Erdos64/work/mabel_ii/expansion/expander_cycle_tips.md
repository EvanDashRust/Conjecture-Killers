# A cycle with many activated ears has a degree-times-diameter obstruction

2 January 2027 UTC. Use the arithmetic and bisection inputs of [the donor density test](expander_donor_density.md). Let C be a simple cycle in X with \(m\ge n^a\) edges, fixed \(a>0\). Suppose at least cm different positions, fixed \(c>0\), each have two paths of consecutive prices through \(n^{o(1)}\) to a different C site. Their interiors miss C, and across different positions the entire alternative open sets are disjoint. Require that both paths at one start have the same second end, that all used edges are off C, and that different starts use disjoint edges. Different second ends need not be distinct. These hypotheses include a genuine matching of short private adjustable ears.

Let b be the largest multiplicity at a second end and \(d=\operatorname{diam}_X V(C)\). Then
\[
                          \boxed{m\le b d\,n^{o(1)}} .          \tag{1}
\]
In particular b can be replaced by the maximum X degree at a C site. No statement asserting a positive-density matching on every cycle is assumed.

## 1. Long spans

Suppose \(m\ge bd\, n^\epsilon\) for fixed \(\epsilon>0\). At any small fixed \(\gamma>0\), call an ear short in span if its two ends have circular separation at most \(m n^{-\gamma}\). We choose \(\gamma\) sufficiently small depending on \(\epsilon,c\).

If at least \(cm/2\) of the designated positions have longer spans, partition C in cyclic order into nearly equal arcs of lengths between \(m n^{-\gamma}/4\) and \(m n^{-\gamma}/2\). Omit starts at seams. Some arc P has at least \(c|P|/4\) such starts. Their other ends are strictly outside P. Use the open complementary portion of C as a single external donor. Its order is at most \(4|P|n^\gamma\), and the ends of P are at X-distance at most d.

Apply [the path density proof](expander_rail_density.md#2-the-local-exclusion) at \(\eta=\epsilon/20\), with input density \(c/4\). Its initial subpower donor volume is used only to satisfy the root volume bound and to pay for descendants with excessive assigned volume. We may fix \(\alpha\) as there, then take \(0<\gamma<\min(\alpha,\epsilon)/100\). The initial volume bound is satisfied, and excess descendants now have total order at most \(O_\alpha(|P| n^{\gamma-\alpha/4})=o(|P|)\). The inequality \(|P|\ge d b n^{8\eta}\) gives the same contradiction. Thus a positive proportion of short spans is necessary.

## 2. Short spans

Keep at least \(cm/2\) designated starts on the original cycle, now with spans at most \(u=m n^{-\gamma}\). Choose one short arc for each, including its edges. At a current cycle we track only those complete arcs which still have all their edges together and both true options available. Their directions may be reversed.

Take a fixed J with \((c/2)(1.5)^J>1\), and choose
\[
         0<\xi<\min(10^{-12},\,\gamma/(10^8 J),\,a/(10^8 J)),
                            \qquad p=n^\xi .
\]
In at most J rounds the current cycle order M will stay above \(m/p^{154J}\). As in [the density recursion](expander_donor_density.md#2-the-price-test-at-one-stop), use the first stop above D, the largest dyadic through \(4M/5\), with cap \(\lceil M/p^{50}\rceil\) at the tunable edit. Its final price exceeds D by two to three such caps. The insertion bound is \(2p^{151}\). For a direct check, take fixed edit exponent below \(\xi/2\) and sufficiently small relative to a. Throughout, the price is at least \(M/3\) and the insertion-to-omission ratio is at most \(p^{151}/M\) up to the fixed rounding margin. The same calculation gives \(O(p^{9001})\) insertions at the later cap \(\lceil M/p^{3000}\rceil\).

Suppose the first stop still carries at least \(M/p^3\) whole tracked arcs, including their options. As in [the signed stop proof](expander_donor_panels.md#4-prepare-both-directions-before-choosing-the-sign), from that same cycle continue separately to both sides of D at cap \(G=\lceil M/p^{3000}\rceil\). The gap on each side has absolute value between \(2G\) and \(3G\). Each continuation removes \(O(M/p^{50})\) old edges and introduces \(O(p^{9001})\) new edges, counted cumulatively.

Before these two continuations divide the first-stop cycle into successive nearly equal panels of lengths at most \(M/p^{100000}\) and at least \(M/(3p^{100000})\). Drop tracked arcs touching a panel seam at cost \(O(p^{100000}(1+u))\), since their starting sites are different. Discard also all panels not surviving wholly on both cycles. Wholly lost panels charge their edges, and partial panels charge boundary points of the new edges. Finally discard ears whose open options were hit on either cycle. The total further loss is
\[
                    O(M/p^{50}+p^{9001}(1+M/p^{100000})).
\]
Thus \(\ge M/(2p^3)\) tracked arcs remain, since \(p^{101000}u=o(M)\). A further factor two allows separation by orientation in each panel so that all retained ears have distinct left tips.

Give each remaining panel all genuine tip-to-tip prices using that panel and those ears. Any one ear retains a unit pair. At least one of its prices differs from its span. The [short-change theorem](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) gives aggregate excess cardinality \(K\ge M/p^4\) since each ear has price \(p^{o(1)}\). The total width is at least K and at most \(M p^{o(1)}\), with maximum individual width at most \(M p^{-100000+o(1)}\), by the number of available ears per panel.

The two sign choices and [uneven sum argument](expander_donor_panels.md#5-repeated-and-single-actual-destinations) now give the required correction on one of the two cycles. All used panels are disjoint apart from possible adjacent ends, all ear tips are in their own panels and all options were tested against both cycles. This is impossible. So the first stop always has fewer than \(M/p^3\) surviving tracked arcs.

## 3. Move to a denser cycle

In the first-stop sequence form the [separate simple cycles at each edit](expander_donor_density.md#3-accounting-for-missing-starts-with-separately-lifted-cycles). Discard from consideration any ear whose open options meet newly added sites at that step. Also discard any still tracked arc meeting an endpoint of an inserted edge. This costs \(O(1+u)\) per inserted edge since the starts are distinct and the old arcs are intact and of length at most u.

Each still tracked arc either stays whole after that edit or is wholly on one of its simple difference circuits. Indeed a change from an omitted to a retained C edge at an internal site of the arc requires a new edge there. On a wholly omitted arc every internal site has degree two in the difference, so no decomposition can split it. Its options miss all other sites of that circuit, since all new contacts were charged. Assign the arc just once at its first such departure.

The number of difference circuits over this round is \(O(p^{151})\), with summed lengths at most \(0.61M\). The total additional exclusions of this section cost \(O(p^{151}(1+u))=o(M/p^3)\). Discard difference circuits shorter than \(M/p^{154}\) at charge \(O(M/p^3)\). If the incoming density was \(c'\ge c/2\), we therefore find one new simple cycle of length between \(M/p^{154}\) and M with intact density at least \(1.5c'\). The hypotheses for the short-span calculation persist with the **same absolute** upper bound u. After J stages this is impossible, proving (1).
The [finite controls](expander_rail_density_check.py) and [receipt](expander_rail_density_check.txt) check whole-arc transfer at edits, the trimming and assignment rule on separated children, and the iterative density budgets. [The donor controls](expander_donor_check.txt) test the underlying price geometry.
