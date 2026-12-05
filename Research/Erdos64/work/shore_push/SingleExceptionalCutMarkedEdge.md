# A simple dyadic avoiding a link of the unique exceptional carving cut

**Theorem.** Let a finite simple triangle-free graph `G` of minimum degree at least three have a carving decomposition with all cuts of size at most five except possibly one specified cut `X | Y`. If a specified actual edge `e` crosses this exceptional cut, then `G-e` has a simple cycle of length 4, 8 or 16. The conclusion allows vertices of degree greater than three and coincident endpoints of different cut links. The bound 16 is necessary even for a cubic cyclically 4-edge-connected graph with an exceptional cut of size six.

It suffices to treat the connected component of `e`. Restrict the carving tree to its leaves and suppress degree-two nodes. Every surviving edge cut is the restriction of an original cut, so the only candidate of size greater than five still separates the ends of `e`. If its size becomes at most five, apply `WidthFivePhysicalAudit.md` to avoid one endpoint. A nonexceptional component already containing the required cycle would independently suffice. A carving is a subcubic leaf tree with original graph sites at its leaves; every physical edge counts once against a displayed cut when its ends are separated.

## Exact possible clean sides

Write `d` for the exceptional cut size. A singleton side is one vertex with `d` sockets. Otherwise it is the union of two proper subtrees joined by some of their outgoing links. Each child has at most five boundary links, so `6<=d<=10`. The only case with neither side split would be a two-vertex simple graph, impossible here. If a cut side already has a simple 4-, 8- or 16-cycle, it avoids `e`. Otherwise, the descendant subtrees on that side are triangle-free, square-free and octagon-free. `width_five_exact_parts.py` proves that each immediate child is one of the nine explicit physical graphs in `WidthFivePhysicalAudit.md` up to true site/port isomorphism. This uses the stronger closure of physical graph types, not just the path-cost tables truncated at eight. Join every possible pair of these graphs, including zero joins. Preserve distinct labelled sockets at a shared site. Reject parallel edges, triangles and 4-, 8-, 16-cycles internally and identify exact isomorphisms preserving port multiplicity at each site. Include the one exceptional degree-`d` singleton. `exceptional_cut_sides.py` gives:

| `d` | Open two-child gluings after the internal 2,3,4,8 test, before the 16-cycle test | Exact isomorphism types including the singleton after the 16-cycle test | Unordered pairs of side types |
|---|---:|---:|---:|
| 6 | 185 | 25 | 325 |
| 7 | 65 | 24 | 300 |
| 8 | 274 | 76 | 2,926 |
| 9 | 12 | 13 | 91 |
| 10 | 21 | 22 | 253 |

The largest side has 18 actual sites. The number of physical representative pairs is 3,895. The simple isomorphism test checks all candidate vertex maps respecting degree and socket multiplicity with adjacency reflection on all already mapped pairs. Equal labels at the two ends of a true edge are never silently fused.

## Two-link compatibility and independent tests of the remaining gluings

For a pair of distinct matching links, compute the full spectra of simple paths between their respective physical endpoints on each side up to 14 edges. When two sockets on a side share a site, the corresponding permitted passage is the zero-edge path at that site. A pair of zero lengths would give parallel links, and a sum of one gives a triangle; such a matching is invalid even when one of the links is marked. For two unmarked links a sum of 2, 6 or 14 gives an actual 4-, 8- or 16-cycle avoiding `e`: the two paths belong to disjoint sides and each has distinct physical vertices. Only the double-zero case would have been a degenerate digon, and it was already rejected. Thus all these conditions can be imposed pairwise on a partial assignment of matching links.

`exceptional_cut_matching_audit.py` independently designates the two sockets of the marked link first. It searches for a bijection of the remaining sockets by maintaining the allowed right endpoints of each left socket, branching on a row with the fewest options and enforcing each new pairwise incompatibility immediately. Physically identical unused sockets are interchangeable; completed assignments are deduplicated by their true endpoint pairs and the true marked link. For cuts of sizes 6, 7, 9 or 10 the pairwise conditions alone exclude **all** valid marked matchings. At size eight, precisely three of the 2,926 side pairs admit any complete assignment surviving them. They contribute respectively 4, 8 and 128 marked physical gluings. Literal adjacency search for a simple cycle of length 4, 8 or 16 after the specified edge deletion succeeds in all 140 cases. In these cases any resulting witness necessarily uses at least four cut links.

A separate implementation `ExceptionalCutMark.cs` assigns matching sockets in a fixed order without preselecting the mark. It intersects the set of allowed marked links with the crossing links of each forbidden cycle. On adding a new link it detects further physical cycles by searching for simple paths of lengths 3, 7 or 15 between its ends with the candidate mark removed and the new link temporarily absent. All newly introduced cycles use the new link. Its pairwise-only search finds 28 unmarked complete assignments admitting at least one still viable mark, all at width eight. Its full search inspects 8,708, 7,656, 200,993, 5,673 and 187,775 prefixes respectively; no valid full assignment survives. This completes the finite proof. Neither implementation assumes a projected closed walk is a simple physical cycle.

## The bound 16 is sharp

`exceptional_cut_sharp_cubic.py` specifies all 36 edges of a physical 24-vertex simple cubic graph and its carving. Its eight-site left piece has the theta `(1,3,2)`, `(1,4,5,2)`, `(1,6,7,2)`, together with the edge `0--4`. Its 16-site right piece is `BODY` from `width_six_marked_vertex_control.py` shifted by eight. The six actual crossings are

```
(0,12) (0,17) (3,10) (5,20) (6,14) (7,22).
```

The specified crossing is `(3,10)`. Direct enumeration of all physical simple cycles gives the full dyadic counts `0,4,402` at lengths `4,8,16`. After deleting the specified crossing they are `0,0,189`. The graph is triangle-free. Testing all three-edge deletions yields no disconnected pair of nonsingleton shores. Its explicit carving has one cut of size six and all others at most five. The width-five avoidance theorem gives the matching lower bound on its carving width. Thus neither 4 nor 8 alone suffices in the theorem. The graph is not a counterexample to Erdős #64.

## Replay

From the workspace in PowerShell:

```powershell
python work/shore_push/width_five_exact_parts.py
$sideData = Join-Path ([IO.Path]::GetTempPath()) 'erdos64_exceptional_cut_sides.txt'
python work/shore_push/exceptional_cut_sides.py $sideData
python work/shore_push/exceptional_cut_matching_audit.py $sideData
python work/shore_push/exceptional_cut_sharp_cubic.py
$solver = Join-Path ([IO.Path]::GetTempPath()) 'erdos64_exceptional_cut_mark.exe'
$source = (Resolve-Path 'work\shore_push\ExceptionalCutMark.cs').Path
& "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo /optimize+ "/out:$solver" $source
if ($LASTEXITCODE -eq 0) { & $solver $sideData }
```

Status: written reduction, exact nine-piece physical closure, two concrete matching implementations, and an independently replayed witness that length 16 is necessary. No Lean certification. The theorem leaves open an arbitrary marked edge on one side of the exceptional cut, multiple exceptional cuts, and graphs without such a carving.
