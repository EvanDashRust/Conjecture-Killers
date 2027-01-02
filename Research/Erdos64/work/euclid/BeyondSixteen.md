# A smaller comparison with every dyadic at least thirty-two

2 January 2027 UTC. This concerns the growing **augmented bare** subbank of Vivian 934. The comparisons from [PortRing](PortRing.md) alone can have unavoidable 16-cycles, even apart from the original degree problem. Here additional removal of cubic sites changes which ports must be repaired. A different correction is needed according to the actual degree of the diagonal foot.

## 1. Result and normalization

Let H be a vertex-minimal one-defect graph with no edge joining two vertices of degree at least four. Take m disjoint actual augmented bare bases as in [ClosedBases §1](ClosedBases.md#1-statement), using the same hubs s,y. Fix any even integer \(t\ge6\). If \(m\ge256(t+512)\), a simple strictly smaller admissible comparison exists, reducing the order by at least t, with **no cycles of lengths 4, 8 or 16**. Its compulsory dyadic therefore has length at least 32. In fact one can apply the indicated construction to any t indices in one of the resulting sublists.

This is a finite implication, using a small exact route calculation in §§3–4. It is independent of all large-order geometry and signed estimates. The reduced representative must carry the stipulated bases in the first place. This result neither bounds m nor lifts an arbitrary longer witness.

Use the original coordinates \(p=0,a_1=1,\ldots,a_7=7,c=8,w=9,v=10,b=11\). Hubs s and y have names 12 and 13 in local computations. Drop the exceptional indices of ClosedBases, including any closure containing the actual defect. Select at least \((m-2)/7\) indices whose initial bases are at distance at least 21 off the two hubs. Reserve three unaffected arms for hub degrees. Discard also any selected index whose base meets the open part of **any** actual s,y path of price eight. There is at most one such index: two such paths at different indices would miss each other off the hubs by the separation, and close to sixteen. One path cannot visit two indices. Prices one and two between s,y are impossible by the spare prices three and six.

Use the actual paths from w to a hub of price three otherwise missing the original bare pentagon and the other hub. Their two open sites also miss the whole augmented base, since w has no chord to the eight-step extension and the hub has no other neighbor there, by ClosedBases. Record whether neither hub, just s, just y, or both hubs are so reachable. Keep a largest class, reflecting p,c and s,y throughout if needed. Write k for the number of these three-edge legs chosen per base, one for each available hub.

If \(k=2\) the two chosen legs are internally disjoint. A common neighbor of both hubs is impossible. A common first neighbor of w would otherwise give a four-step s,y path, excluded by a spare twelve. A first site of one leg cannot be the penultimate site of the other, since this gives a two-step w-to-hub path closing with price six in the old exterior. The exterior six uses the other hub and an intact arm selected away from the two-step path. Different bases' legs are entirely separate off the hubs by distance 21.

The remaining proof uses a finite number of further selections. The arithmetic is given in §7. In each comparison G denotes the old graph after the specified vertices have been deleted and **before** inserting the repair edges.

## 2. No short foot leg

When \(k=0\), delete v,b at each selected index, and use a ring of t indices with matching edges joining only like ports p,p and c,c. Alternate the order of p,c around the even ring. Degrees and the absence of squares and octagons follow from PortRing.

Every path from a surviving selected port to the first hub reached costs at least seven. Indeed the four-edge lower bound of PortRing holds. For price four a visit to the other port is impossible by that same lower bound. A last visit to w would require a three-edge leg, by the lower bound of three at w. A direct exterior price four to the far hub would close with an old four, and to the near hub would give a genuine s,y price eight via the old four to the far hub. For p the near hub is s. For c it is y.

For any such first-hub leg, even visiting other sites of its own cell, the old approaches via v,b remain disjoint from its interior because v,b were deleted. At the near hub a cost five gives an s,y eight using the far approach of length three. A cost six closes with the near approach of two. A cost seven gives an s,y ten, excluded by a spare six. At the far hub five closes with the old three, six makes an s,y eight and eight makes an s,y ten. Thus through price eight a near approach costs eight and a far one seven, if present.

A cross-index return in G costs at least fourteen. A sixteen-cycle must use just one new edge by PortRing §2. Its old return of length fifteen cannot avoid both hubs. It cannot visit both, since that costs at least \(7+3+7\). With one hub the two like ports have the same near or far status, so their costs cannot sum to fifteen. This disposes of \(k=0\).

## 3. One common list of physical short arcs

For \(k=1,2\), enlarge the literal twelve-site base by the route \(9,14,15,s\), and if \(k=2\) also \(9,16,17,y\). Call this the motif, including its two hubs for naming purposes. The ordinary sites of different motifs are disjoint, within two steps of their bases off the hubs. The literal s,y price set is
\[
                           R=\{3,6,7,12,14,15\}.
\]
All these prices are available in any spare motif, and no two sum to a power. In particular **no** s,y path of length nine exists while this list is large: use a disjoint seven. A different spare motif can be used for each test.

For two different motif sites i,j, excluding the pair of hubs and the saturated v,b, consider an extra arc of length \(1\le d\le15\) with no internal motif site. It can be a chord. An old literal edge is already listed separately. Test the literal motif plus just this arc with fresh open sites as follows.

1. Exclude a duplicate edge and a two-step p,w or c,w arc (the base is bare).
2. Exclude any old i,j path of price l with \(d+l\) dyadic.
3. Take the s,y price menu S in the one-arc graph. Exclude \(S+R\) hitting a power, using one other untouched motif missing the entire path.
4. For \(d\le8\), and also for every d when **neither endpoint is a hub**, require \(S+S\) to miss the powers.

Step 4 needs the following explicit deletion. For each triple \((i,j,d)\) failing that test there is at most one index admitting it. Indeed every open site of that arc is within nine steps off both hubs of its own initial base. For two ordinary endpoints use distance at most seven to one endpoint and then at most two to the base. For a hub endpoint and \(d\le8\), approach only from the ordinary end. Thus two realizations at different indices have disjoint open supports including the rest of their motifs, by separation. Their two s,y paths with the offending prices close to a true power, even if the two choices are incompatible inside one copy. Discard such indices, at cost at most \(15\binom{18}{2}=2295\). For arcs at a hub beyond eight we do not use this argument. Step 3 has a spare since the motifs are disjoint off the hubs and an arc has at most sixteen sites.

There is one joint restriction at \(k=1\). A price-two arc from 4 to 9 and a price-five arc from 3 to s cannot both occur. If the latter meets the sole open site of the former, the prefix from 3 and the edge to 9 give a 3,9 arc of price at most five, whereas the tests above allow only 13 and 14 through fifteen. If disjoint, use the following s,y path, writing \(\leadsto\) for the two indicated arcs:
\[
                   s\leadsto3,2,1,0,9\leadsto4,5,6,7,8,11,y .
\]
Its price is seventeen. Close with a spare fifteen to get 32. Thus in this case select a group with the first arc absent or one with the second absent before using the corresponding row below.

## 4. The finite return table

When computing a leg to a first hub, stop upon reaching either hub. When computing a local ordinary distance in this table avoid both hubs. For fixed deletions list every remaining literal edge at price one and every allowed extra arc of §3. Remove extra arcs incident to any vertex whose whole star is already prescribed by its **original** cubic degree. In the one-leg case exclude the extra 9,y arc at price three by choice of case. For the joint test of §3 exclude the chosen missing arc. Enumerate simple sequences of remaining motif sites with these lengths. This is an upper set of possibilities. A true path splits this way at all its visits to the motif. The calculation allows incompatible extra arcs, so uses only necessary conditions. Open sites of extra arcs may go anywhere off this motif, but do not visit either hub.

Here are the resulting upper sets needed. An empty entry means no price through the given cap.

| Sites deleted | Additional known cubic sites | Start | To s | To y | Cap |
|---|---|---|---|---|---:|
| v,b | w and the tested port, \(k=1\) | p or c | 4,8,10 | empty | 11 |
| v,b,p,c | p,c, either \(k=2\) or no price-five 3,s arc | 1 or 7 | 8 | 8 | 8 |
| v,b,p,c | p,c, \(k=1\) and no price-two 4,9 arc | 1 or 7 | 7 | 7 | 8 |
| v,b,p,c | p,c, either choice as above | w | 3,11 | 3,11 | 12 |
| v,b,p,c,w | p,c,w, \(k=1\) | 1 or 7 | 7 | 7 | 8 |
| v,b,p,c,w | p,c,w, \(k=1\) | 14 | 2,10 | 10 | 12 |

After deletion of v,b,p,c the 1,7 distance off the hubs is at least six and each of these ends is at distance at least five from w. After also deleting cubic w the 1,7 distance remains at least six and the distances to 14 from both ends are at least eight. These bounds include all ordinary returns that leave and reenter the literal motif. For ends in different selected motifs any path avoiding the hubs costs at least seventeen, since each site is within two of its respective initial base in the original graph off the hubs.

[foot_costs.py](foot_costs.py) implements the explicit arc and sequence rule. [check_foot_costs.py](check_foot_costs.py) independently enumerates the elementary route lengths, first with a dummy on a possible extra arc and then by adding price sets on each simple path of the permitted graph. The [receipt](check_foot_costs.txt) covers 3,135 arc tests and 46 short-route rows. No test of two arbitrarily chosen arcs on a single path is used to prove a positive realization.

## 5. A high port, or two cubic ports

The existence of the original eight-step extension means p,c have degree at least three. If both have degree at least four, deleting v,b alone in that cell leaves both ports and both hubs full, directly impossible by minimality. If exactly one is high, w is cubic by edge reduction, so \(k=1\). Delete v,b at the selected indices, pairing the **one cubic port** per index by a matching between cells. The high port tolerates its loss. The first row of §4 shows that each path between two such cubic ports has price at least eight and cannot have price fifteen. For price fifteen the only possibilities would use two legs through eleven, hence only s and two even prices. The intervening old portions between different matching edges therefore cost at least eight each. One new edge cannot close to a short power, and two already cost at least eighteen. This settles the high-port case.

Now take both p,c cubic. Delete them together with v,b. The only losses apart from the hubs are one edge at each of 1 and 7 and two at w. At each selected index put \(L=1,\ R'=7\) for these new ends. Arrange the t indices cyclically. Insert one new edge from \(R'\) at each to L at the next. Call these the first matching. Its ends are all distinct. The following choices at w are separate.

* If w has degree at least five in H, nothing more is needed.
* If w has degree four, restore its third remaining incidence by a second matching on the w sites, pairing antipodal indices in the cyclic order. In particular no pair in this matching is consecutive in the first.
* If w has degree three, \(k=1\). Delete w too. Only site 14 loses one additional incidence, since w had exactly the three neighbors p,c,14. Join all these sites 14 to **one new vertex**. It has degree t and each of them regains its lost incidence.

Use one choice throughout the selected group. All new inter-index edges are absent before insertion, by ordinary separation. The placements are simple, the ordinary degrees are preserved or remain at least three except possibly the original single defect, and the original hubs remain full. The reduction in order is at least t.

## 6. All small cycles in this comparison

Consider first cycles using just the first matching as new edges. Each path in G between different indices' L or \(R'\) sites costs at least fourteen and cannot cost fifteen. Indeed any such price through fifteen has to use a hub, and both hubs would cost at least \(7+3+7\). At one hub, §4 permits only two sevens or two eights in this range because we selected a common row. A same-index return costs at least six even allowing a hub. With one new edge the required short power is therefore impossible. With at least two and at least one cross-index return the cost is at least \(2+14+6\). With no cross-index return one must use the whole ring, of cost at least \(7t\).

For a cycle using only the second matching as new edges, every intervening w-to-w price through fifteen lies in
\[
                \{6,14\}\ \cup\
           \{6+h: h\ge3,\ h\ne9\}
\]
by §4 and the s,y price-nine exclusion. One new edge cannot close to four, eight or sixteen. With two matching edges a sixteen would need two returns totaling fourteen, hence a seven or an eight among them, both absent. With three matching edges the minimum already exceeds sixteen.

In the other repair, a cycle using just the new vertex requires a return between **different** sites 14. It cannot cost 2, 6 or 14. If both hubs are visited this costs at least \(2+3+10\), using the distinction of the two hub columns in the last row. With one hub, two prices from the same column cannot sum to any of these targets. With no hub the separation suffices.

Finally let both repairs be used. In the version with the new vertex, each of the two transitions between a site 14 and a first-matching end costs at least eight by §4 or by a visit to a hub, and the new edges add more. In the version with two matchings, at least two intervening G paths run between a w and an L or \(R'\). Each costs at least five, and at different indices at least ten (via a hub at least \(3+7\)). A third intervening path of any kind costs at least five. Hence three or more new edges imply length at least eighteen. With only two, at least one transition has different indices since an antipodal pair is not consecutive, giving length at least \(5+10+2=17\). Every cycle with no repair edge is an original cycle. This proves the assertion about all powers through sixteen.

## 7. Quantifiers, limits and a control

The initial deletion and distance selection leave at least \((m-2)/7-4\) indices after reserving arms and the s,y eight exception. Choose a largest of the four leg types, then in the positive-leg case discard at most 2,295 indices as in §3. A spare for §3 is available even if subsequently discarded. At most eight further classes suffice: which port is high if any, or w of degree three, four, or at least five with either missing-arc choice when needed. The bound of §1 leaves at least t indices in one class even with that slack. Every discarded local path must have been impossible in the **original** graph or after exactly the stated vertex deletions. No premise about the still unknown cycles in the smaller comparison enters these deletions.

For a control take arbitrarily many copies of the two-leg motif sharing exactly s,y. The displayed s,y prices and the individual cycle test in the checker prove this graph dyadic-free. Yet each inter-index matching edge of the old PortRing construction closes to sixteen via the four-step access on each side through w and a spare seven between the hubs. A turn at a new cubic vertex closes the same way with a spare six. Three unchanged copies suffice for choosing any of these reserves. This model lacks full degrees on the open extra paths. It shows why retaining the original ports in both of those comparisons cannot be justified by geometry alone.

The present result requires a large bank of the actual eight-step extensions. The bounded-augmentation and collared cases are distinct. At thirty-two one may have several cross-index returns or visits to both hubs. The test does not assert that such a longer witness has a simple old lift.
