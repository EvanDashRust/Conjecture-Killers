# A bounded power matching cannot cover a cycle near the reserved gap

29 December 2026 UTC. This uses [the reservation around a power](cycle_reserve.md), [the power-bin estimate](SignedTripodSaving.md), [the two-image bound](power_columns.md) and [the spacing-two test](nonbare_path.md#an-elementary-spacing-bound-including-cost-two). It makes no assumption on unseen prices of the connecting paths.

## Statement

On a cycle C of length \(m=\Theta(c)\) as in the conclusion of the reservation theorem, take a vertex-disjoint matching of proper C-ears, chords allowed, of power prices at most K, where a power includes one and two. Suppose c tends to infinity and K is fixed. Then for some \(\delta_K>0\) a fraction at least \(\delta_K\) of C sites are **not** tips. The conclusion is uniform for each fixed K. It counts sites, not the number of different contacts at a single site. Only one passage per matched pair is used in the proof. Its interior may contain bivalent sites in the subgraph of the chosen paths.

Assume a sequence with all but \(o(m)\) sites matched, and orient C. Write f for the partner involution. We need just two consequences of reservation.

1. A linear family of vertex-disjoint supports changing the total price with **unchanged** pairing of any number of old subpaths is impossible.
2. In a family of vertex-disjoint four-port switches of one strict sign, the largest number simultaneously switchable while preserving one circuit is \(o(m)\).

All our tests use the cycle subpaths and the matching ears alone, with their arbitrary unit-edge expansions. In particular the assertions will be used even when changes are far apart around C.

## 1. Adjacent images are tight

For each fixed R the number of matching tips with partner at cyclic distance at most R is \(o(m)\). Otherwise thin to disjoint short closed spans. Each corresponding ear differs from its span in price, since equality gives twice a power or duplicates a cycle edge. This contradicts 1.

We claim that, for every \(R_m\to\infty\), all but \(o(m)\) consecutive matched sites \(i,i+1\) have
\[
                         d_C(f(i),f(i+1))<R_m .                 \tag{1}
\]
If a fixed positive fraction fails, take bins of B consecutive C sites, with possibly one short last bin. Choose B a sufficiently large **fixed** integer compared with K and that fraction. All but \(o(m)\) matching edges run between different bins. The number of those in bin pairs of multiplicity at most \(\lfloor\sqrt B\rfloor\) is \(O(m B^{-0.0005})\) by [the power-link estimate](SignedTripodSaving.md#statement) applied to just this subfamily. Its numerical condition on the logarithm of B holds for sufficiently large B. Within each remaining bin pair discard the first and last \(2K+2\) contacts in order on either bin for purposes of selecting centers. This costs \(O_K(m/\sqrt B)\) centers since each such pair has at least \(\sqrt B\) edges. Omit also indices at bin boundaries. These costs leave linearly many of the proposed consecutive pairs.

For either center i take a second matching edge in its bin pair with tip earlier by more than \(2K\) in the same bin. For the center \(i+1\) do so on the later side. In each case the two short intervals between the two tips on each of the two bins form the windows of a switch, the two rungs giving its other state. The total price change is strictly negative. The two center windows are adjacent on C and the two opposite windows are in far-separated bins by hypothesis. They miss the center bin by the short-span bound, after omitting its exceptional sites. All four windows are mutually disjoint. Greedily keep a linear number of these systems with all windows disjoint, for B fixed. For example a bin occurs as one of the three bins of at most \(O(B)\) systems by tip distinctness, even if the auxiliary rungs are reused before thinning. The kept supports are disjoint off C by the original matching.

By thinning initially along a sufficiently slow growing threshold, we can require the two windows of each switch to be a distance tending uniformly to infinity from one another, since f has vanishing bounded-span counts. Turn all the switches and count the resulting circuits, even if they do not give one connected path. Of the connectors between consecutive windows of this system around C, all but \(o(m)\) lie on two-connector circuits. Indeed if there are n switches and k circuits, \(n+1-k=o(m)\) by 2 and the [connected-count formula](turn_switches.md#the-two-extrema). A one-connector circuit joins occurrences of the same switch and uses a connector whose length tends to infinity. Their count \(k_1\) is \(o(m)\). Writing \(k_j\) for the counts by connector number, \(\sum_{j\ge3}(j-2)k_j=2n-2k+k_1=o(m)\). The total connector count off the two-connector circuits is therefore \(o(m)\).

The connector of length one between each two adjacent center windows must, when in a two-connector circuit, be paired with a connector between their opposite windows, since each change uses each rung between the two windows of one switch. But that connector has length at least \(R_m-2B\), and these connectors are distinct. There cannot be linearly many, proving (1).

## 2. The limiting permutation

At a uniformly random site on C, put the origin on the first rail and its partner at the origin of a second rail. Use the same cyclic direction on both for now. The old origin misses the matching with vanishing probability, and conditional on being matched its partner is also a uniform matched site. Each fixed finite window about either origin is fully matched with probability tending to one. For every fixed index i from the first origin, the partner displacement from the second origin, taken as a signed cyclic offset of least magnitude, is tight by (1) and the triangle inequality. Indeed (1) for arbitrary diverging thresholds is equivalent to tails arbitrarily small at sufficiently large fixed thresholds. The same holds with the roles reversed.

Consequently a diagonal limit gives a permutation \(\pi:\mathbb Z\to\mathbb Z\), with \(\pi(0)=0\), and a power \(a_i\le K\) at each i. More explicitly, take joint limits of the two lists of displacements, for the forward and inverse maps, and of their price labels. Tightness gives probability one of finite coordinates, and the identities of the inverse maps pass at every given pair of coordinates. The two origins have diverging separation, so any fixed finite pattern with positive probability has genuine disjoint copies on the two rails of the approximating C. There are linearly many occurrences, from which a linear disjoint family follows by bounded window size and the matching. A fixed window on one rail need not be close on C to its window on the other.

This limit law is stationary under shifting the first origin one step and recentering the second at its new partner. This follows from the uniform root and tightness of the new origin displacement, by restricting that displacement to a fixed finite list first. Almost surely every realized finite pattern recurs arbitrarily far to the right in the first coordinates. Indeed the probability of a last occurrence at a specified index is zero by stationarity and disjointness over indices. There are only countably many finite patterns. We also have the following two conclusions almost surely, by the same countability and finite occurrence argument.

* The two integer rails with private rungs \(i,\pi(i)\) of prices \(a_i\) have no finite dyadic cycle. Every finite cycle could otherwise be installed in a physical copy of its pattern.
* There is no replacement of two bounded rail intervals by two disjoint **through paths with the original pairing** of different total length, using just those intervals and rungs between them. Such a replacement would give linearly many disjoint nonconstant supports in C, contrary to 1. These intervals may have arbitrary fixed finite lengths. The two endpoints of one of the old intervals must still be paired together, and likewise for the other.

Fix a realization satisfying these conclusions.

## 3. Choosing a direction

For any two rungs with \(i<j\) put
\[
        d_{ij}=a_i+a_j-(j-i)-|\pi(j)-\pi(i)|.
\]
When \(\pi(i)>\pi(j)\) their use instead of the two intervening gaps crosses the two through tracks, interchanging the two outputs.
 Two such operations on two rectangles in the same order on both rails restore the original through pairing and add the two changes. If the second rail is reversed throughout, this statement applies instead to pairs with \(\pi(i)<\pi(j)\) in the old order.

There cannot be both a nonzero change at a decreasing pair and a nonzero change at an increasing pair. Otherwise take one finite pattern containing both witnesses. It recurs in the first order, and two copies can be taken disjoint on both rails since the second centers are distinct integers and the pattern has fixed size. If their second intervals occur in the same order, apply the two decreasing-pair operations. Their identical nonzero changes add, impossible. For the reverse order use the two increasing-pair operations with the second rail reversed, also impossible.

Choose the second rail orientation so that **every inversion has zero change**, i.e.
\[
      i<j,\quad \pi(i)>\pi(j)
       \quad\Longrightarrow\quad
           j-i+\pi(i)-\pi(j)=a_i+a_j .                         \tag{2}
\]
The two powers on an inversion must be different since otherwise the two rungs and both gaps give a cycle of four times that power. In particular inversions have span at most \(2K\), so disjoint recurrences sufficiently far apart always have the same order on the two oriented rails.

## 4. Inversions are isolated triples

No decreasing triple is possible by adding (2) on its two subpairs and comparing the outer pair. On an inversion \(i<j\), every intermediate tip k therefore maps above \(\pi(i)\) or below \(\pi(j)\). At most one can map above. Otherwise take two such indices \(i<k<l<j\), where \(\pi(k)<\pi(l)\) by the decreasing-triple rule with j. Their relations (2) with j imply
\[
                     \pi(l)-\pi(k)=l-k+a_l-a_k .
\]
Perform the zero-change swap at i,j. This vacates the first-rail interval from k to l, while the second-rail interval from \(\pi(k)\) to \(\pi(l)\) is still on one of the two tracks. Replace the latter interval by the two rungs and the vacated first-rail part. This gains \(2a_k>0\) on those tracks, without changing their swapped pairing.
 Install a second, unmodified zero-change swap on a far recurrence to restore the original pairing. All intervals and rungs used at the two copies are disjoint, giving the forbidden change of Section 2. For two tips below \(\pi(j)\) the same test uses their inversions with i, gaining \(2a_l\). This proves \(j-i\le3\). Exchanging the roles of the two rails proves \(\pi(i)-\pi(j)\le3\) as well. The extra disjoint copy for that calculation is still supplied by first-coordinate recurrence.

At any adjacent descent, the image gap must now be two. Gap one would require price sum two, and gap three would require four, neither a sum of **different** powers of two. Thus the two prices are 1 and 2. Write the images as \(v+2,v\). The missing intermediate image \(v+1\) occurs immediately before or after this adjacent pair, by applying the same adjacency statement to the inverse permutation. Consequently one has a triple of type 231 or 312 on consecutive positions of each rail. In type 231 the first two charges are equal since both invert with the last and each inversion has sum three. If these charges were one the first two rungs would form a square. Thus the charges are \(2,2,1\), or \(1,2,2\) in the inverse type 312.

No outside index before this triple can have larger image than the triple, and none after can have smaller image, since that would give a decreasing triple with an internal inversion. All three image positions are occupied. Thus these triples are isolated blocks. Sorting every such block leaves an increasing bijection of the integer lines, hence a translation. Reindex the second line accordingly. The result is an aligned sequence of straight singleton rungs and the indicated triples.

## 5. The cost of a triple

A triple offers a path between its two left ends of each length 3,5,7 and likewise between its right ends, using only its own two rail intervals and rungs. In type 231 write \(X_0,X_1,X_2\) and \(Y_0,Y_1,Y_2\) for the rail positions. For the left ends use
\[
  X_0Y_1Y_0,\qquad X_0X_1Y_2Y_1Y_0,\qquad
  X_0Y_1Y_2X_1X_2Y_0 .
\]
Exchange the rails for type 312. Reversing both rails interchanges the types and gives the right-end test. No simultaneous use of two caps of the same triple is made.

If consecutive triple starts differ by m, first \(m\ge3\). The right cap of the earlier and left cap of the later with the two rail gaps give all prices
\[
                             2m+\{2,4,6,8,10\}.
\]
One is dyadic for each \(3\le m\le7\). Hence \(m\ge8\). A singleton of cost one at distance d after the earlier start instead gives \(2d+\{0,2,4\}\), so within \(3\le d\le8\) it can occur only at 5. The reflected test excludes unit cost at the last singleton before the next triple. Two unit singletons cannot be adjacent by square exclusion.

There must be infinitely many triples in both directions. Otherwise an arbitrarily long interval of aligned singletons has bounded power prices \(a_i\) with \(2(j-i)+a_i+a_j\) never a power, contrary to [the spacing-two bound](nonbare_path.md#an-elementary-spacing-bound-including-cost-two).

In a gap of size m between triple starts, counting the first triple but not the next, there are at least \(m/2\) even-price singletons. For \(m=8\), at most one of the five singleton prices is one. For \(m\ge9\), at most one of the first six and at most \(\lfloor(m-9)/2\rfloor\) of the remaining ones have price one, using nonadjacency and the final prohibition. Thus the count is then **strictly greater** than \(m/2\).

On the even-price singleton positions i put \(c_i=a_i/2\), still powers. For \(i<j\),
\[
                         j-i+c_i+c_j                             \tag{3}
\]
cannot be a power, by the two-rung cycle. Therefore [the two-image count](power_columns.md#counting-with-both-ends-of-a-distance-interval) bounds the number of these sites in any interval of length N by \(N/2+O(K)\). Each strict excess in a triple gap costs at least \(1/2\), so over the whole line there are only boundedly many strict gaps. In particular there exist arbitrarily long intervals with triples every eight positions and exactly four even singletons per period. Their positions are
\[
                        3,4,6,7\pmod8
\]
relative to the start of a triple. The price at 5 is one.

## 6. The equality pattern is impossible

For an interval of these complete periods choose one fixed power \(S>2K+8\) and put both
\[
                           i+c_i,\qquad i-c_i+S
\]
at each even singleton position. They are all distinct by (3). Up to \(O_K(1)\) end positions, they occupy every integer in the interval, since the number of images equals its length and they move by \(O(K)\).

Residue 1 modulo eight is supplied only by half-price \(c_i=2\) at 3 or 7. Each such occurrence also supplies one residue 5. Thus all but \(O_K(1)\) of the 5 places are needed by these same records. This excludes \(c_i=1\) at 4 and 6 except for \(O_K(1)\) occurrences. Combined places 3 and 7 therefore have to be supplied, up to \(O_K(1)\) exceptions, by the half-prices at least four at 3 and 7. Indeed a price two at those sites gives 1 and 5, and a price one gives even residues. If there are n complete periods, at least \(n-O_K(1)\) of the \(2n\) sites at 3 and 7 must have half-price at least four. At least \(n-O_K(1)\) of them already had half-price two by residue 1. Hence half-price one is rare here also.

Take an arbitrarily long clean run of periods. At positions 3 and 7, spaced exactly four apart in the old coordinates, all \(c_i\) are even powers. Divide (3) by two on this progression. It gives precisely the forbidden spacing-two system at charges \(c_i/2\), bounded again. This contradiction proves the claim.

The proof does not give a rate in K. A family of arbitrarily long private arms of growing power cost, or arms to one repeated tip, is not a matching of the stated kind. No claim of such a matching from the ambient degree hypothesis is made here.

The [tight-price extension](tight_power_matching.md) proves divergence of the mean assigned power and describes the remaining limit for tight prices. [Finite controls](check_power_matching_gap.py) and the [receipt](check_power_matching_gap.txt) check all permutations through order eight with the short inversion constraints, both triple orientations, the singleton occupancy bounds through gap size 300, and 11,000 second-power exclusions in the ruler test. These are order and arithmetic controls, not a verification of the stationarity or geometric packing arguments.
