# A signed count pays for ordered positive variation

31 December 2026 UTC. This is an integer result for genuine independent through choices and two end caps. The physical application is [the enhanced three-lane estimate](shorter_three_lanes.md). Large isolated jumps can make the diameter of a local menu much greater than its difference-set size. The estimate charges the latter at a logarithmic cost in the maximum individual diameter.

## 1. Statement

Let H be a positive integer. Take an ordered list of nonempty finite integer menus \(V_i\subset [0,H]\), and fixed nonnegative integral travel between them. Write \(a_i=\min V_i,\ u_i=\operatorname{diam}V_i,\ A_i=V_i-a_i\). Let \(s_i\) be the cumulative preceding price at these minima, counting the fixed travel, and let P be the total price at the minima. Some indices i are designated stations with \(u_i>0\), cap prices \(l_i,r_i\) nonnegative integers of size at most H, and
\[
       g_i=\gcd(A_i)\mid 4,\qquad l_i+r_i-a_i\equiv0\bmod g_i .
\]
For any two stations \(i<j\) require that
\[
                s_j-s_i+r_i-a_i+l_j+\sum_{i<k<j} A_k            \tag{1}
\]
avoid all powers of two of size at least four. No station in (1) is used simultaneously for its own variation and its cap.

Write \(\Gamma_i=|A_i-A_i|\) and \(S=\sum_{\rm stations}\Gamma_i\). For every fixed \(C\ge1\),
\[
                P\le C S\quad\Longrightarrow\quad
                S\ll_C H\log(2+H).                            \tag{2}
\]
In particular if \(P\le C(S+E)\), then \(P+S\ll_C E+H\log(2+H)\). Signed differences are used for counting alone. All actual increments are from positive addition.

## 2. A reserve of bounded signed weight

At one common gcd g divide the translated menus by g, obtaining sets \(B_i\) of gcd one containing zero. A sublist with total \(\Gamma_i\) at least
\[
                         J=C_0 H\log(2+H)
\]
has a positive sum occupying every residue modulo every \(q\le H\), for an absolute \(C_0\).

Indeed take \(2\le q\le H\). The signed image \(B_i-B_i\bmod q\) has size \(d_i\ge q\Gamma_i/(3H)\), since a residue in its integer hull occurs at most \(3H/q\) times. By the [positive-growth inequality](mode_reserve.md#2-common-modulus-reduction) at one mode and one signed difference, adding \(B_i\) to a nonempty sum modulo q of size \(x\le q/2\) increases the size by at least \(\min(x,d_i)/20\). Steps with \(x\le d_i\) give multiplicative growth until half occupancy, hence use total weight \(O(H\log(2+H))\) since \(\Gamma_i\le2H+1\). The other steps cost \(O(H)\) in total weight by their gains at least \(q\Gamma_i/(60H)\). Thus a sufficiently large weight guarantees more than half occupancy for every such q. Split at the first threshold for this assertion and use two such sums to obtain all residues, allowing the overshoot \(2H+1\) in \(C_0\).

We use complete blocks with total signed weight between J and \(J+2H+1\). Their original summed diameters D are at least \(J/3\) since \(u_i>0,\ \Gamma_i\le 3u_i\). For any list of at least 50 such blocks on a common g with summed diameter T, all multiples of g from \(T/8\) through \(7T/8\) occur in its sum of translated menus.

To verify this last assertion, take the two blocks of least D as separate reserves. Each has width at most \(T/49\). Split the remaining individual summands between the two sides by adding to the shorter side, starting at those reserves. Final widths in original coordinates differ by at most H since both sides have initial widths below half the total. On either side, in the divided coordinates a new summand of diameter h increases cardinality by at least h, using the highest representative of each residue modulo h and the available increment h. Both reserves have all these residues. The total number of holes in the two divided hulls is therefore at most \(2T/(49g)\). Every target of the specified interval after division has more representations than that in the two full hulls. This proves the assertion by positivity, without using any signed increment as a price.

## 3. Scales that can actually occur

Suppose (2) fails. Thus \(S/J\to\infty\) with \(P=O(S)\). Thin the station list to one g and one value of \(s_i+l_i\bmod g\), keeping at least a fixed fraction of S. Leave all other summands at their genuine minima. The base integer in (1) for retained pairs is divisible by g. Group the retained stations in order by closing each block at the first signed weight at least J. Ignore the last unfinished block. We have \(k\asymp S/J\to\infty\) complete blocks. Use just the first station of each for its possible endpoint.

Group successive blocks in disjoint groups of 60, omitting a final remainder. In at least \(c k\) groups the difference of the first and last endpoint positions \(s_i\) is at most \(C_1J\), since these intervals are disjoint in length and \(P=O(k J)\). The coefficients can depend on C. Apply (1) at these two endpoints, varying only the 58 complete interior blocks. The base costs at most \(C_1J+2H\). If their combined diameter T exceeded \(100(C_1+2)J\), the positive grid of §2 would give a full factor of two in the target divisible class, forcing a genuine dyadic since \(g\mid4\). Hence each of these 58 blocks costs at most \(C_2J\) in summed diameter for a fixed \(C_2\). This gives \(\Omega_C(k)\) blocks with
\[
                          J/3\le D\le C_2 J .                   \tag{3}
\]
The remaining blocks stay at their minima. Their possibly much larger widths will never be charged on the working axis.

## 4. The final axis

Consider only the ordered list (3), renumbered consecutively. Write \(s_i\) again for the original position of each block's first station. Every complete block in this list has the reserve property of §2. Place
\[
                         y_i=s_i+\tfrac12\sum_{l<i}D_l .
\]
These positions have gaps at least \(J/6\) and range \(O_C(k J)\). For retained endpoints \(i<j\) at rank gap \(h\ge51\) the interior blocks on this list have summed diameter \(T\ge(h-1)J/3\). Use just those in (1). The attainable price grid covers all multiples of g in radius \(3T/8\) about a center within \(O_C(J)\) of \(y_j-y_i\), the only discrepancy being the end terms of (1) and \(D_i/2\).

Choose a power of two W in \([J/64,J/32]\), increasing \(C_0\) if necessary so \(W\ge4\). Divide by W. On positions \(y_i/W\) this supplies every even integer in radius \(h/8\) about a center within \(O_C(1)\) of the position difference. Indeed each such integer scales to a multiple of g inside the positive price grid. The positions have spacing at least one and range \(O_C(k)\). The [metric contact estimate](GeodesicContacts.md#a-metric-estimate) with second coordinate zero, constant error parameter and an enclosing dyadic length \(O_C(k)\) forces \(k=O_C(1)\), since any dyadic of the divided test would lift to (1). This contradiction proves (2).
