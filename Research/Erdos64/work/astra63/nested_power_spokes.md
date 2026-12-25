# Power spokes at branch points, including nested parallel arms

This extends the raw-chain argument of Vivian (independent notes, especially passes 123–129). The two changes here are supplying an extra spoke by opening a parallel arm and counting **compatible failures** of the shifted injection rather than deleting every branching point. The result is a local statement on physical graphs. It uses finite one-defect comparisons, the [two-spare lemma](fixed_two_spare_step.md), the [band reduction](clean_strands.md#decomposition-and-clean-pieces) with its [interior-weight proof](interior_weights.md), and the elementary finite check below. It requires no three-edge-cut condition.

## Local statement

Use a two-terminal piece K with distinct roots x,y that is a single edge or 2-connected after adding the root edge. Off the through graph K allow small attached components, each meeting it only at its own attachment site, with several components allowed per site. All attachments are at internal sites. There are also edges from the interior sites (including the attachments) to external labels Q. The piece including its attachments has order at most \(s_0+2\), excluding Q. Every site except the roots has degree at least three counting those edges. No condition on the roots' degrees. Assume collapsing the label ends to one apex z is simple and leaves the piece dyadic-free, using just the specified edges. In particular no internal site has two label edges. We use the test that every nonempty simple graph of order at most \(100s_0+100\), minimum degree two and at most one bivalent has a dyadic cycle.

Let H have an odd factor greater than one, \(k=v_2(H)\), and \(g=H/\gcd(H,2)\). Assume that **all** simple through prices in K are congruent modulo H, and each is a multiple of g. Then there is a simple x,y path P through K, an **internal** site v of P, and a simple path from v to an actual label of power length a (allow 1 and 2), otherwise disjoint from P, with
\[
                                  2a\ge 2^k.
\]
The spoke uses no other label, no other piece and no exterior connector. It need not lie in a pendant component. This last point is essential. The conclusion is used with the *same* rooted labeled piece in two disjoint copies in the host, never as a license to traverse two overlapping spokes at once.

## Pole degrees and the first long series piece

Use the rooted reduced series, parallel and rigid decomposition at an added xy edge. Every opened subpiece inherits congruence modulo H by fixing the rest of a through path. Its internal sites have no other K incidences. Any through path of it extends to a through path of K without further visits to its interior, by following a simple passage of each parent using the link. This includes the cases of a single series segment or one parallel arm.

An opened nonpath piece has at least three bivalents other than its poles in the bare through graph. Otherwise use a nonbridge block in its pole-to-pole block chain. It has at most two such extra bivalents, and the two-spare lemma gives a change of one or two between its ports, impossible since \(H\ge3\). The chain description follows from 2-connectivity on adding the pole edge. At each internal bivalent there is an edge directly to a label or an attached component with a label edge. A component without one, together with its joint, contradicts the small test, pruning the joint if a leaf. Thus after including the required attachments and folding z, the apex has degree at least three. Every internal site is full. If either pole of the bare nonpath had degree at least three there, prune the other if a leaf. This leaves at most one bivalent and contradicts the small test. So **both bare pole degrees are at most two**. In particular a parallel node has exactly two arms with one edge at each end of each arm.

There must be a series-parallel subpiece whose maximum passage length is at least g. If no rigid node occurs, use the whole K. Otherwise use a deepest rigid node. At this node use any through length for each expanded link. By the band result there is an internal band link of weight w with \(H\mid 2w\). Indeed each band is connected with at least two sites. Such a link has a series-parallel expansion and \(w\ge g\). The band result applies to the capped simple 3-connected skeleton and weights taken in the additive group modulo H. It does not require all three-edge cuts in the original physical graph to be trivial.

Choose a deepest series-parallel node with maximum at least g. Its proper children have all prices below g and are therefore constant in price by congruence. A parallel node cannot be first to reach g, and \(g\ge3\) rules out a unit leaf. Thus we have a series piece of length \(l\ge g\), with **all** subpieces of constant price. At each of its parallel nodes both arm lengths equal d. Necessarily \(d\ge3\) and d is not a power of two since the two arms give a simple cycle of length \(2d\), and a double unit edge is impossible. Fix a through path of the series piece and extend it to a simple x,y path P.

## Supplying every position

For every strictly internal position on the chosen series passage, select one power spoke to z missing P after its start. We also record its actual final label. The following constructions take place inside that series piece and its attachments.

* At a bare bivalent take a direct mark if present. Otherwise take one attached connected component with edges to the joint v and to z. Identify v and z therein. A shared neighbor already gives price two. Otherwise the test applies since the merged site has degree at least two and all other sites have degree at least three. A dyadic opens to a power spoke, as the unmerged graph is dyadic-free.
* At any other position v, some unused edge starts an unchosen arm of a parallel node on the passage, with v one pole. This follows directly by tracing the unused edge down the series-parallel tree. At the first parallel divergence it must meet the chosen path at a pole. Call the other pole w. Take that unused arm with the required attachments at its internal sites. It has at least **two** label incidences from internal sites and their attachments. If it is a path this follows from \(d\ge3\), and if it is a nonpath use the bivalent count. Each pole has one edge into the arm and there is no direct vw edge in it. Delete w and merge v with z. A common neighbor again gives a power spoke of length two. Otherwise the merged site has degree at least three, and only the old inward neighbor of w may have fallen to degree two. The test gives a dyadic which must open between v and z. It avoids w and all the rest of P. In this construction the chosen price is **at least two**.

The unused arms for distinct parallel decisions on a single path have disjoint interiors. In nested decisions the inner unused arm lies in the **chosen** arm of the outer decision. Thus two selected spokes have disjoint interiors except possibly when they were both assigned the same unused arm from opposite ends. These exceptions form a matching, with intervals disjoint or nested on the ordered positions. Their lengths are d as above. In every other pair the two prices plus the distance along P cannot be dyadic, since that would close a simple cycle at z. The folded graph suffices for this prohibition, even for different actual labels.

For \(k=0,1\) any of the spokes suffices. Otherwise put \(M=2^{k-2}\). If the conclusion fails, **all** the selected power prices are at most M. As \(g\ge6M\), retain \(6M-1\) consecutive internal positions, numbered \(1,\ldots,6M-1\).

## Counting the loss at overlapping spokes

With price \(a_i\) at position i, put two integers into the list
\[
                      R_i=i+a_i,\qquad L_i=i-a_i+4M.
\]
All \(12M-2\) entries lie in \([2,10M-2]\), so at least \(2M+1\) repetitions beyond first occurrences are necessary. For \(i<j\), equality in either family gives a connector of length twice the larger price, and \(R_j=L_i\) gives length \(4M\). These are dyadics. The reverse equality and self equality are impossible. Thus every equality uses a matched exceptional pair. Each exceptional pair can cost **at most one** entry, since the two within-family equalities cannot both hold, and a cross equality has separation at least \(2M\), unlike the other two. In particular a repetition class cannot have three entries.

Every colliding pair has gap in
\[
 {\cal B}(M)=
 \{b-a,\ 4M-a-b:\ a,b\in\{2,4,\ldots,M\}\text{ powers},\ a\le b\}
 \setminus\{0,1,2,4,8,\ldots\}.
\]
Not allowing price one here uses the unused-arm construction. All such gaps are even.

For \(M\le256\) use the exact recurrence for the maximum count in a noncrossing matching on t consecutive sites
\[
 A(0)=0,\qquad
 A(t)=\max\left(A(t-1),\ \max_{d\in{\cal B}(M),\,d<t}\big[1+A(d-1)+A(t-d-1)\big]\right).
\]
The first site is unused or paired with one at distance d, after which the strict inside and outside are independent. For M equal to \(1,2,4,8,16,32,64,128,256\) this gives respectively \(0,0,2,9,22,46,91,180,359\) at \(t=6M-1\), all below \(2M+1\). [Replay](nested_spoke_check.py) with [output](nested_spoke_check.txt) checks a second recurrence from direct endpoint collisions, and small orders by listing compatible pairs.

For \(M\ge512\) first retain just the small collision gaps \(d=2^u-2^v\), where \(v\ge1,\ u\ge v+2\). For each matched interval of gap d including all its nested **small** pairs, let p be its pair count and put
\[
                          h=d+1-\tfrac72 p .
\]
Then \(h\ge7/2\), with the exception \(d=2^u-2\) where \(h\ge2\) suffices. Indeed a leaf has \(d\ge6\). With j maximal child intervals and t uncovered interior sites, \(h=\sum h_i+t-3/2\). For \(j\ge3\) the lower bound is immediate, and for \(j=2\) we have \(t\ge1\) by parity. For one child of gap \(d'\) we have \(t=d-d'-2\). If \(d-d'=2\), necessarily \(d=2^u-2\) and \(d'=2^u-4\). Within a fixed upper power this follows from the difference of two powers being two, and consecutive upper-power bands have a gap of at least six. Thus this case leaves at least two. Otherwise \(t\ge2\), and when the child has gap \(2^u-2\) the next possible gap is at least \(3\cdot 2^{u-1}\), so \(t\ge4\). These bounds prove the induction.

Consequently the small pairs number at most \(2(6M-1)/7\). For the large pairs \(d=4M-a-b\ge2M\) there are at most two disjoint or nested pairs of the same gap, since equal lengths preclude proper nesting. With \(r=\log_2 M\) this adds at most \(r(r+1)\). For \(r\ge9\), \(r(r+1)\le 2M/7\) by checking 9 and doubling. The total is less than \(2M+1\), the contradiction.

## Actual endpoint consequence

For two occurrences related by a rooted isomorphism preserving actual labels, transport the very same P, position, spoke of price a and final label. Take the prefix in one copy and suffix in the other. Join them by the two power spokes through their common label. The resulting path from the first x to the second y has exact length \(|P|+2a\) where \(|P|\) counts edges. This is simple if the occurrences are disjoint including both pole pairs, apart from the labels, which the ordinary portions do not visit. At the single shared label only the two spoke edges are used. The price \(2a\) is congruent modulo H to arbitrarily large powers of two since \(2a\ge2^k\). Nothing here permits reusing that label in several different traversals on one simple cycle.
