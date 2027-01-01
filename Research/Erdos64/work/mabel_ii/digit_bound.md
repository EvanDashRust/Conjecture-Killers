# A finite digit bound for short rows

1 January 2027 UTC. This strengthens [dyadic support](dyadic_support.md) and gives a second proof of its use in [the two-count ceiling](two_counts.md). It bounds counts at one scale in terms of the binary digits of the actual test heights. The dependence on normalization is explicit. No condition on the order of a physical graph is required for this numerical estimate.

## 1. Estimate

Let n be a positive integer. Use distinct integer positions in a segment of diameter at most n. At each position i take \(A_i\subseteq[1,b_i]\), \(P\le b_i\le2P\), with P a power of two, and \(|A_i|\ge b_i/2-D\), \(D\ge1\). All pair sums at different positions, with their positive separation added, must miss the powers of two from four on. Define \(k_n(b)\) to be the least number of signed **integer** powers of two whose sum has distance at most \(64n\) from b, allowing repeated powers, either sign and the empty sum. Then for any integer \(k\ge1\)
\[
        \#\{i:k_n(b_i)\ge k\}
          \ \le\ C\left(\log^2(2P)+\frac{n+D}{k}\right).                \tag{1}
\]
One can use \(C'\) absolute and \(\log^4(2P)\) instead in the tied-label layout provided the extra stem is common inside a label. In this version assume \(0\le v_y\le D\) and \(v_y\le P/2\), with the shifted \(A_i=A_i^0+v_y\) used between different labels and \(A_i^0\) within each label. In **the tied estimate only**, replace the tolerance \(64n\) by \(64n+D\) in defining k. Both estimates also apply on a bounded number of price bands at proportional cost.

## 2. Proof

Use the untied layout first. Small P compared with n causes no issue: for \(P\le128n\), four copies of a power of size at most \(128n\) suffice for approximation within \(64n\) throughout the range, so use spacing. Assume \(P>128n\). Delete all positions having some prefix of surplus above \(8n\), costing \(O(\log^2(2P))\) by truncation at the first maximum and [the strict suffix test](../astra63/rail_tail.md#how-many-at-one-scale). Work on the remaining list with \(k_n(b_i)\ge k\). We may suppose \(k\ge5\); for smaller k use spacing.

Choose a position of least height \(b_*\) and put \(a=2P-b_*\). By the complexity condition \(a>64n\). At power \(2P\) the [minimum-height calculation](dyadic_support.md#2-the-minimum-height-computation) now gives a common prefix of height a at every other position, of surplus at least \(-C(n+D)\). When necessary trim the other height at \(2P-1-v\), costing at most \(n+1\), and then restore \(1+v\) places at the shortened prefix endpoint. Here v is the separation from the witness.

Starting with \(a_0=a\), let d be the next strictly larger power of two than the current \(a_j\). Stop if \(a_j\) is within \(64n\) of zero or a power of two, inclusive. Otherwise put \(a_{j+1}=d-a_j\). These are decreasing positive integers and the d values strictly decrease. If r steps were completed, unwinding the subtraction writes \(b_*\) up to error \(64n\) as at most \(r+2\) signed powers (including \(2P\)). Hence \(r\ge k-2\).

On any pair of separation v use the actual drop \(a'\mapsto d-1-v-a'\) at each of those r steps, starting both lengths at a. Their common length at step j is exactly \(a_j\) or \(a_j-1-v\) according to the parity of j. Since both \(a_j-d/2\) and \(d-a_j\) exceed \(64n\) before the step, all comparisons are licensed. The midpoint neighborhood of radius \(5n\) is compared, including the shifts by the positions translated to start at zero. The sum of the uncovered counts on a pair over **all r steps** is \(O(n+D)\) by surplus telescoping. The [guard calculation](short_fan.md#3-the-descent-of-the-common-prefix) gives
\[
                        r\binom{t}{3}/(2t)\le C t(n+D)
\]
for t interior positions if \(t\ge3\). Thus \(t=O((n+D)/k+1)\). The same bound plus three covers the minimum and two guards, proving (1).

For tied labels first count the oversized prefix surpluses using one representative per label, then the strict-suffix test again for unshifted prices within each affected label. This costs \(O(\log^4(2P))\) sites. Each remaining group with the required shifted complexity has size \(O(\log^2(2P)+(n+D)/k)\), by the untied result on the unshifted heights, which lie in \([P/2,2P]\). Indeed a shorter signed representation within \(64n\) of the unshifted height would approximate the shifted one within \(64n+D\). For the common minimum drop omit the minimum's entire group from the compared list, and for the two guards omit their respective groups from the centers. The guard cost is unchanged because all comparisons involve different labels. The three groups cost at most three times the preceding bound. If too few groups are available to perform the procedure the same total suffices. This proves the tied estimate.

## 3. A cutoff with alternating leading digits

For \(P/n\to\infty,\ D=O(n)\), a test height
\[
                     b=\lfloor 4P/3\rfloor+O(n)
\]
has \(k_n(b)=\Omega(\log(P/n))\), also at tolerance \(64n+D\). For an integer within this tolerance, divide by \(2^h\) rounding down, with h the smallest nonnegative integer for which \(2^h\) exceeds four times the total allowed distance from \(4P/3\). Its high binary digits then equal exactly the digits of \(\lfloor4P/(3\cdot 2^h)\rfloor\), since the fractional part before rounding is \(1/3\) or \(2/3\). These leading digits alternate and have \(\Omega(\log(P/n))\) runs of ones. Starting at zero, adding or subtracting a power of two changes the number of maximal blocks of ones by at most one, as seen by the single carry or borrow. Add the positive terms first and then subtract the negative ones so all intermediate integers are nonnegative. Truncation of low digits cannot increase the number of runs. This proves the claimed lower bound.

Consequently the number of such sites on an ordered list, **even with tied labels**, is
\[
                     O\left(\log^4(2P)+\frac{n}{\log(P/n)}\right).       \tag{2}
\]
The same argument works for any fixed positive rational with an odd factor in its reduced denominator, by the nonconstant periodic tail of its binary expansion.

## 4. Applying the finite estimate to the private arms

In [two counts §5](two_counts.md#5-high-two-parity-arms-and-the-reason-for-the-two-counts), for the final high bands \(s\ge P_{\rm cap}/A\) one can simply **fix every other F position at its minimum** when testing the selected f. Their summed cost is \(O(B/K^2)\), and all other costs, including a stem when applicable, are \(O(s/K)=O(W)\). Use the one or two individual f tests at these offsets. Their heights are comparable with s. For the \(4/3\) test (2) is already \(o(W)\) at \(n=2W\), since \(K^{20}\le h\le P_{\rm cap}\). If necessary split the shifted heights into two bands.

For two tests with a fixed irrational ratio, at every position the **larger** of the two complexities tends uniformly to infinity. Otherwise on a contrary sequence divide the two signed representations by s. Representations of bounded length can be assumed to have distinct powers by cancellation and carrying. The largest remaining term is at most \(2^k\) times the positive represented integer for at most k terms, by subtracting the geometric series of the largest possible smaller terms. Hence, after subselection, each normalized signed term tends to zero or to a signed power of two with integer exponent. The approximation error after normalization tends to zero. Both limiting sums are positive dyadic rationals with irrational ratio, impossible. Apply (1) in the bounded list of comparable bands to the test of greater complexity at each position. This proves \(o(W)\) without any assumptions on empirical distributions. The other estimates in the proof are unchanged.

This finite proof needs only the dyadic reflection and strict-suffix tests, along with the prior ordinary graph inputs for its application. In particular a receipt verifying subtraction and carries cannot certify the existence or placement of a graph menu.

[Finite checks](check_dyadic.py) with [receipt](check_dyadic.txt) test the exact prefix drops, the surviving offset, the cuts on sums of menus, alternating digits and the rounding for the irrational ratio. In particular when testing only at a dyadic height P with deficit \(O(n)\), there is a short numerical row of n positions. At \(P=64n^2\) for n a power of two, use \(\{4n+1,4n+2\}\cup[P/2+1,P-8n]\) at every position. The two small, mixed and two large prices plus any positive position gap below n lie respectively strictly between \(8n,16n\), between \(P/2,P\) and between \(P,2P\). The nominal height is P. This tests (1), with a cheap minimum and a unit difference but no early runs of arbitrary fixed length. The example is not an ordinary graph or a counterexample to the ceiling.
