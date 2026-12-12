# Two prescribed disjoint edges through order 23

**Computer-assisted result.** Let \(F\) be a finite simple
undirected graph of order at most 23 and minimum degree at
least three. Let \(e,f\) be disjoint edges on a common simple
cycle, and put \(W=F-\{e,f\}\). If \(W\) contains neither
a square nor an octagon, two simple cycles through both
marks have lengths differing by one or two.

This tests a strengthening of the [general two-mark
theorem](../shore_push/GeneralTwoMarkedEdges.md). The test
does not use that theorem. In a 3-connected graph a common
cycle always exists, for example by applying two disjoint
links between the two pairs of endpoints. The order bound
remains essential to this search. We have no proof here
for unrestricted orders.

## Exhaustive coverage

Use [two_marks_search.cpp](two_marks_search.cpp). Fix a
shortest simple cycle through both marks, of length \(l\).
Deleting the two marks on this cycle leaves disjoint paths
of positive lengths \(a,l-2-a\), with the shorter listed
first. All \(4\le l\le23\) and \(1\le a\le(l-2)/2\) are
tested. Label the paths \(0,\ldots,a\) and
\(a+1,\ldots,l-1\), oriented so the marks join the starts
and the ends. Begin with just this cycle.

In the partial graph choose a vertex whose degree is
below three. Branch over every possible new edge there
to an old site or to one fresh site if room remains.
Vertices of degree three or higher are **eligible targets**.
All vertices have positive degree. If the chosen vertex
needs two new neighbors, add both in increasing order of
their labels. This loses no possibility, since in a given
completion the two neighbors can be chosen together.
Old neighbors precede fresh ones, and the latter may be
renamed freely. Once the vertex has been raised to degree
three it may still receive additional edges later.

The candidate filters are necessary in every completion.

* A chord of either original path would shorten the marked
  cycle. A vertex outside that cycle can see at most one
  vertex on each path. Two neighbors at separation one
  give a cycle through the marks one longer, at separation
  two a square in \(W\), and farther apart a shorter cycle
  through the marks.
* A new edge cannot close an unmarked path of length three
  or seven. The routine `banned` keeps a visited set and
  returns the union of possible endpoints. If the number
  of remaining eligible old neighbors plus all unused
  labels is below the degree deficit, that branch is
  impossible. The ordering requirement applies only to
  the pending second edge at the same vertex.

For every proposed edge between old sites the routine
`probe` traverses all existing simple paths between them,
stopping on a violation. These paths give exactly the new
cycles, as the added edge is unmarked. It rejects a new
square or octagon using no mark. It records in a bit set
the lengths using both marks, rejecting lengths below
\(l\) and differences of one or two. Each accepted length
is inserted immediately, so two cycles first formed by
the **same** edge are compared too. Lengths for cycles
using only one mark are unrestricted. An edge to a fresh
site forms no cycle.

All rejections persist upon edge addition, except that the
label ordering is justified by the choice of branch above.
Thus an embedding in a counterexample can always be
extended until all current vertices have degree at least
three. The code reports any such partial graph even if
other vertices remain available or the graph is not
3-connected. No run below reaches such a graph.

## Replay

Use C++20. The three smaller bounds provide quick runs.
The columns count seed cycles, recursive calls and probes
of proposed old-to-old edges, with multiplicity.

| Order cap | Seeds | Calls | Probes |
|---:|---:|---:|---:|
| 13 | 30 | 10,658 | 16,651 |
| 17 | 56 | 199,321 | 323,474 |
| 21 | 90 | 3,848,718 | 7,353,859 |
| 23 | 110 | 18,853,467 | 39,349,085 |

```sh
scratch=$(mktemp -d)
g++ -std=c++20 -O3 -Wall -Wextra two_marks_search.cpp -o "$scratch/search"
for n in 13 17 21 23; do "$scratch/search" "$n" || exit 1; done
```

A control run replacing all filters in `candidates` after
initialization of `ok` with `return ok;` still closes through
order 13, with 38,121 calls and 280,025 probes. The full
path check in `probe` remains active.

## A control with octagons allowed

Keeping minimum degree three but dropping the octagon
exclusion permits a small example. The following lists
each edge once, by its smaller endpoint. Mark \(02,13\).

```
0  1 2 4
1  3 6
2  3 4
3  6
4  5
5  6 7 14
7  8 9
8  10 11
9  12 13
10 11 12
11 14
12 13
13 14
```

The two parts on \(0,\ldots,6\) and \(5,7,\ldots,14\)
meet only at 5. In the first part a marked cycle either
uses both \(01,23\), or just one of those two and the
path through \(4,5,6\). Thus the lengths are exactly
\(4,7\). Directly the unmarked graph has no square,
and \(5,7,8,10,12,9,13,14,5\) is an unmarked octagon.
This graph has a cut vertex, so is a control only for
the minimum-degree search. It gives no obstruction to
the 3-connected statement.
