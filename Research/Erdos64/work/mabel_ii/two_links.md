# Two links suffice for a correction at one common site

1 January 2027 UTC. This sharpens the selection in [outside residues](../astra63/outside_residues.md#two-slots-and-an-actual-shared-label). We need just two distinct links of the stable skeleton. They may have a common endpoint. The proof uses the endpoint test of [stable expander](../astra63/stable_expander.md) and [prescribed anchors](../astra63/prescribed_anchors.md). It does not assert that deleting the two links leaves a 2-connected graph.

## 1. A finite four-choice theorem

Let T be a finite simple 3-connected graph on \(a>2b+2\) vertices, \(b\ge1\) an integer. Take distinct edges e,f. A choice consists of one end of each, required to be distinct. Work in \(T_0=T-e-f\). Require that after deleting at most one more vertex or edge, at least one chosen end survives in a component with more than b vertices. Call the choice usable if it passes **every** such test.

* For disjoint e,f, at least three of the four choices are usable.
* For incident e,f, all three choices with distinct ends are usable.

**Proof.** The graph \(T_0\) is connected. Deleting an endpoint of e or f leaves a connected graph, since T minus that site is 2-connected and at most one further edge has been lost. In every other test there are at most two components. Indeed before e,f are removed, deletion of a vertex or edge still leaves a 2-edge-connected graph. At most one final component can have order at most b when there are two.

If a choice fails, there is thus a connected set S of at most b vertices containing both chosen ends. In \(T_0\) its only outside neighbor is the deleted vertex or the far end of the last deleted edge. In T it must have at least three outside neighbors since \(a>b+2\). Thus both e,f cross, with distinct outside ends. In particular **exactly** the chosen end of each is in S. For incident e,f, taking their common site and a second site puts an entire edge inside. Taking both other sites would give a repeated outside end. Both are impossible.

For disjoint links consider two different failures with sets S and W. If they meet, they are incomparable by their endpoint choices. The intersection has two different exterior neighbors in \(T_0\), one in each difference by connectivity. The exterior vertex count is submodular, since closed neighborhoods are unions of singleton neighborhoods and we subtract cardinality. Thus \(S\cup W\) has no outside neighbor in \(T_0\), contrary to connectivity and \(2b<a\).

If disjoint, their union contains all four ends. Its T boundary is therefore also its \(T_0\) boundary, of size at most two. There are at least three vertices outside the union. Deleting its boundary thus contradicts 3-connectivity.

**Sharpness.** Take two disjoint cliques of orders three and four with exactly three matching edges between them. This graph is 3-connected since at least one joining edge survives any two vertex deletions and both cliques remain connected. Choose two joining edges e,f and \(b=2\). Selecting both triangle ends fails on deleting the remaining triangle vertex. This gives \(a=2b+3\) with exactly one failure. At \(a=2b+2\), use two triangles instead. Now the two opposite choices both fail, one at each triangle. More generally two cliques of order \(b+1\) work for every \(b\ge2\).

## 2. Application to real central links

Use the stable theorem with the notation E,T,R,H and the anchor potential \(\phi\) from its [statement](../astra63/stable_expander.md#statement). Delete from E the open interiors of e and f including their interior hanging parts. Call this deletion D. We have \(|D|\le40R^2\le R^{10}\) for large R. After at most one further site deletion, every component of size at most half of E has at most
\[
                           b=\lceil 2R^2(40R^2+1)\rceil
\]
sites by expansion of E. A further lost site disables at worst one anchor or one other T edge. The remaining T connections lift to E off D and that site by choosing one actual passage per surviving link. Since \(|T|>R^{490}\), §1 applies. Every usable choice passes the stable endpoint test, so has a real return off D at **every** prescribed length in the stable interval of the right residue.

For a record on a link directed from x to y, take a true x,y passage of length l, a strictly internal position i on it, and a path of cost c from i to an actual site q outside E. The latter stays within the open slot after leaving i up to its last edge to q, and avoids the passage after its start. This also allows private physical expansions on the exit when E is a logical graph and the stable returns really are bare, as in [weighted receiver mass](../astra63/weighted_receiver_mass.md#1-data-and-conclusion). Require different open slots, with their exit paths, to be disjoint off q and the anchors. Define
\[
                    z=\phi(x)+i\pmod H.
\]
Then \(\phi(y)+l-i=-z\) because \(l=\phi(x)+\phi(y)\) and \(2\phi=0\) modulo H.

Take any two records at q on different links. Denote the two costs by \(c_1,c_2\), and write \(+\) for the x end, \(-\) for y. For each usable ordered choice of signs \(\epsilon_1,\epsilon_2\), the attainable cycle residues include
\[
                   c_1+c_2+\epsilon_1 z_1+\epsilon_2 z_2\pmod H.       \tag{1}
\]
Specifically one gets **every** target at that residue whose difference from the two exit prices and the two indicated approach lengths lies in the stable interval. The two approaches meet at q via the two exits in a simple path, using distinct chosen anchors. Even if the two links share an anchor, no interior visit to it is needed. The prescribed return avoids D internally, so is disjoint from those approaches and exits except at its two ends. This proves the physical assertion. Multiple menus at one record may be tested separately. No test uses two realizations of a single record.

In particular if \(z_1=z_2\), one opposite-sign choice works. For two disjoint links at most one of the two can fail. For incident links one of the two may have equal ends, but the other then has distinct ends since T is simple. Thus only a pair is needed to realize \(c_1+c_2\) at this q. Neither lengths l nor positions i need agree as integers.

## 3. Paying for the actual deficit

Fix one target P. In each record j keep a set of exit costs and write \(A_j\) for their residues modulo H. Suppose the range test in §2 holds for every combination being considered. Put \(U_j=(A_j+z_j)\cup(A_j-z_j)\), and \(u_j=|U_j|-|A_j|\). In a graph avoiding P, any two different links as above satisfy
\[
                 H-|A_1|-|A_2|\ \ge\ \max(u_1,u_2).                     \tag{2}
\]
Indeed at least one row and at least one column of the two-by-two sign array are entirely usable, including the incident case with one missing entry. Using a complete column, the first union misses the reflection of the second single translate through P. Exchange roles. This is the exact integer payment, with the orientation selected as part of the same simple cycle test. In particular if \(A_j\ne\varnothing\) is proper and \(2z_j\) generates the cyclic group, then \(u_j\ge1\). More generally \(u_j\) is the number of nonfull runs begun in the residue cycles of translation by \(2z_j\), counting each maximal occupied run on a partially occupied orbit once.

At a common coordinate z take records on different links with a common exit residue c satisfying \(2c=P\bmod H\). There is at most one such link. Even when no fixed target is used, if \(c_j\) is a power of two with \(2c_j\) divisible by the two-part of H, each record has a recurrent double. A repeated pair \((z,c_j\bmod H)\) therefore contradicts dyadic avoidance whenever the common range contains a full period of sufficiently large dyadic exponents. It costs at most \(H^2\) records at each actual label, or \(H(1+\lfloor\log_2 B\rfloor)\) for actual powers through B. The size of a set of labels is paid only once in these estimates.

These conclusions apply inside the stable skeleton with its long interval. For two arbitrary links in a graph with no stable return theorem only §1 has been proved. In particular the argument does not put two occurrences of q on a simple circuit.

## 4. Four prescribed starts and a sharp pair count

Assume \(a>3b+2\). Take m different T edges, each directed from \(x_i\) to \(y_i\), with the **starts** \(x_i\) distinct. Join i,j in a graph F if that pair fails at its two chosen starts. Each test removes only its own two T edges and at most one further site or edge.

**Every triangle of F is a three-edge cut of T.** Indeed suppose all three pairs of indices 1,2,3 fail. Write \(S_{ij}=S_{ji}\) for the small sets of §1. The \(y_i\) are distinct and none is an \(x_j\). For fixed i work in \(T-e_i\), which is 2-connected. The two sets \(S_{ij},S_{ik}\) each have boundary at most two there and both contain \(x_i\). Thus \(U_i=S_{ij}\cup S_{ik}\) has boundary at most two there as well. Use submodularity and 2-connectivity on the intersection. In T its boundary is at most three, and \(y_i\) enters that boundary **only** via \(e_i\), since the other two neighbors are required in \(T-e_i\). Each \(U_i\) contains all three starts and misses \(y_i\).

Intersect the three \(U_i\) in T. At each step the union lies within \(S_{12}\cup S_{13}\cup S_{23}\), hence has boundary at least three by 3-connectivity and the order bound. Thus the intersection has boundary at most three by submodularity. Its boundary consists exactly of \(y_1,y_2,y_3\), with unique incidences via the designated edges by the same property on the \(U_i\). This proves the cut assertion.

Two triangles cannot share an edge of F. Otherwise two different 3-edge cuts of T share two edges and their symmetric difference gives a 2-edge cut. This is precisely the obstruction in [the original quartet argument](quartets.md), now applied to **failures of access**.

For \(m\ge4\) it follows that
\[
                |F|_{\rm edges}\le\lfloor m^2/4\rfloor .
\]
For a triangle-free graph this follows by summing \(d_i+d_j\le m\) on edges and using Cauchy–Schwarz. If there is a triangle, each other site meets at most one of its vertices. Delete the triangle, losing at most m edges. For \(m=4,5,6\) this gives bounds \(4,6,9\) by retaining at most \(0,1,3\) edges. Above six use induction with \(m+\lfloor(m-3)^2/4\rfloor\le\lfloor m^2/4\rfloor\).

Consequently at least
\[
                    \binom m2-\lfloor m^2/4\rfloor
\]
pairs are usable with both ends prescribed. In particular any four give at least two usable pairs. A maximal matching of usable pairs leaves at most three unmatched. Each pair is a **separate** option. The same label q cannot occur twice on the final simple cycle.

Three directed links can all fail even at arbitrarily large a. Use the three matching edges out of a triangle into a large clique, oriented out of the triangle, and \(b=2\). For each pair delete the third vertex of the triangle. Thus for a common target P as in §3, any given solution of \(2r=P\bmod H\) can be used at most three times at one q as a corrected residue \(r=\phi(x_i)+i_i+c_i\) on distinct links with distinct starts.

**Sharpness for all larger m.** Use a wheel with rim much longer than \(6m+2\), and \(b=2m\). In rim order take the matching \( (2j,2j+1)\), \(0\le j<m\). Orient the first \(\lfloor m/2\rfloor\) toward smaller indices and the remainder toward larger indices. Across the two classes deleting the hub after the two links leaves both starts on the short intervening arc. Thus all cross pairs fail. This attains the bound, even on a matching. It also explains why two large classes of different corrected residues r,s summing to P alone need not supply a usable cross pair.

## 5. A local test for every prescribed pair

For a given scale b assume, in addition to §4, that every set of order at most half of T with at most three exterior neighbors has order at most b, and \(4b<a\). Expansion \(\alpha\) gives this with \(b=\lceil3/\alpha\rceil\) when a is large enough.

For the oriented edge i take \(V_i\) to be the union of all connected sets of at most b vertices containing \(x_i\) and having at most two exterior neighbors in \(T-e_i\). Allow the empty union. A nonempty \(V_i\) is itself one of those sets. Indeed unions of two qualifying sets still have boundary at most two in \(T-e_i\) as in §4. Their order is at most \(2b<a/2\), so the T boundary of size at most three puts their order back at most b. Apply this successively.

Then
\[
               ij\in E(F)\quad\Longleftrightarrow\quad
                      x_j\in V_i,\quad x_i\in V_j .
\]
Necessity follows from §1. Conversely the intersection contains both starts. It has T boundary at most three by submodularity as before. Two of its outside neighbors must be \(y_i,y_j\), each seen only along its corresponding edge by the unique incidence property on the individual sets. They are distinct, since a common neighbor would violate that property. Remove the third boundary site after removing the two edges. Both starts are trapped in the intersection of size at most b, as required.

This gives at most \(b-1\) blocked partners per start, or \(\lfloor(b+1)/2\rfloor\) for a matching. Indeed in a matching, for d partners we have at least \(1+d\) starts in \(V_i\). At most two of the d opposite ends can be outside \(V_i\), since \(y_i\) already uses a boundary site. Hence \(b\ge1+d+(d-2)\). In the stable application one can use the smaller bound \(O(R^2)\) for this local count. The stable skeleton itself has expansion \(\Omega(R^{-2})\). Any component of at most half its order after the two edge deletions and one further deletion has T boundary at most three, hence has order \(O(R^2)\). For the stable return one still uses the physical giant test of §2. If a surviving component has more than the smaller bound in the skeleton, it has more than half of T, enough to ensure the same physical conclusion.

## 6. One-direction counts with at most one exception

Keep the hypotheses of §4 and take \(m\ge6\). At one label q allow **only** the prescribed starts, each with its own menu of corrected residues \(B_i\) for a fixed avoided target P. Assume the same range and joint disjointness conditions. Put \(s_i=|B_i|-H/2\). Every usable pair has \(s_i+s_j\le0\) by ordinary reflection about P.

If there is no isolated vertex in the usable-pair graph, then
\[
                              \sum_i |B_i|\le mH/2 .
\]
Indeed the positive sites form a clique in F, of size at most three. They can be matched to distinct nonpositive sites along usable pairs. For a single positive site this uses the isolation condition. For two, at most one other site is blocked at both, by the two-triangle exclusion. For three, every other site is usable at two or more, since two blocked incidences would give a second triangle sharing an edge. These are Hall's inequalities including every subfamily. Summing the matched and remaining terms proves the estimate.

If a site is isolated, it is unique and the remaining blocked pairs form a matching. Otherwise two triangles would share an edge at the isolated site. Now at most two of the other sites are positive and they have distinct available partners in the remaining list of at least five sites. So the estimate holds after deleting that single site. Under the expansion condition of §5 there is no isolation once \(m>b\), or once \(m>1+\lfloor(b+1)/2\rfloor\) on a matching.

This is an upper bound for a family of real phased exits at a single label. A lower count for those exits on an appropriate range is a separate input. Neither the modulus nor the expansion of the original logical opening is automatic.

[Finite controls](check_two_links.py) and [receipt](check_two_links.txt) compare four choices after actual deletions, recover the local sets by enumeration, verify the triangle cuts, attain both sharp examples and enumerate literal cycle lifts. The sign arithmetic fixes one unusable corner by symmetry. These tests do not verify the asymptotic stable-path input.
