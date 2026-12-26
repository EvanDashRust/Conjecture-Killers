# Pass 152 second addendum — mixed 17-type six-root completion obstruction

The conflict-selection repair generalizes to every mixture of the **17 internally blocked six-root types** in the complete triangle-free treewidth-five ordinary profile bank.

Consider a true minimum minimum-degree-three counterexample assembled from disjoint rooted partial modules H_i with all of the following properties:
- each admits a treewidth-five decomposition with its six roots in the root bag; all interior degrees are at least three; the six root degrees are each one or two;
- no edge between roots is yet present (the delayed-edge partial), no internal triangle or C4/C8/C16;
- every root pair's exact simple-path menu contains a path of length 3, 7 or 15, forbidding any further root-internal edge;
- all deficits are completed by direct inter-module edges with no extra connectors.

The modules need not be isomorphic and may have different orders and total deficits.

## Exact catalogue and compatibility

The 98-state ordinary treewidth-five bank has 58 states with all six roots having degree one or two. Exactly 17 satisfy the internally blocked condition (state IDs 32,36,39,65,73,74,78,80,81,86,87,88,89,90,93,96,97 in the deterministic orbit-closure replay). The exact state profiles characterize all physical realizations; use the union of single-path length masks through 15 over all interior boundary occupancies. No arbitrary path or interval extrapolation is made.

For all 153 unordered type pairs including repeats, test every two-edge contact set from the 36 possible pairs of roots with their actual local degree capacities. Coincident roots use zero-length local turns. Reject if the two local lengths plus two interface edges make C4, C8, C16 or C32, using only the recorded lengths≤15. This is a necessary filter (longer physical paths could exclude more, never make a rejected contact safe). Across the 153 type pairs, 1,427 contact pairs survive the filter. **Every surviving pair shares a root** at one end. Thus parallel contacts cannot appear in a root-conflict-independent projection. No assertion about all three-contact sets is needed.

Pool all 15 single-turn masks from every type, obtaining 73 distinct masks. Shift by +1 for the outgoing physical edge of a projection cycle. Form every unordered sum of two shifted masks with repetition. There are 374 distinct exact pair-sum masks. In all 70,125 unordered pair-sum-mask pairings, there is a complementary term summing to 32. Therefore **every quartet of nonzero turns drawn from arbitrary types has an exact shifted total of 32**. This is weaker than the homogeneous order-17 interval result, but is all that is needed.

## Exact lift in the minimum host

Each module has six root sites, each stub capacity at most two. Let r be the sum of distinct root sites across m modules: r=6m. The conflict graph on actual interfaces has maximum degree two; each saturated double-stub root contributes one conflict edge. The general selection lemma in the first addendum yields an independent set of at least r/3=2m interfaces. By the full mixed contact census, these give a simple projection, and no selected edges share a root at any module. Thus this projection has a nonempty minimum-degree-three subgraph (since a 2-degenerate simple graph has ≤2m−3 edges), smaller than the original host. Minimality forces a dyadic projection cycle of length k≥4. Split it into consecutive groups of four visited modules. Choose physical nonzero local turns with shifted sum 32 in each group, giving total 8k, itself a power of two. Distinct copies and distinct sockets ensure that the assembled cycle is physically simple. Contradiction.

Thus direct-only saturation of **arbitrary mixtures of these 17 rooted state types** is impossible in a true minimum host. The state IDs and exact masks are reproducible from the ordinary orbit closure. Other six-root types (including those with admissible internal edges), different root counts, connector graphs, arbitrary high-degree attachments and general global module supply remain open. No unrestricted resolution or Lean certification.

Replay:
```
node TriangleFreeTreewidthOrbitProfiles.js 6 > tw5.json
node TreewidthFiveSixRootMixed.js tw5.json
```
Results: [TreewidthFiveSixRootMixedResults.json](TreewidthFiveSixRootMixedResults.json).

**Additional external-only family.** If it is explicitly assumed that no root-internal completion edges are used, six further types (70,77,82,85,92,95) can mix with the 17 internally blocked ones. In the pooled 23-type census, all 276 unordered type pairs give 2,647 surviving two-edge contacts; every survivor shares a root. There are 89 distinct menus, 424 distinct shifted pair-sum masks, and all 90,100 unordered pair-sum pairings contain a complementary sum 32. Therefore the same conflict-selection theorem excludes arbitrary external-only completion of these 23 types. For the six additional types internal edges are admissible and cannot be ruled out by this result. Replay with `node TreewidthFiveSixRootMixed.js tw5.json --extended`; [extended counts](TreewidthFiveSixRootExtendedResults.json).
