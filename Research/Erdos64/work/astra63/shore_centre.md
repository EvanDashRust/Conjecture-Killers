# What remains at a possible center of the shore forest

Use the finite one-defect minimum and degree tie-break of [the shore forest reduction](shore_forest.md). Assume q is the bivalent and x is **any** site of degree at least five. There is no prescribed marked set here. This gives an exact reduction to a rooted central block with a family of two-terminal arms, and comparisons involving all actual returns of that block. All prices count physical edges.

## The central block

Let \(J=H-x\). It is connected. The vertex q belongs to a unique block R of J. Indeed q is not adjacent to x by its cubic neighbors. If q were a cutvertex of J, there could be at most two components of \(J-q\). Each would have at most two incidences to x by the two-boundary test in [the reduction](shore_forest.md#the-ambient-minimum-and-two-boundary-sites), contrary to \(d_H(x)\ge5\). The two edges at q thus belong to a nonbridge block.

Each cutvertex y of J has just one component S of \(J-y\) away from q. To see this, take S first to be the **union** of all such components. Each component touches both x and y by 2-connectivity of H. The only outside neighbors of S in H are x and y. Write a and b for their respective numbers of contacts in S. Both are at most two. If there were two components, each would have one contact with each pole. If y were high, deleting either component leaves it and x at least cubic, impossible. Otherwise y is cubic with two contacts in S and just one remaining edge to the q side. In particular xy is absent. The graph on S and x,y has both poles bivalent and the rest full, with exactly that additional edge at y to the exterior at x. Apply [moving a unit](shore_forest.md#moving-a-unit-from-the-far-end), a contradiction.

Here is the full rule for any cutvertex y at which \(a=2\).

* If \(b=1\), let v be the single neighbor of y in S. Take S with x and omit y. Its only possible bivalents are x and v and both must be bivalent by N. Thus v is cubic in H. This is the moving-unit configuration with far edge \(vy\), impossible. If the exterior site y is high, one can instead use the deletion case of that argument directly.
* If \(b=2\) and y is cubic, its only remaining incidence is an edge to the q side. Again use the moving-unit configuration on S with x and y. If y has degree at least five, delete S as both poles retain at least three incidences. Thus y has degree exactly four and does not meet x.

Consequently every double-contact cutvertex is a degree-four site with two edges on each side.

Consider the cutvertices in R. Each has at least two incidences in R. No such site can meet x, since it would be high and adjacent to x. Each has **exactly two** incidences in R, since otherwise removing its S would leave it and x at least cubic. The remaining sites of R adjacent to x are cubic in H by high-site independence. They too are bivalent in R. Thus the complete list of bivalents of R is q together with distinct sites \(y_i\), one per arm described next. Every other vertex is full in R.

## The arms and their prices

A bare arm is an edge \(xy_i\) to a noncutvertex of R. At each cutvertex \(y_i\) of R use the full graph on its corresponding S with x and \(y_i\) as an arm. These are all the edges and vertices of H apart from R and x. Arm interiors are pairwise disjoint, have no attachments other than their two ends, and are disjoint from R. The number k of arms is at least three since each uses at most two of the incidences at x.

Every nonbare arm consists of a chain of nonbridge blocks and bridges between the two endpoints. In its own arm x and \(y_i\) have degree one or two. All other sites are full, so an off-chain branch would disconnect H at its attachment. Every nonbridge block has both ports bivalent by N, all its other sites full. Two successive bridges would create a bivalent interior site. A nonbare arm must have a nonbridge block, since a longer path alone has an interior bivalent.

When the arm uses two incidences at x, it also uses two at \(y_i\), and **every join in the chain is an identification**. Indeed this arm is a body between two high poles as in the preceding reduction. In this case the arm interior is a maximal such body with x as an endpoint. A larger one containing the given open S would have to include \(y_i\). Its other pole would then separate \(y_i\) from q in J, impossible since they both belong to R. In checking this, q cannot be either boundary pole, and if \(y_i\) remained outside the larger set, its boundary would be the same two sites, forcing the connected larger set to stay in the same component of \(J-y_i\).

Conversely every minimal shore incident to x sits inside such a double-contact arm. For the other pole v of the shore, the open body is the component of \(J-v\) off q. Follow the chain of cutvertices toward R. Every off-q side containing this body has already used two x-contacts, and can use no more. All its intervening cutvertices have the double-contact rule. There is no additional side branch in the block chain on the way to R. Indeed any such branch would need a further incidence to x. At its initial end the completed shore is 3-connected, so removing x from that completion leaves a 2-connected block. No unknown exterior route is being substituted in this description.

Write \(A_i\) for the set of x,\(y_i\) path prices in the arm, and \(P_{ij}\) for the simple \(y_i,y_j\) path prices within R. Set \(y_0=q\) when required. A bare arm has \(A_i=\{1\}\). A nonbare arm has price set equal to the sum of its block prices plus its number of bridges. For every i and every different j among the original arms,
\[
               (A_i+P_{ij}+A_j)\cap\mathcal D=\varnothing,
               \qquad \mathcal D=\{4,8,16,\ldots\}.                 \tag{1}
\]
Indeed the choices have disjoint interiors and the R path is free to visit other arm labels. Conversely every simple cycle of H lies in R, lies in one arm, or is of this form. Any cycle leaving R for an arm must get to x and leave by a different arm. It cannot return to x again. This accounts also for cycles internal to an arm that pass through x.

Thus a candidate branched component of minimal shores does not sit over an arbitrary disconnected exterior. It has a single 2-connected exterior R carrying the defect and all the arm contacts. The corresponding chains at a branch center have no unit shift available.

## Simultaneous price constraints on the real exterior

One can test the reduced description without enlarging or projecting R. Call \(I\ne\varnothing\) a chosen subset of the double-contact arms. Shorten each \(i\in I\) to price \(c_i=0\) or 1, independently. Give q a new arm of unit price and leave all other arms unchanged. Write \(B_i=\{c_i\}\) for the shortened arms, \(B_0=\{1\}\) and \(B_i=A_i\) elsewhere. Define an ordinary graph on the \(k+1\) labels by putting an edge ij when
\[
       (B_i+P_{ij}+B_j)\cap\mathcal D
                         \ne\varnothing .                         \tag{2}
\]
Then **no one label covers its edges**. Equivalently there are two vertex-disjoint edges or a triangle. The disjointness refers only to labels. The individual R paths need not be disjoint.

First note a physical separation. A double-contact arm has both ends bivalent in the arm. Joining them to one fresh bivalent site forces a path of length \(D-2\) between them, since the new graph omits at least q and both its neighbors from H before the addition, and all its other sites are full. Thus no two-edge outside return exists. In particular \(y_i\) for a double arm i cannot be adjacent in R to a bare label. For two double arms take their union at x. It has the two outer labels bivalent and the same order slack. Thus two different double-arm labels have no common R neighbor. These are instances of [the global contraction test](shore_contraction.md).

To prove the assertion, omit any one label's entire arm. Use one hub h with the remaining k arms, identifying a price-zero label with h, joining a unit label by an edge to h and keeping each other retained arm with its original attachment at h. The order is strictly below N. The nonempty I guarantees some old body is lost even if the omitted label is in I, and a zero identification only saves additional sites. No extra hub beyond the former x is needed. The omitted R label is bivalent. Every other unmerged label has degree at least three and h has degree at least k when connections are simple. A zero label was high in H, so all zero labels are mutually nonadjacent in R. Two zero labels have no common R neighbor by the physical separation. A zero label cannot be adjacent in R to a unit label. This uses the same separation at a bare label, independence of high sites at another shortened arm, and the cubic neighbors of q at the extra unit arm. Thus there is neither a loop nor a duplicate edge from the identification. Interior arm vertices are unchanged and private.

A dyadic is forced by N. Since R and the old arms had none internally, the cycle must visit h. Removing h exposes an R passage between two distinct active labels with the corresponding arm prices. An incidence in R from a merged label means the cost-zero arm at that label. If the two incidences at h came from the same label, the cycle would be confined to one old arm or would lift in R alone. Otherwise one obtains (2). In this latter case the passage also avoids every third label still identified with h. The path sets in (2) are unrestricted because the omitted label varies. The elementary alternative follows since a pairwise intersecting edge family in a simple graph with no common vertex contains a triangle.

In particular shorten **just one** double-contact arm i. By (1) every edge of (2) touches i or 0. If the price test on \(i,0\) fails, the two disjoint edges alternative is compulsory, with distinct old recipients of an i-edge and a q-edge. If it succeeds, the only triangle alternative uses i,0 and one other label. These are simultaneous constraints for either price choice, separate witnesses allowed.

In particular, if all arms are double-contact or bare, change all double-contact arms to ordinary edges. The simple R paths of length \(D-2\) between its bivalents now give two disjoint label pairs or a triangle of label pairs.

## Further strict comparisons with no zero identifications

One can replace the arms in the previous comparison by any old nonbare arms, copied on disjoint interiors and reversed if desired, and use single edges in other slots. Give q a slot as well. Require the sum of **all** new interior orders, before any omission, to be strictly below the old sum. Then (2) with the resulting prices, using only \(\mathcal D\), again has no one-site cover. In fact there is enough order saving for every omission. Degrees at the hub and retained contacts are adequate regardless of which end of a copied arm had one or two incidences. The same cycle proof applies literally. This test is at order N, with no bound on the number or sizes of the donors beyond the stated total.

A still more general test omits the q slot, retains all k original labels and assigns a direct edge or a private full two-terminal graph of minimum internal degree three to each, with at least one incidence at each endpoint. The graph used for the slot itself must be simple, dyadic-free, and distinct from the others except at h and its own R contact. If the total number of internal sites decreases, some pair sum must hit \(\mathcal D\), since q is the only bivalent. A shortest-price donor alone does not preserve every pair sum. The unresolved point is to select a strictly cheaper assignment avoiding all hits, or use the hits to close a cycle in the original graph.
