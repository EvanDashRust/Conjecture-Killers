# The smallest critical graph is a four-arm diamond

Use finite connected simple graphs with distinct terminals of
degree at least two, all other degrees at least three, and no
simple cycle of length \(4,8,16,\ldots\). Let \(b,d\) be
maximum and minimum lengths of simple terminal paths in edges.
Let \(H\) minimize order and then size among these graphs
with \(b\le2d\), assuming one exists.

**Theorem.** If \(H\) is 2-connected, it contains a proper
subgraph of smaller order in the stated degree class with
\(b=2d+1\). Among such connected subgraphs let \(Y\)
minimize order and then size, allowing the terminals to change.
Then \(Y\) has the following form, with no restriction on
degrees beyond the hypotheses.

* The two terminals each have two arms to the same two sites
  \(x,y\), joined by the edge \(xy\). Each arm consists of
  one edge at each end of a 2-connected graph. The four
  graphs are vertex disjoint, also disjoint from the four
  named sites. These are all vertices and edges.
* The two arms at either terminal have equal minimum \(m\)
  and maximum \(2m\). Here \(m=P\) or \(P+1\) for a
  power of two \(P\ge8\). Both arms have lengths \(2P\)
  and \(2P-2\). The two values of \(P\) differ by a
  factor at least four.
* In particular each of the four interior graphs has two
  distinguished vertices of degree at least two and all
  other degrees at least three inside it. Its minimum
  \(h=m-2\) and maximum \(2h+2\) refer to the two
  vertices receiving the outer edges. It has **no path of
  length \(2h+1\)** between them.

This is an arbitrary-degree extension of the
[cubic critical diamond conclusion](../shore_push/MinimumCriticalDonor.md).
It does not include that argument's later cubic analysis of
the next smallest graph. The proof is computer-assisted.

## Proof and dependency map

[Extraction](critical_general.md) gives existence.
[Minimization](smallest_critical.md) proves 2-connectivity
and gives two alternatives. In the common-mark case it
already gives the diamond and the stated phases. A path
one shorter than maximum in a trimmed arm would give
a physical arm of length \(2m-1\). Close with its sibling
of length \(2P\) for \(m=P\), or \(2P-2\) for
\(m=P+1\), and the edge \(xy\). The resulting simple
cycle has length \(4P\), proving the last assertion.

In the disjoint-mark case take any maximal chain. Count
as regions the ends having at least three marks, active
overlaps and disjoint intervals between consecutive pairs.
There are [at most two](critical_center.md#consequence-for-all-regions),
[at least one](critical_rungs.md) and no possibilities
for just one, by the [active](critical_one_active.md),
[larger-end](critical_large_end.md) and
[disjoint](critical_one_disjoint.md) arguments.

Neither of the two regions is [active](critical_two_active.md).
A larger end has output estimate at least two, whether its
nearest pair [shares a mark](critical_shared_end.md) or
[does not](critical_unshared_end.md). This is
[impossible even facing a zero estimate](critical_large_opposite.md).
Thus both regions are disjoint intervals, and
[neither can have zero estimate](two_disjoint.md).
The [local estimates](disjoint_positive.md) and
[common-pair argument](critical_join.md) exclude this last
case, completing the proof.

## Replay and scope

In addition to the [short-path](short_paths.md) and
[nine-edge spread](disjoint_core.md#a-strict-spread-threshold)
dependencies, use these replays here with Python assertions
enabled. Each proof describes its range and coverage.

~~~sh
set -e
python3 -B check_small_matching.py > /tmp/matching64.log
diff -u small_matching.txt /tmp/matching64.log
python3 -B check_apex_width_three.py > /tmp/apex64.log
diff -u apex_width_three.txt /tmp/apex64.log
python3 -B check_disjoint_positive.py > /tmp/disjoint64.log
diff -u disjoint_positive.txt /tmp/disjoint64.log
python3 -B check_critical_join.py > /tmp/join64.log
diff -u critical_join.txt /tmp/join64.log
~~~

An independent path insertion check for the last two searches
also passed on all 803,276 queried pairs of feet. Run
`python3 -B audit_positive.py` with g++ and C++17. Its output
agrees with `cat disjoint_positive.txt critical_join.txt`.
For each candidate length the [second implementation](physical_ears.cpp)
checks the cycle obstruction, physically inserts the path and
checks both terminal floors, the required maxima bound and
the forbidden lengths between inputs by ordinary path search.
Its array and mask bounds are assertions which stop the audit
on overflow. The driver compares every accepted and rejected
length. This independently checks the jump optimization, while
sharing the extension strategy and mathematical reduction.

The four interior graphs remain an obligation. Each sits
in a proper part of \(Y\), so no connected subgraph
inside it meeting the degree conditions can have maximum at
most twice distance plus one. The [cubic shortening proof](../shore_push/MissingTopThreeDonor.md)
uses cubic structure and a different surplus hypothesis.
The [cutvertex alternative](../shore_push/LeastDetourBlock.md)
for \(H\) also remains, so this theorem alone gives no
solution of Erdős 64.
