# A two-step alternative to real pole tests on perfectly aligned rails

31 December 2026 UTC. This uses [many odd two-step pairs](numerous_terminal_runs.md), [power columns](power_columns.md) and [polynomial spacing with holes](polynomial_power_spacing.md). The two-step interval is used only to exclude unit stations. No assumption is made that the resources at two positions have a common power. For genuine ordinary physical columns the earlier [mixed aligned lemma](mixed_aligned.md) is stronger and has no volume loss. The point here is an alternative numerical criterion using odd pairs even when a price-two station is missing the specific extra odd price of that lemma.

## 1. Setting and conclusion

On \(n\to\infty\) positions \(0,\ldots,n-1\) allow arbitrary holes. At each other position use a unit edge, or the genuine price menu \(A_i\) of an ordinary chain at order below N, allowing its actual exterior leads. Require at each position one actual power price (possibly 1 or 2). Write \(p_i=\max A_i\) and suppose every ordinary chain has order at most \(n^D\) for fixed D. Assume the actual pair exclusions
\[
               a+b+2(j-i)\quad\hbox{is not dyadic}
                        \qquad(i<j,\ a\in A_i,\ b\in A_j).
\]
For example, this is the physical test on two disjoint equal-length rails advanced one unit each per position with private crossing arms between their tips. It also applies to a consecutive run of opposed caps with advance two. For every fixed \(0<\delta<1\),
\[
    \#\{\text{holes or positions of maximum above } n^{1-\delta}\}
                                  \ \ge n^{1-o(1)}.                \tag{1}
\]
As usual the right side denotes a bound \(n^{1-\epsilon}\) for every fixed \(\epsilon>0\) at sufficiently large n. This does not assert a fixed positive fraction. At a numerical power table the additional menu hypothesis has real content.

## 2. Counting places where two units in succession are missing

Treat maxima above \(n^{1-\delta}\) as additional holes, with h holes in all. Use the first dyadic L at least \(n^{1-\delta}\). Among the remaining sites call i a unit station if \(1\in A_i\), and call the rest even-power stations. No two unit stations are consecutive. To see that the latter class has cardinality at most \((n+2L)/2\), choose an even power \(Q_i\le L\) at each and use the two images
\[
                         i+Q_i/2,\qquad i-Q_i/2+2L.
\]
They are distinct by the two-image calculation. Equal signs would give a cycle at twice the larger power. Mixed signs require the site with the positive image to be later and give \(4L\). Thus there are at least \(n/2-h-O(L)\) unit stations. The number of pairs of consecutive positions **neither** of which is a unit station is \(O(h+L)\). Indeed the two pairs touching each interior unit station are disjoint as pairs from the ones counted by any other unit station, because two neighbors cannot both be units of the same pair.

Fix \(0<\eta<1-\delta\). Group the remaining stations with \(p_i>n^\eta\) by scales \(Q\le p_i<2Q\), Q dyadic. Include the unit stations if they also have such an alternative. Each supplies \(Q n^{-o(1)}\) different odd prices b with \(b+2\) also available by [the fixed-run location theorem](numerous_terminal_runs.md), taking the order exponent \(D/\eta\). This estimate is uniform because \(p_i\ge n^\eta\). At any such b put
\[
                            j=i+4Q-(b+1)/2.
\]
Both j and \(j-1\) are to the right of i. Neither can be a unit station, by combining a unit and respectively b or \(b+2\) to get \(8Q\). Record positions beyond the right edge as nonunits too. Only \(O(Q)\) new adjacent pairs have to be counted beyond that edge. Each missing pair receives at most \(4Q+1\) charges, since the source is within \(4Q\) and j then determines b. Hence the number of stations at this scale is at most \((h+L)n^{o(1)}\), and the same holds over all scales together.

If \(h<n^{1-\epsilon}\) infinitely often for fixed \(\epsilon>0\), choose \(\eta>0\) still smaller so
\[
   (1+\log_2 10)\eta<\tfrac14\min(\delta,\epsilon).
\]
Make the newly counted stations holes. All remaining sites now offer a power at most \(n^\eta\), while the hole count is at most \(n^{1-\min(\delta,\epsilon)+o(1)}\). Apply [the spacing inequality](polynomial_power_spacing.md#1-claim) with the dyadic rounded up from \(n^\eta\). Its upper bound for n is \(o(n)\), a contradiction proving (1).

## 3. A numerical version with no size assumption

Suppose merely that each served position offers one power as above, that all offered prices are at most a dyadic L, and that above a fixed threshold J every menu having maximum \(p_i>J\) supplies at least \(\epsilon p_i\) odd pairs \(b,b+2\). Then
\[
                                n=O_{J,\epsilon}(h+L)
\]
for h holes, with no graph condition apart from the pair exclusions. Indeed every such i has an interval of length at most \(4p_i+1\), starting at i, containing at least \(\epsilon p_i\) pairs of consecutive nonunit positions by the previous shift test, counting the next \(4L\) positions past the right end as nonunits. Select disjoint intervals greedily in decreasing length. Tripling each about its center covers all original origins. Thus only \(O((h+L)/\epsilon)\) positions could have maxima above J. Ignore them and use [polynomial spacing](polynomial_power_spacing.md#1-claim) with the fixed dyadic ceiling above J.

For example the numerical density premise for large maxima follows from [linear fixed-run counts](numerous_terminal_runs.md#5-stronger-conclusion-a-positive-fraction-for-each-parity) if ordinary arms have order bounded by the same fixed power of **their own** maximum. This premise for individual arms differs from a bound by a power of n.

[Finite arithmetic controls](check_linear_power_spacing.py) and [receipt](check_linear_power_spacing.txt) test the displacement equality, image counts and run-location multiplicities. They do not certify the hypotheses yielding the menus.
