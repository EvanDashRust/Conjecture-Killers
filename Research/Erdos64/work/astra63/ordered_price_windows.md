# Ordered choices with short and long steps on the same clock

31 December 2026 UTC. This combines the dense case of [the cost proof](polynomial_nested_depth.md) and the spacing argument of [three paths](polynomial_three_paths.md). It will be used on two connected tracks. The new allowance is for many intervals with only a bounded divisor of differences, possibly including an odd factor. Such an interval need not have many prices.

## 1. Data and claim

Use a budget n tending to infinity. Absolute factors below may depend on fixed parameters. The following hypotheses can be required separately for every sufficiently small fixed \(\epsilon>0\), with their constants uniform. Put \(H=\lceil n^\epsilon\rceil\). Take an ordered list of pieces. Give every piece i a finite nonempty set \(V_i\) of nonnegative integral costs and an actual reference \(u_i\in V_i\). Assume \(\sum_i\max V_i=O(n)\). Certain pieces, called stations, carry two nonnegative integer cap costs \(l_i,r_i\). For stations \(i<j\), the entire integer set
\[
                         r_i+\sum_{i<k<j}V_k+l_j                 \tag{1}
\]
misses all dyadics of size at least four. Each station has these properties for fixed constants \(K_0,G\).
* Every price there, including each cap, is at most \(K_0 H\). The reference is at least one.
* There is a subset of its menu of positive diameter whose difference gcd \(g_i\) is at most G. This subset need not contain its reference. The number \(l_i+r_i-u_i\) is even. The residue \(l_i+r_i-u_i\bmod g_i\) occurs among arbitrarily large powers of two.

Use the axis obtained by concatenating segments of lengths \(u_i\), from zero, with start positions \(s_i\). In particular the station origins have spacing at least one. Designate some nonstation pieces smooth, meaning each has available choices containing an actual sublist A of prices, including the reference, with
\[
    a=\min A,\quad b=\max A,\qquad
    \gcd(A-A)\in\{1,2\},\qquad |A|-1\ge\theta b,\qquad
                 a+\theta b\le u_i\le b-\theta b                \tag{2}
\]
for fixed \(0<\theta<1/10\), \(b>0\). Consecutive nonstation portions may be split into subpieces whose independent choices are available, including frozen pieces.

Finally suppose that the axis outside smooth segments and outside the \(H^3\)-neighborhoods of station origins has total length
\[
                                 O(n H^{-1/4}).                 \tag{3}
\]
There are no constraints on prices in that leftover part. The conclusions are for **a single axis** and value of \(\epsilon\). Given \(K_0,G,\theta\), for every sufficiently small fixed \(\epsilon\), the number of stations is
\[
                                O(n^{1-\eta})                    \tag{4}
\]
for some \(\eta>0\). Constants of (3) and of the total budget can even depend on that fixed \(\epsilon\).

Suppose otherwise, with \(n^{1-o(1)}\) stations on a sequence. We derive a contradiction. We specify how small \(\epsilon\) needs to be only in §4. Use \(\epsilon<1/100\).

## 2. One interval of high local rank

Thin the stations to a common parity of \(s_i+l_i\) **and** \(s_i+u_i-r_i\). For the dense case we need those two parities to agree **within a station**. This follows from the station hypothesis
\[
                                l_i+r_i-u_i\equiv0\pmod2.       \tag{5}
\]
In geometric applications this difference is twice a genuine cross price. Use all stations for (3), not just the thinned class.

Choose a sufficiently large fixed power K in terms of \(\theta\). There is a half-open dyadic interval I of length \(D\ge n^{1-\epsilon/10}\) in which each of K equal consecutive children contains at least \(n^{1-\epsilon/5}\) of the thinned origins. Indeed begin in a dyadic interval from zero of length \(O(n)\) containing the entire axis. If no I exists, test each parent of length at least the stated cutoff, dropping a low-count child and subdividing all others. There are \(O_K(n^{\epsilon/10})\) parents altogether and thus only \(O_K(n^{1-\epsilon/10})\) discarded origins. The retained length falls by a factor at most \(1-1/K\) for \(\Omega_{\epsilon,K}(\log n)\) levels. The final length has a power saving, and so does its capacity since every cell still has length greater than one and origins are separated. This is impossible.

Write J for the central half of I. Suppose smooth segments cover at least \(D/100\) of J. Pick a thinned station in the child immediately before J and another in the child immediately after it. Their origin difference is within \(2D/K\) of \(D/2\). The actual reference price in (1) differs from this origin difference by \(r_i-u_i+l_j=O(H)\) and is even by (5). Between these two stations use all smooth terms. Their summed maxima are at least \(D/100\), and each maximum is at most \(2D/(\theta K)\), since a segment strictly between those origins cannot contain a whole child strictly inside itself.

Take the larger class by summed maxima at one gcd and hold the rest at reference. This class can add **every even change** of absolute value through \(\theta D/400\), for K sufficiently large. Subtract the minima, divide by the common gcd, apply [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test), then undo the normalization. The loss at each end is \(O(D/(\theta^2 K)+1)\), while both margins from the chosen references are at least \(\theta D/200\). A multiple of two is allowed at either gcd. Thus \(D/2\) itself occurs, impossible.

## 3. Grouping amid sparse smooth travel

We are left with smooth length below \(D/100\) inside J. By (3) all but \(D/100+o(D)\) of J is within \(H^3\) of a station. Put \(B=\lceil K_0 H\rceil+1,\ U=H^6\). Partition J into consecutive full cells of length U, dropping a last remainder of length below U. At least one third of the cells have their central halves containing a measure at least \(U/4\) within the specified distance. Otherwise uncovered length exceeds \(D/100+o(D)\). Each such cell contains at least \(U/(8H^3)\) station origins, since a single neighborhood has length at most \(2H^3\) and no outside center reaches the central half. Keep one index modulo three of these cells, numbering in J before thinning. There are \(\gtrsim D/U\) kept cells.

In each kept cell select a common difference gcd g and common recurrent residue \(l+r-u\bmod g\) on at least \(2B+1\) stations. This is possible since there are \(O(G^2)\) classes and \(U/H^3\gg B\) by a diverging factor. Thin the cells also to the same chosen class, retaining at least \(c D/U\) for a fixed c depending only on G. Use the first selected station of each retained cell for its caps and the next \(2B\) for switches. Leave all other stations at their original references for now.

The \(2B\) switch sets in a cell offer two totals differing by exactly g by [the packet calculation](polynomial_three_paths.md#6-placing-stations-by-the-weight-w). Use the lower total as the new reference on this cell. This costs \(O(B^2)\) absolute change per retained cell, including any change in residue. The cap stations keep their original references. Their new origins \(s_i'\) still have spacing at least U: earlier they had spacing at least \(2U\), and one change in the intervening sum costs \(O(B^2)=o(U)\). Their full range is at most D eventually. Thin them to one value of \(s_i'+l_i\bmod g\) and number again from zero. This leaves \(\gtrsim_G D/U\) points. For two such points \(i<j\) all prices
\[
                    s_j'-s_i'+r_i-u_i+l_j+g[0,j-i]_{\mathbb Z}
\]
occur in (1), using the switches immediately after each of the kept cap stations up to but excluding j. All have the common recurrent residue. With \(y_i=s_i'+ig/2\) the progression is centered within \(3B\) of \(y_j-y_i\).

## 4. Fixed number of spacing rounds

Place the resulting list, translated, in a dyadic interval of length \(L\asymp D\), with at least \(\rho L/U\) entries, \(\rho>0\) fixed solely in terms of G. They have spacing at least U. Choose a fixed q with \(2(3/4)^q<\rho/2\), and a dyadic reciprocal
\[
                    \rho/(4096qU)<\lambda\le\rho/(2048qU).
\]
In each surviving interval of length m choose an eligible power A (the specified residue) with
\(2^{-G-4}m\le A\le m/4\). At large m this is possible by the periodic residues of two modulo the odd part of g. Divide into chunks of length \(2A\) with children of length \(t=\lambda A\).

Throughout q rounds we have \(t\ge U\) by taking \(\epsilon>0\) so small that \(6\epsilon(q+1)<1-\epsilon/10\), since each round divides lengths by at most \(C_{G,q,\rho}U\). In each quarter of each chunk discard its last \(32t\) retained points or all if fewer. Paired children a distance A apart cannot both retain a point, since those two points would have rank gap at least \(32t\), and the price center would differ from A by at most \(t+3B\), strictly inside the progression radius. Therefore at most half the length survives to the next round. The total discard over the q rounds costs at most \(64q\lambda L<\rho L/(2U)\) points. Yet the last children hold at most \(2(3/4)^q L/U\) points even allowing a factor two for partial spacings. This contradiction proves (4).

This result uses (3) on the entire axis. In particular the proof would break if one ignored uncovered gaps between the variations. It uses no price at a second cap of the same station in a single test.
