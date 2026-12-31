# Polynomially large switches near a power, with only four consecutive exterior prices

31 December 2026 UTC. A finite use of [binary circuit rank](turn_switches.md#circuit-count-from-a-binary-matrix) and [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test). The prices of the local switches may grow by a fixed power. There is no assumption that a direct chord has a variable length. The conclusion concerns connection-preserving choices in one physical cycle.

## 1. A finite switch bound

Take a simple path P between two distinct sites and a disjoint exterior terminal reserve offering four consecutive prices \(\ell,\ell+1,\ell+2,\ell+3\), meeting the path and the tested supports only at the two terminals. Close P at cost \(\ell\) to form a reference cycle. Suppose
\[
                           |P|+\ell=D+r
\]
where D is dyadic, r is a positive integer and \(|P|\) counts edges. Require that every connected selection below with any of the four reserve prices gives an actual simple cycle in a dyadic-free graph. In particular the reserve is protected from new visits.

Each switch has two positive-length disjoint closed intervals of P. The old state uses both intervals. A new state joins their four ports in one other pairing, by two vertex-disjoint paths within the support. It may be realized at any of three indicated prices. Different switches have vertex-disjoint supports. The open part of every support meets P only within its indicated intervals. In the pairing change, the three possible **savings over the old price** are
\[
                        a-2,\qquad b-2,\qquad a+b-2,             \tag{1}
\]
where \(3\le a,b\le B\), independently at each switch. Call an on-set connected when the new pairings at those switches and the original ones elsewhere give one circuit. Prices do not affect connectivity.

The binary switch matrix on the reference cycle has rank \(O(r)\) whenever \(B^6=o(r)\), with an absolute constant. Equivalently at most \(O(r)\) switches can be used in one connected on-set. These two statements are equivalent by the [binary criterion](turn_switches.md#circuit-count-from-a-binary-matrix). The conclusion uses no bound on the number of unused switches and does not infer a price from a disconnected configuration.

An example is three direct chords or unit rungs between disjoint P intervals whose three tips correspond monotonically after orienting each interval separately. Use the closed intervals between the respective extreme tips. Both consecutive pairs of rungs and the pair of extreme rungs give the **same** new pairing of these four ports, since they join the two initial ends via the earlier rung and the two final ends via the later one. The unused internal portions are omitted. The sum of the two gaps from the first to second rung is a and that from second to third is b. Neither is two, since otherwise the two rungs close a square. These are exactly (1), even when the nominal tips have other incident edges in the graph.

## 2. Keeping connectivity while obtaining the missing residue

Suppose the rank exceeds \(10r\). Take a nonsingular principal block of full rank and delete one index first if necessary to obtain a nonsingular block of even order at least \(10r-1\). This odd-order deletion is possible because a nonsingular symmetric matrix of odd order has nonalternating inverse, so some complementary principal minor of codimension one is nonsingular. Now delete two indices at a time maintaining nonsingularity until reaching the empty set. Indeed the inverse of a symmetric nonsingular matrix of order at least two has a nonsingular two-site principal minor: otherwise all its entries are determined by its diagonal as their products over the binary field, giving rank at most one. Reverse the deletions to obtain nested connected on-sets starting empty and adding precisely two sites each step.

Let S along this list denote the sum of the **largest** savings at the switched sites. The smallest possible sum is at most \(S/2\) by (1). The increments of S are positive and at most \(4B\); at the end \(S>2r\). Consider the contiguous range
\[
                          5r/4\le S\le3r/2.
\]
It has \(\gtrsim r/B\) consecutive assignments. There are at most \(B^2\) types \((a,b)\) in the whole chain. Declare a type frequent once \(1000B\) of its switches have entered. Call an addition irregular if either of its two new sites was not frequent in type just before the addition. Thus there are \(O(B^3)\) irregular additions, since each type can be responsible at most \(1000B\) times. As \(B^6=o(r)\), there is a block of more than \(2B\) consecutive assignments in the indicated range separated only by regular additions. The frequent palette is fixed throughout this block. Hold each switch of infrequent type at its largest saving, at a total cost of \(O(B^4)=o(r)\), fixed throughout.

Write \(\Delta\) for the gcd of the a and b in all frequent types. The palette is nonempty since otherwise S could not be in the indicated range. Each switch of one frequent type at maximum saving can lower it by
\[
                                    0,\ a,\ b.
\]
The total of these reductions includes every multiple of \(\Delta\) from \(o(r)\) to the summed reduction maxima minus \(o(r)\). Indeed let A be the largest reduction at a frequent type and reserve B switches of each frequent type. Modulo A the available increments generate the subgroup of multiples of \(\Delta\). A shortest directed walk to any member uses fewer than A steps since the finite semigroup generated by these increments is that subgroup. Realize the walk on separate reserved switches, for total at most \(A^2\). With a further \(4B\) reserved switches offering A, add copies of A to achieve every multiple of \(\Delta\) in \([A^2,3A^2]\). All remaining switches of frequent types can add their maxima by overlap of translates on this grid. The total maximum charged to the reserves is \(O(B^4)=o(r)\), proving the assertion.


The full switched products in each such assignment attain every saving in \([r,r+3]\) belonging to \(S+\Delta\mathbb Z\). Indeed its upper margin is at least \(r/4-3\); its lower margin is at least \(r/4-O(B^4)\), even with the infrequent types fixed. In consecutive assignments S changes by \(-4\) modulo \(\Delta\), since each newly switched site is of frequent type and contributes its two gaps minus two to S. Thus over \(\Delta\le B\) consecutive assignments we attain the whole coset modulo \(\gcd(4,\Delta)\) in that target interval. It has at least one member there. For a saving \(r+j\) choose the reserve of cost \(\ell+j\). This gives one actual length-D cycle, a contradiction.

## 3. From a physical mesh to the placement

For example use the setting of [the exterior reserve theorem](exterior_reserve.md) on a 2-connected graph of order \(n\le N\) with fixed bounded low-site count. At circumference \(c\gg n^{1-1/100000}\) with diverging ratio, choose a fixed four-price reserve with bounded additional losses, opening the terminal path off it as in §2 of that note. Use the power D second below the largest power at most \(c/4\), so that D is of order c and the maximum exterior price exceeds it by \(\Omega(c)\). The minimum exterior price is \(O(n^{.94})\) by [the signed physical cut test](physical_mesh.md#2-intrinsic-distances-on-both-sides-of-a-sparse-cut), since all prices close through the bounded reserve. Apply the physical mesh to the open exterior. At the first physical length at or above
\[
                         D-\ell+\lceil n^{1-1/100000}\rceil
\]
we obtain the hypotheses above with \(r\asymp n^{1-1/100000}\). If the exterior has fewer sites use the same larger bound for its mesh. In particular we can take \(B=\lfloor n^{1/10^6}\rfloor\). This construction supplies an actual terminal pair; it does not prescribe that pair beforehand.

## 4. Near neighbors of any matched set of long-span direct chords

On this cycle, or in §1 with total order n and \(r=O(n/B^2)\), consider a matching of unit chords between P sites. Omit offers meeting either terminal if needed. Suppose their cyclic spans are at least \(10B\). The following claim concerns the matching alone. In the linear list of its tips along P, all but
\[
                              O(n B^{-1/10000})                  \tag{2}
\]
successive pairs have both the following properties, when \(B\to\infty,\ B^6=o(r)\).

* The two tips lie in the same B-site bin and their partners lie in a common B-site bin too. Bins are any fixed consecutive partition of P into B-site paths with a possible shorter final path.
* Their path gap is at most \(B^{.2}\) and the partners' path gap is at most \(B^{.5}\).

Moreover, after omitting at most the displayed number of chords, the matching between any pair of bins is a union of two monotone lists with the **same** orientation. All statements use only the original chord edges. They remain true on any submatching with its own adjacency order.

First take a maximal collection of **bin-disjoint pairs of bins** each containing both an increasing triple of matching chords and a decreasing triple, as measured in P order. We can activate one triple per pair, maintaining one cycle. Indeed once the two uncut intervals are given whatever orientations the current cycle induces, one of the two orders alternates its tips on the cycle at a two-rung change. This switch keeps one cycle. Its other two realizations have the same changed pairing. Thus after choosing one triple per pair the all-on set is connected. Sections 1–2 bound the number of pairs by \(O(r)\). Omit all matching edges touching these bins, at most \(O(rB)\) of them.

Every remaining bin pair is a union of at most two increasing lists or at most two decreasing lists. For example if there is no increasing triple, assign each element its longest increasing prefix-chain length ending there. That integer is one or two and either class is decreasing. Omit also the bin pairs having at most \(B^{.9}\) records. The [power-price bin estimate](SignedTripodSaving.md#statement) as in [the heavy-rung count](heavy_power_ladders.md#a-dense-pair-and-consecutive-images-in-it), with price one, bounds the number omitted by \(O((1+n/B)B(B/B^{.9})^{-.001})=O(nB^{-.0001})\). It uses the simple dyadic-free union of the real bins and their matching. There are no loops by span. If there are any chord tests, \(n\ge10B\).

Work first with the surviving tips only. Each bin touches at most \(B^{.1}\) other bins. The sum of the two projection lengths of all its lists, summed over all bins, is \(O(n B^{.1})\) since there are at most two monotone lists per bin pair. Thus, apart from \(O(nB^{-.1})\) tips, an individual tip belongs to a triple ending at it in its own list and another starting at it there, and **each of the four corresponding rail intervals** has length at most \(T=\lfloor B^{.2}\rfloor\). For this statement use the preceding and following two list members and sum their gaps on both axes. Triple failures at list ends cost \(O((1+n/B)B^{.1})\).

Consider successive surviving tips \(x,x'\) in one bin meeting those triple conditions, with gap at most T. All but \(O(nB^{-.1})\) successive pairs meet these conditions, counting bin changes and larger gaps directly. Suppose their partners \(y,y'\) are separated by more than \(U=\lfloor B^{.5}\rfloor\) along P. At x take the preceding triple ending there and at \(x'\) the following one beginning there, in order on this source bin. These are two supports of the switches of §1, with disjoint intervals. Indeed the source intervals are separated and their target intervals are at opposite ends of a gap of length greater than U, possibly extending away from that gap. All target sites are far from both source intervals by span. Each switch has \(a,b\le 2T\le B\).

If there are f such bad pairs we can take \(s\gtrsim f/T\) systems with mutually disjoint intervals. Every interval has one of its two named tips at an end and length at most T, and each named tip occurs in only boundedly many proposed systems. Thus a selected system prevents only \(O(T)\) others. The short gap from x to \(x'\) of each selected system is an uninterrupted connector of the resulting switch model: it contains no other surviving tip internally, and every interval endpoint is such a tip.

Activate both switches of all selected systems, taking the preceding triple's **last** rung through x and the following triple's **first** through \(x'\). A single arriving connector at x therefore continues to y, and at \(x'\) to \(y'\). For the formal circuit calculation one may take each triple at its outermost two rungs. With \(2s\) switches the resulting number of circuits is at least \(1+2s-O(r)\) by §1 and [circuit nullity](turn_switches.md#circuit-count-from-a-binary-matrix). There are \(4s\) connectors. A circuit using one connector costs at least \(10B\) in that connector by the original cyclic span. The number of connectors in circuits of more than two connectors is consequently \(O(r+n/B)\): sum the numbers of connectors minus two over the circuits, and bound each positive circuit length in connectors by three times its excess. There is no circuit entirely inside the disjoint windows.

Each designated connector \(x,x'\) in a two-connector cycle must have as its mate a connector between y and \(y'\). All except possibly one such mate avoid the exterior reserve and cost more than U each. Even counting any mate shared in two roles twice, there are \(O(n/U+1)\) such designated connectors. This proves
\[
                  f=O\big(T(r+n/B+n/U+1)\big)=O(n B^{-.3}).
\]
The partners now at distance at most U are in the same bin except for \(O((1+n/B)U)\) further pairs, charging tips near boundaries. Return to the initial matching: at most twice the number of omitted tips can affect adjacency there. This proves (2).


[Finite controls](check_short_switch_rank.py) and [receipt](check_short_switch_rank.txt) test the nested principal choices and the four-term residue correction. The companion [three-lane proof](three_lane_reserve.md) treats disjoint tripod columns and remote helper-bin choices. These are written arguments with separate finite checks.
