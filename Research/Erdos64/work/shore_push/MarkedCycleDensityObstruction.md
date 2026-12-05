# Calibrated sites of positive density with dilute long tours

This control concerns a proposed passage from site density in a graph to site density on a single simple cycle. It is a family of finite simple 3-connected cubic graphs. It contains many physical squares. It does not satisfy any hypothesis excluding dyadic cycles.

## Construction

Use cubic vertex splicing throughout. Remove a vertex from each of two disjoint cubic graphs and pair their three now-exposed neighbors by a bijection of unit edges. The result is simple. For 3-connected input graphs the splice is 3-connected. After one deletion in each side both sides remain connected and at least one joined pair survives. After two deletions in the same side, each remaining component on that side has a surviving neighbor of its removed splice site, since restoring that site reconnects the side. The opposite side is connected. The cases of fewer deletions follow as well.

Let the leaf graph $G_0$ be the cube on binary triples, with retained root 000 and marked vertex 001. At height $h\ge1$, start a fresh Petersen graph with distinguished root $r$. Replace each of its nine nonroot sites by the following chain of splices. Insert $L_h=\lceil9^h/h^2\rceil$ fresh cubes, using opposite poles at each cube for the two successive splices. Finish by splicing in the root of a copy of $G_{h-1}$. The root of the new Petersen graph survives as the root of $G_h$. The nine child copies carry all marks. The choice of seam bijections is arbitrary.

Writing $n_h=|V(G_h)|$, each cube between successive splices contributes six sites. Thus

\[
n_0=8,\qquad n_h=1+9(n_{h-1}-1+6L_h),\qquad M_h=9^h.
\]

In particular $(n_h-1)/M_h=7+6\sum_{i=1}^h9^{1-i}L_i$ is uniformly bounded, since $9^{1-i}L_i\le9/i^2+9^{1-i}$.

For a physical version with private calibrated cells, splice a copy of $K_4$ at every marked vertex. The cell left in its place is a triangle. For each pair of distinct outside neighbors, the private lengths through the triangle are exactly 3 and 4, including the two exterior unit edges. This adds $2M_h$ vertices and leaves positive cell density. Every leaf cube retains the physical square 010, 011, 111, 110, disjoint from both its removed root and its marked site. These give $9^h$ vertex-disjoint dyadics. The cells can alternatively be contracted to the original rooted cubic model.

## Passage count and physical cost

A simple cycle crossing a three-edge cut crosses exactly twice and uses a single simple passage on either side. Suppose a cycle crosses the cut of a child and visits at least one of its marks. Contract every visited one of that child's nine descendant branches to its corresponding Petersen site, and close the unique passage at the child's removed root. The result is a simple cycle of the Petersen graph through its root. The crucial point is that each branch has only three boundary edges and so can appear only once. The Petersen graph has circumference nine. Thus at most eight descendant branches are visited in a through passage. For an unrooted cycle at the first branching node, nine descendant branches are possible. Both local numbers are attained as Petersen cycles.

For a cycle meeting at least two marked cells, take the lowest common ancestor of its visited leaves, of height $h\ge1$. It has at least two visited children, so the passage inside every visited child is rooted. Therefore

\[
m(C)\le9\,8^{h-1}.
\]

The cycle connects the marked end of one of these children to its external side at this ancestor. It must traverse $L_h$ successive cube interfaces with physically distinct connecting edges. In particular $|C|\ge L_h$, also after triangle substitution. Consequently

\[
\frac{m(C)}{|C|}\le \frac98\,h^2(8/9)^h.
\]

If the number of visited cells tends to infinity then their lowest-common-ancestor heights tend to infinity. The visited fraction on such tours tends to zero. The result applies to tours rooted outside their lowest common ancestor as well as to cycles wholly inside it. Any cycle wholly inside a single inserted triangle accounts for just one cell.

The construction permits a power lower bound on the absolute marked count of a tour. It rules out deriving a uniformly positive *fraction of its physical length* from bounded degree, connectivity, positive graph-wide mark density and universal calibration alone.

## Fixed-atom verification

Run `python work/shore_push/check_marked_density_atoms.py` from the research directory. It checks cubicity and vertex 3-connectivity of the Petersen and cube atoms and enumerates all their simple cycles. The Petersen counts by length are 12 at length 5, 10 at 6, 15 at 8 and 20 at 9. Rooted and unrooted maximum child counts are respectively 8 and 9. The upper bound for the recursive family is a written argument. No Lean replay is claimed.
