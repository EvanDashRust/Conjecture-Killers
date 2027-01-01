# What one count on a very short rail forces about every other count

1 January 2027 UTC. The obstruction in [short fan](short_fan.md) has a useful exact form. Dense short rows force their near-half prefix lengths into **dyadic rationals** after division by the same power of two. This works for several specified lengths per menu, even for lengths of different submenus of the same physical arm. There is no hypothesis of runs, of bounded gaps, or of a cheap opposite parity.

## 1. A simultaneous conclusion

Take distinct positions \(x_i\) in an integer interval of diameter n, \(n\to\infty\), with at least \(\alpha n\) of them for a fixed \(\alpha>0\). Write P for a power of two with
\[
                     n=o(P),\qquad \log^4(2P)=o(n).
\]
Use any finite number t of tests per position. For each fixed test take a set \(A_i\subseteq[1,b_i]\) with
\[
                  0\le b_i\le C P,\qquad |A_i|\ge b_i/2-Cn .              \tag{1}
\]
At \(b_i=0\) the empty set is allowed. At distinct positions the two sets for that test avoid dyadics on adding the positive separation. There need be no comparison between different tests. Record the t heights at each position, divided by P, and take a weak limit of the uniform empirical probability measures on this compact box. Then **almost surely every coordinate belongs to**
\[
           \mathcal D=\{a/2^k:a,k\in\mathbb Z,\ k\ge0\}.                 \tag{2}
\]
In the untied case, within a fixed height band, the subtraction process below takes boundedly many steps for any limiting height with a fixed positive amount of mass at or above it in that band. The bound may depend on that mass.

There is the same conclusion with ordered tied labels as in [count fan §2](count_fan.md#2-ordered-lists-with-tied-labels). Use \(A_i=A_i^0+v_y\) for the test at different labels, where \(v_y=O(n)\) is a nonnegative integer common within a group and groups are consecutive. The unshifted sets obey the avoidance test within a label and have the same count to \(O(n)\) at their own heights \(b_i-v_y\). Thus the normalized limiting coordinates do not depend on whether the shifts were included. Replacing a zero-height test with an empty set under such a shift is harmless.

## 2. The minimum-height computation

We recall the part of [short fan §§2–3](short_fan.md#2-the-surplus-and-its-exact-accounting) that does not use runs. Restrict one test to a positive-density list with heights in \([Q,2Q]\) for a power \(Q\asymp P\). Exclude those with a prefix of surplus \(2\,\#-\text{length}>n\). This costs \(o(n)\): truncate at the first maximum and apply [the strict suffix test](../astra63/rail_tail.md#how-many-at-one-scale) at each height scale above n, costing \(O(\log^2(2P))\). In the presence of ties use one violating representative per label first and then use the unshifted test there, costing \(O(\log^4(2P))\). A violating shifted prefix has a violating original prefix. Fix this deletion **before** any further restriction. It is valid uniformly for all sublists.

Suppose the least surviving height \(b_*\) satisfies
\[
                         b_*/Q\to \tau\in[1,2].
\]
Then \(\tau\) is dyadic rational. If \(\tau=2\) there is nothing to prove. Otherwise a reflection at \(2Q\) against a position of minimum height gives every other menu a common true prefix count through \(a_0=2Q-b_*\) of half up to \(O(n)\). To check this, trim the other height, if necessary, at \(2Q-v-1\) for pair distance v. This costs at most \(n+1\). In the reflection both suffixes have the same length. Removing them **increases the sum of the two surpluses by twice the number of jointly missed places**. The surplus upper bound n on each side therefore gives the claimed lower count on the other through \(a_0-v-1\), and hence at \(a_0\). These are nominal heights with no occupancy requirement.

Starting with \(\lambda_0=2-\tau\), until an integral power of two is reached (negative exponents permitted), set
\[
                  \lambda_{j+1}=d_j-\lambda_j
\]
with \(d_j\) the next higher power of two. At each fixed number of nonterminal steps the reflected blocks in the drop at power \(d_j Q\) have positive limiting fractional width. Pair lengths on that step are \((\lambda_j+o(1))Q\). In particular they license the entire \(5n\)-neighborhood of the reflecting midpoint for large instances. On every pair the **sum** of the double-miss counts over all these steps is \(O_C(n)\), since the two surpluses start at \(-O_C(n)\) or better, are bounded above, and telescope with no further trims.

Use first and last guards for the common list. As in [short fan §3](short_fan.md#3-the-descent-of-the-common-prefix), at every step each interior center forces reversal of one binary word at distances through \(2n\) about \(d_j Q/2-x_i\), except at distances charged to three guard pairs. Translate the leftmost position to zero for this calculation. For k interior centers, a single step costs at least \(\binom{k}{3}/(2k)\) exceptional center-distance pairs by the three-midpoint count, whereas **all steps together** cost \(O_C(kn)\). Since \(k=\Omega(n)\) the number of steps is bounded. An infinite nonterminal iteration is impossible. Working backwards by subtraction proves \(\tau\in\mathcal D\).

With ties, if the largest group in this restricted list has \(o(n)\) sites, omit the group of the minimum from the compared positions, then omit the first and last remaining groups from the centers. The only comparisons used have distinct labels. If there is a linear group, restrict to that label with unshifted sets **before choosing the minimum**. This last operation would change a prescribed minimum. We handle it at the level of distributions next.

## 3. Passing to distributions without losing a rare minimum

In the untied case or when all groups have size \(o(n)\), fix one coordinate and a positive nondyadic number u in the support of its marginal. Use the single band with that u strictly inside its normalized range. If u is an atom or has positive mass above it **in this band**, restrict to surviving positions in this band of height at least \((u-\delta)P\), with \(\delta\downarrow0\) slowly. These have positive density and their minimum tends to u after division by P. Indeed the mass in each fixed neighborhood of u is positive by support, and there is a fixed positive lower bound on retained mass as the threshold increases to u. The discarded \(o(n)\) violations cannot change these facts. The minimum computation contradicts nondyadic u since \(Q/P\) is a fixed power of two. In each dyadic band at most its top support point could remain as a nonatomic exception, hence a null set. Countably many bands suffice. Zero and all band boundaries are dyadic rationals.

For general ties an alleged positive mass off (2) need not be at the minimum of a large single label. Order the groups by decreasing size, passing to a subsequence with all normalized group masses converging. Each with positive limiting mass has an empirical sublimit after a further diagonal subsequence. Its unshifted tests give (2) by the untied result. Remove an initial list of these groups of length tending to infinity sufficiently slowly, so that the removed empirical submeasures converge to the sum of their limiting submeasures. This uses ordinary diagonal convergence against a countable dense list of continuous functions and summability of the masses. If only finitely many have positive limiting mass, remove those. The remaining mass either tends to zero or the largest remaining group is \(o(n)\), so the same conclusion holds by the preceding paragraph. Finally intersect the finitely many full-measure coordinate conclusions. This proves §1.

## 4. Two ways of contradicting the conclusion

Fix any positive irrational \(\rho<1\). Suppose there is a height \(b_i\asymp P\) and a nonnegative residual height \(a_i=O(P)\) at each site. Let three tests at that site have nominal heights
\[
                 a_i,\qquad a_i+\lfloor\rho b_i\rfloor,\qquad a_i+b_i
\]
up to additive \(O(n)\) errors. These errors are allowed in either direction if (1) still holds. A weak limit would have dyadic rational differences \(u>0\) and \(\rho u\) from the first coordinate, impossible. A second version needs only the first and last heights if \(b_i/2^j\to 4/3\) uniformly for powers \(2^j\asymp P\). The limit of their difference belongs to a **finite set** of power-of-two multiples of \(4/3\), all outside \(\mathcal D\). The same works for any fixed positive nondyadic rational or irrational in place of \(4/3\).

The qualification on the scale difference is important. If using a rational ratio of the two changes without controlling their positions relative to powers of two, both differences can be dyadic rational. For example \(u=3/2\) and \(u/3=1/2\) would not give a contradiction. None of these arithmetic tests presupposes the irrationality of a physical price. All prices and all actual cutoffs are integers.
