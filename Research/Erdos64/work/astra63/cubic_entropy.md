# A cubic adjacency obstruction at arbitrary girth

30 December 2026 UTC. Written argument with no numerical search input. The matching switches are similar to [the full-kernel control](complete_adjacency.md), here applied directly to the cubic graph. In this version the adjacency matrix has **no** nonzero kernel, and its responses to small errors can be described accurately.

## Statement

There is a sequence of finite simple 3-connected cubic graphs G of growing girth, on \(n\to\infty\) vertices, with nonsingular binary adjacency A and the following properties. Write
\[
                       s=|X|,\qquad d=|A{\bf1}_X|.
\]
The second size is the number of sites having an odd number of neighbors in X, including sites of X itself. Each site carries a local state consisting of its selection bit and those of its three neighbors in uniformly random order. Frequencies are averaged over all sites and over those orders.

* For **every** sequence of selections with \(d=o(n)\) and \(s>5d\), the local frequencies converge to the uniform distribution on the eight states with an even sum of the three neighbor bits. In particular \(s=(1/2+o(1))n\), and \((3/8+o(1))n\) sites of X have two neighbors in X.
* These conclusions hold uniformly for all columns of \(A^{-1}\) and all sums of two different columns. For one column, X even induces a disjoint union of isolated vertices and cycles with \((3/8+o(1))n\) sites on the cycles.
* For an absolute \(c>0\), every X satisfies
\[
                       d+2|E(G[X])|\ge c\,s .                    \tag{1}
\]
Every private length-two subdivision with minimum donor degree at least two must therefore have at least a fixed positive fraction of bivalent donor sites, and there is no such subdivision with at most two bivalents.

The construction may impose any fixed lower bound on girth and hence exclude all powers through any fixed cutoff, and also prescribe a larger dyadic cycle. The graphs are controls for a finite reduction, not unrestricted counterexamples. They remove any hope that the small-error solutions at **all possible choices of one or two rows** necessarily give disjoint branch and midpoint roles under these local exclusions.

## 1. A local entropy inequality

Use the uniform pairing of three numbered incidences at each of n sites, n even. This may at first give loops and repeated edges. A selection determines a state \((X,Y_1,Y_2,Y_3)\) at each site, with X its own bit and \(Y_i\) the bit at the other end of incidence i. In this section the same letter X is used for the center bit of a random state. Write \(\pi\) for a prescribed ordered state frequency table, and use natural logarithms for entropy. Let \(\mu\) be the frequency of \((X,Y)\) when Y is the bit in a uniformly chosen neighboring position. Its marginals must agree and \(\mu_{01}=\mu_{10}\).

The expected number of selections of this type is at most
\[
                 n^{O(1)}\exp\!\left(n\left[H(\pi)
                                -\tfrac32 H(\mu)\right]\right). \tag{2}
\]
Indeed the ordered tables can be assigned to physical sites in at most \(\exp(nH(\pi))\) ways. If \(a,b,b,c\) are the incidence counts in order \(00,01,10,11\), the probability the table is realized is zero unless \(a,c\) are even and otherwise equals
\[
               \frac{(a-1)!!\, b!\,(c-1)!!}{(3n-1)!!}
                  \le n^{O(1)}\exp\!\left(-\tfrac32 nH(\mu)\right)
\]
by Stirling's elementary bounds, using \((-1)!!=1\). This counts every selection correctly because its local bits are fixed by the matching. There are at most \((n+1)^{16}\) different tables.

Symmetrizing the three neighboring positions leaves \(\mu\) and the fraction of failures of even parity unchanged, and can only increase \(H(\pi)\). In the symmetrized law with exact even parity we have
\[
\begin{aligned}
 H(\pi)&=H(X,Y_1,Y_2)\\
       &\le H(X)+2H(Y\mid X)
         =2H(\mu)-H(X)\le\tfrac32 H(\mu).
\end{aligned}                                                    \tag{3}
\]
The first equality uses determination of \(Y_3\) by the other two. The last inequality uses equality of the marginals. Equality throughout requires X and Y independent, and \(Y_1,Y_2\) independent conditional on X. If \(p=\Pr(X=1)\), we get \(p=\Pr(Y_3=1)=2p(1-p)\). Thus \(p=0\) or \(p=1/2\). The nontrivial equality law is exactly the stated uniform even-parity law.

Two consequences follow.

1. The expected size of the binary kernel, counting only simple outcomes if desired, is at most polynomial. Thus for a sufficiently large absolute C its dimension is at most \(C\log n\) except with vanishing probability by Markov's inequality.
2. Fix \(\alpha,\eta>0\). There is \(\delta>0\) such that, except with exponentially small probability, every assignment of density at least \(\alpha\) with at most \(\delta n\) parity failures has symmetrized frequencies within \(\eta\) of the uniform even law in total variation. By compactness of the finite probability simplex and continuity of entropy, outside that neighborhood and above that density the exponent in (3) stays strictly negative for sufficiently small positive error tolerance. Now sum (2) over the tables. Although (3) used exact parity, this compactness step allows a small **linear** number of errors.

## 2. Robust geometric conditions

Fix an integer girth request \(g>100\) and choose a power \(p\ge g\). There is a probability bounded away from zero, depending on g and p, that the paired graph has no cycle of length below g (including loops and two-edge returns) and has a cycle of length p. For completeness, the mean number of j-cycles tends to \(2^j/(2j)\) since one uses \((n)_j6^j/(2j)\) socket patterns with probability
\[
                              \prod_{i=1}^j(3n-2i+1)^{-1}.
\]
For either finite length list \(1,\ldots,g-1\) or the same list with p added, the factorial moments of the total count tend to the corresponding powers of the limiting mean. Vertex-disjoint placements give the product asymptotically. Distinct overlapping cycles are either incompatible or have a union with more edges than vertices, giving \(O(1/n)\) in total for each fixed moment. The alternating inclusion-exclusion bounds stopped at fixed odd and even orders, then taken to infinity after n, give limiting absence probability the exponential of minus the mean. Subtract the two limiting absence probabilities.

For some absolute \(\epsilon>0\), with probability tending to one all t-sets with \(20\le t\le\epsilon n\) span fewer than \(21t/20\) edges. For \(j=\lceil21t/20\rceil\), the probability of any violation at size t is at most
\[
              \binom nt \frac{(3t)^{2j}}{2^j j!}
                                  (3n-2j+1)^{-j}
                     \le \big(C'(t/n)^{1/20}\big)^t .
\]
Sum up to \(\sqrt n\) and above it separately with \(\epsilon\) sufficiently small. Also every t-set with \(\epsilon n\le t\le n/2\) has more than \(C_0\log n\) outgoing incidences with probability tending to one, for \(C_0>4C+100\). For a fixed set and \(l\le C_0\log n\) outgoing edges, the pairing probability is
\[
   \binom{3t}{l}\binom{3(n-t)}{l}l!
            \frac{(3t-l-1)!!\,(3(n-t)-l-1)!!}{(3n-1)!!}
\]
for the permissible parities. Its log is \(-3nH(t/n)/2+O(\log^2 n)\), where \(H(t/n)\) denotes binary entropy in natural units. The union bound has negative exponent even including choices of the set.

These conditions will be used after at most \(C\log n\) switches, each replacing two edges by a different pairing of their four ends. Require the edges to be at distance greater than g from each other, all previously switched sites and the prescribed p-cycle, measuring distances in the current graph. A new short cycle would either connect the two old edges or use an alternative to a deleted edge of length below \(g-1\). This proves girth preservation. The two newly installed edges are at least \(g-1\) apart as well, since any path between their endpoint sets must first pass through remaining edges of the old graph between the two old edges or around a deleted one. Earlier separations are preserved since a new shortcut would first have to reach the new endpoints. No site participates twice.

Before or after the switches, every t-set with \(t\le\epsilon n\) spans at most \(1.15t\) edges. Check connected components separately. For size below 20 use girth. Otherwise assign one endpoint of each new internal edge a radius-ten ball inside the connected component. The balls are disjoint and each has at least eleven sites, giving the bound \(21/20+1/11<1.15\).

The final graph is 3-connected. A disconnection after at most two site removals would have a smallest remaining component of order \(t\le n/2\) with at most six edges leaving originally in the final graph. The robust cut bound excludes \(t\ge\epsilon n\). For \(20\le t<\epsilon n\) it needs \((3t-6)/2>1.15t\) internal edges at a minimum. For \(t<20\) it is a tree with \(t+2\) edges leaving. They go to distinct sites by girth and simplicity, also impossible.

## 3. Small sets and short syndromes

For any X let \(n_i\) count the sites with exactly i neighbors in X, and N be the union of the open neighborhoods. Then \(d=n_1+n_3\), and \(|N|=(3s+n_1-n_3)/2\). Put \(e=|E(G[X])|\). We have
\[
       e\le|X\cap N|+n_3/2,\qquad
       |X\cup N|\le(5s+d)/2-e .
\]
The union spans at least \(3s-e\) edges, so the number of edges above its order is at least \((s-d)/2\). If \(s\le\epsilon n/4\), then \(|X\cup N|\le4s\le\epsilon n\) and §2 gives
\[
       (s-d)/2\ \le\ 0.15(5s+d)/2,\qquad d\ge s/5.             \tag{4}
\]
Moreover if \(0<s\le10\), the union is a forest by girth, so \(d\ge s+2\). This excludes all nonempty small sets with \(d\le2\). The estimates hold both before and after the switches.

## 4. Making the adjacency matrix nonsingular

Take the high-girth event of §2 together with its high-probability estimates and §1, with \(\alpha=\epsilon/4\) and a fixed \(0<\eta<1/20\). The intersection has positive probability for large n. For each nonzero kernel vector, (4) and §1 imply that at least a third of the directed edges have different bits at their ends. A switch alters only four old directed edges, so every such vector still has a linear cut at all allowed stages.

If the binary adjacency matrix is singular it has at least two independent kernel vectors because it is alternating of even order. Take two such vectors \(a,b\), and write \(p_i=(a_i,b_i)\). We will decrease the nullity by two and take a subspace of the existing kernel. Thus all vectors used at any stage have the cut property of the preceding paragraph.

Two distinct nonzero values of \(p_i+p_j\) must each occur on linearly many edges. Indeed take the most frequent nonzero value and apply the cut property to the nonzero linear combination killing this value. Choose one edge of each of these two kinds respecting the separations in §2, possible since the excluded balls remove only \(O_g(p+\log n)\) sites. Name the edges \(ij,kl\) with \(p_i\ne p_l,\ p_j\ne p_k\). This ordering is possible since the two different-color pairs can have at most one common color. The two sums \(p_i+p_l,p_j+p_k\) are then independent.

Insert \(ik,jl\) instead of \(ij,kl\). The matrix change is \(uv^\top+vu^\top\), for \(u=e_i+e_l,\ v=e_j+e_k\). A new kernel vector w must have \(u^\top w=v^\top w=0\) by testing against a and b, using the independence just proved. The new kernel is exactly the old one subject to those two independent conditions. This permits the iteration until nonsingularity, within the allowed number of switches.

## 5. The final uniform conclusions

Switching changes at most \(4C\log n\) site neighborhoods. Thus the small-error conclusion of §1 applies to the final graph at density at least \(\epsilon/4\) with tolerance \(\delta/2\) and total variation error at most \(2\eta\). Let g grow and \(\eta\) decrease by diagonal choice, applying also the conclusion at all preceding fixed tolerances at each finite stage. This costs only finitely many vanishing-error bounds at each stage. An \(o(n)\)-error sequence with \(s>5d\) lies in the large-density range by (4). It therefore has the asserted limiting frequencies.

A column of the inverse or the sum of two different columns has \(d=1\) or 2, respectively, so is in that range. In the one-column case \(Ax=e_i\) implies \(x_i=x^\top A x=0\). Thus all selected sites have zero or two selected neighbors in the actual graph, giving the cycle conclusion.

Finally (4) proves (1) at small s. At large s, use just the first fixed tolerance. Either \(d\ge\delta n/2\) or a fixed positive fraction of the sites are selected with two selected neighbors, giving (1) in either case. In a private two-step model of a donor with b bivalents, its branch set X satisfies \(d\le b,\ 2e\le b\), since every odd row needs an unused branch incidence and any edge between branch sites needs two. Hence b is at least \(cs/2\). The separate assertion excluding even two defects follows from §3 and the uniform large-density conclusion. This completes the written argument. No enumeration or girth-dependent order comparison was used.
