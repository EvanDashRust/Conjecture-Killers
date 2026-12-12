# An explicit local density bound at pathwidth three

In any finite simple graph consider an ordering with at most
three distinct external neighbors after each prefix. Assign
each edge to its earlier endpoint. For **every** interval of
34 consecutive sites of degree at least three, the edges
assigned to that interval contain a simple cycle of length
4, 8 or 16.

Consequently at pathwidth at most three there are at least
\(\lfloor n/34\rfloor-b\) pairwise edge-disjoint cycles of
these lengths, where \(b\) counts sites of degree below three.
Use the forget order and partition it into consecutive 34-site
intervals. At minimum degree three this applies even after
deleting \(k\) edges to reach the required pathwidth, with
\(b\le2k\). Sites of arbitrarily large degree can occur in
several cycles.

Use [the forward transfer](width_dp.md#normalization).
At the start of the interval forget earlier edges, but credit
each of the three active sites with degree three. This suffices
as a relaxation since any later introduction has no incidence
to previously forgotten sites. Take the same steps as in the
full word, testing degree at least three on forgetting. Any
cycle seen uses only edges assigned in the interval.
[The search](run_bound.cpp) shows 34 steps impossible.

The pruning compares states at equal depth and with identical
labeled degrees. Discard one when a retained one has a subset
in every path row. Every future transition from the discarded
state is permitted from the retained one, giving the same degrees
and subset relation. All open outputs are unions of translated
bits and all cycle rejections are positive availability tests.
Canonical representatives after a step might choose different
labels, but future steps can be relabeled accordingly. Thus
the longest possible continuation cannot decrease. The code
sorts by number of set bits and stores increasing feature lists
(row, length) in a trie. A traversal using only features present
in a candidate and reaching a stored leaf is exactly a subset
test. Empty path-system bits are common.

Replay with C++20 from this directory.

~~~sh
g++ -O3 -std=c++20 run_bound.cpp -o /tmp/regular64
/tmp/regular64 3
~~~

The [last two layers](run_receipt.txt) have one and zero states.
A trial with argument 4 exceeded the state budget at layer 15
with 255,254 states retained. No width-four numerical bound
is inferred.
