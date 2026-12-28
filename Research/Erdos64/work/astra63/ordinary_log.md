# One logarithm for the ordinary terminal spectrum

**Finite written theorem.** Let G be a finite simple graph of order n avoiding all simple cycles of length \(4,8,16,\ldots\). Let z be its number of vertices of degree below three. For any two prescribed distinct connected vertices, take a longest simple path P between them of length m, and let k count all **actual** simple path lengths between those same vertices. Put \(q=k-1\).

Assume \(|G|\) is at most the unrestricted minimum order of a counterexample to Erdős–Gyárfás, allowing infinity. Set \(d=m-5-4z\). Under the stronger assumption \(|G|\le N\) for the [one-defect minimum](terminal_comparison.md), take \(d=m-1-4z\). Then
\[
                  d\le 10^{86} q \log_2(2m).                    \tag{1}
\]
In fact for \(d>0\),
\[
         \boxed{\quad q\ \ge\
               \frac{d}{10^{90}\log_2(2+\min(m,n/d))}\quad}.    \tag{2}
\]
The comparison at the unrestricted order is literal, including equality. No degree cap, host connectivity or physical volume bound is imposed. The constants are chosen for ease of verification. They have no claim to sharpness. This argument uses neither the limiting-law inputs nor a rate at which the [ear localization](ear_localization.md) becomes effective.

## Counting assigned positions, before using any minimality

Use the [three-rail and two-rail proof](tripod_rails.md), [grouped extension](grouped_tripods.md), [normalized tripod savings](tripod_normalization.md) and [tree version](tree_normalization.md). They give the following assertion for **any** collection of vertex-disjoint trees meeting P just at their leaves. If a tree has f leaves, order them on P, take consecutive batches of five, and in each use the first, third and fifth as a triple. All three pair substitutions strictly shorten their spans. Indeed for two leaves with an intervening leaf the two distances to the middle leaf sum to at most the outer P span. They exceed the direct tree distance by twice the positive length to the intervening leaf from the path between the two other leaves. Thus
\[
                        \sum\lfloor f/5\rfloor\le 10^{84} q .    \tag{3}
\]

For the constant in (3) see the ledger below. The common-price result (2) of [the volume proof](volume_spectrum.md#two-ways-to-pay-for-marked-positions) bounds the number of distinct tips of any family of strictly shortening private ears of **one** price by \(10^{21}q\). Indeed take one per distinct left tip and then reflect, using \(F=2\cdot10^{18}\) in the mark induction. In particular this pays for all chord sites.

Of the \(m-1\) interior sites leave aside the chord sites and those of degree below three. Assign each other site to one incident component off P. In each component with at least five assigned sites take a tree joining them with the assigned contacts as leaves, one joining edge per contact. One can use a spanning tree in the component and prune all other leaves. Different trees are disjoint even on P. By (3) the assignments cost at most \(5\cdot10^{84}q\) plus four per component, allowing also those with fewer than five assignments. At most \(4z\) pays for the low sites on P and the components with a low site off P together.

## Just one power witness per remaining component

Let W be a remaining component with at least one assignment. Every site of W has degree at least three in G. If two distinct contacts on P share a neighbor in W, take that two-edge ear. Otherwise replace **all** its contacts by one new vertex, using just W and the edges to the contacts. The comparison is simple and preserves all W degrees. If the new vertex is a leaf, drop it. If this graph has no dyadic then it is a nonempty one-defect witness of order at most \(|W|+1<n\). This is impossible if \(n\le N\). In the unrestricted-order comparison any such W costs
\[
                              2|W|+1\ge n ,
\]
by identifying the bivalent vertices of two disjoint copies of the witness, or using a defect-free witness itself. The resulting graph is simple, every crossing cycle would have to repeat the common site, and all degrees are at least three. At most one W can cost this much since all the components together miss at least the two ends of P.

In every other case the folded dyadic must visit the merger and open between distinct contacts, since the contrary would give a physical dyadic. This gives one ear of power price \(p\ge2\) per component, lengths counted in original edges. The span strictly exceeds p by longestness and exclusion of a \(2p\)-cycle. At a fixed price the projection on the tips is simple, by the same \(2p\) test. Every projected dyadic would lift with multiplier p, since different witnesses have private open interiors. Thus the projection is 2-degenerate by the unrestricted order comparison. Its vertices are on P, missing at least one site of G since the witnesses have interior vertices. The comparison uses no upper bound on the number of P incidences of W.

By the common-price estimate, the number at each p is at most \(2\cdot10^{21}q\). There are at most \(\lfloor\log_2 m\rfloor\) possible prices. Counting the assignments as above proves (1). Moreover each witness occupies \(p-1\ge p/2\) private sites. If \(d>0\) then \(q>0\). Take the price count only up to \(\min(m,n/q)\) and pay the tail above \(n/q\) by at most \(2q\) witnesses. Thus
\[
                  d\le10^{86}q\log_2(2+\min(m,n/q)).
\]
For \(r=d/q>1\) the logarithm is at most \(L+\log_2 r\), where \(L=\log_2(2+\min(m,n/d))\). The inequality \(r\le10^{86}(L+\log_2 r)\) implies \(r\le10^{90}L\), by substitution and monotonicity of \((L+\log_2 r)/r\) above that threshold. This proves (2).

## Numerical ledger for (3)

Here m temporarily denotes the number of rail records. The constants below only record inequalities in the written induction. Use elementary lower bounds of one for nonempty systems with \(m<10^5\).

* In both rail selections use \(\eta=10^{-12}\) for the fraction of the original m in each of four groups. The cutoff \(m/(4\cdot1001^3)\) exceeds this. For three rails, at least \(3m/4\) records survive on the full list, one choice excludes at most \(6m/1000\) and 100 disjoint tuples suffice. The half-list case on two rails needs only ten disjoint tuples. The split X-bin pair, when used, also retains more than \(\eta m\).
* Use \(c_0=10^{-4}\) for (2) of the rail proof. With at least half as many blocks as joins, triples give at least a sixth of the join count including the unchanged option. Otherwise retain mass at least \(1/16\) in the chosen parity. Even after splitting ties from nonties, each nonempty retained block pays at least one quarter of its mass in excess differences. This covers the grouped version.
* Take \(\sigma=10^{-30}<c_0\eta^2\) for three rails. For (3) of that proof one can take \(c_1=10^{-43}<\eta\min(c_0,\sigma)\). In (4) one may use \(\eta m\) for the induction group size and \(10^{-13}m\) for the lower bound on \(|3B-B|\). Strict drops, repeated groups, the second inversion and the disjoint changes cost at most five times the latter set size in all, using the excess contributions for repeated groups.
* In the double-X displacement selection at most 201 whole pairs are lost per unit of charge, including the small case. In each large block at least d/8 pairs are available for one comparison. For the tied case use the changes along X. Otherwise at least \(3d/4\) occurrences survive, accounting for at least \(3d/8\) pairs before selecting one of two kinds. In one kind or the other the charges total at least \(\eta m/402\). Use half the cardinality as excess when there are at least two choices. Thus in (6) take \(c_4=10^{-17}, c_5=10^{-61}\). Taking \(\rho=10^{-80}\) suffices since
  \[
            \rho<\min(c_0\eta^2,\ c_4^3\,10^{-13},\ c_5\eta).
  \]
* At a cut each straddling tree with t marked triples has at least \(3t/2\) leaves on its larger side and hence at least \(3t/16\) retained pairs. The two orientations and \(|Q|\le2(|Q|-1)\) on each nonempty subfamily give a cut charge at most \(10^{82}(|Q|-1)\). The normalized width constant \(10^7\) is smaller. Use \(F=10^{82}\) in the [mark induction](volume_spectrum.md#an-induction-on-marked-positions) to get (3).

## Controls and application

Run `python -B check_tripod_normalization.py` for [the finite checks](check_tripod_normalization.txt) of the path reconstruction, tree measure and numerical inequalities. Use the [earlier controls](check_power_rails.txt) for the common-price and median checks. These do not replace the proof for arbitrary chain lengths or the grouping induction. See [the per-edge consequence](edge_odd_count.md) for odd parts and circumferences at the two distinct comparison orders.
