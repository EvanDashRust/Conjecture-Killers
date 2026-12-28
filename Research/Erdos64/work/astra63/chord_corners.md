# Chord endpoints and exterior paths on a longest cubic cycle

**Written finite comparison.** Let \(C\) be any longest cycle of a finite simple 2-connected cubic graph \(G\). Then C has **at least two chords**. The proof below gives a quantitative alternative between Hamiltonian cycles using only rim edges and chords, and actual exterior paths whose lengths are charged at specific neighbors of chord endpoints. It uses no order minimality or limit hypothesis.

Use the following published inputs.

* [Thomassen, *Chords in longest cycles*, Theorem 1](https://doi.org/10.1016/j.jctb.2017.09.008) ([author manuscript](https://backend.orbit.dtu.dk/ws/portalfiles/portal/138545849/1_s2.0_S0095895617300965_main.pdf)) gives the following matching comparison. In a cubic graph with vertex classes A and B of size \(2k\) each, suppose the two induced graphs are perfect matchings \(M_A,M_B\). A cycle containing \(M_A\) and exactly one vertex of every pair in \(M_B\) implies a longer cycle still containing \(M_A\).
* The Fleischner–Stiebitz cycle-plus-triangles coloring theorem, in the form of [Thomassen, *Chords in longest cycles in 3-connected graphs*, Theorem 3 and Corollary 1](https://backend.orbit.dtu.dk/ws/files/433114570/1-s2.0-S0095895626000171-main.pdf), permits three disjoint choices of representatives from disjoint triples of rim vertices. Each choice is independent on the rim. Suppress all other rim vertices before coloring, allowing parallel edges. For a single triple simply take its three individual choices.
* [Cameron and Thomassen, *Cycles containing all the odd-degree vertices*](https://www.sciencedirect.com/science/article/pii/S009589561930125X) give even parity in a graph with an odd-degree vertex, for the number of cycles using a specified edge and containing all odd-degree vertices.

This builds on the construction in Thomassen's 2018 Theorem 3, which gives one chord, and the fixed-edge perspective in [Vivian Pass 319](https://github.com/EvanDashRust/Conjecture-Killers/blob/374dcd2f44106fccddedd97f48f5f2a161e02360/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-319.md). [Li and Liu, Corollary 1.6](https://arxiv.org/pdf/2406.07942) state two chords for 3-connected cubic graphs. [Wu and Zhang, Theorem 1.7 and Corollary 1.8](https://arxiv.org/pdf/2502.10657) study prescribed vertices and edges and give a chord for a longest cycle through a specified edge and vertex in a 2-connected cubic graph. No claim of priority is needed here.

## 1. A forbidden set of disjoint gaps

Call the vertices of C joined to a component \(H\) of \(G-V(C)\) its tips, denoted by \(\partial_C H\). Each rim vertex is either a chord endpoint or a tip of precisely one component, since the graph is cubic. Each exterior component has at least two tips by 2-connectivity. Two tips of the same component cannot be consecutive on C, since an exterior path between them could replace their edge and increase the length.

Choose any nonempty collection of *distinct* components \(H_i\) with tips \(u_i\), one per component. Assume these chosen tips are independent on C. Write \(N_C(R)\) for all rim neighbors of the chosen set \(R=\{u_i\}\). Then **some chosen component has at most one tip in \(N_C(R)\)**.

Indeed, otherwise choose two such tips per component. All \(2k\) tips chosen this way are distinct for \(k=|R|\). Hence they fill \(N_C(R)\) exactly, and the closed three-vertex neighborhoods of the \(u_i\) are disjoint. In each \(H_i\) with its three indicated contact edges take a tree minimal for connecting the three tips, with no other rim vertices. Its three terminal arms meet at one branching vertex \(z_i\) in \(H_i\). This includes the case in which two or all three contact edges have the same off-rim end.

Keep C and these trees only. Replace the k connecting rim paths between successive three-vertex neighborhoods by a matching \(M_A\) on the \(2k\) boundary tips A, suppressing their interiors. Each connecting path has positive length. Suppress the interior of each tree arm as well. The other class B consists of the \(u_i,z_i\), with matching \(u_i z_i\). The resulting graph is cubic with both classes inducing precisely their matchings. The old rim contains every edge of \(M_A\) and just the \(u_i\) from B. Thomassen's matching comparison gives a longer cycle containing \(M_A\). Expanding it restores all the common rim lengths and can only add length on the tree arms, a contradiction.

In particular the same property holds for every nonempty subfamily of any independent tip selection. Iteratively one can delete a tip whose component has at most one tip next to a remaining selection. This argument does not require the simultaneous exchange of all chosen gaps to be a single cycle. There is no upper bound on the physical prices of the three tree arms.

## 2. The fixed-edge comparison and its exact cost

Let M be the actual chords, \(m=|M|\), and let \(L=C\cup M\) on the rim vertices. Write \(H_0\) for the number of undirected Hamiltonian cycles of L, including C. Select U independently on C, one anchor \(u_H\) from each component H with at least three tips. A tip x has
\[
       \tau(x)=|\{y\in V(M):xy\in E(C)\}|
\]
adjacent chord endpoints. A tip with positive \(\tau\) will be called exposed.

Construct a graph J on the rim by keeping L, adding one edge between the tips of each two-tip component, and for each other H joining its anchor to every other tip of H. This is the contraction of H and its anchor to a single vertex, with no new rim adjacency created since consecutive tips are impossible. There are no repeated edges. Every vertex outside U has degree three in J. An anchor of a d-tip component has degree \(d+1\). There is at least one odd-degree vertex, since U cannot be the entire rim.

Consider **every** cycle P of J containing all odd-degree vertices. Each used two-tip edge can be opened to any simple path through its component. At an anchor there are three possibilities when P visits it.

1. If P uses both rim edges, retain the anchor with no exterior path.
2. If P uses one rim edge and one new edge, open the latter to an exterior path from the anchor to the other tip.
3. If P uses two new edges, bypass the actual anchor, connecting the other two tips by a path through H.

An anchor absent from P is also absent after opening. These choices give a simple physical cycle for every combination of real paths. There is at most one used exterior path per component, and all other component interiors are disjoint from it. Let R be the omitted rim sites in this **physical** cycle. They all lie in U, even when a bypassed anchor had odd degree and was present virtually. Let \(r=|R|\). The nonunit passages e have available physical lengths \(h_e\ge2\). In a two-tip component each length is at least three. Otherwise both tips would lead to a single vertex, with another vertex of the component separated from C by that vertex alone. A one-vertex component has three tips by cubicity.

Each used chord or exterior path has two distinct ends on C. Its end y is counted as paying for an omission if y is a rim neighbor of R. Each omission has two such neighbors. In fact these neighbors are all distinct, since a vertex between two omissions could not have two surviving cycle edges in the cubic graph. At each paying end exactly one rim edge is replaced. Write s for the number paid by **chord ends**, and \(b_e\in\{0,1,2\}\) for the number of ends of exterior passage e which pay for no omission. Thus
\[
     2r=s+\sum_e(2-b_e),\qquad
     |P_{\rm physical}|=|C|-r+\sum_e(h_e-1).
\]
The second identity counts vertices and does not assume that every deleted rim edge touches a missing site. By longestness,
\[
 \boxed{\quad \sum_e\big(2(h_e-2)+b_e\big)\ \le\ s\
                     \le\ \sum_{x\in R}\tau(x).\quad}                 \tag{1}
\]
The \(h_e\) can all be their individual maxima. The left margin in (1) is twice the shortfall of this lifted cycle from C. One used path with an end at its own anchor always has \(b_e\ge1\) because U is independent.

**Zero payment forces a Hamiltonian cycle of L.** If \(s=0\), equality forces every exterior path to have length two and both ends to pay. No two-tip component occurs. Every path therefore bypasses its own anchor. Also \(r\) equals the number of these paths. If positive, the bypassed components and their anchors would violate Section 1, since the two exterior path ends in each are in \(N_C(R)\). Thus there are no such paths and no omissions. In particular the Hamiltonian cycle of L may itself use a nonempty set of chords. The proof never relies on the exterior exchange remaining connected after those chords are ignored.

## 3. A bound involving every component

Suppose \(H_0\) is odd and there is at least one exterior component. Given U, if it has an exposed anchor x, specify either one of its incident rim edges f. Every Hamiltonian cycle of L contains f, because x is not itself a chord end. If there are anchors and none is exposed, specify a rim edge at any one of them. If U is empty but there is a two-tip component, specify a rim edge at one of those tips. In each case the fixed-edge theorem in J gives a cycle through f and all odd-degree vertices outside the family of the \(H_0\) rim Hamiltonian cycles. Its omitted set avoids the specified tip, since f survives opening. It must pay a positive s by Section 2. Thus **every U has at least two exposed anchors**.

For each H with at least three tips let \(q_H\) count its unexposed tips. Choose three of its tips with the least possible number exposed. The three disjoint independent selections provided by the cycle-plus-triangles theorem give
\[
       \boxed{\quad 6\le\sum_{H:\,|\partial_C H|\ge3}(3-q_H)_+
                    \le 4m.\quad}                                    \tag{2}
\]
The upper bound counts the four neighboring positions per chord with multiplicity. In particular this holds when C is the unique Hamiltonian cycle of L.

If \(m\le1\), C is indeed the only Hamiltonian cycle of L. In any other Hamiltonian cycle, used chords and omitted rim edges form a nonempty alternating cycle system on the same endpoints. Such a system requires at least two chords. Hence (2) rules out \(m\le1\). For a spanning C the chord count is \(|C|/2\ge2\) directly by cubicity. This proves the two-chord assertion in all cases. If there are exactly two chords and no physical square, \(H_0=1\) again, since any alternating system would be a square. In this case at least six tips are exposed in the sense of (2).

## 4. Variable prices and dyadics

Still assume odd \(H_0\) and a nonempty exterior. For any pair of distinct tips in the same component take the maximum length of an exterior path between them. Suppose all such maxima are at least \(2+\ell\) with \(\ell\ge1\). Fix f at an anchor of maximum \(\tau\) in U. The non-rim alternative has at least one exterior path. Applying (1) at maximum prices and using that the fixed anchor is retained gives
\[
                \sum_{x\in U}\tau(x)\ge 2\ell+1 .
\]
In fact for each of the three color classes this holds independently. Writing \(T_H\) for the three tips of smallest \(\tau\) in each component with at least three tips gives
\[
           4m\ \ge\ \sum_{H:\,|\partial_C H|\ge3}\sum_{x\in T_H}\tau(x)
                  \ \ge\ 6\ell+3 .                                  \tag{3}
\]
For example, if no off-rim vertex sees two rim vertices, every maximum is at least three. Thus exactly two chords with no physical square force an off-rim vertex seeing two rim vertices.

There is also a constraint from the number of odd components. Let o count anchors absent from P **before** lifting. Only anchors of odd-tip components can be absent then. Let j count used exterior paths which are not bypasses, including those from two-tip components. If p paths are used then \(r=o+p-j\), since precisely the bypasses cause additional omissions when opening. Hence
\[
              j+\sum_e(h_e-2)\le o .                                 \tag{4}
\]
Under the same \(\ell\) hypothesis, any non-rim alternative consumes at least \(\ell\) such missing anchors. Thus there are at least \(\ell\) odd-tip components. Fixing a rim edge at one of their anchors in a separate application of the parity theorem gives at least \(\ell+1\) odd-tip components. This uses the same odd \(H_0\) assumption.

For a single non-rim alternative, let \(M_e\) denote its individual maximum passage lengths and assume that all integers in \([M_e-w_e,M_e]\) are available, allowing \(w_e=0\). Write
\[
           \delta=(s-\sum_e(2(M_e-2)+b_e))/2 .
\]
This nonnegative integer is its exact shortfall at the maximum prices. Independent expansion realizes every length in
\[
              [\,|C|-\delta-\sum w_e,\ |C|-\delta\,].
\]
Thus for any target dyadic \(D\le|C|\), writing \(\Delta=|C|-D\), a dyadic-free graph must satisfy \(\Delta<\delta\) or \(\Delta>\delta+\sum w_e\). For instance, \(s\le2\Delta+1\) and \(\sum w_e\ge\Delta\) force a hit. These are actual path intervals in the selected components only. The argument does not infer intervals from maxima or assert that any non-rim alternative can be forced when the pure Hamiltonian family supplies all required parity.

## Checks

Run the companion [checker](check_chord_corners.py) with Python and assertions. It is a finite control of the definitions, matching obstruction, parity and lifting inequalities on explicit cubic test graphs. The proof itself is uniform in the graph order.
