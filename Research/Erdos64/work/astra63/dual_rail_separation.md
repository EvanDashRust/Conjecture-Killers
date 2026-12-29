# Two rails with an almost isometric common height

29 December 2026 UTC. Written argument in a logical graph with actual private physical slots, using [uncapped detour](uncapped_logical.md). The distances, arm prefixes, cuts and heights in this note use **logical edges**. The upper bounds paid by paths and cycles are sums of **full physical slot maxima**. In particular replacing a low-cost logical connector by a physical path of comparable cost is never required.

## Statement

Let R be a finite simple 3-connected graph with two disjoint marked edges e and g. Write \(G=R-\{e,g\}\) and \(F=G-X\), where X is any bounded number of further edges. Use genuine ordinary slots in G with physical expansion dyadic-free and of order at most the one-defect minimum N, as in [the uncapped theorem](uncapped_logical.md#statement). For a logical path or circuit let its price be the sum of its slot maxima. These sums lift to genuine simple paths or cycles by independent substitution.

There is **no** sequence as follows, with \(t\to\infty\) and fixed C.

1. Every simple cycle of G costs at most \(Ct\).
2. In F there are vertex-disjoint rails P,Q from the two ends of e to different ends of g. Their total logical length is \(\Omega(t)\). Every simple path in F between the ends of P and missing Q costs at most \(Ct\), and likewise with the rails interchanged.
3. On F there is a real function \(\phi\) satisfying, uniformly,
\[
  |\phi(x)-\phi(y)|\le d_F(x,y)+o(t),\qquad
  \phi(P_i)=\phi(P_0)+i+o(t),\quad
  \phi(Q_i)=\phi(Q_0)+i+o(t).
\]
Here \(d_F\) is graph distance (infinite between components), the rail indices start at the e ends and count logical edges. The signs of the two directed height increases must agree.

The assertion applies with [the weighted open circumference](two_track_circumference.md) in item 1. The hypotheses intentionally do not bound an arbitrary path that can visit both rails, or a cycle through a virtual marker.

## 1. A bounded logical separator

For **any** two disjoint simple paths A,B in F at distance at least \(\tau t\), with \(\tau>0\) fixed, the maximum number of vertex-disjoint paths between them is bounded in terms of \(\tau,C,|X|\). Thus a bounded vertex set separates them, with cuts on the paths permitted. The argument is the logical version of [separated rails](gap_isolation.md#2-separating-physically-distant-rails), with the nonordinary cases charged to damage. No 2-connectivity of F is needed.

Take \(L=\lfloor\tau t\rfloor\). In a component W off the two paths with contacts on both, call W ordinary if it contains internally a return to two distinct contacts on one path of length at least \(L/3\). Otherwise take the two contact cores. For A take the union of the contacts on A and all paths through W joining two of those contacts, using a single site for a singleton contact set. Do the same for B. Every core site lies within \(L/3\) of its own path, so the cores are disjoint and nonadjacent for large t.

A component away from one core attaches to it at most once, working in W with the corresponding contacts restored. Indeed for any two distinct core sites there are disjoint routes in the core to distinct contacts, allowing trivial routes. This follows by Menger since removal of one site cannot prevent both starts from reaching surviving contacts: every core site is a contact or on a path between two of them. A connection between two different sites through the outside component would thus have been in the core. This proves the assertion. Hence between the two cores there is a nonempty component U of W minus the cores with just two outside neighbors in F, one in each core. One obtains U along a shortest core-to-core path; all rail contacts of W were included. By 3-connectivity of R, U contains a site missing an R incidence in F. There are only \(4+2|X|\) such sites. This bounds the number of nonordinary W.

Take disjoint A,B paths trimmed to have no further visits to either path, called rungs. Each has length at least L, so each has interior in one W. Extract an ordered sublist, reversing a path if necessary. By Erdős–Szekeres it suffices to bound the length h of this sublist. Interpolate the rung ranks on A and B, extending constantly on the ends, and use constant rank on each rung. A path hitting this ladder only at its two ends can change rank by at most
\[
                               J=10+\lceil Ct/L\rceil.
\]
For different end ranks, complete the ends on their own rungs to the rails if necessary, and connect between them along the rails using all strictly intermediate rungs up to a parity omission. A larger displacement would give a cycle of logical length above \(Ct\). Direct edges not on the ladder are included in this observation.

Consider indices i farther than \(2J+2\) from either end.

* If the same component W contains another rung interior, make a first connection inside W from the open interior at i to any other rung in the sublist, with open interior off the ladder. It ends at an index within J of i. The two returns to A and to B have total length at least \(2L\), so one costs at least L in logical steps.
* If W contains just this rung of the sublist and is ordinary, take its return of at least \(L/3\) steps. All its contacts lie within rank J of i by approaching the open rung inside W to first hit. A nonordinary W with just one such rung costs one exceptional index.

These returns are in their own rank neighborhoods along the paths. At indices spaced by more than \(8J+8\) they can be taken disjoint. Indeed a component with just one rung cannot interfere with another choice, and intersecting first connections in the other case would connect the two tested rung interiors off the ladder, contradicting the rank bound. Chosen returns miss the outermost two rungs. Replace their spans on the simple cycle of the two outermost rungs and the rail portions between them. All spans on either rail are disjoint, so one actual cycle contains at least \(L/3\) logical edges per such choice. This bounds the spaced list by \(3Ct/L\), hence h by a constant. This proves the separator claim.

## 2. Bounded rank including repeated targets

Let I be a subinterval of P with \(d_F(I,Q)\ge\tau t\). We show that any family of proper connections from I to Q, with interiors off **all** of P,Q, pairwise disjoint except that their last Q sites may repeat, has bounded size for large t. The preceding section only paid for distinct targets. The following is a version of [the short prefix cut](gap_rank.md#3-simultaneously-shortening-the-arms) with an exterior closing path after the cut.

Fix the starts and their assigned targets. Among such families choose one minimizing total logical length. Write \(D=F-V(Q)\), and omit the last edges, so the remaining approaches in D are disjoint and meet P only at their starts. Each prefix is shortest avoiding the other approaches and all other P sites. Indeed a shorter choice can be concatenated with the suffix and any repetitions erased. On each approach mark the site at depth \(r=\lfloor \tau t/4\rfloor\), available by the distance condition.

### A bounded cut through the marked depths

In D the packing of paths between distinct P sites visiting these marks has bounded size. To see this, take any vertex-disjoint family and apply [the first foreign rail argument](long_access_cut.md#a-large-packing-meeting-s). Here are the details for the present terminal set. Trim about one chosen mark on each path so there are no internal P sites. Regard the approaches as rails and every uncovered P site as a singleton rail. From each chosen mark walk in both directions on its path until the first rail other than the owner of that mark or a path end. The resulting segment meets other rails only at its ends, with at least one end there. Follow the owner's rail from its P start to its first hit of the segment, then along it through the mark to an end on a different rail. If one segment end was its own P start the first hit is that start. The initial part through the mark costs at least r by prefix minimality.

By independently coloring rails retain a constant fraction going from a red owner to a blue destination. The truncated paths are disjoint since their segments are disjoint and their initial parts on different red owners do not hit any foreign segment. At a blue rail with a single hit continue to its P start. For multiple hits, keep any one at its P start separately as an already finished path, then pair the other hits consecutively along that rail, omitting at most one. This yields a constant fraction as disjoint proper P-ears in D with lengths at least r. Each also has a third path from an interior site to Q. Use one of its designated owner marks, coming back from the Q target along that owner's original approach to first hit of the ear. The hit is internal since the mark is met before the P start. These third paths otherwise avoid all the ears and are disjoint except possibly at their final Q sites.

At most \(Ct/r\) of the corresponding closed spans on P can be disjoint by simultaneous insertion with Q unchanged. Thus all spans are stabbed by boundedly many sites of P, by taking first right endpoints greedily. In a group stabbed at one site omit at most one ear ending there, so all other ears go between the two disjoint sides. In any ordered sublist the first and last rung interiors can be joined via their third paths and Q, possibly a single common Q site between them. This path meets the ladder only at the two ends. The preceding rank argument with r in place of L bounds the ordered list size by \(11+\lceil Ct/r\rceil\). Erdős–Szekeres now bounds the original packing.

Use the [marked-path transversal theorem cited in the short prefix argument](long_access_cut.md) to take a set Z of bounded order in D hitting every P-to-P path between distinct ends through any mark. The terminal set P and the set of marks are disjoint. Discard every approach hitting Z, at most \(|Z|\).

### A private suffix with all boundary labels restored

In \(D-Z\) take the induced core on \(P-Z\) and all sites of paths between its distinct members. No surviving mark belongs to the core. Each component outside the core touching it has only one joint by the same disjoint-first-hits argument as in Section 1. For each surviving approach there is therefore a last core joint x followed by a suffix in a hanging component U, with prefix length less than r. Different surviving approaches have distinct joints and components and cannot meet one another's components. Every neighbor of U in F belongs to U, its joint, Z or Q.

There is a bounded list of possible Q neighbors after discarding boundedly many of these components. Indeed a matching from such U's to Q would give disjoint I-to-Q paths by using their prefixes and changing their final portions inside U. Its size is bounded by Section 1. Take the Q ends of a maximal matching as the list and discard its U ends. This covers all remaining contacts, not only the assigned ones.

If two approaches remain to a common Q target q with starts in the same interval of \(P-Z\), take the first one's U and joint x. Retain U and every edge of F touching it, with the actual boundary sites included, in a graph H. In particular **all** its contacts to Z and Q are included. Only boundedly many H sites are damaged relative to R. There is a genuine exterior x,q path: follow the first prefix back to P, go along P to the other start, then follow the other approach to q. The path misses U, avoids Z and has no other Q site. The first joint may itself be the first start. Thus this exterior is disjoint from H except at x and q, with no common edge. Every x,q passage of H lifts and closes to a cycle. Its price is at most \(Ct\) by item 1.

But \(d_H(x,q)\ge\tau t-r\), since x is within r logical steps of I and q is on Q. This contradicts [uncapped detour](uncapped_logical.md) with only bounded damage. If the asserted rank were unbounded along a sequence, the required two approaches would exist by the bounded list of q sites and the bounded number of intervals of \(P-Z\). This proves bounded rank. In particular the exterior closing argument avoids estimating a path in H by assuming it misses the other boundary labels.

## 3. The rails are close everywhere

We claim their logical Hausdorff distance in F is \(o(t)\). Otherwise, by interchanging the rails if necessary, there is an interval I on one of them of length \(\Omega(t)\) at distance at least \(\tau t\) from the other. Indeed a single distant site of a long rail suffices by the triangle inequality along the rail. If one rail is \(o(t)\) long and has a distant site, every site on it is distant, including from the whole longer rail. These arguments include infinite distance between components.

Call the distant rail P and choose a central interval A of I, with length and both margins in I of order t. By the height condition A is at distance at least a fixed positive multiple of t from the portions of P outside I. In \(D=F-V(Q)\), the maximum disjoint-path count from A to sites with a neighbor on Q is bounded. Indeed the paths touching either tail outside I are bounded in number by Section 1. The others, trimmed at their last P sites and extended by the final edges to Q, satisfy the rank test of Section 2. Thus by Menger there is a bounded cut Z in D separating A from those neighboring sites. This remains true for a direct contact where the path ends at its start.

Take an interval of \(A-Z\) of length \(\Omega(t)\). Keep its component U in \(D-Z\), and restore every F edge incident with U and its boundary endpoint. The resulting graph H is still disjoint from Q and has boundedly many damaged sites since U can have no Q neighbor. Let u,v be the first and last sites of P in H. The height condition gives \(d_H(u,v)=\Omega(t)\). Every simple u,v passage in H substitutes between those sites on P, avoiding Q. Its price is at most \(Ct\) by item 2. This again contradicts uncapped detour. It proves the Hausdorff claim.

For every P site choose a Q site within \(o(t)\), and vice versa. By height the two initial values of \(\phi\) on the paths therefore differ by \(o(t)\), and likewise the two final values. Indeed along either path the minimum and maximum are within \(o(t)\) of the corresponding ends. A Q site near the initial P end must now be within \(o(t)\) indices of the initial Q end, and similarly at the other ends. It follows that in F there are simple logical paths \(E_0,G_0\) between the ends of e and of g respectively, each of length \(o(t)\). We make no estimate on their physical prices.

## 4. Clearing the short returns and bounding every central path

The two rails now have lengths differing by \(o(t)\), each of order t. Take the middle third A of P. By height its distance from both \(E_0\) and \(G_0\) is at least \(\tau' t\) for some fixed \(\tau'>0\). By Section 1 take a bounded separator Z from A to their union. Add all endpoints of X to Z. Keep a component U of \(F-Z\) containing a subinterval of \(A-Z\) of length \(\Omega(t)\). Neither short return meets U. Use the graph H of all edges of F touching U, including their endpoints and no edges internal to Z. At most \(|Z|\) sites are damaged relative to R, since all marker endpoints lie on the short returns. Again H has two logical sites at distance \(\Omega(t)\) by the height condition.

Every simple logical path in H has physical price \(O(t)\), by the following covering argument. Apply [Locke's covering theorem as in the logical path trim](route_trim.md#arbitrary-logical-paths-and-packing) in the **original simple 3-connected graph R**. Ten simple cycles there cover every edge of the path at least four times. For one such cycle D form its symmetric difference with the circuit \(E_0+e\) when D contains e, and with \(G_0+g\) when D contains g, doing both if needed. This is an even graph in G. Every edge of D touching U remains because neither new circuit meets U. In particular every covered edge in H remains. It is not required to keep the two new paths mutually disjoint.

Decompose this even graph into edge-disjoint simple cycles. At most \(3|Z|\) of them can visit Z since the symmetric difference has degree at most six. Any other such cycle touching U must be wholly in U since all exits are through Z, including any possible use of X by choice of Z. Within U the original D was unchanged and was simple, so there is at most one of these. Each of the at most \(1+3|Z|\) relevant cycles has price at most \(Ct\) by item 1. Thus the part of the covering cycle D in H costs \(O(t)\), irrespective of the unused return prices. Summing the covers proves the asserted path bound.

Uncapped detour in H now gives a contradiction. This proves the statement. The only physical pricing in this last step was on actual simple logical circuits, each lifted independently. No marker receives a fictitious physical price.

The [finite controls](check_dual_rail_separation.py) and [receipt](check_dual_rail_separation.txt) check the endpoint height comparison and corrected cycle decompositions. These are separate from the written rank and detour arguments.
