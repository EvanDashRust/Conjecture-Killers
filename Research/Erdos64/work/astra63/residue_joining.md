# Closing a long progression with an earlier physical arm

31 December 2026 UTC. This completes [the two-stage extraction](residue_backbone.md). We use only real paths. In particular a folded apex is **never** inserted into a final path. If the two true endpoints outside the stage differ, there is an already-forbidden path between them in place of a cycle.

## 1. Data and buffer budget

Keep \(H,J,J',K,R,T,d\) as in the extraction, with \(d\) the common divisor of the two stages. In particular \(T\to\infty\), \(T\le n^{.001}\), \(s\le 5T,\ \alpha^{-1}\le T,\ \log n=o(T)\), and \(2^{2d}\le T\). Here R denotes the **old** robust sites of J. Every path in J' between distinct R sites has length divisible by d. A vertex in J admitting three internally disjoint paths, otherwise disjoint at all sites, to different R sites is itself in R. Otherwise it belongs to a maximal small side with at most two exterior neighbors, and each of the three paths must exit, impossible.

Use \(Q=\lceil T^{13}\rceil\). For \(d=1\) take the first dyadic P above \(T^{30}\). Otherwise choose a dyadic P in
\[
                         [T^{30},T^{32}]
\]
with the residue (4) of [the extraction](residue_backbone.md#6-residues-for-the-endpoints) modulo g. This is possible. After the two-part threshold the exponent sequence is periodic modulo g with period at most g, including period one for powers of two. The desired residue is recurrent, and \(2^g\le T\). All power paths with distinct K ends, open interior in J' and length P were excluded when passing from J to J'.

Reserve \(\lceil T^{34}\rceil\) buffers in J', each of size \(\lceil T^{50}\rceil\), internal diameter at most \(T^2\), each containing a site of R. Use [the buffered selection proof](expander_entrances.md#3-reserving-connected-sets-before-choosing-the-supports) in J'. To check constants, greedily produce \(\lceil T^{150}\rceil\) disjoint candidates from freshly pruned graphs. At most \(T^{201}\) earlier sites are deleted and the additional loss is \(O(T^{201}/\alpha)\), much smaller than the \(n^{.997}\) old robust sites surviving in J'. Start each breadth-first growth at one of these sites. Now sample the required number without replacement. For one position, conditioning on all others, the graph after excluding those other buffers and pruning misses at most \(T^{87}\) sites of J', since the original deletion costs less than \(T^{85}\). The probability that the current candidate loses at least half its vertices is
\[
                O\big(T^{87-50-150}\big)
\]
by disjointness. The union bound fixes suitable buffers.

An additional exclusion of at most \(T^{48}\) sites off a current buffer costs \(O(T^{48}/\alpha)=o(T^{50})\) more sites in its fresh pruning. Therefore the following operations are valid, always outside the stated exclusions.

* A short connection of length \(O(T^2+T\log n)\) between any two specified buffer sites, avoiding all other buffers, by intersecting the pruned graphs and using the two internal diameters.
* A short arrival into one buffer from a giant missing \(o(n)\) sites, paying also the giant diameter and stopping at the first actual buffer contact.

Here the expansion bounds before pruning are at least a fixed multiple of \(1/T\). The pruning size guard of [the entrance proof](expander_entrances.md#2-two-elementary-expansion-facts) holds even at the largest preliminary deletion. To choose each new local support, forbid all buffers and previous supports outside them and prune afresh from J'. Its working graph \(J''\) omits at most \(T^{90}\) sites of J' and has expansion at least \(\alpha/4\). We keep fewer than \(T^{34}\) supports and their aggregate size off the buffers is below \(T^{48}\), with slack specified below.

## 2. Adjustable supports from the later stage

For each abundant price h in J', by [the resistance estimate](residue_backbone.md#7-resistance-to-the-small-final-deletions) we can take a real link at that price, intact with robust ends in the current working graph. Its open part has at most s sites and no other exterior contact. It can be a direct edge. Apply [the three-port construction](three_port_buffer.md#2-three-short-escapes-with-multiplicity-at-a-pole), using five fresh buffers. Its paths and all connections are in J'. Sections 2-4 of that proof give six through choices of price at most Q on a support of size below Q, with identical attachment edges and outside roots at two of the five buffers. The other three buffers are internal to this operation, and unavailable in any other operation. The sum of three specified differences of choices is \(2h\). The arms, explicitly reserved paths and all chosen interiors are excluded from later supports.

We can supply \(100Q\) disjoint changes of exactly \(2d\) per chain for up to three chains using \(O(TQ)\) supports. Here is the integer count. List the distinct abundant h in J'. They are at most \(s+1\), their gcd is d, and with M their largest there are integers \(c_h\) with
\[
                       \sum c_h h=d,\qquad \sum |c_h|\le2M+1.
\]
Indeed reach d modulo M by nonnegative additions in the cyclic group, along a shortest path of at most \(M-1\) additions. Correct the integer sum by at most M copies of M with appropriate sign. This includes \(d=M\).

For each h prepare \(3(100Q)|c_h|+4(2Q+1)\) supports per chain if required. By [matching the first two differences](three_port_buffer.md#5-matching-at-linear-cost) these give at least \(100Q |c_h|\) disjoint triples with actual change \(2h\). Combine the triples in the signed proportions just obtained, interchanging the two selections on triples with negative coefficient. The total on each resulting group increases by \(2d\). Its supports can be anywhere in their assigned chain and used in either direction. Fix the smaller total as the initial choice. Every multiple of \(2d\) between zero and \(200Qd\) can be added using just these groups independently. We may fix any unmatched supports and add arbitrarily many further individual supports at a fixed price within the budget.

The physical rule for joining supports is always the same. An exit and the next entrance have distinct, unused outer buffers with their prescribed outside roots and attachment edges. Join the roots by the first operation of Section 1, reserving every previous root path and support. This gives a simple chain at the initial prices and at every allowed new selection because later joins miss the **entire** supports. Every increase of the chain length on appending a single support and its joining edges is positive and at most \(2Q+2\le3Q\). We are measuring these increases at the fixed initial choices, including when a negative coefficient was needed in a group.

### When d is one

Use the three chains and two joining trees of [the signed chain test](signed_chord_chain.md#3-a-routing-test-that-has-no-surplus-requirement). Start each chain with its above groups. This costs \(O(TQ^2)=o(P)\). Append until first reaching \(P/2-12Q\), so each chain is shorter than \(P/2-9Q\). Joining the three initial roots by a short tree and the three final roots separately, with no intersection outside their designated endpoints, gives one of the three pair cycles of even length between \(P-24Q\) and P. The groups on one chain supply the gap. This settles \(d=1\).

## 3. Earlier endpoint supports

Suppose \(d>1\). Keep the common old link data of [extraction Section 6](residue_backbone.md#6-residues-for-the-endpoints). The two endpoint choices are actual arms of costs \(c_1,c_2\) to sites in K, starting at the pole a for role zero and b for role one. The poles of any chosen link are old robust vertices in R. We do not prescribe compatibility between two different arms in one link.

Take six disjoint such links, one at a time, using the resistance estimate. Include both poles and all of U in each reserved support, and outside K keep all the required arm paths in that link. We will use only one of its endpoint options. A chosen arm can visit the opposite pole. At the end where an arm is used, the route towards the rest of the chain must avoid the **other** pole and all of U apart from its own starting site.

For a single-access record escape from a after deleting b. It can reach the giant outside \(U\cup\{a,b\}\) by an edge, since an a-path missing b and reaching this giant cannot use U. As in Section 1 reach a fresh buffer by a path and use its last edge as the designated attachment edge.

For two accesses obtain disjoint escapes from a,b to two fresh buffers, missing the open piece and all other buffers, in the same way as [the short simultaneous attachments](expander_entrances.md#6-two-simultaneous-short-attachments). Indeed with one source deleted, the surviving one is in the giant after removing its opposite by the retained access property. With one ordinary deletion outside the piece the two poles still reach the giant, and we use the last exit from the pole set. These applications are in the current working graph, including the small-deletion resistance of the old link. A source-to-sink path exists after any one auxiliary deletion, including a sink. Each test uses a path of length \(\le T^{4.1}\) by the diameter argument in [three ports Section 2](three_port_buffer.md#2-three-short-escapes-with-multiplicity-at-a-pole). Use one path and one avoiding each of its vertices and apply directed Menger in their union. This has size \(O(T^{8.2})\). Name the two reached buffers A and B respectively after the selection.

### A four-leaf tree

For such a two-access record take two further fresh outer buffers C,D. Make the three connections
\[
                            C A,\qquad A B,\qquad B D .
\]
As in [the three-port construction](three_port_buffer.md#4-common-external-ends-and-the-signed-identity), truncate each to its last departure and first arrival and require disjoint open parts off the earlier reservations, both escape paths, U and both poles. In A join the three contacts by a minimal tree in the union of two paths inside A of length at most \(T^2\) each. Do the same in B. Coincident contacts are allowed. This gives a tree with leaves at a,b and the exterior roots in C,D. Call the two branching sites inside A,B respectively l,r. They are distinct since A and B are disjoint. Write
\[
             i=\operatorname{dist}(a,l),\quad j=\operatorname{dist}(b,r),
             \quad v=\operatorname{dist}(l,r)
\]
in this tree. These three lengths are divisible by d. Indeed extend the C and D leaves, just for this check, inside their respective buffers to old robust sites there. The two branching sites each have three disjoint approaches apart from the common start to different old robust sites, so belong to R by Section 1. At l take the three paths to a, the robust site in C and b. At r take those to b, the robust site in D and a. All pieces here lie in J', hence (2) of the extraction applies.

The through path from the C side to the D side can use the l,r section of this tree, or instead go through a, the actual p-passage and b. It can also take \(p'\) in place of p if specified. These are independent alternatives when the record is used as a through support. Their signed difference between the p and tree options is
\[
                             D_*=i+p+j-v\equiv0\pmod d.            \tag{5}
\]
Keep the neighbors of the outer roots as the two through ends, excluding the roots. The local paths, including alternative links and endpoint arms, have total reserved order outside K below Q, since they cost \(O(T^{8.2}+T^3)\). The only contacts with C,D are their respective attachment edges.

When used as an endpoint instead, reach D from a or b along the tree. These are one-sided options, and C is unused. No selected tree path visits the other pole. In the case \(D_*\equiv0\pmod{2d}\), the difference between the b-to-D and a-to-D distances satisfies
\[
                             j-i-v\equiv p\pmod{2d}.              \tag{6}
\]
This follows by subtracting (5) and using divisibility of i and p by d. Call the record coherent when (6) holds. For single-access records just the a-to-buffer option is available; use the name D for this buffer. These are automatically coherent for the only required role.

## 4. A tree with three endpoint arms or a parity change

All supports and their inner buffers can first be reserved before the chain joins are performed. Prepare the groups from Section 2 and enough further supports for at most \(4P\) single appendings, plus the six old records. This fits within \(T^{34}\) buffers, since \(P\le T^{32}\), the initial cost in supports is \(O(TQ)\), and at most five buffers are spent per support. The total order outside all buffers and K of the reserved sets and later paths is \(O((P+TQ)Q)=o(T^{48})\). We can reserve all memberships in advance except for the fixed attachment choices within each version. The unused endpoint arms have no reserved part inside K, since later paths always stay in J'. Thus any K endpoints may coincide. The whole root graph construction uses disjoint actual supports away from K.

**Coherent case.** If \(g=2d\) and at least three of the old records are coherent, use three as endpoints of three separate chains. For each, start at a and use the route to its D buffer and then the root connections to the new supports. First use the groups of Section 2 and then append individual supports until first reaching length \(P/2-30Q\), measured to the exit site on the last support. The initial length is \(O(TQ^2)=o(P)\). Each resulting limb before joining the far roots has length in
\[
                           [P/2-30Q,P/2-27Q).
\]
Join those three far roots by one tree as in Section 2 and include the final three attachment edges. This contributes at most \(2Q+3\) edges. The union of selected paths and the tree is a tree with leaves at the three a sites. In fact each limb stays entirely separate from the others until its prescribed tree entry. Its median has three independent approaches to old robust vertices a, so also belongs to R. The distances from the three a sites to the median are all divisible by d. Choose two with the same residue modulo \(2d\). Their total is zero modulo \(2d\).

In the first record of this pair use role \(\sigma_1\), in the second role \(\sigma_2\). Replace the approach from a by that from b when required. These routes still miss one another and the rest of the tree, since they are changed only inside the reserved support before reaching D. Append the actual K arms here. At an endpoint the other pole can only be visited by that arm, so no second encounter occurs. The resulting length agrees with (4) of the extraction modulo \(2d\), by (6). If the two K labels are different this is a simple path. If equal it is a simple cycle. All open sites are in J'.

**Other case.** Use two records as endpoints, taking role \(\sigma_1\) at the first and role \(\sigma_2\) at the second. Insert one other old record as a through support in one of the chains. When \(g=d\), that support's \(p,p'\) choices change the price by d modulo \(2d\). When \(g=2d\) there were fewer than three coherent records, so an incoherent through record, different from both chosen endpoints, is available. Its tree and p options have the same change d modulo \(2d\) by (5)-(6). In either case we have a single parity correction. Only two-access records occur in this case.

Build the two limbs and join their far roots as before, now using a single short root path. Use the actual roles from the start, including their buffer attachments but setting aside the final K arms in measuring the two limb lengths. The path between the two chosen poles lies in J', so has length divisible by d. Append the two actual K arms. The result is congruent to (4) modulo d because d divides p. Use or omit the parity correction to get the residue of P modulo \(2d\). This works regardless of the signs of the two correction prices.

In either case the length is now at most P and at least \(P-70Q\). Indeed each local endpoint change costs at most Q in either direction, each K arm at most Q, the joined tree at most \(2Q+3\) and the single interior parity correction at most Q. The whole unused parts were reserved as well, so no change here can free or reuse an interior vertex of any connector. The groups on just one selected limb attain the remaining gap using their \(2d\)-steps. We obtain length P. At equal K labels this violates dyadic avoidance of G. At different K labels it violates the power-path exclusion of the extraction. This contradiction proves both conclusions.


The [finite controls](check_residue_joining.py) and [receipt](check_residue_joining.txt) test the signed generator combinations, both correction choices and the recurrence periods through divisor 399. They use synthetic prices and do not establish physical graph realization, expansion, or the comparison hypotheses.
