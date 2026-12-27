# A sharp obstruction to the spanning 2-factor step

**Finite structural result and controls.** A finite simple bridgeless graph with minimum degree at least three, independent high vertices and [the incidence bound](linear_pocket.md) either has a spanning 2-factor or has at least four disjoint connected regions with internal minimum degree at least two, in one normalized Tutte barrier. A bad barrier requires total degree excess at least three. At excess exactly three all the regions are cubic three-poles. If every cut separating cycles has size at least c, the sharp excess lower bound becomes \(3+4\lceil(c-3)/2\rceil\) for \(c\ge3\) under these local hypotheses.

Both numbers are sharp, even for simple 3-vertex-connected graphs with no \(C_4,C_8,C_{16}\). A single degree-six vertex suffices, and the same excess can occur with three degree-four vertices. The example also passes the induced low-defect and weak-exterior tests below. A second construction allows any fixed cutoff on the forbidden powers, while preserving concrete path witnesses for bounded comparisons on the poles.

These are countermodels to a deduction from local conditions. All the controls have larger dyadic cycles. None is an unrestricted minimum or a counterexample to Erdős #64.

## Which minimum is connected in which sense?

Write m for the least order of a graph of minimum degree at least three avoiding all dyadic cycles, assuming it exists. Then minimize edges at that order. Vertices of degree above three are independent, by deleting an edge. The minimum is connected and bridgeless. A bridge would give a side of order \(q\le m/2\) with at most one bivalent and all other degrees at least three. If necessary identify the bivalents of two copies, obtaining an unrestricted comparison of order \(2q-1<m\).

The [one-defect minimum](terminal_comparison.md#exact-reduction) is 2-connected. For the unrestricted minimum itself the elementary reduction allows the [equal-lobe case](cut_clock.md#setting-and-conclusion). At a cutvertex v, every component restored with v receives exactly two edges from v by bridgelessness and minimality. There are just two such components since two already suffice. Each restored lobe has order at least the one-defect minimum N and \(m\le 2N-1\) by identification. Both lobes therefore attain N and v has degree four. The barrier argument below needs only bridgelessness.

## Normalize any failed Tutte test

For disjoint S,T put \(s=|S|,\ t=|T|\), write \(x(U)=\sum_{u\in U}(d(u)-3)\), and let \(E=x(V)\). For a component C of \(G-S-T\) put \(i_C=e(C,S),\ j_C=e(C,T)\). Let h count those with odd \(j_C\). [Tutte's 2-factor theorem](https://arxiv.org/pdf/2507.00395#page=3) (Theorem 3 as stated by Hao, Ma, Shan and Yang) uses
\[
 \eta=2s-2t+\sum_{v\in T}d_{G-S}(v)-h
     =2s+t+x(T)-e(S,T)-h .
\]
A failure has \(\eta\le-2\) by parity. Write \(e(U)\) for internal edges. Counting at S and T gives the identity
\[
 3\eta=2(x(T)-x(S))+2e(T)+4e(S)
       +\sum_C\big(j_C+2i_C-3[j_C\ {\rm odd}]\big).               \tag{1}
\]
Each summand in parentheses is nonnegative in a bridgeless graph. In particular a bad barrier has \(x(S)\ge3\), so \(S\ne\varnothing\).

Choose a bad barrier maximizing \(s+t\). At a vertex u in C put \(k=d_C(u)\) and \(j=e(u,T)\). Set \(\epsilon=[j_C\ {\rm odd}]\) and let r count the odd components replacing C on moving u.

* Moving u to S changes \(\eta\) by \(2-j+\epsilon-r\). If \(j\ge3\) this is nonpositive. At \(j=2\) the parity of r is \(\epsilon\), so again \(r\ge\epsilon\).
* Moving u to T changes \(\eta\) by \(k+j-2+\epsilon-r\). This is nonpositive for \(k+j\le1\), and also for \(k+j=2\) since \(r\equiv\epsilon-j+k\bmod2\).

Both changes would increase \(s+t\). Hence every remaining vertex satisfies
\[
                 j\le1,\qquad k+j\ge3,\qquad k\ge2 .             \tag{2}
\]
In particular every remaining neighbor of S is high. In an even component a vertex with \(j=1\) could be moved to S since r would be odd. Thus \(j=0\) everywhere in such a component. A vertex with \(k=3\) could now move to T, again with r odd. This leaves only vertices with \(k\ge4\), impossible by high independence. Every component is odd. Moreover \(\eta=-2\). Take a contact with T in one such component and move its endpoint u in C to S. Here \(j=1\), so the change is \(2-r\). A value \(\eta\le-4\) would contradict maximality. Thus the change is exactly two, and all components replacing C in this move are even. The existence of a component follows also from (3) below. The same zero value of r holds on moving any vertex with \(k+j=3\) to T.

Use the incidence bound with branches S and middles T. Trimming to three contacts at a middle loses at most \(x(T)\) incidences. Thus
\[
 e(S,T)-x(T)-t\le 2s-2,\qquad
                    h\ge 2s+t+x(T)-e(S,T)+2\ge4 .                \tag{3}
\]
Each of the h components has at least three vertices and contains a cycle by (2). At a true order minimum at most one can have at most one bivalent, by the same copy comparison. At least one has order at most \((m-s-t)/4\).

Call a component clean if all its vertices were cubic in G, it has no edges to S and it has exactly three edges to T. Its three internal degree-two vertices are distinct by (2). More generally
\[
 E\ge 3+2x(T)+e(T)+2e(S)+
              \sum_C\left[x(C)+(j_C+2i_C-3)/2\right].           \tag{4}
\]
Every component which is not clean costs at least one in the sum. Indeed a completely cubic component has \(i_C=0\) by (2), then \(j_C\ge3\) by bridgelessness. Consequently there are at least \(h+3-E\ge7-E\) clean components.

If every edge cut with cycles on both sides has size at least \(c\ge3\), then \(i_C+j_C\ge c\) for each component, because its complement contains the other components. The integer \((j_C+2i_C-3)/2\) is at least \(\lceil(c-3)/2\rceil\). In particular a failure requires
\[
          E\ \ge\ x(S)\ \ge\ 3+4\lceil(c-3)/2\rceil .           \tag{5}
\]
Thus if no three-edge cut separates cycles, a spanning 2-factor follows through excess six. The last construction below attains (5) for every c.

At \(E=3\) all high vertices are in S, S and T are independent separately, every component is clean, and \(\eta=-2\). All \(3s+3\) incidences of S go to T and \(h=t-s-1\). In particular \(t\ge s+5\). The smallest possible indexing structure at this excess has one vertex in S, six in T and four clean components. In this case the six T are precisely the neighbors of the high vertex. With 3-edge-connectivity each T vertex must link two different components, since linking the same one twice would make a two-edge cut around their union. Suppressing T after deleting S gives a loopless cubic multigraph on four component labels. We take its simple option.

## The eleven-site skeleton

Start with \(K_4\) on four pole labels. Subdivide each edge once, writing \(T_{ij}\) for the new site. Join all six of those sites to v. Replace each old label i by a disjoint connected three-pole \(K_i\), assigning its three ports bijectively to its three incident seams to T. The resulting graph has degree six at v and is cubic elsewhere.

A spanning 2-factor would choose two edges at v and therefore ten edges from T into the poles. Each pole admits only zero or two by cut parity. Ten exceeds eight. Equivalently \(S=\{v\}\) and T give \(\eta=2-12+12-4=-2\).

We use poles whose cubic caps, obtained by adding a trivalent apex on the ports, are simple 3-vertex-connected. Each substitution preserves 3-vertex-connectivity. Under deletion of two vertices on one side, each remaining component on that side still reaches the intact opposite side, by connectivity of its original graph with the joining vertex restored. With one deletion on each side both sides are connected and at least one joining edge survives. The bare skeleton passes all 55 vertex-pair tests. Removing v leaves a 3-connected cubic graph subdivided on the six connecting edges, by applying the same substitution to \(K_4\).

**Induced comparisons.** Write \(D=G-v\), and \(b(X)=\sum_{x\in X}(3-d_{G[X]}(x))_+\). If v is absent from a nonempty X, its deficit equals the edge boundary, at least three. For \(X=\{v\}\cup Y\) one has
\[
 b(X)=|\partial_D Y|+(3-|Y\cap T|)_+ .
\]
The only two-edge cuts of D isolate individual subdividers. Indeed a partition splitting the underlying cubic vertices must cut at least three of the corresponding edge paths, and otherwise each isolated subdivider costs two. Thus every proper nonempty X has \(b(X)\ge3\) except \(G-T_{ij}\), of deficit two. In particular there is no proper induced minimum-degree-three subgraph. Every edge has a cubic end. For the weak-exterior test of [linear pocket](linear_pocket.md), if w is at most two then its set \(X=U\cup L\) has size at most \(2|U|\) by capacity and deficit at most w. The construction therefore gives \(w\ge3\) even for \(1\le |U|\le (m-2)/2\), writing m here for the control order.

### A necessary comparison at the actual K4 configuration

Suppose the twelve terminal contacts and the seven outside sites of this skeleton occur at the actual unrestricted minimum. For each i write \(P_i(j,k)\) for the internal path lengths between its two ports facing \(T_{ij}\) and \(T_{ik}\). Closing via v excludes every \(D-4\) in these sets, where D denotes any dyadic. Capping one pole by a trivalent vertex is a smaller unrestricted comparison, so at least one port pair has a length \(D-2\). Capping it instead with a triangle and three joining edges forces some pair with a length \(D'-3\), since the other cost four is excluded.

For an edge ij, compare a length in \(P_i(j,k)\) with one in \(P_j(i,l)\), where k and l may coincide. Their sum plus six is the length of an actual cycle through v. In particular the two poles cannot witness \(D-3\) at the same D on these two pairs. Choose a triangle-cap witness at each pole and mark the two incident edges it uses. At least two of the six edges are marked from both ends, since there are eight marks. Each such edge must see different powers at its ends. Thus a common power for the four witnesses would already suffice for a contradiction. The second control below explains why these exponents can separate in a local test.

## Concrete girth-17 control

We specify a 601,331-vertex graph by local group operations. Its four poles have order 150,331 each. All four are identical. At each pole assign its ports in increasing order of the other label. The [checker](check_factor_barrier.py) uses the short words below, without enumerating the host.

In \({\rm PSL}_2(67)\), matrices modulo simultaneous sign, use
\[
      a=\begin{pmatrix}0&1\\66&63\end{pmatrix},\qquad
      b=\begin{pmatrix}0&2\\33&0\end{pmatrix}.
\]
They have orders 17 and two. With A denoting \(a^{-1}\), the word `abAbAAbAAbaaa` is the upper unipotent with upper right entry 40. Its powers give every upper unipotent, and conjugating by b gives every lower one. These generate by elementary row reduction. The order of the group is \(67(67^2-1)/2=150348\), counting a nonzero first column, the 67 determinant-one completions, and the two signs.

In the undirected Cayley graph use right multiplication by \(a,A,b\). The a-edges form disjoint 17-cycles, called rings. All reduced words of length at most nine except the pure ninth powers give 1,532 distinct elements, checked by multiplication. Hence every simple cycle of length at most 18 is one ring. Indeed a mixed cyclic relation of length at most 18 can have any run of nine or more a-steps shortened around its ring, keeping it reduced and mixed. A full run of 17 and a single b cannot close. Splitting the shortened word in two gives two different words in the checked ball with the same endpoint.

Contract the rings, giving a connected 17-regular graph Q. A b-loop is impossible. Two parallel contacts would close via arcs of at most eight on each ring, contradicting the mixed-cycle test. Left group multiplication acts transitively on directed edges of Q, since each directed b-edge is specified by one group element. We record the following elementary connectivity argument.

In any finite connected simple arc-transitive d-regular graph with \(d>2\), minimum edge cuts have size d and isolate one vertex. For the first assertion take a smallest minimum-cut shore. Any overlapping unequal translate would produce two smaller minimum shores by taking the differences, using \(|\partial X|+|\partial Y|\ge|\partial(X\setminus Y)|+|\partial(Y\setminus X)|\). Its translates thus partition the vertices. A nontrivial part with internal edges contradicts arc transitivity. A part with no internal edges has boundary its size times d. This proves the first assertion. For the second, choose a smallest nontrivial minimum shore of size at most half the order. Overlapping unequal translates now have singleton differences by the same argument. Their intersection is a singleton as well by submodularity, since the union is proper. This would give a two-site shore, impossible for \(d>2\). Thus again a nontrivial invariant partition would result.

Delete the identity ring C. Each of the 17 exposed sites \(u_i=a^ib\) lies on a distinct surviving ring. Join \(u_3u_4,u_5u_6,\ldots,u_{15}u_{16}\), leaving \(u_0,u_1,u_2\) as ports. This is the pole. Any path in the graph before adding the seven seams between two exposed sites has length at least \(19-2-h\), where h is their index distance on C. Close it using the two old b-edges and that arc of C. Thus arbitrary such paths have length at least nine, consecutive ones at least 16, and paths between ports at least 15. A cycle using one added seam has length at least 17. With two or more seams it has length at least 20. A port path using a new seam has length at least 19. Thus the full host has girth 17, as every crossing cycle uses a pole and at least four further edges if it uses only one.

For connectivity, \(Q-C\) has minimum cut at least ten. On the side of a cut losing at most eight incidences to C use the bound 18 on a nontrivial shore of Q, or at least 16 remaining edges at a singleton. On removing one further ring the remaining graph is connected, since the side losing at most eight additional incidences retains at least two crossing edges. In the cubic cap a cut of size at most two can split only one ring, and a split uses both edges. All intact rings must be on one side. The apex must be there too, since at most one of its neighbors lies on the split ring. The part of the split ring on the other side has an exterior incidence at every vertex, impossible. Without a split the cut is impossible directly. A simple cubic 3-edge-connected graph is 3-vertex-connected. A cutvertex would need three edges to each side, and a separating pair would have exactly three edges to each of two sides. Moving the member with at least two contacts to one side into that side gives a cut of size at most two.

The same argument classifies three-edge cuts of the cap. If a ring is split there is only one other crossing available, so the intact rings still lie together by the lower bound two after deleting an additional ring. The apex must be on their side as well. The other side is then one vertex of the split ring. If no ring is split, only the apex can be isolated. In the host the only cuts of size three with cycles on both sides therefore isolate whole poles. Indeed two three-edge cuts cannot cross, by the corner count proved below. Thus at excess three the normalized barrier has exactly four components in this example. More than four disjoint cyclic shores from these cuts are impossible.

**Capacity for every choice of incidences.** Use branch set A. The middles' charge is the total of \(f(j)=\min(2,(j-1)_+)\) over outside vertices with j A-neighbors. Taking all outside contacts suffices by monotonicity. Put a equal to the number of A vertices on rings, z the number of rings they meet, \(y=|A\cap T|\), \(x=[v\in A]\). On an active ring with \(\alpha>0\) branches the internal charge is at most \(\alpha-1\). Each charged middle joins two branches in the graph of distance two around the ring, itself one odd cycle. A proper induced subset has at most \(\alpha-1\) edges and a wholly selected ring has no middle.

Each additional charge on a ring requires a contact from an outside branch to an active ring. A middle in T can charge at most its number of neighbors among the ring branches, even if v is a branch. Together these use at most a outgoing incidences of ring branches and at most z incidences of T branches, since a ring sees at most one T. Including v as a possible middle gives
\[
                   F\le a-z+a+z+(1-x)f(y).
\]
This is at most \(2(a+x+y)-2\) if \(x+y\ge1\). Otherwise the second z can be omitted, sufficient for \(z\ge2\). If \(z=1\), no seam returns to that same ring and no T has two neighbors there. Only the internal charge remains.

The checker exhibits physical paths of lengths 28 through 32 between **each** port pair, by explicit words avoiding C and all unused exposed sites. In particular there is a 32-cycle through v, two T sites and the 28-path. The control passes the small forbidden lengths and fails at the very next power.


### The same minimum excess with maximum degree four

More generally partition the three excess units among s high vertices, \(s=1,2,3\), giving high degrees \(6\), \(5,4\), or \(4,4,4\). Start with a 3-connected cubic graph on \(2s+2\) labels, for example \(K_4,K_{3,3}\) or the cube respectively. Subdivide its \(3s+3\) edges to form T, group T according to the listed degrees, and join each group to its own high center. Insert the same girth-17 poles at the old cubic labels. The high set and T are still a bad barrier, since
\[
                 \eta=2s-2(3s+3)+2(3s+3)-(2s+2)=-2 .
\]
There are no short cycles within the disjoint stars. A cycle through one pole must pass through at least four further edges, and one through more poles is longer. The capacity argument adds \(f(y_i)\) over nonselected centers, where \(y_i\) counts selected T in that group. The sum is at most \(2\sum_i y_i-2\) if any T is selected, and the other cases are unchanged.

These graphs are still 3-connected. Before subdividing the connecting edges the all-cubic graph is 3-connected by substitution. Its old sites that survive two deletions remain connected, since deleting a subdivider merely deletes an edge of the cubic graph. Each surviving center has an intact subdivision leading into this connected part, because the connecting edges use different vertices of the expanded poles. A surviving subdivider has an old endpoint or, if both were deleted, its center. For the induced-defect test, after removing the high set the resulting D has the same two-edge cut property. The deficit is now the boundary in D plus the lost contacts to missing centers and the deficits of included centers. If the part in D is a single subdivider, one must either lose its center contact or incur a deficit at that center. If the part is all of D, a missing center costs at least four. Thus the same conclusion holds. If two edges of the original cubic graph in one center group are incident, the 28-path again gives a 32-cycle. Otherwise the three groups in the cube are perfect matchings. Take an edge ij and a different matching. Its edges at i and j use one common center, so 29-paths in the two poles give a 64-cycle. The maximum-degree-four example has \(8(150331)+15=1202663\) vertices.

## A control through any prescribed finite cutoff

The first construction uses identical poles. The following version also tests deductions from small-shore path comparisons, where equal dyadic witnesses could otherwise coincide. Fix any positive integer B and any lower bound on a cutoff. We construct a 3-connected graph of the same skeleton with four equally large poles, no dyadic through a cutoff M at least the prescribed bound, and the following properties.

* For each pole i and each of its three port pairs there is a power \(D_i\) with all four lengths \(D_i,D_i-1,D_i-2,D_i-3\) present. No port pair has length \(D-4\) for a power \(D\le M\).
* Replacing **any nonempty proper subset** of the four poles by arbitrary connected three-port pieces of order at most B forces a physical dyadic through M. The choices of wiring into each replacement may be arbitrary. Duplicating one pole in place of another also forces a physical dyadic.
* The graph satisfies the same all-incidences capacity and induced-defect tests. Each pole contains a dyadic above M.

Thus even the indicated simultaneous bounded replacement tests on the four shores can coexist with the barrier. This is not a test of all smaller-order graph comparisons.

### Sparse pieces and their exact prices

Put \(L=B+20\). Take a power \(D_0\ge128L\), set \(D_i=4^i D_0\) for \(i=0,1,2,3\), and take \(M\ge8D_3\) as large as required. In pole i abbreviate \(D=D_i,\ d=D/2\). Start with a center y and three arms to distinct terminals x, otherwise disjoint. Make each arm as follows.

* Use a last edge zy to the center. From x to z take one private path of length \(d-L-1\).
* The other route goes from x to u along L edges, then from u to w, and then from w to z along L edges. For the middle portion use two internally disjoint paths with base lengths \(d-L-4\) and \(d-L-B-7\). On the first add a triangle detour on each of three well separated edges. On the second do so on B well separated edges. Each detour adds a new vertex adjacent to the two ends of the retained edge. Numbering each path from zero, use edges with ends \(3r+2,3r+3\), starting at \(r=0\).

All named internal sites are private except the specified joins. The exact x-to-y prices are
\[
 W_i=\{d-L\}\ \cup\
     \{d+L-j: j=0,1,2,3\text{ or }6\le j\le B+6\}.
\]
The simple cycles within the sparse pole are triangles, cycles between the two u-to-w alternatives and cycles between the two x-to-z alternatives. The latter two classes have lengths respectively in
\[
 [D-2L-B-11,D-2L-8],\qquad [D-B-8,D-2].
\]
Both intervals lie strictly between \(D/2\) and D. All terminal pairs have the same length set \(P_i=W_i+W_i\), independently of the third arm. In particular \(P_i\subseteq [D-2L,D+2L]\), and it includes \(D-j\) for the indicated j but omits \(D-4\). Indeed only a cross sum with \(d-L\) can reach the displayed near-D offsets.

To count the missing incidences, add a temporary apex adjacent to all three terminals. This capped seed has degree two or three. It is 2-connected, starting with three independent apex-to-y paths and adding ears. Exactly \(32+6B\) vertices are cubic. They induce a forest, consisting of two stars, isolated branch vertices and the separated pairs at the triangle detours. For every nonempty subset Z of the capped seed
\[
                         3|Z|-2e(Z)\ge3 .                       \tag{6}
\]
For proper Z there are at least two internal cut edges. If there are no bivalents in Z, use the forest inequality instead. For the whole seed there are many missing incidences. Equality in (6) requires a singleton or a triangle. Indeed at equality a proper Z with a bivalent has exactly one. Deleting it leaves a forest, so \(e(Z)\le |Z|\) and \(|Z|\le3\).

Let r be the largest number of missing incidences among the four capped seeds. Increase the smaller counts to r by attaching pendant paths at one bivalent, one vertex per additional missing incidence. These vertices may have degree one before completion. A nonempty subset of a tree has deficit at least three in (6), with equality only for a singleton. A subset meeting both old seed and attached tree costs at least \(3+3-2=4\). Thus (6) and its equality classification persist. Each resulting capped piece has order \(r+32+6B\).

### Completion without new short passages

Take a finite simple r-regular arc-transitive graph R of girth greater than M. Here is a direct choice. On the finite ball of words of length at most M on r involutive letters without consecutive repetitions, each letter appends itself with cancellation, fixing a word if the step would leave the ball. This is a permutation of order two. In the group generated by these permutations no nonempty reduced word of length at most M is trivial, by its action on the empty word. The Cayley graph works, with permutations of the alphabet inducing all permutations of the generators.

We need R connected after any combination of at most three vertex and edge deletions. In fact for \(r\ge9\) its vertex connectivity is at least four. Suppose a least vertex separator has size \(c\le3\). Choose a smallest nonempty set X with exterior neighborhood of size c and nonempty outside beyond that neighborhood, with \(|X|\) at most the size of that outside. If X and a translate Y overlap and have a common vertex beyond their closed neighborhoods, then submodularity of the closed-neighborhood size gives \(|N(X\cap Y)|+|N(X\cup Y)|\le2c\) for exterior neighborhoods. Both terms must be at least c. This contradicts minimality unless \(X=Y\). If they have no such common outside, the outside of X lies in the closed neighborhood of Y. Comparing orders gives \(|X\cap Y|\le c\). A vertex of the intersection has all neighbors in the intersection or the two exterior neighborhoods, so degree at most \(3c-1\), impossible. Thus translates partition the vertices. There must be internal as well as crossing edges since \(r>c\), contradicting arc transitivity. After q vertex deletions with \(0\le q\le3\), the remaining vertex connectivity is at least \(4-q\), so its edge connectivity is at least \(4-q\) as well.

For each pole use a separate copy of the same R. Expand one vertex to its capped piece with r missing incidences and each other vertex to a path on \(r-2\) vertices. Each path has r missing incidences to degree three. Use each edge of R as one link between its two expansions, assigning links bijectively to the missing slots. This makes a simple cubic cap. Remove its temporary apex to obtain the desired pole. All four pole orders are equal.

Any simple cycle using a link, and any simple terminal path of a pole using a link, projects on the retained links to a nonempty closed trail in R. Distinct used links are distinct edges of R. Thus more than M links are needed. A pendant path alone cannot change a simple passage in the original seed. The short internal cycles and terminal paths are therefore exactly the ones specified.

Each cap is 3-edge-connected and has only singletons and triangles as small sides of three-edge cuts. Indeed a cut of size at most three partially splits at most three expansions, each costing at least one edge. The unsplit expansions all lie on one side by the mixed deletion property of R. The opposite side occupies p partially split expansions, \(1\le p\le3\). Their individual deficits in (6) sum to at least \(3p\). Links between them save at most \(2(p-1)\), since R is simple and triangle-free. Thus the cut size is at least \(p+2\). Equality at three has \(p=1\) and the indicated forms. This gives the required 3-vertex-connectivity by cubicity.

To guarantee a larger dyadic in each pole, first choose a shortest cycle of R and expand a vertex outside it to the capped seed. Such a vertex exists since a shortest cycle has no chord and \(r>2\). At each expansion on the cycle, assign its two cycle links to slots at one path endpoint, or to slots at neighboring path vertices. Thus a cycle of length g lifts, by this choice of wiring, to any chosen length between g and \(2g\). Choose a power of two.

### Full graph and replacement comparisons

A simple cycle crossing a pole uses exactly two of its three boundary edges, hence one independent passage there. All cycles using poles externally and of length at most M therefore come from the skeleton. With k visited poles the prices are
\[
               \sum p_i+2k+2\quad\text{through v},\qquad
               \sum p_i+2k\quad\text{away from v},\qquad p_i\in P_i.
\]
The second case has \(k\ge3\). At \(k=1\), the forbidden offset four was omitted. At \(k\ge2\), write D for the largest visited scale. The sum exceeds D since a second contribution is at least \(D_0-2L>2L\). It is at most \(4D/3+8L+10<2D\). This proves avoidance through M.

If a pole j is replaced and a pole i is retained, use the route through v and those two poles, with shared site \(T_{ij}\) and one other T site at each end. Any internal path of length \(b\le B-1\) through the new j, between its specified two ports, works with the old length \(D_i-b-6\) at i. The resulting length is exactly \(D_i\). If j is a duplicate of i, take \(D_i-3\) at each copy to get \(2D_i\). Both are simple physical cycles. This also proves the simultaneous assertion since the two-pole route visits no other pole.

### Incidence capacity in the completed family

First every nontrivial three-edge cut has an odd cycle on **each** side. In a 3-edge-connected graph two minimum cuts of size three cannot cross. Otherwise submodularity on both complementary choices gives all four corner cuts of size three and no edges between opposite corners. The remaining adjacent-corner counts then alternate around the four corners, so the original cut sizes would be even. Apply this to each pole cut. A three-edge cut either keeps every pole whole and projects to the skeleton, or has a shore inside one pole and so is a cut of its cap. In the former case the only nontrivial option separates a whole pole, by the skeleton test. In the latter the only nontrivial small cap side is a triangle. A triangle containing the apex is impossible by the terminal distances. In every case the assertion follows.

Now choose disjoint incidence sides A and W with A nonempty. Trim the chosen incidences at each middle of W to at most three and discard zero rows. Put
\[
 \alpha=3|A|+3[v\in A]-e,\qquad \beta=3|W|-e,
\]
where e counts retained edges. We need
\[
             2\alpha+\beta\ \ge\ 6+6[v\in A] .                  \tag{7}
\]
Indeed subtracting \(6[v\in A]\) gives three times \(2|A|-(e-|W|)\). At any cubic vertex reached by a retained edge, each missing incident edge costs at least one on the left of (7).

From each T site one can follow each of its two noncentral edges into its arm and on to a triangle detour. Choose paths ending at their first triangle vertex. All twelve such paths with their triangles are edge-disjoint and meet only at their initial T sites. Starting at a T incident with a retained center edge, each of its two routes must encounter a missing incidence, since a whole odd cycle cannot use only retained edges. Charge the first such loss at a reached endpoint.

* For \(v\in A\), each missing center edge costs two at v, and each retained one supplies the two route charges. This gives at least 12.
* For \(v\in W\) with l retained incidences, \(1\le l\le3\), the center contributes \(3-l\), and the routes give \(2l\). The resulting lower bound \(3+l\) rounds up to six by divisibility by three.
* Otherwise \(A\cup W\) is proper and its boundary is at least three. If (7) fails, divisibility and \(\alpha+\beta\ge3\) imply \(\alpha=0,\beta=3\). All three losses are external and the induced shore is bipartite. It cannot be a singleton with nonempty A and \(\alpha=0\), and its complement cannot be a singleton since v has degree six. This contradicts the three-edge cut classification.

This is capacity for every choice of the two sets and retained incidences. Together with the earlier induced comparisons it verifies the weak-exterior tests without any enumeration of subsets of the large graphs.

## Sharp excess at any prescribed cyclic connectivity

There is a separate control attaining (5), with arbitrarily large girth and full incidence capacity. Here we make no simultaneous assertion about bounded substitutions. Let j be the least odd integer at least c. In place of the four-label skeleton use the multigraph on four labels formed from \(K_4\) by adding \(j-3\) copies of a fixed perfect matching. It is j-regular. As before, subdivide all \(2j\) edges once, join the new T sites to v and replace the four labels by j-port pieces. The high degree is \(2j\), giving excess \(2j-3=3+4\lceil(c-3)/2\rceil\). At \(S=\{v\}\) with these T the four components are odd, and \(\eta=2-4=-2\).

Fix a desired girth bound M. Choose odd \(n>\max(M,3j)\) and an n-regular arc-transitive graph Q of girth \(g>n+3\), by the involutive-letter construction above. Its vertex connectivity is at least \(j+1\), by the same smallest-set argument with separator size at most j and \(n>3j\). Remove one vertex w. Replace each remaining vertex with a ring of length n, assigning its old incidences to distinct ring vertices. The n missing incidences to w are at different rings. Pair any \(n-j\) of them by new seams, leaving j for the T sites. Make four such pieces.

A path on the old quotient between different neighbors of w avoiding w has length at least \(g-2\). This lower bound applies before adding pair seams to any passage between two exposed sites. A cycle inside the piece using old links alone projects to a closed trail, except for an individual ring. A cycle using pair seams needs at least one old passage between different exposed sites. Similarly a traversal between T contacts requires an old passage. Thus the whole girth exceeds M. To guarantee a dyadic above the bound, choose w outside a shortest cycle of Q. In each visited ring assign its two cycle links at a separation allowing any chosen arc length from 1 through \(n-1\). The lifted cycle length can be set to any integer in \([2g,ng]\), including a power. The all-incidences proof on odd rings above applies without change. Each ring meets at most one T, each T meets two distinct rings, and \(f(y)\) still truncates at two.

Here are details of the cut bound. In a cut of fewer than j edges each partially split ring costs at least two. In each piece the intact rings all lie on the same side. Indeed \(Q-w\) stays connected on deleting the split ring labels and the cut links between intact rings, fewer than j deletions in total. Move every split ring to the side of its intact rings. This saves the internal ring crossings. Old and paired links within each piece now cost zero. Each moved ring can add at most one crossing to T. Thus the cut does not increase.

Take the side opposite v. If it contains a whole piece after this rounding, the rounded cut costs at least j. Each of the j different T sites incident to that piece costs at least one, through the edge from the piece or the edge to v. So the original side opposite v consists only of T sites and fragments of split rings. It contains no cycle. In each piece the old links between split rings form a forest, by girth of Q. Each tree touches at most one ring with a missing incidence to w, since two such rings in the tree would be joined with fewer than \(g-2\) old links. A proper ring fragment is a union of paths. Therefore every tree of fragments has at most one possible link to a T site or via a pair seam. T sites are independent. Adding these links cannot close a cycle. This proves the cyclic cut bound.

Finally these controls are 3-vertex-connected as well. Suppress T after deleting v. In this cubic graph a cut of at most two edges would still round to one of at most two in the four-label multigraph, which contains \(K_4\). A trivial rounded partition would leave just a proper fragment of one ring, with at least two ring crossings and one external edge. Thus the cubic graph is 3-edge-connected and hence 3-vertex-connected. Restoring the subdivisions and v preserves 3-vertex-connectivity. With v removed the subdivision has no cutvertex. With v present, deleting two other vertices leaves the surviving cubic sites connected, since the underlying cubic graph tolerates two deletions of vertices or edges in any combination. Each surviving subdivider touches v, which still reaches the main component through an intact subdivision. The induced-defect proof also applies.

## Reproduction and limits

~~~sh
python -B check_factor_barrier.py
~~~

For the projection to actual minimum graphs and the independent [fractional result](half_factor.md), distinguish the written cut argument from the hypothesis on graphs avoiding all dyadic lengths. The [receipt](check_factor_barrier.txt) records the skeleton checks, the projective word and actual terminal path checks, and a separate physical seed with \(B=8,\ D_0=4096\). For that instance the checker uses all four exact price lists for the crossing sums. The all-order completion and capacity arguments are written proofs. These controls leave open the existence of a 2-factor at an actual unrestricted minimum. Any argument using only the stated local conditions, even with an arbitrary fixed short-cycle cutoff and the indicated bounded exchanges, would also have to exclude this barrier.
