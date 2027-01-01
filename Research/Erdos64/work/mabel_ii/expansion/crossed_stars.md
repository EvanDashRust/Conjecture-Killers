# Alternating contacts give a long interval without nearby mates

1 January 2027 UTC. This strengthens the [four-part Fourier argument](../reserve.md). A hub may carry a positive fraction of the arms at *any smaller scale*. Its contacts may be separated by distances arbitrarily large compared with their prices. We only bound its total count on the entire rail. The essential extra operation uses two hubs whose four chosen contacts alternate. We reverse the rail segment between the middle contacts to test a different price at an intermediate wavelength.

## 1. Statement

Let L tend to infinity and take a physical unit rail of at most L edges. At distinct rail sites attach at least \(\delta L\) arms to \(h=o(L)\) actual hubs off the rail, each hub receiving \(o(L)\) arms uniformly. Arm supports are disjoint except for a possible common hub, and otherwise miss the rail and the hub set. Prices in \(A_i\) are positive integral lengths of real paths on the arm from position i to its hub. Assume the following for fixed \(c,C,\delta>0\).

* Each \(A_i\) has a pair differing by one and \(|A_i|-1\ge c p_i\) for \(p_i=\max A_i\).
* Every simple path between the rail ends assembled with whole arms and rail segments has price at most \(C L\).

Then the actual rail-end prices contain a consecutive interval of width \(\Omega_{c,C,\delta}(L)\). Width is last price minus first. No dyadic exclusion, power prices, moving density estimates, growth of individual prices, or lower bound on degrees is required here. If all routes cost at most \(L/32\), the interval lies there as well. One may use a dense subfamily of the arms while keeping the entire rail.

A local consequence needs no cap on total route prices. For any frequency of wavelength \(2\le\lambda=o(L)\), including nonintegral wavelengths, there exists a probability measure on the genuine prices V with
\[
                   \big|\mathbb E \exp(2\pi i V/\lambda)\big|=o(1).
                                                               \tag{1}
\]
All constants below are uniform in the sense of sequences. We can pass to further subsequences of any sequence in proving (1).

## 2. Linear cardinality on a rail

For s arms and g active labels in any one interval, the number K of through prices has
\[
                               s\ll_c K+g .                    \tag{2}
\]
Here and below keep only the indicated arms. Choose one price per arm independently and uniformly. Two different positions with the same label can clash under either signed map \(i\mapsto i\pm a_i\) only at separation at most the larger maximum p. Charge to the arm of larger maximum, breaking ties. Its clash probability at a specified other position is at most \(2/(cp)\). There are at most \(2p\) candidate positions, so some choice has \(O_c(s)\) conflicts. An independent set of size \(\Omega_c(s)\) follows by keeping every vertex earlier than all its neighbors in a random ordering, summing expectations by Cauchy–Schwarz. Both signed maps are now injective at each label. Apply the [one-rail star count](../../astra63/signed_star_count.md#1-statement) with these chosen prices. The proof there uses simple rail-end paths, in which each visited hub is used just once. This proves (2).

## 3. Large prices relative to the wavelength

If at least \(\epsilon L\) arms have \(p_i\ge\epsilon\lambda\) for some fixed \(\epsilon>0\), select a diverging number of pairwise disjoint closed intervals with such arms at both ends reaching the same hub, using a different hub per interval. Indeed for any fixed m partition the rail by quantiles of the given sites into m disjoint intervals with \(\Omega_{\epsilon,m}(L)\) such starts each. The previous \(m-1\) labels cost only \(o(L)\) of them, and the h labels together have \(o(L)\) first occurrences. Thus one fresh pair per interval exists. Replace each interval by its two-arm turn, independently using a random price on one of the two arms and fixing the other.

For \(\lambda\) bounded, a fair adjacent pair has phase modulus \(|\cos(\pi/\lambda)|\) bounded away from one. For \(\lambda\to\infty\) use a uniform arm price. In a phase arc of normalized length \(\eta\), the price set has at most
\((p_i/\lambda+2)(\eta\lambda+2)\)
members. Take \(\eta>0\) sufficiently small in terms of \(\epsilon,c\). Every such arc misses a fixed positive fraction of the menu for large \(\lambda\). Center the arc on the mean direction to bound the modulus away from one. The product of the moduli tends to zero. This proves (1) in this case.

Hence we can assume \(\lambda\to\infty\) and, after dropping \(o(L)\) arms, \(p_i=o(\lambda)\) uniformly. For that reduction take a slow diagonal choice, or a subsequence of the large-price case.

## 4. Alternating turns among middle occurrences

Cut a rail segment into disjoint bins of \(\lfloor\lambda/100\rfloor\) consecutive sites, with a final possibly shorter bin. Call an occurrence of a label a middle occurrence if that label also occurs in some **strictly earlier** and some **strictly later** bin. All other occurrences of that label are confined to at most two bins. These definitions are made afresh after restriction to a segment or deletion of already reserved labels.

Suppose two middle occurrences \(j<k\) in one bin have separation at least \(\eta\lambda\) for some fixed \(\eta>0\). If their labels agree, compare the straight rail from j to k with the two arms through that label. Their price difference is \(k-j+o(\lambda)\). If their labels differ, write the labels of j and k as B and A respectively. Choose i in an earlier bin with label A and l in a later bin with label B. Thus
\[
                             i<j<k<l .
\]
Fix any arm prices \(a_i,a_j,a_k,a_l\). There are three genuine alternative i-to-l paths. The first uses A alone from i to k, the second B alone from j to l, and the third both A and B, in order from i via A to k, backwards on the rail to j and via B to l. The intervening rail segments of the one-hub alternatives are retained up to the prescribed ends. Write their savings against the straight rail as \(s_A,s_B,s_{AB}\). Directly,
\[
 \begin{aligned}
 s_A &= k-i-a_i-a_k,\\
 s_B &= l-j-a_j-a_l,\\
 s_{AB} &= l-i-(k-j)-a_i-a_k-a_j-a_l,\\
                   s_A+s_B-s_{AB}&=2(k-j).
 \end{aligned}                                                  \tag{3}
\]
All four positions are distinct. Only the third path reverses the middle segment. Every comparison uses just the indicated consecutive section of the rail and the selected labels.

In both cases some simple substitution has a saving with distance to \(\lambda\mathbb Z\) at least \(\eta\lambda/2\) eventually, by (3) and the bin length. Negative savings are allowed. Choosing fairly between that substitution and the unchanged rail gives a fixed amount of damping.

## 5. Either many such turns or disjoint systems in small bins

Take \(\eta=\min(\delta,1)/10^5\). If arbitrarily many substitutions from §4 can be chosen with disjoint closed spans and different labels across substitutions, (1) follows by taking a growing number, independently. In the contrary case pass to a subsequence with maximum number bounded by m. Partition the whole rail into \(b>10(m+1)/\min(1,\delta)\) segments of nearly equal length. In counting witnesses from different segments one must exclude reused labels.

Process the b segments in order. In each, first erase the labels of every previously selected witness. Whenever a witness in that segment is possible now, select it. The selected list has at most m members. Retain the remaining segments with the arms surviving when processed. All these deletions together affect \(o(L)\) starts, and ignoring the selected segments costs at most \(m((L+1)/b+1)<\delta L/5\). In any remaining segment the middle occurrences in each bin span less than \(\eta\lambda\). Their total count is at most
\[
            (\eta\lambda+1)\big( (L+1)/\lfloor\lambda/100\rfloor+b\big)
                          <\delta L/10
\]
eventually. Thus some remaining segment has \(\Omega_{\delta,b}(L)\) nonmiddle starts. Use just this one segment. Each participating label occurs in at most two bins among these starts, so assign it to the better bin and drop it in the other. We have retained \(\Omega_{\delta,b}(L)\) arms with disjoint label sets between bins.

There are \(\Omega_{\delta,b}(L/\lambda)\) bins with \(\Omega_{\delta,b}(\lambda)\) of these arms and \(o(\lambda)\) labels, uniformly. Indeed the bin capacities are \(O(\lambda)\), their number is \(O(L/\lambda)\), and the sum of label counts is \(o(L)\). For the last condition discard bins above \(\lambda\sqrt{(h+1)/L}\) labels, a loss of \(o(L/\lambda)\) bins. By (2) each chosen bin has at least \(c_1\lambda\) different prices, \(c_1>0\).

If some route in a chosen bin has summed arm maxima at least \(\lambda\), use its independent arm menus and [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). Their total width W is at least c times the sum of their maxima and the total excess cardinality is at least \(cW\). Each menu has gcd one after translation. The endpoint loss is \(o(\lambda)\) since the largest maximum is \(o(\lambda)\). Thus the route offers two prices of phase distance bounded below by a positive constant. Otherwise **every** price in the bin is at most \(2\lambda\). An arc of sufficiently small fixed normalized length then accounts for fewer than \(c_1\lambda\) integers in this range, so again there are two prices separated in phase by a fixed amount. Taking an independent fair pair in each chosen bin proves (1), since \(L/\lambda\to\infty\). The unchanged rail outside these bins preserves a simple path. This establishes (1) without using the through price cap.

## 6. An integer interval

Use the cap \(C L\), increasing C to one if necessary. Divide the rail into four consecutive disjoint intervals by quantiles of the given starts, retaining at least \(\delta L/5\) starts in each. Assign each label independently to a uniformly random interval, keeping its arms only there. The sum of the variances of kept counts is bounded above by a constant times the largest label occupancy times the total number of arms, hence \(o(L^2)\). Fix an assignment with at least \(\delta L/25\) starts in each. The four systems are independent on a single rail-end traversal. Each of the first three gives a set of at least \(c_2 L\) prices for some \(c_2>0\) by (2).

For clarity use the [inversion step](../reserve.md#4-one-actual-interval-by-fourier-inversion) with modulus \(M=\lceil 4CL\rceil+1\). Put the uniform probability law on each of the first three sets. The sum over frequencies of the squared moduli of each transform is at most \(M/(c_2 L)\), by orthogonality. Thus the sum of the absolute products over frequencies where any one transform has modulus below \(\epsilon\) is \(O_{c,C,\delta}(\epsilon)\) by Cauchy–Schwarz. Take this below \(1/16\). Only a bounded number of other frequencies are left. On a subsequence each, represented at least absolute value, stays bounded or tends to infinity in absolute value.

Split the fourth interval into as many separate groups as there are divergent frequencies, by the same fixed quantile and label allocation argument. Use one for each frequency k, applying (1) at \(\lambda=M/|k|\). If there are none use the rail itself. All laws are choices of actual paths on separate intervals, with fixed connections and disjoint labels. The sum of absolute transforms of the total law outside some fixed \([-B,B]\), taking \(B\ge1\), is eventually below \(1/8\). Write \(\mu\) for the total probability mass function. At its maximum \(M\mu\ge1\), and the bounded part of Fourier inversion for \(M\mu\) varies by at most \(2\pi B(B+1)|v|/M\) under a change by v. Thus at every offset \(|v|\le M/(100B(B+1))\) the mass stays positive. There is no wrap since all totals are positive and below \(M/2\). This contradicts every subsequence with maximum width \(o(L)\), proving the theorem.

The argument used a signed identity in (3) to select **one** replacement. At no point was the signed expression itself treated as a price or a cycle.

The [finite controls](opposing_controls.py) check actual path enumeration and all three prices of (3), the distance to multiples of rational wavelengths and the first/last-bin rule on every three-label coloring of nine sites. [Receipt](opposing_controls.txt). These tests do not estimate constants for the Fourier limit.
