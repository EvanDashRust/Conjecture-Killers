# Choosing the endpoint colors separately at all sites

This is a finite extension of the [forest alphabet](forest_alphabet.md), in **arbitrary degree** for the closed formula. It uses the parity calculation of [complementary forests](forest_turns.md). In the subcubic terminal test it gives a separate coefficient for each prescribed set of actual positions, rather than only for a length.

## A two-color conclusion

Color the vertices of any finite simple graph red and blue, arbitrarily. Count the following collections modulo two.

* Choose pairwise edge-disjoint nonempty simple paths, with **all their endpoints distinct**. A path can meet another internally. Use only paths with two blue ends and edge length \(1,3,7,15,\ldots\), or two red ends and edge length \(2,6,14,30,\ldots\).
* All remaining edges must form a spanning forest F. Every component, counting isolates, must contain an even number of sites of odd degree in the original graph.

This count has the parity of the edge-disjoint collections of simple dyadic cycles, including the empty collection. Thus if there is no dyadic cycle the path count is odd for **every one** of the vertex colorings. In a subcubic graph the chosen paths are vertex-disjoint: a site with an internal visit and an endpoint would have degree three, hence would be a forbidden singleton tree of F. Thus in that case the paths plus isolates form a spanning linear forest. Its nonsingleton components have **orders** equal to powers of two for blue ends and powers minus one for red ends.

In a graph without dyadic cycles a further simultaneous count follows. Let \(\mathcal L\) be the uncolored systems in the display above, requiring just the union of the two price lists, and let \(p(L)\) count their paths. Then
\[
                              \sum_{L\in\mathcal L} 4^{-p(L)}\ge1.
\]
Indeed the lengths force exactly one color at each of \(2p(L)\) distinct endpoints, and the other colors are arbitrary. Thus if each viable system requires at least p paths there must be at least \(4^p\) different systems. This is not a claim that the same system survives multiple prescriptions.

## The word calculation

Work over a commutative ring of characteristic two. A weight A on vertex words gives a scalar \(A(w)\) for each finite ordered word, including repeats. Use unit weights on the empty word and define the concatenation product by
\[
                   (A B)(w)=\sum_{w=ab} A(a)B(b) .
\]
The two subwords can be empty. Denote the weight on reversed words by \(A^*\). For a circular word C let \(\gamma_A(C)\) be the sum over every nonempty set of cuts between consecutive positions, of the product of A on the resulting blocks. Blocks are read in the one fixed direction. Cut positions are distinguished, even if the entries themselves repeat.

The cyclic transform is additive under this product:
\[
                      \gamma_{A B}=\gamma_A+\gamma_B.             \tag{1}
\]
Indeed split each cut block into its A prefix and B suffix, omitting empty parts. This gives a circular partition into nonempty pieces, each with one of two designations. At an A-to-B junction between consecutive pieces we can either retain the cut or regard them as the two parts of one original block. All other junctions must be cuts. Mixed lists always have both an A-to-B and a B-to-A junction, so this binary choice cancels them, never losing the last cut. The two unmixed cases give exactly the right hand side.

Let \(A(z)=(1+T(z))J(z^2)\), with \(T=z+z^2+z^4+\cdots\), \(J(0)=1\). Use \(A_r\) as the weight of every word of order r. Put \(B(z)=A(z)^{-1}\) in the ordinary series ring. As in the scalar calculation, \(\gamma_A\) on a circular word of length m equals the coefficient at \(z^m\) of \(zA'/A=T\), because \(T(1+T)=z\) and \(T'=1\). This is the power indicator.

Assign a scalar \(x_v\) to each site v. Use the word weight M which gives one on the empty word and \(x_u B_r\) on every nonempty word of order r starting at u. We have \(\gamma_M=\gamma_{M^*}\), since shifting every cut by one position pairs the products using block starts with those using block ends, preserving all block sizes. Thus \(M A M^*\) is reversal-symmetric and by (1) has **exactly** the same cyclic transform as A.

Its value on a word of order r at least one with first and last sites u,v is
\[
                a_r(u,v)=(1+x_u)(1+x_v) A_r+x_u x_v B_r .        \tag{2}
\]
Indeed the prefix and suffix multipliers in the product are respectively \(1+x_u+x_u B(z)\) and \(1+x_v+x_v B(z)\). The two mixed terms after multiplying by \(A(z)\) are constant series and do not contribute. Formula (2) gives one at a singleton, since \(A_1=B_1=1\). It also holds if \(u=v\).

More generally, the same argument works with
\[
         a_r(u,v)=[z^r]A(z)\,(1+x_u V(z))(1+x_v V(z))             \tag{3}
\]
for any series V of zero constant term. Take the nonempty M coefficients to be \(x_u V_r\) instead. Again every singleton has weight one. Formula (2) is \(V=1+B\). For \(J=1\) we have \(A=1+T,\ B=T/z\). Thus at \(x_v=1\) on red vertices and zero on blue, (2) gives precisely the two-color rule for nonsingleton orders. The mixed-end coefficients vanish in every order.

## Why the word identity applies to real graphs

Give each path of length l in the closed forest test weight \(a_{l+1}(u,v)\), using (2) or (3). Its endpoints, not its orientation, are all that the weight needs. We claim that the weighted count equals the same old dyadic packing parity.

For clarity here is a proof with high-degree sites included. Allow open trails instead of paths at first, leaving one end at each odd site of the chosen edge union D and none elsewhere. For \(F=G-E(D)\), the forest test is precisely the parity of choices of a subset R of F such that \(D\cup R\) is even. Indeed on each tree the boundary determines a unique selection when its total is even, and any cycle permits a toggle. The boundary condition on a component of F uses the original odd sites because F itself has even total degree there.

Fix the even union S. Pair every incident half-edge of S with one other incidence at the same site. Mark the edges of R. On each resulting closed trail there must be at least one mark. Between consecutive marked edges, a gap of r steps measured from mark to mark contains a word of r vertices joined by \(r-1\) unmarked edges. Give the word weight (2) or (3). A gap of one has weight one even at a repeated site.

For a fixed choice of the retained unmarked-to-unmarked transitions, suppose k unmarked ends and b marked incidences remain at a site. The number of completions to a pairing there is zero when impossible, and otherwise
\[
                       (b)_k\, (b-k-1)!! ,
\]
where \((-1)!!=1\). The parities of k and b agree. Thus the parity is zero at \(k\ge2\) and one at the permitted \(k=0,1\). All completions give the same product of the open-trail weights, because their different connections across marks do not affect the unmarked runs. A wholly unmarked closed trail is forbidden. This proves the equivalence of the marked-pairing count to the open-trail count with the indicated forest test.

For each whole closed trail, summing the marks gives the cyclic transform, hence its length must be a power of two. Nonsimple trails cancel on either side of the calculation. For a prescribed open trail edge set with distinct ends, temporarily add one edge between the ends. The closed edge set of a nonsimple trail has a site of degree \(2d\ge4\). After fixing all other transitions there are either no completions or \(2^{d-1}(d-1)!\) completions to a single circuit of those edges. This is even, as in [the first forest proof](forest_turns.md#removal-of-nonsimple-trails). For an open trail the length and endpoints are fixed, while the closed weight after summing the marks needs only the length. Thus this cancellation is valid at both stages. No word depending on the internal order of a nonsimple open trail is being factored out. The surviving closed choices are exactly simple dyadic cycles. This proves the claimed weighted identity.

In particular (2) is a multiaffine identity in independent site variables on the forest side, since all path ends are distinct, and its value is constant. For \(J=1\), write \(E_R(L), E_B(L)\) for the mandatory red and blue endpoints of an uncolored system. For **every nonempty** site set X,
\[
         \#\{L:E_R(L)\subseteq X\subseteq E_R(L)\cup E_B(L)\}
                        \equiv0\pmod2 .
\]
This follows by taking the coefficient of \(\prod_{x\in X}x_x\). It holds whether or not the graph has dyadics.

## Ordered positions on actual open paths

For the rest of the proof assume G is subcubic and s,t are distinct sites of degrees at most two. Use the same linear forests D, but now require each component of the complementary forest to contain evenly many members of
\[
                  \partial E(G)\triangle\{s,t\}.
\]
At an isolated site of D take weight one. For an arbitrary reversal-symmetric word weight W with one at both the empty word and singletons, give every other component its word weight in either direction.

Suppose the cyclic transform of W is the power indicator and G avoids dyadics. Then this sum is exactly
\[
                \sum_{P:s\leadsto t} W^{-1}(\mathbf v(P)),       \tag{4}
\]
where \(\mathbf v(P)\) is the whole vertex word of the simple path including both ends. Indeed in the forest calculation the union S now consists of one simple s,t path and disjoint simple cycles. Any cycle cancels after marking. On the open path every subset of marked edges, including none, divides its vertex word into nonempty consecutive blocks. The sum of their products is the concatenation inverse of W by the geometric series in \(W-1\), in characteristic two. Isolates off the union contribute one.

Here is an exact selector for the **order, labels and gaps** on the remaining path. Choose distinct sites \(s=x_1,x_2,\ldots,x_k\) with t either absent or last. Prescribe distances \(d_i\ge1\) from \(x_i\) to \(x_{i+1}\) for \(i<k\), and \(d_k\ge0\) from \(x_k\) to t. Put \(l_i=d_i\) for \(i<k\) and \(l_k=d_k+1\). Assume \(l_1\ge2\). For formal independent variables \(y_i\) use
\[
 M_i(w)=
 \begin{cases}
 1 & w\text{ empty},\\
 y_i & |w|=l_i,\quad w\text{ begins at }x_i,\\
 0 & \text{otherwise}.
 \end{cases}
\]
Set \(M=M_k\cdots M_1\) and \(W=M A M^*\). As before every singleton has weight one, and (1) for products and the shifted cuts for each \(M_i\) give the power indicator on circles. By (4) the coefficient of \(\prod y_i\) in the complementary forest sum is the parity of **exactly the paths passing the indicated tests**.

In fact
\[
                 W^{-1}=(M^*)^{-1} A^{-1}M_1^{-1}\cdots M_k^{-1}.
\]
In a contributing term the occurrence of \(y_1\) must use \(M_1^{-1}\) on the right. A left-side factor would require a block of order at least two ending at s, which occurs only at the very start of the word. Thus the left factors and the middle weight are evaluated on the empty word. The remaining monomial forces one marked block at each right factor in the prescribed order, of the exact prescribed sizes and with the indicated initial sites. Conversely every path meeting the requirements gives that factorization once. No inclusion-exclusion on extra marked visits is necessary because the original path is simple. Factors after the first can have size one.

For just s marked, taking \(V(z)=z^{d+1}\) in (3) at that site and taking the linear coefficient gives a particularly small test. For \(A=1+T\), the parity of simple s,t paths of **exactly d** edges, \(d\ge1\), is the parity of the above complementary forests with s at the end of one nonsingleton D path, whose order is in
\[
                   d+1+\{0,1,2,4,8,\ldots\},
\]
and with every other component of D of power order, allowing singletons. Indeed only a component having s as an end can carry that linear coefficient, and its other part has weight from A. This exact test has no other terminal prices on the open-path side.

## At the missing price

In a square-free G take markers on a proposed s,t route of length \(D-2\) at positions \(0,2,\ldots,D-2\), including t, for D dyadic. All prescribed gaps are two except for the final block of order one. Between two specified sites there is at most one common neighbor. Hence the selected coefficient is either zero or the indicator of one actual simple route. In particular there is no cancellation of two passages with the same marked sequence. A missing common neighbor, repeated middle or a middle coinciding with a marked site prevents the route.

An unordered version requires only the marked **set**. Append a fresh leaf r to t and use terminals s,r in (4). Leave s among the marked sites. Give every marked site x a variable \(y_x\) and use one M with nonempty coefficient \(y_x\) on two-site words starting at x, zero otherwise. In the product \(M A M^*\) a single component uses variables only at its two ends. For a marked set of \(D/2\) sites including s,t, the coefficient of their product in the forest sum counts simple s,t paths of length \(D-2\) visiting exactly the marked sites at their even positions. Indeed the s-block must start the right side of \(W^{-1}\) and the geometric series of \(M^{-1}\) then uses successive two-site blocks. The last block is \(t,r\). This is a parity on all possible orders of the marked set.

For a cubic-except-one-bivalent graph this is a finite reformulation on deleting the defect. To obtain a contradiction one still has to force at least one of the indicated coefficients to be nonzero. In particular the existence of the colored forest for every assignment does not assert that any one decomposition accommodates several different colorings.

## Verification

The [checker](check_colored_forests.py) and [receipt](check_colored_forests.txt) compare the two-color test with actual dyadic packings, including in higher degree. They evaluate labeled open intervals by independent path enumeration and the ordered concatenation on the forest side in small graphs. Run with Python 3 and assertions enabled.
