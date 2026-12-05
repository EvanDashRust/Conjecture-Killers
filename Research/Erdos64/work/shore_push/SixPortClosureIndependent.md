# A second physical check of the six-port closure

Let (G) be a finite triangle-free simple graph of minimum degree at least
three, admitting a carving tree of width at most six. Each carving tree
leaf represents a vertex. The width is the largest number of graph edges
crossing the leaf partition of a tree edge. Internal tree nodes have
degree three. Write (D=\{4,8,16\}).

**Result.** For any vertex (v) and any two distinct physical edges incident
with (v), there exists a simple cycle of length in (D) either avoiding
(v) altogether or using exactly those two incidences of (v).
If (G) has at least 19 vertices, it always has a cycle of length in (D)
avoiding (v). In the order statement take (G) connected, or apply it
to the component of (v). Other entire components also supply a cycle.

This is a written induction with two independent finite calculations. No
new Lean kernel replay was used for this theorem.

## Open physical pieces

At a tree edge keep the vertices on its oriented inward side, all their
internal graph edges, and the multiplicity of incidences leaving each site.
Call such a piece clean if it has no triangle or simple cycle of length in
(D). The induction starts with singleton pieces having three to six stubs.
At a vertex of the carving tree choose two incoming pieces. Every gluing is
specified by a subset of actual pairs of sites, one site in each child,
with no repeated pair. Row and column degrees of this set are at most
the respective stub supplies. Decreasing those supplies and inserting the
edges gives the new physical piece. This includes zero insertions when the
resulting boundary has size at most six.

In the independent check the vertices of a compatibility graph are all
possible joining edges. Two joining edges cannot coexist if internal simple
paths in the opposite children sum to 1, 2, 6 or 14 between their endpoints.
Such paths are private to the two disjoint children and together with the
two links form a forbidden triangle or cycle of length in (D). A repeated
endpoint in one child contributes path length zero there. Repetition of
both endpoints is prevented by using physical site pairs as elements. The
program enumerates cliques exhaustively, enforcing residual degrees at
each step. At every reached boundary of size at most six, a separate
vertex-simple traversal of the entire actual graph tests all four lengths.
If it has already found a cycle, every further gluing that extends the
chosen links retains that cycle. Every surviving graph is written out
including all of its edges.

The independent Python verifier then constructs an explicit bijection
between each survivor and one of the bank models. It tests the entire edge
relation and every physical stub count under that bijection. Color
refinement only prunes the search. It also checks that none of the 90
bank models are isomorphic to one another. Counts by output boundary size
were as follows. There are 4,095 unordered choices of two input models.

| Boundary | Examined by whole-graph traversal | Clean physical gluings |
|---:|---:|---:|
| 0–3 | 0 | 0 |
| 4 | 405 | 1 |
| 5 | 104 | 104 |
| 6 | 2,159 | 2,159 |

The 2,264 isomorphism witnesses cover every one of the 86 nonsingleton
models. Each is obtainable recursively because each child has fewer
vertices than the output. The four leaves and those 86 models therefore
give exactly the clean pieces of width at most six that occur in the
abstract construction. There is no closed clean host.

## Removing specified incidences

Root the given carving tree at the leaf for (v). If (G-v) already
contains a cycle of length in (D), that cycle answers every pair query.
Otherwise (G-v) is clean and must be in the bank. Its stubs terminate at
distinct pairwise nonadjacent sites because the graph is simple and
triangle-free. Exactly nine models satisfy this test. Conversely each
restores to a realizable rooted graph by adjoining a vertex at its stubs
and extending its carving tree. The following uses 1-based bank rows.
Each cycle is counted once by following the path in (G-v) from the
smaller incident endpoint to the larger. Counts include all such simple
paths of lengths 2, 6, 14.

| Bank row | Root degree | Host order | C4 | C8 | C16 |
|---:|---:|---:|---:|---:|---:|
| 34 | 6 | 17 | 4 | 28 | 42 |
| 51 | 6 | 17 | 2 | 33 | 51 |
| 57 | 6 | 17 | 4 | 31 | 48 |
| 58 | 6 | 17 | 5 | 31 | 42 |
| 60 | 6 | 18 | 3 | 39 | 114 |
| 61 | 6 | 18 | 2 | 33 | 111 |
| 75 | 6 | 18 | 2 | 37 | 117 |
| 85 | 6 | 17 | 5 | 33 | 43 |
| 86 | 5 | 16 | 5 | 20 | 10 |

For each model all unordered pairs of distinct root incidences occur on
these cycles. Thus retaining any two suffices. Retaining only one can
leave an acyclic root with a clean remainder. The three order-18 examples
also show sharpness of the universal vertex-deletion threshold 19.

As a second test for the single-marked-edge corollary, the separate
exceptional-cut program enumerated complete physical gluings with an
edge designated among the cut links. Its results are below. A failure
would leave an unhit dyadic behind when at least one admissible mark
survives all path tests. Every graph edge crosses at least its endpoint
singleton cuts.

| Cut size | Side pairs | Matching prefixes | Complete failures |
|---:|---:|---:|---:|
| 3 | 1 | 2 | 0 |
| 4 | 3 | 8 | 0 |
| 5 | 28 | 511 | 0 |
| 6 | 3,240 | 106,969 | 0 |

## Replay

Run from this directory in PowerShell with Python 3.10 or newer and the
Windows .NET Framework C# compiler. Bank SHA-256
`acfda3bbadad328ac030d5d05d50f15633cc9d2b76c5779982437bf7c7032b0e`.

```powershell
$cc = "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
$exe = Join-Path ([IO.Path]::GetTempPath()) 'erdos64_sixport_clique.exe'
$raw = Join-Path ([IO.Path]::GetTempPath()) 'erdos64_sixport_clique_output.txt'
& $cc /nologo /optimize+ "/out:$exe" (Resolve-Path SixPortCliqueAudit.cs).Path
& $exe (Resolve-Path six_port_type_closure.bank).Path $raw
python six_port_closure_audit.py six_port_type_closure.bank $raw
$exe = Join-Path ([IO.Path]::GetTempPath()) 'erdos64_exceptional_cut_mark.exe'
& $cc /nologo /optimize+ "/out:$exe" (Resolve-Path ExceptionalCutMark.cs).Path
& $exe (Resolve-Path six_port_type_closure.bank).Path widthsix
```
