# One vanishing exit charge at a terminal triangle

Use the [one-overlap shape](triangle_exit.md). The prefix consists
of the triangle \(s,u,b\), the edge \(ua\), and a cell \(X\)
with distinct ports \(a,b,x,w\). The edges \(ab,xw\) are absent
from the cell and \(J=X+ab+xw\) is 3-connected. The physical
prefix has no square or octagon.

At exit \(j\) let \(f_j,F_j\) be the minimum and maximum simple
path lengths from \(s\) avoiding the other exit, and \(U_j\)
the maximum allowing it. Put \(Z=f_x+f_w\).

**Lemma.** If \(c_x=U_x+F_x-2Z=0\), then
\[
        f_w=3,\qquad aw\in E(X),\qquad
        F_x=Z-1,\qquad U_x=Z+1 .
\]
No assumption on the other charge or the ordering of the two
unrestricted maxima is needed. In particular, when
\(\Phi=\max U+\min F-2Z=0\), the lemma applies at any minimizer
\(x\) of \(F\). Indeed \(0\le c_x\le\Phi\) by the
[individual estimate](triangle_exit.md#one-overlap), so this
exit also maximizes \(U\).

## Constraints from either chart

Write \(v=F_x-f_x\). We have \(v\ge2\) by the
[punctured graph lemma](apex_width_one.md). The prefix minus
\(w\) is 2-connected, obtained from \(J-w\) by subdividing
\(ab\) at \(u\) and adding the ear \(u,s,b\). Its internal
bivalents see \(w\), and it is larger than a triangle.
Vanishing gives
\[
                      U_x=f_x+2f_w-v .
\]

The [chart lemma](chart_ports.md) gives a traversal ending at
\(x\). Each channel from \(a\) to \(j\) costs at least
\(f_j-2\) by prefixing \(s,u,a\), and each from \(b\) costs
at least \(f_j-1\) by prefixing \(s,b\). Prepend \(s,u,a\)
or \(s,u,b\) to the whole traversal, according to its start.
The resulting lower bounds on \(U_x\) are
\[
\begin{array}{c|c}
 a,w,b,x & f_x+2f_w-2\\
 b,w,a,x & f_x+2f_w-3 .
\end{array}
\]
Thus \(v\le3\). In particular \(f_w\ne2\). Otherwise \(bw\)
is present and \(aw\) absent, by the square through \(u\).
In **both** orders the channel between \(a,w\) would cost at
least two instead of the bound \(f_w-2=0\). Even the weaker
row then gives \(U_x\ge f_x+2f_w-1\), contrary to \(v\ge2\).
Hence \(f_w\ge3\) and \(bw\) is absent.

## Separating the two entries

Let \(G=X-w\). It is a chain of blocks from \(a\) to \(b\)
since \(G+ab=J-w\) is 2-connected. Indeed \(G\) is connected,
and after one deletion each component still meets a surviving
entry. Count bridges as blocks. Every \(a,b\) path in \(G\)
costs at least three since \(ab\) is absent and a common neighbor
would give a square through \(u\).

No \(a,x\) path in \(G\) visits \(b\). Prepending \(s,u,a\)
would give a clean path of length at least
\(2+3+(f_x-1)=f_x+4>F_x\). The end block \(K_b\) at \(b\)
is a nonbridge since \(bw\) is absent and \(b\) has degree at
least two in \(X\). It cannot be the only block, since a two-fan
from \(b\) to \(a,x\) would give the forbidden path. Write
\(r_b\) for its junction with the rest. Likewise \(x\) cannot
lie in \(K_b-r_b\), by a two-fan from \(b\) to \(r_b,x\).

Nor can a \(b,x\) path in \(G\) visit \(a\). With prefix
\(s,u,b\) and suffix from \(a\) costing at least \(f_x-2\),
the \(b,a\) portion would have to cost exactly three. It
traverses \(K_b\) to \(r_b\) and never reenters it. Every
choice of that first portion would still give a simple path
through \(a\). But its length can vary by the punctured graph
lemma with apex \(w\), since all bivalents internal to \(K_b\)
see \(w\). This is impossible.

For the end block \(K_a\) at \(a\) with junction \(r_a\),
it follows that \(x\) lies outside \(K_a-r_a\) as well.
For a nonbridge use the two-fan argument in reverse, and
for a bridge \(K_a-r_a\) consists just of \(a\).

## Constructing the stronger chart

For either nonbridge end block \(K_i\), some site
\(h_i\in K_i-\{i,r_i\}\) sees \(w\) in \(X\). Otherwise
deleting \(i,r_i\) in \(J\) would isolate its nonempty interior.
In \(K_b\) take a two-fan from \(b\) to \(h_b,r_b\).
Extend the first arm by \(h_bw\) and the second from \(r_b\)
to \(x\) along the middle of the chain. The continuation may
be trivial and avoids both end blocks off their junctions.

For the \(a,w\) channel use \(aw\) if available. Otherwise
\(K_a\) is a nonbridge by degree at \(a\). Use a path from
\(a\) to \(h_a\) in \(K_a-r_a\), followed by \(h_aw\).
This channel misses both fan arms and their extensions except
at \(w\), even if \(r_a=r_b\). Thus the first row of the
table always applies. It forces \(v=2\) and all three channels
to attain their lower bounds
\[
                      f_w-2,\quad f_w-1,\quad f_x-1 .
\]

Suppose \(f_w\ge4\). Then \(aw\) is absent. Every path from
\(a\) to \(w\) in \(K_a-r_a\) with the links to \(w\) can
replace the first channel, so each has length \(f_w-2\).
By the [rigid branch argument](triangle_exit.md#a-tight-chart-starting-in-a-nonbridge)
this length is two. Indeed these sites with \(w\) form a block
chain between \(a,w\), since a component stranded away from
both ends after one deletion would also be stranded in \(J\)
after additionally deleting \(r_a\). Internal bivalents see
\(r_a\), so rigidity excludes any nonbridge block. The resulting
path has \(a\) adjacent to \(r_a\) by degree in \(X\), and all
its internal sites see \(r_a\) too. Three consecutive such
neighbors would make a square.

Thus \(f_w=4\) in this case. The two channels from \(a\) via
\(w\) to \(b\) have total length five and close with
\(b,s,u,a\) to an octagon. This rules out the case. Hence
\(f_w=3\), the first channel is the edge \(aw\), and \(v=2\)
gives the two asserted maxima.
