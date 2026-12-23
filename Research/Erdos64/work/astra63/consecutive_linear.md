# Every pair has a consecutive run at small relative degree loss

All graphs are finite, simple, undirected and dyadic-free. Use
[the minimum N](terminal_comparison.md), allowing infinity.
This result uses the ordinary case of [consecutive lengths](consecutive.md)
and the last section of [parallel passage](parallel_passage.md).
It uses the same earlier physical and computer-assisted inputs.

**Theorem.** Fix any positive integer r. There is an absolute
constant \(C_r\), depending only on r, with this property.
In G of order at most N let z be the total number of vertices
of degree below three. For any two distinct connected vertices
s,t let n be the order of the **union of all simple s,t paths**.
Either
\[
                         n\le C_r(1+z)
\]
or the lengths of these paths contain r consecutive integers
with a common first and a common last edge. The common
incidences are chosen, not specified. No upper degree bound
is imposed. No conclusion about where the run occurs is
intended.

Thus, in growing 2-connected graphs with \(z=o(|G|)\) under
the order test, **every prescribed pair** has arbitrarily
long consecutive runs. They can be different runs for
different pairs. This also holds after a sublinear number
of edge deletions if the resulting path unions still
dominate the resulting number of low sites.

## Proof for 2-connected graphs

In a contrary sequence \(n\to\infty,\ z=o(n)\). All vertices
are in the path union by 2-connectivity. Mark all low sites
and both terminals. If any connected interior U off the
marks, with exactly two outside neighbors, has sufficiently
large order, we are done. Indeed keep U and its incident
edges including both outside neighbors as poles. Adding
the pole edge gives a 2-connected graph. After deleting
one site, every component still reaches a surviving pole
by ambient 2-connectivity, and two surviving poles are
joined. All internal sites retain full degree at least
three. This is an ordinary link of order below N along
the sequence, since unbounded order at most N implies
\(N=\infty\).

Remove a pole if it is a leaf, taking its neighbor as
the new terminal. Do the same at the other end. The new
ends are distinct with degree at least two, since two
consecutive bridges at an interior site are impossible.
Apply the ordinary fixed-incidence theorem, restoring the
possible leads. Some s,t path visits U by 2-connectivity.
Both endpoints are outside U, so this path traverses the
link between the distinct poles in just one passage.
Its exterior can be fixed, and the whole run lifts with
end incidences fixed.

Thus we may assume a uniform order bound on every such U.
In particular their internal path lengths are bounded.
Use [the last application](parallel_passage.md#from-a-central-block-to-arbitrary-terminals-in-a-larger-graph)
directly with no added edges. This proves the 2-connected
case. There is no circular use of this extension. In the
ordinary proof the application of the same passage lemma
was to a rigid skeleton with already bounded substitutions.

## General graphs

Restrict to the component with s,t. The path union is
precisely the chain of blocks between the two roots,
including possible bridges. For an articulation on two
successive blocks use it as the exit of the first and
entrance of the second. There are no excursions outside
the chain on a simple path. Within each nonbridge block
any site can be included by 2-connectivity and all
choices between its ports are independent of other blocks.

Charge low sites off the ports of nonbridge blocks,
using the degrees within each block. Charge also
junctions of two consecutive bridges. Each charged site
is either originally low or attaches a component outside
the path union containing an original low site. If a
component at this junction lacked such a site, keep
that component with the junction, removing the latter
if a leaf. All other degrees before pruning are at
least three. This is a forbidden one-defect comparison,
since its order omits a path site other than the
junction. Charges at different sites use distinct
original low sites. Their total is at most z.

In a failure there are fewer than \(r+2\) uncharged
nonbridge blocks. Otherwise freeze the first and last
blocks of the chain, and use independent unit changes
from at least \(r-1\) ordinary nonbridge blocks strictly
inside. Here each of these inner blocks is a proper
subgraph of smaller order. Thus there are \(O(r+z)\)
nonbridge blocks and at most that many plus \(1+z\)
bridges. In a nonbridge block with j charges there are
at most \(j+2\) low sites including its ports. The
2-connected result bounds its order by \(O_r(1+j)\)
since its fixed-end run would lift. Adding these bounds
proves the theorem.

## An edge and a sparse set of deletions

For example, let H be 2-connected, of order at most N,
dyadic-free, with z low vertices. Pick any edge \(e=st\)
and discard any other a edges. Let n count vertices in
the union of the surviving simple cycles through e. When
\(n>C'_r(1+z+a)\), r consecutive lengths occur on those
cycles with the two edges next to e fixed. Apply the
theorem after deleting e too, paying at most \(2a+2\)
extra low vertices. With no further deletions n is
the full order by 2-connectivity. This generalizes the
[least-order corollary](consecutive.md#cycles-through-every-edge).
It gives no way to prescribe the location of an interval
or the exponent of a power of two.
