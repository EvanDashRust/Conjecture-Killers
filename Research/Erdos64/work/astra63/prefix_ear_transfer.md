# Passing from a sparse parity below a price threshold to all dense replacements on a path

31 December 2026 UTC. The new geometric ingredient is that a prescribed-end traversal made of path sections and returns can be reduced to an intermediate bill by cutting at two contacts. It is not necessary to show that all subsets of the used returns still give a traversal. The result applies to [the large individual failures](large_proportional_failures.md) at the cheap end. It requires neither a width condition on the whole menu nor an upper bound on the total maximum of the ambient terminal problem.

## 1. Reducing a traversal to intermediate weight

Take a path P with specified ends, with extra proper links between distinct sites of P, meeting P nowhere else and using no edge of P. A link has a fixed nonnegative weight. Start with a simple traversal between these ends consisting of portions of P and some whole links. Consider only the links actually used. These form a path system with no repeated vertices along the traversal. Two links can meet at a common tip if they are consecutive there.

Write down each successive visit to a site of P, using its coordinate on P. These are distinct numbers. Consecutive entries are joined by a link with its given weight or a step of P, of weight zero in this calculation. Call a contiguous subword extremal if the two ends are its extreme values, in either order. Any extremal subword gives another simple traversal using its links: orient it from its minimum to its maximum and attach the two outside portions of P. None of its interior visits can meet the added portions. The full word is extremal.

In an extremal subword with at least four entries orient as above. Take the minimum and maximum of its **internal** entries, denoting their places by i and j. The following three proper subwords are extremal:

1. the prefix through j,
2. the suffix from i,
3. the interval between i and j, in whichever order they occur.

Every step is covered by these subwords. In particular when i follows j the third one covers the middle portion missed by the other two. At least one carries a third or more of the current weight. Thus from total weight \(W\ge t>0\), with every link of weight at most \(t/2\), one can attain a traversal with total link weight in \([t/3,t]\). Iterate while the weight exceeds t, when the word necessarily has at least four entries. At every iteration the word shortens. No conclusion of this argument requires the links to be unweighted, in matching order, or supported at different pairs of bins.

## 2. A sparse initial parity

Let a genuine s,t path P of length \(m\to\infty\) be given in an undirected physical graph. Suppose \(16m\le H\) and for one parity the count of all actual simple s,t lengths of that parity in \([1,y]\) is \(o(y)\), uniformly for \(m\le y\le H\). The parity can be different from that of P.

Take a family of proper P returns as in [dense weighted rails §5](dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path). For precision, at each record e the two contacts are fixed. One has a menu \(A_e\) of prices of paths between those contacts otherwise missing P. Open supports of different records are disjoint, including disjointness of edges on testing any simultaneous choices in a simple traversal. Shared P contacts are allowed. Suppose
\[
           p_e=\max A_e\le H/16,\qquad
           A_e\text{ has a unit change and at least }c p_e
                       \text{ entries of each parity}           \tag{1}
\]
for a fixed \(c>0\). The physical choices for different records are independent whenever their underlying links occur in a simple traversal.

Then:

* Each \(p_e=o(m)\) uniformly. Indeed one record replaces its own P span and alone supplies at least \(c p_e\) entries of the desired total parity by price \(m+p_e\).
* On **every** traversal from §1 the sum W of the used \(p_e\) is \(o(m)\). Otherwise apply §1 at \(t=\alpha m\), with \(\alpha\le1\) fixed and small, using \(p_e\) as the link weights. The individual weights are uniformly small enough. On the resulting traversal, the possible sums of link prices contain \(\Omega(t)\) integers of either prescribed parity. Indeed if one menu accounts for at least half the total link weight, fix all the others. Otherwise reserve one unit change on one record and add the others by ordinary addition, using \(|A_e|-1\ge c p_e\). The multiplicity of a parity adjustment by a unit is at most two. At most m further edges of P are used. This produces \(\Omega(m)\) entries of the desired total parity below \(2m\), impossible.
* In fact the **entire length count of the traversal system**, both parities together, is \(o(m)\). For any nontrivial traversal fix just its support, letting c' be the price of the P portions. All its prices lie in \([c',c'+W]\), and it supplies \(\Omega(W)\) current target-parity prices there by the same argument. Every such interval lies in \([0,2m]\). Choose disjoint intervals greedily by nonincreasing length. The sum of their lengths is \(o(m)\) by counting the target prices on the chosen intervals. Their threefold enlargements cover all the intervals in question, so all the integer sites covered together are \(o(m)\), since every chosen interval has positive integer length. The trivial traversal contributes just one price. This proof needs no bound on the distance from a particular occurring price to the closest price of opposite parity.

## 3. Paying all starts, including variable prices and repeated targets

In the system of §2 assume the designated first tip of every record is distinct. Require positive integer weights \(w_e\) with \(p_e\ge c' w_e\), and intervals in P coordinates containing the respective designated tips, of length at least \(c'w_e\) and having pairwise disjoint interiors. As in the cited count these comparison intervals can extend beyond the ends. Then
\[
                           \sum_e w_e=o(m).                       \tag{2}
\]
Indeed the [weighted ordinary length count](dense_weighted_rails.md#5-application-to-ears-on-an-arbitrary-path) bounds the left side by a constant times the excess ordinary length count on this very system. The paths being counted there use only whole records and P edges, so §2 applies. In particular take weight one and little unit intervals at distinct designated tips. The opposite tips can have arbitrary multiplicity. For a matching one can choose either tip arbitrarily.

An independent fixed unit change outside this system, with either choice adding at most \(H/8\), allows (1) to be relaxed to total cardinality at least \(c p_e\) and a unit change on each record, if the ambient target-parity bounds hold at the **shifted** prices with this outside choice affordable at \(O(m)\). This follows directly by adding one of the two outside prices to each different attainable internal total, translating the argument of §2 with the resulting upper cost. Without an affordable outside choice the single-large-term case in §2 genuinely used both parities of a single menu.

## 4. Application to logical returns

In an actual rigid opening choose a logical terminal path and one complete physical realization P of cost m as in §2. The conclusion also applies after translating every such traversal into a larger terminal problem by a fixed exterior of cost \(O(m)\) and at most \(H/8\); replace the prescribed parity by the corresponding one after translation. Assume the larger problem is sparse on the prefix range used in §2. Proper logical returns with private open supports, visiting no logical P site other than the two specified contacts, may be used with all their actual choices. Require the genuine expansions to be private off P. If on each return
\[
         p_e\le H/16,\qquad
         p_e\le C\sum_{\text{nonbare slots on }e} p_{\rm slot},       \tag{3}
\]
for fixed C, then (1) holds. Use [the linear parity count](linear_raw_parity.md) on a single nonbare slot contributing at least half the nonbare bill, or reserve a unit change on one nonbare slot and add the other ordinary counts. The fixed bare costs do not affect this argument. Thus even without bounding the unrestricted width, there are only \(o(m)\) different designated starts in any such family.

For example on a real minimum traversal in a raw of [large proportional failures](large_proportional_failures.md) use \(m=e_j,\ H=h/32\). No activation on the maximum-price route, power contact at a particular receiver or terminal-rank bound is presumed. The conclusion rules out a linear bank of such affordable, nonbare-dominated private links from the actual shortest path. A still possible high-price link would exceed \(H/16\), and an unboundedly long nearly bare link need not satisfy the second part of (3). The path itself may have few logical edges in a particular opening.

The reduction to an intermediate bill is only for returning segments of a single P-end traversal, using P to extend at the two ends of an extremal subword. It does not trim an arbitrary internal path to an exterior endpoint prescription if that path had no prescribed-end realization.
