# A structural reduction of all two-contact shores at the actual one-defect minimum

This is a finite result. Use the [terminal minimum](terminal_comparison.md#exact-reduction) \(H\), of order \(N<\infty\), chosen by order, edge count and preference for a bivalent site. As a further tie-break **minimize the sum of the squares of the degrees**. This last choice is used only in the moving-link argument. For the complete reduction to ordinary links, including cubic ends, see [the full family reduction](shore_links.md). The result has no dependence on an evaluated constant in [embedded loss](embedded_loss.md#a-finite-localization-of-the-missing-case), or on the comparison orders in [Vivian 279](https://github.com/EvanDashRust/Conjecture-Killers/blob/1d094fa3a0d3be1394c7c8c68072f376a206425c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-279.md).

Use the shores from embedded loss with any marked set of at least three sites containing the possible bivalent. The interior of each shore is unmarked, its two outside neighbors are distinct nonadjacent poles, and each pole has exactly two incidences to that interior. The interiors are disjoint, no pole is in another interior, and their graph of edges between poles is a forest. A site of degree at least four in H is called high.

**Conclusions.**

* Every forest component is a path or a subdivision of a star. There is **at most one pole of physical degree at least five in a component**, including its leaves. Every intermediate pole of degree four has just the two adjacent shores and no other edges.
* If a component has a pole of degree at least five, **all its other poles have degree exactly four**. In particular the physical ends of all its arms are two-sided high sites. A cubic end would permit a same-order exact change decreasing the tie-break. This also covers a single shore with one pole of degree at least five.
* Enlarge the viewpoint to **all** bodies between high poles with two actual contacts at each pole, including nonminimal bodies. Their maximal members have a star forest on their poles with no subdivision necessary. Two crossing members decompose into **three nonempty two-terminal pieces in series** with two degree-four joints. A precise formulation follows below. If a body has an end of degree at least five, its entire terminal block chain has **zero connecting edges** between consecutive nonbridge blocks. It admits arbitrary order and reversals of those blocks with exact cycle lengths in the real exterior.
* At any \(x\) of degree at least five there is a canonical description with one central block containing the old defect. Every two-contact arm at x extends all the way to that block through an unbranched chain of two-terminal pieces sharing degree-four sites. In particular two such arms cannot lead to one further common joint off the central block. See [the central block](shore_centre.md).

[Simultaneous contraction](shore_contraction.md) permits a choice of zero or one at any subfamily of the maximal bodies, with an exact description of the cycles and the prices forced by N.

These are structural restrictions. They do not exclude a single center of high degree carrying several arms.

## The ambient minimum and two boundary sites

We use 2-connectivity, independence of the high sites, and cubic neighbors of the defect q from the terminal minimum. If there is no q, H is cubic and 3-connected by [serial reassembly](serial_reassembly.md#the-branch-without-a-bivalent-vertex), so none of the indicated shores occurs. Assume q exists.

Let S be a nonempty set omitting q with two outside neighbors x,y and at least one more vertex outside. Suppose q is not in S, so all stars of S have degree at least three. Each outside neighbor has **at most two** contacts into S. If one had at least three, keep S with both neighbors using only the S edges and the attachment edges. The other neighbor either already has degree at least two or is a leaf whose deletion leaves just one possible bivalent in S. This graph has order below N. This argument works also when one boundary site is q. If both outside neighbors have degree at least five, deletion of S leaves both of degree at least three, with only q possibly deficient. This is impossible. More generally one cannot delete S when all remaining degrees other than q are at least three.

A shore pole cannot be q. Its two contacts would exhaust q, and the other pole would disconnect the shore with q from the rest. Likewise every pole has at least one neighbor left outside the interior. These statements use the third outside site.

## At most one site of degree five or more

Take two closest such poles in one component of the shore forest. All intermediate poles on their unique route have physical degree four. Each uses two incidences in each of the two consecutive shores and has no further neighbor. Delete the open bodies of the route and all those intermediate poles. The two ends lose two incidences each and stay at least cubic. Every other remaining star is unchanged, including at q. The resulting physical subgraph is strictly smaller, a contradiction.

In particular any branching pole already has degree at least six, and a pole with two incident shores and any extra physical edge has degree at least five. This proves the first assertion.

## Moving a unit from the far end

The following argument uses the full exterior. Suppose two graphs A and R meet only at x, with x bivalent in A and of degree at least three in R. In A there is another bivalent y, with all other sites apart from x of degree at least three. The host consists of A, R and a single additional edge \(yu\) with \(u\in R-\{x\}\). In H, \(d_H(x)\ge5\) and \(d_H(y)=3\). The defect q is in R away from x.

If u were high, keep R alone. Both x and u have degree at least three there, and only q can be bivalent. Thus \(d_H(u)\le3\).

Take disjoint copies of A and R, **identify y with u**, and join the two copies of x by one edge. This graph is simple, has precisely the old order and size, and is dyadic-free. In fact in both graphs a cycle within one piece is unchanged. In a crossing cycle the unique joining edge is used once, and a change of side must occur at the shared site. Thus every crossing cycle, in either direction of the comparison, consists of one simple x,y path of A, a simple x,u path of R and exactly one extra edge. The interiors are disjoint by construction, and the calculation includes cycles visiting any other sites of the exterior. No external paths are replaced by walks.

The x-site in A becomes cubic, the x-site in R now has degree \(d_H(x)-1\), and the merger has degree \(d_H(u)+1\). If \(u=q\), the new graph has no bivalent but has a high site. Deleting an incident edge there gives a graph of the same order and smaller size in the one-defect class. Otherwise u is cubic, the old q stays bivalent, and the change in the sum of squared degrees is
\[
       (d_H(x)-1)^2+4^2-d_H(x)^2-3^2
                         =8-2d_H(x)<0 .
\]
In particular **neither possibility is allowed** in the chosen minimum.

If a forest component has a pole x of degree at least five and some cubic pole y, the latter is a leaf. Take the route between them. Their intermediate poles are degree four as above. They have no exterior incidence. Let A be the union of that route of closed shores, so x and y are bivalent in A and its other sites have full degree. At y the unused incidence goes to a site u of the exterior different from x. If it went to x, the resulting A plus the edge xy would have minimum degree at least three, omitting q, a smaller physical subgraph. The preceding move applies to this A, even when it consists of many shores. This proves the second assertion.

## Bodies between two high poles

Consider all nonempty open sets U avoiding q with exactly two outside neighbors, both high, each having exactly two contacts in U. Call the resulting family \(\mathcal B\). In particular all the shores in a component containing a pole of degree at least five belong to this family. Each body excludes both neighbors of q from its interior since q is not a boundary site. Thus all the comparisons below have at least three outside sites. Each U is connected. Otherwise every component sees both poles by 2-connectivity, giving two components with one incidence to each pole apiece. Deleting one component leaves both poles at least cubic and only q deficient.

For two intersecting bodies, the intersection and union both have exactly two outside neighbors. Indeed their outside-neighborhood sizes are submodular, since the closed neighborhood is a union of singleton neighborhoods and subtracting the set size is modular. Both sizes are at least two by 2-connectivity and the common exterior. Every boundary site of either set belongs to one of the original boundaries, and is high.

Both new sets are in \(\mathcal B\). For the union, an outside pole already has two contacts into one of the original sets, and at most two by the degree test. For the intersection take a boundary pole p, say of the first set A. If p is in the second B, every neighbor of p is in B by independence of high sites. Thus both contacts with A are in the intersection. If p is outside B, its neighbor in the intersection makes it a boundary pole of B too. The union bound shows that the two pairs of contacts agree.

**Exact crossing.** Suppose neither A nor B contains the other. The connectedness of A requires a boundary pole of B lying in A. The reflected fact holds for B. As the union still needs two distinct outside poles, all four poles are distinct. Name them so that
\[
  \partial A=\{x,b\},\quad \partial B=\{a,y\},
  \qquad a\in A\setminus B,\quad b\in B\setminus A .
\]
Then \(\partial(A\cap B)=\{a,b\}\) and \(\partial(A\cup B)=\{x,y\}\). The three open sets
\[
    A\setminus(B\cup\{a\}),\qquad A\cap B,\qquad
    B\setminus(A\cup\{b\})
\]
are bodies with ordered pole pairs \((x,a),(a,b),(b,y)\) respectively. Indeed x has its two contacts in the first set since it is not a boundary site of B and cannot meet a. That set can have no other outside neighbor besides x and a. An edge into B would have its end outside B at a boundary site of B, and b has all its neighbors in B by independence of high sites. Site a has two neighbors in the intersection, and all its other neighbors lie in the first set since a is high in A. At least two remain, and at most two are allowed. This proves the claim there, including \(d_H(a)=4\). The other end is identical. The three closed pieces meet just at their indicated successive joints.

Thus the inclusion-maximal bodies are disjoint. No pole of one is interior to another, since a high site inside a body has all its neighbors there. The multigraph of maximal bodies on their poles is a forest. A circuit, including two parallel bodies, gives an actual subgraph of minimum degree three omitting q. Each pole on it receives four distinct incidences. Moreover a shared pole of degree four is impossible. Two bodies using such a pole would exhaust its incidences and their union with that pole would be a larger body between the two other poles. The opposite poles are distinct by the circuit test. Since a body cannot have two ends of degree at least five, the maximal-body graph is a **disjoint union of stars and isolated edges**.

If two distinct bodies have different poles of degree at least five, one in each, they cannot cross. The two internal joints in a crossing are of degree four, so the two high-degree origins would both lie on the boundary of the union, already excluded. Thus double-contact branches at distinct such origins are nested or disjoint.

## Zero joins at a high origin

Let U in \(\mathcal B\) have poles x,y, with \(d_H(x)\ge5\). Let A denote the closed piece on U and the poles, keeping the attachment edges. Its two terminals are bivalent and its other degrees are full. Its blocks form a chain from x to y, since an off-chain branch would disconnect H at its attachment. The ends of the chain are nonbridge blocks because the end degrees are two. Each nonbridge block has degree two at each of its two ports. Otherwise the block, which omits q, would be a smaller one-defect graph. A bridge cannot be followed immediately by another, since the intermediate site would be bivalent in U.

If any bridge occurs, take the part of the chain from x up to its first such bridge. Its terminal there has two block incidences and one bridge incidence, hence is cubic in H. Apply the moving-unit argument to this prefix with that bridge as the additional edge. The remaining graph on the other side includes the real exterior at x, so its degree at x is at least three. This is impossible.

Consequently consecutive blocks meet by identification throughout. Arbitrary permutations and reflections of the blocks of this chain can be made using disjoint copies and these same zero joins. Identify the two outer ports with x,y in the real exterior. No duplicate edge occurs. The pieces meet only at consecutive distinct joints, and x,y have no exterior edge between them. The order, size and degree multiset are unchanged. Internal cycles are confined to one block. A crossing cycle uses exactly one path through each block, in sequence, and one exterior x,y path. All those choices have disjoint interiors and can also be made in the original order. Thus the whole cycle-length set is preserved.

This last reassembly, and the movement at a cubic end, are exact operations. Simply suppressing the other bodies to ordinary edges has no such justification. A single center with all arms meeting the exterior at degree-four sites still has zero joins on both ends. There is no unit available in that geometry to move by the comparison above.
