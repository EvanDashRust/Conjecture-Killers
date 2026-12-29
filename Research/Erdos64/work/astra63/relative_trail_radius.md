# Relative price accuracy on every trail by retaining regular sites

29 December 2026 UTC. This reduction from a total gap bill preserves independent physical tests. It makes the available radius proportional to the **total reference price of the trail**, even if some gaps are arbitrarily larger than the mean. The number of retained sites can be prescribed up to an absolute factor over a range of scales.

## Inputs and extraction

Two rail orders visit the same \(n\) sites once each. The end sites need not agree. Retain edge identities even for parallel edges. Each old gap is a private physical segment of fixed positive integer price, the total of all old gap prices is at most \(nW\), and \(W\ge\max(2,100b)\), \(b\ge1\). Assume the [independent per-turn construction](GeodesicContacts.md#independent-prices-for-two-passages-through-a-flexible-site). All single choices and every matching of two passages have the four prices per passage
\[
            1\le A,B,C,D\le21b,\qquad B-A+D-C=2
\]
with \(A,C\) of the required color parity. Every choice for one traversal of a perfect matching works independently of every choice for its other traversal. All gap bits are zero. Each prescribed closed trail with these traversals thus lifts to one simple physical cycle under all selected alternatives. Assume all those cycles avoid dyadic lengths.

Choose a power of two \(U\ge8b\), and put \(G=128U\). Assume \(n\ge 10^5 G\). There are
\[
                         \frac{n}{1000G}\le m\le\frac{2n}{G}
\]
retained sites with a common pair of end sites on the two trimmed rails. Use straight traversal through each omitted site on each old rail segment used. This gives each new gap \(e\) an old rank length \(h_e\ge G\), counting old gaps. In particular a new gap contains \(h_e-1\) straight visits. Put the reference charge \((A+C+1)/2\) on every traversal.

With \(w_e\) the sum of old gap prices and straight reference charges on a new gap, we have
\[
 h_e\le w_e\le65W h_e,\qquad
 2(m-1)G\le\sum_e h_e\le2n,\qquad
                 \sum_e w_e\le2nW .                               \tag{1}
\]
For every closed trail in this compressed graph with prescribed traversal choices and reference \(F\) including the turns at retained sites, **every even integer within \(F/(300W)\)** is realized on a simple physical cycle. Here a traversal choice specifies the pair of ports, leaving the four prices usable.

### Regularity and separation

On each rail mark both ends and all interior sites of every interval of \(h\ge1\) old gaps whose price sum exceeds \(64Wh\). Choose such intervals greedily by decreasing length rejecting edge overlap. The lengths of selected intervals over both rails sum to at most \(n/64\). Every rejected interval lies in a threefold dilation of a selected interval of at least its length. A dilated interval with original length \(h\) contains at most \(3h+1\le4h\) sites. Thus fewer than \(n/8\) sites are marked.

Among the unmarked sites greedily pick a maximal set with pairwise rank differences at least \(G\) in both orders. Each selection blocks at most \(4G+1\) sites counting itself. The selected set has size \(m_0\ge n/(6G)\). Retain a pair and the selected sites between those two sites in **both** orders. By the [rectangle count](shallow_tree.md#selecting-an-even-rectangle) some pair retains at least \((m_0-2)/30\) interior sites. Indeed every five selected sites contain a monotone triple, so at least one tenth of triples are monotone. Count those triples by their bounding pair. Reverse one order if necessary.

This proves the size and separation assertions. Every rank interval with an unmarked endpoint has old price sum at most \(64W\) times its length. Its new straight visits cost at most \(22b\) each. The two rails together have at most \(2n\) such visits, giving (1). Even if an omitted site is used on both rails, the two traversals belong to one prescribed straight matching and their alternatives are pairwise compatible.

## Independent centered prices with a linear visit threshold

For any list of \(r\ge512b\) independent traversals with these menus, the prices cover all integers of the baseline parity within \(r/4\) of the sum of their references. To see this, group by the **single difference** \(B-A\). Pair arbitrarily within groups, leaving \(u\le42b+1\) unpaired.

For each pair \(i,j\), one orientation gives \(A_i+C_j\) or \(B_i+D_j=A_i+C_j+2\), the other gives the reversed-index alternatives. Their centers differ from the sum of the two references by opposite quantities of magnitude at most \(21b\). An unpaired traversal uses either \(A\) or \(C\), giving a discrepancy \(-1/2\) plus or minus a quantity of magnitude at most \(21b\). Choose the signs sequentially opposing the accumulated signed part. Thus the total center displacement is at most \(21b+u/2\). The available stride-two progression has radius \((r-u)/2\) and the correct parity. Its guaranteed radius around the reference is at least
\[
                     r/2-u-21b\ge r/4 .
\]

For a closed trail the number of old traversals is \(r=\sum_{e\ {\rm used}} h_e\). Each retained visit is counted separately, including at a site visited twice. All \(r\) alternatives are independent. The old gap bits give overall even parity and \(F\le 66Wr\), proving the relative-radius assertion.

## Rescaling and further restrictions

One can divide all the new **reference** prices by \(U\). The scaled gaps cost at least 128, the scaled turns at most 3, and the total scaled gap bill is at most \(256000mW\). A dyadic \(P\ge4\) within \(F/(300WU)\) of \(F/U\) would produce the actual even dyadic \(UP\), impossible. This works for every trail and every further edge restriction. It is a metric and relative-accuracy conclusion. It does not give integral scaled gaps, scaled physical power links or a new set of four integer turn prices at the scaled sizes.

For any further selection of \(m'\ge2\) common sites and common bounding pair one may again pass straight through all omissions. Formula (1) with \(m'\) in place of \(m\) and the same price conclusions remain valid. In particular the cost of passing all omissions is counted once per old traversal, including a separate charge for each of two traversals of one site. If \(m'\ge\theta m\), the scaled total is at most \(256000m'W/\theta\). No unselected site is being counted as an additional junction in a later trail.

For one new gap alone the same price argument gives a stride-two interval centered to radius at least \((h_e-1)/4\) about \(w_e\) in its required port parity. For the whole-trail test there is no need to round these references, nor to treat the small scaled turn charges as supplying the flexibility by themselves.
