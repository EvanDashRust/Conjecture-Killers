# A second approach to the same vertex forbids a near traversal

2 January 2027 UTC. At a [repeated exterior destination](shared_anchor_return.md) an **actual rerouted path** can turn the old exterior vertex into a site on one of the rails. Only two surviving active ears and a backup link are needed. Neither the order of the two pieces on the new path nor its direction through the second piece has to be prescribed.

## 1. Two pieces on the new path

Work with the simple terminal paths and physical [conventions](shared_anchor_local.md#1-path-and-price-data) there. Let \(P'\) be any such path of price \(m'\). Let L and U be vertex-disjoint intervals on it, of lengths \(D_L,D_U\), respectively. Use three links otherwise off \(P'\).

* The active ears \(a_i b_i\), \(i=1,2\), go from L to U at prices at most \(R_i\). Each keeps all k unit changes in a private bounded network. Include its whole open support.
* The ordinary backup \(hy\) costs w, with h in L. A single allowed chord suffices. Its other end y is in L or U.
* All six tips are distinct. All three open supports are disjoint. Every choice is permitted in the working region. In particular no link uses a forbidden marker.

Read \(P'\) in the direction seeing \(h,a_1,a_2\) in this order in L. We allow the reverse of the originally prescribed direction for this description only. Assume one of the following.

1. On the same piece, the order is \(h,a_1,a_2,y\) in L.
2. On the opposite piece, \(b_2\) is strictly between \(b_1\) and y in U.

Then there is one simple permitted terminal path with k independent unit changes at prices in
\[
                 \boxed{[m'-D_L-D_U,\ m'+R_1+R_2+w].}          \tag{1}
\]
This uses the price of the new path before the last switching step. In particular a small perturbation of the original price in either direction is allowed.

If \(b_1,b_2\) occur in this order along the chosen direction, the two active ears interleave strictly, whether U comes before or after L. Number their four tips in path order. Use the list \(1,3,2,4\), where 1 to 3 and 2 to 4 use the ears and 3 to 2 follows the old portion backward. Keep both outer tails, possibly trivial.

Otherwise U has \(b_2,b_1\) in that order. In case 2 this means \(y,b_2,b_1\). The backup and the first active ear interleave strictly in either piece order. Apply the same four-tip list to them. In case 1 number all six tips in path order. The required lists are

| Order | Links | Traversal |
|---|---|---|
| L before U | \((1,4),(2,6),(3,5)\) | \(1,4,5,3,2,6\) |
| U before L | \((1,5),(2,4),(3,6)\) | \(1,5,4,2,3,6\) |

Again keep the outer tails and follow \(P'\) on the retained joins between successive pairs of links. In every case the omitted intervals between numbered tips are disjoint subintervals of the two pieces. This proves (1). The retained intervals, tips and private open supports give a simple physical path with its two original endpoints. At least one active ear is used, including both contacts of its network. Its k adjustments can be made with the other choices fixed. Restore the initial direction of the test if necessary.

## 2. Application at an old matching

Take a matching of the [rank calculation](shared_anchor_rank.md#1-physical-data-and-rank) on old rails A,B of lengths at most \(d=\eta m/100\), with all active prices at most d. Let two ordinary links of cost at most d go to the **same actual exterior h** from x and y on the rails, at ranks i and j. Suppose \(i\ne j\). Use x as the landing of the first link and interchange the names of the rails if needed, so x is on A. For either relative rank order consider the matched indices
\[
                        \min(i,j)+2,\ldots,\max(i,j).
\]
There are \(|i-j|-1\) of them. Their two tips are strictly between the two stations in their respective rank directions, allowing for a possible equality with a tip at the smaller rank. More precisely, when \(i<j\) the A tips come strictly after x in the A direction, and the tips on the rail containing y come strictly before y there. When \(i>j\) reverse both directions in this sentence.

Suppose there is a simple permitted \(P'\) through the first link, with \(|m'-m|\le\eta m/2\). Require the following survival for two of these indices, numbered locally 1 and 2 from x toward the rank of y.

* Starting from h in one direction of \(P'\), retain the first piece through \(a_1,a_2\) and also through y if on A. The cost from h through these sites is at most \(2d\). In particular one may take the first link from h to x and the old A portion from there, dropping all of A before that arrival. The approach between h and the retained A portion can itself be shortened or replaced under the same bound.
* On a disjoint piece of \(P'\) of length at most d retain \(b_1,b_2\), and if y is on B retain it there with \(b_2\) between \(b_1\) and y. Keeping that stretch of B in **either direction** suffices. When y is on A there is no order condition on the two B tips.
* The two active open supports and the open backup \(hy\) miss \(P'\) and one another, with the same true tips and allowed options as before.

The pieces need not be adjacent on \(P'\). The three conditions also make sense without specifying a first link once the stated approach from h exists. By (1) there is a useful activation within \([m-\eta m,m+\eta m]\) since both the possible loss and the added toll at the last switch are at most \(3d\). Thus a denial rules out this \(P'\).

For example a rank separation of 15 gives at least 14 candidates. One may lose all but two to interference or deletion if both pieces still survive as above. In checking the open supports, the [angular separation](shared_anchor_matching.md#2-no-short-connection-between-two-open-supports) already implies that each off-P leg of price at most d, including either link to h, can meet at most one internal active support. A direct chord has no such contact. Open privacy of the **backup** from the rest of \(P'\) still needs a check. We do not infer a compatible \(P'\) just from the original matching.

## 3. Why the opposite end needs a side check

When \(b_2,b_1\) occur in that order and **y comes after both**, the three links can be strictly nested. The claim without a side condition on y is false for this switching problem alone. Take a path \(0,\ldots,100\), with \(h=0,a_1=1,a_2=2,b_2=98,b_1=99,y=100\). Add the chord \(0,100\) and at each of the pairs \((1,99),(2,98)\) add internally private paths of lengths two and three. This permits one unit change at each pair. Every simple 0-to-100 path using a new link has length at most seven. Indeed a path using one cannot traverse the long middle from 2 to 98 in either direction. Forward uses the only simple old prefix to 2 and suffix from 98 unless it first crossed over or goes back to the other side. Either such excursion would reuse 1 or 99. In reverse the only first crossing to reach 98 without using 2 goes through 99 and then both 0 and 99 are already used, blocking the end. Removing the middle leaves at most four old steps and a single crossing on a 0-to-100 path, since crossing with the chord itself forces the entire path. This is a fixture for the local path claim without the order guard. It has no ambient minimum-degree or forbidden-cycle assumptions.

[Finite checks](shared_anchor_landing_check.py) and [receipt](shared_anchor_landing_check.txt) cover piece orders, shortening the approach, direct backup chords, both directions of the old ranks, trivial outer tails, and the failing layout above.
