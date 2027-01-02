# Finite controls and reproduction

Run from this directory with CPython 3.14.7 and the versions in requirements.txt. Use an isolated environment. Assertions must be enabled.

```text
python -m pip install -r requirements.txt
python -B verify.py
python -B fold.py two_tips.json --family 7
python -B rup.py two_tips
python -B bank.py positive_bank.json
```

The verifier re-encodes the instance, compares DIMACS and its map, checks the stored five-step RUP derivation against 81 input clauses, then reproduces the adjacent check_*.txt receipts. The SAT program takes the documented graph JSON. Boundary-only edges are omitted. A selector makes each label active iff some selected child has an incidence. The cardinality encoding uses two exclusive color indicators per active label. Implications are guarded by the selected child or child pair. Fixed families are integer bitmasks, starting with the component having the smallest ordinary index. A saved solver trace is not certified until checked. The included standalone checker accepts only reverse-unit-propagation steps. A minimal core is by inclusion, relative to the quotas.

## Test domains

* [check_fold.py](check_fold.py) enumerates path Q=0,...,5 and three through six open sites, with every Q position used. Each open site has zero, one or two consecutive Q contacts. Sort the contact lists, discard repeated pairs sharing both ends by the forbidden square, and enumerate every ordinary edge subset preserving Q distance and dyadic avoidance. These two pruning tests are hereditary under adding edges. Equal-list sites can give duplicates, so counts are arrays, not isomorphism classes. For the folded census retain only components with at least two contacts each. Test every family reaching six labels and every quota coloring modulo complement against direct simple-cycle DFS. The SAT comparison samples every 73rd retained array and checks every extra deterministic fixture.
* The census has 11,446 arrays before the component filter and 2,639 after. It checks 30,830 colorings on 3,083 qualifying families. 25 arrays have a feasible selection. All retained arrays have at least two low open sites. Additional fixtures check shared ordinary subpaths, old and repeated labels, more than six children and quota-relative cores. See [receipt](check_fold.txt).
* [check_bank.py](check_bank.py) checks an exterior with lengths 12 and 13 on every pre-filter array. It enumerates all reachable substitution subsets and eligible prefix transitions. For every subset it directly restores each set of still-usable tips and checks every supplied closure. There were 111,285 prefix subsets and 605,552 closures. Additional cases include loss to a visited tip beyond the replaced interval, exact saturation and a deliberately bad 16-cycle. See [receipt](check_bank.txt).
* The separate 16-site test is Level 4. The actual three path-rule obstruction already appears on two tips. The full computed quotient remains distinct from the original graph.

## Imported controls

At V in [the pin list](DependencyMap.md), node v24.22.3 reproduced the outputs of check_pass866.js through check_pass873.js. The receipts through 872 contain additional prose. At M the Python runs of leviathan_high_check, leviathan_mixed_check, leviathan_turn_check, shared_leviathan_check and restart_check matched their receipts. At A the unmodified verify.py reproduced all checks. These runs check stated finite cases only. No effective signed constants, graph-independent census or Lean verification are inferred.

[Separator checks](check_separator.py) compare ordinary packing and hitting masks in 1,420 connected cases, then verify one-joint reduction and 7,157 genuine prefix lifts on the specified atlas and seeded multi-incidence graphs. For all simple support graphs on two through five projected vertices, the fundamental cycles are expanded with explicit interval choices and at most one bank. This checks 882 exterior and 551 interior cycle reconstructions. [Receipt](check_separator.txt). It neither samples the unknown uniform constants nor proves Mader's theorem. The V874–876 and A+ HighRatioDescent receipts reproduced.

[Rooted core tests](check_core.py) check 568 seeded atlas selections and six explicit multi-branch inputs, all 925 subsets of their gate groups, 936 real prefix extensions and 1,244 actual hub-to-hub lifts. [Receipt](check_core.txt). The smaller subgraphs are geometry controls, not minima. Archimedes' check_hub_descent.py reproduced its receipt at 74bf048e.

[Remote-site controls](check_metric.py) check 1,285 reconnections, including 71 with meeting tails off the exterior, 430 equal final contacts and 581 uses of the second exterior. They distinguish 281 short first-block instances from 1,004 cases where that block already spans the required distance. [Receipt](check_metric.txt).

[Passage controls](check_bill.py) check 289 chosen occurrence trees, including 111 branching block nodes, the metric triangle through restored labels, direction budgets, 15,414 segments through 426 panels, 645 cyclic spoke counts in 726 even sets and 147,776 panel groupings. A preliminary check reused number 100 for a block node and an ordinary vertex at height six. The checker now allocates block identifiers strictly above the largest ordinary index. [Receipt](check_bill.txt). The geometric fixtures range beyond the conjectural degree and dyadic exclusions. No estimate is inferred by extrapolating a numerical coefficient.

A's check_label_expenditure and check_spine_retention reproduced at 0468e13b. M's radial_cut_check, shared_leviathan_check and radial_joint_check reproduced at c0931256.

[Exterior controls](check_exterior.py) check 932 two-end hulls, 10,789 greedy span chains including 146 coincident joints, 32,768 repeated-name selections and 220 old-label assignments plus 21 families with five near names each. [Receipt](check_exterior.txt). The graph library calls the two-vertex edge biconnected. The cycle test excludes that convention and treats a bridge only under the explicit bridge rule. Seven local scripts passed in one replay.

[Relative parity controls](check_relative.py) compare direct parity enumeration to a fundamental-circuit basis on 833 systems, including loops and parallel edges. They check 30,484 selections, 41,010 residual paths and 5,003 edge marginals. The explicit 41-site example rejects closing two paths through the same old label to a 32-cycle. In 720 rooted network tests the numerical tours made 3,633 terminal transitions. [Receipt](check_relative.txt). Eight deterministic scripts and the stored RUP certificate passed a full replay.

[Injection controls](check_injection.py) tested 6,211 allocations, 603 switches and 2,016 actual crossing cycles, including 112 aligned intermediate turns. [Receipt](check_injection.txt).

[Scale controls](check_scales.py) include literal arm decomposition, 16,010 selections following shortest high passages, direct graph enumeration against degree-two suppression on 142 small inputs, and 3,604 scalar scale checks. [Receipt](check_scales.txt). The literal three-group host and quotient were also expanded separately by the commands in [ScaleModels §5](ScaleModels.md). Their generated edge files have SHA-256 digests E837A36F2353BBBA77248C0A17BB83A12457E592DEF7F2F5C6DDE83B9C76C7BD and C918CD18A3CD91430B496882B7D6FB499DFFA8F9EF47B4BF675275EA58AC771A respectively. The compact generators are committed. The host's full residual-cycle enumeration without the block-chain shortcut gave the same 14,112 lengths by count and the same maximum and empty dyadic list. Ten local scripts passed.

[General repair](check_repair.py) compared 1,233 complete cycle-length multisets on 640 graphs. [Series repair](check_series.py) checked 458,002 binary split systems, including 124 exact identities, across the 2-connected atlas and synthetic systems. The canonical lift check uses actual projected vertex sequences. Seven synthetic cases admitted a repair missed by the distinct-site matcher. The computations test scope and simultaneous repair, without a claim of minimum graphs. [First receipt](check_repair.txt) and [second receipt](check_series.txt). Twelve scripts passed.

[One-hub controls](check_offsets.py) check 1,398 actual graphs/terminal choices and 16,112 assignments against direct simple-cycle enumeration. [Four-site verification](check_four.py) enumerates every 18-bit array twice. It finds 28,717 qualifying arrays, 429 inclusion-minimal arrays and 30 orbits. Sorting edge masks numerically before testing bit inclusion was an incorrect preliminary shortcut (31 provisional patterns). The retained checker tries all permutations and verifies complement propagation independently. It also tests 10,872 physical paired closures. [Hub receipt](check_offsets.txt) and [four-site receipt](check_four.txt). All fourteen scripts passed together.
