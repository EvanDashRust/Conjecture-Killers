# A uniform deficit gap and unavoidable bounded cores

**Written theorem conditional on the stable routing inputs, 27 December UTC.** This changes the large-core conclusion into a covering statement. Use finite simple graphs and let
\[
 b_J(S)=\sum_{v\in S}(3-d_{J[S]}(v))_+,\qquad
 f(s)=\frac{s}{100\log_2(2s)} .
\]
An ordinary qualifying set is nonempty and satisfies \(b_J(S)\le f(|S|)\). It is minimal if all proper nonempty subsets fail. No specified host order or upper degree bound is part of the definition.

At least one of the following holds.

1. There exists a dyadic-free graph of order at most **2811** with minimum degree at least two and at most one bivalent. In particular an unrestricted counterexample exists on at most **5621** vertices.
2. There are absolute \(\epsilon>0\) and K such that **every** nonempty dyadic-free J with \(b_J(V(J))\le\epsilon |J|\) contains an ordinary minimal qualifying set of order at most K.

This is stronger than just a ceiling on the order of a minimal qualifying core. The allowance in the host of alternative 2 is a fixed fraction. The set obtained in it satisfies the original logarithmic condition. In particular at an unrestricted minimum m above 5621, alternative 2 applies even after deletion of a fixed positive fraction of all vertices' worth of **edges**. A linear packing follows, with overlap only at high sites. The constants are unevaluated. No search through 2811 or 5621 is claimed.

The [independent review](uniform_core_review.md) checks the charge argument and localizes the small comparison to at most one missing vertex. Its [second proof](tilted_transfer.md) uses a uniform interval of slopes. The [coverage map](ViseClosure.md) records what the result supplies for each finite minimizing class.

## Which input is being used

We use [the stable expander theorem](stable_expander.md#statement), [the prescribed-anchor routing](prescribed_anchors.md), [the skeleton and two-link review](trunc_skeleton.md), [the bounded spoke proof](bounded_spoke.md) and [the final physical closure](trunc_review.md#5-exact-physical-closure) of the [arbitrary-degree transfer](truncated_transfer.md). These are written mathematical dependencies. The present argument does not use a growing comparison threshold N, a bounded-degree host assumption or a numerical computation beyond the small constants already in that transfer.

An important accounting distinction is that an inherited bivalent costs **one** when retained with its old neighbors. A coarser estimate of three per marked site, adequate for a vanishing fraction of marks at the original rate, would not justify the new absorption step.

## Choose a minimally qualifying set with a varying allowance

Exclude alternative 1. Suppose alternative 2 fails. For each integer i take a nonempty dyadic-free \(J_i\) with total deficit at most \(|J_i|/i\) and **no** ordinary minimal qualifying subset of order at most i. Put \(\theta=1/i\), and choose an inclusion-minimal nonempty W in \(J_i\) satisfying
\[
                     b(W)\le f(|W|)+\theta |W| .
\]
This exists by taking the whole graph as an initial candidate. Put \(n=|W|\) and work in \(G=J_i[W]\). Necessarily \(n\to\infty\). On bounded orders the positive distances from f(s) to the next strictly larger integer have a positive minimum. Hence for sufficiently small \(\theta\) a bounded W would qualify ordinarily, and would contain an ordinary minimal set of order at most i. No growth of the **smallest ordinary core in an arbitrary given host** has been assumed.

Eventually G has minimum degree at least two. Removing a vertex of degree at most one decreases the deficit by at least one, while the allowance decreases by less than one. Also the [expansion calculation](truncated_transfer.md#put-the-lost-incidences-in-the-induced-host) still applies. Indeed if \(A\subseteq W\) has size \(1\le s\le n/2\) and y exterior neighbors with \(y\le s/2\), the two proper subsets in that calculation give
\[
             3y> f(s+y)+f(n-s)-f(n)+\theta y .
\]
The last term is favorable. Thus with \(L=\lceil\log_2(2n)\rceil\), \(R=100(L+2)\), the stable theorem applies with the same parameters, eventually \(n\ge R^{1000}\). Denote its deleted set by Q, its size by \(q\le R^{325}\), and its anchor set by A. Write T for the simple 3-connected skeleton. Off the anchors in \(G-Q\) use the same disjoint pieces as in the original transfer. Each has at most two exterior neighbors there and order at most \(20R^2\).

For a piece P let s denote its order, d the number of its vertices bivalent in G, and \(Q_P\) its actual neighbors in Q. Set aside all pieces with some site seeing two or more members of Q. They occupy at most \(20R^2\binom q2\) sites, by square exclusion. On all other pieces \(|Q_P|\le s\).

## Charging the excess over the varying allowance

Use the [induced union test](truncated_transfer.md#the-repeated-neighbor-estimate) for a collection I of remaining pieces with total order t. Include their Q neighbors and those other exterior neighbors with at least two contacts into the union. The resulting U has order between t and \(t+q+2|I|\) and satisfies
\[
                   b(U)\le\sum_{P\in I}(d_P+2)+3q .
\]
When three pieces have the same \(Q_P\), the Q term disappears. Every included Q vertex then sees three different pieces. The two units per piece bound the losses from its other exterior neighbors, each charged at most one. A bivalent in G contributes its one preexisting unit separately. The estimate does not bound the original degree at an exterior neighbor.

Write \(A_0=\lceil\sqrt L\rceil\). In the following two tests call the indicated pieces exceptional, in addition to those set aside already.

* For \(2809\le s<A_0\), take the pieces satisfying
  \[
                  d+2\le\theta s+s/(100\log_2(6s)).
  \]
  There are at most two for any fixed size and Q neighborhood. Indeed three give \(b(U)\le3\theta s+f(3s)\) on a proper set of order at least \(3s\), contradicting minimality for the varying allowance. There are at most \(2 A_0^2(1+q)^{A_0}=2^{o(L)}\) exceptional sites of this kind.
* For \(s\ge A_0\), take the pieces satisfying
  \[
                  d+2\le\theta s+s/(100000\log_2 L).
  \]
  If there were \(L^{400}\) of them, their union test would give \(|U|\le L^{403}\) for large L. Also \(3q=o(t/\log L)\), so
  \[
         b(U)\le\theta t+2t/(100000\log_2 L)
                       < \theta |U|+f(|U|).
  \]
  This is again a proper set. Thus only polynomially many sites in L occur here.

Let e count all exceptional sites together with Q. Then \(e=o(n/\log_2 L)\). Call a nonexceptional piece good if its order is at most 2808 and it has no bivalents in G. Call the other nonexceptional pieces bad. For all sufficiently large i, every bad piece satisfies
\[
             d-\theta s\ \ge\ \frac12+\frac{s}{200000\log_2 L}.          \tag{1}
\]
For \(s\le8191\) such a piece has \(d\ge1\). In the range starting at 2809 use \(f(3\cdot2809)>6\), equivalently \(2^{8427}>16854^{600}\), and monotonicity. Now \(\theta\to0\) and \(\log L\to\infty\) prove (1) uniformly on these bounded sizes. For \(8192\le s<A_0\), half of \(s/(100\log_2(6s))\) exceeds \(5/2\) and the other half suffices for the size term. For \(s\ge A_0\) the unused half of \(s/(100000\log_2 L)\) eventually exceeds \(5/2\).

Let g be the order of the anchors and good pieces together, and j the number of bad pieces. Summing (1) and using the actual deficit in W gives
\[
        j/2+\frac{n-g-e}{200000\log_2 L}
                         \le \theta(g+e)+f(n).                            \tag{2}
\]
In particular \(g=\Omega(n/\log L)\). Otherwise along a subsequence with \(g=o(n/\log L)\), the right side is little-oh of \(n/\log L\), while the second term on the left is not. Now the right side is \(o(g)\) since \(\theta\to0\). So \(j=o(g)\). This controls the **number** of bad pieces even if their **order** is most of the graph. It is the point needed for the matching of links.

## Check that the remaining transfer has enough sites

If the stable modulus H had no odd factor greater than one, the [physical cycle interval](outside_residues.md#fixed-returns-and-the-cycle-spectrum) would already hit a power. Thus \(H/\gcd(H,2)\) has an odd factor greater than one. It divides every simple passage price between distinct anchors in \(G-Q\). There is no unit anchor link. In particular each skeleton link consumes a nonempty private piece.

Each good piece supplies a simple path of power length in \([2,2809]\) between distinct labels of \(A\cup Q\), with interior in the piece. This is the [fold and opening argument](trunc_review.md#3-a-linear-anchor-count-using-only-squares). If a single site sees two labels take length two. Otherwise identify the exterior labels to a new point. No parallel edge is created. With no contacts, or after removing a single-contact leaf, a smaller one-defect witness is already impossible. With at least two contacts a forced dyadic through the new point opens between distinct real labels, since a return to one physical label would be a dyadic in G. Both endpoints cannot lie in A by the modulus.

For any one of the eleven possible powers the pairs are distinct and form a square-free graph. Doubles or squares lift to physical powers using disjoint interiors. There are at most \(\binom q2\) edges inside Q. On the edges from A to Q, summing degrees over A gives at most \(|A|+\binom q2\) by charging pairs of neighbors. Consequently
\[
                g\le |A|+2808\cdot11\left(|A|+2\binom q2\right).
\]
Thus \(|A|=\Omega(g)=\Omega(n/\log L)\). The total number of nongood links is at most \(j+e=o(|A|)\).

Take a maximal matching on the good links. If it covers fewer than a quarter of the anchors, choose half the anchors, rounded down, among unmatched sites incident to no bad or exceptional link. Every neighbor of these sites is a matching endpoint by maximality. The skeleton expansion gives a matching of size \(\Omega(|A|/R^2)\) in either case. In particular the matching has
\[
                         \Omega\big(n/(R^2\log L)\big)
\]
edges, still larger than every fixed power of R. There is a passage of price at most 2809 between some two anchors, so \(H\le5618\).

For precision the remaining steps are as follows.

* Fold the Q contacts of one matched piece, keeping its two poles. The piece including attachments has at most 2808 interior sites. A new dyadic in this fold opens between two different Q labels. Two occurrences with the same pair and length close to a simple dyadic of twice the price because the matched pieces are disjoint even at their poles. Thus only \(O(q^2)\) matched pieces can fail this fold, using the bound 2811 on its order.
* At every retained occurrence apply [the spoke argument](bounded_spoke.md). Its only one-defect comparisons use at most \(2808+2+1=2811\) sites. We obtain a passage P and a power-length spoke, of length a with \(2a\ge2^{v_2(H)}\), from an interior position of P to a real Q label. It misses P after its start. Degree here is in G with the actual Q contacts restored. This uses the absence of any bivalent in the good piece, not an overall upper bound on the number in G.
* Record the label, ordered pole potentials, passage length, position and spoke price. These give \(O(q)\) records, since all the other entries are bounded. If Q is empty the spoke is impossible already. Otherwise there are more than \(R^{10}\) repetitions on the matching. Take two with the [two-link property](trunc_skeleton.md#choosing-two-links). The first prefix, the two spokes using the same physical label, and the second suffix give a physical return of length \(|P|+2a\).
* Forbid both interiors in the opposite route. Their order is bounded, and after a further deletion the surviving anchors remain connected by the two-link property. The majority component contains these surviving anchors by expansion and the anchor count, which still exceeds every fixed power of R. The unchanged [exact closure](trunc_review.md#5-exact-physical-closure) now applies. The required total cycle residue is \(2a\bmod H\). Powers in that residue recur with exponent gap at most 5618, and the stable interval contains one with enough room for the outside segment. This is a simple dyadic in G.

This contradiction proves the theorem. It uses a sequence solely to obtain two universal constants in alternative 2. It does **not** hypothesize a sequence of different finite minima. If alternative 1 occurs, identifying the single bivalents of two copies, when needed, is simple and gives the stated order bound. All cycles stay in their own copies.

## Finite coverage in the original graph

Suppose alternative 1 is false. Let a nonempty dyadic-free graph G have order n and deficit \(b_0\). For any set S of vertices meeting every ordinary minimal qualifying set of order at most K, with \(S\ne V(G)\), we have
\[
              b_0+|E(S,V\setminus S)|>\epsilon(n-|S|).                  \tag{3}
\]
Indeed otherwise \(G-S\) qualifies for the new theorem. The internal degrees of any subset found there are the same in G. In particular a hitting set of vertices of degree at most three has \((3+\epsilon)|S|>\epsilon n-b_0\), also valid for the full vertex set. For an edge version, the family to hit must include qualifying **subgraphs**, even when edges on their vertex sets have been omitted. Deleting one edge costs at most two units and leaves the order unchanged. Thus every edge set meeting all such subgraphs of order at most K costs more than \((\epsilon n-b_0)/2\) edges. A set merely touching an induced region in an optional internal edge need not destroy qualification.

At an order minimum with edges minimized second the high sites are independent. This applies at the unrestricted, one-defect and two-defect order minima with their own hypotheses. Write R for the sites of degree at most three in G. Greedily select ordinary inclusion-minimal qualifying cores of order at most K and delete **only their R sites**, leaving all highs available. Each selected core has minimum degree at least two by the leaf calculation, so it contains an R site. At termination the union of deleted sites is a hitting set. The cores have mutually disjoint R parts and are genuinely edge-disjoint in G because no edge has two high ends. Their number t satisfies
\[
                 tK\ge\left|\bigcup_i(W_i\cap R)\right|
                              >\frac{\epsilon n-b_0}{3+\epsilon}.        \tag{4}
\]
There is no maximum degree hypothesis. With a bounded maximum degree one may instead delete entire cores in (3), obtaining a vertex-disjoint packing with denominator \(\Delta+\epsilon\).

Now take a **single unrestricted order minimum** of order \(m>5621\), minimizing edges second. The small alternative is impossible. Hence (4) with \(b_0=0\) holds at this finite m. If also \(m>2K-1\), each selected core has at least two bivalents and order at least 2452, since otherwise it gives a smaller unrestricted graph directly or by the wedge construction. At the one-defect minimum N above 2811 the small alternative is impossible directly, and (4) holds with \(b_0\le1\). If \(N>K\), the same lower bound on core size follows there directly. No equality of these two minima is required.

The estimates force a linear packing on the ordinary vertices even in the high-concentration alternative of [Clarence's greedy dichotomy](https://github.com/EvanDashRust/Conjecture-Killers/blob/83e99751b8085c296490ca4aa04f5306bbf27ccf/Research/Erdos64/work/clarence/small_core_closures.md). They permit repeated use of high vertices as actual common contacts. Cycles obtained by independently using two occurrences of such a contact must still be checked for simplicity. Neither the estimates nor their noneffective constants exclude a finite minimum.
