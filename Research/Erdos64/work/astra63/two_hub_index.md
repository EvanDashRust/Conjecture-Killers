# What can survive deletion of two fixed hubs?

31 December 2026 UTC. All graphs in this note are finite and
simple. Assume 3-connectivity and the absence of simple cycles
of lengths \(4,8,16,\ldots\). There is no assumed comparison
minimum.

## Statement for use with an arbitrary pair

Delete any two vertices \(x,y\), obtaining a connected graph F.
Fix \(B\ge31\). Charge the cycle rank of each nonbridge block
of F **except** the following.

* An end block of order at most B, with only one joint to other
  parts of F.
* An odd polygon of length at most 31.
* A block of order at most B in which the differences of the
  simple internal path lengths between each fixed pair have gcd
  one or two. In particular a square-free block with at most
  two bivalents in the block passes this test.

Write \(\rho\) for the charge. The theorem is
\[
                       |F|\le C_B(1+\rho+s_K),
\]
with K depending only on B. Here \(s_K\) counts a maximum
disjoint family of connected open sets W of at most K sites
with only one neighbor \(v\) in F, another F site beyond v,
and the following finite test. Take three copies of W together
with just its incident edges, identifying the three corresponding
sites \(x,y,v\) across the copies. Require this **new graph**
to be dyadic-free. Each such graph is simple and 3-connected.
Alternatively, merging the three poles in just one copy gives
a graph of minimum degree at least three, without a claim of
3-connectivity in general.

The tree case, construction and class-preserving restriction
are in [two_hub_trees.md](two_hub_trees.md). The
[odd-block proof](two_hub_odd_blocks.md) supplies bounded access
to a mark in a downward side, even on a highly unbalanced
branch, and bounds use of the odd polygons by a
[finite arithmetic test](two_hub_odd_residues.py). The
[general-block proof](two_hub_unit_blocks.md) extends the
argument by a two-fan correction at a branching decision.
At a least 3-connected obstruction above \(3K+3\) no success
is possible. With subcubic F one can require W to meet v by
a single edge. This preserves the subcubic residual bound,
and even cubicity off the hubs when originally present.

Under a fixed maximum degree in F the [many-hub result](many_hubs.md)
bounds the end-block orders. Thus if F has no substantial
charged rank, the repeated-pair exception forces linearly many
bounded symmetric reductions. This applies even when deleting a
further vertex leaves many components. The result does not
exclude a growing sequence containing these bounded reductions.
In fact §7 of the tree paper describes arbitrary-degree
amplification on three poles.

## Other comparison classes

For any nonempty label set a bounded-block deletion admits a
different estimate. If every nonbridge block of the deletion has
order at most B, the original order is at most
\(C'_B(|Y|+s)\), with s the maximum number of disjoint physical
footprints supplying the specific one-defect reductions in
[bounded_blocks_after_hubs.md](bounded_blocks_after_hubs.md).
Its footprint bound \(20(B+1)^2\) is independent of the strip
cutoff. This version uses the cited finite parallel-part and
residue arguments. The [degree-free tree version](folded_tree_loss.md)
uses full-degree identifications instead, and charges only a
feedback set off the bounded decorations in addition to the
labels and those successes. These forms do not preserve
3-connectivity of the smaller graph in general.

[Local checks](check_two_hub_returns.py) and the
[residue calculation](two_hub_odd_residues.py) have separate
[receipts](check_two_hub_returns.txt) and
[residue counts](two_hub_odd_residues.txt). The arguments are
written results with finite checks, not formally verified. The
[shore and polygon audit](shore_polygon_audit.md) concerns the
different, individual-return assertion at a specified cell.
Neither a return at one cell nor a repeated label pair alone
guarantees a linear packing of disjoint physical supports.
