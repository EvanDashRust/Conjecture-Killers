# Fourfold lifts with variable turns through small physical regions

30 December 2026 UTC. Finite descent and separately checked witnesses. A cycle is free to choose its passage through a region once its two contacts are specified. This handles the [uniform subdivision obstructions](uniform_obstruction.md) on 27 and 42 vertices. Those hosts themselves contain 16-cycles. No assertion that every graph meets the descent criterion is made.

## A local test

Use vertex-disjoint connected physical regions, called cells, and nonempty paths between actual contacts in them, called seams. The open seams are disjoint from all cells and from one another. Require distinct physical edges on all seams. A contact in a cell may serve more than one incidence. Assign each incidence i a possibly signed number \(t_i\) in half units. For a fixed power of two D, suppose

1. for every two incidences i,j at a cell there is an actual path in that cell of length \(t_i+t_j\) between the indicated contacts, with the empty path required at coincident sites,
2. for a seam with incidences i,j at its two ends and length e, \(t_i+e+t_j=D\).

Then every simple circuit of the multigraph of seams lifts to a single physical simple cycle with length D times its size, provided the lift has at least three edges. Each cell is visited at most once. The two selected turns of mutually exclusive options inside a cell need not have disjoint interiors. A loop takes the one turn between its two ends, and parallel edges take one turn per side. For a single edge closing through a reverse traversal of that same edge, the required physical separation would already fail. Summing the two tests around a circuit counts each incidence once and proves the price identity.

At \(D=4\) in a dyadic-free host a loop or parallel pair is thus impossible. If every cell has at least three seam incidences the simple nonempty quotient qualifies for the unrestricted minimum-degree-three comparison. A bivalent cell can be allowed at a one-defect minimum, and two at a two-defect minimum. In each case require strictly fewer cells than the relevant minimum order, automatic inside a graph attaining that minimum if any cell uses at least two vertices or a vertex is left outside all cells. A forced dyadic in the quotient gives a genuine physical dyadic. The same proof works for higher power D. The two-edge price requires checking loops separately.

The incidence values are accounting terms. For three contacts any three independently available turn lengths can be made additive by setting \(t_i=(p_{ij}+p_{ik}-p_{jk})/2\). A negative value is harmless when the two tests hold. Three consecutive contacts on a hexagon, using 1 on adjacent pairs and 4 on the other pair, admit \(2,-1,2\). The physical path lengths themselves remain nonnegative.

Some elementary \(D=4\) examples are the following.

* A singleton has all \(t_i=0\).
* Three consecutive sites on a pentagon admit \(1,3,1\) in that order. Use four edges for either pair involving the middle, and two for the outside pair. Three sites spaced at gaps \(2,2,1\) admit \(2,0,2\) in that order starting with a gap of two, since the pair across the one-edge gap may take four.
* A nine-cycle with three contacts three steps apart admits \(3,3,3\). Use the six-edge arc at each turn.
* A triangle with one contact per vertex admits \(1,1,1\). Its internal price is then two.

In the first pentagon example, a fixed subdivision with a single branch point and arms of lengths \(1,3,1\) inside the five sites would require six sites. The variable turn gives each of the needed lengths on that pentagon.

## A family with no condition on the ordering of ports

There is a related direct fourfold descent that does not require fixed numbers at the half-edges. Take disjoint cells of the following two sorts.

* At every pair of used incidences of a wide cell the internal paths include **all four** lengths 3 through 6.
* At every pair of used incidences of a remaining cell there is a path of at most three edges. Actual diameter at most three suffices. No seam can join two such cells.

Take single physical edges between different cells as the seams, ignoring other edges. For a simple circuit visiting w wide cells and b remaining cells, \(b\le w\). In the latter cells fix any of the indicated turns, of total price \(0\le d\le3b\). We must supply a sum in the wide cells given by
\[
                     4(w+b)-(w+b)-d = 3(w+b)-d.
\]
It lies between \(3w\) and \(6w\), so the independent choices realize it. In particular parallel pairs, even with coincident tips on one side, force a physical eight-cycle. The comparison for all nonempty such systems is the same as above. This works with branching, with more than three contacts and with short cycles inside the second sort of cells.

In the cubic case, for example, if one selects three-port wide cells with all three external edges, any remaining connected component of diameter at most three and with at least three edges to the selected cells can be used directly. There is no need for it to be a path or a tree. This complements the different [factor-two calculation](critical_tile_doubling.md). The result also works on a selected subgraph, with unused directions permitted at arbitrary sites, provided the actual seam counts in the quotient satisfy the comparison.

The H and F expansions of [the uniform price note](uniform_price.md#physical-pieces) are covered at price four for every port assignment to a simple cubic base. Resolve each F into its two H components and its central singleton. Each H supplies 3 through 6 internally at every pair, by the checked menus there after subtracting the single seam. The central singletons induce only a matching and isolated sites, since each has two neighbors in H cells. Contract each dimer or singleton as one of the remaining cells. It has respectively four or three external incidences. No condition on the base girth or the short-port pattern is used in this argument.

## Exact physical controls

[The data](turn_models.json) and [the independent verifier](check_turn_models.py) use the following 30 inputs. The SAT search used to find candidate layouts is not used to certify them.

* The two controls of [uniform obstruction](uniform_obstruction.md) together with the 21-site three-port piece of the double. In each case one obtains a fourfold model with the complete graph on four vertices as quotient, using singleton and pentagon turns only. The model in the double already fits in one half.
* Four 24-site and 23 26-site graph6 inputs from the [order-24 file](https://raw.githubusercontent.com/oaustegard/experiments/main/erdos-gyarfas/data/order24_markstrom.g6) and [order-26 file](https://raw.githubusercontent.com/oaustegard/experiments/main/erdos-gyarfas/data/order26_markstrom.g6) mirrored by O. Austegard. The verifier reconstructs the two input files from the supplied edge lists and compares their digests. No completeness claim about the underlying census is needed.

For instance in the 27-site control use singletons 12,19,25 and the pentagon \(3,4,15,8,5\) with values 1,3,1 on \(15,8,5\). The six seams in certificate order are
\[
 (12,0,22,23,25),\ (12,1,7,6,19),\ (12,8),\
 (19,17,21,20,25),\ (19,24,18,5),\ (25,26,2,15).
\]
The three longer four-edge seams form the singleton triangle. A passage between two of these singletons through the pentagon can always be made to cost eight. This does not require an ordinary length-four subdivision in the host.

For every certificate the checker takes one actual path at each specified turn and constructs the full vertex sequence on every simple circuit of the quotient. All 120 triangle lifts have length twelve, and all 90 four-cycle lifts have length sixteen, with no repeated site or nonexistent edge. Run python -B check_turn_models.py. See the [receipt](check_turn_models.txt). The finite controls compare positive witnesses only. The separate obstruction checks are needed for negative statements about ordinary subdivisions.

A universal argument would need a supply theorem for suitable cells and seams, an additional descent for graphs avoiding these systems, or another way of reaching a dyadic length. The local lift calculation is exact at finite orders.
