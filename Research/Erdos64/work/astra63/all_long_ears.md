# A power saving for every disjoint family of long ears on a longest rim

Use the actual opening hypotheses of [the long-window calculation](long_ear_windows.md). Write \(M=|C|\) for the global largest opened logical circumference, achieved by the chosen C, and \(L=\lceil\log_2(2M)\rceil,\ \lambda=\log_2 L\). An ear meets C at two distinct tips, has no C edge, and otherwise avoids C. All lengths in the statement are **logical lengths of the ears themselves**, independent of their spans on C and of the actual prices of the slots.

**Theorem.** For every \(R\ge 2^{\lambda^7}\), a vertex-disjoint family of ears, all of length at least R, has size
\[
                         O\left(M R^{-2/9} L^{12}\right).       \tag{1}
\]
The tips are included in the disjointness hypothesis. No adjustability assumption is made on the given ears. This is an asymptotic written bound, with noneffective comparison inputs.

The tools are [long windows](long_ear_windows.md), [the bare return-core patch](bare_return_patch.md), the projection of [finite through menus](one_hub_fans.md#the-common-finite-menu-and-the-projection-estimate) and the two-start version below of [the degree-free rank cut](three_start_cut.md).

## Two kinds of adjustable alternatives

Use \(V=\lceil2^{\lambda^6}\rceil\). For \(Q\ge 2V\) we need the following two bounds on a matching of ears of lengths at least Q. In each case the interiors of **all** available supports for one ear miss C and all the others.

* If every ear uses a nonbare slot, the count is \(O(M Q^{-2/9}L^{14/3})\) by [long windows](long_ear_windows.md#the-adjustable-light-pairs).
* If all ears use only bare slots and each has a menu \(p+T\) of genuine bare options with the same two tips, \(p\ge Q\), \(0\in T\subseteq[0,K]\) and \(\gcd T=1\) or 2 for fixed K, the count is
\[
                       O_K(M Q^{-2/9}L^{20/3}).                  \tag{2}
\]

Indeed sort the latter by \(D'\le p<2D'\), for dyadic \(D'\ge Q/2\). On the chosen p paths the [heavy-pair count](long_ear_windows.md) applies directly at \(D'\). For pairs of multiplicity at most three keep one support per occupied pair. Refine the original \(D'/128\) bins on C so each has physical length at most \(D'\) when slots are taken at their chosen lows. This costs \(O(M/D'+L^2)\) bins in all by [price trim](route_trim.md), breaking at the exceptional edges and at every step that would overflow. The represented graph on the new bins is still simple. Its physical intervals and all the private options are simultaneously realized at their actual prices. The cited finite-menu extension of [adjustable projection](adjustable_projection.md) gives a count
\[
       O_K\left((M/D'+L^2)(D')^{7/9}\log^{14/3}(2D')\right).
\]
Use \(D'\le M\) by maximality. The heavy-pair bound is smaller, since \(Y=\lceil2^{\lambda^4}\rceil=(D')^{o(1)}\). Sum the dyadic classes to obtain (2). No active option on the rail gaps is required.

## Start with a contrary scale

Take dyadic \(D\ge 2^{\lambda^7}/2\). It suffices to exclude, as \(M\to\infty\), a family of at least \(M D^{-2/9} L^{12}\) ears with lengths in \([D,2D)\). Discard every ear with a nonbare edge using the first adjustable count. Write k for the remaining count. Thus
\[
                    k\ge \tfrac12 M D^{-2/9} L^{12}.
\]
These k paths will be called the original ears, with each site on them belonging to just one of them. Set \(Q=\lfloor D/L^6\rfloor\), so eventually \(Q\ge 2V\).

On each original ear keep as its middle the interval of sites at least Q steps from either end. Write A for all middle sites, so \(|A|\ge k(D-2Q)\). Put C and every remaining site of the original ears into \(H_0\), of size \(O(M+kQ)\). In particular a path in \(G-H_0\) missing A also misses every original ear entirely. We make two further cuts.

### The first cut, leaving a bare return core

In \(G-H_0\), consider vertex-disjoint paths with distinct ends in A, no internal A site, and at least one nonbare edge each. For each such path record the one or two original ears carrying its ends. A family of t such paths contains at least \(t/(5D)\) with these records disjoint, by the \(2D\) sites per original ear. Convert each retained path to an ear of C. If the ends are on two different original ears, append either exterior side of each to its end. If both ends are on one, use its two exterior sides. Each added side has at least Q steps, and the interior of the new path before extension misses **every** original ear. Thus all these extensions are private and each contains a nonbare slot. The first adjustable count implies
\[
                      t=O(DM Q^{-2/9} L^{14/3}).                 \tag{3}
\]

Subdivide nonbare edges once, marking their subdivision sites. Apply [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3) on paths with ends in A and visiting a mark. A vertex transversal of size at most twice the packing number exists. Replace each deleted subdivision site by one old end. Add the resulting sites and both missing marker ends to \(H_0\) to obtain \(H_1\). On \(A_1=A-H_1\) take the return core \(R_1\) in \(G-H_1\). It is bare. Indeed an edge on any terminal path belongs to a subpath between consecutive terminal visits, and such a path could have no nonbare edge. The return core is induced and includes isolated terminal sites.

### The second cut, removing all bounded patches at once

Fix K. Consider every bare all-pairs patch of at most K sites in \(R_1\). Take a maximal family of disjoint patches with two starts in each patch and disjoint links from all these starts to distinct sites of \(A_1\). Trivial links are allowed. Write t for the number of patches. The starts are part of the choice. The linking paths are in \(R_1\) and may initially meet other patches.

First we estimate t. Stop each link at its first \(A_1\) hit and then in reverse at its first hit of its own patch. The new ends in that patch are distinct, since the old linking paths were disjoint. Make a conflict whenever a link for one record meets another chosen patch. Every subfamily has at most K times its size in conflicts because the links are disjoint. Keep a fraction at least \(1/(2K+1)\) with no conflicts. On each kept record the union of the patch and its two links is now a private support.

All contacts of this support with any original ear are in \(A_1\), since it misses \(H_1\). At most \(K+2\) such sites are possible, because links were trimmed at first \(A_1\) hits. Thin once more to keep supports touching disjoint sets of original ears. This costs at most a factor \(1+2D(K+2)\), since an original ear has at most \(2D\) sites.

Here is the full extension to an actual adjustable ear of C. Extra middle sites on the patch itself must be considered in choosing the ends.

* If at least two patch sites belong to original ears, use two such sites. On one common original ear choose the first and last patch contacts and their exterior portions. If using different ears, choose the first patch contact on each from one chosen tip of that ear. In either case discard the two old links. The exterior portions avoid the patch except at their ends.
* If there is exactly one such site on the patch, use it and one of the two links entering elsewhere. A link entering at a different patch site has its other end outside the patch, since it was trimmed at first patch hit. Its interior misses all original ears. If these two chosen middle contacts are on one ear use its two exterior portions. Otherwise take an exterior portion on each. They cannot meet any other patch site.
* With no patch contact use both links and the original extension rule of the first cut.

In every case the two entries are distinct, and the two approaches from C are disjoint, missing the entire patch until their final sites. Across the retained records no used original ear meets the support of any other one. The through prices on the patch have the form \(p_0+T\) with \(0\in T\subseteq [0,K]\) and \(\gcd T\in\{1,2\}\), by definition. Fixing the approaches gives the menu in (2) with minimum at least Q. Therefore
\[
              t=O_K(D M Q^{-2/9} L^{20/3})
                 =O_K(kD/L^4).                                \tag{4}
\]
The same upper bound covers (3).

Now let \(X\) be the original \(2t\) starts **before** either thinning. A further patch W disjoint from the originally selected patches satisfies
\[
                     \lambda(X\cup W)\le |X|+1 ,
\]
where \(\lambda\) is the maximum number of disjoint links to \(A_1\) in \(R_1\). Otherwise augment the old flow twice while keeping all its used source arcs saturated. The two new starts are in W, contrary to maximality. The two-start cut proved below gives a single set of \(O(t)\) sites reducing the residual linkage of every such W to at most one. Add that set and all sites of the originally selected patches to \(H_1\), obtaining H. The induced return core R in \(G-H\) on \(A-H\) contains no such patch at all. Indeed it is contained in \(R_1\) after the cuts, and any two of its distinct sites link disjointly to the surviving terminals. A patch in R would have been one of the tested W's.

We have
\[
        |H|=O_K(M+kQ+kD/L^4)=O_K(kD/L^4).
\]
Every nonterminal in R has degree at least two. Every terminal in its original middle with both immediate middle neighbors still present also has degree at least two. Thus at most \(2k+2|H|\) sites require exception. Since \(r=|V(R)|\ge |A|-|H|\), one has \(r=\Omega(kD)\), \(hL^2=o(r)\) for \(h=|H|\), and the low sites number \(o(r)\).

If the contrary families existed along a sequence, choose K tending to infinity sufficiently slowly that both little-oh estimates still hold. More explicitly, for the j-th example take \(K=j\) and pass sufficiently far along that sequence for these two ratios to be at most \(1/j\) and \(r\ge kD/2\). This contradicts [the bare return-core patch theorem](bare_return_patch.md). Hence the claimed dyadic-scale estimate holds for all sufficiently large M. Summing over dyadic scales starting at the floor of R proves (1).

## The two-start cut

Use an arbitrary finite graph F, a target set A and d disjointly linkable starts X, allowing trivial links. There is one set S with \(|S|\le 3d\) such that every W with
\[
             \lambda_F(X\cup W)\le d+1
               \quad\text{satisfies}\quad
             \lambda_{F-S}(W-S)\le 1 .
\]
This is the order-one form of the [degree-free cut proof](three_start_cut.md#normalization). We give the details to keep track of the residual rank.

For \(U\subseteq V(F)-A\), put
\[
                   f(U)=|N_F[U]\cup X|-|U|.
\]
It is submodular with minimum d by Menger. Take the union \(U_0\) of all minimizers, also a minimizer. Set \(J=F-U_0,\ Y=\partial_F U_0\cup(X-U_0)\), where \(\partial\) denotes the outside vertex boundary. Then \(|Y|=d\). On subsets \(U\subseteq V(J)-A\) one has
\[
              g(U)=|\partial_J U-Y|-|U\cap Y|
                            = f(U_0\cup U)-d .
\]
Thus \(g\) is submodular, zero at the empty set and at least one on every nonempty set. Minimizing for \(X\cup W\) in place of X and enlarging that side by \(U_0\) gives
\[
              g(U)+|W-(U_0\cup Y\cup N_J[U])|\le1
\]
for some U. Enlargement cannot increase f by submodularity and cannot increase the count of uncovered W sites.

Take all inclusion-maximal sets \(B_i\) of cost \(g=1\) meeting Y. They are disjoint by submodularity, each costing \(1+|B_i\cap Y|\) boundary vertices outside Y. Take S to be Y and these boundaries. Its size is at most \(3d\), and \(U_0\) and all \(B_i\) cannot access surviving targets after deletion. If U meets Y, then it lies in some \(B_i\), so all W sites have lost access or been deleted. If U avoids Y and is nonempty, its outside boundary off Y has just one site, necessary for every surviving route from the indicated closed neighborhood, and no W site is uncovered. If U is empty, only the at most one uncovered W site can contribute. This proves the cut.

## Scale consequence

Take the three alternatives in [the three-scale crossing bound](three_scale_cut.md#packing-conclusion), with scales \(a_i=\lceil 2^{\lambda^{e_i}}\rceil\) for \(8<e_1<e_2<e_3\) fixed. On the successful scale there are \(\Omega(M/(W L a_{i-1}))\) disjoint ears of span at least \(a_i\), where \(a_0=1\) and \(W=\lceil 2^{\lambda^8}\rceil\). Put \(P_i=W L a_{i-1}\). Equation (1) discards only \(o(M/P_i)\) ears of length at least \(P_i^{10}\), since \(P_i\) dominates every fixed power of L. Thus there is a simultaneous bank of disjoint crossings of that span, of size \(M/a_i^{o(1)}\), with every logical length \(a_i^{o(1)}\). Their orders and the arithmetic of the shorter bare paths are separate issues.

No step assumes the folded apex prices on a path passing through that apex are available after deleting it. The sole limiting argument here is the indicated prior bare patch result used at the end of the two cuts.

## Independent finite checks

Run `python -B check_all_long_ears.py`. The [control](check_all_long_ears.py) checks the residual two-start estimate by direct separator enumeration on all graphs through four vertices and larger random examples. It also exercises the common-bin trimming, mixed intervals and patch contacts. Its [receipt](check_all_long_ears.txt) records the separate finite counts. These checks do not verify the limiting or asymptotic inputs.
