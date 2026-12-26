# A fourfold lift with omissions and shared triangle labels

This is a finite reduction in the [one-defect order convention](terminal_comparison.md#exact-reduction). It extends the [pairing construction](fourfold_triangle_matching.md) by allowing both kinds of imbalance on the same triangle, by measuring only the *used* exceptional turns and by testing the two ends of a turn. It does not require the number of uncovered circles to be bounded in its main form.

Suppose H is a simple cubic graph partitioned into disjoint designated triangles and a nonempty family of circles. Every site has exactly one seam and every seam joins a triangle to a circle. Ignore no other edges in this statement. Label the circle positions by the incident triangle. Each label occurs three times in total. A position is **eligible** if its two neighbors on the circle have different labels. All lengths are edge counts. A dyadic is a power of two at least four.

Here are two consequences of the more general test below. Under either hypothesis a dyadic-free H would yield a strictly smaller simple dyadic-free graph of minimum degree at least two with at most one bivalent. Thus H cannot be the cubic branch of a least one-defect graph.

1. There are at most **four odd circles**. Their lengths, all label repetitions and the even circles are unrestricted.
2. All circles are odd, and no position bearing a label on two different circles is eligible. This permits arbitrarily many odd circles and does not require long circles. In this case the output has minimum degree at least three.

All direct physical dyadics used before making the reduction have length four or eight. In particular we can assume consecutive labels always differ, or the two seams, circle edge and triangle edge give four. A fixed unordered pair of different labels cannot occur on two vertex-disjoint circle edges, even on one circle. Otherwise the two edges with their four seams and two direct triangle transits give eight. Two different occurrences of a label cannot be separated by four consecutive circle edges, since that arc and the two seams together with a two-edge triangle transit give eight.

## Choosing edges on the circles

Match the sites of every even circle by successive pairs. Make one of the following choices on each odd circle.

* Omit one site and match the rest along the remaining path.
* Mark an eligible center, retain both edges from it to its neighbors and match the path left after removing those three sites. The path can be empty.

The graph K has one vertex per triangle label. Each retained circle edge gives a K edge on its endpoint labels. There are no loops. If edges on the same two labels are disjoint physically, there is an eight-cycle as above. Two retained edges meeting in a circle site meet at a center, whose neighbors have different labels. Thus K is simple.

At each label x let \(p_x\) be the number of centers there and \(q_x\) the number of omissions there. Then
\[
                            d_K(x)=3+p_x-q_x.
\]
The degree condition is therefore
\[
                         \sum_x(q_x-p_x)_+\le 1.                 \tag{1}
\]
For example a center on one circle can pay for an omission of its label on another circle. Centers need not have distinct labels.

On a simple cycle of length h in K call a turn exceptional exactly when its two edges use the same circle position, necessarily a center. If there are b exceptional turns then the true physical cycle lengths include every integer in
\[
                             [4h-3b,\ 5h-4b].                    \tag{2}
\]
Indeed the h circle edges are distinct. At each exceptional turn they meet directly. At each other turn use two seams and either a one- or two-edge transit in that triangle. The positions at distinct turns have distinct labels. The transits use distinct triangles, including when a two-edge transit needs its unused third corner. This gives a single simple cycle with independent choices.

It is sufficient to have \(4b\le h\) on each dyadic cycle. Then \(4h\) is attained and a dyadic-free H has a dyadic-free K. The latter has strictly fewer sites and (1) gives the required degrees. The global comparison in case (1) is essential if a bivalent remains.

## Testing the end labels of each exceptional turn

Record at each center the unordered pair of labels of its two circle neighbors. The following are sufficient individually, always with (1).

* At most two centers are used and their recorded pairs are different. Indeed for \(h\ge8\) there is nothing to check. A square with two exceptional turns would have those turns opposite, as no retained edge joins two centers. It would give identical recorded pairs.
* At most four centers are used and their recorded pairs are pairwise disjoint. More generally let there be any number of centers with pairwise disjoint recorded pairs. If a dyadic cycle violates \(4b\le h\), it contains **at least four distinct edges directly joining recorded pairs of different centers**. Thus it suffices that K have at most three such edges.

For the second assertion, traverse the exceptional turns in cyclic order, reserving two edges for each turn. These segments are disjoint in edges. Each intervening gap has length at least one by the disjointness of the recorded pairs, so \(h\ge3b\). This excludes a violation on a square or an eight-cycle. If b is at most four, longer dyadics cannot violate it either. For arbitrary b in a violation, \(4b-h\ge4\) by divisibility by four. If t gaps have length one, then \(h\ge2b+t+2(b-t)=4b-t\), proving the claim on direct edges.

A different test allows some coincidences among the recorded pairs. Mark both K edges at every center and let J be this edge set. If J has size less than four above the least size of a set of edges of K with the same odd-degree vertices as J, all dyadic cycles lift by (2). Indeed toggling the edges of a violating cycle would decrease the size of J by at least \(4b-h\ge4\) and preserve its odd-degree vertices. This is an ordinary minimum T-join test, independent of finding dyadic cycles in K.

## Existence of the choices

An odd word offers at least two different recorded pairs. Read its positions in cyclic steps of two. This visits the whole word. Consecutive different labels in this reading are exactly the available recorded pairs, since there is a center between them in the original order. They form a connected graph on all labels used in the word. At least three labels occur since the original odd cycle has no equal neighbors.

With at most three odd circles, omit one position on one of them if any are present. Choose centers on the others with different recorded pairs. This proves the first case up to three. With four, if a label shared between two odd circles has an eligible occurrence on one of the two, make it the center there and omit its occurrence on the other. Use one omission and one center on the two remaining circles, choosing the latter pair different from the first. The degree inequalities still hold even when some chosen labels agree. This proves the claim with four unless all sites shared between odd circles are ineligible.

We prove a selection lemma for this last situation with **any** number of odd circles, allowing even circles. Call a label shared if it occurs in at least two odd circles. All other labels on the odd circles are called private relative to the odd circles. Suppose every occurrence of a shared label on an odd circle is ineligible. Then we can choose one eligible center on each odd circle with **pairwise disjoint** recorded pairs.

First, two ineligible sites cannot be neighbors. Their neighbors would spell four alternating letters, repeating an adjacency on disjoint edges. They cannot be two steps apart either. Equality across each site would repeat a label four steps apart, prohibited above. On a triangle ineligibility itself is impossible. In particular there are at most a third as many shared positions as sites on any odd circle.

If possible choose a center with both recorded labels private. Suppose this cannot be done on an odd circle of length m. In the cyclic step-two reading every run of private letters must be constant, since two different consecutive private letters would give the desired choice. It has length at most two since a longer run repeats a letter four original steps apart. There must be shared letters, since there are at least three labels. If s sites are shared, \(m-s\le2s\). Equality follows from the preceding spacing. Thus in the original order every third position is shared. The two neighbors of each shared position have the same private label by ineligibility. These private pairs partition the private sites and their labels are all different since a label occurs only three times.

For each such exceptional circle one may choose **any** of its shared positions as one end of a recorded pair. Center at its next site. The other end is private and this is an eligible turn. There are at least three shared positions on each exceptional circle, since m is odd and the triangle is excluded. Any family of t exceptional circles therefore presents at least \(3t\) shared positions carrying at least t different labels. The finite marriage theorem supplies distinct shared labels simultaneously. All remaining recorded labels were private to their respective odd circles. This proves the selection lemma.

With four odd circles apply the lemma and the four-center test. When there are no even circles, the exceptional form cannot occur. Its private pairs would each require a third occurrence, unavailable both in the same circle and outside it. Thus all the chosen ends are private and no retained edge directly joins pairs from different circles. This proves the second case of the statement. With some even circles the same method works under the direct-edge test whenever the even matchings and the chosen ends give that condition in the actual K. The disjointness lemma alone does not bound the number of direct edges between their pairs.

## A restriction on simply taking a subset of labels

One could try to choose a nonempty subset of triangles and pair their circle positions consecutively with at most one omission. It is equivalent to asking for at most one odd run of selected positions in total, counting a fully selected odd circle as one. This purely combinatorial assertion fails even with no equal consecutive labels. For example take the circular words
\[
             14140,\qquad 501034,\qquad 2523253 .
\]
Every label from zero through five occurs three times. Over the 63 nonempty subsets the counts with two, three, four, five, six and seven odd runs are respectively 10, 23, 14, 7, 7, 2. Each individual odd run costs one and only one unmatched position by path matching. The first word already has two disjoint edges with labels 1 and 4 and hence gives a physical eight-cycle. This refutes the unconditional word assertion only. The corresponding assertion with full dyadic exclusion has not been proved or refuted by this control.

## Reproducible checks and remaining problem

Run with Python 3.10 or later and assertions enabled.

~~~sh
python -B check_triangle_centers.py
~~~

The [checker](check_triangle_centers.py) builds the original physical graphs, excludes all squares and octagons directly and expands **every** simple dyadic cycle in each indicated donor to its physical vertex list. The [receipt](check_triangle_centers.txt) covers 64 expansions across four plans. These include two centers at one label, a bivalent in a donor, an eight-cycle with two exceptional turns and a common label in three 31-site circles. It checks the negative example separately. The proof does not depend on these tests.

The unsolved configuration for this approach is general overlap of the labels with many odd circles. The degree balance, the direct-edge criterion and the T-join criterion are simultaneous tests on the same selected edges. Neither a universal selection nor the presence of this triangle partition in an unrestricted minimum has been established.
