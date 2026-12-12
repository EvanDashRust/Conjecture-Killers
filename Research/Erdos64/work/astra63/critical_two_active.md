# No active overlap in a two-region chain

Use the disjoint-mark case of the
[smallest critical subgraph](smallest_critical.md), with
terminal minimum \(d\ge8\) and maximum \(b=2d+1\).
Count as regions the ends with more than two marks,
disjoint intervals and active overlaps in a maximal chain.

**Theorem.** If there are two regions, neither is active.
In particular, together with the [central bound](critical_center.md#consequence-for-all-regions)
and [one-active exclusion](critical_one_active.md), there
is no active overlap in any such maximal chain.

## A sharper comparison in a critical graph

Consider any active interval. Use the
[moving block](overlap_run.md#geometry-of-an-overlap)
\(G\) between \(a,z\), with stationary site \(w\).
Omit pair resources at both ends. Write \(D,B\) for the
minimum and maximum moving lengths in \(G\), \(P\) for
the proper maximum from \(a\) to \(w\) avoiding \(z\),
and \(M,N\) for the unrestricted maxima from \(a,z\)
to \(w\) respectively.

We claim
\[
               P\le D\quad\Longrightarrow\quad
               N+P\ge2D+4 .                              \tag{1}
\]
In the [strict active comparison](strict_active.md) the
bound was \(2D+3\). Here every nonedge two-contact piece
of the proof has positive surplus, since it is a physical
smaller piece in the smallest critical subgraph.

Suppose \(P\le D\) and \(N+P=2D+3\). In particular
\(D\ge2\). For **any** internal link site \(h\) of
\(G\), choose a simple \(z,h\) path through \(a\) in
\(G\) by a two-fan at \(a\), then take its link to
\(w\). The component \(C\) off the three ports containing
the interior of the \(z,a\) leg must see \(w\). Otherwise
replace this leg by a path of length at least \(2D\)
in that two-contact piece. The suffix cannot use \(C\)
since it could not leave without revisiting a port. With
the suffix of at least two and \(P\ge2\), this is impossible.

Use the [actual route construction](active_overlap.md#keeping-the-actual-route-through-the-moving-endpoint)
starting at \(z\). In \(C\) with contacts \(z,w\)
form the union \(S\) of their paths. The leg from \(z\)
stays in \(S\) up to a final approach from a site
\(v\in S-\{z,w\}\) to \(a\), along an edge or a
piece hanging off \(S\). In \(S-z\) let \(J\) be
the union of \(v,w\) paths. Let \(u\) be the first
site of \(J\) on our route. It is internal on the
\(z,a\) leg, in particular distinct from \(h\).

The initial piece is the edge \(zu\) if the route
starts with it. Otherwise take the component of
\((S-z)-V(J)\) containing the first neighbor, enlarged
by the components off \(S\) attached inside it, as
in the cited construction. Its contacts are \(z,u\)
and possibly \(a\), since the component in \(S-z\)
has just one attachment to \(J\).

If the third contact occurs, let \(Y,A\) be the proper
maxima from \(a\) to \(z,u\), respectively, in this
three-contact piece. The [three-port bound](three_port_sums.md#the-inequalities-using-b)
gives \(Y+A\ge2D\). In case of equality it gives
\(A=D\) here. Indeed choose the approach from \(z\)
to the union of \(a,u\) paths there, of minimum \(q\)
and maximum \(T\). For a path through its attachment
with initial length \(k\) from \(a\),
\[
           D\le k+q,\qquad Y\ge k+T,\qquad A\ge k+1.
\]
A nonedge approach has \(T\ge2q\) and gives a strict
sum. For a direct edge equality forces \(A=k+1=D\).
Now \(P\ge A+1\) by continuation through \(J\) to
\(w\), and \(N\ge Y+2\) by replacing the whole initial
leg up to \(a\) and keeping the actual suffix. That suffix
cannot visit the piece internally, as \(z,u\) were already
visited and \(a\) cannot repeat. Thus equality is necessary,
contrary to \(P\le D\).

In the remaining case write \(r,q\) for the initial and
final approach minima, and \(2r-1+\sigma_r,2q-1+\sigma_q\)
for their maxima. The pieces have only two contacts or are
single edges. Put \(t=\operatorname{dist}_{J-w}(u,v)\).
The [three route bounds](strict_active.md#the-pieces-at-equality)
are
\[
 D\le r+t+q,\qquad P\ge2q+t+\sigma_q,\qquad
 N\ge D+r+1+\sigma_r .
\]
The second uses the reversed long final approach and a
\(v,w\) path through \(u\), costing at least \(t+1\)
after that approach. The third varies the initial piece
of the actual route, retaining at least \(D-r\) up to
\(a\) and at least two more edges to \(w\).
It follows that
\[
                  q+\sigma_q+\sigma_r\le2 .
\]
Hence \(q=1,\ \sigma_q=0\). There are two possibilities.

* If the initial piece is an edge, then \(r=1\) and
  \(D\le t+2\le P\le D\). Equality in the \(P\)
  comparison forces \(uw\) to be an edge. Thus \(u\)
  sees both \(z,w\).
* Otherwise \(\sigma_r=1\) and all three route bounds
  are equalities. We have \(P=t+2<D=r+t+1\).
  Again \(uw\) is an edge. Also the actual suffix
  after \(a\) must have length two, so \(h\) sees
  both \(a,w\).

The choice between these cases is fixed globally by
whether \(P=D\) or \(P<D\). Repeat the construction taking
the link site \(u\) instead of \(h\). In the first case
the new initial neighbor and \(u\) are distinct common
neighbors of \(z,w\). In the second \(u,h\) are distinct
common neighbors of \(a,w\). Both give squares. This
proves (1).

## A first active interval facing a positive estimate

Suppose an active interval is the first region from the
left, and the incoming estimate from the right is
\(I_R\ge1\). Use all available prefix resources on
their respective sides. The outgoing left estimate
\(O'\) is at least one by [first-region positivity](critical_chain.md#obtaining-a-positive-estimate)
and at most one by joining. Thus the incoming \(I_L\le1\)
by transport. Write \(Z=f_a+f_w\). The [prefix lemma](critical_one_active.md#prefix-lemma)
and strict active gain \(O'\ge H_0+3\) force
\(H_0=-2\). In particular
\[
                       F_a=F_w=Z-1 .
\]
Indeed equality in the prefix proof leaves two bare arms
and possibly a unit rung followed by zero, one or two
bare moves. The clean maxima are respectively both one,
both two or both three for these numbers of moves.

Let \(T=\max(M,N)\). Use the equal clean maxima separately,
as in the [active transport proof](strict_active.md#prefixes).
The output short sum is at most \(Z+D\). Thus
\[
 \Phi'\ge-2+T+\min(B,P)-2D,\qquad
 \Psi'\ge-2+M+N-2D .
\]
Both \(M,N\) are at least \(D+2\). If one is larger,
then \(\Psi'\ge3\), and \(O'=1\) requires
\(T+\min(B,P)\le2D+3\). Since \(T\ge D+3\), the
minimum is at most \(D\), and (1) forbids attaining
it at \(P\). Thus \(B=D\) and \(T=D+3\).
Every link to \(w\) must be direct. Otherwise a path
through the opposite moving end to its attachment and
then a link of length at least eleven beats \(T\).
Consequently every internal bivalent of \(G\) sees
\(w\), contrary to the [rigid block lemma](apex_width_one.md#rigid-parts).

Hence \(M=N=D+2\). By the [short-switch claim](critical_one_active.md#two-short-switches-force-a-triangle),
\(G\) is the triangle \(a,z,v\) with just the link \(vw\).
No exterior path of length one or two across \(a,w\)
is possible because of the three- and two-edge interval
paths. Hence the prefix uses **two** bare moves. Its edges
are a triangle \(s,i,j\) at the source and \(ia,jw\).
The paths
\[
              zvw,\quad zavw,\quad zaijw,\quad
              zaisjw,\quad zvaisjw
\]
realize all lengths two through six between \(z,w\).
At this output the short clean lengths are at most three
at \(z\) and two at \(w\). The clean maxima are at
least five each by the proper routes of length two from
\(a\), and the unrestricted maxima at least six each by
the two switches. In particular \(H_0\ge0\) there.

## A positive opposite region

Suppose now there are exactly two regions, the left one
active. If the right region gives \(O\ge1\) from the
right, the preceding conclusion applies. Every gap
between the regions has only bare moves, since each
positive surplus would beat the budget of two.
There is no intervening rung. Indeed at the first such
rung after \(k=0,1,2\) moving edges the paths across
its pair from the left realize lengths \(2+k\) through
\(6+k\). A unit rung gives a square or octagon.
A long rung is impossible because the clean sum is at
least zero. With one move the clean maxima are at least
six each at short sum at most six, using the unrestricted
path at the stationary site. With two moves they are at
least seven each at short sum at most seven.

Thus at the input to the opposite region every clean
minimum is at most four, every clean maximum at least
five, and \(H_L\ge0\). Every path across the pair in
the opposite region has length at least \(7-k\ge5\) by
square and octagon exclusion using the same left paths.
If the other region is active, the reflected triangle
conclusion supplies a two-edge path, impossible.

If it is a larger end sharing a mark with the pair, let
\(m\) be the minimum of the arm at that mark. We have
\(d\le m+4\), so \(m\ge4\), and its maximum is at
least \(2m\). There is a path between the pair sites
in the end outside this arm. Indeed a further mark lies
in a component after deleting the pair and that component
sees both sites by 2-connectivity of the core.
Use a long clean path to the other site, the path across
the pair and the arm. This gives
\[
                     b\ge5+5+2m>2d+1 .
\]

For a disjoint step use the right incoming \(I\le1\)
since the positive left estimate propagates through it.
Thus \(H_R\ge-2\) by the prefix lemma. For a larger end
not sharing marks, take two right marks by [fixed selection](fixed_chart.md)
as in the [weighted end proof](weighted_first.md#the-two-unrestricted-paths).
These two arms alone give \(H_R\ge-2\). Unselected
marks may be internal in the interval. In either case
write \(A\) for the smaller proper minimum matching sum
on the four chosen ports, and \(G_*\) for the total
length of the two [complementary traversals](chart_ports.md).
Short joins through a matching give
\(2d\le Z_L+Z_R+A\). Long clean approaches joined
separately through the two traversals give
\[
        G_*-2A\le2-H_L-H_R\le4 .
\]
Each traversal contains a path of length at least five
between the two left sites and a final channel of at
least one edge when read from left to right. Also the
six channels total at least \(3A\). Thus
\(G_*\ge\max(12,3A)\), forcing \(A=4,\ G_*=12\).
Both final channels must be edges. They form a matching
since the two traversal orders are \(x,c,y,d\) and
\(y,d,x,c\) for suitable labels, with \(x,y\) on the
left. This gives \(A\le2\), the contradiction.

## The exceptional opposite region

The only remaining right region is a disjoint step with
the [exceptional prefix](critical_chain.md#the-exceptional-prefix).
At each exit its data are \((f,F,U)=(3,5,7)\), with
paths across the pair of all lengths two through seven.
Its estimate is \(O=0\). The left active step still gives
\(O'\ge1\) by first-region positivity. Thus from the
right every estimate up to the active step is at most one,
and the total surplus of intervening moving rails is at
most one.

Approach the active step from the exceptional side.
With zero, one or two bare moves to the first potential
rung, a unit rung gives a square or octagon from the
stated path list. A longer rung is impossible since
the clean sum remains at least minus two. With one move
the clean maxima are at least six and seven at short
sum at most seven. With two moves they are at least
eight each at short sum at most eight.

If a nonbare rail occurs in this first gap, it has
surplus one, minimum \(m\ge9\) and maximum \(2m\).
The new clean maximum there is at least \(5+2m\) at
minimum at most \(3+m\). If the other rail also moves
it is bare, giving a clean maximum at least eight at
minimum at most four. In that case both old unrestricted
paths extend cleanly, improving \(5+2m\) to \(7+2m\)
and giving \(H_0\ge1\), impossible by \(I\le1\).
If the other rail stays, its clean maximum is at least
seven at minimum at most three. Thus \(H_0\ge0\).
A following rung can only be unit, and cannot be followed
by another gap with movement by the [balance test](critical_rungs.md#balance-at-either-end)
with \(x=3+m,\ y=3\). Thus it would abut the active
step, with \(I_R\ge1\), forcing the triangle described
above and a square with that rung.

Therefore there are no intervening rungs. Two bare
moves or one nonbare move give \(I_R\ge1\) and hence
the triangle. But on at least one rail the exceptional
end then reaches the active output within four edges,
while the left prefix costs at most three there. This
gives \(d\le7\).

Finally suppose zero or one bare move occurs. Then
\(H_R\ge-2\) at the active output. Extending from
the right across the active step gives \(O\ge1\)
by the three-unit gain, so \(I_L\le1\) and the left
prefix lemma gives \(H_L\ge-2\). If both sums are
minus two then \(d\le2+4\) via the stationary site.
Otherwise \(H_L+H_R\ge-3\), and the [two-switch sum](critical_one_active.md#the-two-incoming-estimates)
gives \(M+N\le2D+5\). The moving triangle is forced
once more. Its two-edge path across the output closes
an octagon with the six-edge path on the exceptional
side, available even after one move. This finishes the
proof.
