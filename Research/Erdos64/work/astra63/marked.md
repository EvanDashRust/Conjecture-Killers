# A square or octagon avoiding a marked edge through 3d+8

**Computer-assisted theorem, 11 December 2026.** In a finite simple
triangle-free graph of minimum degree at least three let \(rw\) be any
prescribed edge and \(d=\deg(r)\). If \(n-1\le 3d+8\), some simple cycle
of length four or eight avoids that edge. This includes the entire
equality case, with no restriction on the number of components, rings
or path length outside the closed neighborhood. There is no carving
assumption. This does not settle Erdős 64.

In fact take a finite simple triangle-free \(J\) with root \(r\) of
degree \(m\ge2\). All other vertices have degree at least three, except
possibly one vertex at distance at least three from \(r\) (including
infinite distance) of degree at least two. If \(n-1\le 3m+11\), then
\(J\) contains a simple square or octagon. Apply this to \(J=G-rw\).
The triangle ban on \(G\) ensures that \(w\) is outside the first two
layers of \(J\), and \(m=d-1\). No connectivity is assumed.

## Proof and finite coverage

The [incidence argument](incidence.md) uses exactly these assumptions
on \(J\). The possible exceptional vertex can be omitted, which only
strengthens the degree conditions. It excludes \(m\ge6\). It remains to
exclude \(m=2,3,4,5\), here indexed by \(d=m+1\) even for general \(J\).

Use just the following seed in [marked.cpp](marked.cpp). Give the root
its \(m\) neighbors (labels), and choose two additional neighbors of
each label. All \(2m\) chosen vertices are distinct by square exclusion,
and outside the first layer by triangle exclusion. The known edges
form a tree. More edges are allowed, including *additional* neighbors
of the labels. This uses \(1+3m\) vertices, leaving at most eleven fresh
vertices, including any possible exception. In particular we never
assume the labels have full degree three.

Maintain a subgraph of any putative example, with an optional vertex
already designated as the exception. Repeatedly select one vertex
short of its required degree. The root and labels are never deficient.
Branch over every possible new incident edge to an old vertex other
than the root, and over one edge to a fresh vertex if room remains.
The names of unused vertices impose no conditions, so a single fresh
choice covers every possible new neighbor. Endpoints already meeting
degree requirements can still receive edges. When a fresh vertex later
needs a neighbor, the legal targets include all labels, other chosen
hosts, and vertices introduced earlier. When a vertex outside the seed
reaches degree two without a label neighbor it may also be designated
as the sole exception if none has been designated. A possible exception
that reaches degree three needs no special treatment.

Forbidden edges are loops, duplicates, edges to the root, edges from
the designated exception to labels and edges completing a triangle,
square or octagon. For the last test, recursive bit masks visit simple
paths of lengths 2, 3 and 7 from the selected vertex. The next step
omits the entire visited set. The *last* step may union its possible
endpoints because the prefix already has distinct vertices. An
eligible old neighbor is counted even if another proposed edge would
be incompatible with it. Prune only if this upper bound plus *all*
unused vertices plus the available one-unit exception allowance
falls short of the degree deficit. Selection by smallest option
count merely orders the search.

Consequently if a state embeds in a putative example with a compatible
exception status, at least one child still embeds, renaming a fresh
vertex when needed. If the selected degree-two vertex is the actual
exception, the designation branch suffices. Each child consumes a new
edge or the single designation. All budgets are finite. If all
currently visible degrees suffice, even before exhausting the order
bound, the program prints the state and exits with a nonzero status.
This also covers disconnected inputs and possible unseen components.
A diagnostic node limit returns an error and is disabled in the proof.

**Optional symmetry.** When the selected vertex is outside a chosen
pair, its two interchangeable hosts having equal open neighborhoods
may be swapped. Entire unused stars (label of degree three and both
chosen hosts still leaves) may be permuted among themselves while
fixing the star containing the selected vertex. The chosen vertex and
the optional exception stay fixed. These are automorphisms of the
partial graph respecting all conditions on future edges. Both modes
were run to completion.

| d | Order cap | Calls without symmetry | Calls with symmetry |
|---:|---:|---:|---:|
| 3 | 18 | 163,992 | 100,722 |
| 4 | 21 | 2,008,488 | 378,486 |
| 5 | 24 | 22,209,710 | 896,410 |
| 6 | 27 | 131,269,136 | 1,286,865 |

All eight runs closed with zero surviving leaves. Counts include
repeated partial graphs. The [second implementation](independent/README.md)
instead chooses all actual label sizes, determines the entire host
graph and then fills incidence sets in batches. It excludes all 55
degree and excess cases through \(d=7\), including overlap with the
analytic range. Its correctness through \(d=6\) does not require
the incidence bound.

## Replay

From this directory use C++20 and Python 3. The first loop is sufficient
for a fast replay. The second checks the same result without any
automorphism rule.

```sh
set -e
scratch=$(mktemp -d)
g++ -std=c++20 -O3 -Wall -Wextra marked.cpp -o "$scratch/marked"
python3 check_small.py "$scratch/marked"
for sym in 1 0; do
  for d in 3 4 5 6; do "$scratch/marked" "$d" 11 0 "$sym"; done
done
```

The Python control compares all node and prune counts without symmetry
for remainders zero through four, using explicit lists of simple paths.
The second implementation also has independent labeled controls with
positive witnesses. None of these results rely on Vivian's numerical
cutoffs, private attachments, or an external conjecture. The graph
argument and calculations have no Lean certification.
