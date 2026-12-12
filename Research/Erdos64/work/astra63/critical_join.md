# The two positive intervals have the same middle pair

Use the [two disjoint steps](two_disjoint.md) in the
disjoint-mark case of the smallest critical graph. Its
terminal lengths have minimum \(D\) and maximum \(2D+1\).
Keep each prefix up to and including its disjoint step,
excluding resources of the resulting pair. Use \(i,j\)
for the two sites, carrying the names along private rails.
Write \(f_i,F_i,U_i\) for the left prefix lengths and
\(g_i,G_i,V_i\) for the reflected ones.

**Claim.** There is no movement at all between the disjoint
steps. At each site \(i\) of the common pair
\[
                 (F_i-f_i)+(G_i-g_i)\le8 .                 \tag{1}
\]
An extra resource at the common pair need not be used.

## The two charts

By [the local calculation and replay](disjoint_positive.md),
on each side the exit \(x\) minimizing the clean maximum
has opposite exit \(w\) of clean minimum at least seven.
The two minima differ by at most three. In particular
\[
    \min_i f_i,\min_i g_i\ge4,\qquad
    Z_L=f_1+f_2\ge11,\quad Z_R=g_1+g_2\ge11 .
\]
For each ordering \(i,j\) of its exits, a complementary
chart has traversal \(i,a,j,b\) with the two inputs
in some order \(a,b\). Write their incoming clean minima
as \(l_a,l_b\), both at most two. The clean incoming
maximum at \(b\) equals \(l_a+l_b-1\). Each chart channel
costs at least the corresponding output minimum minus the
incoming minimum at its other end. Therefore
\[
 \begin{aligned}
 U_i&\ge(f_i-l_a)+(f_j-l_a)+(f_j-l_b)+l_a+l_b-1\\
    &\ge f_i+2f_j-3,\qquad
 V_i\ge g_i+2g_j-3 .                                      \tag{2}
 \end{aligned}
\]

## Counting the possible movements

There are only rungs and intervening private gaps between
the two intervals. Each moving rail in a gap is a single
edge, since neither side can pay any positive surplus.
All \(O\) after steps and \(I\) after gaps in this stretch
are one by transport and joining the two estimates of one.

Suppose there is movement. Ignore a possible initial rung
when estimating the first nonempty gap from the left.
Both rails cannot move because that would give
\[
            H'_0\ge \Psi-2\ge1,\qquad I'\ge2
\]
by using each old unrestricted prefix, with \(\Psi\ge3\)
from the local lemma. Thus one rail \(j\) moves and
\(i\) stays. At the new pair, the clean long choices of
lengths \(F_j+1,U_i\) and the increase in short sum
of at most one give
\[
          H'_0\ge F_j+U_i-2Z_L-1\ge f_j-f_i-4\ge-7
\]
by (2). The first nonempty gap from the right likewise
moves just one rail.

Every rung **between nonempty gaps** is a unit edge.
Indeed before the first longer such rung there are at
most two intermediate unit rungs, since three successive
ones with bare motions between them give a square by
[the rung count](critical_rungs.md#the-budget-and-the-rungs).
Each further gap loses at most one from the clean sum
or resets it to at least zero using
\(\Psi\ge O+1=2\) when both rails move. Thus \(H_0\ge-9\)
at the proposed long rung. Its length is at least eleven,
giving \(O\ge2\), impossible. Consequently at most three
nonempty gaps occur, and none moves both rails since
the middle gap in a list of three lies between unit rungs.

## Joining unrestricted paths

Let \(t_i\) be the total number of moves on rail \(i\)
and \(S_i=f_i+g_i\). Thus \(S_1+S_2\ge22\),
\(t_1+t_2\le3\), and \(D\le S_i+t_i\) by each straight
comparison.

Whenever rail \(j\) moves, the unrestricted paths at
\(i\) from **both** sides can now be joined along rail
\(i\). Indeed the two sites on rail \(j\) at the opposite
interfaces are distinct. Each unrestricted path may use
its own such site. The prefixes have no common vertex
except possibly the join at \(i\) itself if stationary,
and every intermediate site on the joining rail is fresh.
Using (2) we get
\[
             S_i+2S_j+t_i-6\le 2D+1
                        \le S_i+S_j+t_i+t_j+1 .
\]
Thus \(S_j\le7+t_j\). If both rails move this contradicts
\(S_1+S_2\ge22\). If only \(j\) moves then \(S_j\le10\).
Neither minimum on \(j\) can be seven or more since the
other is at least four, so \(S_i\ge14\). But comparing
the same lower bound with \(2(S_j+t_j)+1\) instead gives
\(S_i\le7+2t_j\le13\). This excludes movement.

Finally use the common pair. Either unrestricted path
at \(i\) joins a clean approach there on the other side.
Hence
\[
   F_i+V_i+G_i+U_i\le4D+2\le2(S_i+S_j)+2 .
\]
Substituting (2) proves (1).

## Local consequence

Take either interval \(X\) with input sites \(c,d\)
in the [local chart notation](disjoint_positive.md#local-chart-bounds),
with \(x\) minimizing the clean maximum and \(w\) the other
exit. The union \(J\) of all \(c,d\) paths in \(X-w\)
is 2-connected by the several-block bound and \(f_w\ge7\).
Every bivalent vertex in \(J\) off \(c,d,x\) sees \(w\)
by an edge. Indeed such a vertex \(v\) needs a contact by
its physical degree. If nonedge, reach \(v\) from \(c\)
in the connected graph \(J-x\) with a clean incoming
approach to \(c\), then use the contact. This gives
two simple clean lengths to \(w\) differing by at least
nine, contradicting (1). Also the two channels at \(w\)
of the chart doubling \(w\) give distinct contact sites
off \(x\), both with direct edges.

The spread of \(x,c\) paths in \(J\) is at most three
by the local chart bound \(S\le z_c+3\). Finally
any path in \(J-x\) from either input to a direct contact
site has length at least four, since otherwise its clean
incoming approach of length at most two and the final
edge give \(f_w\le6\).

## An added edge bounds the last four rows

Write \(p=f_w,\ u=f_x\) on this side. Suppose \(p\ge11\).
In \(J\) with \(w\) and its direct links, add the missing
edge \(dw\). Every pre-existing \(d,w\) path avoiding \(x\)
has length at least \(p-2\) by the short input at \(d\).
One visiting \(x\) costs at least \(u-2\) to reach \(x\)
and at least two thereafter since \(xw\) is absent.
Thus every such path costs at least \(p-3\ge8\), and
no square or octagon is created.

This augmented graph satisfies [width three](apex_width_three.md)
with ends \(x,c\) in \(J\) and apex \(w\). All internal
bivalents have the required edges, even at \(d\), and
the lengths in \(J\) are unchanged. Every row of that
classification has at most two neighbors at the apex.
Here we have the two distinct contacts from the doubled
chart **and** the added neighbor \(d\). This contradiction
proves \(7\le p\le10\).

For these four values reuse the
[bounded search](disjoint_positive.md#bounded-search)
on the original physical interval, with no added edge.
The two-fan in \(J\) gives an \(x,c,d\) path and an
\(x,d,c\) path. In either case the last segment has at
least two edges since \(cd\) is absent, and at least
three when at least one input has short approach length
one. Indeed in that case an exterior length two exists
between the inputs. Thus for \(S\) the maximum length
from \(x\) to either input avoiding \(w\),
\[
     S\ge\max(z_c,z_d)+
     \begin{cases}
          2 & l_c=l_d=2,\\
          3 & \text{otherwise}.
     \end{cases}
\]
Here \(z_i=u-l_i\). This is the only new pruning bound.
Use all four choices of incoming minima and the full
range \(p-3\le u\le p+1\) from the local chart bounds
in the single block. Run `python3 -B check_critical_join.py`
with assertions enabled. The [replay](check_critical_join.py)
uses the same search with `visits=True` enabling the two-fan
bound. The [output](critical_join.txt) gives no degree-complete
state in any row. This contradicts the required physical
interval and **excludes two disjoint steps**.
