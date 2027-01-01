# Expansion away from long mergers, deep edges and triangles

1 January 2027 UTC. A local form of the [unique-child method](radial_count.md) at arbitrary degrees. This removes the radius and the **entire excess-degree term**. It is valid at an arbitrary cut, with no geodesics recomputed there.

## 1. Statement

Let n be the least order of a minimum-degree-three counterexample, allowing infinity. Let G be connected, finite, simple, without any cycle of length \(2^j,\ j\ge2\), of order at most n. Root it at any o. Use [Pass 791](https://github.com/EvanDashRust/Conjecture-Killers/blob/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-791.md) for the definitions. A long merger has multiple inward neighbors and its closest strict dominator is at least five layers earlier. An edge is deep if horizontal with mandatory LCA height greater than two.

Take any nonempty S of vertices of G-degree at least three, writing \(B=\partial_G S\) for its distinct outside neighbors. Suppose that \(S\cup B\) contains no long merger, deep edge or triangle. Then
\[
                          \boxed{|S|\le568|B|.}                    \tag{1}
\]
No treewidth or finite-state input is used in (1). The only order comparison is on a smaller projection of some short mergers in §4. Section 6 applies the [boundary certificate](../../astra63/boundary_certificate.md) to give a computable bound in terms of a **vertex cover** of those three kinds of events inside any region.

## 2. The actual forest

Keep K consisting of \(S\cup B\) and, for each site of B, the first two inward predecessors only while unique. Stop at the first nonunique choice or at o. In K take the actual parent edge of every site having a unique inward neighbor in G that belongs to K. Thus a site with several inward neighbors in G is a root even if just one such neighbor survives. Put
\[
 q(v)=\#\{\text{children in this forest}\},\qquad
 D=\sum_{v\in K}(q(v)-1)_+ .
\]
With r roots, the number having q zero is \(r+D\). Every site added outside \(S\cup B\) has a forest child by construction.

Recall [the geodesic facts](https://github.com/EvanDashRust/Conjecture-Killers/blob/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-784.md). At a nonunique inward site the closest strict dominator lies at least two layers earlier. Two internally vertex-disjoint geodesic arms to it exist by directed Menger, since no intermediate site is mandatory. Their union is a simple cycle. So jumps two and four are impossible. At jump three the directed interval consists of paths \(a,u,w,j\) out of the closest dominator a. Both u and w have unique inward neighbors, and the arms corresponding to different w use different u. Indeed all inward predecessors within the interval stay in it by extending a geodesic to j. Two choices under w give a square through a, and two w sites under the same u give one through j. At a horizontal edge of height two, both ends have unique parents themselves unique-inward with common parent a, by the impossibility of jump two. Height one would give a triangle.

For each a in K let \(U_a\) be its forest children. Its grandchildren \(W_a\) have branch labels given by their parents u. Put \(b=q(a),\ w=|W_a|,\ D_a=\sum_{u\in U_a}(q(u)-1)_+\), so \(w\le b+D_a\). Use these local incidences only.

* Keep the height-two horizontal edges L on \(W_a\cap(S\cup B)\). Each joins different branches.
* For a jump-three merger j in \(S\cup B\) rooted at a, keep all its inward neighbors in \(S\cup B\) if at least two are present, otherwise omit the group. Each retained group has all these neighbors in \(W_a\), in different branches. Let \(m_2(a),m_3(a)\) count groups of retained size two and at least three, respectively.

Indeed each relevant w in B has both required predecessors included. A w in S has its parent in \(S\cup B\), with the grandparent present by full adjacency or the extra extension. Even a possibly high-degree merger j in B has been tested at its **actual** retained W sites.

Let \(f_a\) count W sites with at least two local incidences, counting each incident L edge or group membership once. We prove
\[
           f_a\le m_2(a)+\frac23(b-1)_++\frac{26}{81}D_a.       \tag{2}
\]

## 3. The local restrictions

Use the actual graph on W and the group sites with the indicated incidences. Paths in it are simple. Only for closing them do we add branch labels and a.

* Ends in W of a two-edge path have different branch labels by square exclusion. Ends in W of a four-edge path have the **same** label since the return through two different labels and a costs four.
* Two L edges at distinct W sites of one branch have their other ends in the same branch. The other ends cannot coincide by square exclusion. Were their branches different, use the length-four return through a between the other ends and the two-step connection through the common parent on the first side, giving eight.
* Two groups cannot share two W sites by a square. If they meet at one W, the four-step rule between their remaining W sites forces both groups to have size two and the same other branch. Two groups with disjoint W sets cannot both use the same two branches. That gives two disjoint four-step paths between the corresponding parents, meeting just at the ends.
* At most one W of any group has an L neighbor. Otherwise choose an L edge at each of two such W sites. Neither can join the two sites by triangle exclusion. Their opposite ends are distinct by square exclusion through the group. The four-step path through the group forces those opposite ends to have one branch label, contradicting the second rule applied in reverse.

The binary groups, drawn temporarily as edges on W, therefore form disjoint stars. For each branch pair all such edges intersect one another, hence form a star by bipartiteness. Edges of different branch pairs cannot meet. In a star of size at least two, at most one leaf has any L incidence. Otherwise two leaves have different L neighbors in a common branch by the second rule, since the leaves belong to one branch. Their L edges, the four-step passage through two group sites and the center, and the two edges through the common parent form an octagon. Thus a star of size k accounts for at most k saturated W sites, including at \(k=1\) by the last rule. Charge those sites to \(m_2(a)\).

Call a W site heavy here if it has at least two L neighbors. Let F count such sites. Its L neighbors have distinct branch labels. No other W in its own branch has **any** L incidence by the second rule. A heavy site has at most one heavy neighbor in L. Otherwise extend the two-edge path through it by one L edge at each end. The result is a simple four-edge path by triangle and square exclusion. The tips would have a common branch by the first rule, contradicting the second since the two heavy neighbors have distinct branches.

Choose one neighbor of L-degree one per heavy site. Their branches are different from all heavy branches and from one another by the second rule. So \(2F\le b\). None of the chosen neighbors belongs to a group of size at least three. Indeed go from another L neighbor through the heavy site and the chosen neighbor to that group and out to either of two other W sites. The latter two have no L incidence by the last rule. Both four-edge paths would have to return to the same branch as the starting site, impossible.

Let P count groups of size at least three with a site of L-degree **exactly one**. Such groups are disjoint on W. Each misses all the heavy sites by the last rule, and all their chosen neighbors by the preceding argument. Every saturated W not paid by a binary group is heavy or is the unique L-active site of a group counted by P. Thus
\[
                   f_a\le m_2(a)+F+P,\qquad 2F+3P\le w.         \tag{3}
\]

## 4. The projection and the strict coefficient

For \(P>0\) project just the P group vertices and b branch sites u, using each incidence as the two-step physical path through its W. The projected graph is simple. Every middle site is private by §3 and endpoints are at different levels from the middles. A dyadic cycle would lift to a simple dyadic of twice its length. The projection omits a and thus has order strictly below n. It is 2-degenerate by ordinary minimality, giving
\[
                          3P\le 2(b+P)-3,\qquad P\le2b-3 .
\]
The upper bound on P holds at \(P=0,b\ge2\) too.

For \(b\le2\) both F and P vanish. At \(b=3,4\) there is at most one group of size at least three by the group-intersection rule. At \(b=3,F=1\) the heavy site has neighbors in the other two branches. At \(b=4,F=2\) the two chosen neighbors use both other branches. In either case there are no L edges except those meeting heavy sites. Indeed any further such edge at a different W of a neighbor branch must go back to the same heavy branch by the second rule. Hence it goes to the same heavy site, forbidden by a square. Since the L-degree-one neighbors of heavy sites cannot occur in large groups, \(P=0\) in these two cases. Therefore \(F+P\le1\) at three branches and \(F+P\le2\) at four.

For \(b\ge5\), (3) and the projection give
\[
            F+P\le\min\{(b+\lfloor b/2\rfloor+D_a)/3,\
                                      \lfloor b/2\rfloor+2b-3\}.
\]
Use weights \(26/27,1/27\) on the two expressions. The constant part is at most \(2(b-1)/3\). For b equal to five it is \(209/81\le8/3\). For \(b\ge6\) it is at most \(b/2+(2b-3)/27\le2(b-1)/3\). The \(D_a\) coefficient is \(26/81\). This proves (2).

## 5. Summing on the forest

Every counted j is a root of the forest. A multiple-inward site in S with only two inward edges cannot have \(q=0\). It cannot have a horizontal edge of height at most two, and no short merger can use it as predecessor. Since all its neighbors are present and there is no long target there, its remaining incidence must go to a unique child. A multiple-inward site of higher inward degree in S is counted by \(m_3(a)\).

Every unique-inward site in S with q zero must belong to the \(f_a\) counts, with one possible kind of loss. If it has an outgoing edge to a short merger j that retained only this one predecessor, it might lose that incidence. Let t count such omitted j. Each lies in B, is a root and has only one predecessor in S. All horizontal edges at sites in S are retained in L since both ends and any height-one third vertex would lie in \(S\cup B\). The original root o if in S has \(q\ge3\).

Consequently the extra t losses each have a corresponding root on the left of
\[
 \sum_a(m_2(a)+m_3(a))+t+D
 \ \le\ r+D\ \le\
          |B|+\sum_a(f_a+m_3(a))+t .
\]
Only sites of B can contribute unaccounted leaves outside S. All child sets are disjoint, so \(\sum D_a\le D\). Substitute (2) to get \(D/81\le |B|\).

The sum of w over branching a is at most \(3D\), since \(\sum_{b\ge2} b\le 2D\). The retained groups together number at most that same sum of w by the stars and disjointness in §3. Every unique-inward site of S with exactly one ordinary child also needs at least one local incidence or a loss at an omitted j. Thus all unique-inward sites of S with \(q\le1\) lie in W sets of branching sites, except for at most t sites. The remaining vertices of S are mergers or branching sites. We obtain
\[
                       |S|\le 3D+t+3D+D\le568|B|.
\]
This includes the case of multiple incidences supported by a single vertex of B.

## 6. A transversal version at the true minimum

Let G be an order-then-edge minimum at n. For any nonempty region Y in G take the actual graph \(J=G[Y\cup\partial_G Y]\). Let Z consist of \(\partial_G Y\), all long merger sites in Y, and any vertex cover of the deep edges and triangles **contained entirely in Y**. The data are computed at one arbitrary root of G. For nonempty S with \(S\cup\partial_J S\) off Z, all its G neighbors lie in J, and its closed neighborhood satisfies the hypotheses of §1. Thus (1) gives [expansion away from a boundary](../../astra63/physical_gap_boundary.md) at \(\rho=1/569\). This is a statement on every suitable subset.

Take the integers \(C,k\) returned by the [finite boundary program](../../astra63/boundary_certificate.md) at \((\rho,A)=(1/569,2)\). The program and its termination use the cited written inputs. The numerical constants have not been evaluated. Its edge bound holds on J by ordinary minimality on proper vertex sets and by the edge tie-break on the whole graph. Its power-path families project simply at a fixed multiplier, since a duplicate would give a doubled dyadic and a dyadic in the projection would lift. For a nonempty family the set of endpoint labels has size strictly below n, so that projection is 2-degenerate.

If the one-defect order \(N>k\), the required one-defect tests all pass, including after a single deletion from a proposed witness, because no witness through order k exists. If \(N\le k\), use [the order transfer](../../astra63/terminal_comparison.md#exact-reduction) \(n\le2N-1\le2k-1\) instead. Thus at every region
\[
                 |Y|\le C|Z|+2k\,{\bf1}_{N\le k}.               \tag{4}
\]
In particular if \(n>2k-1\) the last term vanishes. This is a joint bound on **distinct vertices**, even for events at arbitrarily high degrees. One may take any maximal vertex-disjoint packing of the singleton, pair and triple events and use all its vertices as the cover. Thus every weakly separated side of a large minimum contains linearly many disjoint events. Their geodesic arms need not be disjoint.

The conclusion also holds using a fresh root in the connected induced graph J, since (1) applies at every ambient order up to n. One can apply it componentwise with separate roots, using (4) with zero additive cost on every component when \(N>k\). The missing hypothesis for a ceiling by this route is the existence, at one choice of root and region, of
\[
                   |Y|>C\big(|\partial_G Y|+x_Y+\tau_Y\big),
\]
where \(\tau_Y\) hits every internal deep edge and triangle of Y. [Weak separators](expander_audit.md) give only the first cost. The argument does not infer that the other terms are small.

[The controls](check_clean_boundary.py) and [receipt](check_clean_boundary.txt) include local labelled group choices, high-arity rows, numerical coefficient tests and actual arbitrary regions with one-sided missing contacts. They exercise the counting argument, without making a conclusion about untested graphs or verifying the finite boundary program.
