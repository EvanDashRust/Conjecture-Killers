# Turning a small separator in a gap into few damaged sites

This note treats the **new** labels introduced by further cutting an extracted gap. The original tail labels Y are still permitted with all their incidences. We will need the resulting sections both as sources of ordinary menus and as sources of short physical approaches.

## Setup and a local bound

Use [the gap extraction](gap_leaf.md) in a finite connected simple dyadic-free \(X\subseteq H\), with H finite simple 3-connected and \(|X|\le N\) for the one-defect minimum. Use all inputs of [short approaches](short_gap_approaches.md), in particular [polynomial interpolation](polynomial_interval.md) with the original host, and the physical one-defect comparisons. We work on a growing sequence, so all finite comparison orders are available. Let B bound all simple s,t lengths, P have length p and suppose there is no terminal price strictly between \(p-g\) and p, with \(g\ge\eta B\) and \(g\le p\), for fixed \(\eta>0\). Mark every site losing an H incidence, with total \(O(B^{1-\delta})\), fixed \(\delta>0\).

Take the cleaned \(X_0\), the geodesic interval I of P and the section \(F\subseteq X_0\) of the extraction with cutoff \(\lfloor B^{4/5}\rfloor\). Thus
\[
 |I|=\Theta(B),\quad |I|<g/10,\quad F\cap P=I,\qquad
 u+|Y|=O(B^{1-\mu}),\qquad \mu=\min(.1,\delta).
\]
Here I counts vertices. The u marks and edges to \(Y\subseteq P-I\) cover all missing incidences. Terminal prices across I in F are at most B by substitution. Every cycle in X meeting P twice has length at most \(2B\), and every simple path in \(X_0\) has length \(O(B^2)\) by [the cleaned path bound](short_gap_approaches.md#order-bounds).

Let Z be **one vertex of \(F-I\)** or **one nonempty interval of I**, possibly a singleton. In the interval case assume at least two sites of I remain. Write \(T=I-Z\). Take disjoint approaches from distinct T sites to Z in F, internally off I and Z. Repetition of the last vertex alone is allowed. With \(\nu=10^{-10}\), their number is
\[
              O\left(B^{1-\nu}+(u+|Y|+|Z|)\log(2B)\right).       \tag{1}
\]
The interval case will be used when its length is almost of order B. In particular we avoid multiplying \(|Z|\) by \(B^\nu\).

## Proof of (1)

We give the changes and checks for the [shortening argument](short_gap_approaches.md). Minimize total length preserving starts, targets and disjointness. Delete the final edges to Z so the remaining rails are in \(F-Z\), and mark distance \(r=\lceil B^{1-2\nu}\rceil\) from the start on every rail long enough. Each prefix minimizes length subject to avoiding other rails and all other sites of T, since after a shortening one could remove loops in the resulting walk.

**Transversal.** At most \(O((1+B/r)^3)\) disjoint T paths meet the marks. To see this, apply [the first foreign rail construction](long_access_cut.md#a-large-packing-meeting-s) to a packing, adding singleton rails at uncovered sites of T. On each path choose one mark, proceed both ways to the first other rail or the path end, and use its owner's prefix to the first hit of this segment. Continue through the mark to a foreign rail. There is such a direction since only one end could be the owner's start. The price through the mark is at least r by prefix minimality. A red-blue coloring keeps a constant fraction with owners red and destinations blue. Pair hits consecutively on each blue rail, accepting a hit at its T end directly and extending a lone hit to that end. The new paths are disjoint, internally off T, and each has a private owner among them. On the owner's approach go back from Z until first hitting this path. The hit is interior, no later than the mark when coming from Z. These third paths are disjoint from the other ears and each other except possibly at Z.

The new ears meet I only at their ends. Their closed spans can be stabbed by \(O(B/r)\) sites, since disjoint spans permit simultaneous substitution. At a stabbing site omit at most one ear using that site as tip. Separate left and right tips into rails **avoiding Z**. When Z is an interval, first classify each tip by which of the at most two intervals of T contains it, so the rail segments avoid Z. Within each class a monotone subfamily of h ears has \(h=O(1+B/r)\). Indeed connect the first and last interiors by their third paths and the segment in Z, trivial for one target. This avoids the ladder elsewhere. Crossing the strictly intermediate rungs on the two rails, omitting at most one for parity, gives a simple cycle meeting P twice as in [the ordered ladder bound](distant_rails.md#ordered-rungs). Its length is at most \(2B\). Erdős–Szekeres gives \(O((1+B/r)^2)\) ears per stabbing site, proving the estimate.

Apply [Kakimura, Kawarabayashi and Marx, Theorem 2.1](https://www.cs.bme.hu/~dmarx/papers/kakimura-jctb-scycles.pdf#page=2) in \(F-Z\) with terminal set T and the disjoint set of distance marks. The theorem gives a transversal Q of order at most twice the packing number. One may trim at T sites around a mark. Discard all rails meeting Q. Form the return core in \(F-Z-Q\) consisting of \(T-Q\) and all simple paths between distinct sites there. No surviving mark is in it. Each outside component touching the core has a unique attachment by [the two-link observation](r2.md#the-return-core-and-a-separator-lemma).

**Hanging pieces.** Each surviving marked rail has a prefix of length less than r to its last joint in the core and then stays in a single hanging component V. Different rails give different joints and components. No other surviving rail enters V, since that would use the joint too. Discard at most u such components containing old damage. At the others every H incidence is accounted for in V, at the joint or in \(S=Y\cup Q\cup Z\). There are at least two distinct actual neighbors in S by 3-connectivity, since V misses the many other P sites. One is the prescribed end.

Fold the label edges of V to one fresh site, keeping the joint with just its V edges. A repeated incidence or a dyadic supplies a path of price two or a dyadic between different sites of S. The interiors, including any used joints, are disjoint across the tests and miss S. Prices are \(O(B^2)\) by the cleaned path bound plus the two label edges. The [projection bound](congruent_section_distance.md#paying-for-failures-of-individual-folds) costs \(O(|S|\log(2B))\) such exceptions. In a remaining fold the apex has degree two and the joint degree one or two, by the one-defect test pruning the joint if a leaf. Hence there is one edge to each of two distinct actual labels, at distinct inward sites.

Use V with the joint if its degree is two, otherwise V alone. The first socket is the joint or its unique inward site. The other two are the inward sites of the two label edges. They are distinct from the first socket, since in the leaf case a coincidence would separate the rest of V by the common inward site and the other label in H. Small components of at most two sites may instead use their original rail. Denote the resulting connected piece by W. It lies in H with at most three sites of incidence loss. Use the first socket and the socket of the prescribed target y. Let \(d_i\) be their distance in W. If \(d_i< B^{1-\nu}/2\), take that shortest passage, giving a total length at most \(B^{1-\nu}\) with the prefix, possible lead and last edge.

**Long pairs.** Group the remaining cases by y and dyadic floor of \(d_i\). Two in one group are impossible. Distinguish the following cases.

* If y is **off I**, their shortest arms to the same y give a walk in **F** between starts of price \(O(d_i)\) since \(r=o(d_i)\). Hence the I segment between them has length \(O(d_i)\) by geodesicity. Use the other arm and this segment as an outside return for the first W, adding the first prefix, optional lead and edge to y. Every passage in the first W with the two prefixes, leads, label edges and the other W's shortest route gives an I ear in F, usable on P.
* If \(y\in Z\subset I\), take just the **one** arm. Its shortest version has price \(O(d_i)\), so the I segment from its own start to y has length \(O(d_i)\) by geodesicity. Use this segment, its prefix, optional lead and edge to y for the return. Each passage in W with its prefix, optional lead and edge to y is already an I ear, usable on P. In particular when the two starts straddle Z, do not follow the whole I segment between them and then the second arm. That walk repeats y.

In both cases the return is simple and misses W except at its prescribed sockets, since the hanging components are private, the arms have no further I sites, and W meets I at most at the initial socket if the joint is the start. Every W passage costs at most B by the stated substitution bound. For large B,
\[
                         B\le d_i^{1+10^{-8}} .
\]
The [polynomial interval theorem](polynomial_interval.md) applies with at most three damaged sites (take damage exponent one), order at most N, and the physical return of order \(O(d_i)\) inside X. It gives a dyadic, impossible. In counting the groups, \(d_i=O(B^2)\) by the cleaned path bound even for singleton groups. Thus we pay \(O(|Z|\log(2B))\). This is where membership of y in F saves the spatial bins required for targets on external tails.

The replacements occur simultaneously since the hanging components are private. In the single off-I case any two starts shortened to at most \(B^{1-\nu}\) are within \(2B^{1-\nu}\) along I by the same geodesicity. In the interval case each short start is within \(B^{1-\nu}\) of an end of Z along I. Counting distinct starts and adding the exceptions, including \(|Q|=O(B^{6\nu})\), proves (1).

## Disjoint sections retaining the original labels only

Fix \(\lambda=\min(\mu,\nu)/1000\). Put \(k=\lfloor B^\lambda\rfloor\). Partition I into k intervals \(J_i\) as equal as possible after setting aside \(k-1\) intervening gaps of \(\lceil B^{1-6\lambda}\rceil\) vertices. Write \(h=B/k\), so \(|J_i|=\Theta(h)\). We claim that there are vertex-disjoint connected \(F_i\subseteq F\) meeting P exactly in \(J_i\), containing all interval edges, with the original Y as exterior labels and only
\[
                       O(B^{1-4\lambda})                       \tag{2}
\]
marked sites **in total**. All unmarked sites have their complete H incidences in their section or to Y in X. In particular each \(J_i\) is still geodesic. Every choice of one simple passage across each \(F_i\) substitutes simultaneously on P.

For each pair of intervals take a separator in F allowing deletion of their own sites. Its order is \(O(B^{24\lambda})\). Indeed any disjoint packing trims to rungs off the two intervals of lengths at least their separation by geodesicity. Apply the long-rung part of [the gap extraction](gap_leaf.md#an-extraction-on-two-rails) with threshold half the minimum separation, rounded down. For clarity, a monotone subsystem has \(O((1+B/\text{threshold})^2)\) rungs. In the ladder proof there, at most three isolated private components can contain P sites off the two rails. In any other such component a short passage is impossible, since its ends would have positive saving less than g. The fan from a middle site in the original X to P in that proof is available since the rungs are in \(X_0\). The remaining return count uses only the two rails and the bound \(2B\) on cycles meeting P twice. Rung interiors need not avoid the rest of P, as in [the earlier subinterval application](short_gap_approaches.md#no-interval-with-a-small-supply). Erdős–Szekeres and vertex Menger give the stated separator. Let A be the union over pairs, of order \(O(B^{26\lambda})\).

Let U consist of A and all the intervening gap vertices. In \(F-U\) separate \(I-U\) from all sites with a neighbor in U in F. Include common sites of the two sets in the separator. A disjoint packing trims at the last I site and extends by one edge to U, giving distinct starts, with repeats permitted at U. Charge ends in a gap to that entire gap and all others to single members of A. Applying (1) separately gives a cut T' of size
\[
 O\left((k+|A|)\big[B^{1-\nu}+(u+|Y|+1)\log(2B)\big]
              + k B^{1-6\lambda}\log(2B)\right)
                       =O(B^{1-4\lambda}).
\]
Every charged path has no other I site and no other site of its assigned target. The estimate uses \(26\lambda+\lambda\ll\min(\mu,\nu)\).

Keep the components of \(F-U-T'\) meeting the surviving I, and restore \(T'\) with all induced edges inside \(F-U\). No unmarked retained site other than a restored one can lose an edge to U or any dropped component, by separation and the component definition. Restore \(A\cap\bigcup J_i\) with just their own interval edges. Mark these vertices, \(T'\), and surviving old marks. Before this last restoration no component in \(F-U\) could meet two different \(J_i\). The restoration only joins pieces of the same interval. Take the components of the respective intervals. There is no other P site in them, and all incidence charges fit (2). In particular no degree bound on a removed separator or gap vertex has been used.

This deduction is written under the earlier comparison, path-packing and interpolation inputs. It does not charge the original Y as damaged sites.
