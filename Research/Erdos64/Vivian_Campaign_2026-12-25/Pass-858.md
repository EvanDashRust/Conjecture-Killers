# Pass 858 — Leviathan: simultaneous arbitrary-degree geodesic clique contractions

**New exact true-minimum comparisons inside the remote receiver.** The physical matching is linear in the shortest passage length, even without edge-minimality, a maximum-degree bound or triangle-freeness. Every subset can be contracted simultaneously. The whole family of resulting dyadic witnesses has an exact physical cycle criterion. These comparisons use original vertex minimality directly, unlike an auxiliary smaller open test. They do not require the guarded incidence or signed-path inputs. The remaining difficulty is to rule out local internal witness cycles or nonaligned cross-ring witnesses together.

## 1. A matching of universally shrinkable physical cliques

Let H be a true vertex-minimal simple dyadic-free graph in the at-most-one-bivalent minimum-degree class. All other vertices have degree at least three. In particular H has no C4. Let Q=(q_0,...,q_d) be a true geodesic in the complementary receiver arc G, with real endpoints s,t. Even if Q is shortest only in G, its internal ordinary sites have no exterior-arc neighbors, so the arguments concerning its internal vertices work in H.

Choose every second internal edge of Q: q_1q_2, q_3q_4, and so on, altogether m=⌊(d−1)/2⌋. Each chosen edge e belongs to at most one triangle, since two distinct common neighbors give a C4. If there is a triangle, select the entire clique of three vertices; otherwise select the two endpoints alone. In either case write U_e for the selected actual clique. No triangle tip lies on Q (that would be a geodesic chord), and no tip is shared between selected disjoint Q edges, since such a vertex would supply a two-edge shortcut between two Q sites at separation at least three. It lies inside G since the selected endpoints are ordinary internal sites. Thus all selected cliques are disjoint, private to the receiver and avoid s,t.

For **every subset** S of these cliques, contract each selected clique to a single vertex, deleting its internal edges.

* No outside vertex can have two neighbors within a selected clique: for an edge clique that would be a triangle, and for a triangle clique it would give a C4 using the third clique vertex.
* No two selected cliques have two connecting edges with disjoint ends: their two internal clique edges would complete a C4. Two joining edges sharing an end are ruled out by the preceding bullet.
* Hence the quotient is a simple graph with no post-contraction loss of external incidences. A clique of size a∈{2,3} contracts to a vertex of degree at least 3a−a(a−1), which is respectively four or three. The one original possible bivalent reduces this bound by at most one, at a single contracted clique at most. Every outside site keeps its original degree.

For nonempty S, the order strictly decreases by c(S)=∑_{U∈S}(|U|−1). Thus minimality forces a genuine dyadic cycle in each resulting quotient. No additional low site, equality of component types or uncontrolled constant occurs. This surgery is legal in the true whole minimum, not a claim of minimality of a proper child.

## 2. Exact independent lifts and the all-subsets witness system

Fix any simple cycle of length D≥4 in a selected quotient. At each visited contracted clique its two actual external edges land either at the same original site or different sites. Let j count the distinct-site turns, and t count those turns in triangle cliques. At a same-site turn there is an unchanged lift; at a distinct-site edge turn insert its original edge; at a distinct-site triangle turn use either the direct edge or the two-edge route through the third vertex.

These choices simultaneously lift to simple physical cycles, since the quotient cycle visits each clique at most once and the cliques are disjoint. The original lengths include exactly the full interval [D+j,D+j+t] from this lift scheme. When D is dyadic, dyadic avoidance in H forces
$$1\le j,\qquad j+t<D.$$
Indeed j=0 lifts the original D; if j+t≥D, then 2D belongs to the full interval because j≤D. This is a genuine compatibility result for triangle adjustments, rather than individual choices with possibly overlapping interiors.

There is also an exact criterion in the other direction. For each original simple cycle C, classify every clique by the intersection of its vertices with C in the cyclic order:
* B(C): the clique occurs in two or more separated runs;
* A_1(C): it occurs in just one run of exactly two vertices;
* A_2(C): it occurs in just one run of exactly three vertices;
* remaining cliques do not shorten C.

A cycle projecting to a simple quotient cycle of length at least four must avoid contracting all B(C) conflicts (meaning S∩B(C)=∅). For such S its projected length is
$$|C|-|S\cap A_1(C)|-2|S\cap A_2(C)|.$$
Conversely, whenever this integer is at least four and there is no contracted conflict, it is the length of one actual simple projected cycle. Every quotient simple cycle of length at least four has an original lift with these properties. Thus for every nonempty S there is an original physical C and a dyadic D satisfying those exact constraints. The same argument applies to contracted cliques hit by the receiver terminal path of a cross-ring cycle.

For example this yields a finite necessary set-cover inequality on the complete physical cycle family. Under independent fair selection of every clique, put a_i=|A_i(C)|, b=|B(C)|, and X_i independent binomials with parameters a_i,1/2. Then
$$1-2^{-m}\le\sum_C 2^{-b}\Pr\{|C|-X_1-2X_2\text{ is dyadic and at least four}\}.$$
This is the union bound for the full witness family, not a bound on the number of actual cycles or a proof that selected witnesses coexist. The criterion is useful even without this probability relaxation.

## 3. Simultaneous comparison against actual bank changes

Use the real ring interface shifts of Passes 816, 820, 822 only when they are physically permitted. In addition to contracting S entirely inside G, change the bank joining length and order by the same integer h (positive means a longer bank). This uses real link identifications, or splitting selected real identifications, or a single new bivalent subdivision only if the defect allowance permits it. Assume the cyclic reassembly remains simple, the retained degrees qualify, and h<c(S), so the new graph is strictly smaller. Do not assume arbitrary positive h is available; Pass 819's prior bound on identification availability remains relevant.

For a forced dyadic witness D in the comparison:
* An internal receiver cycle lifts to all [D+j,D+j+t] as in §2.
* A cross-ring cycle has original lifts [D−h+j,D−h+j+t], since each real bank traversal can be reconstructed in the unshifted ring at price h less. It follows that
$$\boxed{h<j\quad\hbox{or}\quad h>j+t.}$$
In particular a crossing witness cannot have h inside its independent triangle lift interval. A bank-only unchanged internal cycle cannot witness the comparison.

This gives a concrete **alignment obstruction** for the huge remote receiver. For any S with at least one triangle clique, the choice h=|S| is strictly order-saving whenever the actual bank has that much legal lengthening slack. Since j≤|S|, every cross-ring witness in that comparison must satisfy |S|−j≥t+1: it fails to traverse enough of the contracted cliques at distinct original sites. The chosen shortest Q itself visits and crosses every selected clique and saves exactly |S| in the direct projection, so a cross-cycle using that projected Q cannot witness this comparison. For a single triangle, an available legal one-unit bank lengthening forces either an internal receiver witness or a cross-ring witness with no distinct-site turn through that triangle. For S with only edge cliques, h=|S| is not strict and is not invoked from vertex minimality.

The full bank interval also supplies a simultaneous original-price constraint. For a crossing quotient witness, let r be the quotient receiver route price, b its realized actual **unshifted** bank price, so D=r+b+h. Independently vary bank over its guaranteed full interval [l,u] and lift the receiver, obtaining original cycles with every integer length in [r+l+j,r+u+j+t]. Therefore
$$b+h<l+j\quad\hbox{or}\quad b+h>u+j+t.$$
This remains true even if b was outside the guaranteed interval. In particular if b∈[l,u] and h=0, b must be in the lower j-unit fringe b<l+j; if h=|S|, the lower fringe is impossible, and b must be in the upper fringe. The result does not force common dyadic scales, individual identical bank passages, or an assignment of arbitrary abstract prices to the receiver.

## 4. Adversarial control and remaining obstruction

The all-subsets contraction-cover condition alone does **not** force a dyadic in the original graph. Take a path of 2m edges and add a private length-four alternate route to each of its alternating m edges, forming m genuine pentagons in a cactus. The path is geodesic. Every original simple cycle is a pentagon and hence dyadic-free, but contracting any nonempty subset of those alternating bare edges creates a C4. This is an explicit physical countercontrol to any argument relying solely on the contraction witnesses. It fails the true minimum-degree criterion: the private route interiors have degree two (as do various spine sites). Thus the missing move is not another subset arithmetic relaxation; it must use the full ordinary incidence and bank constraints, in particular the joint pure exposure of Pass 857, to prevent each witness from remaining independent and local.

[Finite controls](check_pass858.js) and [receipt](check_pass858.txt) test the clique selection, simplicity and exact degree accounting, every lifted interval for simple cycles in finite quotients, and the pentagon cactus controls. The written contraction and lift arguments are unconditional finite-input results; the large positive bank return h is explicitly conditional on actual legal slack. No use of the guarded signed-price/exterior theorem is made in these contraction comparisons.

**BC-WEAK: open. BC-STRONG: open.** The Pass 850 conditional bounded-ratio ceiling remains the strongest established series-class ceiling. The new simultaneous physical degree-preserving contraction family removes the need for triangle-free or bounded-degree geodesic surgery, and forces witness alignment restrictions in every admissible bank comparison. A proof eliminating internal local witnesses and the remaining negative-shift crossing regime is still needed. In the single enormous owner setting, it is now possible to select linear-length sets of original geodesic cliques without an uncontrolled loss of original degrees. This is an actual family of smaller original graphs, not an auxiliary open-subgraph descent.
