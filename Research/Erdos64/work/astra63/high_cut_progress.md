# High stars at the two-defect minimum

29 December 2026 UTC. These are finite comparisons. The [minimum M](two_defect_hubs.md) allows two bivalent vertices. Take fewest edges second and suppose a maximum cut has exactly three monochromatic edges. Neither this cut hypothesis nor \(M=N\) has been proved. The following implications concern this cut in that comparison.

1. [Even-star rank](even_star_rank.md) applies to every exact one-free physical incidence system. With two free branches at the present cut, [the spread argument](even_star_spread.md) bounds **order and degrees by the number E of even-degree high vertices alone**. It uses the [sharper mask inequality](two_defect_masks.md) for the numerical refinement.
2. At most four high branches force [all the opposite high degrees to be four](four_high_two_free.md). [A switch at one such middle](switched_high_cut.md) then excludes two and three high branches. The second proof includes an independent, narrower clique check.
3. [Four high branches are impossible](four_switched_cut.md). This uses finite algebra in dimension four, with separately written C++ and Python controls agreeing on all aggregate counts.
4. [Five high branches force all opposite high degrees to be four](five_high_two_free.md). Two implementations check the local six-dimensional cases.

5. [Essential pairs](essential_high_pairs.md) give an algebraic descent by deleting any high coordinate whose graph of tight pair symbols can be four-colored. [The six-transfer test](six_transfer.md) excludes exactly six high sites on either side when \(E=4\), by a character sum with an exact integer certificate.

6. [Positive middle masks](positive_middle_masks.md) give a stronger product estimate in which **every odd high degree cancels** after multiplying the orientations. The [six-even calculation](six_even_cut.md) excludes both \(E=4\) and \(E=5\), independently of the six-output certificate and the largest switch enumerations. The latter enumerations also narrow \(E=6\).

7. [Pairing length-four links](six_even_links.md) excludes both remaining six-even profiles by a physical square-free projection on six labels and two independent changes of its edges.

In particular each side has at least five high sites and \(E\ge7\). For larger E the upper bounds on the order and the maximum degree depend on E. The proofs use the cited comparison and finite-exclusion inputs. No proof-assistant certification of these results is claimed.
