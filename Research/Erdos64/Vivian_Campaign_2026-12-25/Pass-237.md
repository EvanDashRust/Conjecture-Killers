# Pass 237 — Exclusion of every three-hub pseudoforest exterior

**Status: OPEN unrestricted; the three-hub pseudoforest case is CLOSED at both actual least-witness comparisons.** This pass closes the finite target of orders 24–31 left by [Pass 236](Pass-236.md) and its [addendum](Pass-236-Addendum.md). It is a structural counting proof using actual, mutually private power-length paths, with only the previously verified small circular-word bound as a finite input. It works at arbitrary maximum degree. No assumption that every minimum has such a deletion set is made.

## 1. The actual comparison and the remaining case

Let J be the least-order two-defect witness (then least edges), or the least-cycle-rank two-defect witness (then least order). Use the actual minimum properties and the fixed-price path projection of [Pass 234](Pass-234.md). In particular J is simple, dyadic-free, 2-connected, has precisely two nonadjacent original bivalent terminals and every other degree at least three, and |J|>=M>=24 by the independent ordinary-link lower bound.

Suppose Y has three sites and F=J-Y is a pseudoforest. Pass 236 excluded the branch in which a pure cycle misses both original terminals, and its addendum excluded isolates and nontrivial tree components. Thus **each F component is a connected unicyclic graph**, and all its pure cycles (components with every exterior degree equal to two) bear at least one original terminal. Let

* e be the number of original terminals that are F leaves, b the number of original terminals of F-degree two. Thus e+b<=2.
* m be the number of ordinary (nonterminal) leaves of F, so L=m+e is the total leaf count. The preceding mixed-projection bound gave 1<=m<=3 in the remaining target. Each such leaf has at least two distinct Y neighbors and supplies a physical length-two opening on a pair of Y labels.
* C be the total number of vertices of pure-cycle components, b_C the terminals on them, and p the number of distinct unordered Y pairs offered by their physical length-four openings. Such an option is a two-edge rim path between marked sites, extended by actual Y contacts. Options within a single component are used one at a time; no mutual disjointness is asserted inside that component.
* B and D_N be the counts of branch vertices (F-degree at least three) and degree-two sites in all nonpure F components, respectively. Let b_N=b-b_C count the original degree-two terminals there.

For nonpure unicyclic components the branch excess equals the number of leaves:

    sum_(v branch) (deg_F(v)-2) = L,   B<=L,                      (1)

so their branch-degree sum is 2B+L. Such a component has a branch vertex; since m>=1 we have B>=1.

### Available hub pairs

Fix one length-two opening per ordinary leaf. Their pairs must be distinct, since equal pairs give a square. If m=2, after relabeling the three hubs we may write the pairs as AB and AC. Any physical length-four opening with pair BC, and interior disjoint from the ordinary leaves, produces a simple 8-cycle with the two leaf openings. If m=3, all three pairs are prohibited for purposes of such an opening. Define

    a=3 if m=1;  a=2 if m=2;  a=0 if m=3.

These are the numbers of hub pairs still available for private length-four openings after charging the fixed length-two leaf paths. We do not assume the ordinary leaf has exactly two contacts; choosing two is enough for this restriction.

The pure components offer subsets of these available pairs. Their option sets are pairwise disjoint across different components, since the corresponding two private length-four paths would otherwise form an 8-cycle. By the completed word tests in [Pass 236 addendum](Pass-236-Addendum.md), a pure cycle bearing one original terminal has order at most six, and one bearing both has order at most seven. Every admissible word offers at least one length-four pair (this also follows directly from the distance-two step graph of the rim and nonadjacency of the terminals on a triangle). In particular, summing over its pure-cycle components gives the useful bound

    C <= 3 b_C + 3p.                                             (2)

For one terminal six is at most 3+3 and for two terminals seven is at most 6+3; distinct pure components have disjoint pair options. This is the only small circular-word information needed in the closing argument.

## 2. Reserve the leftover sites at the ends of the marked runs

In a nonpure component suppress the maximal F-degree-two paths purely for counting its multigraph skeleton. Vertices of the skeleton are its branch sites and its leaves, allowing a cycle loop or parallel skeleton edges where appropriate. Each such skeleton is unicyclic, hence the total number of skeleton edges in the nonpure part is exactly L+B.

Let W consist of all nonterminal F-degree-two sites in the nonpure components together with the e terminal leaves. Every W site is marked by an actual Y neighbor; fix one such contact. Ordinary leaves are excluded from W and were used in the preceding length-two openings. Along each skeleton edge, use its degree-two sites and include an endpoint if it is a terminal leaf. Remove any original terminal of F-degree two in the interior of the resulting chain. This gives b_N+1 potential runs on an edge with b_N such splits (in the total count, each split adds one). Retain empty potential runs. Altogether the nonpure portion has exactly

    K = L+B+b_N

potential marked runs, with total number of vertices |W|=D_N-b_N+e. Each nonempty run is a physical simple marked path. For a run with length l in sites, choose floor(l/3) disjoint consecutive triples. If l modulo 3 equals one or two, put the leftover sites at its ends so as to preserve marked branch-neighbors as far as possible: keep one at a branch end if the remainder is one, keep both ends if the remainder is two and both ends adjoin branches. A singleton run adjacent to two branches is kept at both. The selected triples give distinct private length-four paths between Y labels.

Let q_N count these triples over the nonpure part, and put

    delta = sum over potential runs R of (2 - (|R| mod 3)).

Empty runs contribute two. This is an **exact** identity

    D_N = 3 q_N + 2(L+B) + 3 b_N - e - delta.                    (3)

Every selected triple's pair is distinct from each other triple's and from every pure-cycle option (otherwise two interior-disjoint length-four paths close an 8-cycle). Every pair is also one of the a still available after the leaf scaffold. Thus there are exactly

    h = a-p-q_N >=0                                             (4)

unoccupied pairs. A length-four path through unused W sites and a branch vertex must use one of those h pairs: otherwise it closes a physical 8-cycle with a selected triple or a pure-cycle option, or closes the eight-cycle with the two length-two leaf paths. This accounts for the *actual* chosen interiors, not just their numerical path prices.

Call a branch incidence available when its F neighbor is in W and that W site was left outside the chosen triples. We claim that the number of available incidences at all branch vertices is at least

    2B+L-delta.                                                  (5)

Indeed each branch incidence is at one end of a potential run. If that run is empty, the incidence is unavailable, and the empty run charges at most two branch incidences to its contribution two to delta. If the run is nonempty with remainder r, the endpoint reservation just described loses at most 2-r of its branch incidences to triple sites. If the run has two branch ends and one site, its single leftover vertex preserves both incidences, not just one. With zero or one branch end the same bound holds. This includes a direct branch-branch edge, a direct edge to an ordinary leaf, a degree-two terminal adjacent to a branch, and a skeleton loop. All unavailable incidences are thus charged by delta. The total branch degree is 2B+L by (1), proving (5).

This endpoint reservation is the new step: the earlier total-run ceiling counted unused positions but did not charge how many branch openings remain simultaneously disjoint from the packed triples.

## 3. Branches impose a deficit of at least B+L-3h

At any branch, available neighbors have pairwise distinct Y labels. Equal labels on two distinct neighbors would give a square through the branch. Any two available neighbors with their branch between them supply an actual length-four opening whose pair must be among the h unoccupied choices.

* If h=0, a branch has at most one available neighbor. Thus (5) gives delta>=B+L.
* If h=1 or 2, a branch has at most two available neighbors: three distinct labels offer all three pairs. Among branches with exactly two available neighbors, **at most two branches can offer the same pair**.

For the last assertion, the path through each such branch and its two marked neighbors has all its interior off Y, off the packed triples, and off the ordinary leaf paths. Two different branches offering the given pair would form an 8-cycle unless their paths intersect. A branch is not itself a W site; the only possible intersection is a common marked neighbor. Two branches cannot have two such common neighbors (a square in F). Any W site has F-degree at most two, so it cannot serve as a common neighbor of three branches. If three branches offered the same pair AB, each has exactly one available neighbor of label A and one of label B. Within these three branches at most one pair can share their A neighbor and at most one pair can share their B neighbor. This accounts for at most two of the required three pairwise intersections. At least two of the length-four paths would be disjoint, contradiction.

There are therefore at most 2h branches with two available incidences; the others have at most one. The total available incidence count is at most B+2h. By (5),

    delta >= B+L-2h   for h=1,2.

* If h=3, then necessarily m=1 (only then a=3). There are at most L=m+e<=3 branch sites, so B+L<=6<9, and the trivial delta>=0 suffices.

Combining all possibilities yields the uniform inequality

    delta + 3h >= B+L.                                          (6)

We emphasize that the same available-pair bound applies across different unicyclic components, since their sites are then automatically disjoint. The use of shared neighbors was required only when branch paths could actually intersect.

## 4. Contradiction at the genuine finite minimum

The order of the whole graph is

    |J| = 3 + C + L + B + D_N
        = 3+C+3L+3B+3q_N+3b_N-e-delta      by (3).

By (4) and (6), 3q_N-delta <=3(a-p)-(B+L). Using B<=L from (1), then L=m+e and b_N=b-b_C, we obtain

    |J| <= 3+C+2L+2B+3a-3p+3b_N-e
         <= 3+C+4L+3a-3p+3b_N-e
         = 3+4m+3a+3(e+b)+(C-3b_C-3p)
         <= 3+4m+3a+6,                                        (7)

where the last inequality uses (2) and e+b<=2. For the three possible leaf counts this reads:

| ordinary leaves m | remaining pair budget a | upper order |
|---:|---:|---:|
| 1 | 3 | 22 |
| 2 | 2 | 23 |
| 3 | 0 | 21 |

All contradict the independent |J|>=24. This closes the previously outstanding order-24–31 three-hub pseudoforest target without enumerating skeleton topologies or assuming a degree cap. Including the cases handled in Passes 234 and 236, **every actual least-order or least-rank two-defect witness has pseudoforest deletion number at least four**. No vertex set of size at most three can delete it to a graph with at most one cycle per component.

The obstruction is a literal private-path argument. It does not rely on treating a closed trail as a simple cycle, a field computation, cancellation of branched supports, or the growing hypothesis. It uses the ordinary-link lower bound and the independently verified small pure-cycle word catalog, not an unrun global finite search.

## 5. Controls and next target

The native replay re-enumerates the terminal-rim word catalog, tests the endpoint-reservation inequality on local runs (including empty and singleton two-end runs), and verifies the elementary branch-intersection bound by exhaustively testing shared-neighbor assignments for three branches with the same pair. It also reproduces the final integer arithmetic. For reference we retain two exploratory word controls on paths attached to the fixed leaf scaffold, and the pure-cycle profile count; neither is required beyond (2).

The unrestricted conjecture remains open. The old cactus ceiling permits an unbounded deleted set or residual complex-block excess; nothing here produces a three-site pseudoforest deletion set in every minimum. The next finite structural target is to force such a set, or extend the same endpoint-reservation comparison to four hubs/local block rank and combine it with genuine rank-decreasing surgery. No Lean certification is claimed.
