# Parity and exact length through arbitrary many-port regions

There are two independent inputs. The [compatible-cycle argument](compatible_long_cycle.md) is purely combinatorial. Its following strengthening uses one standard linkage theorem. The sumset argument below uses a result of Lev.

## An even long cycle for arbitrary turn bits

Keep the hypotheses of the compatible-cycle theorem, and give each allowed turn a bit. One may give each edge a bit as well. There exists a compatible simple cycle with zero total bit and with the **same lower bound (1)** up to a constant depending only on t. These bits need not come from a vertex coloring or a potential at the incidences.

In fact one can replace the cycle conclusion in that proof by a subdivision of \(K_{3,3}\) with every branch path at least the length in (1) and all turns at its sites allowed. For the matched auxiliary graph J, the lifting doubles each branch path and uses separate intermediate sites, with the actual allowed pairs there. At branch sites, every pair in the lifted subdivision remains allowed by restriction. Thus the same minimum-order proof applies. At the ends of the polynomial-degree and \(t=1\) arguments it suffices to get the indicated long subdivision from a simple graph of edge-to-site ratio A in which all turns are allowed. We give that detail.

For large A one can pass to a subgraph of connectivity greater than \(s=\lfloor A/4\rfloor\). Minimize order v among subgraphs with \(v\ge2s+1\) and more than \(2s(v-s)\) edges. Such a graph exists by the density, and \(v=2s+1\) is impossible by simplicity. Its minimum degree exceeds \(2s\) by vertex deletion. A separation of order at most s would give two smaller graphs, each of order at least \(2s+1\) by the degree condition. Their edge upper bounds by minimality sum to at most \(2s(v-s)\), impossible.

Specify six distinct sites. For every incidence of \(K_{3,3}\) grow a separate path from the assigned site of length \(\lfloor s/100\rfloor\). Greedy growth is possible since the degree exceeds the total number of sites to avoid. Avoid all six sites after leaving the start. Delete the six sites and all arms except their 18 distinct final sites. This costs at most \(6+18\lfloor s/100\rfloor\), so the remaining graph has connectivity at least 90 for large s. By [Thomas and Wollan, Corollary 1.3](https://thomas.math.gatech.edu/PAP/klink.pdf#page=2) it is 9-linked. Pair the 18 sites according to the nine edges. The nine vertex-disjoint paths realize the asserted subdivision with branch lengths \(\Omega(A)\). Neither the arms nor the links use other branch vertices.

In the subdivision take the nine cycles given by two vertices from each part. Each branch path occurs four times. Every turn at a branch vertex occurs twice, by varying the other vertex from the same part. Hence the sum of all nine bit totals is zero modulo two. Since there are nine totals, one of them is zero. This proves the assertion.

## A menu bound with a parity option

Let a compatible simple cycle have l turns. Charge the outgoing connector to each turn for pricing, using an arbitrary cycle orientation. Write \(A_i\) for the menu of total prices on turn i including that fixed charge. Let \(a_i,b_i\) be its extrema and \(w_i=b_i-a_i\). Assume for positive integers P,n
\[
        w_i\le P,\quad |A_i|\ge n\ge2,\quad
        \gcd(A_i-a_i)\in\{1,2\}.
\]
Set \(A=\sum a_i\), \(B=\sum b_i\) and \(J=100\lceil(P+1)/n\rceil\). Suppose \(l\ge2J\), \(A\ge4\) is even and
\[
                           B-2A\ge(3J+1)P .
\]
Then \(\sum A_i\) contains a dyadic. Costs and powers are in edge units.

Choose the more frequent gcd g. Reserve \(3k\) of its occurrences, where \(k=3\lceil(3P+1)/(3n-4)\rceil\). Then \(3k\le J\). Group the normalized sets, translated by their minima and divided by g, in triples and add within each triple. Each of the k resulting sets is in \([0,3P]\), contains zero, has gcd one, and has at least \(3n-2\ge4\) elements by the elementary integer sumset inequality. Apply [Lev, *Consecutive integers in high-multiplicity sumsets*, Corollary 1](https://arxiv.org/pdf/0806.4580#page=4) with interval parameter \(3P\), cardinality \(3n-2\), and k strictly larger than \(2\lceil(3P-1)/(3n-4)\rceil\). This yields an interval of length at least \(k(3n-3)>3P\). Restore g and take only even increments. There is an even grid of width at least \(2P\), using only reserved menus, at offset between zero and \(JP\). All minima outside the reserve are still available.

For every unreserved menu one can add its width by switching to its maximum. Use single even widths and pairs of odd widths, leaving out at most one width. The grid translates by even jumps at most \(2P\). Thus all even values from some even \(A'\le A+JP\) up to some even \(B'\ge B-(J+1)P\) occur. Since \(B'\ge2A'\) this gives the dyadic. No turn with a particular parity change was assumed available.

## Physical form

Let a simple quotient have nonempty disjoint physical regions, and for each edge one fixed simple connecting path of a positive length between assigned ports. The connector interiors are disjoint, off all regions, and all connectors distinct. At a visited region use a physical simple path between its two indicated ports, entirely in that region. Allow a zero path for equal ports if needed. On a logical simple cycle of length at least four all these choices realize a single physical simple cycle. A connector contributes once and the only intersections are consecutive ends, suppressing a zero turn. Neither repeated visits nor pairings inside a region are required. A chosen subgraph with one connector per pair also suffices.

Call a turn usable if it has a price menu of internal paths with extrema d,b, width at most P, at least n prices, gcd of differences one or two, and
\[
                b-2d-\tfrac12(c_1+c_2)\ge\gamma>0 ,
\]
where \(c_1,c_2\) are the lengths of the two connectors. Only one such menu per usable turn is needed. Suppose every \(t+1\) incidences at any region contain a usable turn. If the edge-to-site ratio D is sufficiently large for t and
\[
 \frac{c_t D^{1/t^2}}{\log^3(2D)}
     \ \ge\ \max\{4,2J,(3J+1)P/\gamma\},
\]
the physical graph contains a dyadic. Use the even long cycle with the parity of d on each turn and the parity of the connector price on each edge. Then \(A=\sum d+\sum c\) is even, and summing the displayed gain gives \(B-2A\ge\gamma l\). The menu bound applies.

For unit connectors, if for every triple of distinct incidences the sum of its three \(b-2d\) values is at least four, some pair has \(b-2d\ge2\). Thus the gain test holds with \(t=2,\gamma=1\) if all the indicated menus meet the width, size and gcd requirements. No degree-three assumption on the quotient is needed. Conditions on local triples can also be checked just on the selected incidences. An all-port **mean** inequality alone is insufficient for the hypothesis. A bare graph with singleton regions does not supply the gain, and a large region may have too few usable ports relative to its menu widths. No assertion is made that the test applies automatically to a minimum counterexample.

Written argument with the two stated external inputs. No Lean check.
