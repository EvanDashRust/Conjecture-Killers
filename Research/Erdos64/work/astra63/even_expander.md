# Even cycle intervals in expanding graphs with small degree loss

30 December 2026 UTC. The argument for [flexible entrances](expander_entrances.md) also gives a result independent of **any** minimum order. There is no lower bound on girth. All cycle lengths and graph degrees are physical. All graphs are finite and simple.

## 1. Two statements

Let G be a 2-connected graph of sufficiently large order n, in which every vertex set of size at most \(n/2\) has at least \(n^{-1/1000}\) times its size in external neighbors.

* If the maximum degree and the number of sites below degree three are both at most \(n^{2/5}\), then G has **every even cycle length** in
\[
                            [n^{27/1000}, n^{28/1000}].           \tag{1}
\]
* If the maximum degree is at most \(n^{0.85}\) and the number of sites below degree three at most \(n^{0.98}\), G has a dyadic cycle. This assertion uses the general average-degree theorem for dyadic avoidance only on small projections. It need not yield a prescribed length.

In particular (1) applies at minimum degree three and bounded maximum degree with the stated expansion. The arguments also work when the specified expansion holds and no nonempty set of at most \(4 n^{1/1000}\) vertices has fewer than two distinct exterior neighbors, in place of 2-connectivity. Constants are not optimized. These are asymptotic statements, leaving small orders and weak expansion unresolved.

## 2. Local variation without any forbidden cycles

Use \(t=n^{1/1000}\). In [the entrance proof](expander_entrances.md#4-finding-a-cycle-free-of-damaged-small-sides), when the induced J is formed, mark as low **also every surviving site that has lost any incidence**. Count marked sites only once. This gives at most
\[
                  d_J\le d_G+\Delta_G t^{83}
\]
where \(d_G\) counts originally low sites. A clean small side behind at most two sites, as in §5 there, now retains all the original incidences of its vertices in J. It cannot have fewer than two exterior neighbors by the 2-connectivity of G, or by the stated local alternative. The same applies to the small component in the final escape test after one more deletion. These arguments replace all comparisons using a one-site cut.

In the two-contact case keep W, its two exterior neighbors a,b and just the edges meeting W. Every nonempty subset of W has at least two exterior neighbors in this graph. Indeed its star is intact from G and its size is at most \(4t\). So this connected subgraph is a chain of blocks from a to b, allowing bridges. A part hanging from the chain would have just its joint as exterior neighbor. It cannot be a chain of bridges alone, since W is nonempty and every site in W has degree at least three. Between the two chain ends of any nonbridge block all nonterminal degrees within that block are at least three. Two paths there differing by one or two therefore suffice, as they extend by fixed through choices on the rest of the chain.

Here is a self-contained reduction to the [elementary peripheral-cycle lemma](movable_step.md#a-cycle-decomposition-with-one-vertex-avoided) for that last assertion. In a 2-connected simple block of minimum degree three off the two terminals, add the terminal edge if absent and regard it as a marker, ignoring any actual edge there. While a two-vertex cut exists, keep a component off the cut avoiding both terminals, with its incidences to the two cut vertices, which are now the terminals. Add just their marker edge. Such a component exists since any surviving old terminals are together. This produces another 2-connected graph, as after deleting a vertex every part can still reach a surviving cut vertex, and if both survive they are joined. All nonterminal stars are preserved. Two disjoint links from the previous terminals to the cut exist by 2-connectivity, allowing trivial paths. They miss the chosen open component and cannot use the previous marker since both of its ends are occupied. Thus any difference on paths avoiding the new marker lifts through the same links.

The process stops at a simple 3-connected graph with marker xy. At least one nonterminal remains, so the order is at least four by degree. Take a peripheral cycle through x avoiding y, which exists by the cited lemma applied to an edge at x in the graph minus y. On this induced cycle of length l choose z at cyclic distance \(\lfloor(l-1)/2\rfloor\) from x. There is a link from y to z avoiding the rest of the cycle since z has a neighbor in the connected complement. The two cycle arcs together with that same link give simple terminal paths avoiding the marker whose lengths differ by one or two. This proves the desired local variation. No avoidance of squares was needed.

## 3. Supply for the interval theorem

Fix any even P in (1), \(Q=\lceil t^{13}\rceil\). Then \(P\ge1000 Q^2\) for large t, \(6P\le t^{29}\), \(3PQ\le t^{42}\) and \(3PQ+10P\le t^{43}\). Apply the pruning and buffer selection of [entrance §§2–3](expander_entrances.md#2-two-elementary-expansion-facts) with \(p=6P\). No arithmetic property of P is needed at those stages.

Here \(d_J\le t^{484}\). Following [entrance §4](expander_entrances.md#4-finding-a-cycle-free-of-damaged-small-sides), the enlarged dirty set has size at most \(t^{488}\). It can exclude at most \(O(t^{491})\) cycles of any vertex-disjoint family of cycles of length at most t, by the connected-set multiplicity bound there.

We supply more than this number without any minimum comparison. Take a maximal vertex-disjoint family of cycles in J of length at most \(128\lceil\log_2 n\rceil+1\le t\), and let K consist of their vertices. For \(H=J-K\), at most \(d_J+\Delta_G |K|\) sites can be below degree three. By [the elementary high-girth rank bound](short_chorded.md#2-short-cycles-and-splitting),
\[
       3(|H|-d_J-\Delta_G|K|)\le 2|E(H)|\le 2(1+1/32)|H| .
\]
Since J has order \((1-o(1))n\), this gives \(|K|=\Omega(n/(1+\Delta_G))\). Dividing by t gives \(\Omega(t^{599})\) or more disjoint cycles. One remains clean for every step. This uses only the short cycles of J and their actual contacts, even if G has many triangles and squares.

The maximizing exterior, the disjoint or nested blocking sets and the simultaneous short attachments now follow exactly as in [entrance §§4–6](expander_entrances.md#4-finding-a-cycle-free-of-damaged-small-sides), using §2 of the present note whenever a comparison would have been required. They build \(3P\) disjoint supports with actual two-path changes of one or two. The protected paths meet all hypotheses of [the paired chain test](signed_chord_chain.md#3-a-routing-test-that-has-no-surplus-requirement), which gives the chosen P. All size comparisons are uniform in the indicated range of P. In particular this range contains a power of two for sufficiently large n.

## 4. Wider degrees under dyadic avoidance

For the second statement suppose no dyadic occurs. The marked count after each deletion is at most \(t^{981}\), as in the original entrance proof. We need the stronger supply of \(\Omega(n/\log n)\) disjoint short cycles without an order comparison. For this purpose every equal-length projection of private paths of common length two or four between the same set of labels has \(O(1)\) times as many edges as labels. Indeed it is simple and dyadic-free by the real lifts in [physical cleaning §2](physical_chord_packing.md#2-actual-high-vertex-cleaning). Use [Liu and Montgomery's average-degree theorem](https://arxiv.org/abs/2010.15802) on that simple projection in place of the strict order test there. Only the absolute constant changes.

Consequently the two- and four-edge cleaning in \(H=J-K\) for a maximal family as in §3 has a marked set of size \(O(d_J+|K|)\) and all other low sites have degree two with disjoint neighbor sets. As in [entrance §4](expander_entrances.md#4-finding-a-cycle-free-of-damaged-small-sides), \(|K|=\Omega(n)\). This suffices with the larger dirty count. Use a dyadic P from (1) and repeat §3 to contradict its absence. This is the only use of that external average-degree theorem. The interval result under the first set of hypotheses is independent of it.

The [controls](check_expander_entrances.py) test the common local arguments. The additional [finite tests](check_even_expander.py) and [receipt](check_even_expander.txt) check the variation lemma on small graphs without excluding any cycle lengths, and the scale inequalities. These controls are separate from the written asymptotic proof.
