# A critical subgraph at arbitrary degrees

Let \(H\) minimize order and then size among **all** finite,
connected, dyadic-cycle-free simple graphs with distinct
terminals \(s,t\) of degree at least two, all other degrees
at least three, and
\[
       b=\max |P|\le 2d,\qquad d=\min |P|
\]
over simple paths \(P\) from \(s\) to \(t\), in edges.

**Theorem.** If \(H\) is 2-connected, it contains a
2-connected subgraph \(Y\) of strictly smaller order with
two distinct vertices \(p,q\) of degree at least two, every
other degree at least three **inside** \(Y\), and
\[
                 b_Y(p,q)=2d_Y(p,q)+1 .
\]
Call this a critical subgraph. There is no cubicity or
triangle exclusion. The theorem extends the
[earlier cubic extraction](../shore_push/CriticalChildExtraction.md)
in its least-graph application. The
[triangle at a cutvertex](../shore_push/LeastDetourBlock.md)
is still a separate possibility. Also, a critical subgraph
does not itself contradict the definition of \(H\).

## Private pieces

Suppose there is no such \(Y\). Use the [core](core_detour.md)
and the [chain budget](core_budget.md), including its notation.
We have \(d\ge9\) by the [nine-edge spread](disjoint_core.md#a-strict-spread-threshold)
since \(b-d\le d\). In particular this proof has computational
dependencies.

Every private arm and every moving rail across one gap,
unless a single edge, has
\[
                  B=2D-1+\sigma,\qquad \sigma\ge1 .
\]
Indeed it is a proper two-contact graph with 2-connected
completion by its end edge, all degrees off its ends at
least three. Its blocks form one chain between the ends,
since after a deletion each component meets a surviving
end. Paths through the blocks concatenate independently.
With \(k\ge1\) nonbridge blocks there are at most \(k+1\)
bridges, since two consecutive bridges give a bivalent
interior vertex. No nonbridge block has any degree loss
off its two chain ends. Each contributes at least two to
the maximum minus twice the minimum, by minimality and the
assumed absence of a critical subgraph. Thus the piece gives
at least \(2k-(k+1)\ge0\). A chain of bridges alone has one
edge. Also \(B\ge11\) for any nonbare piece by
[nested spread](nested_spread.md), so if \(\sigma\le2\)
then \(D\ge5\).

The diamond case is now impossible. All four arms are
nonbare there and crossed pairs have surplus sum at most
one. Use the disjoint-mark core from now on. In the
[ordered list](core_budget.md#the-steps-and-the-numbers)
call a step other than a rung a **region**. Thus regions
are the ends with more than two marks, disjoint intervals
between pairs, and active overlaps. A gap between steps
consists of private rails. Count a rail as moving only
if its endpoints differ.

Use \(H_0=F_1+F_2-2Z\), with the prefix notation of the
[budget](core_budget.md#the-cost-of-one-step).
Call \(O\ge1\) strict. Recall that \(I\ge H_0+1\),
a rung of length \(h\) gives \(O'\ge\max(I,H_0+h)\),
a disjoint interval gives \(O'\ge\max(I,H_0+2)\), and
an [active overlap](strict_active.md) gives
\(O'\ge\max(I,H_0+3)\). A gap gives
\(I'\ge O+\sum\sigma\). In particular two disjoint
prefixes from opposite ends giving nonnegative \(O\),
one strict, are impossible by transport and joining,
where disjoint means using no common step. The same
applies if a prefix ends with a gap and uses \(I\)
immediately before a step or to join with the opposite \(O\).

## Reaching a first region

An end with at least three marks gives a strict estimate at
its first pair by [one shared mark](weighted_shared_end.md),
[two shared marks](overlap_run.md#composition-and-ends) or
[the strict disjoint end](weighted_strict.md).

From a two-mark end, suppose there is a region ahead.
Consider the prefix just before its first region, allowing
that region to be the larger opposite end. We claim that
one of the following occurs.

1. A strict bound \(O\ge1\) has already been obtained after a
   rung, or \(I\ge1\) is available just before the region.
2. We have \(H_0\ge-1\), and if \(H_0=-1\) at least one
   clean short length is at most two.
3. We have \(H_0=-2\), both short lengths at most two,
   and both clean maxima at least \(Z-1\). The prefix
   consists of two bare arms and possibly a unit rung,
   followed in the rung case by at most one bare edge on
   each rail.

Without a rung the two arms lead directly to the region,
so the claim follows by their surplus bounds. The first
rung when present is at the mark pair and is a unit edge
by the budget. If the two arms have total surplus at least
two, this gives a strict bound. If the total is one, exactly
one arm is nonbare.

If the total is zero the prefix through this rung is a
bare triangle. Consider the next gap, possibly empty.
With one rail moving by minimum \(D\), maximum \(B\),
the new clean minima are \(1+D,1\) and the maxima are
\(1+B,2\). With both moving, at each site these lengths
are \(1+D,2+B\) using its own rail data. Indeed an
approach crossing the rung is clean at a new site exactly
when the other original site is no longer an output.
Thus \(H_0=-2+\sum\sigma\), also for the empty gap.

If there is no further rung before the region, this proves
the alternatives. If a further rung follows, the gap is
nonempty. A rung of length greater than one has length
at least eleven by nested spread and gives strictness. If
the gap used only bare moves, a unit rung is impossible.
With one move it gives a square through the source, and
with two a square through the preceding rung. A gap with
surplus at least two already gives strictness at the next
rung. At total surplus one, just one rail is nonbare.

This leaves two situations at a unit rung. Either the
original arms have total surplus one, or the triangle is
followed by a gap of total surplus one and a unit rung.
In both cases \(H_0=-1\), one short length \(f_j\)
is at most two, the other \(f_i\) is at least six, and
\[
             F_i\ge2f_i-2,\qquad F_j\ge2f_j-1.
\]
If the next gap is empty we are at the region. Otherwise,
when rail \(i\) moves, the two new clean paths can use
\(F_i\) and \(F_i+1\) respectively before taking their
rails, the second via the rung. This gives
\(H'_0\ge2(f_i-f_j)-5\ge0\), using the bound
\(2D-1\) for each moving rail. If only \(j\) moves, the
new short length at \(i\) is at most \(f_j+1\) via the
rung and the long choices extend along their own rails.
Thus \(H'_0\ge H_0-1+2(f_i-f_j-1)>0\).
We have strictness at any next rung or \(I'\ge1\)
immediately before the region. This proves all alternatives.

## At least two regions

Use the first region from each end. Both give \(O\ge0\),
and both must fail strictness. Indeed at a two-mark end,
alternatives 1 and 2 give strictness by transport or by
\(O'\ge H_0+2\), and alternative 3 still gives zero
as a lower bound. Thus both ends have alternative 3 and
both first regions are disjoint intervals, since an
active overlap gains three.

If there were no bare moves, [strictness at a disjoint
first interval](weighted_strict.md) applies, retaining
the pair edge when present. If there were two bare moves,
use [the two-move estimate](two_bare_moves.md). Hence both
ends have one bare move. The [triangle equality proof](unprotected_triangle.md)
now forces, at both outputs of each of the two regions,
\[
                         (f_i,F_i,U_i)=(3,5,7).
\]
There are exterior paths of lengths two and three between
these outputs, internal to the prefix except at the pair,
by the six-cycle description there.

Look at the next gap from the left, possibly empty.
Any nonbare move gives \(I'\ge1\) by its positive
surplus. If both rails move by bare edges, extend the
two unrestricted prefixes cleanly to the two fresh sites.
They give \(F'_i\ge8\) with \(Z'\le8\), hence
\(I'\ge1\). Either gain is impossible by joining against
the right estimate. With zero or one bare move, a unit
rung next would give a square via the three- or two-edge
path respectively. A longer rung gives strictness since
\(H'_0\ge-2\). Indeed for one move the moving clean
maximum is at least six, the stationary one at least
seven and \(Z'\le7\). If the next step is the region
already used from the right then \(d\le4+3\), impossible.

Thus there must be a further region before the right
one. A single move gives \(H'_0\ge-1\), so strictness
follows. With no move an active overlap gives strictness
as well. For a disjoint interval, apply the bare case of
[the strict end proof](weighted_strict.md) with two
temporary unit arms at its inputs. This application
needs only the physical interval with its actual interior
degrees and two-contact comparisons, and absence of
squares and octagons upon adding the temporary arms.
Indeed after one deletion each component of the interval
meets a surviving port by cap connectivity. If it meets
only one side, delete also the at most one remaining
member of that side outside the component, a forbidden
separator. The interval itself is connected by its charts
and cap connectivity. The temporary two-edge path across
the inputs can be replaced on any offending cycle by the
physical two-edge path on the previous side. A shortest
clean path from the temporary source can be realized with
two additional edges, using the physical prefix of length
three at its chosen input. Each long path can be realized
with four additional edges, using length five there. These
replacements are clean at the input pair, so remain simple
even on routes visiting the other input. The new short sum
increases by at most four and each long value by at least
four, preserving strictness. This is the final contradiction
for two or more regions.

## One region between two pairs

If either end already gives alternative 1, advance from
the opposite end through the region to obtain \(O\ge0\)
there and join. If both give alternative 1, use the
intervening transport to join them. Here and below, a
strict estimate obtained at a rung is transported through
all subsequent rungs and gaps to the region.

Otherwise take the two incoming pairs with clean sums
\(H_L,H_R\) in the notation \(H_0\). Both are at least
\(-2\). For a disjoint interval write \(A\) for the
smaller matching sum of proper minima. Two shortest
comparisons through that matching give
\(2d\le Z_L+Z_R+A\). Conversely use the two unrestricted
chart traversals separately, prefixed and followed by
long clean paths. Each input and output occurs once as
an end of a traversal. The physical paths are simple
even though a traversal visits both members of a pair.
Thus, for matching sums \(p,q\) in the chart labeling,
\[
         0\ge 2(b-2d)\ge H_L+H_R+p+2q-2A .
\]
Since \(p+2q-2A\ge3\) and also \(p+2q-2A\ge A\), we
have \(A\le4\), and both ends have a short length at most
two. Every proper minimum is at most four. Indeed for
\(A=4\) both matching sums are four, for \(A=3\) both
are at most four, and for \(A=2\) both are again at most
four. Choosing the two cheap endpoints gives \(d\le8\),
impossible.

For an active overlap the shortest matching cost is at
most \(D\) by staying still at the shared site and using
the proper moving path. The long comparison can switch
using \(M,N\) from [the active step](active_overlap.md),
at least \(D+2\) each. Hence \(0\ge H_L+H_R+4\),
forcing alternative 3 on both sides, and \(d\le4\) via
the shared site.

## One region belonging to a larger end

The opposite prefix must have alternative 3 since the
larger end gives \(O\ge1\). Write \(Z,f,F,U\) for
the data on the larger side. All \(f_i\ge7\) since
the opposite lengths are at most two. The opposite clean
maxima are each at least the opposite short sum minus one.
Joining them to unrestricted paths and using the two
shortest joins gives
\[
                     U_i\le Z+1 .
\]
Indeed the two short sums total at least \(2d\). In fact
equality \(U_i=Z+1\) holds for both sites since
\(O\ge1\) implies \(\Psi\ge2\). Thus the two short sums
total exactly \(2d\), forcing both shortest joins to have
length \(d\), so \(|f_1-f_2|\le1\).

When both exits are larger-side marks, choose \(a\)
maximizing \(f_a\) on the pair, with other exit \(w\).
The arm at \(a\) is nonbare and can be followed by a
path of at least two edges to \(w\) as in the
[both-marks case](overlap_run.md#composition-and-ends).
Hence \(U_w\ge2f_a+2>Z+1\).
If just one larger-side mark \(a\) belongs to the pair
\(\{a,w\}\), the [shared-exit argument](weighted_shared_end.md#the-two-paths-through-the-block)
gives \(U_w\ge2f_a+Q+r+1+\sigma_a\) with \(Q\ge1\),
\(r\ge0\). As \(f_a\ge7\), this arm is nonbare, so
\(\sigma_a\ge1\) and \(U_w>Z+1\).
For disjoint marks and pair, use the two traversals in
[the strict first interval](weighted_strict.md#two-unrestricted-lengths).
If a selected arm is bare, its reserved channel costs
at least six, contradicting \(\Psi=2\). Otherwise
the two surpluses total at least two. Equality requires
the two reserved channels to be edges and the other
four channels tight. As there, the sum of the four
tight lower bounds is at most four, forcing a square.

## Only rungs

Both sides have two marks, and there are \(k\ge2\)
rungs, the first and last at these marks. Write
\(\Sigma\) for the total surplus of the four arms.
By the budget \(\Sigma+\Lambda\le2\), where
\(\Lambda\) sums the rail surpluses in all gaps.

Suppose \(k\ge3\). If neither end is a bare triangle,
each has total arm surplus one. The imbalance estimate
in [the prefix proof](#reaching-a-first-region) at the
first rung gives \(I\ge2\) after its nonempty gap.
This beats the opposite \(O\ge0\).

Otherwise start from a bare triangle. At the second rung
the clean sum \(H_0\) before adding it is at least \(-2\).
A nonunit rung there gives \(O\ge9\), impossible against
the opposite estimate of at least \(-1\). Thus this rung
is a unit edge. By the same square test as in the prefix
proof the first gap has surplus at least one. If exactly
one, the imbalance estimate at the second rung again gives
\(I\ge2\) after the next gap, impossible. If two, both
ends are bare triangles and the last gap has zero surplus.
At the penultimate rung the reflected argument excludes
a long rung and then gives a square.

This leaves two unit rungs and one gap. Let \(S\) be
the total of all four arm minima and the moving rail
minima. The straight paths give \(\theta=S-2d\ge0\).
Both rails move since \(L,R\) are disjoint. Take the longest choices and switch at
both rungs, starting once on each side. Each path is
simple since both rails have fresh endpoints, and the
two lengths total \(2S-2+\Sigma+\Lambda\). Hence
\[
                     2\theta+\Sigma+\Lambda\le2 .
\]
Both rails cannot be bare by square exclusion. Thus
\(\Lambda\ge1\) and \(\theta=0\). Both straight minimum
paths have length \(d\). Switching just once in either
direction costs one extra edge, so the lengths of the two
straight prefixes at either rung differ by at most one.
Consequently the two rail minima differ by at most two.
A bare rail cannot be paired with a nonbare rail since the
latter has minimum at least five. Thus both are nonbare,
each with surplus one, and all terminal arms are bare.

The two rail minima now agree by the two straight paths.
Call this value \(m\). Each maximum is \(2m\), so \(m\ge6\).
At either end a connecting path across the rung has length
one or two, the latter via the terminal. The
[shifted comparison](core_detour.md#two-arms-on-the-same-side)
applied separately to each rail forces a length one or
two below a dyadic. This uses just the two-contact degrees
and enough omitted vertices for the comparison, supplied
by the other nonbare rail. If \(m=D-1\) for a dyadic
\(D\), use the minima and both unit rungs. Otherwise
both shifted lengths hit the same next dyadic \(D>m\)
since \(D/2<m+1\le 2m+2<2D\). Choose the corresponding
offset one or two at each end. In both cases we have a
simple cycle of length \(2D\), the final contradiction.
