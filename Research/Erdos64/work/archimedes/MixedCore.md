# Localizing the region missed by all mixed cycles

Here every physical cycle is eligible. This holds at \(R=n\) or at \(R=n^r,\ r>1-\delta\) under the guarded path estimate. The localization is a finite graph argument using a classical theorem. The later size bounds require more.

## 1. The two-contact obstruction

Let H be finite, simple and 2-connected. Color two disjoint nonempty sets red and blue, leaving other sites uncolored. Let M be the set of sites on simple cycles meeting **both colors**.

**Lemma 1.** Every component of \(H-M\) has exactly two different neighbors in M. Neither neighbor has a color. The induced graph on M is 2-connected. For any omitted component Z with contacts x,y no simple x,y path outside Z meets both colors.

First keep just two specified sites a,b and let L be the union of all cycles through both. It is 2-connected, since all these cycles share a,b. For a component W outside L retain L, add a single site v adjacent to its different contacts in L and omit everything else. This graph is 2-connected since there are at least two contacts. No cycle goes through a,b,v, since it would lift by a connection inside W. Use the [Watkins–Mesner theorem, in the form of Theorem 2.2 here](https://yu.math.gatech.edu/Papers/hajos6.pdf#page=4). In each of its three alternatives v lies in a component behind a two-vertex cut, and replacing v by **any** vertex of that component preserves the obstruction for a,b. In the common-cut case these are three different components, and in the other two cases the three prescribed components are disjoint with the same separator configuration. All vertices of L already lie on cycles through a,b. Thus that component can consist only of v. Its degree is at most two, proving the assertion for the two specified sites.

Start with this L for one site of each color. Maintain a 2-connected subgraph of M with every outside component attached at precisely two vertices. If a component W with contacts x,y contains another colored site u, make a graph on W, its two contacts, and one auxiliary site v forming the path x,v,y. Retain only the edges meeting W and this path. This graph is 2-connected. After deleting an ordinary site, every remaining component of W still reaches x or y by 2-connectivity of H. Deleting a contact or v is immediate. Apply the two-site result to v,u. The resulting subgraph less v is a union of x,y paths through u. Each extends to a mixed cycle using a path in L through a site of the other color, possible by 2-connectivity of L. Join this union to L. Each attached path has distinct ends there, so the enlargement stays 2-connected. The residual components in W have two contacts by the two-site result, since v had no neighbor other than x,y. Other outside components did not change.

After finitely many additions all colors are inside L. If a remaining component W meets a mixed cycle, that cycle gives an exterior x,y path with both colors. In W every site occurs on an interior x,y passage, by the same two-connected auxiliary graph and a cycle through v and that site. Thus the **whole** W can be added. This does not affect other outside components. We obtain M with the claimed structure. Finally a colored contact at an omitted component would give a mixed cycle through an edge from that contact into the component and an arbitrary site of the other color.

Color \(A-D_A,B-D_B\) for a broad triple cover \((D_A,D_B,T)\) of [JointMatching](JointMatching.md), assuming unused sites on both sides. Every unsaturated contact in \(U=S-T\) is outside M. Its entire component Z off M lies in \(S\cup D_A\cup D_B\), and both contacts belong to \(T\cup D_A\cup D_B\). All sites of Z outside S are used demand endpoints for a maximal packing. This localizes missed contacts to actual private two-ended regions regardless of degrees or the number of witnesses per pair. It does not localize a contact in T.

## 2. Moving a minimum balanced cut

Let \(h=\sigma(H)\le n/4\). A pocket means a nonempty connected set Z with precisely two different exterior sites x,y. Let S be a minimum half-balanced separator.

**Lemma 2.** If \(|Z|\le n/2\), then \(|S\cap Z|\le 2-|\{x,y\}\cap S|\) whenever \(S\cap Z\ne\varnothing\). Replace the deleted interior sites by all missing contacts. The restored Z is isolated from the exterior, and no surviving exterior component grows. Optimality proves the claim.

If \(|Z|\le h-1\), **all** sites of S in Z can be moved to its exterior contacts while preserving the minimum. If the preceding replacement costs no more we are done. The only remaining case is a single site s of S in Z and both contacts outside S. Put \(G=H-(Z\cup(S-\{s\}))\).

* If x,y belong to different components of G, the smaller has order at most \((n-|Z|-h+1)/2\). Keep that contact and delete the other in place of s. Even adding all of Z there leaves order at most \(n/2\) since \(|Z|\le h-1\).
* Otherwise every component of \(H[Z]-s\) still sees x or y, because H has no cutvertex. All those sites already lay in the one component of \(H-S\) containing x and y. Restoring s adds one site there. Deleting x pays this one, even if the enlarged component splits.

This argument uses exact balance. Distinct nonadjacent pockets can be cleared successively if none of their contacts lies in another pocket.

## 3. Taking all small pockets at once

Here H is the true minimum. Write \(K_0\) for the largest ambient series class, keeping this graph-dependent value visible unless using BC-STRONG. For an integer \(L\ge1\) let W be the union of all pockets of order at most L. Put
\[
                 B_L=4(L+2)(K_0+L+3).
\]
**Theorem 3.** If \(B_L\le h-1\), each component of \(H[W]\) is itself a pocket of order at most \(B_L\). Consequently some minimum separator avoids **every** pocket of size at most L.

Start one component with a small pocket, repeatedly merging an intersecting or adjacent small pocket until no more remain. In this argument take on each union V the actual edges meeting V, with its two contacts but no edge between contacts. Maintain the assertion that every nonbridge block of this graph has order at most \(L+2\). All intermediate unions under consideration have size at most \(B_L+L<n-2\) before reestablishing their bound, so every union has at least two exterior sites. The initial assertion holds by size.

For two connected sets X,Y being merged, containment is immediate. If disjoint and adjacent, each absorbs a contact of the other. Exactly one edge connects them since both are left with one distinct outside contact each. Thus the connecting edge is a bridge in the union test. If they intersect without either containing the other, exterior-size submodularity gives exactly two exterior sites for both intersection and union. This submodularity follows by taking sizes of unions of closed stars and subtracting the set size. Connectivity ensures \(X\cap Y\) sees a site p in \(X-Y\) and q in \(Y-X\). They are its entire exterior. Hence the exterior of X consists of q and a site r outside the union, and that of Y of p and a different site t outside. The only possible edge between the two differences is pq. The union test runs in series from r through \(X-Y\) to p, then through the intersection with contacts p,q (also allowing pq), then through \(Y-X\) from q to t. Each of the three pieces is a subgraph of one previous test. No nonbridge block can straddle those single joints. This proves the block assertion.

For any union with this assertion, its incidence tree of blocks has all block centers on the route between the two outside contacts. Otherwise a branch with no other exit would contradict 2-connectivity of H. At most one nonbridge contains the original defect internally, or the defect may separate two bridges. Remove the exceptional term or split at that joint as applicable. There are at most two remaining strings. On each clean nonbridge both ports are bivalent inside the block by strict order. Between consecutive terms there are at most \(K_0\) real joins in total, since each is in one series class of H, and at most \(L+1\) identified joins by [the order-decreasing rule](BridgeTheorems.md#2-the-additional-force-of-bc-strong-off-balls). Thus the number g of nonbridge blocks is at most \(2(K_0+L+2)+1\), allowing the exceptional one. There are at most \(g+2\) bridges. The block order identity bounds the union size by
\[
                      1+(L+2)g\le B_L .
\]
This closes the induction. Components obtained at termination are disjoint and nonadjacent, so Lemma 2 applies to them in succession.

With BC-STRONG one may take \(L=\lfloor\sqrt h/10\rfloor\) once h exceeds a fixed threshold depending only on the class bound. Without it the formula retains the actual parameter. At each **fixed** L the same conclusion for all sufficiently large h follows just from BC-RADIAL and the fixed-run observation of [RadialConsequences §1](RadialConsequences.md#1-what-counts-as-a-long-string). In fact each clean string has at most \(L+1\) identifications, and its consecutive runs have bounded length at price cap \(L+1\). Thus the component-order bound in that variant is a fixed function of L. No rate in growing L is asserted from BC-RADIAL alone.

## 4. Capacity is asymptotically attained in the broad regime

Choose the minimizing separator just obtained and any balanced grouping with both sides at least \(n/4\). Use the broad list of all actual contacts. Let j be the size of **any maximal** K-packing, with \(h+2j\le n/2\) and both shores still having unused sites (otherwise there is already a linear packing). The components Z of Lemma 1 containing unsaturated contacts have more than L sites by Theorem 3. They lie inside a set of order \(h+2j\). Each contains at most two contacts by Lemma 2. Consequently
\[
        h\le j/K+\frac{2(h+2j)}{L+1},\qquad
   \boxed{\quad j\ge Kh\,\frac{1-2/(L+1)}{1+4K/(L+1)} .\quad}       \tag{7}
\]
There is no factor for the number of ways a path can revisit another separator site. In the regime \(Kh=o(n)\), BC-STRONG gives \(j=(1-o(1))Kh\) whenever \(h\to\infty,\ K=o(\sqrt h)\). For \(K=O(\sqrt h)\) one gets \(j=\Omega(Kh)\) at growing h. At fixed K the asymptotic equality requires only the bounded-run consequence of BC-RADIAL, taking L as a sufficiently large fixed number after the desired tolerance is given.

The statement cannot be inverted into a bound on h without an independent input. At \(h\asymp n^\omega,\ K\asymp n^\theta,\ 0\le\theta\le\omega/2\) the attained demand exponent is \(\omega+\theta\) up to the linear cap, and the resulting net exponent is exactly \(\omega\). The deficit is \(1/2-\omega\). It would be circular to insert \(\omega>1/2\) here. This result removes a possible bottleneck in partner selection and identifies the case T containing almost all of S as the main physical problem.
