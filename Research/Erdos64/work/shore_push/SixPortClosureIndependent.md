# Independent physical verification at carving width six

In every finite triangle-free simple graph of minimum degree at least three
and carving width at most six, fix a vertex v and any two distinct incident
edges. Some simple cycle of length 4, 8 or 16 either avoids v or uses exactly
those two incidences at v. Thus one may delete every other incidence at v.
If the graph has at least 19 vertices, a cycle of these lengths always avoids
v. In a disconnected graph an entire component away from v already suffices.

The one-defect calculation below also gives vertex avoidance at a named
degree-two site when another vertex has degree two and all others have
degree at least three. Neither proof assumes cubicity or connectivity.
These are written inductions with independently implemented finite
certificates. No new Lean theorem was checked.

## Physical gluing

The leaves of a carving tree are the actual graph vertices, its internal
vertices have degree three, and its width is the maximum number of graph
edges crossing a displayed cut. For a planted side retain every physical
vertex, every internal edge, and the number of external incidences at each
site. A piece is clean if it contains no triangle or simple cycle of length
4, 8 or 16. The ordinary leaves have 3, 4, 5 or 6 incidences.

Every gluing of two children is specified by a subset of actual site
pairs, using no pair twice, with the numbers used at each site bounded
by its remaining external incidences. The children have disjoint vertex
sets. All unconsumed incidences become the parent boundary. This includes
zero joining edges if the output boundary permits it. Distinguishing
different sockets at one site does not change the physical graph.

In SixPortCliqueAudit.cs the vertices of a compatibility graph are the
possible joining edges. Two choices are incompatible if some pair of
internal simple paths between their ends, one in each child, has total
length 1, 2, 6 or 14. Those paths and the two edges form a physical
forbidden cycle. A shared site on just one side contributes a path of length
zero there. The program enumerates all remaining cliques respecting site
capacities. At each reached boundary of size at most six, it independently
searches the entire physical graph for simple cycles of all four lengths.
If a cycle already exists, any extension retains it. Every clean model
it accepts is exported with all actual adjacencies.

The two isomorphism checkers refine vertex colors to select possible
bijections. Each accepts a mapping only after checking all edge incidences
and all stub multiplicities at every site. Color or hash agreement alone
never certifies an isomorphism. Models are independently tested for cycles,
distinctness, degree conditions and reachability. Every nonsingleton output
can be generated from smaller children, so induction supplies realizability.

## Ordinary closure

The 90 bank models comprise four singleton leaves and 86 other models.
Among all 4,095 unordered side pairs, the independent whole-graph tests
and clean physical outputs had these counts:

| Output boundary | Whole graphs tested | Clean physical gluings |
|---:|---:|---:|
| 0–3 | 0 | 0 |
| 4 | 405 | 1 |
| 5 | 104 | 104 |
| 6 | 2,159 | 2,159 |

All 2,264 outputs explicitly matched unique bank models. All 86
nonsingleton models were reached. No closed clean graph exists.

Root the carving tree at v. Unless a qualifying cycle already avoids v,
the body G−v must be clean. Its stubs occur at distinct pairwise nonadjacent
sites since restoring v gives a simple triangle-free graph. Exactly nine
models pass that test. Conversely each restores to an actual rooted graph
by adding one vertex at those stubs. Below are the counts of its simple
cycles, with one-based model numbers. The programs count each cycle by
the simple path in the body between its smaller and larger neighbors of v.

| Bank row | Root degree | Order | C4 | C8 | C16 |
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

Every unordered pair of distinct incidences at the restored vertex occurs
on some cycle of one of these lengths. The order-18 models show that the
threshold 19 is sharp. Retaining only one edge at the root in any of
these examples leaves the cycle-free-at-these-lengths body unchanged.

The independent crossing-edge test enumerated physical matchings of
the two sides of a cut, tracking every possible mark on a joining edge.
Only complete joins whose chosen mark meets all qualifying cycles can
survive. The search found none, independently verifying the single-edge
deletion consequence.

| Cut size | Side pairs | Visited prefixes | Complete failures |
|---:|---:|---:|---:|
| 3 | 1 | 2 | 0 |
| 4 | 3 | 8 | 0 |
| 5 | 28 | 511 | 0 |
| 6 | 3,240 | 106,969 | 0 |

## One true bivalent site in a planted piece

Use one exceptional leaf with exactly two incidences. Every ancestor
on its route to the root now combines an ordinary side with one side
containing exactly this degree-two vertex. With 90 ordinary sides and
8,502 one-defect sides, the second replay checks all 765,180 ordered
ordinary–defect pairs. It never needs to join two defect-containing sides.

| Output boundary | Whole graphs tested | Clean physical gluings |
|---:|---:|---:|
| 0 or 1 | 0 | 0 |
| 2 | 1 | 0 |
| 3 | 352 | 1 |
| 4 | 4,040 | 524 |
| 5 | 10,178 | 10,178 |
| 6 | 109,275 | 109,275 |

All 119,978 outputs matched fixed models by explicit physical bijections.
The 8,502 defect models were pairwise nonisomorphic and all 8,501
nonsingleton models were reached. The only model with at most two outlets
is the original degree-two singleton with two stubs at the same site.
Restoring a distinct degree-two root there would require two parallel
edges. Consequently, root the tree at either of two degree-two vertices
in a simple triangle-free graph, all other degrees at least three. If
the remainder lacked C4, C8 and C16, it would be exactly such a one-defect
side on two external incidences, which cannot restore simply. This yields
a physical dyadic avoiding either chosen root.

## Replay

Use this directory, Python 3.10 or newer and the Windows .NET Framework
C# compiler. The SHA-256 hashes of the ordinary and combined banks are
`acfda3bbadad328ac030d5d05d50f15633cc9d2b76c5779982437bf7c7032b0e`
and `91034e6e729d082cdefb6e30cecf1b6a67d6b64601f0c17489deef0dd2a5549e`.

```powershell
$cc = "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe"
$tmp = [IO.Path]::GetTempPath()
$cliques = Join-Path $tmp 'erdos64_sixport_clique.exe'
$marks = Join-Path $tmp 'erdos64_exceptional_cut_mark.exe'
$maps = Join-Path $tmp 'erdos64_sixport_defect_bij.exe'
$ordinary = (Resolve-Path six_port_type_closure.bank).Path
$combined = (Resolve-Path six_port_terminal_route.bank).Path
$raw = Join-Path $tmp 'erdos64_sixport_clique_output.txt'
$defect = Join-Path $tmp 'erdos64_sixport_clique_defect.txt'
& $cc /nologo /optimize+ "/out:$cliques" (Resolve-Path SixPortCliqueAudit.cs).Path
& $cliques $ordinary $raw
python six_port_closure_audit.py $ordinary $raw
& $cc /nologo /optimize+ "/out:$marks" (Resolve-Path ExceptionalCutMark.cs).Path
& $marks $ordinary widthsix
& $cliques $combined $defect 90
& $cc /nologo /optimize+ "/out:$maps" (Resolve-Path SixPortDefectBijections.cs).Path
& $maps $combined $defect
```
