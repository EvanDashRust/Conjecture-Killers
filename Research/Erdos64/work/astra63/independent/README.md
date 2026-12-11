# Independent check by actual label multiplicities

For a finite simple triangle-free graph of minimum degree at least three,
fix an edge \(rw\), let \(d=\deg_G r\), and suppose \(|G|-1\le3d+8\).
This computation excludes the absence of both a simple square and a
simple octagon avoiding \(rw\) for \(3\le d\le7\). It gives an overlapping
check of the boundary \(d=7\) in [the written reduction](../incidence.md).
It uses neither the incidence-forest bounds nor the path replays.

## Reproduce

Run in this directory with C++20 and ordinary Python 3. Only a completed
run with all 55 lines ending in `result=EXCLUDED` certifies the stated
finite range. An open leaf prints the graph and exits with status 1.
The controls use weaker degree requirements deliberately.

```bash
set -e
scratch=$(mktemp -d)
g++ -std=c++20 -O3 -Wall -Wextra -pedantic verify.cpp -o "$scratch/verify"
python3 controls.py "$scratch/verify"
for m in 2 3 4 5 6; do
  for e in $(seq 0 10); do
    "$scratch/verify" "$m" "$e"
  done
done > "$scratch/results"
diff -u results.txt "$scratch/results"
```

The reference counts from GCC 14.2.0 on 2026-12-11 are recursive calls,
with possible repetitions. None of these numbers is used for pruning.

| \(d\) | Host graphs | A calls | B starts | B calls |
|---:|---:|---:|---:|---:|
| 3 | 293 | 2,304 | 350 | 22,055 |
| 4 | 1,439 | 23,068 | 6,043 | 155,118 |
| 5 | 12,572 | 163,461 | 25,767 | 113,415 |
| 6 | 49,305 | 487,641 | 28,455 | 61,566 |
| 7 | 261,818 | 1,814,068 | 4,584 | 6,954 |

## Coverage

Work in \(J=G-rw\). Write \(S=N_J(r)\), \(m=d-1\), and let \(A\)
be all vertices outside \(\{r\}\cup S\) adjacent to \(S\). Each host
in \(A\) has a unique label in \(S\) by square exclusion. Every label
has at least two hosts, since \(S\) is independent. Let \(|A|=2m+e\)
and let \(B\) be the remaining vertices. By triangle exclusion in
\(G\), \(w\in B\). The order bound gives
\(1\le |B|\le11-e\), hence \(0\le e\le10\). The root, labels and their
hosts form a fixed depth-two tree once we specify all label sizes.

Call a host active if it has a host neighbor. If two active hosts of one
label have neighbors of different labels, their two incident host edges,
the path through their common label, and the path through the two different
labels and the root form a simple octagon. Indeed the two chosen neighbors
are distinct by square exclusion, and their labels differ from the common
one by triangle exclusion. Thus all chosen neighbors have the same label,
and each active host of this group has just one host neighbor by square
exclusion. Applying the same argument on the other side shows that labels
with at least two active hosts occur in pairs. All active hosts in each pair
form a perfect matching between the two active sets. No edge joins them to
another group.

The verifier orders labels with these pairs first, then the \(q\) singly
active labels, then wholly inactive labels. It tries every ordered division
of the excess \(e\), every legal matching size for each pair, and every
positive-degree graph on the \(q\) singly active hosts. Within-pair host
orders can identify each matching with the identity matching. The graph
on the \(q\) sites is reduced only by permutations of its vertices, retaining
a least edge mask under all \(q!\) permutations. All label sizes are assigned
in every order, so this also covers distinct sizes. The preliminary cycle
check uses just the root, the \(q\) labels and their active hosts, a literal
subgraph. The full graph on the root, labels and all hosts is then checked.

For each deficient host in order, choose enough incidences into \(B\) to
reach degree three. Each choice takes an increasing subset of already
present vertices and any remaining required number of new vertices, named
in order of appearance. An actual completion always supplies such a subset.
No other incidences into \(B\) are forbidden by this choice. Once every
host has degree at least three, choose a deficient vertex of \(B\). It may
take any missing incident edges to **all** existing hosts, other existing
vertices of \(B\), or fresh vertices of \(B\). It fills its deficit in the
same way. At most one vertex of \(B\) may instead use degree two. Until
claimed, that choice is offered at every batch, including batches of size
zero after reducing the requirement. An actual \(w\) reaching degree three
without claiming this option requires no exception. Fresh vertices may
subsequently acquire any permitted edges, even to vertices currently
saturated.

A new edge is forbidden exactly when its endpoints already coincide, are
adjacent, or are joined by a simple path of length 2, 3 or 7. The path
test carries the full visited vertex set, so every forbidden cycle has
its original physical length. A fresh vertex at introduction has one edge
and cannot create a cycle. The only capacity prune compares the remaining
deficit against all individually legal old targets plus the number of
unused slots, allowing the single exception if still available. The
vertex order based on this difference only selects which vertex to fill.
If the current vertices already satisfy the degrees, the verifier
reports an open graph even if the order cap has unused slots. The case
of no vertices of \(B\) cannot pass host filling since the nonempty host
graph is a forest. Every cycle of length at least five in it would contain
a four-edge path forcing active ends of one label, contrary to the paired
matching property. Each recursive step consumes an edge, a site in the
host order, or the exception. No depth or search-size cutoff is used.

## Small controls

`controls.py` assigns every possible edge within \(A\cup B\) by its lower
numbered endpoint on labeled vertices. It checks ordinary simple cycles
and the degrees directly. For label sizes (2,2) and (2,3), one to five
vertices of \(B\), and minimum requirements of one, two and three in \(B\)
with one allowed exception, it compares cumulative existence to the C++
output and checks each positive witness directly. There is only one
unordered size distribution in either case. The relaxed controls test
that the verifier can return genuine open leaves.

On the recorded runs all 30 comparisons passed. The (2,2) case at exact
\(|B|=5\) produced 16,560 labeled graphs at requirement one and 480 at
requirement two. None survived requirement three. A separate build of
`verify.cpp` with `-O2 -fsanitize=address,undefined -fno-sanitize-recover=all -fno-omit-frame-pointer -no-pie`
reproduced all 55 production lines with no sanitizer diagnostics.
