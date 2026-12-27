# A finite boundary bound for overlapping pentagons

**Written proof with finite menu checks.** Let F be a finite simple triangle-free graph of maximum degree at most three. Suppose every vertex lies on a pentagon in F. If F has no simple cycle of power-of-two length, then for \(B=\sum_{v\in F}(3-d_F(v))\),
\[
                              |V(F)|\le40B.                         \tag{1}
\]
No minimality, asymptotic threshold or order comparison is used. In particular **no nonempty triangle-free subcubic qualifying core** avoiding dyadic cycles can have this coverage. Indeed its order n would satisfy \(100B\log_2(2n)\le n\) with \(n\ge5\).

This extends [the period-three bound](periodic_pentagons.md) to overlaps. We change the period and allow choices of phase inside a piece. Only constant-size local calculations enter the [finite check](check_periodic_overlap.py), with its [receipt](check_periodic_overlap.txt). The price test covers arbitrary circuit sizes by the reductions below.

## From the physical graph to a simple quotient

Use the [P,X partition](pentagon_coverage.md#choosing-the-pieces), which works here since it only uses degree **at most** three. Each pentagon meeting a member of a maximal disjoint packing shares a two-edge path with it and adds an ear of three edges. There is at most one such ear per chosen pentagon and their interiors are private. Missing incidences only empty sockets. Edges outside the internal pieces will be called seams.

Use the following numbering, **interchanging 5 and 6** relative to that earlier note. P has edges 01,12,23,34,40. X adds 25,56,60. Its sockets are 1,3,4,5,6. The price of a turn includes the internal path and one seam. Write p,t for consecutive and diagonal turns at P, with prices \(\{2,5\},\{3,4\}\). The X turns are

| Type | Pairs | Prices |
|---|---|---|
| a | 34,56 | 2,5,6 |
| b | 13,14,15,16 | 3,4,6,7 |
| c | 35,46 | 3,5,6 |
| d | 36,45 | 4,5,7 |

There are no internal seams since a duplicate or a triangle or a square would result. For two seams between the same pieces the only price pairs missing a power are p,d and a,d. Thus triple seams are impossible. At X the possible pairs a,d form a four-cycle, and at P the p graph is a five-cycle.

Moreover a piece cannot be in **two** double connections. It would turn at two disjoint socket pairs.

* At P both pairs are consecutive. Cross-connect their ends by the disjoint paths of lengths 1 and 2 as in the period-three proof. The four seams and d turns of internal lengths 3 and 6 elsewhere give 16.
* At X both pairs are d or both are a. For two d pairs cross using the two unit a edges and choose two unit paths in the other pieces, giving 8 with the four seams. For two a pairs cross using 3,2,5 and 4,0,6, with internal length 4 at each outside d, giving 16.

This uses each outside piece once. The cross-pairings give a single physical cycle.

Merge each double connection for indexing. Name the following pieces using an offset of 10 on each successive original piece. Each listed join is an actual internal edge.

| Piece | Original pieces | Joins | Order | Sockets |
|---|---|---|---:|---|
| Y | X,P | (3,10),(6,11) | 12 | 1,4,5,12,13,14 |
| Z | X,X | (3,13),(6,14) | 14 | 1,4,5,11,15,16 |
| W | X,P,P | Y plus (1,20),(13,22) | 17 | 4,5,12,14,21,23,24 |

After forming Y and Z, the price-pair test leaves only the new possibility of a double connection between Y at 1,13 and P at a diagonal. Merge such a pair to W. This may be done one at a time. The same test with W leaves no parallel option, even with another W. Each joining pair is unique up to the symmetries of the new constituent used and the stated choices of numbering. In particular the extra P can be reflected when joining it to Y. No third seam between the merged pieces is possible by the pair test. Thus the final quotient Q is simple, one vertex per piece. Its sockets number five on P and X, six on Y and Z and seven on W. Each has either one seam or one unit of deficiency. Including the new internal edges has preserved B.

## The four phases

Give each directed seam four states numbered 0 through 3. The reverse state reverses the edge and replaces i by \(3-i\). At a P site choose an orientation of the cyclic socket order. On arrival in state i leave in state \(i+1\bmod4\), with turns as follows.

| i | Permitted departure socket |
|---:|---|
| 0 | immediate successor |
| 1 | either consecutive neighbor |
| 2 | immediate predecessor |
| 3 | either diagonal neighbor |

Use the original five positions without skipping empty ones. At every non-P site permit the following **normal** socket pairs. Preserve the phase, or optionally interchange 1 and 2. Thus any arrival in \(\{1,2\}\) can leave in either of those two phases.

| Site | Normal pairs |
|---|---|
| X | a,b |
| Y | all except (1,13),(4,13),(5,13) |
| Z | all except (4,16),(5,15) |
| W | all except (21,23),(21,24),(23,24) |

All rules are invariant under reversing a transition and reversing both states. We will disable a few more transitions, maintaining this symmetry.

### The first repeated vertex

A walk obeying these rules cannot immediately reverse. At a first repeat the intervening segment gives a simple circuit, whose turn at the repeated site (pivot) is arbitrary. All the other turns obey the phase rules. Distinct pieces along this circuit let us choose the internal paths independently. Write r for the P count, j for the number of diagonal P turns, k for the number of **prescribed** non-P turns, and e for 1 if the pivot is non-P and 0 otherwise. Then \(h=r+k+e\) is the circuit order. The following is the complete list of price sums missing a power under this relaxed test.

| P count r | Diagonal count j | Other turns |
|---:|---:|---|
| 3 | 0 | none |
| 5 | 1 | none |
| 2 | 2 | one X of type b |
| 3 | 0 | one X of type c |
| 4 | 0 | one X of type b |
| 4 | 1 | one Y turning at (12,13) or (13,14) |

Here are the order-independent reductions validating the finite test. For a menu put its slack equal to its maximum minus twice its minimum. The normal non-P slacks are at least one and even an arbitrary non-P has slack at least minus one. All successive gaps are at most six. If a sum contains an interval of width at least five, adding another menu extends that interval by its two extrema, with no internal holes. An interval of positive integer lengths starting at \(L\ge4\) and ending at least at \(2L-2\) contains a power.

On the prescribed turns, the ordinary changes of the phase contribute 1 per P, less 4 for each diagonal, and from minus one to one per non-P. The final phase differs from the initial one by at most three. Thus
\[
                r-k-4\le4j\le r+k+6-3e .
\]
If \(j\ge5\), the t turns give the starting interval. We have \(h\ge10\) since \(4j\le h+6\). The total slack is at least \(r-3j+k-e\), which is at least \((h-18+4e)/4\ge-2\).

Suppose \(j\le4\). Every sum of ten normal non-P menus contains an interval of width at least five and slack at least eight. This is a small calculation on actual menus. Build the sets of possible sums successively, discarding any set containing another for the same number of terms. Subset inclusion is preserved under every subsequent addition. After ten terms just 41 inclusion-minimal sets remain. Thus \(k\ge10\) also gives a hit, since \(r-3j\ge-8\) and the possible exceptional turn costs at most one more.

It remains that \(k\le9,\ r\le4j+k+4\le29\). The check takes all initial phases, updates (phase, diagonal count) over all orders of the prescribed turns by the above rules, then adds the arbitrary pivot. For the non-P prices use the same reduction by inclusion, keeping exact menus in the single non-P case. No walks are discarded because of endpoint coincidences or because some internal choice is unavailable at a particular stage. The table follows from the 462,498 retained price tests, plus the two interval arguments. The script computes the menus by listing simple paths in the five explicit pieces. It also checks the parallel exclusions and local independence inputs below. No graph-order census is being extrapolated.

## Blocking the six possibilities

Write \(P_0,X_0,Y_0,Z_0,W_0\) for the counts of pieces of the respective kinds. Choose the cyclic orientations at the remaining P sites independently and uniformly. We use only an expectation to guarantee one fixed choice.

### Ordinary triangles and fives

At each all-good P triangle disable the turn at phase 1 at a site if either of its triangle neighbors can precede it with a phase 0 turn along the triangle. The two tests depend on independent signs, so this costs 3/4 in expectation per site. An all-good first return on the triangle has prescribed phases 0,1 or 1,2. Reversing the second case gives the first. Thus it is blocked.

For every P five-cycle and every five-cycle in the last row of the table disable its sole diagonal turn at phase 3. On five P sites the four prescribed phases include 3. Also disable the Y turn of each such five at all phases. On a given Y this removes at most one pair, as checked below. That turn can now appear in a first return of the last type only at the arbitrary pivot itself. The diagonal at a P is then prescribed and again blocked. The loss in the Y independence estimate will be counted explicitly.

For the count, keep the P constituents of Y as well as the remaining P sites, and their old P–P seams. The fives just charged are distinct fives on these \(P_0+Y_0\) ordinary pentagons. Indeed the two Y turns in question are between consecutive sockets of its P constituent. At each Y only one of its two indicated consecutive turns can occur in the charged fives. Indeed any two fives good at a common site must use the same pair there by the intersection argument of the period-three proof. Use the all-good triangles on the remaining P sites only. Write u for the number of these triangles and v for the number of charged fives.

By the [short intersection argument](periodic_pentagons.md#controlling-both-short-returns), the u triangles are disjoint and the good incidences on the v fives occupy at least \(3v\) different sites. A five can meet at most one of the triangles and at most once. A shared edge would give an outer six-cycle with at most three bad turns. At least one end is good on both original circuits, so their other two edges there make a bad turn on the six-cycle, impossible. Any two common vertices are joined in the triangle and thus adjacent in the induced five, so this covers larger intersections. A single meeting at the bad site of the five permits two disjoint unit arcs across the pairs, since the matching of the four consecutive available sockets cannot be the original pairing. This gives length 16 with the eight seams and six other unit arcs. Finally two disjoint triangles each meeting the five at one good site allow the two disjoint cross-connections of total length three **each** from the period-three proof. With the eleven seams, the one diagonal of internal cost 2 and the six other good turns of total cost \(4+4+1+1+1+1=12\), the resulting single cycle has length 31 before adjusting the diagonal. Increase its length to 3 to obtain 32.

Consequently \(2v+3u\le P_0+Y_0\), by counting good sites off the triangles. The total expected cost here in disabled P transitions is at most
\[
                          9u/4+v\le3(P_0+Y_0)/4.
\]

### Short circuits through one X

Call the remaining types T, S and F respectively, with turns btt, cppp and bpppp. Here the letters describe circuits. At each X there is at most one T, at most two S, and at most one F.

Every b uses the seam at socket 1. Two different T circuits there would leave a square through X, with its other two neighbors on that square both making diagonal turns. The three-P test below excludes this. For S there are two possible c pairs. With either pair fixed, two different common middle sites again give a P square.

For F the two proposed circuits would have the form \(X,A,B,C,D,X\), \(X,A,B',C',D',X\) with A fixed by socket 1. Each uses consecutive P turns. In a circuit with one X and r P sites, the following direct price checks suffice. For \(r=2\) both P turns must be diagonal. For \(r=3,4\) all P turns must be consecutive. For \(r=5,7\) exactly one diagonal P turn is impossible. For \(r=5\) two are also impossible. These follow by summing the displayed p,t and X lists.

Neither D nor \(D'\) can occur as the other path's B or C. In the first case we have a pure P square using the extra edge from A. In the second, the triangle through X and the two ends has a consecutive turn at the end of the other path. Nor can \(B=C'\) or \(C=B'\). For \(B=C'\) the triangle \(A,B',B\) is all P with a consecutive turn at \(B'\) and a diagonal at A, since AB and \(AB'\) are both consecutive to AX. The other case is symmetric. A common C with different B sites gives a P square. Hence the two P paths share just a prefix and possibly their last site. At divergence the two departing seams make a diagonal. If the last site is common the divergent tails to it would give a pure P circuit of length four or six with one or two diagonals, impossible. With different last sites their tails closed through X have seven, five or three P turns, exactly one diagonal. This proves uniqueness.

In fact T and F cannot coexist at X. They share XA. For the other P site of T to equal B would require contradictory turns at A. If it were C, there would be a triangle through X,C,D with a consecutive turn at D. If it were D there would be a P square. Otherwise their remaining paths from A to X form a six-cycle with five P turns. Exactly one or two are diagonal, since the sole other P of T is diagonal and only A can add another. This also hits by direct summation of the price lists.

At each X forbid the b pair of its T or F circuit in all phases. This costs at most one such pair, and forces X to be the pivot of any surviving first return of either type. In T this is impossible as two successive P turns cannot both be diagonal. In F four successive P turns would include a diagonal, again impossible.

In S the c turn must be the pivot. Its three prescribed consecutive P turns require phases 0,1,2 in order. For one traversal the signs at the first and last P are specified and hence pass together with probability \(1/4\). The reverse traversal is the same test. If they pass forbid the middle phase 1 turn.

This costs at most \(X_0/2\) in expectation over all S. We need no independence between different circuit tests.

## Counting oriented states

Choose signs with total cost at P no greater than its expectation bound. The directed transition graph on states is acyclic. Otherwise we could repeat a directed cycle indefinitely, violating the first-return argument. Order states strictly topologically. For each state and its reverse, select the later state. Thus exactly four per seam are selected. At a site, selected arriving states cannot include two with a transition from either to the reverse of the other, by the same strict-order comparison as in [the period-three argument](periodic_pentagons.md#three-edge-paths-and-their-directions).

Compute a local upper bound even allowing all sockets present. View arrivals as vertices of a graph, with an edge for a transition to the other's reverse. The selected arrivals are independent.

* At P, arrivals 0 and 2 have five disjoint conflict edges between them by the successor rule. Arrivals 1 have the consecutive five-cycle and arrivals 3 the diagonal five-cycle. Hence the bound is \(5+2+2=9\) plus one per disabled P pair at its prescribed phase.
* At each other piece, phases 0 and 3 are two copies of the sockets, with conflicts between copies for every allowed socket pair. A permutation along allowed pairs gives a perfect matching, bounding independent sets by the number of sockets. The other block on 1 and 2 allows all four phase pairs between any two compatible sockets, so independent sets cost at most twice the ordinary socket independence number.
* At X in either block at most one b pair was lost. Use the two a edges and the remaining b star. The socket independence number is two. The a pair touching the omitted b swaps its ends, and the other pair forms a directed triangle with socket 1, giving the required permutation. With no loss choose either pair to swap. This costs at most \(5+4=9\).
* At Y the allowed socket graph is a clique on five with 13 attached to at least one member. Swap 13 with such a neighbor, then cycle the four remaining sites. Its independence number is at most two. At Z the graph is complete minus two disjoint edges. At W it is complete minus a triangle. Both admit permutations, and have independence numbers two and three respectively. Thus the total costs at Y,Z,W are at most 10,10,13.

Counting four states per seam gives twice the total number of sockets less \(2B\). Subtracting the upper bounds from twice the number of sockets leaves
\[
             2B\ge P_0/4+X_0/2+5Y_0/4+2Z_0+W_0.
\]
Multiplication by 20 covers all five piece orders, proving (1).

## What this removes

For every triangle-free subcubic graph J of order n and deficit B, let z count the sites on no pentagon. A pentagon survives intact on deleting just these z sites. The induced covered portion has deficit at most \(B+3z\), so under dyadic avoidance
\[
                              n\le40B+121z .
\]
Thus an arbitrary triangle-free qualifying subcubic core of order at least five has a positive fraction of sites on no pentagon, including when pentagons overlap. This bound applies to a covered exterior as well. For a covered induced shore in a triangle-free cubic host with two, three or four leaving edges it gives ceilings 80, 120 and 160 respectively. It does not require the host to be a minimum, nor the proper-shore inequality in [the large-core review](pass250_review.md). It leaves cores with uncovered sites, triangles or higher degrees.

The period-three obstacle that motivated the change of phase is concrete. With a phase-neutral b turn at X, 26 P turns including ten diagonals would give the filled interval \([65,127]\). This is an arithmetic counterexample to that particular first-return price test. It makes no claim about simultaneous realization in an entire dyadic-free host.

[PeriodicOverlap.lean](PeriodicOverlap.lean) checks the phase inequalities, two large-case numerical implications, remaining finite range, counting bound and resulting core and deletion inequalities. [Pinned receipt](periodic_overlap_lean.txt) with 4.34.1. The same file passed 4.33.1 and 4.36.0. The finite menu calculation is a Python check. The graph proof, including the transition and expectation arguments, is written.

~~~sh
lean PeriodicOverlap.lean
python -B check_periodic_overlap.py
~~~
