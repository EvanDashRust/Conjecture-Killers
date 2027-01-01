# A quadratic lower bound in the lowest unpaid price

1 January 2027 UTC. Combining short-route exchange with **simultaneous** changes on a degree-two segment removes the remaining logarithm from [the routing forest bound](routing_forest.md). A single path substitution may have a very unfavorable minimum. Its contribution here comes from three selected slots, possibly with other extremely expensive true slots in between.

## 1. Conclusion

Use the [full-range hypotheses](flex.md#1-statement), at fixed \(c,J,\gamma\) and fixed qualification. Then
\[
                            \boxed{n\gtrsim M H^2.}              \tag{1}
\]
In particular bounded \(n/(MH)\) is no longer needed. Whenever \(n=o(M H^2)\) is known and H diverges there is a conditional ceiling, irrespective of endpoint concentration. At a fixed sufficiently small tolerance and sufficiently large fixed H and M, the lower bound holds with some fixed positive coefficient, by the same denial-sequence argument as in that note. Here F consists of all unpaid slots apart from the specified sparse damage. The near-half hypothesis is precisely on those slots. This is a bound on logical sites of the one opening.

More generally the proof gives a separate pressure on a **concentrated** denial. Let Y be a vertex cover of F of size h. If \(h=o(MH)\) and \(\log(2n/M)=o(\sqrt H)\), (1) can be replaced by a contradiction, provided all F prices above \(H^3\) are covered by \(o(MH/\log(2n/M))\) actual sites. Section 4 discusses the scale cutoff. This last strengthening is not needed to prove (1).

## 2. Reduction to many short adjustments in a single segment

Suppose \(n=o(MH^2)\). Take \(h=O(1+n/H)=o(MH)\) by [unit toll](unit_toll.md#2-keeping-the-entire-exterior). Also take a cover Z of the prices above \(H^3\) of size \(O(1+n/H^3)=o(M)\), adjoining it to Y. For the more general assertion use the given covers instead. We may explicitly send **every** spoke above the cutoff to Z when its starting site is outside Y.

Use the [minimum routing](routing_forest.md#1-minimum-routing) with \(D=V(C)\), all flags allowed, and prescribed T the distinct starts of the first bank on C. Exclude C edges and the disregarded edges throughout. We have
\[
        t=|T|\asymp M,\qquad m\gtrsim M H,\qquad m\le 2n
\]
for the length m of the routing. The first two facts use [the extraction at a short length](flex.md#4-why-too-many-short-paths-are-still-impossible), and the last uses 2-degeneracy. In the original graph W of these paths call C sites and shared through sites junctions. Their occurrences total \(O(M)\) by the forest lemma. Between junctions there are \(O(M)\) segments, whose **interior rails** are disjoint and contain only degree-two sites of W outside C. The graph \(W\cup C\) is bridgeless because every W path has its two ends on C. Even if it has interior C visits, cut at successive visits.

Use the second flow as in [routing forest §3](routing_forest.md#3-a-single-logarithm-instead-of-two). There are \(\Omega(m)\) paths Q of at most
\(a=O(\log(2n/m))\) steps beginning at distinct rail sites outside Y and ending by an F edge at a site of Y. They are private except for their final contacts, have open interiors missing \(W\cup C\cup Y\), and share no edge with \(W\cup C\). For completeness this uses as sources all W interior sites outside the removed Y, junctions and exceptional sites. These removals and the star losses cost \(O(h+M)=o(m)\) sites, as required in [the expansion and flow argument](growth.md#3-short-access-to-an-unpaid-spoke). When adding the last F edges only \(O(h+M)\) can coincide with W edges by the junction count. Each last F edge has its non-Y end at the reached target. We have \(a^2=o(H)\).

The next steps use **no cut at all Y sites** in the rail calculation, only the cuts at junctions and the smaller sets explicitly charged. Use both cases of [the exchange estimate](routing_forest.md#2-an-exchange-bound-for-short-new-paths).

1. Paths going to junctions or Z cost \(O(a(M+|Z|))=o(m)\) by the arm case, cutting also at any Z labels within the rails. Every Q arrival uses an F edge. This drops in particular the entire high tail.
2. For each remaining receiving site on one rail with some arrival from a different rail, take one such arrival. These paths form a matching because receiving sites are in Y and starts are not. The matching case costs \(O(aM)\) different receiving sites. By the arm case all arrivals at those sites cost \(O(a^2 M)\), cutting at just these sites when needed.
3. For each remaining label off W with origins on two different rails take one such pair. Use it as a path through the label of length at most \(2a\). Again these paths form a matching between different rails. Thus there are \(O(aM)\) such labels and \(O(a^2 M)\) arrivals there by the arm case.

All these charges are \(o(m)\). For an arrival back to its **own rail**, the span is at most a by minimum length, since it can replace that section on one path and carries an F edge. At a label off W with all origins on one rail, any two origins are within \(2a\) by the same replacement using their two paths there. Fix one mate per such label, dropping just its start from the count, a loss at most \(h=o(m)\). To each remaining start assign the following change on a closed interval of length at most \(2a\) on its own rail.

* For a rail label take its Q in place of the span.
* For an exterior label take Q and the fixed mate via that label in place of their span.

Each change takes at most \(2a\) logical steps and has its **own** designated last F edge from the original Q. The price of the mate need not be comparable. Within any set of disjoint closed spans the changes are simultaneous. In particular all uses of any one exterior label include its fixed mate's tip, so there is at most one such use. No installed change has any other vertex of W internally.

## 3. Paying the changes in a genuine graph

Fix the band \(s\le p<2s\) of the designated last edge, \(H/2\le s\le H^3\). In that class take a maximal family of disjoint closed spans on each rail. One selected span accounts for at most \(O(a)\) starts by intersection and integer spacing. Write j for the total selected. Disregard any segment with fewer than three selected changes, costing \(O(M)\) selections.

On the remaining segments perform the selected changes at once. Call the modified path graph \(W'\). The interiors of the resulting segments are still degree two in \(W'\cup C\), since the prior interior sections have been **removed**. The unchanged junctions still connect the same segment ends. The original paths with these substitutions are simple and their ends are on C. Thus \(W'\cup C\) is bridgeless. Its number of logical edges is at most
\[
                             m+|C|+2aj.
\]

Take a uniform even edge subset of this actual graph and decompose it into edge-disjoint simple circuits. When a designated edge is present, the same simple circuit of this decomposition uses its entire modified segment by the degree-two interiors, and hence at least three designations of the band. Its priced type uses distinct whole slots. The [unit-toll inequality](unit_toll.md#2-keeping-the-entire-exterior) therefore bounds s times the number of its selected designations by a fixed multiple of its logical length. A selected mate, another high price and any additional F edge not assigned to this count are included only in the exterior. Sum over the individual circuits, then average, using probability one half on each designated edge. We obtain
\[
                        s\,(j-O(M))\ \lesssim\ m+M+2aj .
\]
Since \(a=o(H)\), this gives \(j=O(M+m/s)\). In particular *before* disjoint selection there were at most \(O(a(M+m/s))\) starts in this band. No simultaneous use of the same old segment as both a change and a closure is being made.

Sum over the \(O(\log(2+H))\) bands to get \(O(a M\log(2+H)+am/H)=o(m)\), since \(a^2=o(H)\) and \(m\gtrsim M H\). This contradicts the linear list in §2 and proves both claims.

## 4. Cutting off the high tail

The argument works unchanged with a cutoff P in place of \(H^3\) if \(a\log(2+P/H)=o(H)\) and \(|Z|=o(MH/a)\), by the same count. For example if \(h=o(MH)\) and \(\log(2n/M)=o(\sqrt H)\), take
\[
                       P=H^3(1+n/M).
\]
The high-tail cover has size \(O(1+n/P)=o(M)\) by [unit toll](unit_toll.md), and \(a\log(2+P/H)=o(H)\). Thus in this regime the extra upper-tail condition of §1 is automatic with this changed cutoff. In particular every growing family under the stated hypotheses has, after subselection, either a matching of \(\Omega(MH)\) actual unpaid edges or \(n\ge M\exp(c'\sqrt H)\) for some fixed \(c'>0\). The matching here refers to distinct endpoints, so the two scenarios are not exclusive. At a cover of order \(o(M)\) the stronger exponential in H from [short flow](growth.md) applies.

No payments use a restored marker as a real edge. The uses of circuit pricing and the auxiliary exchanges between required terminals have different justifications. Formula (1) does not give the missing upper bound on n.
