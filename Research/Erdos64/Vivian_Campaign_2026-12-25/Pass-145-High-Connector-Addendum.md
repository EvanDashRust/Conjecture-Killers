# Pass 145 addendum — High connector classes and dyadic-scale incidence lifting

**Restricted physical completion obstructions.** This addendum uses the fixed explicit N6 module and its four residual ports A/B from Passes 144–145. Independent connector copies may now come from the old full corrected catalogue (not first-new-square types). All connector ports attach only to N6 residual ports; all residual N6 and connector stubs are consumed. Each N6 previously had its two other ports consumed. We prove two complementary results: an unconditional obstruction when no degree-four connectors occur, and an obstruction conditional on true minimum host order when *all* connectors have degree at least four. A mixture of degree-four connectors and direct/ordinary three-port connectors is not covered by either result.

Replay and data: [N6HighConnectorScan.js](N6HighConnectorScan.js), [N6SpecialQ4Replay.js](N6SpecialQ4Replay.js), [N6HighConnectorData.json](N6HighConnectorData.json). The exact aggregate scan and physical disjoint-path check were executed, and the Q4 special-pair check uses the replayed 36 full canonical signatures; the standalone Q4 wrapper was syntax checked.

## 1. Pair-cost masks

For each incidence-cycle visit, group the N6 residual internal turn X (A or B) with the next independent connector turn S and two interface edges, obtaining the exact cost mask X+S+2. For a direct edge the mask is X+1. Label direct edges D and ordinary connector classes by their degree.

The complete old catalogue scan gives the following minimum full-extrema surplus and maximum successive gap, by connector class:
```
class       D  3   4  5  6  7   8  10
surplus     1  0  -2  0  6  8  11  29
max gap     6  6   5  4  6  7   5   1
```
Only two individual aggregate masks lack a power of two: both are type A with old degree-four connectors of respective internal turns {1,5,6} and {1,5,6,8,9}. All other aggregate masks contain a power, so these are the only possible repeated incidence contacts between a single N6 and a single connector.

### Two-mask seed with a high connector

Use the inclusion-minimal antichains of the aggregate masks by class. For all 25 unordered pairs of classes drawn from D,3,5,6,7,8,10 with at least one class >=5, compute the exact sum antichain. In every pair there is a contiguous run of width at least six and surplus at least zero, in every possible choice of the two masks. (The worst surplus is zero, for classes 3 and 5 or 5 and 5.) Since all remaining classes in this list have gap <=7 and nonnegative full-extrema surplus, adding any sequence of them preserves a qualifying interval and cannot reduce its margin. Thus any incidence cycle using at least one >=5 connector and at least two N6 copies contains a physical dyadic. Repeated contact cycles with just one N6 are already excluded for these connectors.

It follows that if there are no degree-four connectors, the incidence graph is simple and every cycle involving a >=5 connector is forbidden. All remaining cycles are exactly the low-class possibilities of Pass 145: C4 only S/T with A/A, C6 only direct/direct/direct with A/A/A, and no longer cycle. The same block-tree proof applies, because a cyclic block cannot contain a high connector (every vertex of a nontrivial 2-connected block lies on a simple cycle), and the low blocks have at least two module vertices of degree two in the block. A leaf bridge is impossible at minimum degree two. Therefore **no cubic dyadic-free completion by any mixture of direct edges and independent old deg 3/5/6/7/8/10 connectors is possible**, even without a minimum-order hypothesis.

## 2. All old connector degrees >=4: scale transfer for a dyadic incidence cycle

Now allow degrees 4,5,6,7,8,10 in arbitrary mixtures, with no direct or degree-three connectors. The 13 inclusion-minimal aggregate masks across these classes give 23 inclusion-minimal two-mask sums. Exactly 22 are full integer intervals; the remaining one is
```
[14,20] union [22,28] union [30,36].
```
Every retained pair mask has extrema (a,b) satisfying
```
b >= 36, a <= 42, b >= 3a-32.
```
Every contiguous pair mask has width >=16. The exceptional mask has gap two, and adding it to itself gives the full interval [28,72]. Hence the sum of any m>=2 retained pair masks is an exact full interval (start with a contiguous mask or two exceptional ones and add the rest). For m=1 the exceptional mask contains 32 directly.

Consider a simple incidence cycle with k=2m distinct N6 copies and k distinct connector modules, with k>=2 a power of two. Group its k actual aggregate masks into m pairs, and choose an inclusion-minimal pair mask contained in each actual pair sum. For m>=2, their full sum interval [L,U] satisfies U>=36m, L<=42m and U>=3L-32m. If L<=32m it contains 32m. Otherwise U>=3L-32m>64m and L<=42m<64m, so it contains 64m. Both candidate integers are powers of two since m is a power of two. For m=1 the same endpoint argument applies to contiguous pair masks and the exceptional mask explicitly contains 32. Thus **every incidence cycle of dyadic length lifts to some physical dyadic cycle**, even when the independent connector modules of degrees4,5,6,7,8,10 are mixed arbitrarily. No assumption that a single common power is present in each turn is necessary. This is a scale-transfer theorem, not the claim that every shorter or non-dyadic incidence cycle lifts.

## 3. Removing double contacts without losing minimum degree

The incidence graph may initially have repeated edges between one N6 and one connector. The one-mask exact scan says that such a repetition is possible only at a degree-four connector with one of the two special turn types S={1,5,6} or {1,5,6,8,9}, and at an A-pair of the N6 residual ports. Three parallel incidences are impossible because any three distinct residual ports of an N6 include a cross B-pair.

The full corrected Q4 replay checks all 36 signatures: precisely two have an eligible special turn, one state of order8 with {1,5,6} at a single pair, and one state of order10 with {1,5,6,8,9} at a single pair. Neither contains a second special pair. Thus a Q4 connector cannot double-contact two distinct N6 copies.

Likewise an N6 cannot double-contact two distinct Q4 connectors. Its two double contacts would consume its two same-side A-pairs {2,3} and {4,5}. On the physical N6, both cross pairings admit two simultaneously vertex-disjoint paths of length5 each (indeed each of the four length pairs (5,5),(5,6),(6,5),(6,6) is attainable for either cross matching, directly checked in the concrete graph). Connect these two paths through the two Q4 connectors, each using the actual special turn of length1. The four interface edges produce a physical simple cycle of length 5+5+1+1+4=16, impossible. Hence the double contacts form a matching between N6 and Q4 vertices.

Delete one incidence edge from each double contact, retaining a representative actual connector. No vertex loses more than one edge. The resulting incidence graph is **simple of minimum degree at least three**, because originally N6 vertices have degree four and connectors degree at least four. There is no assertion that deleting physical edges preserves a graph's minimum degree; this is an auxiliary simple graph on the module copies.

If the physical host is a true minimum-order counterexample to Erdős #64, this incidence graph has strictly fewer vertices (each N6 copy alone has 14 physical vertices). By minimality it must have a simple dyadic cycle. The scale-transfer theorem of Section 2 lifts it to a physical dyadic cycle, contradiction. Therefore **a true minimum counterexample cannot consist of these N6 copies joined at their residual ports to independent old connectors all of degrees >=4**, even if the connector degrees vary. This conclusion does use true minimum-order comparison; it is not an unconditional assertion on arbitrary hosts.

## 4. A useful constraint for the remaining mixed case

In a graph containing the omitted mixture (old Q4 connectors plus degree-three or direct connectors), form a special-pair projection on N6 copies. Each actual Q4 that has its unique special port pair contributes an edge between the two N6 copies attached at that pair (a loop for a double contact). All nonloop edges of this projection form a simple forest. To see this, for every turn A/B of an N6 and either special Q4 connector turn, form the aggregate cost. Their four masks have full-extrema surplus >=4 and gaps at most two. Any pair of these masks gives a contiguous run of width>=6 and surplus>=8 (ten unordered pairs verified exactly). Thus any simple cycle of at least two distinct N6 vertices and distinct special connectors, including a parallel-edge 2-cycle, lifts via a two-mask seed and full-extrema addition. This excludes parallel edges and ordinary cycles. Loops can occur, but by Section 3 they are vertex-disjoint.

The resulting special forest controls a possible deletion scheme: for a tree component with at most one loop, orient its edges away from a root (choose the loop vertex if present) and delete the special incidence at each assigned endpoint, with the loop assigned its own vertex. Each N6 loses at most one edge. Components with two or more loops are not covered by that orientation. Further, ordinary connectors of degree three and formal direct nodes of degree two change the minimum-degree comparison, and their combined path masks can fall into different dyadic scale bands. No claim of closure for the remaining mixed case follows.

## Limits

These results require the exact fixed N6 residual signature and independent old connector copies, not arbitrary new-square signatures or connector components joined together. The unrestricted Erdős conjecture remains open. The useful next task is to resolve the mixed degree-four/ordinary interface, possibly by exploiting the special-pair forest and true minimum host structure, rather than extending arbitrary square contractions without control.
