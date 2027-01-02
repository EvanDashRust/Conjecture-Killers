# Detecting large signed relations with one physical choice per window

2 January 2027 UTC. The [four-price collision](radial_four_prices.md#2-paying-for-two-differences-at-one-of-many-independent-windows) uses two differences at a failed window. One can allow a **polynomially growing** number t of differences at the same window. The number of disjoint windows needed is linear in t up to a logarithm. Only one choice may be used on each window.

## 1. A finite integer lemma

Let \(A_i\) be nonempty sets of integers of diameter at most M. Fix integers \(t,g\ge1,\ M\ge1\). A failure at i means
\[
                   [1,g]\cap t(A_i-A_i)\ne\varnothing,
\]
where t denotes an iterated sumset, allowing repetitions and zero. Put
\[
                     F(t,M)=\lceil 20t\log_2(2+tM)\rceil .
\]
From **any** \(F(t,M)\) different failures one obtains two sums, each using just one price per index, differing by an integer in \([1,g]\). It is irrelevant whether the displayed sums of differences themselves can ever be used in a graph.

Indeed accumulate sumsets, starting with \(S=\{0\}\). If S already has two prices at the desired distance, take identical choices in every remaining menu. Otherwise let A be the next failing menu, with \(d=\sum_{j=1}^t(a_j-b_j)\in[1,g]\), \(a_j,b_j\in A\). The initial and final translates S and \(S+d\) are disjoint. On moving S by those t differences in order, the number of new sites at step j relative to its immediate predecessor is
\[
                  |(S+a_j)\setminus (S+b_j)|
                                   \le |S+A|-|S|.
\]
The notation on the left means the size of a set difference, not pairwise subtraction. Every final site must have been new at some step. Thus
\[
                          |S+A|\ge(1+1/t)|S| .
\]
If no pair is found, at \(F=F(t,M)\) steps the size is at least \(2^{F/t}\) by the binomial theorem but at most \(1+FM\) by the diameter, a contradiction since \(2^{F/t}\ge(2+tM)^{20}>1+FM\). All intermediate translates were used only to bound cardinality. The actual pair at the end belongs to a sumset with **one summand per menu**.

In particular for N different failures the sum of **all** their menus together with a reserve interval of width g contains a full interval of width at least
\[
                              g+\lfloor N/F(t,M)\rfloor .
\]
Group the failures as above, taking fixed choices on any unused indices. Every two-choice addition extends the running interval by at least one because its step is at most g. Only the original group supports need to be simultaneously usable. A single window is never asked for multiple choices on one traversal.

For \(t\le M^{O(1)}\) this costs \(O(t\ln(2M))\) windows. The bound is for the signed test. The reserve width g and the private-lemma adjustment count in the geometric application below are fixed separately.

## 2. A common divisor for dense price tests

For a nonempty set S of integers of diameter m let \(k=|S|\ge2\) and write \(d=\gcd(S-S)>0\). Then
\[
                          d\in t(S-S)\quad
                   \text{for }t\ge 2+6m/(k-1).                 \tag{1}
\]
Translate to minimum zero. If \(d=m\) the assertion is immediate. Otherwise in the cyclic group of order m the residues of S generate the subgroup of multiples of d. The Cayley graph of that subgroup with steps \(S-S\) has closed neighborhoods of size at least \(k-1\) since only the two extremes coincide. On a shortest path from zero to d every third vertex has disjoint closed neighborhood from the others so selected. Thus its length j is at most \(3m/(k-1)\). Lift the j steps to genuine differences, each of magnitude at most m. The resulting sum is congruent to d and differs from it by at most \(j+1\) multiples of m. Correct with copies of the difference of the extremes. This proves (1).

Consequently where the t-difference test passes, every sublist of density sufficient for (1) has actual difference gcd above g. Moreover one can apply (1) to the **union** of many lists when all are translated to the same physical price menu by their allowed flanks.

There is a second version useful for incremental prices. Suppose \(L\subseteq S-S\) contains positive integers of maximum H. Then
\[
       \gcd(L)\in (2H+1)(S-S).
\]
Take steps from L and their negatives modulo H to reach the gcd in at most H steps, and correct with H as above. The singleton or zero-residue case is immediate. Thus **all** individual nonzero differences of magnitude at most \((t-1)/2\) share a divisor above g on a passing window, no matter how many times they were observed. A difference with one realization counts as much as a frequent one here.

## 3. Returning to a geodesic with several deleted labels

Use [the angular data and entrance](angle_cluster.md#2-a-reserve-and-a-macroscopic-clean-interval), with geodesic length D, and let \(t\ge2\) be polynomially bounded in D with \(W^2=o(B)\) at the choice below. Put \(F=F(t,2D)\) and use the smaller test scale
\[
                  B=\left\lfloor\frac{D}{(q+1)F\ln^2(2D)}\right\rfloor
\]
in place of \(B_0\) there. For every interval J of at most B edges of the indicated I, except those meeting a union of \(O(qF)\) intervals of length \(O(B)\), let S be all true prices through \(2B\) of replacements of J off Y and missing P outside J. Then
\[
                      \boxed{\quad t(S-S)\cap[1,g]=\varnothing .\quad} \tag{2}
\]
Indeed take a maximal list of failing J at mutual separations above \(5B\). If the list has at least \(qF\) members, use §1 on exactly this many. The physical supports needed for different windows do not meet since every open site is within \(2B\) of its own chosen end **in the deletion**, regardless of how many alternatives were considered there. Together with the g-step entrance, the selected choices fill an interval of width q to the last index of I. The total cost beyond the original flank is \(O(W+q F B)=o(D)\). The second connector and the real joining path in Y of [the angular proof](angle_cluster.md#2-a-reserve-and-a-macroscopic-clean-interval) therefore give a simple dyadic cycle. The maximal list's neighborhoods cost \(O(q F B)=o(D)\) positions.

The [restart construction](angle_restart.md) can use this B throughout whenever \(t=D^{o(1)}\). Indeed \(F=D^{o(1)}\) uniformly on all \(m\ge D^{9/10}\) of that proof, so its power margins are unchanged. At a polynomial t use the test directly on the given rail unless the separate iteration budgets have been checked. At a terminal clean start x fix **one** window containing the entire neighborhood through \(B/4\) in P positions. All nonzero incremental costs at most \((t-1)/2\) of short replacements extending by these fixed P flanks obey one common congruence by §2. For example, under the quantitative inputs at polynomial D, t may exceed any fixed power of the supplied \(\exp(C\ln^{3/4}(3n))\) threshold. The bound does not extend to arbitrary large increments without checking density.

In particular, suppose W is an off-rail owner whose every ordinary price between two different P contacts is at most \(B/4\), with all those contacts in the stated clean window. Suppose its ordinary menu at some fixed pair has diameter u and at least \(1+12u/t\) choices with \(u>0,\ t\ge4\). Its difference gcd exceeds g. The proof is (1) since \(2+6u/(k-1)\le t\). If the **whole** restored window has that density, the same divisor applies to every owner's prices after subtracting their P spans. This is a sufficient local condition, and no assumption that a full high-price component can first be truncated while keeping its stars is implicit.

The [arithmetic controls](signed_halving_check.py) and [receipt](signed_halving_check.txt) verify the translation losses at successive steps, exactly one physical choice per terminal index, and the cyclic diameter lemma.

## 4. One simultaneous test after selecting only a few windows

Here is a stronger form. A finite family of objects i has integer menus \(A_i\) of diameter at most M and any symmetric conflict relation. A list is independent if no two of its objects conflict. Suppose no independent list of at most \(F(t,M)\) objects has two total prices differing by any number from 1 through g. Then one can select an independent list I of fewer than \(F(t,M)\) objects such that
\[
     L=\bigcup_{\substack{i\notin I\\
                    i\ {\rm compatible\ with\ all\ of}\ I}}(A_i-A_i)
      \qquad\text{satisfies}\qquad
                              tL\cap[1,g]=\varnothing .        \tag{3}
\]
This is an iterated sum of a **union** of differences. The remaining objects need not be compatible with one another. Repetitions are allowed even at a single remaining object.

Starting with an empty list and \(S=\{0\}\), append a compatible new object if \(|S+A_i|\ge(1+1/t)|S|\). Update S to the actual sum-menu. The diameter calculation of §1 forces a stop before F. At the stop S has no differences in the forbidden range. Every remaining individual translation by \(\Delta\in L\) gains strictly fewer than \(|S|/t\) sites over S, by the same two-translate argument. A sequence of t such translations cannot give a final translate disjoint from S. This proves (3). We used the sum-menu strictly on the selected independent list.

For the angular argument take all J in I of length through B with their replacement menus. Declare two windows conflicting at distance at most \(5B\). The [reserve argument](angle_cluster.md#2-a-reserve-and-a-macroscopic-clean-interval) excludes an independent list of \(q F(t,2D)\) or fewer windows giving a full interval of width q after using the entrance. Repeatedly take a list of at most \(F(t,2D)\) supplying a change from 1 through g, dropping the whole closed conflict neighborhood of each such list. Fewer than q lists can be taken by the angular comparison, since their independent changes add to the entrance. Apply (3) to the remaining family and drop the closed conflict neighborhoods of its selected list too. Thus after excluding \(O(q F(t,2D))\) intervals of length \(O(B)\), the **union over all surviving windows** passes (3). Their combined collars cost \(o(D)\) as before.

In particular at \(W=D^{o(1)}\), take \(t=\lceil D^{1/2}\rceil\), giving \(B=D^{1/2-o(1)}\) and \(4B+1\le t\). The gcd test in §2 gives **one divisor above g** for every difference between prices in every surviving window. If all prices are exact any such divisor works. This includes the gain of every single off-Y ear of price at most B with its P span outside the excluded intervals, since the span costs no more than the ear in the deletion. No repetition threshold is imposed on that ear or on its price. This gives the simultaneous angular modulus up to the square-root scale.
