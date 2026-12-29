# Near a power, nonconstant local replacements lose linear density

29 December 2026 UTC. This strengthens [the unit-reservation restriction](power_reservations.md) for a sequence chosen with [a growing reserve](exterior_reserve.md). The cycle need not use a prescribed edge. The conclusions concern any fixed nonzero change, including even changes and those with odd factors, without a gcd condition. There is also a restriction on switches that change the pairing of the contacts.

## Statement

Let G be 2-connected, finite simple and dyadic-free, of order at most the one-defect minimum N. Suppose its circumference \(c\to\infty\), with \(o(c)\) bivalent sites. For **any** powers D satisfying
\[
                       \min(D,c/2-D)=\Omega(c)
\]
there exist two genuine simple cycles \(C^+,C^-\) of lengths \(D+o(c)\), bracketing D in a particular descent, with symmetric difference \(o(c)\) in edges. For instance one can take the largest power at most \(c/4\).

On either, and on **any** simple cycle differing from one of them in \(o(c)\) edges, the following are necessary.

1. There are only \(o(c)\) vertex-disjoint supports of nonconstant substitutions for one arc. Each support includes a positive-length closed proper arc with distinct ends, has no other cycle vertices and allows another simple path between those ends of a different length. There is no prior bound on either length.
2. The same bound holds if each support has several vertex-disjoint arcs and gives a system of vertex-disjoint paths with the **same pairing** but a different total length. The number of arcs can vary. An application discards all old arcs in that support at once.
3. For vertex-disjoint four-port switches, where the two old arcs have a replacement with a different pairing and a common **sign** of price change, only \(o(c)\) switches can be turned on in one connected assignment. The individual magnitudes can be totally different or unbounded. Hence the binary switch matrix has rank \(o(c)\) separately for the positive and the negative changes.
4. For bounded signed changes, even permitting zero, the **entire range** of connected costs on the switches is \(o(c)\). In the switch matrix the block between changes h and j has rank \(o(c)\) if \(h+j\ne0\), for any fixed h,j.

A connected assignment means the resulting edge set is a single simple cycle. Every support includes all its old arcs and meets the original cycle precisely in their sites. The only contacts with the unchanged exterior in either realization are the distinct ends. No counts of disconnected circuits are used as physical cycle lengths.

## The descent and its forbidden interval

Take K, F and the interval \([l,l+r]\) of [the exterior reserve](exterior_reserve.md). In particular \(r\to\infty,\ |K|=o(c)\). In F descend from a longest x,y path to a shortest one using [small edits](small_edit_descent.md). The maximum is in \([c/2,c]\), the minimum \(o(c)\), and each strictly decreasing step has symmetric difference \(o(c)\) uniformly. Every F price avoids
\[
                             [D-l-r,D-l].                       \tag{1}
\]
Let \(P^+,P^-\) be the last path above and the first below (1). Use one and the same fixed length-l reserve path in closing them. This gives the two cycles in the statement. The omitted vertices of K do not have to be present on either cycle.

During subsequent reroutings in G we keep **all of K** clear apart from the chosen closure. The modified open paths may then use the whole graph away from K and its specified ends. The same interval (1) is still forbidden by simple closure, irrespective of how those paths were obtained.

## Keeping the supports and restoring connectivity

Let C differ by \(o(c)\) edges from \(C^+\), so also from \(C^-\). A family as in the statement loses only \(o(c)\) supports upon transferring to either of the two cycles. Drop any hitting K, any with an old arc edge missing on the receiving cycle, and any where the new cycle visits the support off its old arcs. The first loss is at most \(|K|\), the next is at most the number of lost edges and the last costs at most twice the number of new edges. Each intact positive-length arc is still traversed in full, possibly reversed. Components outside the supports are not assumed to have the old order along the cycle.

We use the following elementary rules, also in [the price and switch computation](turn_switches.md#the-two-extrema).

* A fixed-pairing change preserves the circuit count. Any one four-port change alters it by at most one. If its two present passages belong to different circuits, either other pairing merges them.
* From any assignment to the switches, turning off at most its circuit count minus one switches suffices for connectedness. Indeed if more than one circuit is present, at some switch currently on the two passages must lie on different circuits. Otherwise turning them all off could not connect the components. Continue after merging. The same reasoning works between any two assignments, using the target state where they differ.
* Two connected assignments can be joined by connected assignments changing at most two switches per step, each time toward the target. Apply a desired change. If it splits the circuit, a second desired change merges the two, by the preceding rule.

These rules concern an undirected tour. No assumption that all four-port changes respect the old orientation is used. Vertex disjointness and the boundary conditions give a genuine simple cycle whenever the assignment is connected.

Suppose an assignment on C is connected. Keep just its surviving changes on a receiving cycle. Turning off the dropped switches on C costs \(o(c)\) extra circuits. After applying the surviving changes on both cycles, their two new edge sets differ in at most \(|E(C)\triangle E(C^\pm)|=o(c)\) edges. Indeed one makes the same deletions and additions to the two old edge sets. The number of components containing edges changes by at most one per addition or deletion. The remaining system on the receiving cycle thus has at most \(1+o(c)\) circuits and can be made connected by losing just \(o(c)\) further switches.

If an alternative contains a direct edge between two contacts that are now joined also by an exterior edge, count both copies with multiplicities in the intermediate systems. The component estimate works for multisets too. Such a duplication forms a separate digon in a 2-regular system and cannot survive a connected installation with at least three vertices.

## Bounded price changes

Write \(d_i\) for the new minus old total price at support i. First require \(|d_i|\le H\) for fixed H. Suppose a connected assignment on C changes the length by \(\Omega(c)\) in either direction. Transfer it to \(C^-\) for a positive change, \(C^+\) for a negative one. Even after restoring connectedness the same signed change is retained to \(o(c)\). Thus the open price on the receiving cycle moves all the way across (1). Move from the unchanged to the new connected assignment by the third rule. Each step changes cost by at most \(2H\), whereas \(r\to\infty\). The untouched closure may be opened throughout. At least one open price lies inside (1), a contradiction. This proves the sublinear range for bounded changes. The same proof applies to bounded changes of a fixed pairing on any number of arcs.

To remove the magnitude bound for changes of one sign, suppose a connected assignment changes at least \(\delta c\) members for fixed \(\delta>0\). The old and new costs summed at these members are each at most c. Turn off those with \(|d_i|>H\), at most \(2c/H\), leaving at most \(1+2c/H\) circuits. Restore connectedness by turning off at most \(2c/H\) more. For \(H>8/\delta\) at least \(\delta c/2\) changes remain, bounded and of the same strict sign. This contradicts the preceding argument. For fixed-pairing substitutions one can apply a whole same-sign family, and at least half the nonconstant supports have one common sign. This proves 1–3.

In particular only \(o(c)\) disjoint four-port pieces admit both other pairings with both changes strictly positive, or both strictly negative. Starting with the original tour, at each new piece at least one of its two alternatives keeps the tour connected. This would give a simultaneous installation of that sign.

## Opposite equal changes are the only remaining interaction of different weights

Use the [binary circuit formula](turn_switches.md#circuit-count-from-a-binary-matrix) on the original tour. The symmetric binary matrix M has an off-diagonal one for alternating pairs of visits. Its diagonal is one when the switch joins the two inputs to one another and the two outputs to one another. Switching a set I yields \(1+\operatorname{nullity} M[I]\) circuits. The largest size of a connected switch set is the rank, by taking a basis modulo the radical from the coordinate images. This holds also after restricting to any given list of allowed switches. Thus 3 proves the rank assertion on each strict sign class.

For fixed \(h\ne j\) with \(h+j\ne0\), let r be the rank of the rectangular block between changes h and j. Take h nonzero, interchanging them if necessary. Choose r rows and r columns whose rectangular part U is nonsingular. On these two lists together the principal matrix has the form
\[
                        \begin{pmatrix}A&U\\U^{\mathsf T}&B\end{pmatrix},
                        \qquad \operatorname{rank}A=o(c).
\]
With A set to zero the matrix is nonsingular, irrespective of B. Hence there is a nonsingular principal set of order \(2r-o(c)\), permitting a connected change of price \((h+j)r+o(c)\). Part 4's bounded-price conclusion forces \(r=o(c)\). Equal nonzero weights are already handled by the sign restriction.

The equality exception is necessary for this inference. An alternating pair of individually disconnecting switches can have weights \(h,-h\). The only connected options are to switch neither or both, at no total price change. This is a control on the switch argument, without any assertion that such a layout extends to a graph in the theorem.

[Finite controls](check_cycle_reserve.py) with [receipt](check_cycle_reserve.txt) test connectivity repair, crossing by changes, transfer and the rank estimate. The placement of a growing reserve and the sublinear edit theorem have separate dependencies. These are written results. They give no numerical bound on the order of a first failure.
