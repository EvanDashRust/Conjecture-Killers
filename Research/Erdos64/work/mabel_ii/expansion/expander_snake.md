# Why a linear light-diameter lemma fails for three short rails

1 January 2027 UTC. The quadratic order of the [light-diameter estimate](expander_geodesic_gap.md) is sharp for fixed signed-term allowance. The following obstruction works even with a simple cubic 3-connected skeleton, dyadic-free physical subdivisions and three short disjoint paths guaranteed at every pair. It is a control for the geometry. The degree-two subdivision sites have not been given full stars, and the weighted examples are not conjecture counterexamples.

## 1. Geometry

Take integers \(m\ge3,\ K\ge1\), and a large positive integer Q. Make three rails from s to t with distinct open sites. The middle rail meets positions \(1,\ldots,2m\) in order, with vertices \(z_i\). At each position i use one further vertex \(a_i\) on one of the outer rails. Join \(z_i\) to \(a_i\) by a rung. Number the outer rails 1 and 3. For \(j=1,\ldots,m\) let \(r_j\) alternate 1,3 starting at 1. Put \(a_{2j}\) on \(r_j\) and \(a_{2j-1}\) on the other outer rail. Along each outer rail use its indicated sites in increasing position order. Both rails use s,t as ends, just like the middle rail.

This is a simple cubic 3-connected graph. Losing two internal sites on different rails leaves the third whole and every remaining rail segment meeting s or t. Losing two internal sites on one rail can strand a middle segment, but each of its sites has a rung to an untouched rail. Losing an end and an internal site uses the same rung test for any stranded segment. If both ends are lost the three remaining rails are connected by rungs.

Give s potential zero and t potential m, and let the potential at every even position be m, at every odd position zero. These potentials describe **weights**, not a distance along a shortest route. Orient each rail from s to t for pricing only. Use rung weight 3. For an oriented rail edge \(uv\), use the undirected price
\[
                 3(\phi(v)-\phi(u)+b_e Q),\qquad b_e=0\text{ or }1.
\]
Use \(b_e=0\) exactly on the following edges:
\[
        sa_2,\quad z_{2j-1}z_{2j}\ (1\le j\le m),\quad
        a_{2j-1}a_{2j+2}\ (1\le j<m),\quad a_{2m-1}t .
\]
Each of these really is a rail edge and costs \(3m\). In particular the even site of one pair and the preceding odd site of the previous pair on its outer rail are consecutive there. All other rail edges cost at least \(3(Q-m)\). After ordinary unit subdivision every simple cycle has length divisible by three, hence is not dyadic.

The indicated inexpensive edges and all rungs form one Hamilton path, from s to \(a_2,z_2,z_1,a_1,a_4,z_4,z_3,a_3\), continuing in these successive four-site groups, and finally t. Its length is
\[
                      d=3((2m+1)m+2m).
\]
At \(3(Q-m)>d\) this is the unique shortest s,t path. The portions on the middle rail are traversed **backwards**. The original three rails form a minimum-total-price theta at s,t, because at each cut between consecutive positions there are exactly three rail edges. Every disjoint triple must use all of them. They account for every rail edge, so no positive-price rung can improve the cost.

## 2. All signed tests on the graph

Use positions 0 and \(2m+1\) for s,t. On a simple cycle, every cut strictly between its extreme positions is crossed an even positive number of times, hence exactly twice. For each used rail edge the potential difference telescopes over consecutive position gaps, always in the fixed forward direction, regardless of its direction of traversal. Thus every actual cycle price is
\[
        3q_C Q+6(\phi_{\max C}-\phi_{\min C})+3r_C ,
\]
where \(q_C\) counts the Q-paying rail edges and \(r_C\le2m\) the rungs. Consequently **every signed combination of at most K cycle prices**, even with unrestricted repetition and no upper cutoff on a single cycle, differs from a multiple of \(3Q\) by at most \(12Km\).

Take \(A=13Km\) and choose \(B\) arbitrarily above \(1000 A^2\), with \(Q>B+12Km+d\). The hypotheses of the [geometric estimate](expander_geodesic_gap.md) hold with M the total graph price. The light graph at threshold \(A/2\) is the single displayed path of diameter \(d\gtrsim (A/K)^2\). In particular for fixed K its diameter is not \(O(A)\). Even for \(K\) a fixed power of \(\ln m\) the linear estimate fails with any fixed logarithmic correction.

The obstruction also works for a gap with \(B\) only a large constant times \(m^2\) by choosing Q a still larger multiple of \(m^2\). In that regime an ambient routing scale \(t\) of order \(m^3\) is enough for every three-path price bound, and the total order can be increased only with additional graph work. The example does not verify the density, full-star or expanding-host assumptions at a trial order \(u\gg t^2\). A further improvement via linear light diameter needs some such additional hypothesis, or a different arithmetic statement.

[Finite control](expander_groups_checks.py) and [receipt](expander_groups_checks.txt) build eight cubic examples and enumerate every actual simple cycle of the four smaller skeletons. The order formula, cuts and cycle prices are checked directly. The general residue argument is independent of the tests.
