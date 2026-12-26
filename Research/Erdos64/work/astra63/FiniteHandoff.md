# Erdős #64 · Finite searches and two-defect cuts · 26 December

Restart on **research/erdos64-astra63**, after fetching and checking for unrelated work. Previous [exact residue handoff](StableHandoff.md) and [terminal-core handoff](MenuHandoff.md). The previously untracked Python cache is unrelated. No proof of the full conjecture and no certified counterexample. The new finite results are computer-assisted, with written reductions and reproducible searches. The Lean files at [the arithmetic checkpoint](StableHandoff.md), [the tree checkpoint](FoldHandoff.md) and [the side-arm checkpoint](SideHandoff.md) do not certify these searches.

## Finite progress

* [Circumference](circumference_search.md). Without an order or maximum-degree cap, a graph of minimum degree at least two with at most one bivalent and no dyadic cycle must have circumference at least **40**. This includes all graphs of minimum degree three avoiding dyadics. Initial search publication [561ae06](https://github.com/EvanDashRust/Conjecture-Killers/commit/561ae06138fda9a3a0bb3c02e2e44ae82984b9f9) covered 35. This handoff incorporates all rows through 39, with 767,655,758 calls in the circumference searches. The code currently supports up to 39. Higher values require verifying new rows and revisiting the two-foot bound.
* [Incidence packing](incidence_packing.md), [61f0cc3](https://github.com/EvanDashRust/Conjecture-Killers/commit/61f0cc3dc01fd41b69076c52648a1cc84c64a63d). A row exception or unused column tag charges at most two total losses in a collision. This gives a degree-sensitive finite restriction at M, and an especially simple binary labelling in the subcubic case. The projection must be below the appropriate two-defect minimum.
* [Longer terminals](extended_terminals.md), [21bc1c3](https://github.com/EvanDashRust/Conjecture-Killers/commit/21bc1c3e87ec9ff2c63ada668033dd13e4f75d67). Ordinary links have maximum terminal path length at least 23 even if only 4, 8, 16 are forbidden. For the two-defect minimum \(M\ge24\), and for the subcubic version \(M_3\ge30\). The spare calculation now reaches maximum through-price 19 and gives the same six types as the maximum-16 checkpoint, including the fifteen-site shape, with full menus from each pair distance to order minus one. The exceptional two-foot extension is an induction, not a lookup assuming the classification.
* [Four edge deletions](four_deletions.md), [a4f0ecc](https://github.com/EvanDashRust/Conjecture-Killers/commit/a4f0eccb4916b7aa92a299fae964cf94ca4785f3). A dyadic-free subcubic graph with at most two bivalents and all remaining sites cubic, becoming bipartite after four edge deletions, has order at least \(3M_3-4\). Thus a graph attaining \(M_3\) requires at least five deletions. In particular a cubic graph on at most 85 sites becoming bipartite after at most five edge deletions has a dyadic. A weight-three relation in the cut gives a projection onto at most 17 sites. The profile bound and a virtual leaf force a seven- or fifteen-site start for the extension search. Two labelling enumerations agree on all 576 starts.

* [Order cap and incidence fibres](https://github.com/EvanDashRust/Conjecture-Killers/commit/8ce81bb0f2e36c7a2ba4bbb369962fe488c6f1ca). The [subcubic order test](cap_order.md) raises the lower bound on \(M_3\) to **36**. The [fibre count](projection_fibres.md) gives order at least **144** in the bipartite cubic case, and at least **120** for minimum degree three even allowing one monochromatic edge and arbitrary maximum degree. See the full table there for different distances from bipartiteness. Only closed rows in the pinned receipts are used.

These conclusions have different scopes. A counterexample would make the [one-defect minimum](terminal_comparison.md) N finite. It would then make \(M\le N\) finite, but we have no deduction that any of those minima are equal, that a least graph is subcubic, or that it has a cut with at most four internal edges.

## Reproduce

Use the commands in the three search notes, Python assertions on, and a C++20 compiler with unsigned 128-bit integer support for the terminal extensions. The computation here used Python 3.14.7 and Zig 0.14.1. Verify the ordinary rows 2 through 19 first. The subcubic comparison through order 28 and the spare table through maximum 16 suffice for the four-deletion argument. Quick local checks in this directory are

~~~sh
python -B check_incidence_packing.py
python -B check_projection_fibres.py
python -B replay_cap_order.py --control
python -B replay_extended_terminals.py --hashes
python -B check_extended_terminals.py
python -B check_four_deletions.py line_seeds.txt
~~~

[Incidence receipt](check_incidence_packing.txt) · [terminal rows](extended_terminals.txt) · [terminal checks](check_extended_terminals.txt) · [seed checks](check_four_deletions.txt) · [line search](four_deletions.txt) · [circumference rows](circumference_search.txt). A successful check of the reported records does not replace the full searches.

## Directions

For the finite problem the restriction on four-deletion cuts is a first use of the quotient labels. Beyond it both the quotient dimension and the scale of the three-socket projections can grow. At high degree (3) of incidence packing keeps a product cost. For the geometric problem the stable modulus supplies actual exterior returns once there is a large expanding region in the right place. The outstanding issues include arbitrary long accesses to weak pieces, private two-contact sides with unrestricted attachment prices, and conversion to comparisons valid at one fixed finite order.
