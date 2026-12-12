# A shared first exit with at least three source marks

Use the [core reduction](core_detour.md) in its 2-connected
branch, with order and then edge minimality, and disjoint mark
sets. Suppose the left marks are \(L=\{a\}\cup I\) with
\(|I|\ge2\), and an exit pair is \(X=\{a,w\}\), with
\(w\notin L\). Here are the local hypotheses on its physical
left region \(E\), before adjoining the source arms.

* Take \(I\subseteq V(E)\). Use no edge \(aw\). The completion \(E+aw\) is
  2-connected. All edges at sites off \(X\) in the region
  are retained from the core, and none of these sites is
  marked on the right.
* There is an exterior core edge at \(a\), possibly \(aw\).
* No one vertex other than \(w\) meets all paths from
  \(I\) to \(w\) in \(E-a\), with the vertex allowed
  to be in \(I\). This follows if the only separators of
  size at most two for \(L,X\) are the whole sides.

These hypotheses allow ordinary separating pairs, pendant
branches after deleting one exit, and multiple components
after deleting both. The completion assumption implies that
\(E\) is connected since its added edge lies on a cycle.

Adjoin the private left arms. At each exit use the shortest
and longest simple paths from the source avoiding the other
exit, \(f_j,F_j\), and the longest allowing it, \(U_j\).
Put \(Z=f_a+f_w\).

**Theorem.** The outgoing estimate in
[full transport](full_transport.md) is strict. We have
\[
  O=\min\bigl(\max U+\min F,\ U_a+U_w-1\bigr)-2Z\ge1.
\]
In fact \(U_w+F_a\ge2Z+1\) and \(U_w+F_w\ge2Z+1\).

## Degrees and a branch estimate

Each left mark has degree exactly two in the core.
The lower bound follows from core 2-connectivity. If its
degree were higher, delete its arm, keeping both ends. At
least two other marks remain incident to the source by their
arms. The graph stays connected, satisfies the degree
conditions, and stays narrow since the shortest length cannot
decrease and the longest cannot increase. Deleting at least
one vertex, or even just a bare arm edge, violates minimality.
In particular \(a\) has just one neighbor \(c\) in \(E\),
using the exterior edge and connectivity.

Let \(D=E-w\), connected by the completion assumption.
Root its block tree at \(a\), treating bridges as blocks.
Each mark of \(I\) belongs to a unique block as a site
other than the junction back towards the root. Use any
outermost block \(B\) with such a mark, meaning none of its
strictly descending blocks has a mark other than its own
junction. Let \(u\) be its junction and \(i\) any of its
marks off \(u\). Since \(|I|\ge2\), the initial bridge
\(ac\) cannot be outermost. Hence \(u\ne a\).

The component of \(D-u\) containing \(B-u\) sees \(w\),
since otherwise deleting \(u\) disconnects the completion.
Thus there is a route to \(w\) from some \(v\in B-u\)
using either an edge or a hanging component at \(v\).
In the latter case use the entire component with its edges
to \(v,w\), excluding any direct edge \(vw\).
It attaches in \(D\) just at \(v\) by the block tree,
has no marks by the choice of \(B\), and all its sites
retain degree at least three.

For this approach let \(q,Q\) be its shortest and longest
length. Then \(Q\ge2q-1\). For an edge this is equality.
For a hanging component use the arm comparison of the
[core proof](core_detour.md#core-and-arms) on this smaller
graph. In detail, strip any leaf ends and transfer their
roles to their neighbors. Two leaf ends cannot have the
same neighbor, since that neighbor would have at least
one further neighbor and its deletion would strand the
remainder in \(E+aw\). The trimmed ends have degree at
least two. With \(k\le2\) edges stripped, order minimality
gives \(Q-k\ge2(q-k)+1\). The comparison graph is
connected, dyadic-free, and smaller even before trimming
since it omits the original terminals.

## The two paths through the block

Write \(r=\operatorname{dist}_B(i,v)\), possibly zero.
In \(B\) use separately a path from \(v\) through \(i\)
to \(u\) and one from \(i\) through \(v\) to \(u\).
For distinct \(i,v\) these follow by a two-fan at the
middle site in the nonbridge block. For \(i=v\) just
use a path to \(u\), also valid for a bridge. Extend each
from \(u\) back to \(a\) along the ancestor blocks, at a
cost of at least one. The two resulting paths each cost
at least \(r+2\). Prepend a longest approach to the first
to obtain a simple \(w,a\) path. The second avoids \(w\).
Also any shortest \(i,v\) path in \(B\) can use either
approach to reach \(w\) cleanly.

Write the minimum and maximum of arm \(j\) as
\(a_j,2a_j-1+\sigma_j\), with \(\sigma_j\ge0\).
Thus \(f_a\le a_a\), \(f_w\le a_i+q+r\), and the
physical concatenations give
\[
\begin{aligned}
 U_w &\ge 2f_a-1+\sigma_a+Q+r+2,\\
 F_a &\ge 2(f_w-q-r)-1+\sigma_i+r+2,\\
 F_w &\ge 2(f_w-q-r)-1+\sigma_i+Q+r .
\end{aligned}
\]
Consequently
\[
  U_w+F_a\ge2Z+1,\qquad U_w+F_w\ge2Z+2q-2 .
\]
In particular \(O\ge0\). Every estimate holds for **every**
outermost marked block and each choice of its mark off
the junction. The approach at \(v\) can be fixed once per
block.

## Why equality cannot survive

Suppose either \(U_w+F_w=2Z\) or
\(U_w+U_a=2Z+1\). In the second case \(U_a=F_a\)
by the first sum estimate. In either case equality must
hold throughout the lower bound on \(U_w\), and in
the corresponding bound from arm \(i\). Thus
\[
 Q=2q-1,\qquad
 U_w=2f_a+Q+r+1,\qquad
 a_i=f_w-q-r,\qquad \sigma_a=\sigma_i=0 .
\]
The first path through the block spends exactly one edge
from \(i\) to \(u\) and one from \(u\) to \(a\).
Hence \(u=c\) and every such \(i\) sees \(c\).

All marked blocks except possibly \(ac\) are therefore
outermost, since each marked block lies on the ancestor
chain of some outermost one. Also \(c\notin I\).
Indeed if marked it has core degree two, leaving just
one edge beyond \(ac\) in \(D\). The only possible
outermost marked block would then be this bridge, say
\(ci\). The only marks in \(I\) would be \(c,i\).
All their paths to \(w\) in \(E-a\) would meet \(i\),
contrary to the separator hypothesis.

If \(U_w+F_w=2Z\), all approaches used have \(q=1\),
so \(Q=1\) and \(r\) is fixed across all the blocks by
the displayed value of \(U_w\). Thus all marks in \(I\)
have the same minimum and zero surplus. Two of them are
linked by a physical two-edge path through \(c\),
contrary to impossibility 1 of the
[core proof](core_detour.md#two-arms-on-the-same-side).

If \(U_w+U_a=2Z+1\), the same argument with the approach
fixed within a block permits at most one mark per block
off \(c\). There must therefore be two such blocks.
From \(i\) in one, go to \(w\) using \(r+q\) edges.
Use the reversed \(v,i\) portion of the first path above.
It avoids \(c\) and has length exactly \(r\) by equality.
Then use the other block's approach and its route to \(c\)
and \(a\), costing at least three more. The two portions
meet only at \(w\) since the blocks belong to distinct
components of \(D-c\). Prepending the longest arm at
\(i\) beats the asserted equality for \(U_a=F_a\),
whose continuation from \(i\) costs just \(r+2\).
This proves strictness.

The assumption on the number of marks matters. With just
\(a,i\), bare arms and \(E\) the path \(a,i,w\),
one has \(Z=3\), \(F_a=F_w=2\), \(U_a=2\), \(U_w=3\)
and \(O=-2\). This is a local example only. It is the
elementary overlap with a terminal triangle.
