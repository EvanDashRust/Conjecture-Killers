# Uniform subdivision obstructions in triangle-free cubic graphs

A **donor** is a nonempty finite simple graph of minimum degree at least
two with at most one vertex of degree two. A length-\(\ell\) model replaces
each donor edge by a path of exactly \(\ell\) edges, with all internal
vertices distinct and disjoint from the donor vertices. We seek the model
as a subgraph. In a subcubic host every donor vertex has degree three,
apart from the possible single bivalent.

**Counterexample.** There is a 3-vertex-connected cubic graph on 42 vertices
with no \(C_3,C_4,C_8\) and no length-two or length-four model. It also
excludes every uniform length \(\ell\ge 8\) by size. There are infinitely
many 3-vertex-connected cubic examples for the lengths two and four. A
separate 27-vertex example is 2-connected and cubic except at one bivalent.

All these hosts contain a simple \(C_{16}\). They refute the proposed
uniform reduction under the stated short-cycle exclusions. They do not
refute the Erdős–Gyárfás conjecture. The claims concern a single common
length across the whole model.

## A finite boundary calculation

At a cubic host vertex put an outward label on each incident half-edge.
Label 0 means unused. Labels 1 and 2 are opposite ends of an edge joining
a donor vertex \(A\) to its first neighbor \(B\), in that order. For
length four, labels 3 and 4 are opposite ends of an edge joining \(B\)
to a midpoint \(M\), in that order. The reversal map is therefore
\(\rho=(1\ 2)(3\ 4)\), fixing 0.

Use all permutations of the following triples.

| Site | Length two | Length four | Cost |
| --- | --- | --- | --- |
| Unused | 000 | 000 | 0 |
| Trivalent donor vertex | 111 | 111 | 0 |
| Bivalent donor vertex | 110 | 110 | 1 |
| First neighbor | 220 | 230 | 0 |
| Midpoint | — | 440 | 0 |

The total cost is at most one. The flag for a nonempty model records
whether any donor vertex has appeared. A bivalent host site has one
extra slot fixed to 0. In a fragment each **port** is a bivalent site
whose extra slot instead records the outward label of its future joining
edge.

Any model induces such labels. Conversely, on a closed graph the triples
force the used paths to be \(A B A\) or \(A B M B A\), respectively,
with pairwise disjoint interiors. A length-two loop is impossible in a
simple host. A length-four loop would give a \(C_4\). Parallel donor edges
would give \(C_4\) or \(C_8\). Thus on the hosts at issue the local test
is exact. Only necessity is needed to exclude a model.

For a fragment, record the minimum cost up to one for each pair consisting
of the ordered outward port word and the donor-presence flag. The supplied
checker processes vertices in a fixed order. Initially the frontier word
is empty, the flag false and the cost zero. At each vertex try every
permitted triple whose labels toward earlier vertices are the reversals
of the labels already stored. Erase those completed edges, keep all other
frontier labels, append the labels toward later vertices and external
ports, take the logical OR of the flags, and add the new cost. Group
identical frontier words and flags by minimum cost, discarding costs above
one. By induction the table contains the exact minimum cost for every
extendible or partially labeled state through the processed prefix.
Future checks see only the frontier and flag, and all costs are
nonnegative. After the last vertex only the port slots remain.

## The 21-vertex fragment and its double

Let \(F\) have vertices \(0,\ldots,20\) and ordered ports \((18,19,20)\).
Its edges are

~~~text
0-1 0-5 0-17 1-10 1-14 2-7 2-12 2-14 3-4 3-12 3-20
4-8 4-9 5-13 5-16 6-17 6-18 6-19 7-8 7-20 8-15 9-13
9-14 10-11 10-15 11-13 11-17 12-16 15-18 16-19
~~~

The ports are independent. The graph \(F\) has no \(C_3,C_4,C_8\), and
adjoining one common neighbor of all three ports gives a 3-connected
graph. This last auxiliary graph is used only for connectivity. One
16-cycle in \(F\), closed back to its first vertex, is

~~~text
0 1 10 11 17 6 18 15 8 4 9 14 2 12 16 5
~~~

The finite calculation gives the following data. State counts retain the
flag, while the lists of words suppress it.

| Length | States of cost at most one | All cost-zero words | Words absent at both costs and either flag |
| --- | ---: | --- | --- |
| 2 | 4 | 000 | — |
| 4 | 76 | 000, 121, 142, 211, 220, 221, 412 | 110, 112, 122, 212, 231, 321 |

In both rows the word 000 with flag true is absent at both costs. The
last column lists only the absences needed for the double.

Form \(G_{42}\) from two copies of \(F\), adding the edges
\((18,39),(19,40),(20,41)\) after increasing the second copy's numbers by
21. Direct deletion of every set of at most two vertices verifies
3-connectivity. Direct enumeration gives respective simple-cycle counts
\(0,0,8,17,20,0\) at lengths 3 through 8.

In a putative model one copy has cost zero. Its nonzero words, if any,
require precisely the opposite words in the last column of the table on
the other copy. These are absent. Thus both words are 000 and neither
copy contains a donor vertex, a contradiction. The checker also runs the
full transfer on \(G_{42}\) without ports.

A subcubic donor has at least four vertices, since on three vertices the
only simple graph of minimum degree two has three bivalents. Its degree
sum is at least \(3\cdot4-1=11\) and even, so it has at least six edges.
For any uniform \(\ell\ge8\) the model has at least
\(4+6(\ell-1)\ge46\) vertices. This proves the extra size exclusion on
\(G_{42}\).

## Infinite 3-connected family for lengths two and four

Take any simple 3-connected cubic base with a Hamilton cycle of length
\(N\ge8\). Replace each base vertex by \(F\), connecting ports 18 and 19
to the preceding and succeeding blocks on the cycle and port 20 along
the remaining perfect matching. For example, use a cycle of length
\(N=2m\), \(m\ge4\), plus the matching between opposite vertices. Deleting
one vertex or two consecutive vertices leaves a connected path in the
cycle. For two nonconsecutive deletions, number the deleted vertices
\(0,d\) with \(2\le d\le m\). Every vertex strictly between them on this
arc has its opposite vertex strictly inside the other arc. The matching
joins the surviving paths.

The resulting \(21N\)-vertex graph is cubic and simple. Any cycle crossing
between blocks projects to a nonempty closed trail of the simple base,
using at least three distinct joining edges. Between consecutive joining
edges it travels at least two edges inside a block because the ports are
independent. Such a cycle has length at least nine. Cycles inside one
block satisfy the required exclusions.

For 3-connectivity, first suppose no block loses more than one vertex
in a deletion of at most two vertices. Each block stays connected since
its capped graph is 3-connected. At most two joining edges disappear.
A simple cubic 3-connected base has no edge cut of size at most two.
Indeed, each side of such a cut would have at least three vertices by
simplicity and cubicity, and deleting the endpoints on one side would
disconnect the base. If both deleted vertices lie in the same block,
the other blocks stay connected by 3-connectivity of the base. In the
affected block every surviving component retains a port, since adding
the common cap vertex makes the punctured block connected. Each such
component has a joining edge to an intact block.

For the label obstruction designate one block as exceptional, choosing
the block of positive cost if one exists. Every other block is good and
has a cost-zero word. At length two all good words are 000, forcing the
exceptional word to be 000 as well, which rules out a donor.

At length four the first two entries of every good word are either both
zero or both nonzero. The good blocks form a path along the Hamilton
cycle, so the same alternative holds throughout that path. In the zero
case all good words are 000 and the exceptional word is forced to be
000. In the nonzero case classify the good words by their first two
entries.

* **22** occurs at most once. Give labels 1 and 3 charge \(+1\), labels
  2 and 4 charge \(-1\), and 0 charge zero. Charges on the Hamilton cycle
  cancel across every joining edge. A good 22 pair contributes \(-2\),
  all other good pairs contribute zero, and the exceptional pair can
  contribute at most \(+2\).
* **14 or 41** occurs at most twice. Each 4 needs an opposite 3 along
  the cycle. Only the exceptional block can supply a 3.
* **12 or 21** occurs at most three times. Its last entry is 1. Each
  matching partner must have last entry 2, available only on a good
  14 or 41 block or on the exceptional block.

This allows at most \(1+2+3=6\) good blocks, contradicting \(N-1\ge7\).
The same internal \(C_{16}\) occurs in every block.

## A separate one-bivalent host

Let \(H\) have vertices \(0,\ldots,26\), with sole bivalent vertex 26
and all other vertices trivalent. Its edges are

~~~text
0-12 0-16 0-22 1-7 1-11 1-12 2-9 2-15 2-26 3-4 3-5
3-7 4-15 4-16 5-8 5-18 6-7 6-14 6-19 8-12 8-15 9-13
9-22 10-11 10-17 10-23 11-18 13-14 13-21 14-16 17-19
17-21 18-24 19-24 20-21 20-24 20-25 22-23 23-25 25-26
~~~

The checker verifies 2-connectivity, counts \(0,0,2,10,18,0\) at cycle
lengths 3 through 8, and verifies a \(C_{16}\). With vertex 26 treated
as a port, the only zero-cost word at either length is 0. Word 0 with
flag true never occurs at either cost. Taking the port unused proves
the obstruction on \(H\). Joining two copies at their ports gives a
54-vertex cubic example with a bridge by the same cost-zero argument as
for the double of \(F\).

A second check on \(H\) avoids the boundary calculation altogether. In
any model the donor sites form an independent set \(A\) because adjacent
donor sites must both forgo their mutual edge, forcing two bivalents.

* At length two the number of odd columns, given by the size of the
  symmetric difference of the neighborhoods of \(A\), must be at most
  the number of omitted spokes. Including the cost of using the physical
  bivalent as a donor site gives the necessary inequality
  \(\left|\mathop{\triangle}_{a\in A}N_H(a)\right|+[26\in A]\le1\).
  The minimum over all 134231 nonempty independent sets is two.
* At length four, writing \(a=|A|\) and \(d\in\{0,1\}\) for the number
  of donor bivalents, the model uses \(a+3(3a-d)/2\) vertices, with
  \(d\equiv a\pmod2\). Only \(a=4,5\) fit. Try every feasible omitted
  spoke, including no omission if \(d=0\) or vertex 26 supplies the
  bivalent. For \(a=4,5\) respectively there are 6625 and 242163 starts.
  Of these, 688 and 7055 have distinct first neighbors. In each such set
  pair the first remaining neighbor with every possible partner and
  every available common midpoint off the donor and first-neighbor
  sets, removing the midpoint before recursion. No pairing completes.

## Independent direct check on the 42-site double

The [second checker](check_uniform_direct.py) reads only the 21-site edge list from the first file. It uses the [spoke criterion](uniform_arms.md#the-exact-cost-of-pairing), with no half-edge transfer.

At length two the branch set is independent and the symmetric difference of its ordinary neighborhoods is zero or a singleton. Binary elimination gives rank 38 for the 42-site adjacency matrix. None of the 47 nonempty solutions with these allowed right sides is independent.

At length four the donor order r must be from four through seven by the same site count as for H. Its bivalent count is \(r\bmod2\). For even r enumerate all disjoint full closed stars. For odd r first prescribe the one bivalent branch and which of its three spokes is not used, then take disjoint full stars on the other branches. Only the **retained** tips at the partial star need to be distinct from other tips. Pairing all retained tips is now necessary. The [direct receipt](check_uniform_direct.txt) gives 1,627,264 systems over these four orders. Every system has at least two odd components, making a complete pairing impossible even after the optional loss has already been specified. The two programs thus test different descriptions of the same exclusion. No graph-order enumeration is needed.

## Reproduction

Run the standard-library checkers together in this directory with assertions enabled.

~~~text
python -B check_uniform_obstruction.py
python -B check_uniform_direct.py
~~~

The [first receipt](check_uniform_obstruction.txt) contains the expected
output. Fixed vertex orders affect running time only. Positive controls
use uniform subdivisions of \(K_4\) and of \(K_4\) with one edge split by
a bivalent donor vertex. All graph data used by the certificate are literal
in the checker. No search or external graph database is required.
