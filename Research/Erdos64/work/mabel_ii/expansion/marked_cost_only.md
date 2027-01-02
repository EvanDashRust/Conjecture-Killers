# Repeated two-label passages at every fixed price ratio

2 January 2027 UTC. Here is a finite alternative for **all** price ratios. It charges the greatest number of marked links used by one path. There is no term for its unmarked length. The inputs are 3-connectivity, a linear component bound, a path transversal and the actual privacy of the price realizations in the application. There is no order or arithmetic comparison in the graph theorem.

## 1. Statement

Let T be a finite simple 3-connected graph with
\[
                       c(T-S)\le 2|S|+2\quad (S\ne\varnothing).
\]
Let F be a nonempty set of marked edges and let h be an integer bounding the number used by any simple path. Start with any three prescribed vertices in \(S_0\). Write
\[
         j=3+ h[2h(h^2+1)+3],\qquad K=2\cdot10^5(j+1)^7 .
\]
Count the size A of a largest family of the following type, using one if there is none.

* There is a set S including \(S_0\) of size at most j. Use two **fixed different** names y,z in S and distinct gates \(u_i\) outside S.
* There are pairwise disjoint, nonadjacent, connected nonempty sets \(U_i\) of \(T-S\), containing none of the gates, with exactly the one outside neighbor \(u_i\) in \(T-S\). Each is thus an entire component after deletion of S and that gate.
* In each part there is a single designated mark \(f_i\) on an edge meeting \(U_i\). A proper passage from \(u_i\) to **either** y or z, internally in \(U_i\), can be taken through \(f_i\). These are two choices separately. Extra contacts in S are allowed and may not be visited on either of these passages.

Then there is a set of at most
\[
             \boxed{\qquad [K(A+1)^2]^{h+1}\qquad}               \tag{1}
\]
vertices covering F. In particular, at bounded h a large matching forces polynomially many such parts, even at unbounded degrees. Section 5 produces many internally disjoint passages between the two common names, using **two different** marked parts on each. The count is intentionally crude.

In a strict rigid opening of terminal maximum p, take all the real slots of maximum at least t as F and include the two marker ends in \(S_0\). The component hypothesis follows by [the real two-degenerate calculation](expander_half_layer.md#1-result). Take \(h=\lfloor5p/t\rfloor\): any circuit containing the marker uses at most \(p/t\) marked edges, every other circuit at most \(2p/t\) by two approaches, and use Locke's ten-cycle cover on any path. Each counted gate turn is on the real side of the marker and offers its own whole slot at maximum. Unlike [the two-label family from a single light branch](radial_gate_layers.md), additional contacts may exist here. The improved count depends on \(p/t\) even if p itself is extremely large. Above \(p/3\) use the stronger [absolute cover](anchored_three_cover.md).

## 2. Two elementary counts at a paid cut

Fix \(S\supseteq S_0\), \(|S|\le j\). For any set U as in §1 with one gate u and some mark f on an edge meeting U and not meeting S, one can choose **at least two** different names in S as destinations for a passage from u through f. Indeed U has at least three outside neighbors by 3-connectivity. Delete one possible destination and combine the remaining S contacts to one terminal. Add a formal edge to u. The graph is 2-connected by the [one omitted destination argument](anchored_three_cover.md#2-a-fixed-set-on-the-reference). Open a cycle through f and this edge, restoring a real last name. Each passage avoids all other S sites. No assertion is made about dyadic avoidance in the temporary graph.

In a disjoint, nonadjacent family of these sets with no gate in another open set there are at most
\[
                  R=(2j+4){j\choose2} A
\]
members. Indeed a single gate repeats at most \(2j+4\) times by the component bound at S and that gate. Select one per gate and group by a chosen pair of destinations. The maximum A applies to each group in its entirety.

Second, on any one simple cycle C in any subgraph of T we can hit every path between different vertices of C using a mark by a set of at most
\[
                              m=2h(h^2+1)
\]
vertices of that subgraph. The paths need not leave C and a hit at a terminal counts. Indeed arrange the C sites in the order on a path obtained by opening the cycle at one edge. From a disjoint packing trim each member to a single marked part between consecutive C visits. The [disjoint span and monotone order test](anchored_three_cover.md#2-a-fixed-set-on-the-reference) with h in place of ten bounds the number by \(h(h^2+1)\). This also counts a single marked edge with both ends on C. Give each marked edge a separate basis vector over the two-element field and all other edges zero. A simple path has nonzero sum exactly when it carries a mark. The [nonzero path theorem of Chudnovsky, Geelen, Gerards, Goddyn, Lohman and Seymour](https://www.math.uwaterloo.ca/~jfgeelen/Publications/paths.pdf#page=1) gives the asserted transversal at twice the packing bound. This is the [earlier transversal](expander_ap_gallai.md#1-finite-calculation) used with no length cutoff. In particular we pay just these vertices, never the full C.

## 3. A recursive step paying one true mark

A call works on a whole component H of \(T-S\), with specified entrance x. It has an actual simple path to x that meets H only at x. Earlier vertices of this path need not all be in S. Keep a count of its marks. Initially take all components off \(S_0\) with a trivial path and cover \(S_0\) itself. A component without a remaining marked edge requires no work.

Root the block tree of H at x, including bridges. On each branch take the first block D carrying any mark. For its entrance u toward x, take the whole open descendant side U off u. It is connected and has only u as an outside neighbor in H. Distinct such U's are disjoint, nonadjacent and avoid all the entrances of the others, with the same entrance allowed. The marked edges in H are partitioned between the edges of these sides including their edges to their own entrances. Each side has a mark f **in D itself**. Thus there are at most R choices by §2, even if the path to the first block was extremely long.

Process each chosen side separately. Enter u from x in H without entering U. At a nonbridge D take a simple cycle C in D containing u and f, possible by 2-connectivity. In \(T[U\cup\{u\}]\) choose the transversal Z of §2 at C. Form
\[
                               S'=S\cup\{u\}\cup Z .
\]
Cover the newly paid vertices. All the remaining parts inside U are whole components of \(T-S'\). There are at most \(2j+2\) in this use. In the bridge case use the edge f from u to its other end w in place of C, and take \(Z=\{w\}\). The same subsequent rules use only the case with no surviving C site.

For each of these components Q do the following.

* If Q misses C, retain Q for a child call.
* Otherwise put \(Y=V(Q)\cap V(C)\) and keep the union B of Y and all paths in Q between distinct sites of Y. When Y is a singleton B is just that site. No edge inside B is marked. Indeed the union is connected, and with a new vertex joined to every site of Y it is 2-connected when \(|Y|\ge2\). After deleting one old site every remaining portion of each defining path still reaches a surviving terminal. Therefore even an extra edge with both ends in B lies on a terminal path, by a cycle through that edge and the new vertex, whereas Z hit every marked terminal path. Also each component of \(Q-B\) attaches at just one gate in B. A path joining two different B sites through it could itself be included in a terminal path by the same argument, using the 2-connected graph with this ear added.
* Consider only these last components that carry a mark internally or at the gate. Over **all** such Q they form a disjoint family for §2 at \(S'\), since each has just the one gate and no edges to any other component of \(T-S'\). Their number is at most R. Cover their gates and retain each component as a child with the gate added to its own copy of \(S'\). The child is a whole component off its new cut.

Here is the payment needed for every child. Its vertex set J is connected, lies in U and misses **all** of C. Inside U take a path from \(C-u\) to J, stopping on first entry into J and retaining only the part after the last C visit. This exists since U is connected and \(C-u\) is nonempty. Let the last C site be v. Follow from u the arc of C to v that uses f. In the bridge case take f itself to w. Append the retained path to the child's entrance. The extension stays inside H after x and meets J only at its endpoint. Its portion before u was off U, and its portion after v misses C. Thus it extends the **same** earlier simple path and adds at least one mark. We may pass through previously selected transversal sites of this step to certify the extension. They remain outside the next call. No earlier portion of the path can be revisited in a later extension because the next component lies inside J. This is why the large set of C sites need not be paid for in the cut.

## 4. Expense

The new cut size increases by at most \(m+2\) per step, and even the local counts fit j. Specifically a call already having h marks cannot contain an internal mark, since from its entrance one can approach the nearer end of that edge and traverse it to gain another mark. Thus there are at most h steps per branch, and the bound for any intermediate cut is \(3+h(m+2)\le j\).

Each call therefore has at most \(R(2j+2+R)\) children, and covers at most \(R(m+1+R)\) vertices directly. One does not need to cover a gate for every new incidence separately. Both bounds are at most \(100(j+1)^6(A+1)^2\). Starting with the at most eight components and the three initial names, summing over h steps gives (1), with the indicated slack. No estimate on the cardinality of a block of H was needed.

## 5. Genuine four-mark cycles from a large family

Take a family in §1, of size a, at a cut S with \(|S|\le j\). In the graph off S and all the open sets take a maximum vertex-disjoint packing of paths between different gates, of size n. We can insist on no other gates along the paths by trimming. The ordinary Gallai bound, or the nonzero-path theorem above using distinct basis vectors on **all** edges, supplies a transversal Z of size at most \(2n\). After that deletion at most one remaining gate per component is possible. Restoring the open parts cannot join two such components, since each restored part had just one possible contact off S. Hence
\[
                   a\le |Z|+2(|S|+|Z|)+2
                               \le 6n+2j+2.                    \tag{2}
\]
On each path choose the first part to y and the second to z, in either assignment of those two names. Each resulting y,z passage crosses its two designated marks and has **no** internal visit to S. The n passages are pairwise disjoint except for y,z. Any two therefore form one simple cycle with four independent designations. In the rigid application the marker has both ends in S, and is not used at all. Every crossing can use its whole true physical slot menu simultaneously with the three others. We have not fused the other possible contacts to y or z.

For a concrete arithmetic test in that application, fix one orientation and one real lift of the portions outside the marks on each passage. Let D be the largest number of pairwise internally disjoint marked y,z passages so obtained with at least two designated slots, over all these choices with \(|S|\le j\), setting it to zero when none occur. Equation (2) gives \(A\le 6D+2j+2\). If a path in a chosen family offers an actual dyadic power, including two, choose one. At any one power only one member can do so. Thus for p the top maximum of a rigid node, all but at most \(1+\lfloor\log_2(5p)\rfloor\) members have **no such price**. Indeed every path off the marker costs at most \(5p\) at actual maxima by the ten-cycle argument with edge weights \(p_f\), and equal powers on two members close a forbidden simple cycle. The independent choices on one passage need not be disjoint from other choices on that very passage. Its whole support for the varying links is still private off the two common names.

Equivalently if \(p/t\) stays bounded and k designated links of maximum at least t grow in number, either a fixed positive power of k are incident to one actual site, or a fixed positive power of k many internally disjoint passages with **the same pair of actual outside names** are forced. To see this use \(k\le\Delta_F [K(A+1)^2]^{h+1}\) with h bounded, and then (2). In the latter case even if every variable slot is expensive, only the available two passages at a time can be combined. The result does not show a count for a single high star or an absolute vertex ceiling.

[Controls](marked_cost_only_check.py) and [receipt](marked_cost_only_check.txt) test covering outside a restored cycle, the single-gate cuts, the extension invariant and repeated-label pairs.
