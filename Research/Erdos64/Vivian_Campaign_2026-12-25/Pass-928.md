# Pass 928 — Leviathan: short crossings in the repeated-bank complement localize to diagonal five-cycle cells

Pass926 required transverse minimum at least three. The missing short-crossing case is not arbitrary. Removing the actual repeated arm bank, C4, C8 and C16 force every two-label ordinary foot into a very small exceptional off-diagonal list or a unique diagonal cell of its own original arm. The diagonal cells have strong genuine distance restrictions simultaneously across dyadic scales.

## 1. Every mixed foot has at most two labels, with at most five non-diagonal feet

Use the cleaned physical repeated-arm list of Pass924 with sufficiently many arms (at least three). Let H0 be H minus all v_i,b_i, and L={s,y,p_i,c_i}. Take the entire ordinary complement U=V(H0) minus L, not just one connected component. Every ordinary foot has at most one label in A={s,p_i} and at most one in B={y,c_i}, by Pass926's actual six-edge old exterior paths (C8) and two-edge paths (C4). Hence a mixed foot has exactly two label neighbors and is in one of four types: (p_i,c_j), (s,c_j), (p_i,y), (s,y).

First consider the port-port feet. For a fixed p_i there is at most ONE mixed foot seeing any c_j. If two saw the same actual c_j, C4 would result. If they see different c_j,c_k, the two true length-four routes from p_i to y through the respective feet and c_j,b_j (respectively c_k,b_k) have disjoint interiors, making C8. Similarly each fixed c_j is used by at most one such foot, by length-four routes to s. Thus the port-port feet form a partial directed matching of indices i→j.

Call i=j diagonal. For two off-diagonal records with disjoint index supports, the following true length-eight s-y route exists for each record:
```
s -- v_j -- b_j -- c_j -- w_ij -- p_i -- v_i -- b_i -- y .
```
The two routes have disjoint interiors when their indexed supports are disjoint; the result is C16. Therefore the off-diagonal records have pairwise intersecting index supports, with in- and outdegree at most one. By the finite matching argument of Pass924 there are at most three off-diagonal records (an oriented triangle is the extremal permitted pattern of supports; not asserted to be realizable). Diagonal records use both ports of their index, so none of their indices participates in an off-diagonal record.

Every mixed foot of the hub-port types (s,c_j) or (p_i,y) gives a true length-four s-y path, s-w-c_j-b_j-y or s-v_i-p_i-w-y. Two such paths at different indices have disjoint interiors. At the same index the opposite hub-port types still have disjoint interiors (one uses b_j,c_j and one v_j,p_j, and the feet differ by the color restriction). Same-type repetitions at an index are directly excluded by C4. Consequently at most ONE hub-port foot exists in the entire complement. At most one (s,y) foot exists by C4. In fact any port-port foot supplies a real length-six s-y path s-v_i-p_i-w-c_j-b_j-y, even for i=j since v_i,b_i differ. With an (s,y) foot it makes C8, so no hub-hub foot then exists.

Thus outside at most **five** exceptional feet (three off-diagonal, one hub-port, one hub-hub; usually fewer), every ordinary foot seeing two labels is a diagonal site w_i adjacent to its *own* p_i and c_i, with at most one w_i per arm. This is graph-independent and purely physical. No expansion, degree bound, signed comparison or minimum-order theorem beyond the original cleaned-arm setup is needed for this classification.

## 2. The exact six-length exterior reserve for diagonal sites

For a diagonal w_i, the two true routes to s via p_i,v_i and via c_i,b_i,v_i have prices 3,4. The two routes to y also have prices 3,4. Every route from one w_i to a different w_j may close through either hub using choices independently in the two distinct actual arms: these give all prices 6,7,8. Going via two opposite hubs and a third original arm gives all prices 9,10,11. Therefore the real exterior menu contains the full integer interval [6,11] between diagonal feet, and these paths meet the ordinary complement only in their two endpoints. One does not need to install several such paths simultaneously.

Every actual simple ordinary path between different diagonal feet of length d must therefore satisfy
```
           [d+6,d+11] contains no power of two.
```
In particular d cannot be 1,2 or 5..10. The diagonal feet are pairwise nonadjacent and their ordinary neighbor sets are pairwise disjoint. The holes persist at every dyadic scale, e.g. d=21..26 is also excluded by 32. This statement concerns EVERY such ordinary path, not just shortest paths; disconnected pairs need no distance assertion.

For a port x in a different arm j, w_i to x has exterior prices [5,10]. For example x=p_j: close via s at price 3 or 4 plus 2 (5,6), via y at 3 or 4 plus 3 (6,7), or via both hubs using a distinct spare arm (8,9,10). Reverse hubs for c_j. Any proper path from w_i to x entering the ordinary complement and using only its open interior (with the final incidence into x) must therefore avoid adding a power through [5,10]. In particular its price cannot be 1,2,3 or 6..11. For x=s or y the actual exterior offers 3,4,6,7, so a path of price two is excluded by 8. For x=p_i or c_i, the actual direct incidence has exterior price one, and the path around the other side of the diagonal cell has price four (also an exterior path of price eight through both hubs and another arm). Thus a proper path of price three from w_i to its own port is excluded by C4 using the direct edge.

As a consequence each ordinary neighbor of w_i can see no other indexed port nor s,y. It can see at most one of p_i,c_i (seeing both makes C4 through w_i), and at most one ordinary neighbor of w_i can see each of those ports (again C4). So at most two of its ordinary neighbors have any label incidence. Moreover any ordinary vertex at actual ordinary distance exactly two from w_i cannot see ANY indexed port, by the length-three proper approach and the preceding closures. Hub incidences at that distance are not excluded by this argument.

Each full diagonal foot has at least one actual ordinary neighbor since it has exactly two exterior labels; these neighbors are distinct between the feet. If it has just one ordinary neighbor u and u is full, u needs at least one other ordinary neighbor (it sees at most one label), which then lies at ordinary distance exactly two from w_i and sees no indexed port. This is a genuine private first-layer obligation, not a claim that all second-layer neighborhoods are disjoint.

## 3. Geometry of unit switches near diagonal cells

The previous exclusions also control actual small path alternatives. If an ordinary length-four path connects different diagonal feet, no edge on that path can have a triangle tip off the path and wholly ordinary: replacing the edge by the two-edge triangle route would give a forbidden length-five ordinary path, which closes with exterior price eleven to 16. For a length-three path there cannot be two such triangle substitutions with distinct tips disjoint from the path; the simultaneously substituted length-five route would give that same contradiction. These are actual joint path restrictions, not just forbidden shortest distances.

The diagonal sites therefore cannot produce an arbitrary collection of cheap transverse constraints at the bottom of Pass926. The sole unbounded short-price escape is an indexed set of literal five-cycles p_i-v_i-b_i-c_i-w_i-p_i, linked by ordinary paths with the explicit interval holes and uncontaminated short neighborhoods above. The full-degree geometry and exact smaller-order replacements of those cells are the next target. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass928.js) and [receipt](check_pass928.txt) test the cleanup counts, the real exterior length spectra and the implied mixed-foot/distance restrictions in small physical fixtures. They do not assume that the finite fixtures are true minima.
