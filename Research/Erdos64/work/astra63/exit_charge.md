# A strict estimate at each individual exit

Under the hypotheses and notation of the [end argument](end_charge.md)
each exit \(x\), with the other denoted by \(w\), satisfies
\[
                  U_x+F_x\ge 2(f_x+f_w)+1.
\]
In particular the end charge there is at least six. This argument
also gives a shorter independent route through the small-spread
cases.

Write \(a,b\) for the neighbors of \(s\). The graph \(D=E-w\)
is 2-connected since it is a subdivision of the 3-connected cell
cap minus \(w\). Its internal bivalent sites all see \(w\).
It is not a triangle since \(sx\) is absent. Hence
\(F_x\ge f_x+2\) by the [punctured graph lemma](apex_width_one.md).
The [three-path lemma](chart_ports.md) gives an individual chart
traversal
\[
             s,a\ \stackrel{P}{\longrightarrow}\ w
             \ \stackrel{Q}{\longrightarrow}\ b
             \ \stackrel{R}{\longrightarrow}\ x ,
\]
interchanging \(a,b\) if necessary. Its three constituent channels
have no internal ports and are simultaneously internally disjoint.
Thus \(U_x\ge f_x+2f_w-2\).

Suppose both lower bounds are equalities. Every such traversal
must use shortest channels, in particular
\[
 |P|=|Q|=f_w-1,\quad |R|=f_x-1,\quad F_x=f_x+2 .
\]
Neither \(a\) nor \(b\) sees \(w\). If either did, \(f_w=2\)
and both would, making a square at \(s,w\).

## Where the ends of the chart can lie

No simple \(s,x\) path in \(D\) contains both \(a,b\). Indeed,
the segment between them would have length at least three
since \(ab\) is absent and a common neighbor outside \(s\)
gives a square. Following it from the first to the second adds
at least three to a path starting directly through the second.

The connected graph \(D-s\) is a chain of blocks from \(a\)
to \(b\). Deleting any vertex leaves every component meeting
a surviving member of \(\{a,b\}\), by 2-connectivity in \(D\).
Both end blocks are nonbridges because \(a,b\) have degree at
least two here. There cannot be just one block, since a simple
path from \(a\) to \(x\) through \(b\) in it would contradict
the previous paragraph. In a 2-connected block such a path exists
by a two-fan from \(b\) to \(a,x\).

Let \(K\) be the first block at \(a\), \(r\) its junction
with the rest, and \(z\) the analogous last junction at \(b\).
The first block cannot contain \(x\) except possibly at \(r\).
Otherwise one could go from \(b\) to \(r\), then through \(a\)
to \(x\) in that block. The last block has the analogous property.
In particular \(R\) uses \(z\), and all of \(Q\) except \(w\)
is confined to the last block minus \(z\), by disjointness.

## A rigid terminal branch

Let \(T\) consist of \(K-r\) and \(w\) with the actual links to
\(w\). At least one link exists, since otherwise deleting \(s,r\)
from the 3-connected completion \(E+sx+sw+xw\) strands \(K-r\).
Every \(a,w\) path here can replace \(P\) without meeting the
rest of the chart. Indeed \(R\) cannot enter \(K-r\), and
\(Q-w\) lies in the last block off its junction. Hence all
these paths have the same length \(f_w-1\).

The graph \(T\) is connected by 2-connectivity of \(K\).
Its only contacts with the rest of \(E-x\) are at \(a,w\)
and possibly through the deleted site \(r\). More precisely,
in \(E+sx+sw+xw\) every neighbor of a vertex of \(T-\{a,w\}\)
outside \(T\) is \(r\). Thus deleting any one site in \(T\)
leaves every component touching a surviving end, by also
deleting \(r\) in that completion. So \(T\) is a chain of
blocks from \(a\) to \(w\), and all internal bivalents see
\(r\). A nonbridge block is ruled out by the rigid case of
the [punctured graph lemma](apex_width_one.md) with apex \(r\).
For that application use only the actual links to \(r\) at
internal bivalents. Hence \(T\) is just a path.

The site \(a\) has a single neighbor in \(T\), so it must also
see \(r\) by its degree. Three consecutive neighbors of \(r\)
on this path would make a square. Since all internal sites
are bivalent and \(aw\) is absent, the path is \(a,u,w\).
Thus \(K\) is the triangle \(a,u,r\) and \(f_w=3\).

If \(r=x\), then \(f_x=2\), so the chart requires \(bx\),
making a square. Otherwise \(x\) is on the \(b\)-side of \(r\)
and \(z\ne r\). Keep the portion of \(R\) from \(b\) to \(z\)
and complete it from \(z\) to \(x\) avoiding \(r\) outside
the last block's interior, possibly by the trivial path.
This is possible since \(x\) lies outside the last block minus
\(z\) and \(b,x\) are connected in \((D-s)-r\). The new
\(b,x\) route still misses \(Q-b\) and has length at least
\(f_x-1\). We can now replace \(P\) by \(a,r,u,w\),
exceeding \(U_x\). This finishes the proof.
