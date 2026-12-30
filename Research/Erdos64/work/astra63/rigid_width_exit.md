# A rigid width exit with many different neighbors on a long traversal

30 December 2026 UTC. Written consequence of [linear terminal cardinality](linear_terminal_unbounded.md), [bare-count descent](bare_count_prices.md#5-the-bare-edges-can-be-required-on-one-unmarked-circuit), and [the summed cap](onrail_cap_service.md). The argument uses no raw interval test. The conclusion supplies an actual large matching at the surviving bare path, including at arbitrary degrees.

## 1. Statement

Start at an ordinary chain as in [width descent](hereditary_width.md), strictly below the one-defect minimum N. Its true terminal maximum is P. Suppose its largest consecutive interval width w satisfies
\[
                     w\le P^{1-\epsilon},\qquad P\to\infty
\]
for fixed \(0<\epsilon<1\). Then some ordinary occurrence B has the following properties, for constants \(\eta>0\) and \(c>0\) depending only on \(\epsilon\). Put \(b=p_B\) and \(L=\lceil\log_2(2b)\rceil\).

1. \(b\ge P^{1-\epsilon/4}\) and \(w(B)\le w\). Its own opening is rigid. Some real logical circuit in that opening has at least \(b/L^c\) bare steps.
2. No terminal traversal of B can include two independent terminal chains each of maximum at least \(T=b^{1-\eta}\), in the sense of [condition 2](hereditary_width.md#1-the-conclusion). Thus at most two slots of maximum at least T occur in the opening. On **any** simple logical path the sum of maxima on all the other nonbare slots is \(O(T)\).
3. There is a simple terminal route in this opening, with a section X of \(m\ge b/L^{c+1}\) bare steps, using no slot of maximum at least T. Count m across X, without requiring these bare steps consecutive. All but \(O(T)\) of its sites are at two bare steps. For every fixed \(\delta>0\), every set H of at most \(m^{1-\delta}\) logical sites leaves at least \(c_{\delta,\epsilon} m\) sites of X with **no non-route edge to H**, for some absolute positive \(c_{\delta,\epsilon}\). H may intersect X. Incidences are logical, counting a whole genuine slot as one edge.
4. Consequently for each fixed \(\delta>0\) there are at least \(m^{1-\delta}\) pairwise vertex-disjoint non-route edges each with an end at an interior X site incident with two bare route edges. This is a matching, not a promise that any one terminal route uses all its members. It can be required after a prescribed \(O(m^{1-\delta})\) vertex deletion as well.

All statements concern substitutions in the original physical bodies. The word 'occurrence' allows a fixed physical derivation to be chosen separately in a retained chain if one uses the general two-chain option. For a conclusion on one prescribed derivation test only pairs of its outgoing slots and disjoint serial subwords in them in condition 2. The same proof works, with the no-pair assertion then restricted to these choices. The direct edge and matching conclusions do not need any more general choice. This distinction matters when simultaneous placements in a particular opening are needed.

## 2. A bounded number of real splits

Take \(F\ge1\) absolute so that \(|A|-1\ge p/F\) on every nonbare terminal chain of maximum p. This follows from [linear cardinality](linear_terminal_unbounded.md) with at most two low sites, and [the unit pair](unit_passage.md) at bounded p. Also, for some absolute \(\gamma>0\),
\[
                          p-2d\ge\gamma p                       \tag{1}
\]
on every such chain with minimum d. Indeed [the two-unit margin](bare_count_prices.md#1-statement-and-charging-convention) on each raw term pays two units and \(\gamma_0\) times its own maximum. There are at most twice as many true leads and joins as raw terms, with summed raw maxima at least one third of p.

Choose \(h\ge1\) fixed such that \(2^{h-1}\ge256 F\) and let \(\eta=\epsilon/(16(h+1))\). At a current chain of maximum a its menu translates into the input menu, so its width is at most w. As long as \(a\ge P^{1-\epsilon/4}\) its relative positive excess is therefore \(o(1)\). Apply [private rigid descent](private_rigid.md#1-menus-and-conclusion) with [the actual bare circuit count](bare_count_prices.md#5-the-bare-edges-can-be-required-on-one-unmarked-circuit) to keep an ordinary B in this chain of price at least \(a/\log^C(2P)\) with a circuit in its own opening carrying that many bare steps. Every option in B extends by fixing the alternative containing it inside each ancestor. No minimum-realization or addition of a marker edge is required.

If B has the indicated two-chain split at threshold \(b^{1-\eta}\), descend to the two independent chains with their outside route fixed. Otherwise stop. Perform h levels unless a stop occurs first. Every selected step, including passage to B, loses at most a factor \(P^\eta\log^C(2P)\) in maximum. Even h such losses and one further polylogarithmic loss leave a price at least \(P^{1-\epsilon/4}\) for large P. Thus all calls above were licensed.

If there is no stop we have \(2^h\) independent nonbare menus on a single terminal route, each of maximum at least \(U=\lfloor P^{1-\epsilon/4}\rfloor\). We use the [unequal-price window device](cardinality_prices.md#3-a-bounded-number-of-heavy-terms-alone). Pair the menus. In the first of each pair, one window of U consecutive integers contains at least \(U/(2F)\) prices, by partition at the maximum and averaging. In the second take an adjacent pair anywhere. The resulting pair sums have diameters at most U, gcd one for differences and cardinalities minus one at least \(U/(2F)\). Hence their full ordinary sum contains an interval of width at least U by [Lev's interval corollary](https://arxiv.org/pdf/0806.4580#page=4): with \(n=\lfloor U/(2F)\rfloor\) and \(k=2^{h-1}\), \(k>2\lceil(U-1)/(n-2)\rceil\) and \(k(n-1)>U+1\) eventually. Its location is irrelevant. This contradicts \(w=o(U)\), proving the stop. The incompatible-slot bound of [width descent §1](hereditary_width.md#1-the-conclusion) gives the two-slot assertion. Enlarge c in the statement to absorb constants.

Let \(\mathcal S\) be the set of nonbare slots of maximum below T on any one terminal route in B. Its menus can all be varied independently. By [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) and their density, the full sum has endpoint loss at most \(12F\lceil T\rceil+1\) at each end. Consequently its total diameter is at most \(w+24F\lceil T\rceil+2\). This is valid even if the interpolation interval is empty. Here \(w=o(T)\) and each diameter is at least half the corresponding maximum by (1). Thus the sum of their maxima is \(O(T)\). The same statement follows on a simple logical circuit by linking the two terminals disjointly to it and using either arc, including the possibility of trivial links. On **any** logical path use the [ten-cycle covering argument](path_price_cut.md#other-paths) on the restored simple 3-connected skeleton. Any cycle through its marker gives just a terminal route on opening. The weights being counted here are nonnegative and additive, so this proves the claimed path bound. The marker is not a priced edge in any physical test.

## 3. A long section and its local nonbare chords

Use two disjoint approaches from the terminals to the large circuit and take the arc retaining at least half its bare steps. Remove the at most two slots of price at least T from that terminal route, retaining a section X with a third or more of the remaining bare count. Use any actual prices in its full lift, denoted by \(\widehat X\). The number n of physical sites satisfies \(m\le n\le m+O(T+1)\) and \(T\le n^{1-\eta/2}\) eventually. Since all retained nonbare slots have at most \(O(T)\) total cost, only \(O(T)\) sites of \(\widehat X\) are not logical interior sites at two bare steps.

Fix \(0<\delta<1\). Values \(\delta\ge1\) follow by inclusion. At each of the indicated logical sites outside H with a non-route edge to H choose one, omitting the two terminal sites. Its full slot has its other end in H. All these supports are private except possibly at H, since the starting sites are distinct and avoid H. Omit the at most two slots of maximum at least T. In this section 'non-route' refers to the whole original terminal route, not just X.

Put \(\lambda=\min(\delta,\eta)/32\). Partition \(\widehat X\) into consecutive sections of \(\lfloor n^{1-\lambda}\rfloor\) sites, leaving at most one shorter section, which may be dropped. Trim the ends of each complete section to logical anchors. Only \(O(T)\) non-anchor sites in all are lost because of this trimming. A trimmed section has \(N'\sim n^{1-\lambda}\) sites uniformly, since \(T=o(n^{1-\lambda})\). We first show that \(o(n)\) chosen **nonbare** slots have both ends in a single such section.

In one section keep its whole original rail at the given prices and these local slots. One chord from the start to its H tip is counted once, even with a repeated destination. The terminal length menu of this section has cardinality minus one at least a constant times the number of these slots. Indeed choose the more numerous orientation of the distinguished starts. Use the [non-longest path version of the power-ear count](linear_terminal_unbounded.md#6-charging-all-the-new-arms-on-one-genuine-path) with (1), the unit step and the genuine power witness supplied by each slot as in [the arm comparison](hereditary_fans.md#2-two-consequences-of-a-repeated-hub). Alternatively the width-divisor test there follows by taking both extrema on the same slot, one at absolute distance at least a quarter of the span by (1), and using either positive or negative changes over disjoint spans as separate tests. Every nonempty local list has difference gcd one since one such slot alone gives the unit change. Every path in this price menu has length \(O(N'+T)\) because its projection uses at most \(N'\) bare rail edges and by §2 all its nonbare costs together are \(O(T)\).

Choices in different sections concatenate freely along the original terminal route, retaining only the intervening edges and outside pieces fixed. The total of the local diameters is \(O(n)\). If the sum of the local excess cardinalities were \(\Omega(n)\), [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) would give width \(\Omega(n)\), since the endpoint loss at either end is \(O(n^{1-\lambda})\). This contradicts \(w=o(n)\). Thus the total number of local nonbare station choices is \(o(n)\).

## 4. The weighted cap on all other incidences

Work in one trimmed section with \(N'\) sites. Keep the chosen bare incidences, even to labels on the section. Every remaining nonbare station slot ends off the section. We claim that after losing \(o(N')\) more stations uniformly, if \(D_y\) is the largest true slot maximum at any retained station with label y, then
\[
                            \sum D_y\le (N')^{1-\lambda}.       \tag{2}
\]
Split the maxima into dyadic classes \([D,2D)\). Those with \(D<n^\lambda\), including all bare choices, cost at most \(2|H|n^\lambda\) in the displayed sum.

Fix a higher class. Use disjoint consecutive bins of \(\lfloor\gamma D/8\rfloor\) sites on this section of the lifted path, shortening the last bin. Form the simple bipartite graph of occupied bin-label pairs using just this class. This graph has at most
\[
                           O(N'/D+1+|H|)
\]
edges. To see this, take one representative full slot per pair. On a simple r-cycle in the projection we can choose all its slot prices independently, joining their tips inside each visited bin along the old path between the two sites. At a label use a zero turn, meeting it just once. This indeed gives one simple physical cycle. The slot interiors avoid the whole lifted path, all selected labels are off this section, and the bins are disjoint. For these r slots the excess at their two **true extrema** is at least \(\gamma rD\) by (1), before paying for the bin turns. The density bound and [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test) at \(2D\) give a consecutive interval after losing at most \(24FD+1\) at each end. Including the bin turns gives positive excess when r exceeds an absolute constant. The physical cycle interval must then contain a dyadic. Thus the simple projection has bounded circumference, and the same holds in every subgraph. A longest-path endpoint gives the stated edge bound.

Remove the stations occurring in pairs of multiplicity just one, at this edge-count cost. For the other bin-label pairs take a maximal matching. Every selected pair supplies two arms **at that same label** and at two different sites within its bin. Replace the intervening rail portion by those two whole slots through the label. All such replacements are simultaneous on a simple logical path, since the matched bins and labels are different and all used labels are off this section. There is no requirement that this new path continue along earlier or later sections. Apply the **arbitrary-path** estimate from §2. As each substitution uses two slots of maximum at least D, the matching has \(O(T/D)\) members.

Drop all starts in its matched bins at cost \(O(T)\) sites. The remaining choices in this class all have their labels among the matched labels, by maximality. They cost at most \(O(T)\) in the sum of caps. Summing the losses over classes gives at most
\[
            O\left(N'n^{-\lambda}+(|H|+1+T)\log(2n)\right)
                              =o(N').
\]
And
\[
                 \sum D_y\le2|H| n^\lambda+O(T\log(2n))
                                 \le(N')^{1-\lambda}
\]
eventually, as \(|H|\le n^{1-\delta}\), \(T\le n^{1-\eta/2}\) and both \(\delta\) and \(\eta\) are at least \(32\lambda\). The left side counts each label once, and is bounded by summing its charges separately over the classes. These estimates are independent of which H and station incidences were chosen.

Now apply [the on-rail summed cap argument](onrail_cap_service.md) to this section as a real physical path. Every chosen nonbare station has a genuine power and unit step available below its cap at its specified actual label. The remaining on-section labels are used only at bare chords. Such a chord cannot be an edge of the given path since the slot was selected off the terminal route. Thus a fixed positive fraction is unserved on each section, after the just stated deletions. Subtract the \(o(n)\) total of station losses, sites of H, nonlogical sites, section-end trims and the incomplete last section. Since \(n\sim m\) this proves part 3 of §1.

Finally at every interior site with two bare route edges other than the two marker ends there is at least one further logical edge. If the required matching fails, a maximal one makes all remaining sites have their additional neighbors among the at most \(2m^{1-\delta}\) matched tips, plus any prescribed deletion. Use part 3 with \(\delta/2\) to include those sets. Only \(o(m)\) potential starts were removed, a contradiction. This is the matching in part 4.

## 5. Limitations

The argument has removed the alternative of paying for the direct neighbors of this bare path by any fixed-power-small label set. It has not prevented reaching such labels via paths of length two or more. There is no automatic transfer of that matching to a single long crossing or to two outlets inside an unmarked chamber. For a graph with many arbitrary deficient vertices, the initial rigid descent itself also needs justification. No lower bound of order \(P^{1-o(1)}\) for the width of every ordinary body is concluded here.

[Arithmetic controls](check_summed_cap_service.py) and [receipt](check_summed_cap_service.txt) cover the nested grids, image identities, low-label pairing geometry, angular rounding and fixed-depth density thresholds. They do not test the structural existence arguments or assert formal verification.
