# Pass 936 — Leviathan: exact twelve-site extension connector holes and compulsory exterior degree

An auxiliary independent research check proposed a stronger finite matrix for the Pass934 twelve-site augmented bases and a complete census of possible internal chords. The two calculations are independently reproduced here, with deterministic source and exact receipts. They complement Pass935's uniform bounded degree-repair closure by revealing much stronger original geometric separation and genuine compulsory exterior incidences. No asymptotic inference is taken from the finite census.

## 1. Full literal hub menus

Use the bare diagonal pentagon v-p-w-c-b-v and the actual exterior eight-edge route p-a1-a2-a3-a4-a5-a6-a7-c. The designated base consists of these twelve sites; s-v and b-y are its hub incidences. The actual graph may include additional chords. For the following lower-bound menus retain just the specified literal edges. Enumerate every simple path from a root to its chosen hub whose interior avoids both hubs.

```
root     to s                        to y
p        2,5,11                      3,4,10
c        3,4,10                      2,5,11
w        3,4,11,12                   3,4,11,12
a1       3,6,10,11                   4,5,9,12
a2       4,7,9,10                    5,6,8,11
a3       5,8,9                       6,7,10
a4       6,7,8,9                     6,7,8,9
a5       6,7,10                      5,8,9
a6       5,6,8,11                    4,7,9,10
a7       4,5,9,12                    3,6,10,11
```
The saturated v,b have no exterior contacts other than their own hubs. Each of the displayed paths is a real path inside the literal twelve-site base with one final hub incidence; extra edges do not invalidate it. A spare untouched augmented base supplies the three independent-choice s-y prices 3,6,12. The price twelve uses s-v-p, the eight-edge extension, and c-b-y. At least twenty-four augmented bases suffice to ensure a spare disjoint from any connector of length at most twenty internally off its endpoint bases and hubs: its at most twenty-one actual sites meet at most that many disjoint bases, and the endpoint indices are excluded. One uses just one spare route in each tested alternative.

For each of the 55 unordered pairs of exterior-root types form all common-hub sums and all opposite-hub sums plus one of 3,6,12. A physical connector of length d between two different bases cannot hit a power of two after adding any one of these genuine exterior prices. Exhaustive integer comparison for 1<=d<=20 against powers 4,8,16,32,64 gives the **entire list of surviving entries**:
```
p,p       {13}
c,c       {13}
a2,a3      {8}
a5,a6      {8}
all other pairs: empty.
```
The connector must avoid the two endpoint bases internally and both hubs, with a real spare base disjoint from the connector. These are necessary price tests, not a claim that the four survivors occur. In particular there is no such exterior connector through price seven, and the entire range 9..12, 14..20 is also excluded. This is stronger than the no-adjacency/no-common-neighbor closure of Pass935 and applies to the original actual twelve-site bases, not automatically to their grown closures.

## 2. Compatible eight-edge links form a matching

Consider a genuinely internally vertex-disjoint family of eight-edge connectors off all original bases and hubs, with the allowed indexed roots from the above table. Two connectors incident to one middle base and different outer bases can concatenate using an actual portion of that middle base's indicated a1..a7 path. All possible participating roots a2,a3,a5,a6 are within distance four of each other along it, with distance zero allowed when the roots coincide. The resulting actual exterior connector between the other two bases has price in [16,20]; it misses the endpoint bases internally and each hub. Choose another enlarged base for the real spare price outside this path. The full matrix excludes every such price. Thus the compatible eight-edge link incidence graph has no two-edge path on three distinct base indices. Its components contain at most two indices. Intersecting paths are not silently declared compatible.

## 3. A finite chord census forces full-degree exterior obligations

The only possible additional internal chords have endpoints among the ten displayed roots, since v,b are true saturated cubic sites. Exhaust all single candidate chords, preserving C4/C8 exclusion inside the base with its hub incidences and excluding any actual s-y path whose price plus one of the genuine independent spare prices 3,6,12 is dyadic. This gives exactly fourteen individually permissible chords:
```
p-a2, p-a5, p-a6, c-a2, c-a3, c-a6,
a1-a3, a1-a6, a1-a7, a2-a4, a2-a7,
a3-a5, a4-a6, a5-a7.
```
All trials are on the whole literal local graph, not a quotient. Then recursively enumerate every subset of these fourteen edges, pruning only when an already-created local C4/C8 or forbidden actual hub path persists under further edge additions. Because these are monotone forbidden witnesses, any allowed final subset is retained in this search. The 86 surviving subsets have the following number of a1..a7 still of **internal** degree two:
```
internal degree-two a_j count    2   3   4   5   6   7
number of subsets                4  19  30  26   6   1
```
In every case w also has internal degree two: no chord at w is permitted. Now at most one base in the disjoint bank can supply an actual s-y path of length eight, because two such actual paths would produce a C16. Discard chord subsets with that price. The remaining 26 subsets have degree-two counts:
```
                               3   4   5   6   7
number of subsets              3   8  10   4   1
```
Therefore, apart from at most one exceptional base and the one possible original low vertex, every extended base owes at least one actual outside incidence at **at least four distinct sites**: at least three of its a sites and w. They cannot be repaired merely by unexamined chords within the twelve-site skeleton. Hub contacts are outside the base as usual; the census is deliberately conservative in ignoring additional forbidden configurations involving the rest of H. Any such configuration can remove allowed subsets, never create additional ones.

## 4. Relation to the main frontier

The original extended bases now have strong interbase holes and an explicit minimum exterior degree footprint. Pass935 can absorb low sites into absolute bounded 2-connected closures and contract a positive fraction, subject to its qualitative finite-test input. The present finite theorem does not assert that the closures inherit the same price matrix or that every external incidence is private. The next step is to exploit the required exterior roots and the nearly empty actual connector matrix while controlling the grown closures or extracting disjoint long components. An actual absolute ceiling on the original series classes is still missing. BC-WEAK and BC-STRONG remain open.

[Independent replay](check_pass936.js) and [receipt](check_pass936.txt) enumerate all literal menus, all 55 connector entries, and every admissible chord subset, reproducing the proposed finite counts exactly.
