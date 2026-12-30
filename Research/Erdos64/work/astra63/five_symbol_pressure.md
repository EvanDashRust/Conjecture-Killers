# Forced triangles among the five symbols in the balanced one-high case

30 December 2026 UTC. Here the two parts of the bare four-loss graph W have one high site each. Use order at most N. By [the one-high bound](one_high_bare.md) both high degrees are four. Use the normalized row labels and padded column triangles there. The triangles in this note are triangles of **labels**, not three-cycles of the physical bipartite graph.

Fix any pair S of tested symbols from \(1,2,3,4\) and let R be the other three symbols including the anchor 0. Take p to be the indicator of S. Choose scalar control bits so that the four T bits at the deleted high row z are good, meaning weight zero, three or four. This is always possible. With \(p(L)=0\), take both control bits zero and all four entries agree. Otherwise take the T position with zero control coefficient. Among odd tuples its fixed bit can be extended to a word of weight three, since varying the two control bits gives all four odd tuples with this fixed bit. Here L denotes the sole shift.

Use a trim in which all retained T bits agree. Thus the common T label can serve at the high row. With \(p(L)=1\) omit the unique zero entry, and with \(p(L)=0\) simply use the default triple. The evaluation of all labels on p after this substitution agrees with the chosen scalar assignment. In the weight-four case keep **all four** incidences in the physical selection, treating its fourth T label separately at that position.

Let Z be the four low bits at the assignment, and \(w=|Z|\). The projection on the selected B rows uses both contacts at the high column h. At a bivalent column with odd count discard its selected incidence. All other used columns pair their two selected contacts. The resulting graph G is simple and dyadic-free by private doubling. It has total truncated deficit w, including the selected bivalent rows, and at most one vertex of degree above three. In particular \(2\le w\le4\) by the one-free comparison. We count the sites before discarding contacts, retaining even an isolated selected site in this deficit count.

## Required label pairs

Call a pair \(D\subset R\) allowable except for the following possible restriction. When the T tuple has weight four and \(L\ne0\), the two labels used for z are complementary edges in the four-set L. Each crosses from S to R and they use distinct endpoints \(r_1,r_2\) in R. Require \(D\ne\{r_1,r_2\}\). Thus at least two pairs D are allowable, and all three are allowable in the other cases.

For each allowable D there must be an ordinary or padded column triangle on the two symbols of D and one symbol of S. Count columns with multiplicity. In fact at least
\[
                          1+\left\lfloor(4-w)/2\right\rfloor
\]
such columns are needed.

To prove this, every active row label is an edge from S to R. Give the two symbols in S distinct bits and assign the three symbols in R the same bit on D and the opposite bit at the remaining position. Color a row by adding the endpoint bits of its label modulo two. This is well defined even at z because the two possible labels there use opposite bits in S and, when both labels are used, opposite bits in R. At the high column the selected rows have labels from the anchor to the two different symbols of S, so have different colors.

In any other column giving a projected edge the two active labels meet in one symbol and their third label is the pair of other ends. This includes the trimmed position if its T bit is zero, using its padded label. Thus a monochromatic projected edge is possible precisely when those other ends form D. Each such column has one of the stated triangle types and costs at most two in deficit on deleting its projected edge.

If their number were at most \(\lfloor(4-w)/2\rfloor\), deleting these edges would give a bipartite graph with deficit at most four and at most one high site. At least the high-column edge remains. It cannot be the only edge on just two vertices. Indeed G itself would then have had just these two vertices, since all vertices are retained, and by simplicity just that same edge. Both of the high-column neighbors were cubic and would have needed two losses apiece. At most two bivalent columns could have caused losses, each costing just one incidence. Consequently the surviving bipartite graph is not a single edge plus no other sites, and [the deficit and pruning argument](capacity_shores.md#physical-scope-and-degree-slack) applies. By [the strict four-loss test](capacity_rainbow.md) it must have a high in each part, impossible. This proves the asserted count.

When \(L=0\) all row labels are independent of the trim, so the requirements for all S apply to the same labels. In particular all ten edges on the five symbols occur among actual and padded labels. For any pair D choose a tested pair S disjoint from it. The same argument gives a triangle using D. This last observation does not control the lengths of all physical cycles and supplies no existence assertion for the remaining configurations.
