# An even selection preserving one circuit

29 December 2026 UTC. Finite topological proof. The [six-port argument](six_ports.md) alone does not guarantee connectedness after all the indicated passive gaps are removed. We select which gaps to remove before doing any local reassembly. This eliminates the link length entirely in the resulting incidence bound.

## A word on a circle

There are \(p\ge1\) names. A cyclic word of **fixed** occurrences visits every name. In the intervals between consecutive fixed occurrences insert a total of \(m\) optional ordered pairs of names, possibly loops, in arbitrary fixed order. Form the undirected multigraph \(F\) on the names with one edge per optional pair. We may select a subset of these pairs.

For a given selection build the following graph on all the names. Between consecutive fixed occurrences \(u,v\) suppose the selected pairs are \((a_1,b_1),\ldots,(a_k,b_k)\). Add the following edges, permitting loops,
\[
          u a_1,\ b_1 a_2,\ldots,b_{k-1}a_k,\ b_k v .
\]
For no selected pair use just \(uv\). Take the union around the word. The unselected version is connected. Call this graph the retained graph. Its degrees are even if and only if the selected multigraph of pairs has even degrees.

**Theorem.** Put \(s=1024\lceil\log_2(2p)\rceil\). There is a selection of at least
\[
                              (m-sp)/4                           \tag{1}
\]
pairs with even degrees and connected retained graph.

## Splitting the pair graph

Across cuts of fewer than \(s\) nonloop edges recursively split the name set until each nonsingleton part induces an \(s\)-edge-connected multigraph. At most \(s(p-1)\) pairs have been discarded. Include all loops. Write \(F_0\) for what remains and \(m_0=|E(F_0)|\). The parts are its components, counting isolated names. Use the uniform distribution on the binary cycle space of \(F_0\). Every edge has probability \(1/2\) of selection, by toggling any circuit containing it. Such a circuit exists even on parallel edges or loops since there are no bridges.

Suppose the retained graph is disconnected. Color the names by two bits so every retained edge has equal colors at its ends and both colors occur. Along the original word the current color can change only across a selected ordered pair with different end colors. There must be at least one such change since every name has a fixed occurrence. Hence there is a nonempty cut edge set \(D\) in \(F_0\), of size \(d\ge s\). Read the selected entries of \(D\) in the order of the word. Their directions \(01,10\) must alternate. This necessity forgets some constraints and therefore gives an upper bound on failure probability.

## Three counts for a fixed size

**Cut edge sets.** There are at most \((2p)^{4d/s}\) possible edge sets \(D\) of size \(d\). To see this, identify one representative vertex of each component of \(F_0\) at one point, only for counting cuts. Every cut pattern survives by flipping whole component colors if necessary. The identified multigraph is \(s\)-edge-connected if it has at least two sites. Delete loops. Fix an edge cut of size \(d\) and put \(t=\lceil2d/s\rceil\). If there are \(j>t\) sites, contract a uniformly random nonloop edge and remove new loops. Connectivity in the edge-cut sense persists, so the probability of preserving the specified cut is at least \(1-t/j\) conditional on survival so far, by the \(sj/2\) edge lower bound.

Multiplying down to \(t\) sites gives probability at least \(1/\binom{p}{t}\) when \(p\ge t\), starting directly with the final coloring if there were fewer sites. Uniform random bits on the remaining sites then give the specified cut with probability at least \(2^{-t}\). Thus each possible cut is output with probability at least \((2p)^{-t}\), also when \(t>p\). These outputs are mutually exclusive, and \(t\le 3d/s\), proving the stated estimate.

**Orientations and the parity cost.** A cut edge set fixes its coloring within each connected component of \(F_0\) up to a global flip. There are at most \(d/s\) components meeting \(D\), since on each a nonempty cut costs at least \(s\). Hence at most \(2^{d/s}\) direction sequences on \(D\) need testing. Colors of all the other components are immaterial for this necessary test.

The selected bits on \(D\) have a uniform distribution on a binary subspace of codimension at most \(2d/s\). Indeed a selection on \(D\) extends to an even selection precisely if each component of \(F_0-D\) gets an even number of its ends. These parity equations suffice by filling along a spanning tree in each component. Unaffected components give no constraint. Every remaining part of an affected component is a nonempty proper vertex subset in that original component, so at least \(s\) ends of \(D\) meet it. There are at most \(2d/s\) such parts. All feasible restrictions have the same number of extensions by translation. Therefore a probability bound for independent fair bits on \(D\) can be multiplied by \(2^{2d/s}\).

**Alternation.** With independent bits and fixed directions, divide the list \(D\) into successive disjoint triples. In each triple two directions agree. Selecting exactly those two and skipping the third defeats alternation, regardless of all choices outside that triple. This costs a factor at most \(7/8\) per triple.

Thus the probability of disconnection is at most
\[
         \sum_{d\ge s} (2p)^{4d/s}2^{3d/s}(7/8)^{\lfloor d/3\rfloor}
                 \le \sum_{d\ge s} 2^{-d/32}<1/4 .
\]
For example \(\lfloor d/3\rfloor\ge d/4\), \((7/8)^6<1/2\), and \(7/1024+1/32<1/24\). Since the expected size is \(m_0/2\) and at most \(m_0\) is ever selected, some connected outcome selects at least \(m_0/4\). This proves (1).

## Back to the ladder windows

Use the exact spacing, disjointness and endpoint assumptions of [six ports](six_ports.md#the-global-assertion). The same-window count remains \(t A\). For the rest use the same random active choice, so there are at least \((k-tA)/4\) links from active windows to passive stretches. Within each passive stretch pair their endpoints consecutively, omitting at most one. Label both ends of a pair by their respective active source ladders. These are the optional ordered pairs. The fixed word lists **both** rail occurrences of each active ladder in order along the old rim, using the same name at the two occurrences. There are at most \(2p\) stretches, so \(m\ge(k-tA)/8-p\). The case of no active ladder is empty.

Use the theorem. For each selected pair remove its intervening passive gap and retain both links. Unselected pairs impose no changes. Evenness in the pair graph now gives even source count on each active ladder. Use the local strips with two sources in each as in [six ports](six_ports.md).
At an active ladder with no source we may still choose either its two straight rails or two caps using its extreme rungs. Require at least two rungs per ladder, harmless since ladders without any spaced sources can be left passive. Minimize circuit count over the local choices. Every six-port strip lies on just one circuit, by the four matching options. The same holds for each active ladder without sources by the two options just given. The rail portions between successive strips join them into one circuit at each active ladder. Thus the two occurrences of a fixed name and all its retained links are on one and the same circuit. The retained graph is connected, so there is only one circuit.

Each selected pair pays two source contacts, hence one six-port strip in the global count. The single realized circuit contains at least \((m-sp)/4\) designated rungs. In particular
\[
                    \boxed{k\le (t+32)A+8(s+1)p.}                    \tag{2}
\]
The preceding construction was in the original logical graph. Every connector is used at most once and all simultaneous supports are disjoint where required. Thus with true rung maxima above \(J\), (2) gives
\[
         k=O\left((t+1)(M/J+L^2)+p\log(2p)\right)                    \tag{3}
\]
for any logical lengths or physical prices of the external connections. This removes the total link length from [the earlier estimate](six_ports.md#true-prices-on-a-disjoint-window-family). It is essential that each active window can route the required local matchings. An arbitrary graph vertex with four named ports does not, by that fact alone, give two realizable disjoint tracks.

## Independent checks

[The finite replay](check_even_word.py) searches the local ladder graph at both choices of contact side, tests all 15 exterior pairings, and finds 120 disconnected even outcomes among 55,472 choices in 1,260 small word examples. Every disconnection tested has the required alternating cut. The same script counts alternating subsequences for every direction word through size 15. [Receipt](check_even_word.txt). These checks exercise the obstruction and the matching table. The unbounded count is a written proof.
