# Transverse connections forced along a long physical distance

2 January 2027 UTC. This uses [the packed thin-level test](radial_thin_packing.md#1-the-distance-test-and-the-count), in particular its exact aggregate interval premise. A small diameter at two banking levels has a further consequence. If two genuine paths crossed between them and could be separated inside the band too cheaply, the protected intervals would supply a forbidden power on a simple cycle. Both ends of the new shortest crossings may differ from those of the initial paths.

## 1. One chain of levels

Use X, z, n, \(\xi,p,C\) and the order and price inputs from [the packing statement](radial_thin_packing.md#1-the-distance-test-and-the-count). Thus \(p=q/(2-\theta)>1\) and \(\xi\) is the fixed surplus above twice the distance. We use a fixed tolerance below \(\xi/8\), decreasing \(\xi\) to at most \(1/2\). At integer \(r\) sufficiently large put
\[
                    B(r)=1+z+n\,r^{-p}\ln^C(2r).
\]
Allow the stated global-log variant throughout. All constants below may depend on the fixed inputs.

Choose any x,y of distance D. At each level \(i\le D\) from x take the component \(C_i\) on levels at least i containing y. Put
\[
       A_i=C_i\cap\{v:d_X(x,v)=i\},\qquad
                         w_i=\operatorname{diam}_X A_i .
\]
All \(A_i\) are nonempty by a geodesic to y. For \(0<i<j<D\) the open band is
\[
                   W_{ij}=C_i-(A_i\cup C_j).
\]
Every exterior neighbor of this band lies in \(A_i\cup A_j\), even if parts of the band have levels above j. This follows since \(C_j\subset C_i\), adjacent levels differ by at most one and every site touching \(C_j\) from outside has level \(j-1\). Bands of nonoverlapping level intervals have disjoint open parts, including when one end level is shared.

A crossing is a simple \(A_i,A_j\) path with open part wholly in \(W_{ij}\). It costs at least \(L=j-i\). Two internally disjoint x,y paths exist by 2-connectivity. Each one, stopped at its first \(C_j\) site and started from its last \(A_i\) visit before that site, gives a crossing. Thus there are at least two vertex-disjoint crossings, since both end levels exclude x and y.

Let \(b_{ij}\) be the following minimum over **all** pairs of crossings having nonempty disjoint open parts. Take the maximum number of vertex-disjoint paths in \(X[W_{ij}]\) connecting one of those open parts to the other, then minimize this number over the pairs. The path ends on the open parts count in disjointness. We do not ask for a prescribed pairing of such path ends.

There is a constant \(c>0\) such that for every collection of nonoverlapping level intervals with
\[
          L=j-i\ge r/c,\qquad
               w_i,w_j\le r,\qquad b_{ij}<cL/r,
\]
one has
\[
                           \boxed{\sum_{ij} L\ll B(r).}             \tag{1}
\]
The same bound holds for unrelated levels, roots and targets whenever the corresponding open bands are disjoint. The short connections at the ends are allowed to overlap between different tests. Estimate (1) is a bound on separated crossings, not on the number of edges at a high-degree contact.

## 2. Recovering both sides of an inexpensive separation

For each indicated band choose a witnessing pair. By vertex Menger a set \(S\subseteq W_{ij}\) of order \(b_{ij}\) hits every path joining their open parts, allowing deletion of the ends. Each open part has at least \(L-1>|S|\) sites when c is small. Color the components of \(X[W_{ij}-S]\) red and blue so that all remaining sites of the first open part are red and those of the second blue. No component is forced to have both colors. Denote the two unions by U and V.

Take two induced tests, on \(U\cup S\cup A_i\cup A_j\) and \(V\cup S\cup A_i\cup A_j\). All sites of U and V retain their **full X stars** in their own tests. Both tests have an \(A_i,A_j\) path by the actual initial crossings, since S was restored. Take a shortest such path in each test, choosing both endpoints freely from the indicated banks. Its length d is at least L. No interior vertex is a bank site. Use geodesic coordinates from 0 to d in each test. An interior site at coordinate t has distance at least \(\min(t,d-t)\) in its test from the union of both banks, by shortestness with free ends.

Join the two new \(A_i\) ends by a shortest X path of price at most r, and similarly at \(A_j\). A coincident pair needs no edge. The resulting walk can revisit S sites and use a fixed edge several times. We will separate all variable sites from these visits before using any length comparison.

## 3. Private sections of the new geodesics

On each geodesic split into consecutive full r-edge intervals and a remainder of fewer than r edges. Omit all intervals with an endpoint in the first or last \(4r\) steps, or within test distance \(3r\) of S. At most \(20r(1+|S|)\) edges in all on one geodesic are omitted. Indeed the geodesic sites within distance \(3r\) of any one site span an interval of length at most \(6r\), and charging an extra r at both ends of that interval pays for omitted intervals. The two end flanks and remainder cost at most \(11r\).

Every endpoint of a retained interval is at X-distance greater than \(3r\) from \(S\cup A_i\cup A_j\). A shorter approach would hit that union through sites of the corresponding open side, since those sites have all their X neighbors in the same test. The approach up to first hit would already be available there. In particular a walk of length at most \(2r\) starting at such an endpoint stays in the same open side, even in X. Each retained interval is a geodesic of X.

Take the induced test on the two open r-balls with ends restored, keeping the component containing this interval as in [the local tests](radial_thin_packing.md#2-one-type-of-failure-is-entirely-local). These tests are wholly inside the respective U or V, off S and the banks. They satisfy the missing-star guard. No replacement can meet either of the short connecting paths, since every site of the latter is within distance r of a bank. In its own test the open sites of each replacement have distance strictly less than r to both ends of the interval, because the short distance witnesses stay in the open side. Thus by geodesicity in that test they miss all the other original sites of the same path, and the open choices at different intervals are disjoint. Consecutive intervals may still have a common fixed end.

Each success gives an actual interval of excess at least \(\xi r/2\) for large r. Keep each failure fixed at length r. Write \(D'=d_1+d_2\) for the two chosen lengths, f for the total **edge length** of failed intervals and a for the total omitted length in §3 on the two paths. The value of the resulting closed walk after compressing successful sections to variable edges is at least
\[
                        \tfrac12\xi(D'-a-f)-a-f-2r .              \tag{2}
\]
It must be negative. Otherwise decomposing the even multigraph, with multiplicity for every repeated fixed edge, gives a simple circuit of nonnegative value. It cannot consist of a repeated fixed edge alone. Every lifted variable section has length at least r and meets other material only at its endpoints. Thus **this one circuit** lifts to a simple physical cycle on which every simultaneous price choice is genuine. Its interval reaches twice the bottom and contains a power of two, impossible.

Using \(a\le40r(1+|S|)\le80cL\) and \(D'\ge2L\), take for instance \(c=\xi/10^4\). Negativity of (2) then gives \(f\ge \xi L/4\). Across the entire family, tests on one parity of interval indices on each geodesic are disjoint, since at least one intervening interval separates them. The same short-distance argument as above handles an endpoint of one test in another test. Different geodesics in the same band have their retained tests inside disjoint U and V, and different bands have disjoint open parts. So two uses of [the aggregate inequality](aggregate_intervals.md) give total f of order \(O(B(r))\), proving (1).

## 4. Consequence through many levels

Fix a common L with \(r/c\le L\le D/8\). Among all level pairs \(1\le i<i+L<D\), the number with
\[
                              b_{i,i+L}< cL/r
\]
is
\[
                \boxed{\displaystyle
                   O\big((1+z)\ln(2r)+n\,r^{-p}\ln^{C'}(2r)\big).}     \tag{3}
\]
Indeed by [the width profile](radial_thin_packing.md#5-width-over-many-levels-and-many-roots) at \(\lfloor r/3\rfloor\), at most that many indices have one bad bank diameter. For all other weak indices separate by i modulo L. In each of the L residue classes, (1) allows \(O(B(r)/L)\) weak intervals. Increase the fixed logarithm exponent if needed. This proves (3).

For example take the 2-connected physical minimum, or one true lobe, with \(z\le1\). If \(D\ge n^b\) at any fixed \(b>1/(1+p)\), choose \(r=\lceil n^\rho\rceil\) with
\[
                       (1-b)/p<\rho<b .
\]
The error in (3) is \(o(D)\). At \(L=\lfloor D/8\rfloor\) this forces \(\Omega(D/n^\rho)\) vertex-disjoint transverse paths for **every** pair of disjoint crossings at all but \(o(D)\) starting levels. The statement also applies in any actual induced parent with its own z when \(z\ln n=o(D)\). The premise can first be tested with \(b>15/31\) at \(q=2\) by taking \(\theta\) close to \(1/8\).

With the [difference-count inputs](price_difference_seed.md#3-iteration-consequence) any fixed \(1<p<2\) is available. Thus the conclusion at bounded low count applies to **every distance power \(b>1/3\)**. At distance of order \(\sqrt n\), for example, one obtains any fixed transverse power strictly below \(1/4\), using \(p\) close to two and \(\rho\) just above \(1/(2p)\).

Consequently a long stretch of **two open channels** separated throughout by very few vertices is impossible at this scale. A thin ladder with a dense set of short rungs could meet the transverse lower bound. This result does not give the requisite lower bound on ordinary expansion across every vertex cut.

[Finite geometry checks](radial_thin_check.py) and [receipt](radial_thin_check.txt) test 225 genuinely simple trimmed returns, 177 nonzero local parities, 100 restored two-bank bands and 4,100 disjoint geodesic interiors. Run `python -B radial_thin_check.py` with NetworkX. The synthetic checks test the geometric interfaces only.
