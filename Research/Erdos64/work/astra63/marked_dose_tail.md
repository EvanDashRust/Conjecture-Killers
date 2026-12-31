# A quantitative upper tail from the finite mark tests

31 December 2026 UTC. We use [finite role reach](finite_role_reach.md) and [finite mark charge](finite_mark_charge.md), the robust-edge construction and the even-length theorem used in those notes. No order comparison. The constants here are qualitative, but the dependence of the exceptional-size estimate on the moving pattern bound matters.

## 1. Statement

Fix \(L\ge4\) and \(0<\nu<1\). Assume the **all-order** exclusions of [finite role reach §1](finite_role_reach.md#1-statement) in a finite simple dyadic-free G on n vertices with d sites below degree three. Thus there is no subgraph with minimum degree two and at most two bivalents. In addition each connected subgraph B of minimum degree two, with its own degrees and order a, satisfies
\[
          \rho\sum_{v\in B}(d_B(v)-L-a^\nu)_+< b(B),\qquad
                  \rho=49/100 .                               \tag{1}
\]
Both conditions are hereditary. We can relax (1) by adding \(F(a)\) on its right for \(F(a)\le C a^\xi\) with fixed \(C\ge0,\ 0\le\xi<1\). In the grouped-label calculation of [the projection](finite_role_reach.md#6-paying-for-controlled-lists), every component has a reached label, so there are at most D components. The extra term \(CD(ps+D)^\xi\) is still defeated by a polynomial in \(D,s\) with exponent depending only on \(\nu,\xi\), adjusting its fixed multiplier for C. Leaf pruning uses the same global upper allowance at the actual order after pruning. The rest of the proof is unchanged.

First remove edges while this preserves the set of low sites, until no such deletion is possible. Call the remaining graph X. In particular every vertex of degree at least four has only **cubic** neighbors in X, since an edge to a different high site or to a low site could be removed. For \(D\ge4\) write
\[
                       q(D)=\sum_{v:d_X(v)>D}d_X(v).
\]

There are constants \(c>0,A<\infty,M_0<\infty\) such that for all integers \(M\ge M_0\), putting \(M'=\lceil\exp(\log^6 M)\rceil\), one has
\[
                  q(M')\le\max\{n/M,\ (1-c)q(M),\ A d\}.      \tag{2}
\]
In particular there are absolute positive constants \(\delta,C_1\), allowing fixed dependence on \(L,\nu,C,\xi\), such that
\[
                  q(D)\le C_1\big(d+n/(\log\log D)^\delta\big)
                        \qquad(D\ge 16).                     \tag{3}
\]
These are degree sums **after** the specified removal, which is sufficient for bounding the order in terms of the original d.

## 2. A finite expanding-graph input

We specify a useful combined consequence of [the robust-link proof](robust_two_step.md#4-the-palette-through-sixteen) and [the variable-menu proof](bounded_star_piece.md#2-joint-adjustment-from-small-menus-without-a-common-difference). Let H be dyadic-free of sufficiently large order m with vertex expansion at least \(1/t\) for \(t=m^{1/1000}\). There is an induced \(J=H-K\), \(|K|\le t^{83}\), of expansion at least \(1/(2t)\), in which there is neither a bare edge between robust sites nor a connected open side of at most \(4t\) vertices with just two distinct robust exterior neighbors, having a through price two or four or a through menu of difference gcd one or two. A site is robust if it remains in the giant after deleting at most two other sites.

Here are the details needed when these four alternatives are mixed. Use \(Q=\lceil t^{13}\rceil\), the first dyadic \(P\ge10^9 Q^2\), and k chains for a fixed k giving a homogeneous set of sixteen for \(8^2\) colors of pairs. If some alternative is always available, reserve \(kP\) supports as in the cited arguments. For a fixed price \(p=1,2,4\) use the [three-access construction](three_port_buffer.md) to offer three signed differences adding to \(2p\). For a varying link use just the two exterior attachments at its robust ends, obtaining independent translates of the given menus of diameter at most \(4t+2\) with prices bounded by Q. The pruning and protected sets have exactly the same bounds as in those arguments. The order comparison in the variable-menu paper was used to obtain the supply of appropriate links, which is assumed in this contrary case.

In the first \(10^4Q\) supports of each list of P one type occurs at least \(2500Q\) times. With a fixed p, disjoint triple selection gives at least \(800Q\) independent changes of \(2p\). Indeed more than \(4(2Q+1)\) records suffice for each choice. Group these in lots of \(8/(2p)\) to get at least \(200Q\) changes of eight. With varying menus, ten disjoint batches of \(50Q\) give all even increments through \(240Q\) by [joint adjustment](bounded_star_piece.md#2-joint-adjustment-from-small-menus-without-a-common-difference). All cases therefore give every multiple of eight through \(128Q\). Extend the chains to baseline lengths from \(P/16-8Q\) to just below \(P/16-5Q\) as in [the protected chains](robust_two_step.md#2-preparing-a-fixed-number-of-chains). The initial cost \(10^4Q(2Q+2)\) lies below this range. Color by the two directed length residues modulo eight including the corresponding chain cost. The alternating cyclic order on a homogeneous sixteen gives a multiple of eight below P with gap at most \(128Q\). Correct on one of the chains. This is a simple physical dyadic by the disjoint-buffer assembly, proving the input.

## 3. A marked graph with the local tests

Take the absolute constant \(C_0\ge1\) of [finite mark charge](finite_mark_charge.md), enlarged if necessary. Let B be a sufficiently large fixed integer to be chosen below, independent of M. We claim the following finite assertion for all sufficiently large M. In a marked dyadic-free graph F of maximum degree at most M, suppose every mark is at a site of degree at most two. Require all the tests of [finite role reach](finite_role_reach.md#1-statement) through order
\[
                                  S=M^{10000},
\]
including the distance-two and distance-six conditions and absence of an unmarked physical two-defect subgraph. Here and below the ambient graph with true exterior edges, if used to obtain the tests, is not used by the expansion step.

Write T and Z for mark and defect counts as in [the finite charge](finite_mark_charge.md#1-the-local-facts), so a defect has degree below three counting one additional incidence at a mark. If \(T(F)\ge |F|/(2M)\), then
\[
                              T(F)\le 2B Z(F).                \tag{4}
\]
Suppose not, taking \(B>C_0\). For an induced subgraph U define
\[
             P(U)=T(U)-B Z(U),\qquad
             f(a)=\frac1{8M}\left(1-\frac1{2+\log a}\right).
\]
Choose H of least order m with \(P(H)>m f(m)\), using F initially. By the first assertion of the finite charge, \(m>S\). Use \(E\) for the defect sites of H, so \(|E|<T(H)/B\).

H has vertex expansion at least \(1/t\) for \(t=m^{1/1000}\). Indeed given w sites with \(w\le m/2\) and h exterior neighbors, suppose \(h\le w/2\). Compare the graph on the w sites with their neighbors, and the graph after deleting the w sites. Only the h neighbors may have new defect costs, at most twice per site. Thus
\[
           2Bh + (w+h) f(w+h)+(m-w)f(m-w)> m f(m).
\]
This gives
\[
       (2B+1)h>w(f(m)-f(3m/4))
                         \ \gtrsim\ w/(M\log^2 m),
\]
which is enough since \(m>M^{10000}\).

Use J,K from §2. Take its maximal connected nonempty sides of size at most half with at most two exterior sites. By [the small-side calculation](pocket_torso.md#2-separate-all-small-sides-at-once), they are disjoint and nonadjacent, of order at most \(4t\), and the other vertices are robust. Call a side intact if no site of it sees K in H. There are at most \(M|K|\) nonintact sides, of total order \(O(Mt^{84})\).

For any proper nonempty set U in H with q exterior neighbors we have
\[
        T(U)-B|E\cap U|>|U| f(m)-Bq .                           \tag{5}
\]
Use minimality after deleting U. The only new defect costs outside U are among its q neighbors. Here \(T(U)\) just counts the marked sites in U.

For an intact maximal side W on w sites, using also W with its two or fewer exterior sites gives
\[
       T(W)-B|E\cap W|
                     \le (w+2) f(w+2)+2B .
\]
Subtract (5). As \(w\le4t\) the difference \(f(m)-f(w+2)\) is bounded below by a fixed multiple of \(1/(M(1+\log(w+2)))\) for large m. Hence every intact side has order \(O_B(M\log(2M))\), less than \(M^2\) eventually. The finite mark charge on W with its contacts then bounds \(T(W)\le C_0(|E\cap W|+2)\). An intact side containing a defect consequently has at most \(3C_0|E\cap W|\) marks.

## 4. The surviving short chains

Call an intact side clean if it contains no E site. Make a simple graph on the robust sites by joining the two contacts of each clean side with two contacts, ignoring multiplicities here. Every simple path in this graph has bounded length, say at most h, where h is the absolute chain bound of [finite mark charge §4](finite_mark_charge.md#4-many-clean-links-sharing-ordered-joints). Otherwise keep just the first \(h+1\) links, choosing one clean side per pair. The entire configuration has order less than S by the \(M^2\) size bound. Each interior is full counting the marks, and §2 excludes prices two and four and the needed small gcd. This contradicts that chain bound.

Call a robust site bad if it belongs to E, sees K in H, or touches a side that is not clean. The number of such sites is \(O(|E|+Mt^{83})\). Each component of the simple graph just formed has a bad site, unless the graph is connected. In fact J is connected, its robust vertices have no direct edges, and any path leaving one such component by a nonclean two-contact side makes that first robust contact bad. The number of robust sites is positive, since otherwise the disjoint nonadjacent sides could not make a connected graph of order greater than \(4t\).

Take a depth-first spanning forest of this simple graph. All root-to-vertex paths have at most h edges. Keep as special its roots, bad sites, and all their ancestors. Thus the number of special sites is \(O_h(1+|E|+Mt^{83})\). Assign each clean side with two contacts to the lower of them in this forest. They are comparable by the depth-first property, even when many such sides were represented by just one edge. Assign each clean one-contact side to its contact.

For each special site x collect, without x,

* the open interiors of all the clean sides assigned to x,
* all the nonspecial child subtrees there in full, each with all assigned interiors.

Every nonspecial vertex belongs to exactly one such collection. All exterior neighbors of that collection in H are among x and its ancestors, at most \(h+1\) sites, by the absence of K neighbors on all nonspecial sites and all clean interiors, and the absence of nonclean sides at nonspecial sites. None of the collected sites is in E.

Each collection has fewer than \(S/2\) sites. To check this, for any subset V of the stated kind, off E with at most \(h+1\) exterior neighbors, of size at most \(S/2\), the finite charge on V with its neighbors gives
\[
                       T(V)\le C_0(h+1).
\]
All vertices of V retain their original H stars in this last test. Together with (5) this precludes \(|V|\ge S/5\). If a collection is too large one can always find such a V: descend into any child subtree of size at least \(S/5\), counting its assigned interiors, until no child reaches that size. If the last whole subtree has size at most \(S/2\) use it. Otherwise omit its top site and take whole child subtrees and individual assigned sides until first reaching \(S/5\). The assigned sides have size at most \(M^2<S/5\), so the result has size at most \(S/2\). If no initial subtree is large enough, do the same directly at x. At each stage exterior neighbors stay within the current site and its ancestors. This proves the claim, and the same finite charge now bounds each full collection by \(C_0(h+1)\) **marks**.

Count the special sites themselves, the marked counts of their collections, the payments on intact defective sides from §3, and the excluded sites in K and nonintact sides. This gives
\[
                          T(H)\le C_2(|E|+Mt^{84}+1)
\]
with \(C_2\) independent of B and M. The assertion \(M^2\) in §3 requires a threshold on M depending on B but does not affect \(C_2\). Choose \(B>4(C_2+C_0)\), then take M sufficiently large. Since \(T(H)>m/(16M)\), the last two terms are negligible. The inequality \(|E|<T(H)/B\) is contradictory, proving (4).

## 5. The degree shells

Return to X in §1. Suppose \(Q=q(M')\) exceeds all three entries on the right in (2). Let Y be the sites of degree greater than \(M'\), and let W be those of degree greater than M but at most \(M'\). We have \(|Y|\le Q/M'\), and the total degree of W is less than \(cQ/(1-c)\). Every neighbor of Y is cubic. The number of sites seeing two or more Y labels is \(O(|Y|)\). Choose one pair at each such site. Two identical pairs give a square; a dyadic projected cycle gives a physical dyadic by doubling. Hence the bound by [the average-degree theorem](hub_links.md#packing-paths-of-a-given-number-of-links).

On \(X-(Y\cup W)\) mark the sites seeing exactly one Y site in X, with that label. They have degree at most two, including those that lost other neighbors. Before further deletions there are at least \(Q-O(|Y|)\) marks and at most
\[
                         d+cQ/(1-c)+O(|Y|)
\]
defects. Use [the finite role lemma](finite_role_reach.md) with \(S=M^{10000}\), including the two marked distance exclusions. Remove its exceptional set, thereby losing \(o(Q)\) marks and creating at most
\[
                  M\exp(O_{L,\nu,C,\xi}(\log^5(2S)))\,|Y|=o(Q)
\]
further defects. This uses the exponent six in the definition of \(M'\). The remaining F meets all local test hypotheses of §3. Its mark count is at least \(Q-o(Q)>|F|/(2M)\) for large M. Taking A sufficiently large and c sufficiently small in (2) gives \(Z(F)<T(F)/(2B)\), contradicting (4).

Finally iterate (2) starting at any fixed sufficiently large threshold \(M_0\). At each step \(\log\log M\) increases by a factor of at most seven and at least five. The term \(n/M\) decreases faster than the geometric factor \(1-c\), so induction gives \(q(M_j)\le A d+C_3 n(1-c)^j\), using the absolute linear edge bound at the first scale. Monotonicity gives (3) with \(\delta=-\log(1-c)/\log7\). The use of (3) below only needs some fixed positive exponent.
