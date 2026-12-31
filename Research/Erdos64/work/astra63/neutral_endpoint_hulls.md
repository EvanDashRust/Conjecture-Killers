# All endpoints of repeated neutral contacts

31 December 2026 UTC. This is a counting observation in one linearly ordered cycle interval, for the exact case of [simultaneous changes](simultaneous_changes.md). It also applies when several resources use the same actual tip. It counts sites rather than incidences and has no logarithmic cost.

## 1. A finite residue bound

Let \(\mathcal I\) be any finite family of nontrivial closed intervals with integer endpoints on a line of length b. Assume that each interval's endpoints agree modulo h, a positive integer. Require that whenever two intervals have strictly interlacing ends, all four of their ends agree modulo h. Then the number of **distinct positions** used as endpoints in the family is at most
\[
                               3b/h.                            \tag{1}
\]

Join intervals when they have strictly interlacing ends **or a common endpoint**. This is not the ordinary intersection graph: proper containment with distinct ends does not suffice. Each connected component has a single common residue. Its union is one interval, called its hull, with length a positive multiple of h.

If I lies strictly inside J in different components, the entire component of I stays strictly inside J. Indeed whenever a member strictly inside J has a neighbor, that neighbor is also inside. It cannot extend out by crossing J or touching a J end since the components differ. It cannot contain J since that would preclude both crossing and sharing an end with the member strictly inside. This proves propagation along every path of neighbors.

Consequently hulls of different components are either disjoint or one lies strictly inside the other. Indeed at an intersection point two constituent intervals meet and there must be strict containment in one direction. Moreover no member endpoint of the outer component can lie inside the inner hull. Otherwise a constituent of the inner component covering that endpoint would contain the outer member strictly, forcing the opposite containment by propagation. A common endpoint between components is already excluded.


Use the containment forest of the hulls. For a hull with k children, subtract the lengths of the child hulls from its length, obtaining a. The children are disjoint closed subintervals strictly inside the hull, so a is positive. It is a multiple of h, hence at least h. All remaining positions belonging to this component's endpoints occur in at most \(k+1\) intervals of total length a. Since they have one residue, there are at most \(a/h+k+1\) of them. Summing a over the forest costs at most b, so the number of hulls is at most \(b/h\), and the sum of the k's is at most that same bound. This proves (1). Repeated records at the same sites cost no extra factor anywhere.

## 2. Actual contact classes

Take a cycle and disjoint bins on its unprotected portions in the [exact residue setup](exact_bad_matching.md#1-statement). Suppose each W is a connected open piece off the cycle and the protected vertices, and different W have disjoint open sites. Use its actual contacts and edges in F. For two distinct contacts in one bin require that every proper passage in W between them has both of these residues:
\[
             p\equiv |x-y|\pmod e,\qquad p\equiv0\pmod g ,
                                                               \tag{2}
\]
where x,y are their unit coordinates and \(g\mid e\). A proper passage is entirely in W between the two contacts and has no other contact visit. Suppose the price comparisons on one bin can use two such passages in different W when their ends strictly interlace. It suffices that a bin and the two passages together avoid all reservations, have order below \(\min(V,n^{1-\beta/20})\), and meet the cycle only along that bin. Then the number of sites which occur in a bin with **any other contact of that same W** is at most
\[
                 \frac{3}{h}\sum_{\text{bins}}\text{length of bin},
                    \qquad h=\frac{g}{\gcd(g,2)} .              \tag{3}
\]


In each bin take the spans of all pairs within a W, without selecting representatives or dropping unassigned contacts. By (2) the positions of each W there agree modulo g. Two interlacing spans of the same W therefore already have one residue. Otherwise, with tips \(a<b<c<d\) from the two pairs \(a,c\) and \(b,d\), use the two private proper passages and reverse the old middle segment. This is a single passage between the same bin ends with price change congruent to \(2(c-b)\bmod e\), by (2). Divisibility by e implies \(h\mid c-b\). Thus all four tips agree modulo h. Apply (1) and sum.

The same conclusion holds for any designated subgroups of the contacts having one residue per subgroup if interlacings across two subgroups of the same W also force agreement modulo h. For example this is automatic if their joining paths are internally disjoint. Merely allowing them both to pass through one common off-ring site p without further information would not justify a two-return test.

There is a useful special case with such a common p. Suppose each assigned site x in a group reaches p by an open leg of length \(a_x\equiv0\bmod h_0\), for \(h_0\mid e\). The legs miss all contacts before reaching p, are disjoint except for p, and lie in supports private from those of other groups, off contact sites. With the same exact price test at the bin, the route through p between any two origins implies their separation is zero modulo \(h_0\). Use the proof of (3) on these groups in place of W and \(h_0\) in place of g. Consequently after losing at most \(6/h_0\) times the total bin length in **sites**, no group has two remaining assigned origins in the same bin. This includes groups sharing p between different bins: charge each origin only on its own bin. The actual grouping into arms with shared p must of course be justified separately.

[Finite checks](check_neutral_endpoint_hulls.py) and [receipt](check_neutral_endpoint_hulls.txt) verify the geometry and include a negative example for merging by overlap alone.
