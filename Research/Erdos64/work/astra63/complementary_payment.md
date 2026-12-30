# Total price by complementary parity repair

30 December 2026 UTC. This strengthens [free-label payment](free_label_payment.md) and [the hard girth bound](even_girth_payment.md). It counts the **sum of prices across all scales** after one exceptional set. There is no bin width to choose, and no logarithmic summation.

## 1. The common parity operation

Let F be an even subgraph with support A and m edges. Take outside paths with ends in A or at additional labels, with disjoint open interiors missing all of A and the labels. Use no F edges and no repeated physical edges. Project an end on A to its old connected component, an end off A to its own actual label. Loops and repeated projected edges are allowed.

For every even subset J of the projection there are **two** ways of retaining old edges and adding all the paths of J to obtain an even graph. The two old edge sets partition \(E(F)\). Indeed, on each old component the list of actual endpoints used an odd number of times has even order. In a spanning tree take an edge subset with exactly that boundary, using leaf removal. The complement of the selected edges in that component has the same odd boundary because F was even. Every external label has even incidence already.

In a projection with v incident vertices and t components containing edges, at most \(v-t\) paths need be discarded to obtain an even subset of all paths. Take the odd-degree repair in a spanning forest of the projection and discard its selected edges. The prices of the original paths are arbitrary. If one wishes an exception only by count, dropping that many **largest** prices never gives a larger remaining sum.

## 2. Hard girth

For the maximum-edge even subgraph of girth at least L use any such family of path prices at least \(\lceil L/2\rceil\). Endpoint multiplicity is unrestricted. Both comparisons in §1 still have girth at least L. Each new simple cycle either uses at least two whole paths, or uses one with both ends in A and a complementary F path at least as long, by [the single-ear comparison](even_girth_payment.md#1-a-single-arm-and-a-repeated-site).

Thus for any even projected subset J,
\[
                              2\sum_{i\in J}p_i\le m .             \tag{1}
\]
This follows by summing the two maximality inequalities. Restrict m on the right to the touched old components by keeping the others intact. With k old components and h exterior labels the total after at most \(k+h-1\) exceptions is at most \(m/2\) for a nonempty family. This is valid for all contacts repeated at one occupied site, without counting that site as an extra label. A repeated contact in the projection does not require a simple physical turn through the same site several times. These are even edge sets, each splitting into edge-disjoint simple physical cycles.

## 3. A penalty and free labels

Take the [free-label optimizer](free_label_payment.md#1-objective-and-the-number-of-free-labels), maximizing
\[
 W_H(F)=m-\lambda P_H(F),\qquad
 P_H(F)=c_H(F)+\sum_{z\notin H}(\deg_F(z)/2-1)_+ ,
\]
where \(c_H\) counts nonempty components avoiding H. Write h for the number of H labels, occupied or not. Optionally optimize H jointly with a fee \(\beta\) per additional site beyond a prescribed initial set. Allow a further set Q of q true labels for a comparison, using \(Q=\varnothing\) unless the fee optimization is in force. Put \(H'=H\cup Q\).

Each new path must now have at least one end in \(H'\). Require all endpoints outside \(H'\) to be distinct, but allow unrestricted reuse in \(H'\). Keep the physical separation in §1. There is **no restriction on prices**, even at a reused occupied site. The conclusion is
\[
         \sum_{i\in J}p_i\le \tfrac12 W_H(F)+\beta q              \tag{2}
\]
for every even projection J. Consequently one may keep all but at most \(h+q+c_H(F)-1\) paths at this same total price in any nonempty bank. Indeed the old components meeting \(H'\), together with the off-F labels, use at most \(h+q\) projected nodes. The remaining components number at most \(c_H(F)\).

### Paying the two penalties together

Write \(F_1,F_2\) for the results in §1. We claim
\[
             P_{H'}(F_1)+P_{H'}(F_2)\le P_{H'}(F)\le P_H(F).     \tag{3}
\]
At each ordinary old site \(z\notin H'\) the old degree is \(2r\), \(r\ge1\). If z receives a new endpoint, its two final degrees are both positive and sum to \(2r+2\), so the total excess is \(r-1\). If it receives no endpoint, the sum is \(2r\). The total excess then equals \(r-1\) minus one when both final degrees are positive, and equals \(r-1\) otherwise. Call the former sites saved. New open interior sites are bivalent in both comparisons.

To count free components of the two graphs, color the old edges by which comparison keeps them. Inside each nonempty old component use a node for every connected edge component of one color. Join the two nodes at each site incident with both colors. This auxiliary multigraph is connected since the old component was connected. Mark a node if it contains an \(H'\) site or a new endpoint. A component of a comparison avoiding \(H'\) uses no added path, since every added path reaches \(H'\). Such components are exactly the unmarked nodes. At any auxiliary edge touching an unmarked node its site is saved. If some node is marked, orient a spanning tree toward it. One different saved site is charged for every unmarked node at its outgoing tree edge. If none is marked the same test pays all but one node, and the original component avoided \(H'\). Thus the saved sites plus \(c_{H'}(F)\) pay both new component counts, proving (3).

The two new edge counts sum to \(m+2\sum_{i\in J}p_i\). By (3) their combined \(W_{H'}\) is at least \(W_H(F)+2\sum_{i\in J}p_i\). Each comparison has value at most \(W_H(F)+\beta q\) before fees by optimality. This proves (2). Equivalently one may sum the original scores only over the touched components in (2).

## 4. Regimes and limits

For a joint optimizer with \(\beta h=o(m)\) as in [the fee choice](free_label_payment.md#4-choosing-a-small-budget-for-additional-labels), take \(q=O(h)\). The promotion term is \(o(m)\) once across the selected family. For example, if \(\lambda\to\infty\), then with at most \(o(m)\) exceptions all the selected prices together cost at most \(m/2+o(m)\). This remains true when individual labels are very highly reused on old cycles.

When \(\beta<\lambda\), every joint optimum is especially simple. A charged component avoiding H could have one of its sites added to H, saving at least \(\lambda\) for a fee \(\beta\). Likewise a site of degree at least four outside H could be made free. Hence \(P_H(F)=0\). All edges belong to sectors between H sites with non-H interiors bivalent. This fee regime can be used in the [concentrated case](degree_regimes.md#2-optimizers-after-this-separation) by choosing \(\lambda\to\infty\) first and the fees sufficiently slowly. It cannot simply be imposed on the different fee choice used for uniformly integrable degrees.

The terms in (1) and (2) only bound outside paths. Previously occupied interiors cannot be reassigned as new arms. The active labels of the prescribed source in [the transfer from occupied hubs](occupied_even_transfer.md) are chosen for that source and need not already be free in this optimization. A term of size \(\beta q\) is significant when the contacts have not been priced in advance. Nothing here establishes an absolute circumference bound.

## 5. A sector test even without an end in H

In the free-label optimization, break ties for F with H fixed by minimizing the number of F incidences at H. Take a family of outside paths with distinct ends on interiors of H,H sectors, one sector at each tip and **different** sectors at the two tips of a path. Here a sector has ends in H (possibly equal), all other sites bivalent in F and outside H. Require the paths to avoid \(A\cup H\) internally and have disjoint open interiors. At each tip use either sector tail toward H and call its length the local cost. For example use the nearer end.

Call a record expensive when its price is **at least** the sum of its two local costs. Then the graph of expensive records on sector names has graphic rank at most \(h-1\) when \(h>0\). In particular all expensive records together use at most \(2h-2\) sectors. This bounds the number of different touched sectors, not the number of records within one pair.

Take any forest in the sector graph. Project its records as edges between their two actual chosen H ends. If this projection has a circuit, add the indicated outside paths and remove the symmetric difference of their chosen tails. The support is even. Every used tip loses one old edge and gains one, since parity demands an odd number removed at a bivalent. No other non-H degree increases above two. The removed length is at most the sum of the local costs. There is no newly created H-free component. Indeed any such component using a new path would be a cycle, since away from H these sectors and the added open paths have maximum degree two. Its new paths would give a nonempty closed trail in the chosen forest. An untouched remaining portion of a modified sector alone cannot form a new component missing H. This proves that the penalty does not increase. Moreover a leaf of the selected subforest loses an incidence at H, since there is just one selected tail on that sector. No new incidence is added there. This violates maximality or the tie-break. Thus the projection is a forest, proving the count. This argument works equally for every independently selected, physically private support for a record.

One variant concerns arms from **different** short sectors of length at most r to a set J of labels **off \(A\cup H\)**, the arms of price greater than r with distinct starts and private interiors off \(A\cup H\cup J\). At each J site receiving two or more choose one pair of arriving arms. Their concatenations form expensive paths on a matching of old sectors. Thus at most \(h-1\) J sites see two or more. In the joint optimization with \(\beta h=o(m)\), promote those sites. To count all arms there, erase one tail at each start and project to the removed H end and the receiving label. Every even subset gains at least one per path before promotion. Thus there are \(o(m)\) nonbridges and \(O(h)\) bridges. In particular if \(|J|=o(m)\) then the whole family has size \(o(m)\). This last argument cannot pair two arrivals through an old occupied vertex as if it were exterior.

[Finite controls](check_complementary_payment.py) and [receipt](check_complementary_payment.txt) verify the two simultaneous penalty inequalities on 39,751 small parity tests. The [short-sector and anchoring controls](check_free_anchor.py) with [their receipt](check_free_anchor.txt) also test the matching changes of the free-label estimate and parity repair for [occupied labels](occupied_even_transfer.md). The controls are finite checks, not an exhaustive proof of the graph claims.
