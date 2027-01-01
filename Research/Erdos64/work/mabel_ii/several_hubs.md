# Many exterior hubs on a rail without a pre-existing switch system

1 January 2027 UTC. Written extension of the [switch and hub method](../astra63/macroscopic_switch_arms.md). The changes are the variable-scale single-label obstruction, the construction of a [private interval](reserve.md) on demand, and the treatment of missing labels at arbitrary scales. A true return uses its hub only once.

## 1. Statement

Use a rail of \(O(M)\) physical steps at \(M\to\infty\). Take private arms as in [the interval construction](reserve.md#1-input), at distinct starts, to labels off the whole rail. Here do **not** assume any mates, a cap \(o(M)\), or a bound on the longest path in that construction. Each maximum \(p_i\) tends uniformly to infinity. Put \(r_i=\min(p_i,M)\). Use these assumptions.

1. Every menu has a unit difference and linear excess cardinality \(|A_i|-1\ge c p_i\). Its minimum is \(o(p_i)\). The actual union avoids dyadic simple cycles.
2. At a single label y in any interval of length \(d\to\infty\) just \(o(d)\) starts have \(r_i\le d\), uniformly over these intervals and labels.
3. For every fixed \(\lambda>1\), in **any sublist** there are \(o(M)\) isolated starts. A start i is isolated in that sublist when no other start j there has the same label, \(p_j\le p_i\) and \(|i-j|\le r_i/\lambda\). Here positions are physical rail coordinates.
4. For disjoint closed intervals between same-label starts with different labels between intervals, the sum of the \(r_i\) at the selected ends is \(O(M)\).

Then there are \(o(M)\) starts in all. In particular this applies to high direct slot arms from one logical path to a **second disjoint logical path** in a qualified opening, under the moving-window hypothesis in §7. Repetitions on the second path are unrestricted. The proof uses neither a switch on the original rail nor a fixed palette for the arm costs.

## 2. Many short mates near a regular site

Suppose instead that at least \(\alpha M\) starts are present for fixed \(\alpha>0\). By assumption 3 and a slow diagonal choice one can fix a list A of \(\alpha M-o(M)\) or more starts each with a chosen mate among the original starts with
\[
                 p_j\le p_i,\qquad |i-j|=o(r_i).                 \tag{1}
\]
Discarding a start from A will not erase its original mate.

For sufficiently small fixed \(\xi_0>0\) one may retain a sublist R of size at least \(\alpha M/2\) such that at every \(x\in R\), on **either** side, an interval of w consecutive positions beginning at x and lying on the rail with \(w\ge4p_x\) contains at least \(\xi_0 w\) sites of A with \(p_i\le w\). The condition is empty if \(p_x\) is too large. All rounding of the rail coordinate here uses half-open intervals with integer ends.

Here is the one-sided covering argument. For each failed x take one bad rightward interval of length \(w_x\). Sweep by consecutive slabs. The first slab begins at the first such x and ends at \(x+w_x\). The next slab starts at that end and extends to the largest right endpoint of the witnesses starting in the previous slab. When there is no extension restart at the next unprocessed failed x. Each nonempty slab of length l is covered by a witness of length at least l (the first witness or the preceding farthest reach). Thus at most \(\xi_0\) times the length of that covering witness failed starts in the slab can have \(w_x\le 2l\), by \(p_x\le w_x/4\). The sum of covering-witness lengths is at most three times the rail size, since each lies in at most two consecutive slabs and the first can be counted separately. For each class \(2^j l<w_x\le 2^{j+1}l,\ j\ge1\), the first such x in the slab covers all later x of that class, and all their \(p_x\)'s fit its witness. This costs at most \(\xi_0 2^{j+1}l\). Summing the geometric series to the largest witness starting there costs at most \(4\xi_0\) times the combined lengths of the current slab and the following extension. The total is \(O(\xi_0 M)\). Reflect for left failures and choose \(\xi_0\) small enough.

## 3. The interval available at a cheap closure

Fix \(\zeta=10^{-4}\) and then \(0<\theta<\zeta/100\). Call a pair of sites of R cheap if they have one label y and \(p_i+p_j\le\theta d\) for their distance d. For prices above M use **actual** \(p_i\) here. All such distances diverge. We use the following local assertion with parameter L. Let a regular x be the left end of a section closed by a same-label pair, with length between \(L/2\) and L and with arm maxima sum at most \(2\theta L\). The other end need not be regular. Then within the first \(\zeta L\) steps there is a fixed-end passage with a true interval of width at least \(\rho L\), entirely below \(L/32\), for fixed \(\rho>0\). It replaces that short initial section. Its supports avoid y. We can in addition make the interval disjoint in labels from all but at most \(L/32\) **total length** of any designated family of disjoint subintervals with distinct labels and total length at most L.

Indeed use §2 on the first \(\lfloor\zeta L/2\rfloor\) positions. There are \(\Omega(L)\) starts with \(p_i\le\zeta L\). Drop label y, costing \(o(L)\) by assumption 2. With \(o(L)\) further losses all mates are strictly inside the first \(\zeta L\) steps by (1), discarding the sites near its first boundary too.

On this list all but \(o(L)\) starts have \(p_i=o(L)\), uniformly after thinning. Otherwise a linear sublist has \(p_i\ge a L\) at fixed \(a>0\). Select any fixed number m of pairs with disjoint intervals and different labels. Each choice loses \(o(L)\) starts by (1) and assumption 2. Install all m detours and close at y. The total external fixed cost is at most \(2L\) and the m pairs have summed maxima at least \(maL\), summed minima \(o(L)\) for fixed m, linear excess cardinality and unit steps. Uneven interpolation loses \(O_c(L)\) at the two ends with a constant **independent of m**. Taking m sufficiently large before the limit gives a dyadic on one simple cycle. This proves the thinning assertion.

If a family of subintervals was designated, retain each actual label independently with probability \(1/256\). The expected loss of designated length from allowing these labels in the initial passage is at most \(L/256\). The starts retained have a positive linear count with probability tending to one by the same variance estimate as in [the interval proof](reserve.md#2-a-long-route-or-four-separate-groups). Hence some choice has both the required count and the loss at most \(L/32\). Mates keep the same label. Use the retained list only. The hypotheses of [the interval proof](reserve.md) now hold, using its §5 for the maximum sum on a path, with the existing closure via y. This supplies the assertion. Uniformity in x, L, the family of intervals and the graph follows by applying the proof on any contrary subsequence. Shrink \(\rho\) below \(\zeta\) if necessary.

### Two consequences

First, for an interval of length w, the contacts in R at a single y with \(p_i\le H\) number
\[
                      O(w^{1-\beta} H^\beta)
                            \quad (w\ge H\ge1)                  \tag{2}
\]
for a fixed \(\beta>0\). To see this, whenever \(H\le\theta w\), some one of B equal bins must be empty of those contacts for a sufficiently large fixed integer B. Otherwise take x in the first bin and a same-label end in a bin near \(3w/4\). The assertion with \(L=w\) gives the early interval \([a,b]\) replacing a section of length l, with \(b-a\ge\rho w,\ l\le\zeta w\). Take a power \(D\in(w/4,w/2]\). A same-label contact at distance
\[
                         D+l-(a+b)/2
\]
from x up to error \(2w/B+2\) is available by the bin assumption. Its **minimum** and that at x together cost \(o(w)\) uniformly. For large B the early interval can therefore hit D exactly. The new contact lies beyond the reserve and uses y only for the closure. This is impossible. All tests at nonempty nodes are at diverging w since the minimum arm maximum diverges. Iterating the fixed empty-bin bound until width \(O(H/\theta)\), and bounding by the number of integer sites at the leaves, proves (2), with \(\beta=1-\log_B(B-1)>0\).

Second, inside any cheap interval I of length w and label y, choose disjoint closed cheap intervals of lengths at most \(\epsilon w\) with distinct labels other than y. For fixed sufficiently small \(\epsilon>0\),
\[
                         \sum |J|<3w/4 .                        \tag{3}
\]
Here and in (3) lengths are endpoint differences. If not, take the early passage at \(L=w\), protecting the labels of all but \(w/32\) length. Discard those conflicting intervals and intervals meeting that early section, the latter of total length at most \((\zeta+2\epsilon)w\). Keep more than \(.70w\) for small enough \(\epsilon\). Close at y and replace the remaining intervals one at a time by their two-arm returns, using any fixed prices. Each step reduces the total by at most \(\epsilon w\) and at least \(1-\theta\) times the interval length. At every step the early passage still gives the full interval of width \(\rho w\). Initially the lower endpoint exceeds \(.8w\), at the end the upper endpoint is below \(.4w\), using \(\theta<\zeta/100\) and the reserve bound. A power in \((.4w,.8w]\) is attained since \(\epsilon<\rho\). This proves (3). The argument uses a separate real simple cycle at each step. No return uses a label of a retained switch or a reserved label twice.

## 4. Counting cheap scales

Count incidences \((x,r)\) for x in R and dyadic r with a cheap mate at distance \(d\in[r,2r)\). Then
\[
                        \#\{(x,r)\}=O(M).                       \tag{4}
\]
We give the counting details since the construction in §3 only supplies switches when needed. They adapt [the cover recursion](../astra63/switch_hub_entropy.md#3-counting-contact-scales) and the [variable-price extension](../astra63/macroscopic_switch_arms.md#2-the-incidence-bound-with-different-arm-prices).

Choose one witness interval for each incidence. In any working interval greedily take disjoint closed witnesses by decreasing length. Each remaining witness lies inside one of these parent intervals or crosses the boundary of a parent of at least its length. Boundary cases cost \(O(w)\) per parent of length w, by \(O(r)\) possible integer origins per scale through w. Handle the retained parents themselves at the same cost.

Inside a parent I of length w maximize coverage over **all** families in (3), not just chosen witnesses. Write U for the uncovered portion and \(l_z\) for the length selected at label z or zero. Set \(\xi=1/64\). Let O be the union in I of intervals with uncovered fraction strictly less than \(\xi\), taking relative interiors or enlarging slightly at endpoints. Its measure is at most \(3w/4+2\xi w=25w/32\) since a finite interval cover reduces to multiplicity two. Recurse only on witnesses wholly inside one component of O. Each remaining witness has uncovered fraction at least \(\xi\), as does any interval containing it.

Pay \(O(w)\) for witnesses longer than \(\epsilon w\) by the bounded number of scales. For the parent label itself at scale r use (2) with \(H=2\theta r\), since cheap arms there have that upper bound. This costs \(O(w^{1-\beta}r^\beta)\), summable to \(O(w)\). If an end of a remaining witness of length d is in a selected interval of length at least \(\xi d/4\), the witness meets its boundary. Charge that selected interval \(O(r)\) for the possible x near that boundary at each scale up to \(4l_z/\xi\), in total \(O(l_z)\).

At any other remaining witness of label z we have \(l_z\ge\xi d/2\). Otherwise insert the witness instead of all intersected selections and the old z choice. There is a gain of at least \(\xi d\) within the witness, and a loss off it of less than \(\xi d/2+l_z\), impossible. In particular the price at x is at most \(2\theta l_z/\xi\) and any selected interval containing x has length at most \(l_z/2\).

Within a cell of length at most \(\epsilon w\), all remaining x for this z are covered by at most three intervals of length \(O(l_z/\xi)\). Indeed if two are not together in one component of O and have separation exceeding \(8l_z/\xi\), their pair is itself cheap and eligible, with uncovered length at least \(\xi\) times the separation. Removing any old z selection and the overlapping selections costs at most \(2l_z\) beyond the covered part, a contradiction. Thus if any two are not in one component, every other x is close to one of them. Otherwise all are in one component, and their witnesses leave it within distance \(2l_z/\xi\). This proves the cover. Apply (2) on these boundedly many intervals with \(H=2\theta r\) at each scale r through \(2l_z/\xi\), enlarging the intervals by a fixed factor as needed. The geometric sum costs \(O(l_z)\). There are \(O(1/\epsilon)\) cells, and \(\sum_z l_z\le w\). This completes the \(O(w)\) payment outside the recursive calls. Sum by the \(25/32\) length contraction to prove (4).

## 5. The final disjoint replacements

Keep a positive fraction of M starts in R having at most a fixed k cheap scales each, possible by (4). In this list, for every \(D\to\infty\), \(D\le M\), uniformly over labels y, there are
\[
                         o(D)\text{ starts at y with }r_i\le D. \tag{5}
\]
At \(D=M\) use assumption 2 on the whole rail, with a fixed enlargement. Otherwise consider starts with \(p_i\le D\) at y. Split their hull repeatedly into eight equal cells until each nonempty cell's contact diameter is at most \(4D/\theta\). While splitting, each contact can use the farther extreme as a cheap mate. The scales from different splits on the same branch are distinct since the diameter drops by a factor of at least eight. There are at most \(8^k\) final cells. Apply assumption 2 on each.

In this final list take a nonisolated mate for every nonisolated start, using assumption 3 for a large fixed \(\lambda\). Use the whole list for choosing mates. Give each proposed interval value \(r_i\). Greedily keep proposals by decreasing value, forbidding both intersection and repeated labels. One selection of value D blocks \(O(1+D/\lambda)\) starts by intersection and \(o(D)\) by its label, by (5). All selected values tend uniformly to infinity. Assumption 4 bounds their total by \(C M\), independent of \(\lambda\). Thus only \(O(M/\lambda)+o(M)\) starts were nonisolated, a contradiction on choosing \(\lambda\) sufficiently large. This proves §1.

## 6. A useful sufficient condition for isolation

Suppose the number of labels used by the arms with \(s\le p_i<2s\) is \(O(1+M s^{-a})\) for dyadic \(s<M\), with fixed \(a>0\), and the total number used above M is \(o(M)\). The band crossing M can instead use the smaller-price estimate below M plus the stated total above. More precisely, assume the band estimate on the portion below M. Then assumption 3 follows for any sublist.

For prices at least M an isolated site costs one of \(O_\lambda(1)\) per label by spacing, so this part is immediate. In a lower band cut the rail into \(O_\lambda(1+M/s)\) bins of diameter at most \(s/(100\lambda)\). Distinct isolated centers at a given label are in different bins. Make the simple bipartite incidence graph on bins and labels. Every simple circuit uses at least four different arms, with one short turn per visited bin. Under the full-range moving-window hypothesis of §7, [the triple calculation](layers.md#2-why-three-are-enough) on the same band supplies an actual interval of excess at least \(s/20\) per arm eventually (use the full-range estimate with fixed \(\gamma=1/2\), or decrease the bin diameter). The turns cost at most \(s/(100\lambda)\) apiece. Thus no circuit is possible. More generally under §1 alone the incidence count is \(O(\#\mathrm{bins}+\#\mathrm{labels})\) by the [bounded circumference proof](../astra63/donor_forest.md#3-a-direct-access-bound-at-each-price-scale). To see this directly, r arms on a cycle have summed maxima at least rs, minima \(o(rs)\), and by uneven addition an interval with endpoint losses \(O_c(s)\). Once r is a sufficiently large constant the true interval forces a dyadic, even with the turns. A simple graph with circumference bounded by a constant has bounded degeneracy by a longest-path endpoint. This proves the asserted count in both versions. Sum \(O_\lambda(1+M/s+M s^{-a})\) over dyadic bands above the diverging minimum through M, giving \(o(M)\).

## 7. Direct physical application

Work in a [qualified rigid opening](../astra63/clipped_routes.md#1-scope) on the common scale M. Use two vertex-disjoint logical paths P,Q and direct nonbare slots from distinct P sites to Q sites, allowing any repetition on Q. Suppose the maxima tend uniformly to infinity and on each slot
\[
    |A_i\cap I|\ge |I|/2-o(p_i)
                        \quad\text{for all }I\subseteq[1,p_i].   \tag{6}
\]
Then the number of starts is \(o(M)\). There is no extra regular-switch hypothesis on P.

Indeed realize P at true minima. Its length is \(O(M)\) by clipping off a bounded number of prices and paying each exception at minimum \(O(M)\). All slots have the ordinary power, unit and linear count, and (6) gives the small minima. For assumption 2 take \(d<M\) and apply [many simultaneous scales](many_scales.md) within that subinterval. When \(d\ge M\), a contrary linear family has \(d=O(M)\). Comparable or smaller maxima are handled by the same argument. Uniformly larger maxima \(p_i/M\to\infty\) on a positive fraction are impossible by [the translation proof](translation.md#3-a-star-much-more-expensive-than-its-rail). For the label count in §6 choose one representative per label. The [two-rail estimate with bounded logical steps](../astra63/extra_touch_crossings.md#1-a-finite-count) gives \(O(1+M/s)\) per band, and \(O(1)\) over the entire upper tail at M. For assumption 4 the selected replacements give one simple logical path by privacy and nonrepetition. Its clipped price is \(O(M)\). This proves all assumptions.

The same application works for labels anywhere **outside P** under §6's count. In particular that count holds with \(a=1\) if these are direct edges in the bands of [the layer theorem](layers.md) and \(n=O(M),\ Q_{\rm toll}=O(M)\), by (7) there and summing the high tail through the polynomial price cap. Here \(Q_{\rm toll}\) is the sum of outside tolls, distinct from the second path Q. A label *inside* P is not an exterior label for this theorem. The use with two disjoint arcs includes occupied labels on the opposite arc of a rim. The statement does not assert (6) for arbitrary true arms or control the total number of contacts on an unbounded list of unrelated rails.
