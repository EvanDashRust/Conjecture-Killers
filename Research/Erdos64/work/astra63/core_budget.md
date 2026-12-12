# A surplus budget in every separator chain of the core

Use the [least narrow graph](core_detour.md), chosen by
order and then size. Write \(b,d\) for its longest and
shortest terminal lengths. Assume the 2-connected branch
and the disjoint-mark core. There is no connectivity
requirement on a cell beyond what follows from this reduction.

**Theorem.** We have
\[
                 2d-1\le b\le 2d .
\]
In the lower case both mark sets have size two, both mark
pairs carry an edge, and all four terminal arms have zero
surplus. Moreover all private rails between the steps
specified below have zero surplus. If either end has three
or more marks, or has two but no edge across them, we have
\(b=2d\). If both ends satisfy this last alternative then
all the intervening private rails have zero surplus, and
neither end with at least three marks shares a mark with its
nearest pair.

This also gives \(b\ge2d-1\) in the other core case,
since the [diamond](core_detour.md#recovering-the-two-physical-end-edges)
has crossed paths of lengths at least \(2d-1\).
The triangle at a cutvertex in the least-order dichotomy
has \(d=1,\ b=2\). These are conclusions about a minimum.

## The steps and the numbers

Use the maximal chain and [overlap geometry](overlap_run.md).
Along it list the following in order.

1. For each end with more than two marks include the region
   between that end and its nearest pair.
2. At each pair with a physical pair edge or an extra component
   attached just there, include a rung, i.e. a path across the
   pair using only those resources. Take a longest such rung.
3. Between successive pairs include each disjoint interval and
   each active overlap. In an active overlap the stationary
   site has an internal contact.

The gaps consist of private rail runs, possibly empty.
Use the [rail estimate](paid_rails.md) on each gap. For
each rail that moves across the gap, let its surplus be
\(B-2D+1\ge0\) for the maximum \(B\) and minimum \(D\)
in the whole rail. Let \(\Lambda\) sum these surpluses
over all gaps between listed steps.

A two-mark end is at its extreme pair. If it has no rung
there, the adjacent interval must be disjoint or active.
Indeed if the first interval is a private overlap from
\(\{a,w\}\) to \(\{z,w\}\), the departing \(a\) and
the interior of the moving part can leave in \(K\) only
through \(z\). There is no open left part of the core
and no extra pair resource at this extreme. Deleting \(z\)
would separate \(a\) from \(w\) in \(K\).

Thus there is a first and a last listed step, distinct.
For two two-mark ends this follows from the existence of
an interior separating pair, which can be inserted if the
chain has only the two extreme pairs. For any larger end
its first region is its own step, even if the nearest pair
is shared by both estimates.

## The cost of one step

Use \(F_i,U_i,f_i,Z,I,O,\Phi,\Psi\) as in
[full transport](full_transport.md). Put
\[
                   H_0=F_1+F_2-2Z .
\]
For any active overlap or disjoint interval between pairs,
\[
                  O'\ge\max(I,H_0+2).                     \tag{1}
\]
For an active overlap use the [through comparison](active_overlap.md).
The bound for \(\Phi'\ge H_0+2\) there uses just the two
clean maxima. As \(M,N\ge D+2\) its two unrestricted routes
give \(\Psi'\ge H_0+4\). Thus (1) holds.

For a disjoint interval take the physical interval with
pair resources omitted. Its cap is 2-connected and only
the sides separate in size at most two by the
[interval proof](disjoint_core.md#the-intervals), locally
valid between any successive disjoint pairs. Every interior
site retains all its neighbors and is unmarked. Thus the
[matching comparison](unprotected_matching.md) gives
\(\Phi'\ge\Phi\) and the [two-unit input bound](unprotected_plus_two.md)
gives \(\Psi'\ge\Phi+2\). In reverse the latter also
gives \(\Phi'\ge H_0+2\), by prescribing the output
minimizing \(F'\) and extending both clean prefixes as
in the [one-unit argument](unprotected_input.md#two-applications).
Also \(\Psi'\ge H_0+3\). In fact if the matching sums
of proper minima are \(p,q\), the two complementary
traversals cost at least \(p+2q\) in one labeling.
This is at least \(2\min(p,q)+3\), since \(p=q=2\)
would give a square. The sum of shortest prefix lengths
increases by at most \(\min(p,q)\).
These inequalities imply (1), since \(I=\max(\Phi,H_0+1)\)
and \(O'=\min(\Phi',\Psi'-1)\).

A rung of length \(h\) gives \(O'\ge\max(I,H_0+h)\)
since the new unrestricted maximum at each port is at least
the opposite clean maximum plus \(h\), as well as its old
value. The clean data do not change.

## Adding the estimates

For each end define a number \(e\) as follows.

* With at least three marks use 1 if the nearest pair
  shares a mark and 0 otherwise.
* With two marks and total arm surplus \(\Sigma\) use
  \(\Sigma+h-2\) for a rung of length \(h\) at the
  mark pair. Without a rung use \(\Sigma\).

The first listed step from either end gives \(O\ge e\)
by [the end estimates](overlap_run.md#composition-and-ends)
and (1), since the two arms alone have
\(H_0=\Sigma-2\). Thus the [join](full_transport.md#two-estimates-at-the-same-cut)
gives
\[
            0\ge2(b-2d)\ge e_L+e_R+\Lambda .             \tag{2}
\]
Indeed each private gap gives \(I'\ge O+\sum \sigma\),
with the sum on that gap. Each intervening listed step
gives \(O'\ge I\). Join at the input to the last listed
step with the estimate coming from that end. These comparisons
use simple physical paths meeting at the specified site.
The two pieces intersect only in their boundary pair.

Since each end costs at least \(-1\), (2) proves the
theorem. An extra component at an extreme pair gives
\(h\ge11\) by [nested spread](nested_spread.md) applied
with that component as interior. It has no terminal marks
outside the pair itself. Thus an extreme two-mark pair
cannot carry such a component, even in the presence of a
direct edge. In particular \(\Lambda\le2\) for every
chain.
