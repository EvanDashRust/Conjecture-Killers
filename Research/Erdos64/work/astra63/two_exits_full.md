# Two exits without a parity or cardinality condition on the traversal

This addresses [the two-exit obstruction](thin_traversals.md) in the full embedded setting. Use the hypotheses of [the hanging descent](large_hanging.md): a finite simple dyadic-free \(X\subseteq H\), H 3-connected, \(|X|\le N\) for the one-defect minimum, a packing A of maximum order m among at most \(h=o(m)\) paths, and a set \(C\supseteq Z\) of \(o(m)\) sites containing every incidence loss from H. Work as \(m\to\infty\) under the earlier written and computational inputs. A contrary sequence has \(N=\infty\) for the auxiliary comparisons. This is a written implication.

## Statement

Use the maximal slots in the [return core](r2.md#two-exits) of \(X-C\) on \(A-C\). Take disjoint pole pairs, one per selected slot, jointly linked to distinct tips in \(A-C\), trimming the links at first A hits. Choose one connected component Q of each selected slot and use the terminal traversals through Q with the two links. The traversal price includes both links. Require the following.

1. The maximum price B tends uniformly to infinity, and the menu of traversal prices contains a translate of a finite set of diameter at most a fixed K with difference gcd one or two.
2. When some direct or hanging exit from Q has label in \(C-A\), require the off-A test of [thin traversals](thin_traversals.md#setting-and-conclusion). In particular a 2-connected patch in Q with bounded-diameter menus at **every** pair and circumference tending uniformly to infinity suffices.

Then the number of selected slots is \(o(m)\). **No condition on having both parities, or on having many different traversal prices, is imposed.** In particular the usual linked large-patch case is covered, since disjoint first-hit links from the poles to such a patch give the menu and a price at least half the patch circumference. A sufficiently slow growth of the allowed menu width is possible by successive fixed thresholds.

We give all details for the remaining large-contact case. We first record two forms of the earlier physical adjustment calculation. They apply at dyadic long-arm scale D with \(L=\log_2(2D)\), the matching and bin conditions of [power-scale returns](power_returns.md), and a short return E of maximum B at the **same** source x, to y outside the target bin V. Intersections with its own long arm are allowed as there. Assume E contains the bounded menu in item 1. In either of the next two cases the record count is less than \(m/L^J\) for every fixed J eventually.

## Very different scales

Suppose \(\log_2(2B)=O(L^{1/3})\). Put \(\Lambda=2^{L^{2/5}}\). The [ordinary-gap partner proof](physical_intervals.md#bringing-the-circumference-down-to-the-arm-scale) gives gaps \(o(D/\Lambda^c)\) for every fixed c including the first price. Indeed its actual bound from [the quantitative theorem](return_gap_rate.md), with fixed positive damage exponent, is \(O(D 2^{-\kappa\sqrt{L}})+O(D^{1-\epsilon'})\) for some fixed \(\kappa,\epsilon'>0\). Take \(\epsilon'\) smaller if necessary depending on the access and partner exponents. The ordered bin pairs still number \(O(mL/D)\).

Now use the [near and remote proofs](physical_intervals.md#near-tips) with \(\Lambda\) for their logarithmic loss parameter. Here are numerical details to avoid any uniformity assumption in a varying exponent. Suppose there are at least \(m/\Lambda\) records. The cheaper and dearer prices, indeed the whole menu, cost at most \(\Lambda\). Keep a common long-arm parity bit. Put \(T=D/\Lambda^{100}\). In the near case some ordered pair U,V has \(\gtrsim D/\Lambda^2\) records, after a constant thinning by direction. Choose its two extreme x positions. Discarding the \(3T\) end strips leaves the same order. In the \(4\lceil T\rceil\) windows with the better half-window offset there are at least \(D/(T\Lambda^5)\) windows with \(\gtrsim T/\Lambda^4\) ears each. A most frequent lower menu price loses at most \(\Lambda\). The single-price bisection gives \(|3S-S|\gtrsim T/\Lambda^6\) on savings S, since the depth is \(O(L)\) and one larger price per ear ensures positive savings. Each gcd divides two. The [packet calculation](power_returns.md#two-calculations-about-sums) has packet length \(O(\log L)\), end loss \(O(T\Lambda^7)\), and total width at least \(D/\Lambda^{12}\) eventually. This gives an even grid much wider than the other arm's ordinary gaps.

For remote tips use sections of length \(\lfloor T/8\rfloor\) and tiny bins of length \(R=\lceil\Lambda^{40}\rceil\). The number of simple bin pairs is \(O(mR^{-2/9}\log^{14/3}(2R))=o(m/\Lambda)\) by [variable projection](variable_projection.md). Thus the paired detours of [power-scale returns](power_returns.md#remote-pairs) are available, at least \(T/(R\Lambda^4)\) of them in one group with distinct pairs of tiny bins. Use \(\lfloor T/(R\Lambda^6)\rfloor\) interior pairs. With one passage per pair variable they give a grid on the straight parity of width \(\gtrsim T/(R\Lambda^6)\) at cost \(O(T)\). Use a common gcd class, removing one odd-base choice if necessary when the gcd is two. This works by the fixed-width menu grid. As in the near case the end arms are private and the [two-spectrum rule](two_spectrum_parity.md) closes the physical cycle. All the losses were fixed powers of \(\Lambda\), proving even the bound \(m/\Lambda\).

## A large shortfall, or a remote tip

Suppose \(B\le D^{1/2-\eta}\) for fixed \(\eta>0\), with B growing faster than every fixed power of L, and suppose either x,y are on different packing paths or
\[
           \operatorname{dist}_A(x,y)-\min E
                                  \ \ge\ B/\log_2^{1000}(2B).       \tag{1}
\]
Use [variant 2](split_prices.md#an-unlocated-variable-menu-below-the-square-root-scale) with one change: replace the signed-size assumption by (1). Here is the verification.

In the remote part there was no use of the signed-size assumption. At dyadic floor p of B the paired-detour gains have maximum \(\gtrsim p\) and width \(O(p)\), and the end cost \(O(p^2)\) is smaller than \(D/L^c\) for every fixed c.

In the near part use the same windows at dyadic span t in [the window argument](power_returns.md#near-windows). Keep its notation \(a,b,M_0\), increasing a to exceed 2000 and \(J+100\), and still setting \(b=100a,\ M_0=100b\). In each window the savings S have gcd one or two and width at least \(t/L^{2a}\). Indeed a single ear suffices by (1) if \(t\le4p\), while for \(t>4p\) its minimum costs less than \(t/2\). At the common cut the strict reversal signatures and the bounded multiplicity of marked minima give
\[
                            |3S-S|\ \ge t/(pL^{5a}).
\]
For this weaker form just use lower prices at most \(2p\) at the marked entries. No cardinality bound within an individual rung is needed. The packet loss is \(O(tpL^{6a})\), against total width at least \(D/L^{6a}\). This suffices when \(tp\le D/L^b\). Otherwise
\[
                         t\ge D^{1/2+\eta}/L^b\gg p L^{10a}.
\]
If every window has at least half its cut list unmarked the better bound there gives loss \(O(tL^{6a})\), again sufficient. Otherwise use the two extreme x tips of the marked list in one such window and the paired gaps on its unused y side. Their number is at least \(t/L^{5a}\); the gains have maximum \(\gtrsim p\), width \(O(p)\) and gcd one or two. The width in total is at least a constant times \(D/L^{b+5a}\), and the end loss \(O(p^2)\) suffices as before. This proves the second form. Neither form demands a menu near the cheapest price.


## Producing the two scales

The linked paths avoid all selected slot interiors. For each Q include all components hanging at its sites off the return core. The enlargement has a contact to C, by 3-connectivity, since the only other exits are its two poles. These enlargements are private across records. If there is a contact off A use item 2 to discard the record at negligible total cost, as in [keeping a whole component](thin_traversals.md#1-keeping-a-whole-hanging-component). When using the all-pairs patch, take a fixed menu at the two patch hits and a long alternative using a longest cycle. Use them with the same approach from a pole and exit via the contact.

For an on-A contact, measure price from the site w in Q out to C, using either one direct edge or a passage through its hanging component. If any such route has price at most \(B^{7/4}\), connect to a longest traversal at first hit in Q at extra cost at most \(2B\) by [the two-exit bridge argument](r2.md#two-exits). The hit is internal. The two passages from the label to the endpoints obtained by following its two sides have sum at least B. These alternatives are physical and private. Their endpoints on the main rung are globally private, and the third tips belong to the sparse set \(C\cap A\). The [extended third-arm count](source_reserves.md#the-third-arm-may-cost-od32) with the exponent check in [the gate proof](gated_fold.md#when-the-other-last-branch-costs-at-most-p74) excludes a positive family. In the inner-bin case use a sufficiently slowly diverging separation between the private tips and C, dropping only \(o(m)\) endpoints, and the [sparse third-tip version](r2.md#a-counting-consequence-of-r1). This also works with any fixed upper exponent strictly below two, by [the scale verification](bounded_difference_gate.md#when-p-is-on-a-polynomial-scale).

In every remaining record keep **one whole hanging component U at w**. There is one, since a direct contact was already handled. All its labels are actual sites of C on A. Each label is reachable from both tips by a passage longer than B, by taking a traversal through w and using the prescribed contact. Let M be its maximum first-hit price from w, so \(M>B^{7/4}\). From the first tip x fix access to w along a traversal, of price at most B. The [hanging descent](large_hanging.md) applies and gives, apart from \(o(m)\) records, a long three-socket arm to a label in \(C\cap A\), at larger maximum of dyadic floor D, with
\[
               D\gtrsim\sqrt M,\qquad D\le B+M,\qquad
                        \text{access } O(D^{4/5}).
\]
The lower bound is the [stopping-scale calculation](gated_fold.md#an-expensive-other-branch). This choice uses only Q, the links and U, never another selected support. The long and short options may intersect within a record. Call the selected long target z. It cannot equal the other private tip y.

By the partner argument at D and [the arbitrary-return distance theorem](arbitrary_return.md), the selected inner arm can be traversed at cost \(O(D^{1-\xi})\) for some fixed \(\xi>0\), with only negligible exceptional records. Indeed the access is sublinear and the two-arm comparison graph has \(O(D^{9/10})\) damaged sites, circumference \(O(D)\), and a genuine outside return, as in [the gate proof](bounded_difference_gate.md#making-the-third-side-cheaper). Decrease \(\xi\) below \(1/10\) so access is covered. If \(D\le B^{2+\gamma}\) for \(\gamma<\xi/4\) fixed positive, use this price from z back to w, and again the connection to an interior site of the longest traversal. The price up to first hit is \(O(D^{1-\xi}+B)=O(B^{2-\gamma})\). The approach to the inner arm inside U contains w, so this step needs no connection from a packing tip through a used part of the main path. The same sparse third-tip proof excludes these records.

Consequently take \(D>B^{2+\gamma}\). This gives \(B\le D^{1/2-\eta}\) for some fixed \(\eta>0\). Except for \(o(m)\) records, y is outside the long target bin. Indeed in an ordered pair of bins at D, with records sorted by x, the long targets are weakly decreasing. If y is in the target bin and the long target occurs on both sides in the same constant run, compare the short passage to each of the other two long arms. Reversal forces contradictory orders, since y differs from z. The number of ends of runs over all D is \(o(m)\) by [the two target counts](adjacent_weak.md#two-counts-for-the-long-side) with [their short-access check](bounded_patterns.md). No extra use of y as a long target causes a conflict, since all y's are outside C.

When \(\log_2(2M)>\log_2^3(2B)\), the first calculation above applies by \(D\gtrsim\sqrt M\). Otherwise B is superpolylogarithmic in D, so the second calculation applies to all but the nearly neutral case. Both estimates are summable over D, taking \(J=4\). In applying them E consists of the whole actual traversal spectrum, with the fixed links. Its maximum is B.

## Almost no saving left

It remains to treat records with x,y on the same packing path and
\[
  0\le s-\min E< B/\log_2^{1000}(2B),\quad
  s=\operatorname{dist}_A(x,y),\quad
  \log_2(2M)\le\log_2^3(2B).                                   \tag{2}
\]
Regroup by **the dyadic floor P of B**, putting \(L=\log_2(2P)\) in this last argument. We claim a bound \(<m/L^3\) per P eventually. Suppose the reverse.

Use \(P/128\)-bins on the packing. There are \(O(m/P)\) such bins by optimality applied to the interior of a longest traversal. Light pairs of at most four occurrences cost \(O(mP^{-2/9}L^{14/3})\) by [adjustable projection](variable_projection.md). The rest have opposite orders on their two rails by reversal. There are \(O(m/P)\) heavy pairs, even directly by (2), since the spans are at most \(3P\) on a common path. Drop pairs with fewer than \(P/L^6\) entries. The degree in the remaining graph of pairs is \(O(L^6)\) by private tips. Greedy matching in decreasing multiplicity retains disjoint rail pairs with at least \(m/L^{10}\) ranks for large P. Orient X earlier than Y. Traversals can be reversed. Discard the two extreme ranks per ladder when needed. The labels of the retained U's, including **all** their label contacts, number \(O(m/P)\). To verify this, assign distinct labels to a maximal matching of ranks to labels. At each matched rank the two alternatives to the chosen label cost more than B, so the label is outside both of its own bins by longestness. Apply [the six-terminal forest](r1.md#a-six-terminal-switch-for-repeated-physical-contacts-on-a) to these ranks, using spare rungs from the original ladders. This bounds the matching size by \(O(m/P)\). Drop its ranks. Every remaining actual label belongs to its matched set. Write Z* for that set.

At a rank where the fold at w of U fails, there is an opening between different labels of Z* of power price at most \(2M\), by first approaching it from w. Allow two. The physical openings are private off Z*, so their number over this scale is \(O(|Z^*|L^3)\) by (2) and projection. Drop those ranks. On success the folded pole and its spare are exactly as in [the spacer comparison](folded_spacers.md#physical-reading-for-private-records). In particular the spare is w or the inward end after a single lead. From the earlier tip reach it along the fixed link, a passage to w through Q and the possible lead, at total cost at most \(B+1\). The module meets this access only at its spare. Each spare-to-label price in it is at most M. These comparisons are on the **original U**, not on the W selected earlier by descent.

Split a ladder at every intervening Z* site on either rail. This gives only \(O(m/P)\) additional lists in all since the bins were disjoint. All retained tips avoid Z*, and traversal and access interiors miss A. In each resulting list make consecutive groups of \(\lfloor P/L^{30}\rfloor\) ranks. The number of whole groups is
\[
                        \gtrsim m L^{20}/P-O(m/P).
\]
In each use [the neutral weave](neutral_weave.md). Its span and price bounds hold by (2) and optimality, for all the offered menu prices, since every one is at most B. The one fixed finite comparison pole it uses can be taken from a surviving successful fold along the contrary sequence. All orders needed for that comparison are available there. The resulting openings are disjoint off Z*, even on their rail segments. Their prices are powers with logarithm \(O(L^3)\), so there are only \(O(|Z^*|L^3)=O(mL^3/P)\) of them. This is the contradiction.

The bound at P is summable and proves the claim. The [simultaneous separator consequence](r2.md#two-exits) now applies to this intrinsic large-patch test without any condition on the sizes or prices of the hanging components. Off-A labels still require the stated accessibility check. The proof does not change the possibility of an arbitrary finite minimum or allow dropping the embedded hypotheses.
