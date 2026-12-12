# No active step between two positive estimates

Use [the smallest critical subgraph](smallest_critical.md),
its disjoint-mark case and the [list of steps](core_budget.md).
Call a region central if, immediately before entering it
from **both** ends, the incoming \(I\) is at least one.
Include every available pair resource on its own side.
Positivity after a step means \(O\ge1\), and after a gap
means \(I\ge1\). Each propagates to the next such test.
Only regions between pairs are tested for centrality.

**Theorem.** There is no central region. In particular
the rigid alternative of the [active comparison](critical_active.md)
cannot occur between two positive incoming estimates.

## Clean sums at a gap

Write \(H_0=F_1+F_2-2Z\), where \(Z=f_1+f_2\) as in
[transport](full_transport.md). Normalize each long
length by subtracting \(Z\) at its own pair. At a rung
\(H_0\) is unchanged. At a gap with just one moving
rail, write \(a\) for its input and \(w\) for the
stationary site. In normalized lengths
\[
               H'_0\ge F_a+U_w-1+\sigma\ge H_0-1 .
\]
Indeed use the moving clean path extended along its rail,
and the unrestricted path to the stationary site, now
clean. Here \(\sigma\) is the moving surplus in the
[rail proof](paid_rails.md). If both rails move,
\(H'_0\ge\Psi-2+\sum\sigma\) since both unrestricted
paths extend cleanly. These hold also from the two
initial arms when applicable.

Assume a central region exists. It must be active by
[disjoint exclusion](critical_interior.md). There is a
positive estimate coming from the opposite end throughout
the approach to it, including after transporting through
it. Hence on this approach every \(O\) after a step and
\(I\) before a step is at most one by joining. Explicitly,
an \(O\) pairs against the opposite \(I\) after its gap,
and an \(I\) against the opposite \(O\) after its step.
All are at least minus one from the end bounds. Thus
a rung of length at least eleven requires \(H_0\le-10\)
by the rung estimate. Every other rung is a unit edge.

On any segment carrying positivity, every intervening gap
has only bare moves by the positive surplus of every other
moving rail. Three consecutive unit rungs separated only by
such gaps are impossible. Between two successive rungs
there must be movement. Both rails moving gives a square.
One move gives a triangle on the two rungs, and a second
such gap gives another triangle sharing the middle rung,
again a square. Sites introduced along the rails are fresh
by the chain ordering.

Here is a useful consequence. Starting with \(H_0\ge-6\)
on a positive stretch of only rungs and gaps, the sum
cannot fall below \(-9\). Up to a possible first long
rung there are at most two unit rungs and at most three
gaps, each losing at most one, so that long rung is
impossible as well.

## The first central region seen from the left

Write \(a,w\) for its input with \(w\) stationary,
and \(z,w\) for its output. Use \(D,P,Q\) from
[the rigid reduction](critical_active.md). Both \(P,Q\)
are at least twelve by a nonedge link from an internal
site of the moving block. Write \(h\) for the normalized
unrestricted maximum on either side. At the input,
\[
       U_a=h,\quad F_a=1-h,\quad U_w\le h+D-Q,
                    \qquad F_w\le h-P .                    \tag{1}
\]
For the last two bounds use, separately, a proper route of
length \(Q\) from \(w\) to \(z\) and an unrestricted
one of length at least \(D+P\), with the opposite clean
maximum \(1-h\) at \(z\). Thus \(H_0\le1-P\le-11\).
In particular \(h\) is attained at \(a\) alone.

There must be a preceding region. Otherwise we start at
two arms with \(H_0\ge-2\). At most two nonbare rail
moves are possible in total since each adds at least one
in transport from a lower bound of minus one to an upper
bound of one. Thus up to a first long rung or the central
region there are at most six unit rungs, in at most three
groups of at most two separated by gaps containing nonbare
moves. There are at most seven gaps. Each loses at most
one or resets \(H_0\) to at least minus two, since
\(\Psi\ge O+1\ge0\). No initial gap precedes a rung
at a two-mark end. Neither required negative sum is
possible.

Consider the last preceding region. If active, its incoming
\(I\) from the left is nonpositive by the choice of the
first central region. Its incoming \(H_0\le-2\) by
the three-unit active gain and outgoing \(O\le1\).
The incoming normalized clean maxima are both at least
minus one. Indeed if this is the first region use
[the local alternatives](critical_general.md#reaching-a-first-region),
case 3. Otherwise only the [exceptional prefix](critical_chain.md)
can have failed positivity, and no following bare move
is possible since one would give \(H_0\ge-1\).
Write \(D_0,B_0,P_0\) for the moving minimum, moving
maximum and proper maximum from its moving input to the
stationary site. Its outgoing clean sum is at least
\[
                 -2+B_0+P_0-2D_0\ge-2
\]
by extending the moving clean path separately to each
output. Its outgoing estimate is positive. This cannot
lead to (1) through the intervening rungs and gaps.

If it is a disjoint step it must be the first region
from the left by [the terminal bound](critical_chain.md),
since the central step lies to its right. If it gives the
exceptional zero estimate then \(H_0=-2\) there.
The preceding elementary count of at most seven gaps still
applies from this starting point. In fact the bound on
nonbare moves is now one and the first gap may precede a
rung. Thus again (1) is impossible.

## A larger end sharing marks with its first pair

This case also gives \(H_0\ge-6\) after the region.
If both exits are marks the two arms give \(H_0\ge-2\).
Suppose just one is a mark. Temporarily use the names
\(a,w\) of [the shared first exit](weighted_shared_end.md),
with \(a\) marked, and its notation \(q,Q,r,i,c\) for the
outermost block comparison. Use unnormalized lengths here.
The two clean paths from arm \(i\) in that comparison give
\[
         F_a+F_w\ge4a_i+Q+2r\ge2f_w+1 .
\]
This suffices if arm \(a\) is bare. If nonbare, its
surplus \(\sigma_a\) is at least one. We have
\[
 \begin{aligned}
 U_w+F_a-2Z&\ge 1+\sigma_a+\sigma_i+(Q-2q+1),\\
 U_w+F_w-2Z&\ge 2q-2+\sigma_a+\sigma_i+2(Q-2q+1).
 \end{aligned}
\]
Since \(O\le1\), either the first left side is at most
two (including the possibility \(\Psi\le2\)), or the
second is at most one. In either case equality is
necessary in the corresponding comparison, with
\(\sigma_a=1,\sigma_i=0\), for every outermost mark.
Thus in the path supplying \(U_w\) via the arm at \(a\),
the route back from \(i\) to \(a\) takes just two edges
through the block junction, which must be \(c\). As in
[the equality proof](weighted_shared_end.md#why-equality-cannot-survive),
every mark other than \(a\) is then in an outermost block
off \(c\). Indeed no deeper marked block can have junction
\(c\), and if \(c\) were marked it would have just one
forward neighbor by the degree of a mark, contradicting
the absence of a single blocker. Two bare marks adjacent
to \(c\) give a square through the original left terminal.
This finishes the shared case.

## The preceding region without shared marks

Only a larger end disjoint from its nearest pair or a
disjoint first step remains. It gives \(O=1\), and its
outgoing \(H_0\) must be below minus six. In a disjoint
step the incoming \(H_0\ge-2\) by the first-region
alternatives since its incoming \(I\le0\). We claim that
at the output \(\Psi\ge3\). Otherwise, using \(A\) for
the minimum matching sum of the step or of a selected
quartet at a larger end, the complementary charts give
\[
            2\ge\Psi\ge -2+3A-2A,\qquad
            H_0^{\rm out}\ge -2+A-2A\ge-6 .
\]
For the latter use a proper matching. At a larger end
the two chosen maximum arms total at least twice the sum
of their minima minus two. The short output sum is at
most the sum of their minima plus \(A\). Thus the same
calculation applies with unselected marks retained.

In particular \(\Phi=1\). The [first-exit estimates](critical_first_bias.md)
apply for **each** output \(x\) minimizing the clean
maximum, with \(w\) denoting the other output. For a
two-mark end they cover \(H_0^{\rm in}\ge-1\) and all
the bare configurations when \(H_0^{\rm in}=-2\).
In normalized lengths they give
\[
               f_w-f_x\le3,\qquad U_w+F_x\ge-5 .           \tag{2}
\]
A rung at this output cannot change the clean data, and
can only improve the latter lower bound. In particular
\(\Psi\ge3\) and \(\Phi=1\) persist if there is such
a rung.

There cannot now be a nonempty gap before the central
step. Take the first. Both rails moving give \(H'_0\ge1\).
For one bare move on rail \(x\), if \(U_w\) was a
maximum then \(H'_0\ge\Phi-1=0\). Otherwise \(U_x\)
was the maximum. Its extension is still at least \(U_x\)
after normalization. The clean maxima at the new pair
are at least \(F_x,U_w-1\), respectively. Since
\(U_x+U_w-1\ge2\) but \(I'\le1\), we must have
\(U_x+F_x=1\). Thus \(x\) was a minimizer, and
\(H'_0\ge-6\) by (2). All cases contradict the bound
needed in (1), even with further intervening rungs and
gaps.

It follows that (2) holds at the input to this first
central step with \(x=a\) by (1). Hence
\[
                     f_w-f_a\le3,\qquad Q-D\le6 .          \tag{3}
\]

## Following the stationary site

All regions between the first and last central ones are
central by propagation in the two directions. Thus they
are all active. We show that the stationary site never
changes.

Immediately after one such active step, use \(z,w\) for
the new pair. We need the following argument only if a
further central region follows. The short sum increases
by at most \(D\). The moving unrestricted and clean
maxima extend by \(D\), and the clean path at \(a\)
can reach \(w\) properly by \(P\) or without restriction
by \(M\ge D+Q\). Thus, in normalized lengths,
\[
       U_z\ge h,\quad F_z\ge1-h,\quad
       F_w\ge 1-h+P-D>1-h,\quad U_w\ge 1-h+Q .
\]
The normalized \(\Psi\ge1+Q\), so \(O\le1\) forces
\(U_z=h,\ F_z=1-h,\ U_w\le h\). The short sum
must grow by exactly \(D\), since a smaller increase
would improve both moving estimates. The stationary
clean short path can be kept, and the moving one extended
by \(D\), so the respective changes are zero and \(D\).

Follow the pair through rungs and gaps until the next
central step. Across this stretch the clean sum is
always below minus six by the gap bound and the need
for (1) at the next central step. Keep naming the
successor of the moving site \(z\). We maintain
\[
      U_z=h,\quad F_z=1-h,\quad F_w>1-h,\quad
      U_w\le h,\quad \Psi\ge3 .
\]
A rung preserves this, since the clean data stay fixed
and \(O\le1\) with \(\Psi\ge3\). A gap with both
rails moving is impossible by the clean sum. A single
move of \(w\) would give \(H'_0\ge\Phi-1=0\).
Thus only \(z\) can move, by a bare edge. The new clean
data are at least \(1-h,U_w-1\), with \(U_w-1>1-h\)
by \(\Psi\ge3\). The moving unrestricted path extends
as well. Thus \(I'\le1\) forces the same moving
equalities, \(U'_w\le h\), and a short sum increase of
exactly one. As before the stationary short length is
unchanged. The value of \(\Psi\) can decrease by at
most one at such a gap. There is no danger of dropping
below three. At the start \(\Psi\ge1+Q\ge13\), and
at any long rung \(\Psi\ge12\) since the path of
normalized length \(1-h\) extends by the rung to \(w\).
Between these events at most three nonempty gaps occur.

At the next active input its moving site must be \(z\).
Indeed the unrestricted maximum is unique there by (1),
and \(U_z\) is still a maximum. This proves the
stationary-site assertion and the exact changes to the
clean minima throughout the central stretch.

## Contradiction

Write \(D_i\) for the successive moving distances. By
(3) the initial difference \(f_w-f_a\) is at most
three. It decreases by the moving distances and any
bare moves. At the last central input this difference
plus the reflected difference from the right equals
the last \(D_i\) by geodesicity in the rigid reduction.
The reflected difference is also at most three. Therefore
\[
                            \sum_i D_i\le6 .
\]
Each \(D_i\ge3\) since two internally disjoint moving
paths have that common length and there is no square.
If there are two steps then the first has \(D=3\),
impossible by \(Q-D\le6\) and \(Q\ge12\).

For just one step, (3) and its reflection give
\(P+Q\le2D+12\). Take an \(a,z\) path through the
internal site having a nonedge link to \(w\), guaranteed
by rigidity and degree. Append that link separately to
the two parts of the path. This gives
\[
                        P+Q\ge D+22 ,
\]
contrary to \(D\le6\). This proves the theorem.

## Consequence for all regions

**There are at most two regions altogether.** In this
count include the ends with more than two marks, every
active overlap and every disjoint step between pairs.

Indeed take any region with at least one other region on
each side. It cannot be disjoint by the [terminal bound](critical_chain.md).
Thus it is active. Since it is not central, on at least
one side the preceding region produced the exceptional
prefix, followed by either no move or one bare move.
These are the only possibilities by that same bound's
prefix proof.

No move is impossible. The deletion replacing that prefix
by just \(x,a,w\), with new terminal \(a\), works here too.
The moving exit has two neighbors in the moving block, and
the stationary one has a link within this active step and
a further neighbor in the part beyond it. Both keep degree
at least three with their edge to the new terminal.
Therefore the same shorter-order contradiction applies.

With one bare move the incoming \(H_0\) is at least
minus one. The [three-unit gain](strict_active.md) gives
\(O'\ge2\), so the opposite incoming \(I\le0\). It too
requires the exceptional prefix followed by one bare move.
The shared site is reached within four edges on both
sides, giving terminal distance at most eight, hence
terminal maximum at most seventeen. But each clean
approach at either pair can have length at least six.
Any route from the moving input to the stationary site
in the active interval therefore costs at most five,
by adjoining clean approaches at these two sites from
opposite ends. There is such a route, and the exceptional
prefix with one move supplies the complementary length
to eight, internally outside that interval. This gives
a physical octagon, the last contradiction.
