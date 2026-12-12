# Charging both ends of a separator chain

**Claim.** In a finite simple graph \(H\) with bivalent terminals
\(s,t\) at distance \(d\ge3\), assume \(H+st\) is 3-connected.
Suppose there is a maximal chain as in the
[separator budget](separator_budget.md), with consecutive pairs
disjoint and at least one region. If \(H\) has no square or
octagon, then its longest simple terminal path length \(b\)
exceeds \(2d\). No upper degree bound is used.

## End notation

Take the first region with disjoint pairs \(a,b_0\) and \(x,y\).
Keep the physical edges except edges within either pair, and
join \(s\) to \(a,b_0\). Write \(E\) for this graph and
\(C=E-\{x,y\}\). The graph \(Q=E+sx+sy+xy\) is 3-connected.
Indeed it is obtained from the 3-connected region cap by subdividing
\(ab_0\) at \(s\) and adding \(sx,sy\). If \(s\) survives,
paths lift through the subdivision and \(s\) has a surviving neighbor.
If \(s\) is deleted, deleting one further vertex leaves the original
cap 2-connected before the loss of the edge \(ab_0\).
In particular \(C\) is connected, \(s\) has two neighbors in it
and these neighbors are nonadjacent. All vertices of \(C-s\)
have degree at least three counting links to \(x,y\).

For \(j=x,y\), let \(f_j,F_j\) be minimum and maximum lengths
of paths from \(s\) to \(j\) avoiding the other exit, \(U_j\)
the maximum allowing it. Use only simple paths in \(E\).
Set \(v_j=F_j-f_j\). We will prove
\[
          h=4+\sum_{j=x,y}(U_j+F_j-4f_j)\ \ge\ 5.
\]
The [complementary charts](chart_ports.md) give
\[
       U_x+U_y\ge 3(f_x+f_y)-4 .
\]
Indeed the two long concatenations use three channels into each
exit in all, each of length at least \(f_j-1\), and each path
also has one initial edge. Every cross type occurs at least once.
Thus \(h\ge v_x+v_y\), with strict inequality if any cross
type has minimum proper length greater than \(f_j-1\).

## Neither spread vanishes

Suppose \(v_x=0\). The graph \(E-y\) is 2-connected, being the
subdivision of the region cap minus \(y\). Every edge lies on a
simple \(s,x\) path by 2-connectivity (add \(sx\) and use a
cycle through both edges). All such paths are geodesics. Thus
every edge joins successive distances from \(s\), and every
forward edge can be continued monotonically to \(x\).

No vertex other than \(x\) has two predecessors. Otherwise take
the first such \(z\), with predecessors \(u,w\). A second forward
edge at \(w\) would let a shortest path to \(u\) continue through
\(z,w\) and then forward by this other edge to \(x\). This is
simple by levels and contradicts geodesicity. Both predecessors
therefore have only one forward and one backward edge and must see
\(y\), giving a square through \(z\). Consequently \(C\) is a
tree rooted at \(s\), with at least two nonroot leaves since
\(s\) has two children. Both leaves see both exits, again a square.
Thus \(v_x,v_y\ge1\).

## Blocks under the small-spread hypothesis

Suppose \(h\le4\). Either both spreads are at most two or,
after renaming, \(v_x=1,\ v_y=3\). Root the block tree of
\(C\) at \(s\), treating bridges as blocks. For any parent
vertex \(o\), every child component below it touches both exits,
by deleting \(o\) and one exit in \(Q\). In a nonbridge child
block \(D\) call a vertex other than \(o\) an entrance of type
\(j\) if it sees \(j\) directly or has a child component.
Thus an entrance with a child has both types. The spread of
simple paths in \(D\) from \(o\) to any such entrance is at
most \(v_j\), by fixing a prefix from \(s\) and a continuation
to \(j\) separately in the ancestor and descendant parts.

Adding a new vertex joined to \(o\) and all entrances gives
a 3-connected graph. Indeed deleting the new vertex and at most
one other leaves \(D\) connected, and any component otherwise
stranded would also be stranded in \(Q\). The only neighbors
outside \(D\) are reached through the listed sites. Use the
[peripheral cycle argument](port_variation.md) on the new edge
to \(o\). It gives an induced path
\(P=(p_0=o,\ldots,p_m=p)\) in \(D\) ending at an entrance,
with no other entrance among its internal sites. The remaining
vertices \(R=D-V(P)\) form a connected graph, and every
site of \(P\) has a neighbor in \(R\).

If the spread to \(p\) is at most two, every path replacing a
single edge of \(P\) through \(R\) has length two. Length three
gives a square. By connectivity all chosen neighbors along \(P\)
must coincide, so \(m=1\) by square exclusion. Every alternative
path from \(o\) to \(p\) has length two, and there is only one such
path by square exclusion. Every vertex in the 2-connected block
lies on some \(o,p\) path. Thus \(D\) is a triangle.

## The remaining spreads one and three

Assume \(D\) is not a triangle. Then \(v_x=1,v_y=3\) and
\(p\) is solely a \(y\)-entrance, hence directly adjacent to
\(y\). Some \(x\)-entrance \(q\) lies in \(R\), since this
child touches both exits and \(P\) has no internal entrance.

First suppose \(m=1\). Every alternative \(o,p\) path has length
two or four. If none has length four we have a triangle as before.
Every vertex lies on an \(o,p\) path. Every edge other than
\(op\) does too, by taking a cycle through it and \(op\).
Consequently \(D-op\) is bipartite. To justify this last step,
in any cycle of \(D-op\) disjoint links from \(o,p\) to
different sites of the cycle exist in \(D\) by 2-connectivity,
using trivial links as appropriate. They cannot use \(op\).
The two arcs give paths of the same parity, forcing the cycle even.

Take a length-four path \(o,A,z,B,p\). Each vertex on the
opposite side of the bipartition from \(o,p\) is adjacent to at
least one of them, by its position on some alternative path.
Thus \(z\) has just the two neighbors \(A,B\) in \(D\),
since a third would create a square. It is an \(x\)-entrance,
since it needs another incidence and a direct link to \(y\)
would give the square via \(B,p\). In contrast \(A\) cannot
be an \(x\)-entrance since its paths from \(o\) include
lengths one and four, and it cannot see \(y\) by the square
via \(o,p\). Therefore \(A\) needs a third neighbor \(z'\)
in \(D\), different from \(p\) by square exclusion via \(z,B\).
By bipartiteness and edge coverage the edge \(Az'\) lies on
another path \(o,A,z',B',p\). Indeed \(A\) does not see \(p\).
Thus \(z'\) is also an \(x\)-entrance. But
\(o,p,B,z,A,z'\) and \(o,A,z'\) have lengths five and two.

Now \(m\ge2\). Choose neighbors \(u_i\in R\) of \(p_i\),
and a spanning tree of \(R\) rooted at \(q\). Put
\(t_i=\operatorname{dist}_{\rm tree}(u_i,q)\).
The values \(i+t_i\) vary by at most one by following \(P\)
to \(p_i\), then the link and the tree path to \(q\).
The tree distances between successive \(u_i\)'s are zero or two,
since replacing one edge of \(P\) can gain at most three and a
tree distance of one gives a square. The distances between
\(u_i,u_{i+2}\) are exactly two. Indeed they are even, at most
three by replacing two edges, and nonzero by square exclusion.

Thus \(i+t_i\) alternates between two consecutive numbers and
\(t_{i+2}=t_i-2\). In particular \(u_{i+2}\) is the grandparent
of \(u_i\). The middle site \(u_{i+1}\) must equal one of these
two sites. When its depth is the lower one this follows by
uniqueness of the grandparent of \(u_i\). At the higher depth
a distinct site would be a sibling of \(u_i\), by its distance
two from both sites. Replace \(p_ip_{i+1}\) by the four-edge
route via the siblings and their parent. Continue to \(p_{i+2}\)
and via \(u_{i+2}\) to \(q\). The continuation avoids the
siblings and parent, so this increases a simple \(o,q\) path by
three, impossible.

Two drops in depth would give a consecutive pattern \(A,B,B,C_0\),
each new site the grandparent of the preceding distinct one.
Replace the edge at the first drop by the four-edge route from
the first site of \(P\) in this pattern via \(A\), its parent
and \(B\) to the second. Continue on \(P\) to the fourth and
via \(C_0\) to \(q\). Again the gain is three with no repetition.
Thus the entire list consists of two runs \(A,B\), each of length
one or two. Let \(z\) be the middle of the tree path \(A,z,B\).
It has no other neighbor in \(D\), as follows.

If it had one, since \(D-z\) is connected we could follow that
edge and go to a first further hit of \(P\cup\{A,B\}\) without
revisiting \(z\). A hit at \(A\) or \(B\) gives an \(A,B\) route
in \(R\) of length at least three. Substituting it between adjacent
sites at the change of runs would gain at least four. For a hit
at \(p_i\), let the path from \(z\) have length \(\ell\ge1\).
Take an adjacent site \(p_j\) of \(P\). Then a replacement
for \(p_ip_j\) via \(z,u_j\) has length \(\ell+2\), so
\(\ell=2\) by square exclusion and the gain bound. This makes
a square with \(p_i,u_i,z\), since the internal site of the
new path misses \(A,B\).

The degree condition therefore forces \(z\) to be an entrance.
It does not see \(y\) by the square via \(B,p\), so it must
be an \(x\)-entrance. Yet \(o,A,z\) and \(P\) followed by
\(B,z\) differ by at least two. This completes the proof that
every nonbridge block is a triangle.

## How triangles can end

Since the two neighbors of \(s\) are nonadjacent, its two
edges are bridges of \(C\). A terminal child block, meaning one
with no descendants, is either a bridge ending at a leaf seeing
both exits, or a triangle. A terminal triangle with entry \(r\)
has its two other sites seeing at least one exit each and together
seeing both, so they can be assigned to distinct exits. It gives
paths from \(r\) to either exit of lengths two and three, and a
four-edge \(x,y\) path through \(r\).

At most one terminal leaf is possible by square exclusion.
Two terminal triangles with the same entry give a square through
the entry and \(x\). With distinct entries their four-edge
paths form an octagon, since different terminal triangles can
only meet at a common entry. There is therefore precisely one
terminal block in each of the two root branches, a leaf in one
and a triangle in the other. No branch can split again.

There is no nonterminal triangle. Suppose one has entry \(r\)
and sites \(p',q'\), with descendants only at \(p'\).
Then \(q'\) sees some exit \(j\) directly, giving a length-two
path from \(r\). If a terminal triangle lies below \(p'\),
going via \(q',p'\) and using its longer option gives a path
of length at least five to \(j\). This already fails if both
spreads are at most two. In the one-and-three case, the two
triangles offer independent unit gains to \(x\), also impossible.
On the leaf branch choose a last nonterminal triangle and
let the distance from \(p'\) down the bridges to the leaf be
\(\ell\ge1\). For \(\ell=1\) there is a square through
\(j,q',p'\) and the leaf. The path via \(q',p'\) and the
leaf has length \(\ell+3\), so only \(\ell=2,\ v_j=3\)
remains. The intermediate site must see an exit. It cannot
see the exit of spread one, since the two ways from \(r\)
to \(p'\) followed by that direct choice or by the leaf give
spread two. Seeing \(j\) gives a square via \(p',q'\).

Thus the depth \(m_0\) of the leaf is at most two. At depth
two above the leaf, a nonroot vertex would need an exit edge,
giving a square with the leaf. Let the terminal triangle's
entry have depth \(n_0\ge1\). If \(m_0=2\), the middle site
sees some exit \(j\). If \(m_0=1\), either exit serves as \(j\).
Thus \(f_j=2\), whereas a path of length \(n_0+3\) is available.
If the spreads are both at most two, \(n_0=1\). In the
one-and-three case \(j=y\), and lengths \(m_0+1,n_0+3\)
to \(x\) force \(m_0=2,n_0=1\).

When \(m_0=2\), go from \(s\) through all three triangle
vertices to the exit different from \(j\), then through the leaf,
\(j\) and the middle site back to \(s\). This is an octagon.
When \(m_0=1\), both spreads are at least two, and arrival
via the triangle branch costs at least three to either exit.
Indeed the entry cannot also see an exit. The edge to that exit
and the path to it via both other triangle sites would give a square.
Thus at least one cross type has minimum proper length greater
than \(f_j-1=1\), yielding strict inequality \(h>4\).
This proves the end charge.

## Combining the charges

Start the prefix recurrence in the [separator budget](separator_budget.md)
after the first region, and stop just before the last region. In
the notation there \(W-4Z=h-4\) at the start, and each intervening
region increases this difference by at least two. Compute the
reversed end quantities \(W_R,Z_R\) from the last region starting
at \(t\), so \(W_R-4Z_R\ge1\).

At the common separating pair each unrestricted prefix may be
joined to a clean suffix at the same site, and conversely. These
are four separate simple paths because the two sides meet only
in the pair and the clean path omits its unused site. Similarly
join shortest clean paths at each site. Consequently
\[
 4b\ge W+W_R,\qquad 2d\le Z+Z_R,\qquad
 4(b-2d)\ge 2+2(k-2)>0 .
\]
Here \(k\ge2\) counts regions. The same proof allows **any**
middle for which the actual prefix difference \(W-4Z\)
does not decrease. No such assertion is assumed for arbitrary
overlapping pairs.

## One region

The same conclusion holds if \(k=1\). The charts give
\(b\ge3(d-2)+2\), so under narrowness \(d\le4\). If \(d=4\)
all six channel occurrences have length exactly two. All four
cross types occur. Each has a unique common neighbor by square
exclusion, and any two types occurring together in a chart have
different middle sites. The only possible coincidence is between
the two omitted types of the two charts. But these form a perfect
matching, so their common site would be adjacent to all four
ports and would also be the unique middle for the other two
types. Thus the four middle sites are distinct. The four paths
together form a physical octagon.

For \(d=3\) use Theorem 1.3 and Corollary 1.8 of
[Choi, Chu, Kim and Park](https://arxiv.org/pdf/2605.02731v1).
The first gives a cycle of length divisible by four in \(H\),
so the order is at least twelve. The graph \(H-s\) has at most
three bivalent vertices and minimum degree at least two, so the
second gives a cycle of length at least twelve there. If this
cycle misses \(t\), link \(s,t\) to distinct sites by disjoint
paths in \(H\), which is 2-connected since deleting a vertex
of the 3-connected cap leaves a 2-connected graph before removal
of \(st\). The longer arc and links have total length at least
eight. If the cycle includes \(t\), link \(s\) to a first site
different from \(t\) in \(H-t\) and use the longer arc to \(t\).
This gives at least seven edges. Either way \(b>2d\).

Consequently any narrow graph with the stated connectivity,
terminal and cycle hypotheses must have an overlap in **every**
maximal chain. Only the case \(d\ge3\) is considered here.
