# From quantitative gaps to an exact hit using nearby flexible ears

We give a setting in which the ordinary gap estimate suffices for a physical dyadic. The missing integer offsets will all be supplied by the **outside** of the long passage. The short ears supplying the offsets can go to remote sites of the packing. They need not lie in the interval we want to vary.

## Setup and result

Use a finite simple dyadic-free \(X\subseteq H\), with H finite simple 3-connected, \(|X|\le N\) for the [one-defect minimum](terminal_comparison.md). Use the inputs of [quantitative gaps](return_gap_rate.md), with the [routing correction](return_gap_audit.md), [integer amplification](logarithmic_amplification.md) and [adjustable projection](adjustable_projection.md). These include earlier written and computer-assisted comparisons. We give a written asymptotic deduction. We do not need a bound on damage or circumference in the **whole** X.

Let A be a packing of at most h vertex-disjoint paths with maximum possible total order m, singletons allowed. Give each path either orientation. Fix a large dyadic D and write \(L=\log_2(2D)\). Partition each path separately, in order, into bins of \(D/128\) sites with a possibly shorter last bin.

Use the following long arms at this scale.

* An arm goes from a source \(a_i\) on A to a target \(y_i\) on A. All sources are distinct and avoid all targets. Targets may repeat. Off A the supports are disjoint. An arm consists of a fixed access, a passage across a connected W between specified distinct terminals, and a fixed exit. Either fixed part can be trivial. These parts meet only at the indicated joins, with the fixed parts avoiding the rest of W. The support meets A only at the source and target. Every simple passage across W is allowed.
* The sum of the two fixed costs is at most \(D^{1-\epsilon}\), for fixed \(0<\epsilon<1\). In W at most \(O(D^{1-\epsilon})\) sites have lost an H incidence. Its circumference is \(O(D)\). The maximum full arm price is in \([D,2D)\).
* Write \(U_i,V_i\) for the bins of \(a_i,y_i\). Suppose the number of different ordered bin pairs is \(O(mL/D)\). Below we check this automatically for the three-socket application.

Assume an additional private ear for each i with endpoints \(b_i,w_i\) on A. Its interior misses A. All its options are disjoint from every long support off A, and the short supports are mutually disjoint including their tips. For a fixed integer \(K\ge1\) require
\[
 \operatorname{dist}_A(a_i,b_i)\le L^K,\qquad
 w_i\notin V_i,\qquad
 \text{two ear prices }p_i,p_i+e_i\le L^K,\quad e_i\in\{1,2\}.
\]
Distance on different paths is infinity. The two options of the same ear may overlap. At A intersections with long supports are allowed. In particular \(a_i=b_i\) is allowed.

**Theorem.** For every fixed positive integer J there are fewer than \(m/L^J\) such records for all sufficiently large D. More precisely an assumed violation leads to a simple cycle of price **exactly \(D/2\)** at the last step. The proof first excludes other dyadics when using its inputs. It makes no assertion about \(D/2\) in a graph already containing a dyadic.

## Bringing the circumference down to the arm scale

For the order comparison concatenate the packing by formal edges. No path in this augmented graph has more than m vertices, since breaking at formal edges gives at most h physical paths. Thus each arm has formal span at least D and \(U_i\ne V_i\). An arm supplies an off-packing path on at least \(D-1\) vertices, so \(h\le m/(D-1)\) when the family is nonempty. Formal edges are never used in a cycle.

Refine the bins into intervals of at most \(\lfloor D^{9/10}\rfloor\) sites. Drop the records alone in their ordered pair of refined bins. This costs
\[
                O((mL/D)D^{1/5})=o(m/L^J).
\]
For each other i use one partner j in that pair. Make an ambient graph \(X'\) consisting only of the two full supports and the two actual packing segments between corresponding ends. The target segment can be trivial. These segments lie in disjoint bins. The graph is connected and dyadic-free. It has only \(O(D^{1-\gamma})\) damaged sites for \(\gamma=\min(\epsilon,1/10)\), charging the two short segments, both accesses and exits, and the old W losses. A simple cycle not contained in one W and using its interior has to cross between its terminals. Indeed all attachments to W in this graph are there, and outside the two W's the construction is cyclic in series. Hence the circumference of \(X'\) is \(O(D)\).

Take \(W=G=W_i\) in [the rate theorem](return_gap_rate.md), with no deletion, ambient graph \(X'\) and a circumference bound \(B=C D\) with fixed sufficiently large C. Use the two packing segments, the other arm and the first arm's fixed parts for the physical outside return. It meets \(W_i\) only at its terminals. We obtain for the actual full arm prices, including an artificial zero at the bottom,
\[
                   \text{maximum gap }=o(D/L^c)                 \tag{1}
\]
for every fixed c. The fixed costs added to the first price fit the same estimate. This holds uniformly by taking a contrary subsequence of individual arms. The partner served only to prove (1). It need not be used again or kept free.

**Closing rule.** Take two retained arms i,j in one ordered pair \(U,V\). Join their targets along V. Suppose there are simple routes between their sources at every second integer in some interval of width \(\ge D/L^c\) and maximum at most \(D/16\), with the parity of the straight packing segment. Each must miss V and the two arm supports except at the designated source ends. Suppose also that the two arm minima and both straight segments sum to an even integer. The target segment costs at most \(D/128\), and both minima are \(o(D)\) by (1). Apply the [two-spectrum parity lemma](two_spectrum_parity.md) to the two full arm spectra, adding the target segment to the adjustable route. The width dominates the sum of the two gap bounds. The minimum sum with even the most expensive adjustment is below \(D/2\), and either arm alone can cost at least D. The resulting \(D/2\) cycle is simple, including at a repeated target. No parity gap estimate for a single arm has been used.

For that parity condition, first retain a common bit of minimum arm price plus the two endpoint coordinates on their oriented packing paths, losing at most half. Also retain one common \(e_i\), at most another factor two. The preceding proof of (1) used all the original records before these restrictions.

## Near tips

Assume at least \(m/L^J\) original records. Put
\[
   P=100(J+K+10),\qquad T=\lfloor D/L^P\rfloor .
\]
Drop also any records with \(a_i\) within \(6T\) of either end of its bin, at cost \(O(mT/D)=o(m/L^J)\) by source privacy. Suppose \(\gtrsim m/L^J\) remaining records have \(\operatorname{dist}_A(b_i,w_i)\le T\). Both tips then lie in \(U_i\). Some common ordered pair \(U,V\) carries \(\gtrsim D/L^{J+1}\) such records. Use its extreme sources for the two arms in the closing rule. Drop short ears associated to sources within \(6T\) of either extreme. Their number is negligible. All remaining short tips are strictly between the extremes.

Divide the intervening segment into windows of \(4T\) consecutive sites, truncating end windows. Use either of two offsets differing by \(2T\), choosing the one keeping most ears wholly inside single windows. This retains at least half, since no tip pair can straddle both sets of cuts. There are \(O(D/T)\) windows. Discard windows with fewer than \(T/L^{J+3}\) ears, losing \(O(D/L^{J+3})\) ears. Since each window has at most \(4T\) distinct sources of ears (the \(b_i\)'s), at least
\[
                      n\gtrsim D/(T L^{J+1})
\]
windows remain.

Write S for the savings from the straight price in one such window, allowing actual passages using that window and its own short ears only. The savings are nonnegative by the packing comparison, contain zero, have width at most \(4T\) and have gcd one or two since one ear can be used at prices differing by one or two. We check that, with \(E=J+K+6\),
\[
                         |3S|\ge T/L^E .                       \tag{2}
\]
Keep a most frequent lower price p among the at most \(L^K\) possibilities. Each ear spans strictly more than p since its second choice is longer. One may directly use [the equal-price count](linear_ear_signatures.md). Here is also a weaker direct count sufficient for (2).

Bisect the window successively to single sites. Assign each ear to the first cut separating its two ends. At a single cut order the e assigned ears by increasing left tip x, with right tips y. Take the largest remaining y as pivot, using all records up through that pivot as a group, then repeat on the suffix. For a nonpivot i preceding its pivot j the tips interlace strictly. Write \(s_i=y_i-x_i-p\) in these local coordinates. One reversal saves \(H=x_j-x_i+y_j-y_i-2p\), so
\[
                     s_i+s_j+H=2(y_j-x_i)-4p .
\]
These signatures decrease strictly on the nonpivots, since successive pivot y's decrease. The single savings of the pivots also decrease strictly. Thus \(3S_{\rm cut}\) has size at least \(e/2\), where \(S_{\rm cut}\) uses this node's interval and ears. If \(e>0\), zero and a positive saving also give at least two elements, hence excess over one at least \(e/4\). At one depth the node intervals are disjoint, so their savings add inside S. Their triple-sum excesses add as lower bounds by integer sumset addition. Some depth receives at least a \(1/O(L)\) fraction of the selected ears. This proves (2). We have counted sums only.

Retain at least half the windows with a common gcd and divide their savings sets by that gcd. This preserves (2). Group the retained windows into packets of \(r=\lceil 8\log(2L)\rceil\) (natural log), leaving a short leftover straight. Each packet, using one choice in each window, has at least \(T/(2L^E)\) sums. Indeed [Plünnecke–Ruzsa](https://arxiv.org/pdf/1101.3507#page=2) gives \(|Z+S|\ge |Z|^{2/3}|3S|^{1/3}\) for nonempty finite Z, starting at a singleton, and \((2/3)^r\log T=o(1)\). Each packet has gcd one, minimum zero and width at most \(4rT\). Their total excess cardinality is \(\gtrsim nT/(rL^E)\), greater than \(48\cdot 4rT\) eventually. The [uneven sumset lemma](uneven_sumsets.md) now gives a consecutive interval of at least half the total width up to rounding, in particular at least \(D/L^{J+E+4}\) for large D. Indeed the total width dominates that excess cardinality. Multiply back and reflect savings to prices. If the gcd is one, keep only the even savings in the interval. The width still exceeds \(D/L^{J+E+5}\) eventually. All routes stay on the source segment apart from their private ears and cost at most \(D/128\). Apply the closing rule.

## Remote tips

We are left with \(\gtrsim m/L^J\) records having \(\operatorname{dist}_A(b_i,w_i)>T\). Put
\[
                    t=\lfloor T/8\rfloor,\qquad R=\lceil L^{20(J+K+10)}\rceil.
\]
Subdivide every original bin into consecutive intervals of t sites (short last allowed), then every such interval into bins of at most R sites in the same way. There are \(O(m/R)\) tiny bins in total. We may discard records with \(a_i,b_i\) in different t-intervals, losing \(O(m L^K/t)=o(m/L^J)\).

Orient each short ear from b to w. It joins two different tiny bins. Keep one representative of each unordered pair temporarily. By [adjustable projection](adjustable_projection.md), using the actual one- or two-step choices on these ears and vertex-disjoint physical bins, the number of distinct ordered pairs is at most
\[
                    O(m R^{-2/9}\log^{14/3}(2R))=o(m/L^J).
\]
Consequently after discarding singletons in each **ordered** pair a positive fraction remains. Greedily choose two records at one ordered pair and remove all records touching either tiny bin. Each step removes at most \(2R\) records by tip privacy. We obtain \(\gtrsim m/(R L^J)\) pairs of ears with all their bin pairs mutually vertex-disjoint. Name one record in each the representative.

Group representatives by their source t-interval and their original long target bin V. There are \(O((mL/D)(D/t))=O(mL/t)\) groups. Some group contains \(\gtrsim t/(R L^{J+1})\) representatives. In this group **all** paired destination bins miss the source t-interval by remoteness, and all miss V since each contains its representative's w and refines the original partition. The second record need not have the same long target bin.

Take the first and last representatives in source order. Omit intermediate representatives within \(4R\) of either extreme, a negligible loss by distinctness. Both b tips in each remaining pair lie strictly between the extremes. Use any
\[
                        q=\lfloor t/(R L^{J+2})\rfloor
\]
remaining pairs. Replace the packing gap between their two b tips by both short ears and the packing segment between their two w tips. This uses just the two associated tiny bins on A. Different pairs use disjoint bins, and the remote bins are outside the entire source t-interval and V. The replacement interiors therefore miss the rest of the route. They also miss the two long arms. Fix one ear of each replacement and let the other vary at its two prices. If the common step is two, omit one replacement with odd change from the original gap if needed to make the total change even. If the step is one, keep just totals of the required parity. Thus we have all prices of the straight parity in an interval of width at least \(q-2\), with maximum route price at most \(t+q(R+2L^K)<D/16\). Since \(q-2\ge D/L^{P+20(J+K+10)+J+4}\) eventually, apply the closing rule. This proves the theorem.

## Three sockets

In [the adjustable-source geometry](adjustable_sources.md) suppose the chosen long arm has price maximum in \([D,2D)\) and fixed costs \(O(D^{1-\epsilon})\), shrinking \(\epsilon\) if necessary. Only this particular target is needed. W is 2-connected with at most three sites of loss, degree at least two there, all others at least three. Its circumference is at most twice the maximum terminal price by disjoint links to a longest cycle. The source-to-target spectrum has a unit change by [the spare lemma](spare_unit.md). Its minimum is \(o(D)\) by [recursive saturation](recursive_saturation.md) in W, or immediately for bounded inner distance.

To check the ordered-pair count, use one representative per unordered pair of original bins. A simple logical cycle of q bins visits each bin once and uses physical turns of at most \(D/128\) edges, including a trivial turn at a common target. All W choices on the cycle are simultaneous. The total minimum is at most \(qD/64\) eventually and the total maximum is at least qD. By [logarithmic amplification](logarithmic_amplification.md) there is a whole interval with total endpoint loss \(O(DL)\). For \(q>C L\) the upper end exceeds twice the lower, forcing a dyadic. The simple graph on bins thus has degeneracy \(O(L)\) by a longest path endpoint in each subgraph, proving the claimed count. Neither an individual fold nor a bound on the number of occurrences of a physical target was needed here.

This mechanism leaves open the supply of private changes at general sources. See [adjacent large pieces](adjacent_weak.md) for an application and [local checks](check_physical_intervals.py) with [receipt](check_physical_intervals.txt).
