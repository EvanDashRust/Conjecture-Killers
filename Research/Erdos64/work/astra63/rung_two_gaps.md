# Extreme rungs when the top two predecessors are missing

Let \(N\) be the [one-defect minimum](detour_margin.md).
Consider a 2-connected dyadic-free simple block of order at
most \(N\) with bivalent terminals \(s,t\), degree at
least three elsewhere, terminal distance \(d\) and maximum
\(b_*=2d+2\). Assume the lengths \(b_*-1,b_*-2\) are
absent. Then \(d\ge7\) by [spread nine](disjoint_core.md#a-strict-spread-threshold).
Suppose deletion of the terminals leaves a connected graph
and the [pruned core](core_detour.md) is 2-connected with
two disjoint mark pairs.

**Claim.** No extreme rung is possible, assuming for the
two-nonbare-arm case that no strictly smaller block has
the same degree, cycle, maximum and missing-length conditions.
The smaller-block assumption is made **before** imposing
conditions on the core. No dyadic scale for \(d\) is needed.

The long-rung, mixed-arm and bare-triangle exclusions do not
use this assumption. In the bare-triangle argument the
first rung, gap and next step together would give \(O>2\)
under half charge, and we handle the possibility that the two
ends need the same step. The proof uses only ordinary
positivity at opposite first regions.

## Transport

Use a maximal pair chain and the [listed steps](core_budget.md#the-steps-and-the-numbers).
A rung at a mark pair is a listed step distinct from at least
one other step. Indeed the opposite pair is disjoint, and its
first step is its own rung or a region by the extreme-pair
observation there. Thus an interior pair need not be assumed
for this argument.

Use [gap transport](gap_transport.md) with
\[
 h(L)=\min\{u\in\mathbb Z:u\ge\max L,\  (u-L)\cap\{1,2\}=\varnothing\},
 \qquad M_\lambda(L)=(1-\lambda)\max L+\lambda h(L).
\]
The increment of \(h\) is three if a deficit one or two
occurs, and zero otherwise. Monotonicity, translation and
the opposite-family bound are unchanged. In particular
if every concatenation from \(L,R\) is physical, then
\(M_\lambda(L)+M_{1-\lambda}(R)\le b_*\) since
\(h(L)+\max R\le b_*\) and conversely.

For clean minima \(f_i\), charged clean and unrestricted
maxima \(F_i,U_i\), and \(Z=f_1+f_2\), write
\[
 H_0=F_1+F_2-2Z,\quad
 \Phi=\max U+\min F-2Z,\quad \Psi=U_1+U_2-2Z,\quad
 I=\max(\Phi,H_0+1),\qquad O=\min(\Phi,\Psi-1).
\]
Thus \(I'\ge O\) across a private gap and \(O'\ge I\)
across a step. A rung of length \(l\) gives \(O'\ge H_0+l\)
and a region gives \(O'\ge H_0+2\). At a join
\(O_L+I_R\le4\) with complementary charges. All these
comparisons are local to the given cuts and steps.

A nonbare private arm, rail or two-contact piece with
ordinary interior degrees and 2-connected completion has
minimum \(a\), maximum \(B=2a-1+\sigma\) with \(\sigma\ge1\)
by the margin on its block chain. Also \(B\ge14\) by the
[ordinary bound](spare.md#replay-and-independent-checks).
A bare edge has \(\sigma=0\). Hence an ordinary approach
from the opposite terminal always has \(I\ge-1\) before
a listed step, even if only its two arms have been taken.
**Full charge** from the tested end therefore gives \(O\le5\)
after every step, and \(I\le5\) before any step by taking
that step. This uses only **ordinary** opposite data.

## Long rungs and mixed arms

At the left mark pair suppose there is a rung of length
\(l\), and order the left arms by maximum \(B_1\le B_2\).
Write \(\Sigma=\sigma_1+\sigma_2\). Joining the ordinary
approach from \(t\), stopping before this rung, to the
two arms gives
\[
 Z\ge2d-a_1-a_2+(|a_1-a_2|-l)_+,\quad U_i\le b_*-B_i,
 \quad F_i\le b_*-\max(B_i,B_j+l)\quad(j\ne i).
\]
For the clean paths both closures are available. Thus
\[
                 -1\le I\le6-\Sigma-l-2(|a_1-a_2|-l)_+ .
\]
A pair component would give \(l\ge14\). There is therefore
only a unit edge. Put \(C=\Sigma+2(|a_1-a_2|-1)_+\).
If exactly one arm is bare then \(C=B_2-3\ge11\), since
the nonbare arm leaves the terminal by its own single edge
and has minimum at least two. This is also impossible.

## The gap following a bare triangle

Suppose both arms are bare, with triangle \(s,u,b\).
The next listed step cannot be an immediate region, by the
[degree argument](repeat_rung.md#a-bare-triangle-forces-one-bare-move).
Indeed a disjoint interval gives both inputs at least two
incidences by the charts. In an active interval the moving
site has two incidences, and the stationary site has an
internal link and another incidence into the remaining
side since it is not an opposite mark. In either case
both \(u,b\) would have degree at least four including
the triangle, so deleting \(s\) would leave only \(t\)
bivalent, contradicting \(N\).

There is a nonempty private gap. Use full charge here.
At either triangle site the unrestricted family
\(\{1,2\}\) has charge five. If both rails move,
their two fresh ends allow both families to extend
cleanly by the respective longest rail routes. Writing
\(D_i,B'_i,\sigma'_i\) for the rail parameters gives
\[
          H'_0\ge10+B'_1+B'_2-2(2+D_1+D_2)
                  =4+\sigma'_1+\sigma'_2 .
\]
Thus \(I'\le5\) forces both rails bare. A unit rung then
closes a square through \(u,b\), while a longer rung or
a region gives outgoing \(O\ge6\).

If one rail moves and is nonbare of minimum \(D\) and
maximum \(B\), the moving and stationary clean charges are
at least \(1+B,5\), respectively. The moving unrestricted
charge is at least \(5+B\). Hence
\(\Phi'\ge10+B-2(2+D)\ge6\), also impossible.

The gap is therefore a single bare move \(ua\), up to
reflection. The new inputs are \(a,b\), with short data
\(2,1\), and clean lengths \(\{2\},\{1,2\}\).
A unit rung gives a square through \(s,u\), and a long
rung is impossible as the full \(H_0=1\). An active
interval has the exterior two-edge path \(a,u,b\).
The [ordinary interval bounds](fork_active.md#local-comparisons)
for this exterior give gain at least seven over \(H_0\)
using the [output comparisons](fork_active.md#charging-the-output).
Indeed \(M+N\ge2D+8,\ N+B\ge2D+7\) and
\(\max(M,N+P)\ge2D+7\) there hold for actual lengths.
Extend each charged clean prefix by a fixed route, using
no charge on the interval. This would give \(O'\ge8\).

## The disjoint step after one bare move

For a disjoint interval let \(A\) be the least matching
sum of proper minima, and \(G\) the largest matching sum
of unrestricted maxima. Omit resources at both pairs.
We use the [interval properties](disjoint_core.md#the-intervals),
[small matching](small_matching.md) and complementary charts,
so
\[
                  G-2A\ge\max(4,A).
\]
In fact the two traversals total at least \(p+2q\) for
the two proper matching sums \(p,q\) in one order.
Private two-contact pieces have spread at least nine
and the margin bound above.

The triangle and single move give \(Z=3\) and
\(H_0=-2+3\lambda\). For \(1/3\le\lambda\le1\)
we claim
\[
                         O'\ge 1+3\lambda.                  \tag{1}
\]
The new short sum satisfies \(Z'\le3+A\). The two
unrestricted maxima of a matching can follow the two
clean families, giving \(\Psi'\ge H_0+G-2A\).
For \(\Phi'\), prescribe the exit minimizing \(F'\)
and apply the [two-unit comparison](unprotected_plus_two.md)
in reverse. It gives \(\Phi'\ge H_0+2\), improved to
\(H_0+3\) unless the **ordinary interval** comparison
is sharp, by integrality. Both applications use fixed
interval paths after the charged input families.

In the [two equality graphs](input_equality.md) we have
\(A=3\), unrestricted maxima five, and a proper route
of length three to the prescribed exit. In the notation
there the latter is \(a,y,v,c\) in the first graph and
\(a,y,k,d\) in the second, read backwards. Either input
can be reached cleanly in two edges. For a proper route,
either input can also be reached with an alternative
length differing by one. At \(a\) in our triangle notation
use \(s,b,u,a\), since the proper route avoids \(b\).
At \(b\) use \(s,b\) and \(s,u,b\). Thus the prescribed
\(F'\) is at least \(5+3\lambda\).

In either graph every unrestricted crossing type has
lengths four and five, as exhibited in the
[disjoint comparison](gap_disjoint.md#the-two-unrestricted-families).
Appending the clean two-edge input yields
\(\max U'\ge7+3\lambda\). For \(\lambda\ge1/3\)
these two bounds and \(Z'\le6\) imply (1).

## Joining and the shared-step cases

An ordinary first region at an opposite mark pair without
a rung gives \(O\ge1\). For an active step this follows from
[strict active transport](strict_active.md) since \(H_0\ge-2\).
For a disjoint step the same matching and reversed estimates
above give \(\Psi'\ge H_0+4,\ \Phi'\ge H_0+2\).
The only concern is \(\Phi'=0\), requiring both arms bare,
equality in the prescribed-input inequality, and no saving
in \(Z'\le2+A\). In the first equality graph the inputs
\(c,d\) have the two-edge path through \(b\), giving a square
with the terminal. In the second graph \(c\) sees both exits
directly, so \(Z'\le4<2+A\). This proves positivity.
An ordinary first rung with two nonbare arms also gives
\(O\ge1\) since \(H_0\ge0\).

If such an opposite first step is distinct from the disjoint
step after the bare move, the full bound \(O'\ge4\) of (1)
contradicts that ordinary one by transport. If the opposite
end also has a bare triangle, it too must take one bare move
and a disjoint step by the argument above. When the disjoint
steps are distinct, apply (1) with **half charge on both sides**.
Each gives at least \(5/2\), again impossible.

Thus the disjoint step is shared. At its left input we have
the triangle and single move. At its right input, viewed
from the right, we have either the two terminal arms alone
or another triangle and single move. Write \(Z_L,Z_R\)
for the short sums there, and \(H_L,H_R\) for the clean
sums \(H_0\) using **full** charge on the left and
**ordinary** lengths on the right. Then
\[
 A\ge 2d-Z_L-Z_R,\qquad
 4\ge G-2A+H_L+H_R .                                      \tag{2}
\]
Indeed each proper matching route can follow and precede
the respective short clean paths. For a matching attaining
\(G\), use the clean families on both sides and fix the
interval route for each crossing. The two bounds for the
total maximum lengths sum to
\(2b_*\ge G+2Z_L+2Z_R+H_L+H_R\), proving (2).

Here \(H_L=1,\ Z_L=3\).

* For another triangle and move, \(H_R=-2,\ Z_R=3\),
  so \(A\ge2d-6\ge8\), impossible by \(G-2A\ge A\).
* For two bare arms alone, \(H_R=-2,\ Z_R=2\), giving
  \(A\ge2d-5\ge9\), again impossible.
* For one bare arm and one nonbare, \(H_R\ge-1\).
  Every proper route ending at the bare mark costs at least
  \(d-3\) since the left approach costs at most two and the
  right one costs one. Thus \(A\ge d-2\ge5\), again
  contradicting (2).
* With two nonbare arms alone the ordinary right \(I\ge1\)
  by \(H_R\ge0\), contradicting the full left \(O'\ge4\)
  by direct joining.

This excludes all bare triangles, without any smaller-block
hypothesis.

## A unit rung with two nonbare arms

At either end there is now ordinary \(O\ge1\) after the
first step by the preceding positivity estimates. Thus
the ordinary approach to the tested left rung from \(t\)
has \(I\ge1\). Put \(L=B_2-B_1\) and
\(r_i=h(\mathcal L_i)-B_i\) for the length set
\(\mathcal L_i\) of arm \(i\).

Here we use the smaller-block assumption to infer that
\(\sigma_i=1\) implies \(r_i=3\). Indeed with \(k\ge1\)
nonbridge blocks on the arm chain there are at most \(k+1\)
bridges, so \(0=B_i-2a_i\ge2k-(k+1)\) forces one block
between two leaf edges, with maximum twice its distance
plus two. Its ports are bivalent, since otherwise this
strictly smaller block alone contradicts \(N\).
It has the same deficits as the arm. Thus \(r_i=0\)
would give the excluded smaller block.

As in the [two-closure calculation](repeat_rung.md#two-nonbare-arms)
set \(g(1)=g(2)=3\), and \(g(k)=0\) otherwise. Write
\[
                  T=\max\{1+g(L+1),g(|L-1|)\}.
\]
The two closures of a clean path by maximum arms give
\(\min F\le b_*-B_2-T\). Closing unrestricted paths by
the matching arm family and clean paths via the rung by
the other arm family gives
\[
      \max(\max U,1+\max F)
             \le b_*-B_1-\min(r_1,L+r_2).
\]
Consequently
\[
                  1\le I\le6-C-T-\min(r_1,L+r_2).
\]
For \(L=0,1\), \(T=4\) and \(C\ge2\), impossible.
For \(L\ge2\), \(C\ge L+2\sigma_1-2\), so
\(C+\min(r_1,L+r_2)\ge L+2\) using the smaller-block
inference if \(\sigma_1=1\). Now \(L+T\ge5\) since
\(T=3\) at \(L=2,3\), again impossible.

For the half-charge formulation alone, each nonbare arm
has adjusted surplus \(\sigma_i+r_i/2\ge2\). Thus a
unit rung would already give \(O\ge3\) by the two
adjusted clean families. The preceding calculation also
excludes it using just ordinary positivity opposite.
