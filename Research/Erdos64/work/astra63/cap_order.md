# Two searches on a cubic completion

**Finite computer-assisted result.** The subcubic two-defect minimum \(M_3\) of [extended terminals](extended_terminals.md) is at least **36**. That is, a nonempty simple subcubic graph of minimum degree at least two with at most two bivalent sites has a dyadic cycle if its order is at most 35. This statement does not need a lower girth bound or a hypothesis on how one might attach the two bivalents.

As before choose a minimum, minimizing edge count second. Only a connected graph G with two nonadjacent bivalents s,t and cubic completion \(G+st\) that is 3-connected needs testing. That argument uses the subcubic minimum directly. If its order is at most 35 it is at most 34 by parity of the degree sum. The maximum b of an s,t path in G is at least two and at most 33. For \(2\le b\le25\) the computation allowed up to 52 sites, for \(26\le b\le33\) up to 34 sites. These caps apply to **orders**, separately from the bounds on terminal lengths.

The [receipt](cap_order.txt) has 41,644,439 search nodes. The initial column is the order cap. The remaining fields follow the ordinary format in [the circumference proof](circumference_search.md#replay-and-counts). All 32 rows closed using [the wide-mask search](replay_extended_terminals.py) in subcubic mode with the indicated order caps. Its reduction, including why chords and three-arm extensions suffice and why capping the added order is legal here, is in [the earlier terminal proof](extended_terminals.md#ordinary-rows).

## The separate marked-edge implementation

In [the second search](cap_order.cpp) the virtual edge st is physically present and marked. A current graph starts as a cycle of length \(b+1\) with one marked edge. Throughout the partial graph, every old vertex has degree two or three counting the marked edge. Each degree-two site needs exactly one extra incidence. All candidates have all their feet on these sites. Use the following mask of possible prices of a new ear between two of them.

* Exclude price one if the edge already exists, including the marked edge.
* For every simple old path of length d between the two feet that uses the marked edge, exclude each price l with \(d+l>b+1\).
* For every such path avoiding the marked edge, exclude each l with \(d+l\) dyadic.

The second test is exact for the terminal upper bound. Deleting st from the new cycle leaves an actual s,t path using the ear. Conversely a new terminal path using the ear closes by st and removing the ear then leaves just such a marked path. This exchanges the compulsory-jump test of the other program for a marked-path test. Only the third test involves a forbidden physical cycle. It would be incorrect to reject a power length merely because it occurs on a cycle through the marked edge. Neither program permits a physical st. For a tripod, deleting its center leaves three branches, so any new simple cycle uses exactly two. Test the three pair prices. An individual ear costs at most b by the two-link argument, and if the current order is n and the allowed order is K it has price at most \(K+1-n\). Arm prices \(i,A-i,B-i\) use \(A+B-i-2\) new sites. These are the bounds in the pair masks and loops.

The second implementation computes a whole price row per old starting site, keeping separate masks for the two kinds of paths. Stop a continuation only when no unvisited deficient target with a nonempty mask remains. Traversal of saturated internal sites is unrestricted. The two programs make the same pivot choice by scanning deficient sites in decreasing order, taking the first minimum, and numbering new sites on each arm from the center. The order in which different moves are explored is immaterial to the counts. Reversing the numbering within an arm can affect pivot ties, which is why that convention is specified here.

Both programs abort on a branch meeting the degree conditions or running out of storage. Larger artificial completions are not inferred from this search. The [control](replay_cap_order.py) reproduces all 26 earlier rows at order cap 28 with the marked-edge version, including the node and move counts. A full marked-edge replay with the order caps of the current receipt also matched all 32 rows, including move counts.

## Reproduction and consequence

With a C++20 compiler, also supporting unsigned 128-bit integers for the original version, use

~~~sh
python -B replay_cap_order.py --control
python -B replay_cap_order.py --jobs 3 > terminal34.txt
diff -u cap_order.txt terminal34.txt
python -B replay_cap_order.py --marked --jobs 3 > marked34.txt
diff -u cap_order.txt marked34.txt
~~~

The two larger runs can take hours. Use the range arguments for a partial comparison and the same optional Zig driver flags as before. This is a written search reduction and a computer-assisted order exclusion. It has no Lean verification.

Combining with [the four-deletion theorem](four_deletions.md), \(3M_3-4\ge104\). Thus the same degree class requiring at most four deletions for bipartiteness has a dyadic through **order 103**. For a cubic graph through 103 one may allow five edge deletions, by deleting a monochromatic edge of a maximum cut when necessary. This use of the size result does not assume that a graph attaining the unrestricted one-defect minimum is cubic.
