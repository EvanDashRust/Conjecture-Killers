# The equality case for exact interpolation on a small path

Use the explicit hypotheses of [tight interpolation](tight_interpolation.md)
in a sequence of finite graphs with an s–t path P of length m tending
to infinity, with no prescriptions. Require in addition, eventually
at each fixed size, the [three-edge margin](full_third.md) in every
nonbridge block with full degrees off two ports. As there, order
below the one-defect minimum licenses the tests, with computer-assisted
dependencies. Let r be a positive integer o(m) with m+r even. Suppose
no path between the specified ends has length D−r for any dyadic D.
The application r=2 is to actual paths missing the removed root q.

We characterize all subsequential limits at a uniform P site in
this situation. There is no assumption that P is a shortest or a
longest path, or that it occupies a positive fraction of its host.

## Two numbers measured on the limiting line

By [localization](tight_exteriors.md), there is a unique oriented
line, which we index by integers with the root at 0. All components
off it are finite. Given a finite closed interval I, keep its line
edges and chords, and all whole exterior components with all their
feet in I. Every such component has two or more different feet.
Let d(I), b(I) be the minimum and maximum lengths of simple passages
between its ends in this finite graph. Include the original passage.
For adjacent intervals with disjoint interiors, these graphs have just that
endpoint in common. Thus d is subadditive and b is superadditive.
Write d_k,b_k for the interval [0,k].

**Conclusion.** Almost surely the limit is one-ended and 2-connected.
There is a shift-invariant random number v such that

    1/2 ≤ v ≤ 1,       d_k/k → v,       b_k/k → 2v

almost surely and in mean. In particular on a shortest P the rates
must be 1 and 2. On a longest P they must be 1/2 and 1. We also have

    E v = lim l/m,      E(2v) = lim u/m

for the interpolation construction below. There are dyadics D_m
with l=D_m+o(m), u=2D_m+o(m). If m itself is a power of two, passage
to a subsequence leaves just the two possibilities v=1 almost surely
or v=1/2 almost surely. In the first case **every finite interval**
of the line is geodesic even in the ambient graph. In the second
case no finite interval admits a lengthening substitution avoiding
the rest of the line.

## Passage from the finite intervals

Use the proof of tight interpolation on a further subsequence.
For its l,u choose D_m to be the largest power of two strictly
below l+r+e, where e=o(m) is the common positive loss in the
interpolation result. Increase e by four if necessary to handle
rounding. Since u≥m and [l+r+e,u+r−e] contains no dyadic, we have
l≥m/2−o(m), u≤2l+o(m), and

    D_m ≤ l+o(m),      2D_m ≥ u−o(m).

Together with u≥2l−o(m) these give the asserted proximity. Take a
subsequence with l/m→a in [1/2,1].

For each fixed k use the preceding graph on an interval of length
k, temporarily restricting exterior order **per component** to at
most K (also fixed). The lengths d_k^K,b_k^K are bounded local tests
at an interval start. In the finite graphs use only components with
at least two different feet, retaining chords. Average the sums on
disjoint k-edge intervals over the k possible offsets. Exclude all
intervals meeting a reserved section or crossing any of the o(m)
cuts. This changes those sums by o(m) at fixed k,K. Each remaining
interval fits wholly in one interpolation piece, which eventually
admits its exterior components. Indeed a component with two distinct
feet within the smaller interval cannot have both feet confined
to the two ends of a strictly larger containing piece. We may drop
intervals equal to an entire piece at cost o(m) as well. Fill all
gaps by the original path. By independence of successive intervals,
and the extremal definitions in the unreserved pieces,

    a ≤ E[d_k^K]/k,            2a ≥ E[b_k^K]/k.

Let K tend to infinity by monotone or bounded convergence. This
gives the same bounds for d_k,b_k, including integrability of the
latter despite unrestricted order of the exterior.

By stationarity and the subadditive ergodic theorem, d_k/k and
b_k/k converge almost surely and in mean to invariant random
variables v and w. For the second use −b_k. Its mean has the
linear lower bound just proved. We have E v≥a, E w≤2a.

On [0,k] the total site deficit in the retained graph is o(k)
almost surely. Its ends cost at most two, exterior sites nothing.
For a fixed R the other exceptions are within R of an endpoint
or have an incident chord or exterior component with some foot
at distance greater than R. These latter indicators have limiting
frequency tending to zero as R grows, by stationarity and finiteness.
All finite site deficit comparisons hold in the limit. They yield
w≥2v. Thus w=2v almost surely and E v=a. Since b_k≥k and d_k≤k we
also have 1/2≤v≤1 almost surely. This forces a to be the same on
every further subsequence of this limit law.

If m is a power then the proximity of l to D_m leaves only
a=1/2 or 1. For a=1 the expectation inequalities force d_k=k
almost surely for every k. Any ambient shortcut has successive
line visits with an ear shorter than its index span, by the
triangle inequality on the index line. It would shorten a large
enough retained interval, including all other feet of its finite
component. For a=1/2 we have b_k=k at every k by the same reasoning.
Any finite lengthening substitution works in a sufficiently large
retained interval by extending along the two tails. This proves
the stated local extremality conclusions. For P shortest or longest
the corresponding l=m or u=m gives these alternatives directly.

## Why the equality case has one end

There are at most two ends by localization. A cut vertex separates
two infinite sides and lies on the line. On the invariant event
of such a vertex, the cut vertices on the line have positive
frequency almost surely. This follows by stationarity and countable
union over the integer indices. Between two consecutive cuts the
whole graph between the cuts is a finite block or a bridge, with
all nonport incidences. Indeed the line is longitudinal, no side
off a single vertex is finite, and any further cut separating the
ports would lie on the line between them. Components off the line
are finite and cannot cross a cut. The finite segment between two
cuts contains all the blocks between them in the interval convention
above.

On any run of these blocks the maximum minus twice minimum is at
least twice the number of nonbridge blocks minus one, since each
pays three and consecutive bridges are impossible. Thus this
difference is positive linear on the run between the first and
last cuts in [0,k]. The leftover length at both ends is o(k) by
positive frequency and costs at worst its length, using the line.
This contradicts w=2v.

In the 2-connected two-ended case the [two-ended proof](line_root_two_ends.md)
still applies. We supply the integrability argument replacing local
longestness. Keep its stationary bounded guards and witnesses.
Since there is one line and all off-line components are finite,
we can further bound by H the full index range of the line sites
of each selected witness together with **all feet of off-line
components intersecting the witness**. Increase H and restrict
to an invariant event by countable exhaustion. Choose witnesses
with the enlarged index ranges disjoint. The extra conflicts are
finite at each bounded candidate by local finiteness and the index
bound, so priority selection still gives a bi-infinite sequence.
The anchor gaps still have finite mean.

Take a left and right guard at a fixed bounded number of selected
steps apart. Every proper passage between them can be installed
between the first line hit of the left guard and last hit of the
right guard, as in the two-ended proof. Any component off the line
used by the installation either meets a guard, in which case all
its feet are covered by the enlarged range, or lies between the
guards. In the second case it cannot reach either untouched line
tail, which belongs to an exterior side. Thus its feet are also
within the range from the left witness's enlarged start to the
right witness's enlarged end. Extend on the line to these outer
indices. This bounds the passage by the b value for the enlarged
interval. The same applies to facing guards of successive strips.

The mean of this bound is finite at a witness anchor. Here is the
detail avoiding any independence assumption about gap size and
path lengths. From each anchor i use the enlarged interval
belonging to witnesses i through i+c for a fixed c. The intervals
split into c+1 disjoint lists by their starting index modulo c+1.
Among the first n intervals of each list taken together, the sum
of their b values in any single list is bounded by b of the
enclosing interval, by concatenation. That enclosing interval
starts at a fixed site and has length O(n) almost surely by the
ergodic theorem for anchor gaps. At every fixed line index,
b([i,i+k])/k→w≤2 almost surely. More precisely the total enclosing
length divided by n tends to the conditional mean gap for the
successor shift, whose expectation is finite. Hence the limsup of
the sum over the first n successive starts, divided by n, is
bounded by 2(c+1) times this conditional mean. Apply the ergodic
theorem to truncated b values at the anchors and then monotone
convergence. This proves the asserted integrability.

In the three-track proof this controls both connectors. In the
two-track proof extend each single passage to the neighboring
outer guards and apply this bound, exactly as for one locally
longest line. Only a fixed number of successive guards is involved.
The strip closure and the band count then give the same contradiction.
Thus only one-ended 2-connected components remain.

These are necessary asymptotic conditions for failure, with the
linked proof dependencies. They do not assert existence of a
critical line or give a finite threshold for the original problem.
