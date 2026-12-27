# A bounded spoke argument without an SPQR or finite matching calculation

This is a substitute for the local step in [nested power spokes](nested_power_spokes.md). Keep its physical hypotheses. The graph K has distinct roots x,y, and is 2-connected upon adding their edge, or is a single edge. Each extra connected part off K attaches only at one internal joint of K. Edges from internal sites or attached parts to labels are allowed. After folding those labels to one vertex z the graph is simple and dyadic-free, with all sites other than x,y,z of degree at least three. The fold identifies only the external labels and takes only the stated edges. In particular no internal site has two label edges. Suppose the number of sites other than the two roots and z is at most s.

Assume every nonempty simple graph of order at most \(s+3\), minimum degree at least two with at most one bivalent, has a dyadic. Take H with an odd factor greater than one, set \(g=H/\gcd(H,2)\), \(k=v_2(H)\), and assume all simple x,y paths in K agree modulo H, each of length divisible by g. We prove that some such path P has an internal site with a power-length path to an actual label, otherwise off P, of length a satisfying \(2a\ge 2^k\). The powers used for such spokes include 1 and 2.

## Compress only exact lengths

In the bare K, keep x,y throughout. An edge in the current multigraph represents a private series-parallel expansion with a single exact passage length w, initially one. Its interior has no bare incidences outside the expansion. Apart from possible parallel edges its completion by xy stays 2-connected, with the two-site case allowed. Every represented edge can be used on a terminal path. For instance add a distinguished xy edge and use a cycle through it and the desired edge, allowing a parallel digon. This cycle assertion follows by subdividing the two edges and using 2-connectivity. Hence every substitution inside a represented link is available in a fixed outside context.

Stop on reaching an edge of weight at least g. Before that time, merge parallel edges and suppress degree-two nonroots in any order. A parallel pair has equal weights since each weight is positive below \(g\le H\), and substitution forces congruence. A suppressed site has distinct neighbors, since two edges to the same vertex would contradict connectivity after deletion of that vertex. Suppression adds the two weights. Both operations preserve connectivity of the completion after a single deletion by projecting paths, and maintain the disjoint-interior and exact-price properties. Each reduces the edge count.

Here is a direct proof that the stopping edge exists. A final single link has weight divisible by g. Otherwise the reduced graph is simple with every nonroot of degree at least three. The following elementary argument is the weighted version of [the rooted cycle argument](rigid_routes.md#a-cycle-in-the-completion).

Complete by xy as a simple graph with one distinguished edge. In fact a direct edge xy in the reduction would itself represent a terminal path of positive length divisible by g, so the stopping condition would already hold. If the completion is 3-connected use it with distinguished edge \(uv=xy\). Otherwise choose a smallest component D missing both roots after deleting a separating pair u,v. Such a component exists because x,y are adjacent in the completion. Retain D, its incidences to u,v, and one edge uv. This graph J has order at least four by the interior degrees. It is 2-connected by projection, and any separating pair would cut off a strictly smaller component avoiding the surviving members of \(\{u,v\}\), also separated in the original completion. Thus it is 3-connected. In both cases all u,v paths avoiding the distinguished edge have one weight modulo H. In the second case use a fixed x,y path visiting D and replace its transit from u to v. Such a path exists by the edge property above, and has no other visit to D. No distinguished edge is used in a physical transit.

In \(J-v\) take a cycle C through u maximizing the component R of \(J-C\) containing v. It has at least three contacts on C by 3-connectivity, including u by the distinguished edge. Every other component off C and every chord has all contacts in a single closed gap between consecutive R contacts. Indeed bypassing an open arc missing u but containing an R contact would enlarge R. For a component take a path through it between the first and last contacts in the linear order off u, or use either arc if u is a contact. A gap with nonempty interior would now be separated by its two ends. Thus every cycle site sees R. For each site i other than u, both arcs from u to i can use the same tail through R to v without the distinguished edge. Twice the weight from u to i in one cyclic direction is therefore the total cycle weight modulo H. Subtraction across consecutive sites other than u gives an edge with \(2w=0\bmod H\). It has \(w\ge g\), proving the stopping claim.

## Attachment and pole tests

The stopping expansion was built by series and parallel operations, all having exact through prices. At every parallel decision the two alternatives have the same length d. Simplicity forbids \(d=1\) and the two arms would form a dyadic if d were a power of two. Thus \(d\ge3\). These remarks apply to binary merges even before showing that there are only two actual arms.

Any nonempty attached component must have a label edge. Otherwise retain it and its joint, and prune the joint if a leaf. Its sites have full degree and the resulting graph has at most one bivalent. The comparison is nonempty, since a single interior site could not have had degree three. This contradicts the small test. Thus a bare bivalent internal to an exact expansion has a direct label edge or a labeled attachment.

Each arm at a parallel decision has at least two internal sites that are bivalent in bare K. If it is a path this follows from \(d\ge3\). Otherwise descend inside the arm to a parallel operation with two path alternatives. Their internal sites are bivalent in bare K by privacy. In particular a parallel expansion has at least four distinct bivalents, yielding at least four label incidences after retaining the attachments at internal sites. These give distinct neighbors of z by simplicity.

Both poles of such a parallel expansion have degree exactly two within it. They have degree at least two from the separate choices. If one had degree at least three, keep that expansion with its two poles, the attachments of its internal sites and the folded z. This is dyadic-free by containment, all its interior sites are full and z has degree at least four, so at most one pole is bivalent. The graph has at most \(s+3\) sites, a contradiction. In particular each alternative has a single incidence at each end. This argument needs no general bound on numbers of bivalents in an arbitrary congruent block.

## Spokes along one path

Choose a passage in the stopping expansion and extend it to an x,y path P. At every strictly internal position on this passage assign one power spoke as follows.

* At a bare bivalent use a direct label if possible. Otherwise take a connected attachment at that joint v with its edges to v and z. A common neighbor gives price two. In the absence of a common neighbor identify v,z. The merger has degree at least two, the other sites are full, and the comparison is simple. A forced dyadic opens to a power path from v to z, since a same-side traversal would already exist in the folded graph.
* At any other position v an unused parallel arm starts there. Indeed follow an unused bare incidence at v into the series-parallel expression. The first unused parallel alternative containing it meets the chosen passage only at its poles. Call the other pole w. Take the arm with its interior attachments and its label edges, omitting attachments at the poles. Its terminal incidences are single and the arm contributes at least two distinct neighbors to z. Delete w. A common neighbor of v,z now gives price two. Otherwise identify v,z. The merger has degree at least three, and only the former inward neighbor of w can have dropped to degree two. The two poles were nonadjacent within the arm since the arm length was at least three. A forced dyadic opens to a power spoke, missing w and P after v. Its length is at least two.

All comparisons are subgraphs of the folded \(s+3\) vertices followed only by deletions or identifications. When identifying v,z there is no pre-existing edge between them in the chosen graph, and the common-neighbor case was handled before identification. Each spoke uses one physical label edge, whose original endpoint is recorded.

Different unused alternatives on the chosen passage have disjoint interiors. An inner decision lies in the chosen alternative of an outer one. The only potentially incompatible pair of spokes uses the **same** unused arm from opposite ends. Such pairs form a noncrossing matching on the passage. Their separations are the arm prices d, hence are not powers. Every pair outside this matching gives a simple cycle in the folded graph by adjoining the intervening segment.

## An elementary bound for the matching

For \(k\le1\) any spoke suffices. Otherwise put \(M=2^{k-2}\), so \(g\ge6M\). Under failure every power price is at most M. Index \(6M-1\) consecutive internal sites from 1, and write \(a_i\) for the selected price. Consider
\[
                          i+a_i,\qquad i-a_i+4M.
\]
The \(12M-2\) entries lie in \([2,10M-2]\). There must be at least \(2M+1\) repetitions beyond first occurrences. An equality of like signs on different sites gives a cycle price twice the larger power. A mixed equality gives \(4M\), since for \(i<j\) only \(j+a_j=i-a_i+4M\) is possible. No entry coincides at its own site. Hence all collisions are on exceptional pairs. Each exceptional pair can account for at most one collision since the like-sign equalities are mutually exclusive and have gap below M, whereas a mixed equality has gap at least \(2M\). A collision class cannot contain three entries.

We prove that a noncrossing matching of the possible collisions has at most one pair per three positions. Call a collision gap **small** if it is \(2^u-2^v\), with \(v\ge1,\ u\ge v+2,\ 2^u\le M\), and **large** if it is \(4M-a-b\) for powers \(2\le a,b\le M\), excluding power gaps. These are all possibilities because the exceptional spokes have price at least two. The two classes are separated, with all small gaps below M and every large gap at least \(5M/2\). The latter bound follows from excluding \(a=b=M\).

First, for any matched small interval of gap d including all nested pairs, with p pairs in total, put \(h=d+1-4p\). Then \(h\ge3\), and \(h\ge5\) unless \(d=2^u-2\). A leaf interval gives \(h=d-3\) and the smallest gaps are 6 and 12. For j maximal child intervals and t uncovered interior sites, \(h=\sum h_i+t-2\). With at least three children this suffices, and with two children \(t\ge1\) by parity. With just one child of gap \(d'\),
\[
                         h=h'+d-d'-4 .
\]
A difference at least six suffices. Different upper powers give a difference at least six. Within one upper power, a difference two requires \(d=2^u-2,\ d'=2^u-4\), so the stronger child estimate applies. A difference four requires \(d=2^u-4,\ d'=2^u-8\), again with the stronger child estimate. This proves the assertion. Disjoint forests of small pairs therefore use at most one pair per four sites.

Next take any inclusion-maximal large interval of gap d. All q large pairs inside it, including itself, form a nested chain because two disjoint large intervals cannot fit in its fewer than \(4M\) sites. Their gaps are different even integers. Put \(r=\log_2 M\). If \(M=1,2\) there are no large pairs. For \(M\ge4\),
\[
 q\le r(r+1)/2-1,\qquad
                     4q\le5M/2 .
\]
The first bound counts unordered power pairs other than \(M,M\). The second holds at \(r=2,3\); from \(r=3\) on the polynomial upper bound grows by at most a factor two at each step. Thus
\[
               d+1\ge5M/2+2(q-1)+1\ge6q-1 .
\]
All small intervals inside the large one avoid the \(2q\) endpoints of the large pairs. They cannot contain a large interval and cannot cross one. By the small bound, the total number p of pairs in the large interval satisfies
\[
                      p\le q+(d+1-2q)/4 .
\]
This gives \(3p\le d+1\) when \(d+1\ge6q\). At \(d+1=6q-1\) it gives \(p\le2q-1\) by integrality, enough as well.

Sum over all top-level intervals. The number of repetitions is at most \(\lfloor(6M-1)/3\rfloor=2M-1\), contradicting the required \(2M+1\). This completes the spoke proof. The matching estimate uses no numerical table. The only bounded graph hypothesis is the stated one-defect comparison through order \(s+3\).
