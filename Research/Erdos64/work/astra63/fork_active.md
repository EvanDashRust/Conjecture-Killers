# A first active interval in a repeating fork block

Use either the [single block](repeat_gap.md) or a block under
the [serial restriction](fork_blocks.md) with \(\delta_i=1\).
The block has no terminal lengths with deficits \(1,2,3,5,6\)
from its maximum. Use the ordered steps of
[core transport](core_budget.md), with pair resources omitted
in every active interval. Use physical lengths throughout.

Use [transport with missing lengths](gap_transport.md).
For a nonempty finite length family \(L\) put
\[
   M_\lambda(L)=(1-\lambda)\max L+\lambda h(L),\qquad
   h(L)=\min\{j\in\mathbb Z:j\ge\max L,\
             (j-L)\cap\{1,2,3,5,6\}=\varnothing\}.
\]
Take \(0\le\lambda\le1\). This charge is monotone under inclusion and commutes with
translation. If \(L\) contains its maximum minus one, its
charge is its maximum plus \(7\lambda\), since neither displacement
zero nor displacement four works. For two families \(L,R\)
whose every sum gives a terminal length at maximum bound \(b\),
we have \(h(L)\le b-\max R\) and conversely, so
\(M_\lambda(L)+M_{1-\lambda}(R)\le b\).

Use the [transport notation](full_transport.md#two-estimates-at-the-same-cut).
A hat on a maximum means \(M_{1/2}\) of its path family.
Apply hats in \(\Phi,\Psi,O\) to all long lengths but keep
the ordinary shortest clean lengths and their sum \(Z\).

**Claim.** At the first active interval, if it is the
first step from this end, the output satisfies
\[
                            \widehat O'\ge5 .
\]
This works at either end. More generally, at any active
interval, with ordinary clean sum \(H_0=F_a+F_w-2Z\),
\[
                      \widehat O'\ge H_0+13/2 .
\]
The last gain improves to seven if the prefix has a
two-edge path between the two input sites. In the latter
case the gain of seven holds even for ordinary maxima.
At a first step the bound five holds for any
\(\lambda\ge3/7\) at the end evaluated. For both ends
simultaneously take \(3/7\le\lambda\le4/7\) globally.

## Local comparisons

Take input \(a,w\) and output \(z,w\). Write \(G\) for
the 2-connected moving block from the
[overlap geometry](overlap_run.md#geometry-of-an-overlap).
The interval consists of \(G\) and links from internal
sites of \(G\) to \(w\). Each link is a direct edge or a
two-contact piece with ordinary internal degrees. Those
pieces have maximum at least fourteen by
[the ordinary bound](spare.md#replay-and-independent-checks).
Every nonedge two-contact piece used below also has
maximum at least twice its minimum by
[the detour margin](detour_margin.md) and stripping at
most two leaves. Completion by the contact edge is
2-connected by the one-deletion test in the ambient
block. All these pieces lie inside the block.

Use \(D,B\) for the minimum and maximum \(a,z\) lengths in
\(G\), \(P\) for the longest \(a,w\) route avoiding \(z\)
and \(M,N\) for the unrestricted maxima from \(a,z\),
respectively, to \(w\). The target inequalities are
\[
\begin{split}
 \widehat M+\widehat N&\ge 2D+8,\\
 \widehat N+\widehat B&\ge 2D+7,\\
 \max\{M,\widehat N+P\}&\ge 2D+13/2.                 \tag{1}
\end{split}
\]
The last constant can be seven when the prefix has the
two-edge path. We use
[strict active transport](strict_active.md) in the form
\[
       N+P,\ N+B\ge 2D+3,\qquad M,N\ge D+2 .
\]
Its two-contact hypotheses hold by the stronger bounds here.

Whenever all links are direct and \(N\le13\), the family
at \(N\) contains its immediate predecessor, and the family
at \(M\) does too. Furthermore in that case an exterior
two-edge path between \(a,w\) is impossible. Indeed apply
[the one-spare theorem](spare.md) with ends \(z,w\) and
possible spare \(a\). If \(w\) is a leaf, strip it and move
that end to its neighbor, subtracting one from \(N,M\).
The trimmed graph is \(G\), or \(G\) with \(w\) adjacent
to at least two sites, hence 2-connected. The three sites
are therefore bivalents, with all lengths between each
pair from distance to order minus one. In the triangle
case \(w\) was a leaf since \(G\) has at least three
sites. The \(a,w\) routes then include length two after
restoration. In every other row these routes include
length six, using five before restoration in the leaf
case. This would close a square or an octagon.

For every link site \(v\) a two-fan at \(a\) gives a
simple \(z,v\) path via \(a\). Append the link. Thus
the \(a,w\) suffix costs at most \(N-D\). The reverse
construction via \(z\) costs at most \(M-D\) after \(z\).
If \(M+N\le2D+7\) all links are direct. Using the two
suffixes to the same \(v\) gives \(D\le M+N-2D-2\le5\)
by the walk via \(v\) in \(G\). Thus \(N\le10\). The
two predecessor gains from the preceding paragraph give
the first line of (1).

## Comparison with the moving paths

Suppose \(N+B\le2D+6\). Again every link is direct by
the fan bound. We have \(B-D\le4\). If the spread is at
most three the [punctured classification](apex_width_three.md)
gives \(D\le3\) and the immediate predecessor to \(B\).
Now \(N\le9\), so both charges gain \(7/2\) and the
second line of (1) follows.

In the remaining case \(N=D+2\). Every link site sees
\(a\) by the fan bound, so there is a unique such site
\(v\) by square exclusion. All \(z,a\) paths in \(G-v\)
have length \(D\) since they extend by \(av,vw\).
Let \(T\) be their union. Each component of \(G-v\)
outside \(T\) attaches to it at a single site \(u\)
by the block chain, and also sees \(v\) by 2-connectivity.
It has all internal degrees since only \(v\) sees \(w\).
By a two-fan in \(G\) some \(a,z\) path uses an interior
site of the component. Thus it uses a transit between
\(u,v\), which can be varied independently. This would
give spread at least nine by
[ordinary spread](disjoint_core.md#a-strict-spread-threshold),
impossible.

Hence \(G-v=T\). Every nonbridge block in this chain
would be rigid with each internal bivalent adjacent to
\(v\), contrary to [the rigid-block lemma](apex_width_one.md#rigid-parts).
Thus \(T\) is a path. Every internal site sees \(v\),
as do both ends by 2-connectivity. Three successive
vertices give a square using \(v\), so \(G\) is a
triangle, inconsistent with spread four.

## The suffix through the moving input

Suppose \(N+P\le2D+6\). Write \(C\) for the longest
suffix after \(a\) of a simple route starting at \(z\),
passing through \(a\) in \(G\) and then reaching \(w\)
by an internal link. Thus \(C\ge2\).
We first show
\[
                         N+P\ge2D+C .                    \tag{2}
\]
Fix a route with this suffix. If its initial leg is
the edge \(za\), use \(D=1,N\ge1+C,P\ge2\).
If the leg uses a component off the three ports missing
\(w\), replace it by a longest transit of that component,
at least \(2D\). The suffix cannot enter the component
since it would have to return to \(a\) or \(z\).

Otherwise use the [actual route argument](strict_active.md#the-pieces-at-equality)
on this route, with the suffix counted at \(C\) instead
of two. In detail, inside the component with contacts
\(z,w,a\) use the union of \(z,w\) paths avoiding \(a\).
The leg has a final approach to \(a\) from a site \(v\)
in that union. Delete \(z\) from the union and take the
union \(J\) of \(v,w\) paths therein. Use the first site
\(u\) of \(J\) met on the leg and the initial piece up
to \(u\) of the cited argument. If that piece has three
contacts \(z,u,a\), the proper maxima \(Y,A\) from \(a\)
to \(z,u\) there sum to at least \(2D\). As in that
argument \(N\ge Y+C\) by retaining the actual suffix
and \(P\ge A+1\) by continuation in \(J\). The suffix
cannot use the piece internally since it has already
visited \(z,u\) before reaching \(a\).

In the two-contact or single-edge case the initial and
final pieces have minima \(r,q\) and maxima at least
\(2r-1,2q-1\), respectively. With \(t\) the distance
between \(u,v\) in \(J-w\), the same three route bounds
give
\[
       D\le r+t+q,\quad P\ge2q+t,\quad N\ge D+r-1+C .
\]
Indeed the last bound varies just the initial piece,
keeping at least \(D-r\) more before the suffix. Thus
\(N+P\ge2D+C+q-1\), proving (2).

Consequently \(C\le6\). By the fan construction all
links are direct and every neighbor of \(w\) has
distance at most \(C-1\) from \(a\) in \(G-z\).

## Approaches to the proper paths

Let \(S\) be the union of the simple \(a,w\) paths
avoiding \(z\) in the interval. Each neighbor of \(w\)
belongs to \(S\) since \(G-z\) is connected. Every
component off \(S\) after deleting \(z\) attaches to
\(S\) at one site different from \(w\) by the block
chain. It also sees \(z\) by 2-connectivity of \(G\).
Call the component with its two contacts and incident
edges an approach from \(z\) to \(S\). Also allow every
edge from \(z\) to \(S\) as a direct approach.

At any approach site \(v\) let \(k\) be its distance
from \(a\) in \(G-z\). Following an \(a,w\) path in
\(S\) through \(v\) costs at least \(k\) up to \(v\),
then at least \(k-(C-1)\) to the final neighbor of
\(w\), and one further edge. Thus
\[
                             P\ge2k-C+2 .               \tag{3}
\]
If any approach is direct then \(k\ge D-1\) at that
site. Thus \(P\ge2D-C\) and \(N\le C+6\le12\). The
one-spare comparison above gives
\(\widehat N+P\ge2D+3+7/2\), with the exterior
two-edge path impossible.

Suppose all approaches are nonedges. Follow the
chosen route with suffix \(C\) from \(z\) to its
first site \(v\) in \(S\), possibly \(a\). Its
approach has minimum \(q\) with \(D\le k+q\) since
an \(a,v\) shortest path stays in \(S-w\). Indeed
an excursion off that union in \(G-z\) would revisit
its single attachment. Replacing the approach by a
longest choice is allowed since the route cannot
reenter its interior. Thus
\[
      N\ge2q+k+C\ge2D-k+C,\qquad P\le k+6-C .
\]
Together with (3) this gives \(k\le4\).

There is another approach to a distinct site of
\(S-w\). Otherwise deleting the one attachment
would disconnect \(z\) from the rest of \(S-w\)
in \(G\), contradicting 2-connectivity. Take
disjoint links in \(S\) from \(a,w\) to the two
sites in some order, allowing trivial links. These
exist by 2-connectivity of \(S+aw\), since the
added edge cannot be used when both ends are
occupied. The links total at least one because
neither site is \(w\). Join them using the two
approaches via \(z\). Their interiors are disjoint
and outside \(S\), and the second approach has
maximum at least fourteen. This gives
\[
               M\ge 2q+14+1\ge 2D-2k+15\ge2D+7 .
\]
This proves the last line of (1) including its
improvement.

## Charging the output

Put \(X=F_a,Y=F_w\) for the ordinary incoming maxima.
The [clean extensions](active_overlap.md#consequence-for-transport)
give \(Z'\le Z+D\) and
\[
 \widehat U'_w\ge X+\widehat M,\quad
 \widehat U'_z\ge Y+\widehat N,\quad
 \widehat F'_z\ge X+\widehat B,\quad
 \widehat F'_w\ge\max(Y,X+P).
\]
For each estimate use a fixed incoming witness and vary
only the interval path. Thus \(\widehat\Psi'\ge H_0+8\).
If the smaller charged clean maximum occurs at \(z\),
use the two estimates at \(z\) to give
\(\widehat\Phi'\ge H_0+7\). If it occurs at \(w\),
use \(Y\) with \(X+M\), or \(X+P\) with
\(Y+\widehat N\), giving the last gain of (1).
Taking the minimum of \(\widehat\Phi'\) and
\(\widehat\Psi'-1\) proves the general claim.

At a first step with no rung the incoming clean data
come from the two private arms. Thus \(H_0=\Sigma-2\)
where \(\Sigma\) is their total surplus. If either arm
is nonbare then \(\Sigma\ge1\) by the margin. Otherwise
the two bare arms give the exterior two-edge path.
In either case \(\widehat O'\ge5\), as required.

For an exterior two-edge path all the cases using
predecessor gains are impossible by the one-spare
comparison. Thus the gain of seven over ordinary
\(H_0\) holds with ordinary maxima. With
\(\lambda\ge3/7\), each predecessor gain is at least
three. In (1) the first two lines are unchanged and
the last gives at least \(2D+6\), still sufficient
at a first step with a nonbare arm.

In a serial block with \(b=2d+2\) neither end can
therefore start with an active interval. Indeed the
opposite first step gives at least zero by ordinary
[core transport](core_budget.md#adding-the-estimates),
and the budget is four. In a single block with
\(b=2d+4\), if neither extreme has a rung, at least
one end must begin with a disjoint interval, since
the budget is eight.
