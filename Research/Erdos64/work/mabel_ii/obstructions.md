# Exact obstructions and what still works at a repeated hub

1 January 2027 UTC. Each graph example without prices tests only circuit selection. The last construction tests necessary numerical price data. None is asserted to be a counterexample to Erdős #64.

## 1. A matching of rungs can have zero LP value in an opened atom

Take two disjoint r-site rails, corresponding rungs \(a_i b_i\), and two end vertices s,t. Join s to both first sites and t to both last sites. Complete by the single marker st. The resulting graph on \(2r+2\) sites is simple cubic and 3-connected for \(r\ge2\). For example it is obtained starting at \(K_4\) with one column and replacing the right end vertex by a triangle, one old neighbor per triangle site, r minus one times. This preserves 3-connectivity. With two deletions outside the triangle contract it, with two inside use the connected old graph minus the expanded vertex, and with one inside and one outside the surviving triangle edge still has a surviving exterior contact.

In the opening omit st. Designate just the r rungs. For each cut between successive columns, including the end caps, a simple cycle uses zero or both horizontal edges. Between its first and last visited column it uses both edges of every such cut, and has no capacity for a rung at an interior column. At each extreme it uses the rung or the pair of cap edges. Thus it uses at most **two** designations. Conversely every pair of the \(r+2\) possible extremes gives one such simple cycle. The triple LP, even with free reuse of outside edges, has value zero. The marked three-neighbor requirement holds with just s,t marked. There is no concentration of designated edges at vertices. The same example as a fully 3-connected host with st at a higher price shows why one cannot simply delete all larger edges.

After restoring the marker every subset of the r rungs can occur in a single cycle through st. Start from either rail and switch exactly at those columns. Every such path is simple, and there are \(2^{r+1}\) paths as each intervening cut is crossed exactly once. In particular the full integral and fractional coverage values are r when \(r\ge3\). Counting an s,t passage as a cycle without its marker would change zero to r. This is why the [terminal price check](layers.md#4-the-price-of-losing-a-single-marker-cycle) is explicit.

## 2. Even very strong connectivity language cannot replace dispersion

In a wheel all spokes meet at one vertex, so no cycle takes three. With all spokes and one rim edge designated, every qualifying cycle uses that rim edge and exactly two spokes. Coverage is at most three even fractionally under unit capacities. A triangle attains it. This particular LP upper bound uses the designated edge capacity. With the spokes alone even an outside-only LP has no column.

Fix three exterior sites a,b,c and add m private triangles. Link the three vertices of each triangle bijectively to a,b,c. Designate one internal edge of each triangle. This is a matching. For \(m\ge3\) the graph is 3-connected. After two vertex deletions there is an intact triangle joining the surviving exterior vertices, and every surviving triangle component reaches one of them (three private leads with distinct ends). A simple cycle either lies within one triangle or uses at most three of the triangles. Each visited triangle needs two of the three leads and no exterior site can be repeated. Thus **four** designated edges need not be selectable even with a matching of unrestricted size. Any three of the triangles can route a cycle through their three designated edges by using one of the two internal arcs between each pair of entering sites. This example does not satisfy the uniform component bound of a rigid opening. It tests the general graph theorem.

## 3. A necessary small-adjustment condition inside a star group

Under the [full-range tests](layers.md#1-setup-and-conclusions), consider two top edges in \([s,2s)\) at a hub, closing by a path of other slots. Use \(t,w\) there and let d now be the **worst combined deficit** in two h-site windows of their menus. Assume (4) there. Let the other slots have total negative toll at most \(s/10\). Select any subset of them with independent total menu V, maximum at most \(w\), containing at least two prices and having difference gcd one. Put \(k=|V|-1,\ H=\operatorname{diam}V\). If
\[
                k>d,\qquad H(3+\lceil2H/k\rceil)\le t/2,        \tag{1}
\]
the graph is impossible. Indeed as in §2 there, for \(v=\min V\) the three lists give every integer from \(v+2+t\) to \(v+p_1+p_2-t\). This pays more than the residual toll in signed excess. Unselected slots use their best true intervals. No width of the entire exterior path is presumed.

In particular on a short-toll tree return of [the layer proof](layers.md#5-where-exact-arithmetic-may-still-be-needed), when the combined deficit is \(o(s)\), the sum of smaller ordinary **nonbare** maxima, each \(o(s)\) uniformly, must be \(o(s)\) as well. Otherwise choose such slots up to a first small fixed positive fraction of s. Their unit steps give gcd one, and ordinary integer addition and linear cardinality give \(k\ge c\sum p_i\). The fraction can be chosen below both the w allowance and the threshold in (1). This is a physical use of many small movements on the same path. It leaves bare connectors, which have no price variation. The lower bound is strict in k.

## 4. A complete macroscopic fan and an aligned bank

Take a single rail of \(\Theta(M)\) consecutive unit sites with an arm to y at every site, in the genuine setting of [fan failures](../astra63/fan_failures.md#1-statement). Use actual slots in a common derivation at scale M, and require the full-range moving-window lower tests with error \(o(p_i)\) on the growing arms unless they already have a genuine positive relative excess. Then this system cannot persist as M grows. Indeed the prior fan test supplies a positive fraction of positions with \(p_i\gtrsim M\) missing even \([a,2a-1]\) for every a. None has positive excess. They contradict [the single-hub conclusion](many_scales.md#6-physical-uses-and-limits), including [the very high tail](translation.md#3-a-star-much-more-expensive-than-its-rail). No triple of incident edges was used.

There is a corresponding exclusion for the **marked ladder example** if each rung is a unit or a whole ordinary slot offering a power at least four, each rail is bare, \(r=\Theta(M)\), and the growing slots without positive relative excess obey the same lower tests. Indeed [aligned service](../astra63/mixed_aligned.md#counting-lemma) at a power S between \(r/64\) and \(r/32\) forces a positive fraction with maximum at least S. Only \(O(1)\) of these can have positive excess at a fixed positive fraction of their maxima, since two such with combined coordinate gap less than that excess give a dyadic. The rest contradict the one-label numerical theorem in the coordinate \(2i\). One can include the B columns of the cited aligned test with its additional price hypotheses. This argument is for the stated real arm types, not a general classification of all two-separations.

## 5. Short dense stars can survive the numerical tests

The following construction explains why the endpoint multiplicity condition in [layers §5](layers.md#5-where-exact-arithmetic-may-still-be-needed) does not follow from the approximate window bounds and a linear negative toll alone. Use m consecutive positions with a common extra center and one abstract whole-arm menu at each. Let \(q\) be the least power of two at least \(m^2\), with \(m\ge16\). In \(\mathbb Z/16\) put
\[
                     E=\{1,2,3,4,5,9\}.
\]
One has \(E-E=\mathbb Z/16\) and \(0\notin E+E\). For each i choose \(r_i\in[0,15]\) with \(r_i+i,r_i-i\in E\), possible by the difference property at \(2i\). Write \(d_i=16+r_i\), \(b=q/2-m-1\), and give i the whole-arm menu
\[
                     A_i=\{d_i\}\cup\bigcup_{j=1}^m[jq,jq+b].
\]
The maximum \(p=mq+b\) is \(\Theta(m^3)\). The minimum is bounded, a power and unit differences occur, gaps are \(o(p)\), and there are linearly many starts of every fixed run. Every interval I in \([1,p]\) has at least
\[
                  |I|/2-O(q+m^2)=|I|/2-o(p)
\]
prices by counting periods. The best interval excess equals \(-d_i\) for large m. In particular all tree path tolls on the bare rail are at most m, and every individual spoke toll is bounded.

Nevertheless **no pair** at distinct \(i<k\) hits a dyadic with the real offset \(k-i\). For two small prices, the total is at least 32 and its residue is \((r_i-i)+(r_k+k)\ne0\bmod16\). With a high price and a low price the total lies strictly between consecutive multiples of q, since \(b+31+m<q\). With two high prices use \(2b+m<q\) and the positive offset. Every dyadic at or above q is a multiple of q. The menus are pairwise incompatible in the signed-excess test too, since such an interval would pay for the short rail gap. In contrast the third-set calculation applies at these scales if three different arms could be used independently.

If fitting a polynomial price cap, the auxiliary order scale can be taken of order p, so there are only \(o(p)\) positions on this rail. Using m itself as the common logical scale would not respect the prior price bound. These are abstract sets, not terminal spectra of genuine graphs and not certificates of all the comparison tests in the repository. The bound does not contradict the [macroscopic fan theorem](many_scales.md). In particular this example is no obstruction to a further argument using the physical structure of small arms.

## 6. Constant loss on a positive-density row at its own price

Here is a simpler boundary for [the one-count proof](one_count.md). Arbitrarily close **fixed** densities below half are compatible with a positive-density numerical row at comparable price, even with linearly many starts of every fixed run below every fixed fraction of the maximum. The density of starts in the example can decline with that fixed gap.

Fix a dyadic fraction \(0<\alpha\le1/16\). Let q grow through powers of two, \(P=q^2,\ w=\alpha q\) a multiple of eight. On the interval \([0,P/2]\) use every position that is divisible by eight and has residue between 0 and w modulo q. There are \(\Theta(\alpha P)\) positions. At each give the **same** prices
\[
          A=\{P-1,P,P+1,P+2\}
           \ \cup\ \{t:q\le t<P,\quad
                           2w\le t\bmod q<q/2-w\}.
\]
Every pair price with positive position difference avoids dyadics. For two ordinary prices the sum of the residues lies strictly between w and \(q-w\), so adding a difference in \([-w,w]\) modulo q cannot give zero. The same check works with one special price. All relevant powers are multiples of q. Two special prices and a positive distance lie strictly between \(2P\) and \(4P\), by the spacing of eight. Powers, neighboring odd prices and small integer sums \(2P+j,\ 1\le j\le4\), are all present in the appropriate menus or pair sums without the positive shift.

The largest gap is \(O(q)=o(P)\), the minimum is \(O(q)\), and the longest run has length \(\Theta(q)\). Every fixed positive fraction of P has, in its prefix, a linear number of starts of each fixed run, of either parity. Yet on every such prefix the density tends to \(1/2-3\alpha\), uniformly for fractions bounded below. The best signed excess is negative of order q. The positions and menus here are abstract and do not assert the existence of any ordinary pole, full-star completion or actual absence of smaller comparison obstructions. [Checks](check_fan.txt) include the mixed sums for \(\alpha=1/16\). In particular the single-count test cannot be reduced to *some* fixed lower density based on the long-run and mesh information alone.
