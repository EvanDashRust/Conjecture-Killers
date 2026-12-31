# Terminal profiles in the rounded-demand test

31 December 2026 UTC. A finite search for violations of [the proposed inequality](rounded_demand.md). The library is sampled. The calculation on that library is exhaustive.

Take a connected simple dyadic-free graph of value \(c=3\), with two different terminals. Record their number k of odd degrees and their set A of actual simple through prices. On two disjoint inputs \((k,A),(l,B)\), pair the two sets of terminals. For each of the two pairs identify its sites or join them by one edge. The result has c equal to two precisely when every identified pair has at least one even site and each new edge connects two even sites, assuming simplicity. Indeed each operation must decrease the combined value by two, by [the cut accounting](rounded_demand.md#4-every-two-vertex-cut-has-exact-prices-in-the-degree-count).

The numbers s of added edges achievable over all pairings are exactly \(0\le s\le 2-k-l\), excluding zero if both A and B contain one since a direct edge would be duplicated. Every new simple cycle traverses both inputs. Thus a violation of the rounded inequality arises exactly when \(A+B+s\) avoids all powers of two at least four. This would not necessarily give a counterexample of minimum degree three.

The [C++ generator](demand_tests/profiles.cpp) used arguments `130 400 25` as in [the tree experiments](degree_forests.md), writing `profiles.out`. It perturbs and refills graphs and also tests removing edges with two even ends, retaining connectivity. Each new profile in the [saved list](demand_tests/profiles.txt) has its original terminals, k, an integer mask of A and the edge list. The [independent checker](check_tight_profiles.py) recomputes all 755 profiles and tests every allowed s on unordered pairs with repetition, including positive shifts absent from the generator's two-piece search.

| added edges | pairs | failures |
|---:|---:|---:|
| 0 | 84,675 | 0 |
| 1 | 22,278 | 0 |
| 2 | 3,160 | 0 |

The [receipt](check_tight_profiles.txt) also requires the applicable one-edge and two-edge tests on individual records. These results rule out a value-two violation by gluing two members of this library, even if the underlying graphs differ while producing those profiles. They give no classification of all possible profiles even through order 25.
