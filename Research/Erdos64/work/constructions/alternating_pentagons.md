# Dyadic cycles in alternating networks of pentagons and bare vertices

Let Q be a nonempty finite simple bipartite graph with parts X and Y. Every vertex of X has degree at least three and accepts every turn. Each vertex of Y has five neighbors in a fixed cyclic order, and a turn is permitted when the neighbors are consecutive. Replace each Y vertex by a pentagon in the given order. Keep its edges to X as single connector edges. The resulting graph has a simple cycle of length a power of two.

## A cycle with one nonconsecutive turn

Take a simple path P all of whose internal turns are permitted. Extend one endpoint until no unused neighbor offers a permitted continuation. Every permissible continuation from this final endpoint must now lead to an earlier path vertex.

If P ends at a pentagon z, its incoming port has two permissible neighboring ports leading to distinct earlier X vertices b,c. Follow the segment of P from b to c and close through z. All internal turns inherited from P are permitted, and the turns at b,c are unrestricted. The two ports at z have a common neighbor in its five-cycle, so they are nonconsecutive. Thus the resulting simple cycle has exactly one nonconsecutive turn.

If P ends at x in X, take two neighbors p,q other than its predecessor. They are earlier Y vertices; relabel them so p precedes q on P. The suffixes from p or q to x close to simple cycles via xp or xq. Their only potentially nonconsecutive turn is at the initial vertex. If either has a nonconsecutive turn, it is the desired cycle. Otherwise take the segment of P from p to q and close through x. The turn at p remains permitted. The incoming P port at q and the port from q to x are distinct, since x comes last and q is not its predecessor. Both are consecutive to the outgoing P port at q, by compatibility of P and the preceding suffix test. They are therefore nonconsecutive to each other. Every other turn on this simple cycle is permitted.

The argument also works for any triangle-free graph of permitted turns of minimum degree at least two at every restricted vertex Y. Triangle-freeness ensures that two distinct neighbors of one port form a forbidden turn.

## One exceptional edge or two deficient vertices

Allow one edge between two bare vertices, or one edge between two pentagons, with all other edges alternating. Omit this edge. Bare endpoints now have at least two neighbors and allow a turn. A pentagon endpoint retains four ports inducing a path on four vertices in its permitted-turn graph, so it too allows a turn. Only the two endpoints p,q can now fail the original degree or turn-degree hypothesis.

Start with a permitted two-edge path through p. Extend at both ends, one vertex at a time, until neither allows an extension by a new vertex. If either endpoint is nondeficient, the preceding single-end argument applied there gives a cycle with one nonconsecutive turn. Reversal preserves all turn conditions. If both endpoints are deficient they must be distinct, and both different from the internal p, whereas only q is available. This proves the extension and gives a cycle avoiding the exceptional edge.

In an otherwise alternating graph with arbitrary deficient set D, it suffices that some compatible path of positive length has all but at most one vertex of D strictly internally. In particular the conclusion holds for two deficient vertices, whether on the same or different sides, provided at least one of them allows some turn. An independent exact check over rotations of all 33 connected incidence graphs with five degree-five pentagons, seven degree-three bare vertices and two degree-two bare vertices appears in `pent_two_free_defects_n14.json`.

## Contracting alternating components

Allow arbitrary edges between vertices of the same type. Delete all such edges and consider the connected components of the remaining alternating graph. If one component has at most two deleted ends, then all but those ends retain the original local hypotheses. If no more than one vertex is deficient, the two endpoints of a maximal compatible path cannot both be deficient. If two distinct vertices each lost a single edge, the preceding argument applies. Such a component contains an edge, since an isolated bare vertex would have lost at least three ends and an isolated pentagon five. Thus the component contains an alternating simple cycle with one nonconsecutive turn.

Consequently contracting all alternating components in a dyadic-free network must give a multigraph of minimum degree at least three, counting loops twice. A tree or unicyclic connected component of this multigraph forces a dyadic cycle in the original network. This conclusion allows arbitrarily many same-type edges elsewhere.

In K₂,₅ use identical cyclic orders at the two degree-five pentagon vertices and leave all five degree-two vertices bare. Every simple quotient cycle uses the same pair of ports at both pentagons, so its number of nonconsecutive turns is zero or two. The second case yields a physical cycle of length eight. This separates the one-turn conclusion from the existence of dyadic cycles with more turns.

## Exact lengths in the physical graph

Write h for the number of pentagons on the simple alternating cycle. Each of its h−1 consecutive passages contributes 3 or 6 edges, charging the two connectors plus an arc of length 1 or 4. The nonconsecutive passage contributes 4 or 5. All choices are independent since the quotient cycle is simple. The attainable lengths are precisely the integers strictly between 3h and 6h that are not divisible by three, and each is realized by an actual simple cycle.

The least power of two exceeding 3h is strictly less than 6h because the positive multiple 3h is not a power of two. This power is at least four and is not divisible by three. The exact spectrum in both directions and the power-of-two conclusion are kernel-checked in `PentagonOneTurn.lean`, using Lean 4.33.1. Its printed axioms are `propext`, `Classical.choice`, and `Quot.sound`.

More generally, if a simple quotient cycle has h pentagons, b bare vertices and d nonconsecutive pentagon turns, its lengths are b+2h+d+3i+j with 0≤i≤h−d and 0≤j≤d. For d≥2 this fills [b+2h+d,b+5h−d]. For d=1 it fills the open interval (b+2h,b+5h) except the residue b+2h modulo three. One additional pentagon or bare visit can change whether a particular dyadic length is attained, so an alternating cycle contained in the retained subgraph is used in the preceding results.

In the alternating case b=h, if [4h,5h] contains a power of two, every d≥1 suffices. If at some pentagon three ports each pair of which occurs on a quotient 2h-cycle of such a size, at least one pair is nonconsecutive. These checks were also made independently by `one_pent_turn.py` and `pent_forced_ports.py` on all rotations of K₃,₅ and all 45 connected (5,3)-biregular graphs with six pentagons.
## Two defects and parity

For an alternating cycle with two nonconsecutive turns the exact interval is [3h+2,6h−2]. The least power of two at least 3h+2 is at most 6h+2. If the interval misses every such power, its preceding power must be 3h+1: indeed the preceding power is at most 3h+1, and a value at most 3h−1 would double to at most 6h−2; 3h cannot be a power. In particular even h≥2 always succeeds, since 3h+1 is then odd and greater than one.

Suppose two pentagons are linked by five internally vertex-disjoint alternating paths, all internally consecutive at their pentagons. Each arm i has length 2tᵢ in the original alternating quotient. If one pair of arms has different turn status at its two endpoints, that pair gives a one-defect cycle. Otherwise the bad-pair graphs at the two endpoints agree and form a five-cycle on the arms. This odd cycle has an edge ij for which tᵢ,tⱼ have the same parity. That pair gives two defects on a cycle with h=tᵢ+tⱼ even. The original network thus has a dyadic simple cycle for arbitrary arm lengths.

A second consequence uses any finite simple 5-regular graph R with a cyclic order of neighbors at each vertex. Join every pair of adjacent terminal pentagons by an alternating path of even length 2tₑ in the quotient, with all internal pentagon turns consecutive; require the subdivision paths to be internally disjoint from each other and from R. Assume the sum of tₑ is even on every simple R-cycle, for example tₑ=1 for all edges of a bipartite R. Start a maximal internally consecutive simple path in R. Its terminal pentagon z has two allowed earlier neighbors p,q, with p before q. Each suffix to z closed by its appropriate edge has at most one bad turn, namely at its initial vertex. If neither suffix gives a one-defect cycle, both are fully consecutive. The p-to-q segment closed through z then has exactly two bad turns: at z the selected ports share a common neighbor, and at q the incoming P port and the qz port both neighbor q's outgoing port. All other turns are consecutive. Its expansion has h equal to the sum of the tₑ, which is even. Thus there is a dyadic simple cycle. The same proof permits any selected five terminal incidences with the stated local turn structure.
