# Local dyadics among three or four twelve-cycles

**Four-rim theorem.** Let a graph contain four vertex-disjoint simple cycles, each of length 12, in a specified linear order. Join each consecutive pair by four different physical edges forming a matching. At either internal rim require the four sockets of its incoming matching to be disjoint from the four of its outgoing matching. No restriction is needed on any unused incidence or on the ambient graph. The union of these rims and matching edges contains a simple cycle of length 4, 8, 16 or 32.

**Three-rim version.** Three such rims suffice if the middle one obeys the following local condition. Color its four incoming sockets `X`, its four outgoing sockets `Y`, and its four remaining vertices `P`. For every contiguous proper arc of the 12-rim containing 2 through 10 vertices, the sum over colors `J` of `min(|J in arc|,4-|J in arc|)` must be at least two. There is no such restriction on the end rims.

This condition follows in a true tree of cyclically 4-edge-connected cubic regions when removing the middle rim leaves three disjoint directional regions, each attached through its own four chosen incidences. Otherwise place each entire directional region on whichever side of an arc cuts fewer of its four links. Along with the two rim edges this gives a cut of size at most three, both sides containing at least two physical rim vertices. A cubic induced forest with at least two vertices has boundary at least four, so the small cut separates cyclic shores, which is excluded. The certificate does not infer the condition merely from a 12-cycle somewhere in a cyclically 4-edge-connected graph.

## An exhaustive classification with two independent checks

The program `twelve_rim_short_chain.py` contracts each selected run on an end rim to a pair annotated by its exact physical cost. For a selected set of two or four distinct link sockets, the two possible solutions to degree parity on an end rim are complementary sets of real rim edges. Each gives one simple path, or two disjoint simple paths, respectively. The program adds the exact cost of the selected matching links once per seam. After choosing end-rim states, it examines both complementary sets of real center rim edges and tests whether the union of the resulting matchings is connected. Since every used physical vertex has degree two, a connected result is one simple cycle with the counted length. A non-rim cycle in the three-rim graph uses links on one seam or both, an even number on every used seam. This accounts for all possibilities. Each individual rim is a nondyadic 12-cycle.

There are 34,650 labelled ways to divide the middle rim into three four-sets. Dihedral symmetry and interchange of the two end rims give 792 middle orbits, of which 422 satisfy the local cut condition. At each end rim the four externally assigned labels may be placed arbitrarily. Rotation sets the first label to 0, and reflection pairs the `11*10*9` choices for the others. This gives 495 end placements. The independent C# checker explicitly enumerates these physical placements; it never identifies cost signatures in place of physical graphs.

After rejecting hosts having a physical dyadic within either adjacent pair there are 264,657 cases over all middle orbits. Of these 177,518 have admissible centers. Every one of those 177,518 contains a dyadic using all three rims. With center admissibility dropped, exactly two triples survive. In the coordinates printed by the Python checker the central left positions are `(3,5,9,11)` and its right positions `(4,6,8,10)`. The associated left end positions in label order are `(0,6,9,3)`. The right end positions in order are `(0,6,8,10)` or `(0,10,8,2)`. Positions are numbered modulo twelve along their respective true rims.

The independent file `TwelveRimCycleReplay.cs` uses a different symmetry convention, raw rim-edge subsets, and a direct walk on the actual selected physical edges. For each seam it selects all seven nonempty even subsets of the four links; empty seams are separately covered by the corresponding pair test. Odd incidence at the selected sockets determines the rim-edge bit mask up to complement. The independent trace measures the component containing one chosen socket, accepting it only if it contains every chosen edge and its length is a power of two. It reproduced the same numbers, the two actual exceptional geometries, and no admissible exception.

Length 32 is necessary for the admissible-middle theorem. Number all rim positions modulo twelve. Use `(2,3,5,7)` for the center's left sockets and `(6,8,10,11)` for its right sockets. Join each list, in order, to `(0,10,4,6)` on its own outer rim. Independent full depth-first simple-cycle search verifies absence of lengths 4, 8 and 16 and prints a 32-cycle in `twelve_rim_short_chain.py`. This subgraph has unused, physically degree-two sites, as allowed in the local result.

## Gluing the exceptions

Both triple exceptions have two different central seam shapes, given by their cyclic gaps on the middle 12-rim. The `U` shape has gaps `2,4,2,4`. The `V` shape has gaps `2,2,2,6` up to rotation. Across the `U` seam its outer socket shape always has gaps `3,3,3,3`, which is neither `U` nor `V`. Consequently the two internal rims of a surviving four-chain must meet along their `V` sets on both sides; each outside rim has the fully specified `U`-end attachment from the exceptional triple. The two rooted embeddings of that attachment with its first label at zero are reflections. We may fix the displayed coordinates on each internal rim independently, leaving all 24 bijections between their `V` sockets. Both checkers use an additional direct simple-cycle search on the resulting physical 48-vertex graphs. Sixteen cases have shortest dyadic eight and eight have shortest dyadic sixteen. The four-chain has no survivor. This last numerical conclusion bounds the length in the residual 24 cases; earlier three-rim cycles can have length 32.

## Consequences for fixed-edge obstructions

In a finite subcubic tree of these admissible 12-rim bags, every connected three-bag path forces its cycle locally. If every dyadic must hit one fixed edge, there are at most seven internal bags when all internal bags of the tree are such 12-rims: delete one incident internal bag to exclude that edge (if the edge does not touch any internal bag, no triple can exist at all). Each of the at most three remaining connected components has at most two bags. For an arbitrary unmarked region with `m` such adjacent nodes, a maximal collection of `k` vertex-disjoint three-node paths leaves only one- or two-vertex components. Deleting a path of three nodes in a subcubic tree creates at most four additional components, giving `m <=3k+2(1+4k)=11k+2`. The corresponding physical dyadics are vertex-disjoint. None of these results supplies these specific local configurations in an unrestricted minimum-degree-three graph.

## Replay

From the campaign workspace:

```
python work/shore_push/twelve_rim_short_chain.py
```

For the native independent replay in the available Windows environment:

```powershell
$cycleSource = (Resolve-Path 'work\shore_push\TwelveRimCycleReplay.cs').Path
$cycleReplay = Join-Path ([IO.Path]::GetTempPath()) 'erdos64_twelve_rim_cycle_replay.exe'
& "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo /optimize+ "/out:$cycleReplay" $cycleSource
if ($LASTEXITCODE -eq 0) { & $cycleReplay }
```

The actual native replay returned `middle diagrams=792, legal=422, end diagrams=495`, `through both pair tests=264657, survivors=2`, `legal through both pair tests=177518, survivors=0`, and `four-ring least dyadic at 4,8,16,32 = 0,16,8,0`. This is a finite proof by exhaustion with an independent physical implementation. No Lean verification is claimed.
