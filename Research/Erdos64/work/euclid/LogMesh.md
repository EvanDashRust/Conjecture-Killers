# A quantitative path gap from the ambient metric

2 January 2027 UTC. The argument below uses finite path moves. It replaces a longitudinal traverse on an isolated pair by a small cover of all its rungs. It does not use a rank estimate, a dyadic exclusion, a degree condition, or any comparison with a graph of smaller order until the application in §7.

## 1. Theorem

Use the physical graph X, path P, admissible gaps g and three tests of [TwoRails §1](TwoRails.md). Let b be the edge length of P, \(b\ge3\). In the first test require a shorter admissible path. In the other two tests no lower witness is required. If the geodesic bound there holds with \(T\le b^{1/100}\), then
\[
                          g\le 10^{12}\frac b{\ln b}.             \tag{1}
\]
All constants are deliberately loose. With general T this gives \(g\le T^{100}+10^{12}b/\ln b\). A claimed improvement of degree at the cost of deleting an unbounded number of damaged sites would not justify a small T.

Assume (1) fails. Write
\[
             U_0=b^{1/100},\quad q=\lceil U_0^3\rceil,\quad
                         a=\lceil U_0^{48}\rceil .
\]
Then \(U_0>\exp(10^{10})\), \(\ln b<U_0\), \(g>10^{12}U_0^{99}\), \(q\ge400T,\ g>100bT/q\). Work on the interval J from [TwoRails §3](TwoRails.md#3-a-populated-interval-of-the-path), keeping the original end marks. Include all real and virtual jumps at cap q having both tips in J. In the unmarked part all possible partners are included. Every unmarked site has some tip within \(5q\), with the qualification near a mark given there. Throughout, widths of intervals are lengths along P. We use integer coordinates except for auxiliary cuts.

## 2. A finite ordered partition

Partition J into at most \(m=\lceil40b/g\rceil+2\le U_0\) consecutive bins of integer lengths at most \(g/20\), marking the bin boundaries. Ignore jumps touching the marks for now. In particular all virtual jumps have been put aside, since they touch an extreme of J. The remaining jumps each join distinct open bins.

Fix a source bin I and target bin K. Say two contacts between them are separated if their coordinate differences on **both** bins exceed \(5q\). When there is no separated pair, mark the radius \(5q\) neighborhoods of the two tips of any one contact, if present. This covers the whole list in the sense of hitting at least one end of each pair. Otherwise let l be the smallest larger source of a separated pair and r the largest smaller source. The sublists strictly below l and strictly above r separately have no separated pair, so cover them in the same way. Mark also the radius \(5q\) neighborhoods of l and r. Leave as the possible source interval \((l+5q,r-5q)\) if nonempty, marking its endpoints. Use the original lists simultaneously, in both directions of every bin pair.

The possible source intervals in a given bin for different targets have disjoint interiors. Order the targets cyclically starting just after I. At any common interior point t we could choose two separated contacts to the earlier target with sources below \(t-5q\), and two to the later target with sources above \(t+5q\). Their four open interiors are disjoint by the last observation in TwoRails §1. By (1) of that note the two targets of each pair occur in the reverse order along P. In cyclic order starting with the four sources the contacts have the form
\[
                          16,\quad25,\quad38,\quad47 .
\]
Delete arcs \(12,34,56,78\) and insert the contacts. The cyclic order of visits \(1,6,7,4,5,2,3,8,1\) uses every remaining arc just once, in the original cyclic direction. Use a formal closing edge from the end of P to its start, then remove it. This gives one admissible path, since the deleted arcs were strictly internal and all tips avoid the poles. It saves more than zero and less than g by the four spacings and the bin widths. This is impossible.

Write \(H_1\) for the union of all marks, as closed integer intervals including isolated points. We have at most \(20m^2\) components of total width at most \(500m^2 q\). Every contact missing \(H_1\) belongs to a rectangle between two possible source intervals just obtained. All their open coordinate intervals are disjoint, even across rectangles. Empty rectangles may be ignored.

On each rectangle take coordinates x forward on the earlier bin and y backward on the later one. Sort the remaining contact pairs by x, breaking ties by increasing y. Replace each y by its running maximum. The error is between 0 and \(2q\) by the inversion bound. Join these adjusted pairs, including the two increasing corners of the rectangle, by straight segments, omitting duplicates. This gives a continuous nondecreasing curve parametrized by \(x+y\). The representative of every actual contact has exactly its x and y error at most \(2q\). The curve itself is never used as a physical connection.

## 3. One common scale for the stars

Let S consist of the integer sites of \(H_1\), and the tips of contacts whose other tip lies in \(H_1\). It includes the ends of J. For the spacings L between consecutive members of S set \(n_h=\#\{L>h\}\). Among powers of two h in
\[
                           [U_0^{66},U_0^{75}]
\]
choose one with
\[
                              h n_h\le 20 b/\ln b.               \tag{2}
\]
Indeed there are at least \((\ln b)/10\) such values and the sum of the smaller dyadic thresholds for each L is at most \(2L\). Call the open gaps \(L>h\) sparse. Elsewhere the spacing is at most h and we use the word dense. This refers only to S.

Place checkpoints at every component boundary of \(H_1\), every sparse gap endpoint and every rectangle endpoint. On each curve cut at both ends of the full preimage of each such checkpoint on either coordinate, including the curve ends. Mark both coordinates of every cut, rounding outward to include both neighboring integers. Retain the initial checkpoints too. The new coordinates need no iterative propagation because no coordinate interval has its interior in another rectangle. A shared endpoint merely names an end already included. Keep \(H_1\) and add the closed radius \(100q\) neighborhoods of all these checkpoints to form \(H_2\).

Between successive cuts the open coordinate intervals, if nonempty, are each entirely sparse or dense away from \(H_1\), or entirely in \(H_1\). The interiors are disjoint over all such intervals. Every contact missing \(H_2\) lies in a single resulting pair with both intervals nonempty, and both actual tips lie more than \(90q\) inside the corresponding open intervals. Indeed this holds at the adjusted pair by the checkpoint margin, and hence for the actual pair. A constant axis between cuts admits no such contact. The only other portions of J outside \(H_2\) have no tip with partner outside \(H_2\).

For counts put \(K=m^2+n_h\). There are at most \(10^4K\) cut pairs, checkpoints and components of \(H_2\) of each kind, and width at most \(10^7qK\) in \(H_2\). To see the linear count, there are at most \(40m^2+2n_h+4m^2\) initial checkpoint occurrences. Interior occurrences contribute at most two parameter endpoints each. On a shared axis boundary include at most two preimage endpoints per end of an axis, with at most four axis ends per rectangle. Each parameter endpoint produces at most four rounded positions. Enlarging the resulting integer positions by \(100q\) gives the stated width.

## 4. Pairs sparse on both sides

Fix a cut pair with two sparse intervals. Consider the list of contacts there missing \(H_2\), in the earlier order. For a nonempty list take the first and last as bounding rungs. All x tips lie between their x ends, and all y tips lie between their y ends up to \(2q\). If either coordinate has final minus initial at most \(100q\), cover every contact on that axis by the two radius \(60q\) neighborhoods of the end coordinates. Otherwise take the closed trims between these two rungs on the two axes.

All jumps meeting either trim are real and go to the opposite original rectangle interval. Indeed every site of a trim is sparse and so has no partner in \(H_1\), including through virtual exits. Both trims are in the unmarked interior, so the whole jump was considered. The partition of §2 gives the assertion. The first bounding rung itself has a crossing by TwoRails §3. The hypotheses of [TwoRails §4](TwoRails.md#4-what-an-isolated-ordered-family-can-contain) hold. Cover all actual rungs between the trims by its \(11q+5\) neighborhoods. Add the radius \(2q\) neighborhoods of the extreme y coordinates to cover any overshoots.

Do this for all such pairs. Add the covering intervals to \(H_2\) to form \(H_3\). The new intervals stay within the corresponding sparse axes by the \(90q\) margins. In particular they do not divide the sparse axes paired with dense ones or the dense intervals. We have at most \(10^6 qK\) components and total width at most \(10^9 q^2K\) in \(H_3\). **Every** jump from a sparse gap of the complement of \(H_3\) either lands in \(H_3\) or goes to a dense interval. Only gaps on sparse axes paired with dense ones can require the second option. There are at most \(10^5 K\) such gaps, since outside the neighborhoods of the cut coordinates these axes are disjoint and \(H_2\) has at most \(10^4K\) components.

## 5. Selecting end sites

For each remaining sparse gap of length at least \(10a\), on each side choose a jump with a tip within \(5q\) of the position \(2a\) into the gap. These are available by TwoRails §3. Every tip used as a start is in the unmarked part. If its target is outside \(H_3\), insert that target as a point checkpoint in a dense interval. There are at most \(2\cdot10^5K\) insertions. They do not affect the selected sparse gaps.

For every resulting dense gap of length at least \(10a+4h\), on each side take a site in S at distance between \(2a\) and \(2a+h+1\) from the end. Such a site exists by the spacing bound, is outside \(H_1\), and has a jump into \(H_1\). Choose one. Every other gap, sparse or dense, is now absorbed in full into the checkpoint set. Call the final connected intervals hubs. Each unabsorbed gap has two selected sites in order, with nonempty middle between them. The end pieces up to the selected sites will be called stubs.

There are at most \(2\cdot10^6 qK\) gaps before absorption, at most \(10^6 K\) dense ones even after insertions. The latter count uses the fact that §4 added no marks on dense axes. Thus the sum of hub widths and stub lengths is bounded by
\[
               10^9(q^2K+ a q K)+10^7 h K <g .                  \tag{3}
\]
Here \(K\le 2U_0^{34}\), \(h m^2\le U_0^{77}\), and we used (2) and the assumed violation of (1). The sum of **all** selected jump prices is at most \(4\cdot10^6 q^2K<a\). Each stub has length at least a. At least one gap survives by (3) and \(|J|\ge g\), where interval size denotes length. Therefore there are at least two hubs.

## 6. One actual path

Treat each middle as a segment. Each end site can approach its original adjacent hub by its stub. Its second choice comes from the selected jump, after the following treatment of collisions.

Group jumps whose open physical interiors meet, taking connected components of this relation and leaving any edge with empty interior alone. For each group use **one** of its chosen targets as common destination. Every start in it can reach this destination with no other P visit and price at most the sum for the group. For a nonsingleton, use the connected union of the open interiors, together with the incident edges at the two needed ends. These routes miss all other groups on open sites. A virtual target is used as its actual label at the designated extreme. No reassigned start can now point to its own adjacent hub. The displacement to any site of that hub, or to the corresponding extreme in the virtual case, is at least a and less than g by (3). A route of price below a would be a prohibited single saving. In the label case all starts are strictly internal and a replacement at one end keeps the opposite class unchanged.

For completeness here is the parity calculation of Archimedes, [HubSwitch §1](../archimedes/HubSwitch.md). With k hubs there are \(k-1\) distinguished segments. Each end can be assigned to two different hubs. The original assignment is a spanning path from the first to the last hub. The number of such assignments is even. Orient all segments. Count choices giving one incoming incidence except at the first hub and one outgoing except at the last, with zero at the exceptions. Configurations with extra directed cycles pair by reversing the cycle containing the earliest hub outside the directed end path. Even a loop reverses its distinguished ends. A spanning assignment occurs once. For each fixed orientation the parity of the count equals the product of the two determinants over \(\mathbb F_2\) of the head and tail choice matrices, deleting the respective exceptional rows. This follows from the permanent expansion. The two ones in each original column make the determinants independent of which single row was deleted. Reversing all segment orientations interchanges the factors, giving total parity zero. Hence some spanning assignment changes at least one end.

Lift that single assignment. Each hub has one or two incident requests. At an internal hub join the requested sites by its P subinterval, possibly of length zero. The two extreme hubs continue to the unchanged outer portions of P. If an extreme has a virtual request, use the chosen true label in its class, omitting the old extreme instead. A virtual destination is available only when the original pole is in that hub. No other incident request is made there. At a group used twice, both requests are at the **same** internal hub, with no other request there. Join their starts directly through the connected open interior instead, skipping that hub. This costs at most the sum for that group. A group used once takes just its one required route.

The middles and used stubs are disjoint apart from their intended joins. The hubs are disjoint and each occurs at most once. Off-path interiors used by distinct groups are disjoint. At the two original poles any changed labels are of different classes, and no label is internal. The lift is a simple physical path, has a nonempty interior, and avoids e if prescribed. At least one stub of length at least a is lost and all off-P additions together cost less than a. The saving is positive. It is at most (3), since every middle and both outer portions remain. This is the contradiction, proving (1).

## 7. Scope

This strengthens the **rate** of relative gap decay at prices above the stated metric threshold. The input for a dyadic-free host, when available, is Mabel's [metric damage §4](../mabel_ii/expansion/metric_damage.md), under its original comparison assumptions. In particular for fixed \(\delta>0\), with bounded damage and polynomial price \(b\ge n^\delta\), take the power parameter there below \(\delta/100\), then take n sufficiently large. The relative bound is \(O(1/\ln b)\) uniformly over the indicated endpoints or label cuts. The price on a prescribed-edge cycle is shifted down by one before the estimate, as it is on a cycle chosen from the unrestricted list. We can cut any edge of that cycle even if no shorter cycle uses the edge.

No conclusion here licenses changing a connected exterior into two different fixed labels in a many-label test. No mesh theorem here supplies any particular integer length. For the source comparison and subsequent applications see [dependencies](DependencyMap.md) and [the frontier](Frontier.md).

## 8. A common test at many scales

For a fixed T write \(C=10^{12}\). Take a real
\[
                    m\ge\max(T^{100},\exp(4C)),\qquad
                    J_m=[m-2Cm/\ln m,m].
\]
Use a cut of the true labels in the third test. If its maximum reaches m, some actual transverse price lies in \(J_m\). Otherwise the first price b above m has all smaller prices below \(m-2Cm/\ln m\). Apply (1) with this latter lower boundary. Since \(C/\ln b\le1/4\), we get \(b\le4m/3\), hence a gap at most \(4Cm/(3\ln m)\), impossible. If m is itself attained there is nothing to prove.

Let M be the maximum over all proper pairs. For \(2m\le M\) the graph of label pairs realizing a price in \(J_m\) is connected. Each cut has maximum at least \(M/2\). Indeed if the two endpoints of a maximum passage are on the same side, approach it from the other side in U to the first interior hit. Either continuation is simple and one has price at least \(M/2\). The test above now hits each cut. This conclusion, as in Mabel's cut proof, concerns separate realizations. The chosen spanning edges can share every available support.

In a dyadic-free X, mark a pair xy if **for every integer** \(j\in J_m\) there is an exterior simple xy path off U with price \(2^i-j>0\) for some \(i\ge2\). The power can vary by pair and even by j. This pair cannot occur in the graph just proved connected. Thus a cut covered entirely by marks implies \(M<2m\), and even its own transverse maximum must be below m. The proof needs just one physical interior choice and one exterior complement at the actual selected price, with the two paths meeting only at their ends.

In particular fix an integer exterior interval \([l,u]\), \(0<l\le u\), common across a cut, with \(u\ge\max(T^{100},\exp(4C))\) and
\[
                             u-l\ge8Cu/\ln u.
\]
Choose the least power \(D\ge 2u\) and \(m=D-l\). Then \(u\le m<4u\) and \(J_m\subseteq[D-u,D-l]\). Hence \(M<8u\). The width fraction can tend to zero. This does not rule out a bank below the metric threshold, or an actual pair with smaller complementary width.

The lower bound on menu size is also quantitative. If \(\sqrt{M/2}\ge \max(T^{100},\exp(4C))\), take the scales \(m_j=(M/2)e^{-j\lambda}\) for \(\lambda=10C/\ln(M/2)\), stopping just before going below \(\sqrt{M/2}\). Their bands are disjoint since \(1-e^{-\lambda}\ge\lambda/2\) and each relative width is at most \(4C/\ln(M/2)\). Each contains at least \(|L|-1\) different label-price pairs. This forces at least
\[
                (|L|-1)\frac{\ln^2(M/2)}{20C}
\]
distinct label-price pairs over the full menu, with no assertion about disjointness of the paths or length diversity at any one preassigned pair.
