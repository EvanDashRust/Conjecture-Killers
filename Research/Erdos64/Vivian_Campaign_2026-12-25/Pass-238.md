# Pass 238 — Four-hub pseudoforest ceiling and shared-endpoint accounting

**Status: OPEN unrestricted, and the four-hub pseudoforest case remains incomplete.** Following [Pass 237](Pass-237.md)'s complete three-hub exclusion, we reduce the four-hub pseudoforest order ceiling from 47 to **31**. We also eliminate the case with no ordinary leaf/isolate opening at four hubs. The new bound uses actual fixed-price and weighted physical path comparisons, exact pure-rim/marked-run catalogs, and a stricter count of shared branch endpoints. It is a finite conditional ceiling at the genuine least-order or least-rank two-defect witness, not a uniform ceiling on all hypothetical counterexamples.

## 1. Charge the shared marked sites as well as the unavailable incidences

Use J, Y, F, L,B,I,e,b,C,b_C,b_N,c_tree,m and the potential W-run packing of [Pass 237 addendum](Pass-237-Addendum.md). Thus F is a pseudoforest; C is the total order of pure cycle components; the other components have L leaves, B branch sites and D_N degree-two sites. The skeleton edge count is L+B-c_tree, the branch incidence total is 2B+L-2c_tree, and the exact endpoint identity is

    D_N = 3q+2(L+B-c_tree)+3b_N-e-delta.                          (1)

Here q counts triples selected in nonpure runs, delta is the sum over potential runs of 2 minus the remainder mod three, and leftovers are placed at branch-adjacent ends to maximize available marked incidences. The m fixed length-two leaf/isolate openings and q length-four triples project to simple graphs G2 and G4 on Y. They have mutually disjoint interiors. Pure cycle components offer additional weighted paths between labels, with at most one path option used per pure component in any particular weighted-cycle test.

Let s0 count actual W sites shared as available neighbors between two branch sites. Such a site has exterior degree two, and gives a singleton run whose **both** branch incidences are available. Its local delta contribution one has not been spent on an unavailable incidence. Therefore if A0 counts the total available marked incidences at all branches, the stronger inequality is

    delta >= 2B+L-2c_tree - A0 + s0.                             (2)

This is a physical charge, not a correction to an artificial closed-walk count.

Let H be the graph of allowed pairs for a further length-four opening, identified by adding that one path (with private interior) to G2,G4 and the one-option-per-pure-component weighted path lists and rejecting any resulting power-length simple hub cycle or two-path parallel cycle. An available branch-neighbor label set S must be a clique of H (labels are distinct by square exclusion). If two branch sites offer the same pair, their two paths must share a marked neighbor of one of those labels; at most one shared neighbor is possible by C4 exclusion. If their label sets overlap in three labels they could use the pair excluding the shared label, so the two label sets intersect in at most two labels. In particular a single shared W site can account for at most one repeated pair between those branches. A pair cannot be offered by three branches, by the same-label sharing argument in Pass 237. If R counts repeated pair incidences beyond the first among all branch cliques, then

    R <= s0.

For each branch with d available labels the excess of pair count over d-1 is binom(d-1,2) when d>=1. Thus if h=|E(H)|,

    A0-s0 <= B+h-sum_(d>=1) binom(d-1,2)
                   -(number of branches with d=0).              (3)

This generalizes the old B+2h bound after charging the shares explicitly. In particular in the general pseudoforest formula of Pass 237 addendum one can replace the term -h by -2h (and retain the nonpositive branch-surplus terms), when H is only the complement of the prior forbidden/occupied pairs. The result is stronger still with the weighted conflict graph H defined here.

## 2. A more exact finite branch capacity at four hubs

For a fixed four-hub scaffold G2,G4 and list of pure options, define the branch capacity to be an upper bound on A0-s0. The coarser calculation enumerates at most B non-singleton cliques of H, with at most two occurrences of a pair, and maximizes the sum (|S|-1) minus the repeated pair count, adding B for the possible singleton baseline.

The exact finite relaxation used here also tests the possible actual sharing pattern. A candidate consists of branch cliques of size at least two (the other B branches contribute at most one each), and a graph of shared marked endpoints on those branches. A shared edge chooses one common label; at a branch each available neighbor can be shared with at most one other branch. Two branches share at most one neighbor. The graph of shared edges is a pseudoforest: it is a physical subgraph of F after subdividing every edge once. A square in that graph would lift to an 8-cycle, so it is forbidden.

For every simple weighted hub cycle or two-path parallel cycle, choose at most one path per pure-component or branch source. G2, G4 are ordinary private path sources. At a branch the selected pair uses the two neighbors of the indicated labels. Two branch choices interfere only if they use the same shared marked site. All other chosen interiors are private. Thus if the selected weights sum to a power and the chosen branch paths do not overlap, the choice is forbidden.

The capacity search need not enumerate every optional sharing graph. Start with no shares. Whenever a forbidden weighted choice remains, at least one pair of its participating branch paths must share their common label in any real realization. Branch on every possible such share, consistent with the local neighbor matching, no repeated branch-pair share, and the physical pseudoforest/square tests. If there is no choice, discard that clique family; if no forbidden weighted choice is left, stop. Extra optional shares can only lower A0-s0 and never improve the upper bound. This conflict-driven search is exhaustive for the upper bound: every real realization extends at least one branch of each necessary conflict choice; ignoring branches with at most one available neighbor cannot invalidate the upper bound since those branches never provide a two-neighbor opening. At a surviving configuration score B+sum(|S|-1)-number of shares.

This finite calculation does not certify a physical realization of a clique family. It supplies an upper bound K on A0-s0. Compare with the earlier coarse clique capacity and use

    delta >= max(0, 2B+L-2c_tree-K).                              (4)

The difference between the coarse and refined capacity is verified on 474 scaffold/branch-count instances.

## 3. Complete pure-rim catalogs and the marked-run relaxation

At four hubs the completed path word bound of Pass 234 is 11. The independent prefix extension in the replay reproduces it exactly. Canonical first-appearance labeling yields 237 nonempty words (5,564 different ordinary labeled words after all hub permutations). For a terminal-free rim check each such canonical word as a circle. For one unmarked original terminal, insert one blank; for two terminals, insert two blanks separated by nonempty words, using a canonical first word and every ordinary labeled second word. The terminals are nonadjacent. The word-length bound holds on every remaining marked segment. Literal simple C4/C8/C16 tests give:

| terminals on pure rim | tested words (before global relabeling) | survivors | maximum rim length |
|---:|---:|---:|---:|
| 0 | 234 | 17 | 6 |
| 1 | 236 | 20 | 11 |
| 2 | 1,318,668 | 398 | 11 |

For each survivor and each global hub permutation, record the entire set of hub pair options at every path length (not just dyadic lengths), obtained by taking either rim arc between two marked sites with distinct labels and adding their two actual contacts. Deduplication of equal size/terminal/options profiles gives 32, 216 and 990 profiles respectively. Each has a nonempty four-opening mask; terminal-free profiles have at least three such pairs. Two different pure components cannot use a common four-opening pair, and their full option lists must obey the weighted-cycle test with private sources. Hence there are at most finitely many compatible combinations (even if the pseudoforest contained an unbounded number of potential pure components). Omit the purely necessary interior-disjointness conditions within a single pure component: only one option per such component is used in the test.

The nonpure W runs of Pass 237 each are simple marked paths. If a run has at least three sites, its word occurs in the same completed prefix list. Record its full pair/length options and every possible mask of its floor(length/3) distinct packed triples (including all choices of where the at most two leftovers go). There are 2,760 distinct labeled profiles with length at least three. For any G4 subset Q chosen for such a run, its full options must be compatible with G2, all pure sources, and the G4 paths outside Q: these lie in other runs, hence are private. The actual triple mask for this run equals one of the recorded Q's. For each nonempty Q subset of G4, retain the maximum (length-2) from compatible words with that mask. Maximize the sum of these extras over all partitions of G4 into nonempty masks. This is a small subset dynamic program. It deliberately ignores conflicts between different runs beyond their already selected triples, so gives an upper bound E_run. Empty/singleton/two-site runs contribute at most two sites each and require no triple. From (1),

    delta >= 3q - E_run.                                        (5)

If no partition is possible the scaffold itself is impossible. This rejects 763 scaffold/pure combinations and further raises the lower bound on delta in 638 cases. It is important that actual endpoint-reserved packings are included among the tested masks; the relaxation does not force a different packing in order to obtain (4).

## 4. Exact finite accounting result

Enumerate all G2,G4 simple pair masks on four labels (there are six possible pairs), requiring each private weighted cycle to be nondyadic. Work up to simultaneous hub permutation; this leaves 83 scaffold representatives. For each add every combination of compatible pure-cycle profiles above, with at most two original terminals in total, distinct four-opening pair masks across the components and all weighted cycle tests. Identical profiles cannot be repeated, since they have a nonempty four-opening mask. For each combination, and each feasible integer count e,b,I,c_tree,B (allowing a superset of actual configurations), apply L=m+e-I, B<=L-2c_tree, b_N=b-b_C and (1), using the larger of (4),(5), and zero for delta. Add t+C+I+L+B+D_N for the order.

The result is a conditional upper-order bound **31**. For comparison the old Pass 234 pseudoforest ceiling at t=4 was 47. The refined per-m upper bounds are

| m ordinary leaf/isolate openings | max order before the last equality audit |
|---:|---:|
| 0 | 24 |
| 1 | 26 |
| 2 | 30 |
| 3 | 31 |
| 4 | 29 |

No m>=5 occurs, since on four hubs the length-two projection is C4-free. If at least one pure cycle component is present the cap is 29; without pure cycles it is 31. The exact branch search and run relaxation are in the replay; they bound counts, not claimed realizable graphs. In particular, treating an allowed pair as a real contact would reverse the implication and is not done.

## 5. Close the last case m=0

The finite accounting has exactly three profiles with m=0 and |J|>=24, all at equality 24 and, up to label permutation, the same pure pentagon and G4 star:
* G2 empty, G4 the three pairs from hub 0 to the other hubs, H empty, q=3; one terminal-free pure pentagon with all three pairs among hubs 1,2,3 offered at every total length 3,4,5,6.
* I=c_tree=b_C=0, e+b=2, B=e. Nonpure parameters (e,b,B,D_N,delta) are (0,2,0,15,0), (1,1,1,13,2), (2,0,2,11,4).

The first is impossible: no branch or leaf, no tree, and no isolate in the nonpure part means there is no such component, so D_N cannot be 15.

For the second, the nonpure skeleton is one branch with a cycle loop and an attached terminal leaf; the other terminal is an unmarked degree-two site splitting either edge. H empty forces at most one available marked neighbor at the branch, whose exterior degree is three. Since delta=2, (2) must be tight. If the second terminal splits the loop, there are three potential runs each incident to the branch at one end. A one-end run can use its entire deficit contribution only if its remainder is two (zero deficit and no losses); remainder zero or one yields slack. Alternatively, among the three runs of total length 13 and three triples, their remainders sum to four, so at most one has remainder zero: endpoint reservation preserves at least two branch neighbors, contradiction. If the second terminal splits the leaf edge, the loop run has both branch ends, the proximal run one and the distal run none. Equality of the lost-incidence charge requires both leaf-edge run remainders two and the loop remainder zero. The marked word alongside this pentagon has length at most five (enumerated by prefix extension in the equality replay, testing both ordinary cycles and a path completed by any one private pentagon option). A loop run of remainder zero would therefore be empty (not a simple cycle) or length three, giving a square through its branch. Contradiction.

For the last profile both terminals are leaves; there are two branch sites, each exterior degree three. The nonpure skeleton has four edges. It is one of: two separate loops each with a leaf; a pair of parallel chains with one leaf at each branch; one loop with an edge to the other branch bearing both leaves. H empty allows at most one available marked neighbor per branch, so again equality of the charge is required (branch incidence six, delta four). Both terminal-leaf runs must have remainder two (a one-end run of remainder zero or one loses strictly fewer incidences than its delta). Both nonleaf runs must then have remainder zero. Thus their four ordered lengths have the form

    (3i, 3j, 3k+2, 3l+2),   i+j+k+l=3,  i,j,k,l>=0,

with the first two the nonleaf chains. This is now a tiny exact search. For each topology and length choice, assign one hub label to every W site, retaining the physical chains and contacts. Enforce the selected G4 star's disjoint triple masks; test actual C4/C8/C16 and also every simple physical path completed by a single private pentagon option (length 3,4,5,6 on every pair of the three peripheral hubs). Prefix enumeration with the pentagon options gives at most five successive marked sites. Nine topology/length choices have nonempty word pools. The independent graph construction visits 505 partial combinations and completes none. No same-pair parallel shortcut or non-simple cycle is counted. This excludes the remaining equality and establishes **m>=1** in any four-hub pseudoforest least witness.

## 6. Scope

This is a finite ceiling on a specific exterior parameter, and an additional genuine exclusion within it. Unlike the three-hub case, orders 24 through 31 remain in the other four-hub families. Neither forcing a four-hub pseudoforest deletion nor excluding those remaining families nor proving a global ceiling is established. The algebraic simple-cycle detector on the principal branch is a separate exact formulation, not a proof of finite-to-growing transfer. No Lean certification is asserted.
