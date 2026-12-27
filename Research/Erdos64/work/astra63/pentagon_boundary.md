# A pentagon-covered region behind one vertex

**Theorem.** Let \(Y\) be a finite simple triangle-free graph. Suppose a nonempty connected vertex set \(S\) has at most one outside neighbor. Every site in \(S\) has degree three in \(Y\) and lies on a pentagon of \(Y[S]\). Then there is a simple dyadic cycle inside \(S\) together with its possible outside neighbor. There is no degree condition at the outside site or elsewhere.

If there is no outside neighbor this is [pentagon coverage](pentagon_coverage.md). Otherwise keep the induced graph on \(S\cup\{U\}\) where U is the single outside neighbor. Assume no dyadic. Take a maximal family of disjoint pentagons **inside \(S\)**. The coverage argument applies to the pentagons inside that set, since every common vertex there has degree three. It yields the same pieces P and X partitioning S. We do not use any pentagon containing U. Keep U as a single site with any positive number of seams. No two reach the same piece, by the triangle, square and octagon tests in [the singleton proof](pentagon_singleton.md).

## The part of the anchored proof that is needed

Everything through (1) and its proof in [the singleton argument](pentagon_singleton.md#start-at-u-on-a-specified-edge) holds for **each** prescribed initial seam at U. For clarity, choose a path starting along it and apply the same length and T tie-break. A good continuation from its first neighbor always exists, because no second seam from that piece goes to U. A return to U always uses just the closing seam and the initial seam in the price calculation. No bound on the degree of U is used. Rotations at positive indices leave the prescribed starting seam fixed. In particular degree one at U would already contradict the required closure.

Thus from every neighbor \(a\) of U there is an arrow \(a\to c\) to a different neighbor. It has a middle \(b\) and comes from the path \(U,a,b,\ldots,c\). The circuit \(U,a,b,c,U\) has a good turn at a, and T at b and c. In particular the target and the middle are P sites. Keep the actual supporting path for each arrow.

## Adjacent ends are impossible if the source is P

Take an arrow \(a\to c\) with a of type P. If \(a,c\) are adjacent we have a pure P triangle on \(a,b,c\) with T at b. The single-T and two-T tests force the triangle to be all T.

This is exactly the terminal argument at the end of [the singleton proof](pentagon_singleton.md#the-three-starting-seams). We recall why it needs no assumption that b is another neighbor of U. Number the sockets at c so U is at 0 and b at 3. The triangle requires a at 1. Since b is a pivot not the predecessor, the incoming socket of the path at c is 4 or 2.

* At 4, the exit to U is good and the exit to a is bad. The suffix from a has T at both ends. With no old T the suffix has at least four sites and the two-T test suffices. With an old T the good-return argument gives only one, at least six sites on this suffix and at most one X of type A. Thus the three-T test or the six-site price 16 applies.
* At 2 the good exits are a and b in this order, U is bad, and they are on the all-T triangle. The pure P suffix case of the bad-return argument gives only P sites off U and no old T. The other bad exit, at 4, has a positive pivot \(j>2\) with good forward and T backward turn. The middle cycle from a to this pivot and c has three T turns and at least four sites, impossible.

In both cases the argument concerns only the arrow's path and exits at its terminal. In particular the claimed nonadjacency holds for every arrow whose initial site is P.

## Two consecutive arrows suffice

Opposite arrows with P endpoints are impossible. Distinct middles give a pure P square, and a common middle would require a turn at a shared endpoint to be both G and T. All these seams between P sites are unique.

Start at any **target** of an arrow, which is necessarily a P site. Follow two more arrows, say \(a\to c\to d\) with respective middles \(b,b'\). All these sites are P. We have \(a\ne d\) by the preceding observation. The middles differ, since at c the same seam to a common middle could not make both T and G with its seam to U. Also \(b\ne d\), since otherwise the edge \(b,c\) would join the two ends of the second arrow. Similarly \(b'\ne a\), since otherwise the edge \(c,b'\) would join the ends of the first arrow. These are all the possible coincidences between the two triples apart from c itself. Hence
\[
                         U,a,b,c,b',d,U
\]
is a simple quotient cycle. Its turns at \(b,b',d\) are T, that at a is G, and the one at c is G or T. Both words give physical length 16. Indeed with three T turns the minimum is 14 and one may add two units. With four T turns the minimum is 15 and one may add one. This contradiction proves the theorem, irrespective of how many other seams meet U.

## Consequences and checks

* The theorem applies with any one exceptional vertex of unrestricted degree if all other sites are cubic and covered by pentagons **avoiding** that vertex. In particular it implies the singleton theorem even if U is not cubic.
* In any triangle-free cubic graph avoiding dyadics, every connected component induced by the sites that lie on pentagons has **at least two distinct outside neighbors**. All its pentagons are internal by definition. In particular if a vertex separates the graph, every component left by deleting it contains a site lying on no pentagon. To see this, suppose a component is covered in the full graph. If its covering pentagons avoid the separator, apply the theorem directly to that component. Otherwise a pentagon through the separator uses two edges to the component. The separator has only one incidence left for all other components by cubicity. The component together with the separator is therefore covered by internal pentagons and has just one outside neighbor, again impossible.
* Let \(F\) be a connected finite triangle-free graph with degrees two and three, independent bivalent sites and pentagons covering every vertex. Then \(F\) has a dyadic cycle or two distinct bivalents are joined in \(F\) by a simple path of length \(2^j-2\) for some \(j\ge2\). Add a common neighbor to all bivalents and apply the theorem. The independent-site condition keeps the graph triangle-free. With just one bivalent, a dyadic in \(F\) is forced.

An auxiliary [fan check](check_singleton_fans.py) tests the anchored step, independently of the divisions into suffix cases, for path lengths two through nine. Run it with Python 3.10 or later and assertions enabled, with [the menu checker](check_pentagon_singleton.py) in the same directory.

~~~sh
python -B check_singleton_fans.py
~~~

The local model assumes a return to U, restricting to a good such return when the terminal is X, since the original positive-pivot proof handles the other X case. It allows each required exit to go to any position on the path consistent with the parallel rules, checks all corresponding two-exit circuits and rejects tie-improving rotations at positive pivots. It ignores unused exits and constraints from the rest of the graph. At a P site one ordered representative suffices for each G or T pair. At an X, interchanging the two length-three arms and reversing their ends give one ordered representative at A and two at B, according to which incidence is at socket 1. The [receipt](check_singleton_fans.txt) covers 43,462 path histories and retains only arrow cases. This is a small control. The unlimited-length comparison and the extension to an arbitrary number of seams are written proofs.
