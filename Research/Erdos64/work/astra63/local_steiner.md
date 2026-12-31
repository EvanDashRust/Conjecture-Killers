# A local order cutoff in the common connecting forest

31 December 2026 UTC. In [signed Steiner](signed_steiner.md) the central intervals of an optimal connecting forest have isolated neighborhoods. A nearest-site assignment can control the **order** of every such neighborhood before the intervals are chosen. There is no growth restriction on the original graph.

## 1. Estimate

Let G be any finite nonempty simple dyadic-free graph, with n vertices and z below degree three. Let N have the one-defect meaning, with \(1/N=0\) when infinite. Take h two-ended regions and their actual exterior bypasses as in [the forest theorem](signed_steiner.md#1-result). With \(E_i\) their individual best signed interval excesses and \(b=h+n/N\),
\[
                \boxed{\displaystyle
                   \sum_i (E_i)_+
                        \ll z+\sqrt{nb\log(2+n/b)} .}             \tag{1}
\]
Use zero for the square root at zero. The same right side bounds \((c d-E)_+\) at any terminal pair of distance d in G, with \(h=1\), without any bypass and for some fixed \(c>0\). Here \(E\) uses all actual simple terminal path lengths. The stronger signed distance conclusion with the local width from [the proof through twice N](true_nested.md#1-a-local-distance-charge-beyond-the-comparison) is still available at small orders.

## 2. Assigning loads before taking neighborhoods

Keep just the positive regions and take h to be their number, which can only decrease the bound in (1). The zero case is immediate and otherwise \(1\le h\le n\). Take the same complementary graph F, minimum-edge connecting forest T and original segment nodes as in the forest theorem. For the distance version instead take F equal to G, with the two requested sites as the only terminals. Then T is just an actual shortest path.

Assign every site of every component of F meeting T to a nearest vertex of T, with arbitrary ties. This puts unit mass at each forest vertex for itself plus any other mass assigned there. On every original segment scan its **interior** in order with a running mass, initially zero. When adding a vertex would reach or exceed N, make that vertex another segment node and reset the running mass to zero. Skip this operation for infinite N. The total number of inserted nodes is at most \(n/N\) by disjoint mass charges, even if a single vertex alone has very large mass. The interior of each new segment has assigned mass strictly below N. In all there are \(O(b)\) segments, and every interior site in a segment is still a degree-two nonterminal in T.

Put \(r=10+\lceil\sqrt{n/b}\rceil\). On every segment of length \(l>8r\) repeat [the isolation argument](signed_steiner.md#2-isolation-inside-the-connecting-forest). In detail take source coordinates \([3r,l-3r]\), an off-tree layer of minimum size at some positive depth up to \(\lfloor r/2\rfloor-1\), and induce K on the off-tree sites through this layer and the segment interval \([2r,l-2r]\). Off-tree paths must be off T after the initial site.

Every vertex in this K is assigned to the **interior of this new segment**. For a vertex off the forest join its path back to a source to a shortest route to its assigned site. Erase loops. If the ends differ we have an open return missing T internally of length at most r. Its ends must have coordinate displacement at most r in this segment. Indeed a return leaving the segment would allow deletion of at least \(3r\) old edges of T by [the replacement argument](signed_steiner.md#2-isolation-inside-the-connecting-forest). If the ends coincide the assertion already holds. Hence
\[
                        |K|<N
\]
and these graphs are disjoint. There was no upper bound placed on the mass assigned to a segment node.

## 3. Charge

The previous proof bounds the sum of the low counts in K by \(O(z+h+br+n/r)\). Use \(O(b)\) for the number of segments, and the same replacement observation to see the distance in K is \(l-4r\). Each K qualifies for the [local signed distance calculation](signed_escape_without_width.md) at its actual order, so taking the unchanged end intervals and the offered central menu gives
\[
       \sum_f (c l_f-E_f)_+
          \ll z+h+br+n/r+\sqrt{nb\log(2+n/b)}
          \ll z+\sqrt{nb\log(2+n/b)} .
\]
Here f ranges over all new segments and \(E_f\) is the best signed excess of its chosen menu. Short segments use just the old price. As in [§3 of the original proof](signed_steiner.md#3-independent-menus-on-the-forest-edges), the square root follows by Cauchy–Schwarz and concavity for the disjoint central tests. In the distance version all the segment intervals add on a single genuine terminal path with independent choices, proving the claim.

In the region version restore the abstract edges on the newly subdivided forest. Each nonbridge segment and each retained region occurs with probability one half in a uniform even edge set. As in [the parity argument](signed_steiner.md#4-the-parity-average), the sum of the chosen excesses on **each** simple circuit is negative by physical simplicity and dyadic avoidance. The additional nodes were just subdivisions on the connecting forest, and the new central replacements still avoid every other edge interior and node. This gives (1).

[Finite controls](check_local_steiner.py) and [receipt](check_local_steiner.txt) test cuts at heavy individual vertices and attachment of off-tree sites with ties in the nearest-site assignment.
