# A sharp eleven-atom tube between two uncontrolled shores

Use the genuine three-edge-sum setting and offshoot profiles B,T,S,W of [the corridor argument](small_torso_corridors.md). A tube of **eleven small atoms** already contains a physical C4, C8, C16 or C32 disjoint from both unspecified far shores. There is an explicit ten-atom tube with none of those cycles after the far shores are removed.

## Independent reach calculation

The [operator builder](three_cut_corridor_independent.py) enumerates atom circuits independently of the earlier itinerary DFS, as connected degree-two edge subsets in [the atom checker](partial3_edge_replay.py). It directly sums lower/upper endpoints of the ordinary interval prices on each circuit; those contributions form an entire physical integer interval. When the root is present, the root and its two incident seams are omitted to yield the terminal path. A site with the old hole contributes one labelled pair transit or no transit. Root and hole are distinct. Every orbit of the hole stabilizing the root occurs: in K4 there is one orbit, in K3,3 there are the two parts, and for the cube the nonzero Hamming weights 1,2,3. Permutations of the old and new ports can be treated independently since the reach test subsequently tries all old orientations and forgets the order of the new triple. Removing duplicate operators under these relabelings gives 1,484 matrices. The three forbidden masks and twelve output masks in each are written as decimal integers to a temporary data file.

[Independent C# reach checker](ThreeCutCorridorReach.cs) retains all distinct candidate outputs at each depth before sorting by total number of supplied lengths and passing to coordinatewise inclusion-minimal profiles. The input starts with three empty path menus, so no asserted path enters the far shore. If an actual menu contains a retained lower menu, any child-route witness for that lower menu transfers to the same labelled sockets and length. Expanded regions are disjoint. A simple logical circuit crosses a three-edge pole in two seams and one simple passage, so the construction never requests simultaneous routes inside the old hole. If an ordinary profile is reached early, the ordinary three-pole transfer inductively gives either a short dyadic or another nonbare ordinary profile at the desired depth. The other arm can therefore include all three ordinary profiles as possible lower states at every positive depth.

The computed antichain sizes are 80,293,757,826,512,244,93,29,8,1,0, agreeing at every depth with the original one-hole reset. Split a tube after its third atom, leaving eight atoms on the other side. The center test takes the 757 and 29 nonstandard states at depths three and eight, respectively, adds T,S,W to each side, and compares all six seam identifications. For every placement one common omitted-port label has two path lengths summing to 2,6,14 or 30. The two paths are simple and in disjoint halves. Using the corresponding two distinct center seams gives the required simple physical cycle. Both external holes have been avoided. Thus each unary small run in the minimal tree spanning the nonsmall atoms has length at most ten in a host avoiding all four dyadics. The number of small branching nodes is bounded by the count of selected nonsmall atoms minus two when there are at least two. Single-nonsmall-atom trees have only the pure-small pendant components.

## Physical sharpness

[Exact edge list](ten_atom_tube.json) and [independent physical verifier](ten_atom_tube.py). Take two identical five-atom arms, each starting at a Petersen graph with one root vertex removed. In each arm the atom sequence is K3,3, K4, K3,3, K4, K3,3. Each utility atom has one ordinary triangle offshoot, and the other off-chain slots are bare. Identify the three center seams by swapping the first two sockets. The verifier constructs the 62-vertex simple cubic host, tests each pair of vertex deletions for connectivity, then removes both nine-vertex Petersen far shores. The true terminal menus on each intermediate arm, with its far shore erased, have just one nonempty label. Its length masks from depth one through five are 24,98,7384,29538,2030812. The nonempty labels fail to line up across the central permutation. A standalone vertex-simple path DFS on the remaining 44-site, 63-edge physical graph enumerates every simple cycle length, with no cutoff:

    3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20.

This witnesses sharpness of the two-hole guarantee. Removing the far shores changes the degrees, so the tube is not a counterexample to Erdős–Gyárfás. Capping each far shore restores a genuine nonsmall atom: a nontrivial three-cut of the ten-vertex, girth-five Petersen graph would have a smaller shore of order three or five with respectively three or six internal edges, which girth five forbids. [Physical output](ten_atom_tube.txt).

Run from this directory in PowerShell:

```powershell
python three_cut_corridor_independent.py $env:TEMP/erdos64_three_cut_operators.txt
& C:/Windows/Microsoft.NET/Framework64/v4.0.30319/csc.exe /nologo /optimize+ /out:$env:TEMP/ThreeCutCorridorReach.exe ThreeCutCorridorReach.cs
& $env:TEMP/ThreeCutCorridorReach.exe $env:TEMP/erdos64_three_cut_operators.txt
python ten_atom_tube.py
```

The C# program also accepts a build by another standard C# compiler. [Independent reach output](three_cut_corridor_independent.txt). The induction and physical gluing argument are written proofs supported by finite checks; there is no Lean graph-level replay here.
