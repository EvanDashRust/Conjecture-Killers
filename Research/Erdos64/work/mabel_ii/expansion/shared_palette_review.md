# One potential for signed-price stabilization and checks of the batch interface

1 January 2027 UTC. Adversarial review of [the stable price set](stable_palette.md), [theta prices](theta_prices.md), [optional visits](optional_batches.md) and [the dense batch](dense_batch.md). A single monotone potential saves one logarithm of restarts. The scale-transfer lemma needs a nonzero small signed price in its tiny-input regime.

## 1. Stabilize all the tests in logarithmically many restarts

Use the same state and trial convention, \(0\in C\subseteq\mathbb Z/M\), with inclusion under every permitted advance. Write \(0C=\{0\}\). Put
\[
        \lambda=4/3,\qquad J=1+\lceil\log_{\lambda} M\rceil,\qquad
        W(C)=\max_{0\le j\le J}\lambda^{-j}|jC|.
\]
It lies in \([1,M]\) and decreases weakly. Pass to the end of a trial if possible on which W drops by a factor greater than \(6/5\). There are at most \(\lceil\log_{6/5}M\rceil\) such advances. At the resulting E, every allowed trial P from E satisfies
\[
                  \boxed{C(E)\subseteq J C(P)-J C(P).}          \tag{1}
\]
Indeed take j maximizing the discounted cardinality for **P**. We have \(j<J\) since at J it is less than one. Hence
\[
    |(j+1)C(E)|\le\lambda^{j+1}W(C(E))
           \le(6/5)\lambda |j C(P)|<2|j C(P)|.
\]
For \(x\in C(E)\), the subsets \(jC(P)\) and \(x+jC(P)\) of this common set intersect. Padding by zeros then gives (1) with the same J for every trial. In particular a change of the maximizing index between trials has no cost. The case \(j=0\) just forces \(C(E)=\{0\}\).

With \(M=\lceil(100R)^2\rceil\) and \(R\to\infty\), (1) holds over the integers for cycle prices bounded by R, since \((2J+1)R<M\). Three arc differences recover a price with at most three signed terms. The original bounds \(6J\) for a price and \(18J\) for a theta coordinate still hold with this J. One may interleave the old modulus advances as well, since W stays nonincreasing and each strict modulus increase doubles it or more in the divisibility order. More explicitly the **modulus**, not W, at least doubles on those latter advances. When \(R\) is polynomial in t and \(L=\lceil\log_2(2u)\rceil=O(\log t)\), the total number of advances is \(O(L)\). The total explicit budget is \(O(fL)\), so the station-count requirement on this term is \(fL^2=o(u/t)\). Every other working-graph budget still needs its own check. This improvement uses the signed representation only. It gives no simultaneous lower bound on \(|jC(P)|/|jC(E)|\) at unrelated j.

## 2. Theta geometry

The [subdivision at the two stations](theta_prices.md#2-a-short-theta-with-three-usable-gates) is simple and 3-connected at the abstract nodes even if the two original edges have a common pole. Two removed old nodes leave at least one old endpoint of the two edges altogether. Removing one station and one old node loses at worst one additional whole old edge. Removing both stations loses two old edges. These are the three relevant node tests. In a physical subdivision deleting two sites can also amount to one node and one edge or two edges, which the same connectivity handles among surviving abstract nodes.

In the suppressed graph, deletion of a before the rank-two extraction is paid as one ordinary loss in [the short-rank lemma](../short_rank.md#1-the-rank-bound). If \(b\in\{c,d\}\), one starting path already consumes b, forcing the other start to use the other f end. If \(a\in\{c,d\}\), the extra start can end immediately at the external sink. It then uses the actual y-to-a portion of f. Neither case uses a zero-length edge in the lifted theta. The two alternatives have cost \(O(tL)\) and give \(2i=(i+j)+(i+k)-(j+k)\) as claimed.

For an old omitted v in E the entire augmented subdivision lies in E even when its use in a current trial is forbidden. Either of its new nodes trapped in an open E link or hanging group would be separated from all but \(O(t)\) old anchors by at most two sites, contrary to the surviving connectivity and \(u/t\gg t\). For a fresh v outside E the exit test is on actual cycle sites other than v. If the only old anchor on the cycle is lost, the two complementary arms reach distinct other old endpoints and one further loss cannot hit both. With two distinct old anchors lost, at least one further old endpoint remains since the links differ. Thus the three-exit test works separately on every tested cycle. Only one offered change is ever installed. The cutoff \(R=CtL\) here bounds the prices of the theta cycles themselves. The [one-fixed-end construction](expander_two_fifths.md#3-actual-exits-and-updating-a-path) separately allows \(O(tL^{16})\) sites on exits and joins. An application cannot charge that larger cost merely by the numerical bound on the cycle price.

## 3. Optional visits and varying step costs

[The small-coset estimate](optional_batches.md#1-the-offer-lemma) survives the case of a proper generated subgroup. Reflection identifies the minimum expansion for B and \(-B\). Complementation and minimal size give \(2|X|+k\le|J|\) for the chosen minimizing set X in the subgroup J. Intersecting translates of X must coincide by submodularity, including the saturation case since then a nonempty intersection would imply \( |J|+|X\cap Y|+k\le2|X|+2k\). This gives the stated \( |B|/2\) growth. The later quotient argument only needs that each current list has one element whose generated subgroup contains the target, since the partial sum always contains zero.

At a repeated signature, [the four choices](../two_links.md#1-a-finite-four-choice-theorem) leave at least one same-sign and at least one opposite-sign choice even for incident links. Opposite signs certify that the label is outside E. The difference \(2z\) between two possible corrected residues is used only in the translate count. In particular both physical orientations at one label are not required simultaneously.

There is a weighted version of the [dense-batch step](dense_batch.md#1-finite-extraction). Let the signed representations of the current set of virtual translates Z have term counts \(k_x\), and put \(k'=\max(1,|Z|^{-1}\sum_x k_x)\). Whenever the density test fails,
\[
 \frac12|S|\,|Z|<\sum_{x\in Z}|(S+x)-S|
             \le \left(\sum_x k_x\right)
                    \max_{v\in V}|(S+v)-S|.
\]
Here the minus signs between sets denote removal of the elements of S. So a growth factor \(1+1/(2k')\) is available by one actual choice. If k' varies between stages, failure for j consecutive steps would imply
\[
                     \sum_{i=1}^j 1/k'_i\le4\ln(1+10Rj).
\]
The same averaging for residues works when the required dense set consists of signed sums of several current offers. These estimates use an average number of signed terms at each step. Every term of an actually selected list must still support its independent physical binary choice.

## 4. The small-scale edge case

For [the missing small scales](dense_batch.md#3-different-geometric-scales), when \(d\le D/10\) require at least one **nonzero** small signed sum. This follows from \(cd>1\), from d sufficiently large at fixed c, or directly from a nonempty list of positive station coordinates. If zero is counted and no such proviso is used, take \(c=d=k=1,\ D=R\) arbitrarily large, and the constant offer list \(\{R\}\). The empty sum supplies the required one value, the indicated scale has its medium offer, but all actual subset sums are multiples of R. No bounded-step progression is obtained. This tiny-d issue does not apply to a positive station count.

Under the nonzero provision the extreme absolute value is at least \(cd/4\), even at tiny d. For \(cd\le4\) use one, and above four count distinct integers. Taking a multiple in \([3d,4d]\) costs at most \(16/c+1\) repetitions. Translating up to \(D-d\) preserves the target interval, costs \(O_c(kD/d)\) terms and gives \(\Omega_c(D)\) prices. The remaining dyadic-scale enlargement and the interpolation of the dense batches work with the reduced density constant. If one insists on one fixed step H after additional residue corrections, the number of batches can be increased depending on c to cover the \(10hR\) error. The correction signs are applied through actual selected offers, never by subtracting a price from a physical path.
