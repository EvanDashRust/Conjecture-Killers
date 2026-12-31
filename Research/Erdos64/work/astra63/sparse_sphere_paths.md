# Sparse tips on a union of paths at fixed height

31 December 2026 UTC. This improves [the finite sphere bound](finite_sphere_paths.md) to a linear term times a power of a logarithm. The new inputs are the [tuple trace](tuple_trace.md) and a choice of a numerical circuit with at most **twice the height** many roles, independently of the number of different tips.

## 1. Result

Take any vertex-disjoint list of p simple paths in a finite simple dyadic-free graph. Write n for their total number of sites. At some sites take one arm of length between one and r inclusive. After its initial vertex each arm misses the **whole list of paths**. Suppose these arms ascend a forest to k sites outside the list. As in the [finite formulation](finite_sphere_paths.md#1-the-stronger-statement), the initial sites have level zero, each step raises level by one and after any meeting the two routes coincide. Individual roots may have different levels.

There are \(e_r>0\), \(C_r<\infty\), depending only on r, such that if at least \((1-e_r)n\) sites have arms then
\[
                     n\le C_r\big(p+k\log^{C_r}(2+k)\big).         \tag{1}
\]
No assumption concerns the order or the maximum degree of the graph. In particular (1) holds for arbitrary disjoint paths in a single sphere at distance r from a set of k vertices, using shortest-path parents. The bound does not assert that a large number of such paths can be concatenated.

## 2. A bounded number of roles on one path

Use a monochromatic run bound J from [the finite proof, §4](finite_sphere_paths.md#4-closing-the-finite-recursion), at height r. At any stage keep a set Y of K actual tip names containing the original k. Stop each arm at the first member of Y. This gives a color whose weight h is its height. The selected arms of different colors cannot intersect, and no open arm contains a member of Y.

Here is a variant of [the three-position calculation](finite_sphere_paths.md#2-a-finite-line-calculation). Put
\[
 \eta=\frac1{200(J+1)},\quad m_0=128r,\quad
 P_0=\text{least power of two at least }8r^2+2J+2,\quad
 B_0=P_0\,16^{m_0}.
\]
These are fixed independently of K. Take a block of \(B_0\) sites on any path with blank fraction at most \(2\eta\), with further sites possibly blanked temporarily. Within any part of this block and at each height h let \(q_h\) count the different remaining colors of that height, truncated at two. Subdivide m₀ times into sixteen equal children. The sum of the \(q_h\) is at most \(2r\) and never increases on passing to a child. At some level its average drop is at most \(2r/m_0\). A parent with even one child having a strict drop costs at least \(1/16\) in average decrease there. Thus at most one quarter of that level consists of such parents. At most half have blank fraction above \(4\eta\). Keep a parent of neither kind.

This parent has \(16b\) sites for a power \(b\ge P_0\). Every one of its children has the same truncated counts \(q_h\) as the parent, individually at each height. Write \(q=\sum_h q_h\). We have \(2\le q\le2r\), since a single color would require at least \(\lfloor16b/(J+1)\rfloor\) blanks to respect J.

Let \(H=\sum_h h q_h\) and \(d=4b-H\). As \(H\le2r^2\), we have \(3b\le d<4b\). There is a triple \(i,i+d,i+2d\) of nonblank positions by counting the d disjoint triples within the first \(3d\) sites. Both open gaps contain a whole child. If successive members of the triple have different colors use those two as endpoints. Otherwise use the two extreme positions, which have the same color.

Use the endpoint names toward the quotas \(q_h\), counting the common name just once when the ends agree. Always they fit, since there are at most two distinct endpoint names. Fill the remaining quotas from a whole child in the open interval. At each height that child has at least \(q_h\) distinct names, so even when the endpoint colors are among them we can finish with **distinct** names. Heights are fixed at actual names. There is no requirement that a given name be present in every child.

Visit the chosen positions from left to right, also returning directly to the initial position when the two extreme colors differ. As a circuit on color names, each successive step uses a price given by the two corresponding arms and the line interval between them. If the endpoints agree the last arrival at the common name is already the return step. In all cases each color contributes its height twice and the line travel is \(2d\), giving the total \(2d+2H=8b\).

This specifies one record with q roles in the [tuple theorem](paid_tuple_walks.md#1-setup-and-bound). For a chord between any two different roles take one of their positions apiece and their two arms and line interval. All these prices are at most \(B_0+2r\). We need the individual passages, not their simultaneous installation within a record. It is enough to include the extreme line interval and the arms of at most \(2r+1\) selected positions. Outside Y the support has at most \(B_0+(2r+1)r\) sites.

## 3. Packing, blocking, and paying levels

At a stage, before any temporary blanking, consider **all** records of the shape just described: at most \(2r+1\) chosen positions within \(B_0\) sites on one path, visiting \(2\le q\le2r\) distinct colors with a possible closing repeat, and giving a dyadic total by that line calculation. Greedily pack a maximal subfamily disjoint outside Y. Separate this family by q and the whole tuple of cyclic and chord prices, in the role order of the record. There are at most \(O_r(1)\) such profiles. Apply [the trace estimate](tuple_trace.md#1-statement) to each. In particular the union A of the packed supports outside Y has size
\[
                     |A|\le C K\log^{c}(2+K)                       \tag{2}
\]
for constants depending only on r. For \(K\le1\) there is no record. Within each record the positions of any two different colors have private arms, so a chosen passage is simple. The interior of any chosen passage is part of the record's open support and every price exceeds one. The label set misses every path. These facts give the physical hypotheses of the estimate.

Temporarily blank all sites whose stopped arm has an open vertex in A, and all sites within \(B_0\) steps along their own paths of a path vertex in A. Every new record on surviving positions would now be private from A off Y, contradicting maximality. Thus §2 forbids a \(B_0\)-block with blank fraction at most \(2\eta\). If \(n\ge2pB_0\), disjoint consecutive blocks of this length on the separate paths cover at least \(n/2\) sites, so there are more than \(\eta n\) blanks overall.

Use \(e_r=\eta/4\). If in addition \((2B_0+1)|A|\le\eta n/4\), more than \(\eta n/2\) sites have stopped arms meeting A internally. Restore all temporary blanks and add the sites of A off the paths to Y. Their individual levels are well defined because they lie on arms. The total of the arm lengths then decreases by more than \(\eta n/2\).

At most \(\lceil2r/\eta\rceil\) such successive decreases are possible. Starting with k labels, each new count is at most the old count plus (2). A fixed number of these substitutions is bounded by
\[
                          C' k\log^{c'}(2+k)
\]
for constants depending only on r: inductively the logarithm of such a quantity is \(O_r(\log(2+k))\). Thus either the original paths have \(n<2pB_0\), or at some stage the bound (2) suffices to give (1). For no initial labels there is nothing to prove. All steps use only finitely many real sites and the signed sum of costs is not needed.

[The assembly control](check_sphere_prices.py) tests both choices of the endpoint layout on 400 examples, assigning a fresh line interval for each step of the color circuit and checking simplicity and total length. [The receipt](check_sphere_prices.txt) also checks the single-name jump arithmetic at heights through 10,000. This illustrates the last lifting step and does not replace the packing argument.
