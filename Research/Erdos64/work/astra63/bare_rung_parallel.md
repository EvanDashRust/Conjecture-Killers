# A bare terminal triangle with missing deficits one and four

Work in a 2-connected dyadic-free simple block of order at
most the [one-defect minimum](detour_margin.md), with two
bivalent ports \(s,t\), all other degrees at least three,
port distance \(D\), and longest port path \(2D+2\).
Suppose neither deficit one nor deficit four is present.
Thus \(D\ge7\) by [spread nine](disjoint_core.md#a-strict-spread-threshold).
Assume the [pruned core](core_detour.md#core-and-arms) is
2-connected with disjoint mark pairs and an interior
separating pair. Use any maximal pair chain.

Use [gap transport](gap_transport.md) with
\[
 E=\mathbb Z_{\ge0}\setminus\{1,4\},\qquad
 \widehat L=\tfrac12(\max L+\min\{j:j-L\subset E\})
\]
on each nonempty length family \(L\). Its translation,
inclusion and join proofs apply unchanged. In particular
a consecutive pair has charge equal to its larger member
plus one, and three consecutive values have charge equal
to the largest plus \(5/2\). Write \(F_i,U_i\) for these
charges on clean and unrestricted families, \(f_i\) for
ordinary clean minima, and use
\[
 Z=\sum f_i,\quad H_0=\sum F_i-2Z,\quad
 \Phi=\max U+\min F-2Z,\quad\Psi=\sum U_i-2Z,\quad
 I=\max(\Phi,H_0+1),\quad O=\min(\Phi,\Psi-1).
\]
Any two inward estimates using disjoint listed steps,
one from either end, have sum at most four, by transport.
At the same pair one may join \(O\) against the opposite
\(I\), using resources at the pair on at most one side.

**Claim.** A bare triangle at a port is impossible under
the following local assumptions.

* Every nonbare private arm or moving rail of minimum \(m\)
  and maximum \(B=2m-1+\sigma\) has adjusted maximum at
  least \(2m+1\). In fact \(\sigma\ge1\) by the margin
  on its nonbridge blocks. Indeed with \(k\) such blocks
  there are at most \(k+1\) bridges and
  \(\sigma\ge2k-(k+1)+1=k\). If \(\sigma=1\), it has
  one such block of excess two with two leaf edges.
  Both block ports are bivalent since otherwise the
  block itself contradicts the definition of \(N\). Thus
  the extra unit follows whenever such a smaller block
  has a deficit one or four, since displacement one
  cannot avoid deficit one at the old maximum.
* At either extreme a long rung or a unit rung with mixed
  arms has been excluded. With two nonbare arms a rung
  gives \(O\ge H_0+1\ge3\) directly.
* A disjoint or active interval that is itself the first
  listed step at a port gives \(O\ge2\). This is used only
  for two distinct regions. All cases of a shared region
  are treated below without this assumption.

No stronger missing-deficit statement on a smaller block is
used. In particular the argument does not require deficit
two to be missing anywhere.

## Moving away from the triangle

Suppose \(s,u,b\) form the bare triangle, with \(u,b\)
the two marks. A longest port path must visit both corners.
Otherwise it could be lengthened by going through the
unused corner. The visits must be nonconsecutive by the
missing predecessor. Hence the later corner has at least
two neighbors outside the triangle. Both corners cannot
have this property since deleting \(s\) would leave only
\(t\) bivalent in a smaller graph. Name them so \(u\) is
cubic. Every longest port path starts \(s,u\), then
visits \(b\) later.

An immediate disjoint or active interval is impossible.
In a disjoint interval both marks have two further neighbors
by the [charts](chart_ports.md). In an active interval
the moving site has two incidences in the moving block,
and the stationary one has an internal link plus a further
incidence on the far side of the interval, since the
opposite open side reaches both exits and the stationary
site is not an opposite mark.
Thus there is a nonempty [private gap](paid_rails.md).
The rail at \(b\) cannot move in it. Otherwise the only
access from beyond the gap to \(b\) outside the triangle
would be through the other end of this private rail.
No simple path starting \(s,u\) could visit \(b\) later
and then continue to \(t\). This also rules out reaching
the opposite raw arms by private moves alone, since the
mark sets are disjoint.

Write \(a,b\) for the next pair at a listed step. The
rail from \(u\) to \(a\) has minimum \(m\) and maximum
\(B\). The clean data up to this pair satisfy
\[
 f_a=1+m,\qquad f_b=1,\qquad
 F_a=1+\widehat L,\qquad F_b=3 ,
\]
where \(L\) is its length family. Thus \(H_0=-1\)
for a bare rail, and \(H_0\ge1\) for a nonbare rail.
The latter has \(B\ge14\) by [the ordinary bound](spare.md#replay-and-independent-checks).

A long rung here would give \(O\ge H_0+14\), impossible
since the opposite \(I\) is at least minus one by
[ordinary transport](core_budget.md). A unit rung gives
a square through \(s,u\) for a bare rail. For a nonbare
rail, both unrestricted approaches to \(a,b\) have
charge at least \(1+B\), using the rung to reach \(b\).
Both clean charges are at least three. Across the rung
the two sites also have ordinary unrestricted short
approaches of lengths two and one via \(b\). Joining
these separately to opposite clean minima gives
\(3+Z_R\ge2D\). Thus the join proof with
\(O_L=\min(\Phi_L,\Psi_L-1)\) gains
\(2(Z_L-3)=2(m-1)\) in its lower bound. Indeed
only the two short joins are changed, and the opposite
paths there are clean. But
\[
 \Phi_L\ge B-2m,\qquad
 \Psi_L-1\ge2B-2m-3,\qquad
 O_L+2(m-1)\ge B-2>5 ,
\]
again impossible. Consequently the next step is an
interval, either active or disjoint.

## Charging the interval

For a nonbare rail the [step comparisons](gap_transport.md#verification)
give \(O'\ge H_0+2\ge3\) for a disjoint interval and
the [strict active comparisons](strict_active.md#prefixes)
give \(O'\ge H_0+3\ge4\) for an active one. These extend
whole clean families by fixed interval paths.

For a bare rail followed by an active interval, the path
\(a,u,b\) supplies an exterior two-edge return. Thus the
[active comparisons with ordinary interval lengths](fork_active.md#charging-the-output)
give \(O'\ge H_0+7=6\), by extending the charged prefix
families exactly as above. The remaining case is a bare
rail followed by a disjoint interval. We prove \(O'>2\).

### Bare move followed by a disjoint interval

Omit pair resources on both sides of this interval \(J\).
Use \(x,w\) for its exits, \(F,U,f,Z\) now for the output
data. Put \(f=f_x,p=f_w\). The input minima \(m_i\) at
\(i=a,b\) are two and one respectively, and the clean
charges are two and three. Every proper channel from
input \(i\) to exit \(j\) avoiding all other ports,
of length \(q\), gives consecutive clean lengths
\[
                  m_i+q,\qquad m_i+q+1 .
\]
Indeed the approach of length three to \(a\) uses \(b\),
permitted since the channel avoids it. Every path in \(J\)
between \(a,b\) costs at least three by the exterior
returns of lengths two and three and square exclusion.

By [complementary charts](chart_ports.md) we have
\[
             U_x\ge f+2p-2,\qquad U_w\ge 2f+p-2 .       \tag{1}
\]
For example use any traversal \(x,i,w,j\) where \(i,j\)
are the two different inputs. The three legs cost at
least \(f-m_i,p-m_i,p-m_j\). Append the clean input
family at \(j\), giving its charge two or three. In
either order the sum is at least \(f+2p-2\). Every
excess on these legs over their individual bounds can
be retained in (1).

If \(\Psi\le3\), (1) gives \(Z\le7\), so
\(U_x+U_w\le17\). At one exit the ordinary maximum
is at most eight. The prefix with the triangle,
\(ua\) and \(J\) is 2-connected and has only
\(s,x,w\) as possible bivalents. Indeed \(J\) is
connected by the charts and cap connectivity, all
four ports have at least two neighbors in \(J\)
by the charts, and every component after any one
interval deletion reaches a surviving input by the
[interval properties](critical_first_bias.md).
Deletion of \(s\) or \(u\) leaves the remaining
vertices connected via \(J\). Thus
[the spare classification](spare.md) applies.
The triangle row is too small. Every other row
gives \(f,p\le3\), since a shortest path via the
other exit would cost at least four. It also gives
both unrestricted maxima at least six with both
immediate predecessors. Hence \(U_x,U_w\ge8.5\),
contrary to \(\Psi\le3\) at \(Z\le6\).

Suppose \(\Phi\le2\), naming \(x\) to minimize \(F\).
Write \(g=F_x-f\). Then
\[
                 U_x\le f+2p+2-g,\qquad g\le4           \tag{2}
\]
by (1). Every clean path to \(x\) decomposes as an
approach to an input followed by a path within \(J\)
to \(x\) avoiding \(w\). Returning from \(J\) to
the prefix would exhaust both inputs. If the latter
path is not proper it passes through the other input.
When starting at \(a\) this gives length at least
\(2+3+f-1=f+4\). When starting at \(b\) one
gets two choices of consecutive lengths with
smaller at least \(1+3+f-2=f+2\). Thus a shortest
path uses a proper channel and \(f+1\) occurs.

Length \(f+2\) would now give three consecutive
values, with charge \(f+2+5/2\), contradicting (2).
Length \(f+4\) would cost at least \(f+5\) by
the pair with \(f\), and any larger value also
violates (2). Thus \(f+3\) cannot occur either,
since a proper channel or a start at \(b\) would
give a consecutive partner. We conclude that the
clean set is exactly \(\{f,f+1\}\). All \(x\)-to-input
paths in \(J-w\) therefore avoid the other input
and have length exactly \(f-m_i\) to their respective
input. Indeed a path through both could be read in
reverse from the last input with its shortest approach.

Trim \(J-w\) to the blocks supporting \(x,a,b\)
as in the [weighted argument](weighted_first.md#branches-after-removing-the-other-exit).
There must be two leaf blocks away from \(x\), one
for each input. Indeed a single block would allow
a path from \(x\) through both by a fan. A leaf
interior containing \(x\) would contain an input
by the separator property, giving such a path again
by a fan to its junction. Every remaining leaf
interior needs an input by trimming.

Each contact in these leaf interiors to \(w\) must
be direct. The [two-leaf construction](weighted_first.md#two-leaf-blocks-away-from-the-chosen-exit)
uses any chosen contact in a traversal \(x,i,w,j\).
Its leg excess in (1) is at most \(4-g\le2\) by
(2) since \(g=2\). A nonedge contact has spread
at least nine and can be varied independently.
Consequently each leaf block has all internal
bivalents off its mark and junction adjacent to
\(w\). The junction-to-mark lengths are rigid
by holding a prefix from \(x\) fixed. The
[rigid-block lemma](apex_width_one.md#rigid-parts)
forces both leaves to be bridges. Each leaf
interior has a contact, so both inputs see \(w\),
giving a square through \(u\). Thus \(\Phi>2\)
as well, proving \(O'>2\).

## Shared intervals and termination at the opposite arms

Starting at the bare triangle, we have obtained
\(O>2\) through its first interval. If the opposite
extreme has a rung with two nonbare arms it gives
\(O\ge3\), or \(I\ge3\) even without using the rung
at the same cut. Otherwise apply the same argument
at an opposite bare triangle, or use the assumed
first-step estimate at an opposite interval without
a rung. Distinct steps would exceed the budget.
It remains that the two intervals are the same,
allowing one side to be just the two raw arms.

On either side just before this shared interval put
\(\theta_i=F_i-2f_i,\ H=\sum_i\theta_i\). The
possible approaches are as follows.

* A triangle with a bare move gives \(f=(2,1)\),
  \(\theta=(-2,1)\), \(H=-1\).
* A triangle with a nonbare rail gives \(f=(m+1,1)\),
  \(\theta_a\ge\max(0,\sigma-2),\ \theta_b=1,\ H\ge1\).
* Direct arms give \(f_i\) equal to their own minima.
  A bare arm gives \(\theta_i=-1\), a nonbare one gives
  \(\theta_i\ge\max(1,\sigma_i-1)\).

For an active interval a triangle with a bare move
gave \(O\ge6\), impossible against \(I\ge-1\).
With a nonbare rail it gave \(O\ge4\), impossible
against another such approach or against direct arms
unless both are bare, since otherwise \(I\ge H+1\ge1\).
Two bare arms have an exterior two-edge path and
give \(O\ge5\) by the ordinary active inequalities,
again impossible.

Suppose it is disjoint. Use the proper minima \(m_{ij}\),
their matching sums \(p,q\), \(A=\min(p,q)\) and the
larger matching sum of ordinary unrestricted maxima \(G\).
By [small matching](small_matching.md) and the charts,
\[
 G-2A\ge\max(4,p,q),\qquad
 2D\le Z_L+Z_R+A,\qquad
 4\ge H_L+H_R+G-2A .
\]
The short joins use the matching of proper minima.
For the long joins take separately each unrestricted
path of the maximizing matching, using the two
corresponding clean families. Each combination is
simple and their charges add to at most \(2D+2\)
minus that interval length by the opposite-family
inequality.

Two short approaches, meaning triangles with bare
moves or two direct bare arms, give
\(2D\le3+3+7=13\), since at least one is a
triangle. Two direct nonbare arms on one side would
give \(H_L+H_R\ge1\), impossible. In all remaining
cases \(H_L+H_R\ge-1\), since mixed direct arms
face a triangle. Thus \(p,q\le5\). Yet there is an
input of minimum one on either side. The matching
containing this pair costs at least \(D-2+1\ge6\),
since the two short approaches extend every proper
channel of that pair. This excludes the last shared
interval and completes the proof.
