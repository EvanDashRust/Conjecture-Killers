# Prescribing the entire adjacency kernel while forbidding the two-step descent

30 December 2026 UTC. This version of [the adjacency obstruction](adjacency_barrier.md) uses a different fragment. The smallest supports are now fixed in size, but the result controls **all** binary kernel vectors. Every minimal dependence has a 3-connected two-step projection, and its physical overlap uses a shortest cycle in the host.

## Statement

For any finite cutoff B there are arbitrarily large simple 3-connected cubic graphs G, of girth six and with no dyadic cycle of length at most B, with these properties. Write n for an even parameter and A for binary adjacency.

* The order is \(19n\). The kernel of A is precisely the span of n pairwise disjoint indicators of ten sites each. On each of these sets the induced graph consists of one six-cycle and four isolated sites. The sites have all their original incidences.
* For each indicator, pairing the two selected neighbors in every twice-hit row gives a **simple 3-connected cubic** graph on those ten branch names. It includes an eight-cycle. But the union of the full physical stars of the ten sites avoids **every** dyadic, even beyond B. The same avoidance holds for the union of full stars of any kernel support. A union of stars includes the edges incident to their centers and does not include extra edges joining their unselected leaves.
* There is no private length-two subdivision of a nonempty simple graph of minimum degree at least two with at most two bivalents. This optimizes also over the omitted incidences at the possible bivalents. In fact every private length-two subdivision with minimum donor degree two needs a positive **linear** fraction of bivalents, with an absolute bound independent of the cutoff.

One may insist on an actual larger dyadic cycle. The examples show the difficulty in using a binary dependence on the full stars as a direct reduction to a physical graph. They do not disprove the conjecture, impose genuine order minimality or exclude uniformly longer subdivisions.

## 1. Local data

A fragment has ordinary sites 0 through 9. Put in a six-cycle on \(4,5,6,7,8,9\) in that order, with unit edges. For each of the following nine pairs add a private two-edge path, using respectively the terminals 10 through 18.
\[
             09,\ 06,\ 03,\ 18,\ 15,\ 13,\ 27,\ 24,\ 23 .
\]
The unsubdivided pairs form a tree. All ordinary sites have degree three, all terminals degree two.

The [local checker](check_complete_adjacency.py) verifies the following finite facts by enumeration.

1. The cycle lengths are exactly \(6,7,9,10,12,13,14,15\). Deleting \(j\le2\) sites leaves at least \(3-j\) terminal sites in each component.
2. The indicator of the ten ordinary sites is a kernel vector even if terminal sites are given one further neighbor off the ordinary set. The two-step projection J is the tree on the displayed pairs together with the distance-two edges of the six-cycle. It stays connected after any two edges or any two vertices are removed. For example its circuit \(0,6,4,2,7,5,1,3,0\) has length eight. In a physical expansion, the segment \(6,4\) uses 5 as midpoint even though 5 is visited separately.
3. The polynomial and local support checks below use just 512 or 1024 ordinary assignments and integer polynomial arithmetic.

For ordinary bits u and terminal bits v write C for the adjacency of the six-cycle padded with four isolated sites, and D for the binary matrix whose columns indicate the nine tree pairs. The ordinary equations and terminal-neighbor sums are
\[
                  Dv=Cu,\qquad w=D^\top u .
\]
The columns of D form a basis of the even-weight space on ten sites, and \(Cu\) is even. The vector w determines u up to complement. Since C annihilates the constant vector, there is a well-defined linear map \(v=Lw\). To check that it is alternating, for arbitrary \(w,w'\) with lifts \(u,u'\) compute
\[
                        w^\top Lw'=u^\top C u' .
\]
In particular it is symmetric and has zero diagonal. Think of each terminal as carrying the state \((v_i,w_i)\). If w is nonzero at least three terminal states are different from 00.

Form the homogeneous polynomial F by taking one term \(z^a x^b y^c\) for each w, where \(a,b,c\) count respectively 00, the two different-bit states together, and 11. Form f by counting both possible lifts u separately, keeping only independent physical assignments in the fragment. In these assignments there is no 11. The finite checks give
\[
\begin{aligned}
 F(z,x,y)^2&\le (z^2+2x^2+y^2)^9 ,\\
 f(z,x)&=z^9+8z^6x^3+15z^5x^4+24z^4x^5+26z^3x^6+10x^9,\\
 f(z,x)^2&\le (z^2+2x^2)^9 ,
\end{aligned}                                                     \tag{1}
\]
for nonnegative inputs. The F inequality is strict for \(x=0,\ y>0\), and the f inequality is strict for \(x>0\). For F, order the three inputs in each of six ways, substituting the largest by \(r+s+t\), the next by \(s+t\), and the smallest by t. Every coefficient of the difference on the right minus the left is nonnegative. On the face \(x=0\) the difference has nonnegative coefficients with the coefficient of \(y^{18}\) positive. For f multiply the difference by \(z+x\) to get nonnegative coefficients with the coefficient of \(x^{19}\) positive. These are direct identities in the [receipt](check_complete_adjacency.txt). The local support bound and f imply that a nonempty independent local configuration uses at least three nonzero terminal states.

## 2. Random gluing and robust base conditions

Take n disjoint fragments, n even, and match their \(R=9n\) terminals uniformly at random, adding a unit edge per match. The base is the resulting graph on fragment names. Take g fixed greater than B and 100. As in [the short-cycle argument](adjacency_barrier.md#4-elementary-estimates-on-the-pairing), with probability bounded away from zero the base is simple of girth at least g. At the same time we may prescribe that it contains a circuit of a fixed power length \(p\ge g\) using the matches from terminal 13 to terminal 10 in succession. The two terminals join by \(10,9,8,13\) for price three, giving a physical cycle of length \(4p\). In detail the short-cycle counts have joint factorial moments from the disjoint placements; distinct overlapping occurrences have more edges than sites and give vanishing error. Adding this directed pattern increases the limiting mean by \(1/(p9^p)\). Inclusion-exclusion for having no short patterns, minus the version also forbidding this one, gives a positive limiting probability.

Two further properties hold with probability tending to one, for some sufficiently small fixed \(\epsilon>0\).

* Every t base sites with \(20\le t\le\epsilon n\) span fewer than \(5t/4\) edges. For \(j=\lceil5t/4\rceil\) bound the probability of any violation at size t by
\[
           \binom nt\,\frac{(9t)^{2j}}{2^j j!}\,
                          (9n-2j+1)^{-j}
                      \le \big(C(t/n)^{1/4}\big)^t .
\]
Sum up to \(\sqrt n\) and above it separately.
* Every set of size \(\epsilon n\le t\le n/2\) has more than \(C_0\log n\) edges leaving, with \(C_0\) any given fixed constant. Indeed for a specified set the probability of j leaving edges is
\[
      \binom{9t}j\binom{9(n-t)}j j!\,
      \frac{(9t-j-1)!!\,(9(n-t)-j-1)!!}{(9n-1)!!}
\]
when the remaining sizes are even and is zero otherwise. With \(j=O(\log n)\), Stirling's bounds give logarithm \(-\frac92 n H(t/n)+O(\log^2 n)\), where \(H(p)=-p\log p-(1-p)\log(1-p)\). Even after the choices of the set the sum tends to zero.

We will change at most \(C_1\log n\) pairs of matching edges by switches, for an absolute \(C_1\) fixed below. Take \(C_0>4C_1+100\). A switch uses two old edges at mutual base distance greater than g, both farther than g in the **current** base from every earlier switch endpoint and the reserved circuit sites. It deletes those edges and joins their four terminals in a different pairing.

Such switches preserve base girth at least g. A cycle using just one new edge needs a long path between the two old edges. With both new edges, the old connecting portions either bridge this distance or each replace one removed edge at cost at least \(g-1\). Distinct newly installed edges are at least \(g-1\) apart after the switch, including the two within this operation. Earlier separations cannot drop below \(g-1\), since a new shortcut would have to reach a new endpoint first. No base site is used in two switches.

In particular in the final simple base, no connected induced set of size \(t\le\epsilon n\) can have all but at most two sites of degree at least three within it, except a set of at most two sites consisting only of exceptions. For \(t<20\) this is the forest degree sum. Otherwise the set requires \(3(t-2)/2\) edges. Each new internal edge can be assigned a radius-ten ball in the connected induced set, rooted at one of its ends. The balls are disjoint and have at least eleven sites each. Thus the set has fewer than \(5t/4+t/11<3(t-2)/2\) edges, impossible. This argument includes doing no switches.

The resulting base is 3-connected. A smallest component after any at most two deletions has internal minimum degree at least seven and size at most \(n/2\) in a disconnection. The small-set test and the robust cut estimate exclude it. By the terminal count in §1 the physical graph is then also 3-connected, as in [the fragment argument](adjacency_barrier.md#3-the-larger-fragment). A cycle using a match projects to a closed trail on different base edges, so has at least g edges. This proves all physical girth and short cycle requirements.

## 3. Extra kernel vectors before switching

Let M be the permutation matrix of the matching, and use L block-diagonally on all n copies. The full kernel vectors correspond precisely to
\[
                   w\in W=\ker(L+M)
\]
with the independent choice of taking a lift u or its complement in each fragment. Indeed the terminal equations are \(w=Mv\). The n prescribed vectors are exactly the kernel coming from \(w=0\).

For each global w, still using \(a,b,c\) for total state counts, the probability that the matching works is zero unless a and c are even and there are equally many of the two types counted by b. Otherwise it is
\[
                    \frac{(a-1)!!(b/2)!(c-1)!!}{(R-1)!!}.
\]
The 00 sites must pair among themselves, and similarly 11, while 01 and 10 must pair across. By Stirling's inequalities the displayed probability is at most
\[
      n^{O(1)}z^a x^b y^c,\qquad
      z=\sqrt{a/R},\quad x=\sqrt{b/(2R)},\quad y=\sqrt{c/R}.
\]
Use \(0^0=1\). The coefficient bound from \(F^n\) and (1) bounds the expected count at these totals by \(n^{O(1)}\). Thus there is an absolute \(C_1\) so with probability tending to one \(\dim W\le C_1\log n\), by summation and Markov. This choice is independent of the cut constant \(C_0\).

In any nonzero vector w of W the active fragments have induced minimum degree at least three, since each active fragment has at least three nonzero terminal states and a compatible match carries one to another. On the small-set event and the simple high-girth event this implies more than \(\epsilon n\) active fragments and \(b+c>3\epsilon n\). In the first-moment calculation the bound on F has a uniform strict gap when also \(b\le\delta n\) for sufficiently small fixed \(\delta>0\). Indeed at \(x=0\) the remaining y is bounded away from zero by the lower bound on \(b+c\), and the normalized domain is compact. Thus the corresponding expected count tends to zero exponentially. Consequently every nonzero w in W has more than \(\delta n\) positions where \(w_i\ne v_i\), on an event satisfying the preceding conditions. All probability estimates asserted to tend to zero here apply before any conditioning.

## 4. Killing the extra kernel

The matrix \(L+M\) is alternating of even order, so its nullity is even. If positive take two independent vectors \(a,b\) in its kernel and write \(p_i=(a_i,b_i)\) for each terminal i. Each nonzero linear functional on these two coordinates witnesses more than \(\delta n\) terminal mismatches on the matching by §3. Hence there are two **different nonzero** values of \(p_i+p_j\) occurring on at least \(\delta n/4\) matching edges each. Indeed after choosing the most frequent nonzero value, a nonzero functional killing it still sees more than \(\delta n/2\) edges of one of the other two values combined.

Choose two such edges \(ij,kl\) with distinct nonzero values, respecting all separations in §2. This is possible since the fixed-radius balls about the forbidden sites exclude only \(O_g(p+\log n)\) edges. Their endpoints on each edge have different colors \(p_i\). The two unordered color pairs cannot coincide. Order the endpoints so that \(p_i\ne p_l\) and \(p_j\ne p_k\), possible since there is at most one common color. Then \(p_i+p_l\) and \(p_j+p_k\) are different nonzero vectors, hence independent.

Replace \(ij,kl\) by \(ik,jl\). The matrix added over the binary field is
\[
              uv^\top+vu^\top,\qquad
                         u=e_i+e_l,\quad v=e_j+e_k .
\]
The new kernel is exactly the intersection of the old kernel with the two conditions \(u^\top w=v^\top w=0\). Indeed multiply the new kernel equation on the left by \(a^\top\) and \(b^\top\). The coefficient matrix for these two conditions is invertible by the choice of colors. The converse is immediate. This lowers nullity by exactly two and introduces no new vector. On the new kernel the count of unequal terminal states is still the one for \(w,Lw\) before switching. We can repeat with the same mismatch bound until the extra kernel vanishes. No more than \(C_1\log n\) switches are needed.

## 5. Exclusion of independent projections, robust to the switches

As in [the two-defect test](adjacency_barrier.md#6-small-possible-branch-sets), a proposed private subdivision at length two gives a nonempty indicator whose adjacency syndrome has at most two faults, with any pair of adjacent selected sites necessarily the two faults. We exclude all such vectors. Use the final graph. Let U consist of all fragments with a selection or a fault. In every healthy member, one without a fault, the assignment is independent and given by f. Each of its at least three signed terminals forces membership of its matched fragment in U, since a 01 forces selection at the opposite end, while a 10 forces a 01 or a fault. Each connected component of U has all but at most two sites of internal degree at least three.

By §2 either \(|U|>\epsilon n\) or U consists of at most two faulty fragments. In the latter case if two, each has just one fault so neither fault can be ordinary by orthogonality to the prescribed fragment indicators. Thus each obeys \(Dv=Cu\). At most one v entry per fragment is nonzero by base simplicity and all other fragments being empty and fault-free. Even one is impossible because every terminal has an ordinary neighbor off the six-cycle. With only one faulty fragment no terminal can be selected, by the same external test. With v zero the syndrome in a fragment counts exactly the edge cut of the selected ordinary sites in J. The 3-edge-connectivity of J leaves only the empty or full selections, and selecting all six consecutive sites violates the adjacency condition. This rules out small U.

For large U there are \(k\ge3(|U|-2)\) signed terminals in healthy fragments. Choose the faulty fragments and their bits arbitrarily. The choices at fixed k are at most a polynomial times \([x^k]f(1,x)^n\). In the final matching all but at most 18 healthy signed sites must pair with an opposite healthy sign. For **any** allowed switching history the original random matching must then already contain at least
\[
             j=\left\lfloor(k-18-4C_1\log n)/2\right\rfloor
\]
opposite pairs on this fixed set. This assertion avoids any need to choose a switching history independently of the matching. Select which \(k-2j=O(\log n)\) signs to ignore and count the possible bijections on the rest. The probability is at most
\[
                   n^{O(\log n)}j!\frac{(R-2j-1)!!}{(R-1)!!}.
\]
Put \(z=\sqrt{1-2j/R}\) and \(x=\sqrt{j/R}\). The factorial bound of §3 with totals \(R-2j,2j,0\) bounds this probability by \(n^{O(\log n)} z^{R-2j}x^{2j}\). Multiplying by the assignment bound gives
\[
             n^{O(\log n)}(z/x)^{k-2j} f(z,x)^n.
\]
Now x is bounded away from zero, so by (1) the factor \(f(z,x)\) is uniformly below one on this normalized range. Summing over k gives a vanishing probability.

The positive probability of the two prescribed base cycle events exceeds all vanishing errors for large enough n. Apply the switches to one such initial matching. The kernel, girth, connectivity and excluded length-two subdivision then hold together. The polynomial checks are finite computations. The matching and surgery arguments are written proofs.

## 6. Linear deficit, including approximate roles

In fact the same construction can enforce an absolute \(\gamma_0>0\) such that for **every** physical site set \(X\), with \(x={\bf1}_X\),
\[
                  |Ax| + 2|E(G[X])| \ \ge\ \gamma_0 |X| .                 \tag{2}
\]
Here the first size is Hamming weight. Consequently in **any** nonempty exact length-two subdivision with all donor degrees at least two the number of bivalents is at least \(\gamma_0/2\) times the order of the donor. Indeed when X is the branch set, b bivalents leave precisely b unassigned branch incidences in a cubic graph. The used incidence count at each physical row is zero or two, so \(|Ax|\le b\). An actual edge of \(G[X]\) consumes an unassigned incidence at both ends, hence \(2|E(G[X])|\le b\).

For the proof let U include all fragments carrying a selected site or a syndrome fault, with \(t=|U|\). Mark as exceptional every fragment with a fault or containing an endpoint of any edge of \(G[X]\), including selected adjacencies across a matching edge. Let b now count exceptional fragments. Then
\[
                           b\le |Ax|+2|E(G[X])|.
\]
Every other fragment in U again has at least three signed terminals requiring base neighbors in U. This uses only independence inside that fragment, its equations and the nonempty-assignment test. If \(t\le\epsilon n\), apply the edge estimates of §2 to each connected component in U. A component on \(a<20\) vertices is a tree and a larger one has at most \((5/4+1/11)a=59a/44\) edges even after the switches. Thus \(3(t-b)\le59t/22\), giving \(b\ge7t/66\).

For \(t>\epsilon n\), impose that no assignment with \(b\le\gamma n\) survives, with \(0<\gamma<\epsilon/20\) fixed sufficiently small. We give the change to §5 explicitly. There are at most
\[
           \sum_{i\le\gamma n}\binom ni 2^{19i}
                 =\exp\!\big(O(\gamma\log(1/\gamma)n)+o(n)\big)
\]
choices of the marked fragments and their bits. Healthy fragments contribute the same f as in (1) with total \(k\ge3(\epsilon-\gamma)n\) signed terminals. Put \(j=\lfloor(k-9\gamma n-4C_1\log n)/2\rfloor\). At least j original pairs must join opposite healthy signs. The choice of the ignored signs costs at most \(\binom{R}{k-2j}\) since \(k-2j\le10\gamma n\) for large n. This adds a factor \(\exp(O(\gamma\log(1/\gamma)n)+o(n))\). The remaining matching probability after that choice is bounded using the same factorial ratio.

With \(x=\sqrt{j/R}\) now denoting a real number and \(z=\sqrt{1-2j/R}\), x is bounded away from zero in terms of \(\epsilon\) alone. Thus \((z/x)^{k-2j}\le\exp(O_\epsilon(\gamma n))\) and \(f(z,x)\le1-c_\epsilon\) for a strictly positive constant independent of \(\gamma\). Take \(\gamma\) sufficiently small after \(\epsilon\). The estimate of §5 still decays exponentially and summing over k is harmless. The estimate applies even to all allowed switch choices. Together with (2)'s small-set case and \(|X|\le19t\), this proves (2) with \(\gamma_0=\min(7/66,\gamma)/19\). Both constants can be chosen independently of the cutoff B. The separate small-support analysis in §5 is needed to preclude two defects even on small donors.
