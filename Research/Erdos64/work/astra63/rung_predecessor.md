# A bare terminal triangle with just the immediate predecessor missing

Use a 2-connected dyadic-free simple graph of order at most
the [one-defect minimum](detour_margin.md), with distinct
bivalent terminals \(s,t\) and all other degrees at least
three. Write \(D\) for the terminal distance. Assume the
maximum terminal length is \(B_*=2D+2\) and **only require**
that \(B_*-1\) be absent. Thus \(D\ge7\) by
[spread nine](disjoint_core.md#a-strict-spread-threshold).
Suppose deletion of the terminals leaves a connected graph
with [pruned core](core_detour.md) 2-connected and having
two disjoint mark pairs. Take a maximal pair chain.

Use [gap transport](gap_transport.md) with
\(E=\mathbb Z_{\ge0}\setminus\{1\}\) and half weight on
both sides. Thus for a nonempty finite length family \(L\)
the adjusted maximum is
\[
 \widehat L=\max L+{\bf1}_{\max L-1\in L}.
\]
It is the average of \(\max L\) and the least integer
\(h\) with \(h-L\subset E\). The same inclusion,
translation and joining proofs apply. In particular for
two compatible opposite families the adjusted maxima sum
to at most \(B_*\). We write \(F_i,U_i\) for adjusted
clean and unrestricted maxima, \(f_i\) for ordinary clean
minima and
\[
 Z=f_1+f_2,\quad H_0=F_1+F_2-2Z,\quad
 \Phi=\max U+\min F-2Z,\qquad \Psi=U_1+U_2-2Z,\qquad
 I=\max(\Phi,H_0+1),\qquad O=\min(\Phi,\Psi-1).
\]
At a common pair \(O_L+I_R\le4\), with pair resources
assigned to at most one side. Two inward bounds on \(O\)
through distinct [listed steps](core_budget.md#the-steps-and-the-numbers)
in their natural order also sum to at most four.

**Claim.** A bare terminal triangle at the extreme mark
pair is impossible under the following local assumptions.

* Every nonbare private arm or moving rail with minimum
  \(m\) has adjusted maximum at least \(2m+1\).
  Indeed its ordinary maximum is \(2m-1+\sigma\) with
  \(\sigma\ge1\) by the margin. If \(\sigma=1\) the
  [block count](rung_two_gaps.md#a-unit-rung-with-two-nonbare-arms)
  gives a single strictly smaller block between two leaf
  edges, at the two-edge margin. The assumed bound follows
  if such a smaller block has its predecessor.
* An active or disjoint interval that is itself the first
  listed step at a mark pair gives \(O\ge2\). This is
  needed only at a distinct opposite first step.

The argument through a triangle followed by a bare move and
a disjoint interval uses neither assumption. It gives \(O>2\)
there using the absence of the predecessor in the original
terminal graph.

## The first gap

A pair component yields a rung of length at least fourteen
by the [ordinary bound](spare.md#replay-and-independent-checks).
The ordinary closure argument for
[long and mixed rungs](rung_two_gaps.md#long-rungs-and-mixed-arms)
excludes both long rungs and a unit rung with exactly one
bare arm. It uses no missing deficits. An extreme rung with
two nonbare arms gives \(O\ge H_0+1\ge3\).

Suppose \(s,u,b\) form a triangle with bare terminal arms.
As in the [parallel argument](bare_rung_parallel.md#moving-away-from-the-triangle),
a longest terminal path visits both \(u,b\), since an unused
one could be inserted at the start. They cannot occur
consecutively since the second could then be reached directly,
giving the predecessor. The later site therefore has at least
two neighbors outside the triangle. Both cannot have two,
since deleting \(s\) would then give a smaller graph with
only \(t\) bivalent. Name them so \(u\) is cubic. Every
longest terminal path begins \(s,u\) and visits \(b\) later.

The next step cannot be an immediate disjoint or active
interval, since each would require two further incidences
at both sites by the
[degree argument](repeat_rung.md#a-bare-triangle-forces-one-bare-move).
Hence there is a nonempty [private gap](paid_rails.md).
The rail at \(b\) cannot move. Otherwise, outside the
triangle the only access from the remaining graph to \(b\)
would be through the new end of its rail. A path starting
\(s,u\) could not visit \(b\) later and continue to \(t\)
without revisiting that new end. This also precludes
arriving at the opposite raw pair by private moves alone
because the mark pairs are disjoint.

At the next step write \(a,b\) for the pair. The rail
from \(u\) to \(a\) has minimum \(m\), maximum \(B\) and
length family \(L\). Here
\[
       f=(m+1,1),\qquad F=(1+\widehat L,3).
\]
Thus \(H_0=-1\) for a bare move and \(H_0\ge1\) for a
nonbare rail. The opposite \(I\) is always at least
minus one, even for raw arms alone, so \(O\le5\).

A long rung would give \(O\ge H_0+14\). A unit rung
closes a square through \(s,u\) for a bare move. In the
nonbare case \(B\ge14\). After a unit rung both unrestricted
maxima are at least \(1+B\), and both clean maxima at
least three. Thus
\[
       \Phi\ge B-2m,\qquad \Psi-1\ge 2B-2m-3,\qquad
       O+2(m-1)\ge B-2.
\]
But the short approaches via \(b\) now have lengths two
and one. They can follow or precede opposite clean paths,
so \(3+Z_R\ge2D\). In the joining calculation this gives
\(O+I_R+2(m-1)\le4\), since \(Z=m+2\). This contradicts
\(B\ge14\).

Thus an interval follows. A nonbare rail gives \(O'\ge3\)
for a disjoint step by \(O'\ge H_0+2\), and \(O'\ge4\)
for an active one by
[strict active transport](strict_active.md). A bare move
followed by an active step gives \(O'\ge6\), since the
exterior two-edge path \(a,u,b\) permits the
[seven-unit ordinary interval gain](fork_active.md#charging-the-output).
These comparisons extend whole adjusted clean input families
by fixed ordinary interval routes.

## A bare move and a disjoint interval

We have \(m=1\). Let \(J\) be the disjoint interval on
inputs \(a,b\), exits \(x,w\), omitting resources of both
pairs. Write \(f=f_x,\ p=f_w,\ F,U,Z\) for the output data,
so \(Z=f+p\). The two input minima \(m_a,m_b\) are
\(2,1\), and their clean charges are \(2,3\). Every proper
channel from \(i\) to \(j\), avoiding all other ports,
of length \(q\) gives two consecutive clean lengths
\(m_i+q,m_i+q+1\). The longer approach at \(a\) visits
\(b\), allowed since the channel avoids it.

Every \(a,b\) path in \(J\) costs at least three, by the
absence of \(ab\) and square exclusion through \(u\).
A shortest clean approach to an exit uses a proper
channel, since on a visit to the other input one could
shorten by taking its own short approach. In particular
\[
            F_j\ge m_i+q+2,\qquad F_j\ge f_j+2 .           \tag{1}
\]
By [complementary charts](chart_ports.md),
\[
            U_x\ge f+2p-2,\qquad U_w\ge2f+p-2 .           \tag{2}
\]
Indeed for either traversal order \(x,i,w,j\) append
the clean approach family at \(j\). The legs cost at
least \(f-m_i,p-m_i,p-m_j\), giving the displayed
bound in either labeling. Any excess in the three legs
can be retained. Apply the same argument at \(w\).

### The short-prefix obstruction

The whole prefix \(P\) consisting of the triangle, \(ua\)
and \(J\) is 2-connected. The charts connect all ports
and the cap is connected, hence \(J\) is connected.
After any interval deletion every component reaches
a surviving input by the
[interval properties](critical_first_bias.md). Deleting
\(s\) or \(u\) leaves the remaining vertices connected
via \(J\). All four ports have at least two interval
neighbors by the charts. Thus only \(s,x,w\) can be
bivalent in \(P\), and \(b\) has degree at least four.

If either **ordinary** unrestricted maximum at the exits
is at most thirteen, apply the [one-spare theorem](spare.md)
to \(s\) and that exit. By degree at \(b\), only the two
order-eight masks remain. All three possible bivalents
are actual, and both unrestricted maxima have predecessors.
Both clean maxima have predecessors too, as follows.
Use the numbering of the masks in the theorem. The
degree-four vertex must be \(b\), and \(s\) has two
adjacent neighbors including \(b\), forcing the indicated
choice in each row.

| Mask | \(s,u,b,a\) | \(x,w\) up to exchange | Two longest clean lengths at \(x\) |
|---|---|---|---|
| 48641120 | \(2,3,7,4\) | \(0,1\) | \(6,5\) |
| 91311172 | \(0,3,7,6\) | \(1,2\) | \(5,4\) |

In the first row take \(2,7,3,4,5,6,0\), or omit \(7\).
The six edges already use all vertices except \(w\).
Interchanging \(0,1\) and \(5,6\) gives the other exit.
In the second row take \(0,3,7,4,5,1\), or omit \(3\).
After deleting \(2\), a six-edge path from \(0\) to \(1\)
would use all remaining sites. Then \(6\) must have path
neighbors \(3,1\), and \(4\) must have \(5,7\). This
would force \(5\) to use \(4,7\) as well, giving a cycle.
Interchange \(1,2\) and \(4,5\) for the other exit.

Every longest terminal path can be cut at an exit into
a prefix in \(P\) and a suffix on the other side. Indeed
it can change sides only once, since each change uses a
different exit and the endpoints are on opposite sides.
If the suffix visits the other exit use the clean prefix
family. Otherwise use the unrestricted family. Every member
of the indicated family can replace the prefix. Thus it
must attain the ordinary family maximum, and its immediate
predecessor gives terminal length \(B_*-1\), impossible.

Consequently both ordinary unrestricted maxima are at
least fourteen. In particular \(\Psi>3\), since otherwise
(2) gives \(Z\le7\) and \(U_x+U_w\le17\).

### Consequences of a small clean maximum

Suppose \(\Phi\le2\), naming \(x\) to minimize \(F\).
Write \(g=F_x-f,\ W=\max U\). By (1),(2),
\[
  2\le g\le4,\qquad
  W\le f+2p+2-g,\qquad f\le p+4-g,\qquad
  14\le W\le3p+6-2g.                                     \tag{3}
\]
In particular \(p\ge4,5,6\) at \(g=2,3,4\), respectively.
Every proper route to \(x\) from \(i=a,b\) has length in
\[
                   [f-m_i,\ f-m_i+g-2].                 \tag{4}
\]
Every traversal of order \(x,i,w,j\) has excess at most
\(4-g\le2\) in (2).

Use the [trimmed chain](unprotected_input.md#the-trimmed-chain)
\(H\) of \(a,b\) paths in \(J-w\). It contains \(x\)
by the other chart. A contact from \(H\) to \(w\) is an
edge or a transit through a component discarded from the
chain. Such a component attaches at a single chain site
and also meets \(w\). Its transit has spread at least nine
by the ordinary two-contact bound. Thus any contact used
on a traversal \(x,i,w,j\) is direct, since a nonedge
could be varied independently.

If \(H\) has two leaf interiors missing \(x\), use the
[two-leaf construction](weighted_first.md#two-leaf-blocks-away-from-the-chosen-exit).
Each leaf interior has a contact by the deletion property,
and each such contact can occur on a traversal, so all
are direct. The end block at \(b\) has spread at most
\(g-2\) between its junction and \(b\), by fixing an
approach to the junction from \(x\) in (4). Every other
bivalent of that block sees \(w\) directly by degree.
A bridge gives \(bw\), hence \(p\le2\). For a nonbridge
the [width-three table](apex_width_three.md) applies.
At spread zero no such block exists. At spread one a
triangle gives \(p\le3\). At spread two only types A,C
occur, and in each \(b\) has distance at most two in
the block to a site seeing \(w\). Thus \(p\le4\) in the
last case. All contradict (3).

In every remaining case some \(x\)-to-input path in \(H\)
visits both inputs. In a single block either order occurs
by a two-fan. Otherwise \(x\) lies in a leaf interior with
one input, and a fan there through that input continues
from its junction to the other. The leg between inputs
has length at least three.

* An order \(x,b,a\) gives an actual clean length at
  least \((f-1)+3+2=f+4\). Thus \(g=4\), the inter-input
  leg costs exactly three, and \(f+4\) occurs.
* An order \(x,a,b\) gives consecutive clean lengths
  with larger at least \((f-2)+3+2=f+3\), by the two
  approaches at \(b\). Thus again \(g=4\) and the leg
  costs exactly three. Now \(f+3\) occurs.

The two orders together would give adjusted clean maximum
at least \(f+5\). Hence only the multiple-block case can
remain. The far leaf from \(x\) has rigid junction-to-input
length at most two, since fixing the initial path through
the near input and up to the far junction leaves an
inter-input leg always of total length three. The far leaf
must be a bridge. Two internally disjoint routes of equal
length at most two would contradict simplicity or give
a square. Its input therefore has a contact to \(w\) by
interval degree. Such a contact can replace the corresponding
channel of a traversal \(x,i,w,j\), since its private
interior can be used only between that input and \(w\).
It is direct, giving \(p\le3\), impossible.

This proves \(\Phi>2\) and hence \(O>2\).

## Joining and possible shared intervals

We have obtained \(O>2\) through the first interval after
the triangle. If the opposite end has an extreme rung with
two nonbare arms it gives at least three. Otherwise use the
same argument from an opposite bare triangle or the assumed
first-interval bound at a side without a rung. Distinct steps
would exceed the budget. We need only check when the same
interval is used, possibly with just the two raw arms opposite.

Just before that interval, the two sides have the following
possible data.

* A triangle and a bare move have \(H_0=-1,\ Z=3\).
* A triangle and a nonbare rail have \(H_0\ge1\).
* Two raw arms have \(H_0=-2,\ Z=2\) when both bare,
  \(H_0\ge0\) when mixed, and \(H_0\ge2\) when both
  nonbare.

At a shared active interval a triangle with a bare move
already gives \(O\ge6\), impossible against \(I\ge-1\).
A triangle with a nonbare rail gives \(O\ge4\), impossible
against \(I\ge H_0+1\ge1\) unless both raw opposite arms
are bare. In that case those arms give an exterior two-edge
path, so the same seven-unit gain from that end gives
\(O\ge5\), impossible against the nonbare approach.

At a shared disjoint step let \(P_1,P_2\) be the two
matching sums of proper minima, \(A=\min(P_1,P_2)\),
and \(G\) the larger matching sum of unrestricted maxima.
The [matching join](rung_two_gaps.md#joining-and-the-shared-step-cases)
and [small matching](small_matching.md) give
\[
  4\ge H_L+H_R+G-2A,\qquad
  G-2A\ge\max(4,P_1,P_2),\qquad A\ge2D-Z_L-Z_R ,
\]
where \(H_L,H_R\) denote the two incoming \(H_0\)'s.
In particular \(H_L+H_R\le0\), excluding two nonbare raw
arms opposite. Each side now has some input with minimum one.
A proper channel between these inputs costs at least \(D-2\),
so \(\max(P_1,P_2)\ge D-1\ge6\). Thus \(H_L+H_R\le-2\).
This requires a bare triangle and bare move opposite another
such approach or two bare raw arms. Then \(H_L+H_R\ge-3\)
and \(A\ge2D-6\ge8\), again impossible. This completes the
exclusion.
