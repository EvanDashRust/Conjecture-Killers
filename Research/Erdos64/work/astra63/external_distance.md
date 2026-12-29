# A short ambient path controls distances in nearly full subgraphs

29 December 2026 UTC. This uses [physical detour divergence](physical_detour_diverges.md) and [the signed distance estimate](general_signed_distance.md). The ambient path can meet the chosen block chain arbitrarily.

## Statement

Let G be a finite simple dyadic-free graph of order at most the one-defect minimum N, let H be **any** connected subgraph and let s,t be distinct vertices of H. Let d and m be the shortest and longest simple s,t lengths in H. Count sites of degree below three **in H** by z. Write h for the length of any s,t path Q in G. For every \(\epsilon>0\), with an absolute finite \(K_\epsilon\),
\[
                   d\le \epsilon m+ K_\epsilon(1+z+h).           \tag{1}
\]
In a family of such problems, if the sum of the maxima is \(O(p)\) and the sum of the numbers of problems, low-site counts and ambient path lengths is \(o(p)\), then the minima sum to \(o(p)\). The H's may overlap if the maximum sum has a separate justification. Their Q's need not be disjoint.

The maximum used in (1) is for the specified pair in H. An unrelated terminal pair in the same block may have a much larger maximum.

## Blocks hit by the shortcut

Take the chain of blocks from s to t in H, bridges included. Every component hanging off the chain meets it at only one joint and has a deficient site off the chain. Otherwise restore that joint and prune it if a leaf, giving a strict one-defect contradiction because other chain sites have been omitted. Mark its joint for each such charge. All bivalent sites of the blocks other than their two contacts are covered by original low sites or these marks. Use \(2z\) as an upper bound on the charges. Terminal minima and maxima add along this chain.

Put aside every block containing a vertex of Q, including at its two contacts. At most \(2(h+1)\) are put aside, since a site is in at most two blocks of the chain. In each put-aside nonbridge apply [the arbitrary-terminal theorem](physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals). The bivalents there cost at most the above charges and two more per block. Use a shortest path in every put-aside block, counting each bridge at one. Their total length m' satisfies, for any fixed \(\xi>0\),
\[
                          m'\le\xi m+C_\xi(z+h+1).            \tag{2}
\]
This bound only uses the two chain contacts, without pricing a route from the Q vertex to a contact.

## Unhit runs

Take each remaining maximal consecutive run as one connected problem on its chain ends, with no hanging parts. If r runs remain, \(r\le2h+3\), and the sum of their low-site counts is \(O(z+r)\). Indeed an interior joint of two blocks has degree at least three in the run unless both are bridges. In that case the same low-site or hanging charge applies. Run ends cost at most two per run.

In each run i take the genuine integer interval \([l_i,u_i]\) from the signed theorem with tolerance \(\xi\). For its minimum \(d_i\), maximum \(m_i\) and low-site count \(z_i\), this gives
\[
                         u_i-2l_i\ge a d_i-\xi m_i-C'_\xi(z_i+1)
\]
with \(a>0\) absolute. Every combination of the run choices and the fixed shortest paths of (2) gives a simple s,t path in H.

Retain Q and those fixed paths as ordinary unit edges. Represent each run by one abstract edge with the interval of allowed prices. Its entire interior misses Q and the fixed paths, and different interiors are disjoint. In this graph take the symmetric difference of Q and the chain route. All run edges survive, and at most \(m'+h\) unit edges remain. The result is even and decomposes into edge-disjoint simple circuits. This construction permits arbitrary meetings of Q with the put-aside pieces. If a run is a single bridge its edge is still distinct from all those unit edges.

Lift each circuit separately, using the run passages independently on that circuit. This is a simple cycle with genuine physical lengths, since no two paths in the lift meet off their required joints. A single circuit interval has upper endpoint below twice its lower endpoint by dyadic exclusion. Summing over the circuits gives
\[
                        \sum_i(u_i-2l_i)\le m'+h .
\]
In particular \(a(d-m')\le \xi m+C''_\xi(z+h+1)+m'+h\). Insert (2) and choose \(\xi\) sufficiently small relative to \(\epsilon,a\). This proves (1), including the case of no unhit runs.

The decomposition uses common path pieces only as individual edges, cancelling any duplicates. [Finite checks](check_external_distance.py) and [receipt](check_external_distance.txt) exercise the chain and circuit construction, separately from the two analytic inputs.
