# The finite uniform factor result

30 December 2026 UTC. In any finite simple graph take a nonempty family of disjoint k-cycles. Suppose some matching covers all their vertices, every matching edge goes from one selected cycle to a different selected cycle and at most one such edge runs between any pair. If the graph is dyadic-free and \(k\ge5\), then
\[
                  k\in\{10,12,14,18,20,22,24,26,28,30\}.
\]
The simple quotient on the polygons must have girth at most four, and for \(k\ge18\) it must have a triangle. These conclusions are independent of all order comparisons, and unused host edges do not affect them.

| Length | Proof or necessary conditions |
|---|---|
| Any power of two at least four | The polygon itself |
| Odd \(k\ge5\) | [Odd theorem](uniform_odd_factors.md), including the earlier [5](pentagon_factor.md) and [7](heptagon_path.md) arguments |
| 6 | [Hexagons](hexagon_parallel.md), even with repeated partners |
| 10, 12, 14 | [Short even returns](low_even_pressure.md) require a quotient triangle or quadrilateral of even physical lift parity |
| 18, 20, 22, 24, 26, 28, 30 | [Same test](low_even_pressure.md) requires respectively 1, 1, 1, 2, 2, 3, 3 such triangles at a common quotient site, disjoint elsewhere |
| 34, 36, 38 | [Four-contact parity](even_thirty_four.md), [short suffixes](even_thirty_six.md) and [joined intervals](even_thirty_eight.md) |
| 40 | [Zero block excess](even_zero.md) |
| 50, 52, 54 | [Shadow pruning](even_core.md) and [last ten parities](even_fifty_four.md) |
| Other even k from 42 through 468 | [Centered intervals](even_center.md) and the power-of-two cases |
| Even k from 470 | [Long factors](long_even_factors.md) |

In particular all lengths from 31 are covered under these hypotheses. With quotient girth at least five, every \(k\ge5\) is covered. [Starting on a deficient polygon](factor_start.md) gives additional cases under its own path conditions. The cited files include written graph deductions and the arithmetic receipts where required. There is no complete proof-assistant replay of the table. No claim that any one of the ten remaining lengths occurs in a dyadic-free host is intended.
