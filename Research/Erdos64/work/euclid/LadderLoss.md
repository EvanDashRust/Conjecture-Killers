# A linear loss bound for the rungs of a long path

2 January 2027 UTC. **Finite graph theorem.** Length means edge count. There is no degree, forbidden-length or minimum-order assumption in this note. The simultaneous modifications are related to [Mabel's ordered-rung argument §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b3ff10b9d9918881a7e4802ae24fe15db0473a5e/Research/Erdos64/work/mabel_ii/expansion/shared_rigid_marks.md), but we need a weighted loss count under 2-connectivity, including coincident tips and arbitrary incidence multiplicity.

## 1. Result

Let X be finite simple 2-connected, with circumference c and z vertices of degree below three. Given **any** simple path P, all but at most c of its edges can be partitioned into consecutive arcs \(Q_i\), possibly meeting at successive endpoints. There are connected actual subgraphs \(U_i\) containing \(Q_i\), meeting P only in that arc, pairwise disjoint except for such common endpoints, with these properties:

* Every \(U_i\) price between the two ends of \(Q_i\) is at most c.
* Writing \(z_i\) for the number of sites of degree below three in \(U_i\), counting its two ends in any case,
\[
                          \boxed{\sum_i z_i\le z+1000c.}        \tag{1}
\]
* Any choices of such paths in the different \(U_i\) substitute simultaneously into P. If P is a longest path between its specified ends, each \(|E(Q_i)|\) is the corresponding maximum.

A single site of X can have arbitrarily many neighbors on a subpath of P. This fact is the reason for proving (1) via actual reroutings. Simply deleting a short cycle and paying one loss for each site of the cycle would be incorrect.

## 2. The two rails

We only need the construction when \(p=|E(P)|>c\). Number the sites of P from zero to p. Use the intervals of chords and of the extreme P contacts of components off P, each realized by a path off P internally. Every internal P site is strictly spanned, by connectivity after its deletion. Start with an interval starting at zero of furthest right end. While the right end is below p, take the interval with furthest right end among those starting strictly before the current right end. Write the resulting intervals as \([a_i,b_i]\) in order.

Starts and ends strictly increase, \(a_{i+1}<b_i\), and \(b_i\le a_{i+2}\) whenever defined by the greedy choice. The private bypasses are disjoint internally, coming from different components or actual chords. A single interval would give a cycle longer than c. Write \(n+1\) for the number of intervals.

There is one simple cycle C using every bypass and the following portions of P:
\[
                 [0,a_2],\quad [b_i,a_{i+2}]\ (1\le i<n),
                          \quad [b_n,p].
\]
Take the odd bypasses in increasing order and the even ones in decreasing order. Zero connecting portions are single junctions. The two outside portions have positive lengths. The remaining portions of P are
\[
                    Q_i=P[a_{i+1},b_i],\qquad 1\le i\le n .
\]
They have positive lengths \(w_i\), are internally off C and meet one another only at possible common consecutive endpoints. At most c edges were left on C.

Remove one edge of each outside portion of C, one before the first such arc and one after the last. This gives two vertex-disjoint rails, oriented from the first removed edge towards the second. Call the removed edges caps. Each \(Q_i\) joins one rail to the other. On each rail, its tips in increasing i occur in nondecreasing order. Two consecutive rungs may share one tip. No three rungs share a tip, since each junction uses distinct, strictly increasing starts and strictly increasing ends. No two have both tips the same. In P order the direction of traversal across the rails alternates. Between two consecutive rungs P uses just the connecting piece on that rail, possibly trivial. These assertions follow directly from the odd and even lists. In particular a segment of successive rungs in **the original P order** is always simple. An arbitrary choice of the side to start an untrimmed alternating section might fail when tips coincide.

Write W for the ladder consisting of C and the rungs. We will use the full cycle C including the caps for closure in every modification.

## 3. Contacts with the rest of the ladder

List the components off \(V(W)\) with their contacts in W. Treat each extra edge with both ends in W but not in the ladder as an additional entry with its two ends as contacts. A step of an entry is any path joining two distinct contacts through that component, internally off W, or the extra edge itself. Steps for different entries have disjoint open interiors.

Call an internal site of \(Q_i\) exposed when it has such a step to a W site outside \(V(Q_i)\). For each rung let \(\delta_i\) be the greatest distance **along the rung to its nearer tip** among its exposed sites, or zero with none. At most \(2\delta_i\) sites of that rung are exposed. We prove
\[
                            \sum_i\delta_i\le 449c .            \tag{2}
\]
Give internal rung sites rank i. At a rail site give the largest index of any tip at or earlier than that site on that rail, using rank zero if none. A tip of rung i therefore has rank i or \(i+1\). Ranks on each rail do not decrease.

Each entry with contacts has rank interval \([\alpha,\beta]\) between its extreme ranks. We make modifications supported between rank margins \(\alpha-8,\beta+8\), treated as an integer interval even beyond the endpoints. More precisely on each rail take as boundary sites the tips of rungs \(\alpha-4,\beta+4\), using the corresponding rail ends at the caps when an index is outside \(1,\ldots,n\). The substituted tracks go from the two earlier boundary sites to the two later ones, in either pairing. Parts of a rung used at a contact stay between these margins. When \(n\le20\), (2) follows just from \(w_i\le c\) by closure with one C arc. Otherwise these boundary sites are distinct on each rail whenever a modification below is used. The extra margin accounts for all ties.

For a list of entries with pairwise disjoint enlarged rank intervals, the replacements use disjoint ladder sections in the displayed order. Their off-ladder steps are from different entries and cannot meet the ladder internally. Joining by the original rail portions gives two vertex-disjoint tracks from the first cap to the last. Restoring both cap edges closes **one simple cycle**, even if some sections exchange the tracks. Thus the total of all rung portions installed in any such list is at most c.

## 4. Deep ranks

For an entry with nonempty integer interval
\[
                        I=[\alpha+6,\beta-6]
\]
one modification installs **every** rung with rank in I. Use a step between the extreme contacts. At an internal rung contact follow the rung to either one of its rail tips. Together with the step these parts give one track between the two ranks, starting and ending on specified rails. At a rail contact that point itself is used. Extend along the respective rails to the two outer boundaries of the section.

On the other track take the stretch of P from the start of rung j through the end of rung k, where
\[
      j\in\{\alpha+3,\alpha+4\},\qquad
      k\in\{\beta-4,\beta-3\}.
\]
Choose j to start on the side opposite the first step contact's chosen rail, and k to end on the side opposite the last. Both choices are possible by alternation and \(j\le k\). Connect the ends along those opposite rails to the boundaries. The first track has rail portions only up to rank \(\alpha+1\) and from rank \(\beta\) or later. The interior alternating stretch starts and ends strictly inside that clearance on both sides, including at tied tips. The two joining pieces on the opposite rails have no earlier or later overlap with the P stretch, since tips are ordered and the stretch is simple. The two tracks are disjoint. This proves the installation.

Let \(\mathcal D\) be the union of the nonempty I. Take an inclusion-minimal subcover of this union by those intervals. A point belongs to at most two members, since among three intervals sharing a point two extreme ones cover the third, including ties. Expanding each I by fourteen on each side gives the corresponding enlarged rank interval of §3. The maximum multiplicity is at most \(2\cdot29=58\), by counting the possible original ranks within fourteen of a given integer. Intervals at multiplicity b can be colored into b disjoint lists by increasing left endpoint and reusing an available color. Apply the simultaneous cycle calculation to each list. Thus
\[
                          \sum_{i\in\mathcal D}w_i\le58c.       \tag{3}
\]

## 5. Remaining exposed sites

For each \(i\notin\mathcal D\) with \(\delta_i>0\) take an exposed site realizing that value and an entry with a step from it to a W site outside the rung. One modification installs at least \(\delta_i\) edges of that rung.

If the other end is a rail site, follow the rung to its tip on that rail. Replace the interval between that tip and the other end by the rung portion and the step. These endpoints are distinct by definition of exposure. If instead the other end is in another rung, choose a rail where the two tips are distinct, follow both rung portions to that rail and use the step between them. Again replace one interval of that rail. The other rail stays unchanged. All open parts of the detour miss C and the cost includes the depth of the designated site.

Use the **whole entry interval** for each chosen i, allowing repetitions for the same entry. At an integer q there are at most 23 such intervals covering q. At most eleven have their designated i within five of q. Among those with \(i\le q-6\), choose the least left endpoint \(\alpha_*\). All those i would lie in the deep interval of that one entry if \(i\ge\alpha_*+6\), because its right endpoint is at least q. Thus at most six are possible. Reflect for the other side. This proves the count, using one selected step per designated rung and not one per incidence.

The enlarged intervals now have multiplicity at most \(23\cdot17=391\). Color them as before. In one color no two entries can coincide, since their entire intervals were used. This proves \(\sum_{i\notin\mathcal D}\delta_i\le391c\). Together with (3) it proves (2).

## 6. Actual subgraphs

For each \(Q_i\) retain the arc and all off-ladder components with a contact in its open interior whose contacts are entirely on this rung. Include their actual incidences and all extra edges with both ends on this rung and at least one in its interior. These connected tests have precisely the asserted intersection properties. Every internal rung site except an exposed one keeps its entire X star. Every retained off-ladder site keeps its entire X star. The two ends per rung cost at most \(2n\le2c\), since C used \(n+1\) distinct bypasses. Equation (2) gives \(\sum z_i\le z+900c\), enough for (1).

Any simple through price in such a test closes by a C arc. Even when one C arc consists of a single edge, the test contains no C edge. Hence the price is at most c. On the original P all choices are independent by the retained intersections. A longer single substitution on a longest P would contradict longestness. This completes the proof.
