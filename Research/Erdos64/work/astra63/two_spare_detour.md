# Detours with arbitrarily many extra bivalents

Use the [one-defect minimum](detour_margin.md) \(N\),
allowing infinity. Let \(X\) be finite, simple, undirected,
2-connected, of order below \(N\), and without a simple
cycle of length \(2^j\), \(j\ge2\). Take distinct
terminals \(s,t\) of arbitrary degrees. Let \(k\ge2\)
be the number of bivalents other than the terminals, called
spares. For the shortest and longest simple terminal lengths
\(d,b\), we have
\[
                  b\ge 2d-1-\lfloor 3k/4\rfloor .        \tag{1}
\]
In particular **four bivalents give \(b\ge2d-2\) for
each pair of them**. The hexagon with vertices \(0,\ldots,5\)
in order and chord \(02\) has \(d=3,b=4\) at \(1,4\),
showing sharpness. The other bivalents can be internal.
No degree cap is needed.

This is a computer-assisted result, using the [three-edge
theorem](full_third.md) for zero spares and the [factor
two theorem](spare_detour.md) for one spare, as well as
their local transport dependencies. The proof uses only
a sum of two separately chosen path lengths. It gives no
simultaneous disjointness assertion.

## Debiting the spares

Set
\[
 C(i)=\lfloor 3i/2\rfloor,\qquad
 L(i)=1+\lfloor3i/4\rfloor\quad(i\ge2),
\]
also using \(C(0)=0,C(1)=1\).
The sum of the \(C(i)\)'s on disjoint sets of spares
is at most \(C\) on their union. The function \(C\)
is strictly increasing. Suppose a violation with
\(b\le2d-L(k)-1\). Minimize \(k\), then order,
then size. Necessarily \(d\ge L(k)+1\).

In any private two-contact piece, as defined in
[the one-spare proof](spare_detour.md#the-single-loss-in-a-private-piece),
write \(m,B\) for its minimum and maximum and
\(\sigma=B-2m+1\). If it has \(i\) interior spares then
\[
                            \sigma\ge-C(i).
\]
Indeed in a nonbridge block with \(j\) interior spares,
counted off the two chain ends, the maximum minus twice
minimum is at least \(1-C(j)\). For \(j\ge2\) this
uses \(L(j)+1\le C(j)\) and minimality, since all pieces
used are on fewer vertices and the internal degrees of
a chain block are retained. For zero and one spare use the
stated dependencies. There is at most one more bridge
than nonbridge blocks plus one further bridge for each
spare between consecutive bridges. Such a spare was not
counted in any block. This proves the bound. A piece with
no spares and nonempty interior still gives \(\sigma\ge2\)
and spread at least nine, as before. A bare edge gives
zero surplus.

More generally, throughout the
[three-contact proof](three_port_sums.md) any two proper
maxima total at least twice any proper minimum minus \(C(i)\)
for \(i\) interior spares. The elementary comparisons use
one two-contact approach. The recursive case uses a subset
of the interior, and the last case uses two approaches with
disjoint interiors. This explains why the same charge
suffices.

## Reduction to the separator chain

If deleting \(s,t\) disconnects \(X\), some component
has at most \(\lfloor k/2\rfloor\) spares. It sees both
terminals and the two-contact estimate through it gives
\[
 b\ge2d-1-C(\lfloor k/2\rfloor)\ge2d-L(k),
\]
impossible. Thus use [arm pruning](core_detour.md#core-and-arms),
retaining each private arm with all its physical edges.
The hypotheses needed there are just 2-connectivity and
connectedness after deleting the terminals. For arms
at \(i\in L,j\in R\), with minima \(a_i,b_j\) and
surpluses \(\sigma_i,\tau_j\), every simple \(i,j\)
length \(h\) in the core satisfies
\[
 z_{ij}=d-a_i-b_j,\qquad
 z_{ij}\le h\le2z_{ij}+c-\sigma_i-\tau_j ,
 \quad c=1-L(k).
\]
The essential arithmetic is \(2c+C(k)\le1\).
For a common mark \(x\), \(z_{xx}\le0\).
Two such marks \(x,y\) are impossible by applying the
upper estimate in both directions to a positive path
between them, giving \(2h\le2c+C(k)\).
With just one common mark \(x\), take the two orders
\(x,i,j\) and \(x,j,i\) as in
[the one-spare proof](spare_detour.md#pruning-and-the-common-marks),
using the surviving marks in a leaf interior away from
\(x\), or in the single block. The lengths total at least
\(2z_{ij}+2\) and at most
\(2(z_{ij}+z_{xx})+2c+C(k)\), again impossible.

If the core has a cutvertex or lacks an interior separating
pair, [the same four-port comparison](spare_detour.md#the-interior-pair)
would force the larger matching sum of proper minima at
most \(2c+C(k)\), though it is at least two. Therefore
the core is 2-connected with disjoint sides and an interior
separating pair. Each mark on a side of size at least
three has core degree two, by deleting its arm exactly as
there. That comparison retains 2-connectivity, never
increases the spare count and preserves the claimed
violation even if the count falls, by monotonicity and
the stronger results with at most one spare.

## Transport at cost \(C(i)\)

Use the [maximal chain and listed steps](core_budget.md#the-steps-and-the-numbers)
with an interior pair, and \(H,\Phi,\Psi,I,O\) of
[the one-spare calculation](spare_detour.md#budget-and-ordinary-approaches).
At a pair the physical join gives
\[
                          O_L+I_R\le2(b-2d).
\]
Only spares in piece interiors are charged. In particular
in private gaps take each moving rail as a whole between
listed steps. This includes any spare introduced then
dropped within that gap. A spare serving only as an endpoint
need not be charged. The interiors used by the listed
steps, gaps and raw arms are disjoint, by the open sides
of the chain. An interior spare does not change the
[interval geometry](disjoint_core.md#the-intervals)
or [overlap geometry](overlap_run.md#geometry-of-an-overlap),
since the connectivity tests there do not use its degree.

For a gap with \(i\) spares, [rail transport](paid_rails.md)
gives \(I'\ge O-C(i)\), since the sum of the actual rail
surpluses is at least \(-C(i)\). Its check
\(2B-2m\ge\sigma\) just uses \(B\ge1\). A rung
still gives \(O'\ge I\).

For an active or disjoint interval with \(i\) spares put
\(C=C(i)\). We claim \(O'\ge I-C\). At \(C=0\)
this is [ordinary transport](core_budget.md#the-cost-of-one-step).
The active case follows as in
[one-loss transport](spare_detour.md#transport-across-an-interval-containing-the-spare).
In the [active notation](active_overlap.md) the two
through-route inequalities \(M,N\ge D+2\) are unchanged.
The comparisons \(M+Q,N+P\ge2D+2-C\) follow with
total loss at most \(C\), since the initial and final
two-contact pieces have disjoint interiors. Likewise
\(\min(B,Q)+\min(B,P)\ge2D-C\) by the three-contact
bounds. Thus \(\Phi'\ge\max(\Phi-C,H+2-C)\) and
\(\Psi'\ge\max(\Phi+2-C,H+4)\).

For a disjoint interval with \(C>0\) the
[prescribed-input bound](unprotected_input.md) becomes
\(2A+1-C\). Indeed assuming the left side at most
\(2A-C\) gives \(R_{ad}\le u-C\) in that proof,
so \(u-r\ge C\). Its trimmed-chain argument through
the sum \(R_{ac}+M_{bd}\) gives at least \(2A\)
since \(1+T-2k\ge-C\) there. Prescribing in each
direction as before yields \(\Psi'\ge\Phi+1-C\)
and \(\Phi'\ge H+1-C\). The complementary chart
estimate \(\Psi'\ge H+3\) still holds by square
exclusion. For the remaining inequality \(\Phi'\ge\Phi-C\)
we use the following general matching comparison.

### The matching comparison with several spares

In [the matching proof](unprotected_matching.md) one has
\[
                      \max(M+\ell,B)\ge2A-C.
\]
We specify the changes to the [one-loss version](spare_detour.md#transport-across-an-interval-containing-the-spare).
Every loss below refers to the \(C\)-value on the
interior of the indicated contact or component. Whenever
losses are added in one comparison those interiors are
disjoint.

Assume \(M+\ell,B\le2A-C-1\). The lower bounds on
\(p,r\) in the short-type argument are now
\(\ell+C+1+|u+q-p-r|\). The substitution at \(d\)
gains at least \(r-\ell-C\), still impossible. For
disjoint approaches, use \(P+Q\ge2q-C\) to obtain
\[
 s_v+t_v\le2u-2\delta-C-2,\qquad
 Q\le q-h-\delta-C-1,\qquad P\ge q+h+\delta+1,
\]
the last two for an internal attachment with approach
length \(h\). Thus the same strict estimate \(L_{bc}>A\)
follows, and likewise on reflection. At two end attachments
\(\delta\ge u-1-C\) gives
\(s_v+t_v\le\min(C,2u-C-2)\le u-1\), impossible.
With just one end attachment \(\delta\ge l-1-C\)
in the multiblock case gives
\[
 s_w+t_w\le\min(2u-2l+C,2u-C-2)\le2u-l-1
\]
against the same lower bound \(2u-l+2\).

With one block and one mixed component the restrictions
on marked sites and the \(v,d,b\) traversal persist.
In the bypass comparison the three-contact piece and bypass
give \(2M\ge2(p+r+u+q)-2\ell-1-C\), a contradiction.
For a clean approach inside a three-contact component, the
loss in \(X_0+Y_0\ge2u\) concerns only that component,
disjoint from the mixed component used for \(P+Q\).
Thus \(X_0+Y_0+P+Q\ge2u+2q-C\). If all approaches
are marked, use the weakened bypass comparison again.

In the final case with no three-contact component in
the short block, the same bypass comparison applies for a
marked component, and when \(x+y\ge u+1\) the summed
bounds on \(X_0,Y_0,P,Q\) lose at most \(C\).
Otherwise \(x+y=u\ge2\). In the contact variation at
\(d\), the bypass and both contacts give
\[
 M\ge2u-1-C+r+q+k_1+k_2-2 .
\]
The assumed upper bound on \(M+\ell\) cancels the loss
and gives the original \(k_1+k_2\le p-\ell-u+2\).
Thus the last estimate there and its reflection still work
since \(\ell\ge u\ge2\). This completes the matching
comparison. The [two prefix extensions](transition.md#the-quantity-to-carry)
therefore give \(\Phi'\ge\Phi-C\), proving the
transport claim.

## The first step

At a two-mark end the raw arms with \(i\) spares give
\(I\ge H+1\ge-1-C(i)\). A first listed step follows
without any preceding private gap by
[core connectivity](core_budget.md#the-steps-and-the-numbers).
So after the first step \(O\ge-1-C\), now taking
\(C\) on the total of the arms and that step.

For a larger end include the arms and the first region,
omitting pair resources. Again let \(C\) count their
total charge. We show \(O\ge-1-C\). The ordinary
case follows as in [the one-spare proof](spare_detour.md#budget-and-ordinary-approaches).
If both exits are marks, an inter-exit route of length
at least two gives \(\Psi\ge2-C\), \(\Phi\ge-C\).
With just one marked exit \(a\), use the
[block-path comparison](high_shared_end.md#one-marked-exit).
The two arm surpluses and the link surplus \(\lambda\)
sum to at least \(-C\), and \(\lambda\ge1-q\)
since the maximum link length is at least its minimum
\(q\). Thus \(U_w+F_a\ge2Z+1-C\) and
\(U_w+F_w\ge2Z-C\), sufficient.

For a disjoint first pair assume \(C>0\). The selected
charts give \(\Psi\ge1-C\) by
[the same matching argument](spare_detour.md#a-larger-end-containing-the-spare).
Suppose \(\Phi\le-2-C\). For \(x\) minimizing the
clean maximum and two distinct marks \(c,d\), write
\(S=\sigma_c+\sigma_d,\ z_i=f_x-a_i,\ p_i=f_w-a_i\).
Use \(S_i\) for the maximum \(x,i\) length avoiding
\(w\). The two traversal comparisons become
\[
 S_d\le z_c-C-S\quad(x,d,w,c),\qquad
 S_c\le p_d-C-S-e'\quad(w,c,x,d),
\]
where \(e'\) is the excess of the first channel over
\(p_c\) in the second traversal. Use the same trimmed
graph as in [the weighted argument](weighted_first.md).
One block is impossible since \(S_d\ge z_c+1\).
With two leaves, one containing \(x\) in its interior,
the two available orders and opposite-leaf link give
\[
 a_c-a_d\le-C-S,\qquad
 a_d-a_c\le-C-S-t-\lambda ,
\]
impossible since \(t\ge2,\ S+\lambda\ge-C\).

If two leaf interiors miss \(x\), arbitrary marks
\(c,d\) in them give both \(x,d,w,c\) and \(x,c,w,d\).
Consequently \(S=-C,\ a_c=a_d=m\) and
\(S_c=S_d=f_x-m\). All spares must be in these
two arms. Both surpluses are nonpositive since the
other alone is at least \(-C\). Equality in the
traversal bounds also forces
\[
                  F_x=f_x+m-1+\sigma_d\le f_x+m-1 .
\]
Indeed the actual clean maximum was bounded below in that
calculation by the longest arm at \(d\) plus \(S_d\).
A third leaf away from \(x\) is impossible since the
arms from every pair would contain all spares and
there is at least one spare. Every vertex of the
trimmed graph lies on an \(x,c\) or \(x,d\) path,
by the rooted block tree and 2-connectivity within its
nonbridge blocks. Hence another mark occurs earlier on
one of those paths, at a position \(h<f_x-m\).
Its minimum \(a\ge f_x-h>m\) forces an ordinary
nonbare arm. This gives
\(F_x\ge2a+1+h>f_x+m-1\), a contradiction.
This proves the larger-end estimate.

## Adding the charges

The first and last listed steps are distinct since the
chain contains an interior pair. Propagate from the left,
joining at the input to the last step against the
right estimate. All charged interiors are disjoint, so
\[
                   2(b-2d)\ge-2-C(k).
\]
As \(\lfloor C(k)/2\rfloor=\lfloor3k/4\rfloor\),
integrality contradicts the violation. This proves (1).

## The coefficient

For \(r\) a positive power of two take two parallel
chains between the terminals, each formed of \(r\) copies
of the hexagon with chord above, linked in series with one
edge between successive copies and one at each end. Enter
each at \(1\) and leave at \(4\). The two chains have
disjoint interiors. The resulting simple graph is
2-connected by the one-deletion test. Its terminals are
bivalent and each copy has two further bivalents, giving
\(k=4r\). A terminal path uses one chain, with length
between \(4r+1\) and \(5r+1\), attaining both bounds.
A simple cycle lies in a single copy or uses both chains.
In the second case its length is in \([8r+2,10r+2]\),
strictly between successive dyadics. A single copy has
only cycles of lengths three, five and six. Thus equality
occurs at \(k=4r\) whenever \(12r+2<N\). The construction
itself is dyadic-free at every indicated \(r\), regardless
of the order condition on the theorem.
