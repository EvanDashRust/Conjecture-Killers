# Two terminals at opposite ends of a path decomposition

**Finite computer-assisted theorem.** Let a finite simple graph have
a path decomposition of width at most five with distinct \(x,y\)
in the first and last bags respectively. Require \(\deg(x)\ge2\),
\(\deg(y)\ge1\) and all other degrees at least three. Then the
graph has a physical simple cycle of length 4, 8, 16 or 32.
Connectivity is not required. This supplies input 3 of
[the strip argument](strip_power.md).

## Normalization of the degrees and the word

Use [the forward construction](width_dp.md#normalization), with
the original introduction order chosen to begin at \(x\) and
the original forget order chosen to end at \(y\). This works
since their intervals meet the first and last bags respectively.
Initialize one of the five slots with degree credit one and
no edges, representing \(x\). Cap degrees at three and require
three on forgetting. This treats \(x\) exactly as intended,
since one plus its actual degree reaches three exactly when
that degree reaches two. All later introductions start at zero.
The credit contributes no path. After forgetting every vertex
except \(y\), at least one step has occurred. The remaining
slots are isolated padding and \(y\). In particular at most
one has positive degree. The search tests this necessary
condition after **every** nonempty prefix. No such prefix
occurs.

## Transfer and compression

The [C++20 program](end_search.cpp) imports the matching and
occupancy rules of [the smaller checker](width_dp.cpp). It uses
the 111 types on five slots including the empty one, all 120
slot permutations and all possible choices of a vertex to
forget and its newly added incident edges. A length field
represents lengths zero through 31. The constants called
`one` and `two` have bits at the target lengths minus one
and minus two respectively. They implement the closure test
for a single old path and one or two new edges. The only
setup data taken from the smaller checker are independent
of length.

In normalized mode a row with an internal-site mask \(I\) means
that the path system's internal active sites are **contained in**
\(I\). Saturate all supersets after each step, in increasing
order of source mask size. Equivalently the extra sites are
reserved and unavailable for future edges. Every exact system
is still represented. Conversely any use of a relaxed row
by an ordinary transition takes edges only at real ends or
unreserved sites, hence yields a real system with at most
the indicated internal sites. No mark is allowed to replace
an endpoint. In particular a rejection by closure always has
a physical witness. A two-path system of total length 31 may
be discarded since at least two more edges are needed for it
to contribute to a single cycle. Extension and joining never
reduce the total. Use of either constituent alone is recorded
in the one-path rows.

Thus an edge to an old neighbor can be rejected in advance
when the fully relaxed row with these two ends hits `one`.
A pair of edges through the forgotten vertex is rejected if
the row allowing every other internal slot **except** this
vertex hits `two`. The two new neighbors must be old slots
for the second early test. A brand new slot has no old paths.
The normal transition still checks all closures.

Hashing uses full-key equality with linear probing. Keys contain
every length field and all five degrees. Each thread reads a
fixed interval of the queue and writes to a private candidate
vector. The queue and dictionary are updated serially between
these intervals. State numbering can change with scheduling.
A state cap exits UNRESOLVED. The output depths refer to
shortest derivations only and do not bound all possible orders.

## Replay

Run from this directory. The first call on the short field
is a control using zero initial credit. Its terminal condition
is stronger as a rejection test than the old completed-graph
test. Both searches have identical state and transition counts.

~~~sh
export OMP_NUM_THREADS=4
g++ -O3 -march=native -std=c++20 -fopenmp end_search.cpp -o /tmp/end16
/tmp/end16 100000 0 0 1
g++ -O3 -march=native -std=c++20 -fopenmp -DLONG_WINDOW end_search.cpp -o /tmp/end32
/tmp/end32 23000000 1 1 0
~~~

The control gives 70,798 states and 235,018 transitions.
The [32-length run](end32_receipt.txt) gives 10,102,497 states
and 34,033,124 transitions. Full table equality is used in
both cases. The [exploratory shorter run](end16_trial.txt) with
one initial credit reached a 40-million-state budget **unresolved**.
Its earlier implementation used equivalent cycle masks with
a weaker early filter. No conclusion at cutoff sixteen for
opposite ends follows from it.

A second [full-table run](end32_exact.txt) used
`OMP_NUM_THREADS=4 /tmp/end32 22000000 1 0 0`.
It disables the internal-mask relaxation, the rank-two truncation
at length 31 and both early closure filters. It closed 10,697,077
states with 36,190,913 transitions. This is a check of the
optimizations using the same underlying transition rules.
