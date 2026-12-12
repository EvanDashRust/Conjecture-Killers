# When the terminal triangle charges vanish

Keep the [one-overlap notation](triangle_exit.md), with triangle
\(s,u,b\), edge \(ua\) and the first disjoint cell \(X\) from
\(a,b\) to \(x,w\). In particular \(ab,xw\) are omitted from
\(X\), and \(J=X+ab+xw\) is 3-connected. All comparisons exclude
squares and octagons in the physical prefix.

**Lemma.** If both exit charges are zero, then \(f_x=f_w=3\)
and \(X\) has a simple four-edge path between \(x,w\).
This last property prevents two zero prefixes from closing on
the same pair.

## The tighter of the two charts

Among complementary charts name the exits so that the long
traversals have the orders
\[
                       a,w,b,x\quad\text{and}\quad b,x,a,w .
\]
Prepend \(s,u,a\) and \(s,u,b\) respectively. Writing
\(v_j=F_j-f_j\), the [punctured graph lemma](apex_width_one.md)
gives \(v_j\ge2\), as in the one-overlap proof. The first
traversal gives \(U_x\ge f_x+2f_w-2\), the second gives
\(U_w\ge f_w+2f_x-3\). Equality of the charges to zero forces
\(v_x=2\), \(v_w\le3\) and the three channels of the first
traversal to have lengths
\[
                      f_w-2,\quad f_w-1,\quad f_x-1 .
\]

In \(X-w\) no route to \(x\) from an entry can visit the other
entry. Indeed the part between the two entries would cost at
least three by square exclusion through \(u\). The remaining
part has length at least \(f_x-2\) and either entry can be
reached by a prefix of length two avoiding the other. This
would exceed \(F_x\).

If \(f_w\ge4\), then \(aw\) is absent. The end block of
\(X-w\) at \(a\) is a nonbridge by degree in \(X\). Apply
the [tight-chart argument](triangle_exit.md#a-tight-chart-starting-in-a-nonbridge)
to get \(f_w-2=2\). But then the first two channels give an
\(a,b\) path of length five, closing an octagon via \(a,u,s,b\).
Thus \(f_w=3\), so \(aw\) is present. If \(f_x=2\), the edge
\(bx\) is present and \(ax\) absent by square exclusion through
\(u\). A proper \(a,x\) path exists by 3-connectivity of \(J\).
It has length at least two and can be prefixed by \(s,b,u,a\),
exceeding \(F_x=4\). Hence \(f_x\ge3\).

## Bounding the other exit

Suppose \(f_x\ge4\). Work in \(G=X-x\), a block chain from
\(a\) to \(b\). Both end blocks are nonbridges since neither
entry is adjacent to \(x\). There is no route from \(a\) to
\(w\) via \(b\): it would have length at least \(3+2\), and
prefixing \(s,u,a\) would exceed \(F_w\le6\). Consequently
\(G\) is not a single block, and \(w\) lies outside the end
block of \(b\) except possibly at its junction, by a two-fan
in that block. In fact no \(b,w\) route goes via \(a\).
Otherwise its portion to \(a\) has length exactly three,
by prefixing \(s,u,b\) and using the same bound. The route
cannot have \(w\) as the first junction, since then it would
reach \(w\) before \(a\). Thus it traverses the first block from
\(b\) to its junction before
continuing completely outside it. By the punctured graph lemma
with apex \(x\) this portion has alternative lengths. Every
choice still reaches \(a\) before \(w\) and must give the
same length three to \(a\), impossible. In particular the
two end blocks are distinct and \(w\) is not internal to either.
For this last assertion use the reversed two-fan test.

In either end block with entry \(i\) and junction \(r\), one
can go from \(i\) through the block minus \(r\) to \(x\).
Indeed deleting \(i,r\) in \(J\) forces a link from the
block interior to \(x\). Denote the maximum such length by
\(m_i\). Thus \(m_b\ge f_x-1\) and \(m_a\ge f_x-2\).
If either lower bound is an equality, all such routes have the
same length and the [rigid branch argument](exit_charge.md#a-rigid-terminal-branch)
makes the block a triangle \(i,h,r\) with \(hx\) an edge and
\(m_i=2\). Explicitly, after adjoining \(x\) and its links to
the block minus \(r\), deleting a site cannot strand a component
missing both \(i,x\), by also deleting \(r\) in \(J\). All
internal bivalents see \(r\), so rigidity forces a single
path and the degree at \(i\) forces \(ir\), giving the triangle.

Hence \(m_b\ge f_x\). The two routes of lengths \(m_b,m_a\)
avoid their junctions and meet only at \(x\). Between
\(s,u,b\) and \(aw\) they give
\(U_w\ge2+f_x+(f_x-2)+1=2f_x+1\), forcing \(F_w=5\)
by the zero charge at \(w\).

Since \(aw\) is present and \(w\) is not internal to the
first block at \(a\), it must be its junction. The chain
from \(b\) to \(w\) has a length-two route by the first chart
and no shorter one, and maximum at most three by prefixing
\(s,u,b\). The first block at \(b\) is a nonbridge. Thus it
has spread one and is a triangle by the punctured graph lemma
with apex \(x\). Its third vertex sees \(x\) by degree, giving
\(f_x\le3\), impossible.

This proves \(f_x=3\). The two channels \(w,b,x\) of the
first chart now give the claimed four-edge route.

## Terminal strings on both ends

Let \(H\) be square- and octagon-free with \(s,t\) bivalent,
\(d\ge3\) and \(H+st\) 3-connected. Suppose a maximal chain
consists of an initial string of elementary overlaps, a string
of consecutive disjoint regions and a final string of elementary
overlaps. Any string can be empty. Then \(b>2d\).

If there are at least two disjoint regions, take the exit
comparisons after the first and in reverse after the last.
The two charges are individually nonnegative at each end, by
[ordinary exits](exit_charge.md) or [triangle exits](triangle_exit.md).
The sum is \(W-4Z\) in the [budget notation](separator_budget.md).
Each intervening disjoint step raises that sum by at least two.
Joining at a common interface gives
\[
              4(b-2d)\ge (W_L-4Z_L)+(W_R-4Z_R).
\]
Thus narrowness requires exactly two disjoint regions and
zero at each exit at both ends. This can occur only after one
elementary overlap on each side. By the lemma each end supplies
a length-four path between the two members of the common pair.
Their interiors are disjoint, giving a forbidden octagon.

For one disjoint region, if there is no overlap use the
[one-region proof](end_charge.md#one-region). Otherwise the initial
and final strings have lengths zero, one or two. The two lengths
of shortest approaches from a terminal avoiding the other entry,
and the two longest such lengths, are respectively
\[
                 (1,1),(1,1)\ ;\quad
                 (1,2),(2,2)\ ;\quad
                 (2,2),(3,3)
\]
up to ordering, by the [terminal description](triangle_exit.md).
Twice the short sum minus the long sum is two at each end.
Thus \(2(b-2d)\ge G-2A-4\), using shortest matched routes
and longest unrestricted matched routes in separate comparisons
with these approaches. A two-step terminal string supplies
exterior lengths three and four for the region. Otherwise there
are exterior lengths two at each side and also three on at least
one side. Either forces \(G-2A\ge5\) by the
[local ladder estimates](overlap_ports.md).

If all regions are elementary overlaps, the two-rail description
in the same reference gives \(d\le4\), since at most five steps
occur. In fact the first rung through the initial neighbors of
\(s\) precludes a second rung by the terminal triangle argument.
Each rail advances at most once, so \(d\le3\). For \(d=3\)
the final pair also needs an edge by degree, giving a second rung.
