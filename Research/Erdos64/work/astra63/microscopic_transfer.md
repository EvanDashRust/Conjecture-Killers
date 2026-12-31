# Exact local congruence or almost no disjoint local changes

31 December 2026 UTC. We use the distinction in [simultaneous changes §2](simultaneous_changes.md#2-physical-setup) between the **order** allowed in one test and its maximum permitted price difference. Sampling the permitted number of row intervals pays for up to twenty disconnected portions simultaneously. No projection of individual links or advance control on their prices is required.

## 1. Data and claim

Use the [physical setting and parameters](simultaneous_changes.md) of that theorem: n is the ambient order, \(m\ge n^{1-\beta/5000}\) is the length of a given cycle C, H the optional initial reserve width (zero allowed), and
\[
       g=\lceil n^{1-\beta}\rceil,\quad d\le4g,\quad
       R=\lfloor n^{\beta/50}/8\rfloor,\quad
       V=\lceil\max(n^{1-4\beta},d n^{\beta/20})\rceil .
\]
Write \(C^*\) for the final simple cycle in that theorem. The total order protected and the edge symmetric difference from C are \(O(n^{1-\beta/50})\); at most \(O(n^{\beta/8})\) disjoint arcs of \(C^*\) are protected. Unprotected intervals are real portions between these arcs. An extra region in F can use at most \(n^{1-\beta/20}\) sites and at most \(n^{\beta/10}\) arcs of \(C^*\), with price differences of absolute value at most V.

Here are the changes to which the result applies. A support is a subgraph of F meeting the starting cycle exactly in \(1\le h\le20\) pairwise disjoint closed arcs, each containing an edge. It contains the arcs. An activation replaces the arcs inside the support by disjoint paths using their ends in one pairing. Take any family of supports, **vertex-disjoint including the arcs**. The number of permitted intervals is per support.


A support is universally variable if for **every** cyclic order and directions of its unchanged intervals in a current tour, there is an activation giving one circuit with at least two distinct prices in that same new pairing. The choice of pairing may depend on the current tour; all its paths have to be real and have no extraneous closed parts. This includes a nonconstant menu preserving the original boundary connections, for the original intervals can just have been reversed and permuted. It also applies to [the three-interval cap construction](unordered_occupied_matchings.md#3-alternations-without-an-upper-cost-per-step-on-the-axis). If the price choices can only be made separately in different external pairings, this hypothesis is not met.

Then at least one of these holds.

1. There is an \(e\mid d,\ e>H+1\) giving the exact congruence in the simultaneous-changes theorem.
2. Every disjoint family of universally variable supports on \(C^*\) has size \(O(n^{1-\beta/50})\). The same holds on **the original C**, with no original bound on the support orders or individual prices. Moreover after marking \(O(n^{1-\beta/100})\) sites all such supports of order at most \(n^{\beta/100}\) are hit.

The second conclusion uses the sparse case of that theorem. In the exact case every test in a region of order below \(\min(V,n^{1-\beta/20})\) avoiding the protected sites, with the required arc count, has all prices in any one allowed pairing congruent modulo e. In particular when e is above the local diameter the prices are equal. For the original C the restriction applies away from the additional sites of changed edges as in §2 below, testing only a pairing which works on \(C^*\).


If the family has the stronger property that for every current tour one such pairing has difference gcd at most \(H+1\), the cardinality and marking conclusions hold also in the exact case. A single disjoint support of order at most \(\lfloor R/100\rfloor\), untouched by the changes and the protected regions, already contradicts the exact restriction since \(V\ge n^{1-4\beta}\).

## 2. Working on the cycle after reservation

On the original C discard every support meeting the protected vertices or any endpoint of a changed edge from C to \(C^*\). Thus at most \(O(n^{1-\beta/50})\) supports are lost, counting vertices only once. Every retained arc is still traversed in \(C^*\), possibly reversed. No other vertex of the support can occur there since a new site on the cycle would have to be on a changed edge. For a family on \(C^*\) just discard those meeting the protected regions.

In both settings discard also all supports of order above \(Q=\lfloor R/100\rfloor\), at cost \(O(n/R)=O(n^{1-\beta/50})\). The exact variant follows at once. For the rest of this section work in the sparse case, so the set A of all allowed differences modulo d satisfies
\[
                          1\le |A|\le 3d/R .
\]
In particular \(d\ge R/3\). Put \(t=\lfloor 3d/R\rfloor+1\). Thus
\[
                    3d/R<t\le6d/R,\qquad
                           4tQ<d\le V.                          \tag{3}
\]

Cut the unprotected runs on \(C^*\) into consecutive blocks of at most
\[
           L=\lfloor n^{1-3\beta/20}/8\rfloor
\]
sites, respecting every arc of a remaining support. Use greedy packing with each such arc an item and other sites unit items. The arcs have fewer than \(L/2\) sites so the block count is \(O(n/L+n^{\beta/8})=O(n^{3\beta/20})\). A block touched by a retained support has distinct ends.


Choose \(\lfloor n^{\beta/10}/2\rfloor\) blocks uniformly without replacement or all if fewer. A given support with at most h arcs is retained in full with probability \(\gtrsim n^{-h\beta/20}\), since it meets at most h blocks at its cycle contacts. The total initial order in the chosen blocks is at most \(n^{1-\beta/20}/8\). If some choice retains t supports, keep just t and take the region of all their touched blocks and those t supports. Its order is at most
\[
                         n^{1-\beta/20}/8+tQ<n^{1-\beta/20}
\]
for large n since \(d\le4g\). This is the advantage of charging the costs only **after** choosing the arcs and limiting the number of retained systems. The number of arcs satisfies the allowed bound; two directly consecutive arcs still have an outside connecting edge.

Activate the t supports successively in their actual current orders, and at each support keep two different prices in the same pairing. They differ by a positive integer of size at most Q. All undealt-with intervals stay intact, and keeping either of the two prices in an activated support does not affect the remaining choices of orders. The final assignment therefore gives one circuit for every selection. Cutting away the fixed outside portions, inside the region the paths are disjoint and give one common pairing of its arc ends. No interior circuit is possible as the outside is nonempty.

Change the prices from the lower to the higher one at these t activated supports successively. All \(t+1\) resulting sums differ from the first by at most \(tQ<d\le V\), and these differences are strictly increasing. Hence \(t+1\) distinct residues in A, a contradiction. Only actual jointly available choices were used, and no selected price is required to be smaller than the cost of the initial traversal.

The expected retained count is thus less than t. Before the preliminary losses the remaining scalable contribution to the bound is
\[
                    O(n^{h\beta/20}d/R)
                  = O(n^{1-\beta/50-(20-h)\beta/20}).
\]
This proves the sparse case for \(h\le20\). Taking the union of a maximal disjoint family of order-\(\le n^{\beta/100}\) supports proves the marking assertion.


## 3. Binary rank, including a single saving with no price variation

Here are two more conclusions in the sparse case. Use disjoint two-pairing switches with private physical supports on either cycle, as in [uniform switch rank](uniform_switch_rank.md#1-setting), but no extra reserve or initial sign restriction beyond the following. The binary circuit rank is \(O(n^{1-\beta/50})\) if either

* at every switch there are two different prices in its designated changed pairing; or
* at every switch there is just a selected single saving, nonzero and all of one sign.

There is no bounded-price hypothesis before the proof, and the changed pairing is not assumed usable on a single switch in the given circuit. The same conclusion holds with some switches of each kind when **all** admit one selected saving of the same sign. Merely splitting the switches by sign without controlling the mixed rank is not justified.

### Changing the reference

Apply the two exclusions at the start of §2. Removing each switch costs at most two in rank by deleting its row and column. The circuits on the remaining switches can be compared on \(C^*\) even when their exterior order changed. Indeed take a nonsingular principal block of full rank on C. Switching exactly that block gives one circuit. On \(C^*\) make the same choices of physical paths and the same pairings. The resulting circuit partition has at most \(1+O(n^{1-\beta/50})\) circuits: after deleting the edges in the symmetric difference the common segments agree, and splitting the old circuit at the old-only edges adds at most their number of components. Any remaining circuits using no common edge cost a new-only edge each. The switches here are disjoint from all changed edges and their endpoints, so no additional discrepancy is introduced. By [circuit nullity](turn_switches.md#circuit-count-from-a-binary-matrix) applied on \(C^*\) this loses at most \(O(n^{1-\beta/50})\) in rank. The argument also works on loops in the circuit model by subdivision.


### Four unprotected blocks suffice

This time pack the unprotected runs in blocks of at most \(\lfloor n^{1-\beta/20}/16\rfloor\) sites, again without splitting any retained switch interval. The number of blocks is \(O(n^{\beta/8})\). If the remaining rank on \(C^*\) is at least \(n^{1-\beta/50}\), group the switches by their unordered pair of blocks, allowing equality. By subadditivity of rank over rectangular blocks there are two groups with mixed rank
\[
                              \gtrsim n^{1-\beta/50-\beta/2}.
\]
The principal restriction to their union has at least this rank, and uses at most four of the blocks. In particular its rank divided by \(t=O(n^{1-\beta-\beta/50})\) tends to infinity.

In the varying-price case choose a nonsingular principal submatrix of order between t and \(t+1\). This is possible by the [two-index reductions](turn_switches.md#which-principal-orders-occur). The corresponding switches turned on together already give a single circuit. Use the four blocks and those supports for one region. As before the region is within budget, and these activated switches independently give positive price differences at a common exterior pairing. This yields the same residue contradiction as §2.

In the single-saving case choose instead a nonsingular principal submatrix of order between \(C t\) and \(C t+1\), with a sufficiently large fixed integer C. By [the fixed outside pairing theorem](fixed_pairing_rank.md#1-statement) after holding the outside strands of the at most four blocks fixed we have a nested chain of at least t strict steps in one common pairing, changing at most four switches at each step. Indeed \(h\le4\) there, so its loss factor is absolute. This region has order at most \(n^{1-\beta/20}/4+(Ct+1)Q<n^{1-\beta/20}\) for large n. Follow just the first t steps. Each gives a strictly monotone change of magnitude at most \(4Q\). By (3) all the differences from the first price are distinct modulo d and within V in absolute value, again impossible.


## 4. Consequences for occupation

In the sparse case the conclusions of [occupied reserved cycles](occupied_reserved_cycle.md), [three-edge occupation](three_edge_occupation.md) and [the small-port extension](three_small_ports.md) with \(m=n^{1-o(1)}\) apply to the **original C even without the private growing interval**. Here is the precise substitution. Those proofs invoked the private reserve only to rule out a large disjoint collection of systems on up to three bins which can always be activated, at a genuine nonconstant list with the same end pairing, in an arbitrary current tour. Use §2 instead, giving \(O(n^{1-\beta/50})\) such systems. The changes which preserve the old pairing have the same availability. Use an arbitrary threshold \(G=\lceil\log(2n)\rceil\) for the local tests even when \(H=0\). It is only a bound in deciding which nonconstant configurations to discard. One can even demand exactness in every surviving test of local substitutions and two interlacing returns by discarding every bin where some such price differs. For the bin exponent take a sufficiently small positive constant below \(\min(\beta/10^4,\xi'/10,10^{-8})\), with \(\xi'\) the fixed exponent in the coverage denial. Thus all power savings in the preprocessing remain strict. Open C at one arbitrary site instead of omitting the reserve arc, adding this site as a label in the three-contact test or handling a prescribed system as in the high-multiplicity rule there.

The subsequent station calculations use only actual arms, physical cycles and projections. No choices retained after shifting the ring need be combined with a separate placement in the original cycle. The exact-divisor alternative at a small modulus, when no interval reserve was supplied, is untouched by this inference.

[Finite checks](check_microscopic_transfer.py) and [receipt](check_microscopic_transfer.txt) cover the counting and transfer identities. The actual set A is supplied only by the simultaneous-changes theorem.
