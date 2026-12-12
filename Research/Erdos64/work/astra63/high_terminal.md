# A two-mark terminal in a least equality graph

Use the [one-defect minimum](detour_margin.md) \(N\). Consider
connected dyadic-free simple graphs with distinct terminals
\(s,t\) of degree at least two, all other degrees at least
three and minimum and maximum terminal lengths \(d,b\).
Suppose some such graph of order at most \(N\) has
\(b\le2d+2\). Choose one minimizing, in sequence,

1. the order,
2. the number of edges,
3. the sum of the two terminal degrees.

Thus \(b=2d+2\) by the [two-edge margin](detour_margin.md).
Every proper connected subgraph having the required degrees,
even with new terminals, has margin at least three. The
[surplus-two reduction](surplus_two_core.md) gives
2-connectivity, \(d\ge7\), connected terminal deletion
and either the one-edge fork or the disjoint-mark core with
an interior separating pair.

**Claim.** At either terminal \(s\), if its set of core
marks has size two, then \(\deg(s)=2\). There is no
restriction on the number of opposite marks. In particular
a minimum as above would require at least one end with
three or more marks by [the bivalent theorem](third_margin.md).

## Reversing a private arm

An [arm](core_detour.md#core-and-arms) from \(s\) to a
mark \(x\) accounts for all the incidences bundled there.
If it has at least two incidences at \(s\), it has at least
two at \(x\) as well. Otherwise interchange \(s,x\) in
the arm alone. No edge is duplicated. The only possible
edge between the poles stays fixed and every other affected
edge has an internal endpoint private to the arm.
The degree of \(s\) drops but remains at least two since
there is another mark. The degree of \(x\) increases and
all other degrees are unchanged. Connectedness is preserved.
A cycle either stays on one side or uses one whole transit
of the arm. Every simple terminal path using the arm has
such a transit as its first part. Reversing a transit after
the swap preserves its length, and the same operation
recovers every old path or cycle. This contradicts the last
tie-break.

For any proper nonbare two-contact piece with internal degrees
at least three and 2-connected completion by the pole edge,
write \(m,B=2m-1+\sigma\) for its minimum and maximum transit
lengths. Its chain of \(k\ge1\) nonbridge blocks and
\(\ell\le k+1\) bridges gives
\[
       \sigma\ge3k-\ell+1\ge2,\qquad m+\sigma\ge10,
       \qquad B\ge14
\]
by the [block count and spread](surplus_two_core.md#private-pieces-and-parallel-components)
and [ordinary bound](spare.md#replay-and-independent-checks).
A bare edge has \(\sigma=0\).
With at least two arm incidences at each pole there are
at most \(k-1\) bridges, giving \(\sigma\ge4\).
This already proves the claim for the fork, whose nonbare
arms have surplus at most three.

## The first step from a two-mark terminal of larger degree

Suppose its two marks in the disjoint case form the left
pair. Write \(S\) for the sum of the two arm surpluses.
By reversal \(S\ge4\), and \(S\ge6\) if neither is bare.
Use a maximal [separator chain](core_budget.md#the-steps-and-the-numbers)
and the [ordinary budget](gap_transport.md#verification).
For clean minima \(f_i\), clean and unrestricted maxima
\(F_i,U_i\), put
\[
 Z=\sum f_i,\quad H=\sum F_i-2Z,\quad
 \Phi=\max U+\min F-2Z,\quad \Psi=\sum U_i-2Z,\qquad
 I=\max(\Phi,H+1),\quad O=\min(\Phi,\Psi-1).
\]
Here \(H_L=S-2\) for the arms alone.
Distinct first steps from the two ends exist, since the
core has an interior separating pair. Every step carries
\(I\) into at least that much \(O\), and every intervening
private gap carries \(O\) into at least that much \(I\)
plus the sum of its rail surpluses. Opposite \(I,O\) at a
join total at most four. The opposite first step gives at
least minus one, since a [many-mark end](overlap_run.md#composition-and-ends)
gives at least zero, and an ordinary two-mark end starts
with \(I\ge-1\). The many-mark estimates here use just
the private bounds above, degree minimality by arm deletion
and the sibling test at surplus zero. Two zero-surplus
arms are bare, so that test follows from square exclusion.

We show that the first left step gives \(O_L\ge5\).

* A rung of length \(h\) gives \(O_L\ge H_L+h\).
  This suffices unless the rung is unit and one arm is
  bare, since a nonempty pair component offers at least
  fourteen. For a unit rung the opposite incoming estimate
  satisfies
  \[
       -1\le I_R\le5-S-2(m-2)_+ ,
  \]
  with \(m\) the other minimum, by the [two clean closures](rung_two_gaps.md#long-rungs-and-mixed-arms).
  Here the short gain is \((|m-1|-1)_+\), independently
  of the pole degrees. But \(S+2(m-2)_+\ge B-3\ge11\).
* An [active step](strict_active.md) gives
  \(O_L\ge H_L+3\).
* In a disjoint step let \(A\) be the smaller matching
  sum of proper minima, \(G\) the larger matching sum of
  unrestricted maxima and \(e=Z+A-Z'\ge0\), with the
  prime denoting data after the step. The [matching](small_matching.md)
  and reversed [prescribed-input bounds](unprotected_plus_two.md)
  give
  \[
    \Psi'\ge H_L+G-2A+2e\ge H_L+4+2e,\qquad
    \Phi'\ge H_L+2+2e .
  \]
  For the latter choose the exit minimizing \(F'\),
  extending the two clean arms in the two distinct input
  roles. Thus \(O_L\le4\) would force \(S=4,e=0\)
  and equality in the prescribed-input bound. In both
  [equality graphs](input_equality.md) all proper minimum
  channels have length at most three. Here one arm is
  bare and the other has \(m\ge6\). Using the bare arm
  to reach both outputs gives \(Z'\le8\), whereas
  \(Z+A\ge1+6+2=9\), impossible.

## The only possible opposite step

Consequently the right first step has \(O_R=-1\) and
all intervening moving rails are bare. The only way to
have \(O_R=-1\) is a unit rung with two bare arms at
\(t\), since intervals give at least \(H_R+2\) and
larger mark sets give at least zero.

There is no intervening listed step. Otherwise take the
next step from \(t\), after zero, one or two bare moves.
The incoming \(H_R=-2\), since the respective lists
\((f_1,f_2;F_1,F_2)\) are, up to symmetry,
\[
        (1,1;1,1),\qquad(2,1;2,2),\qquad(2,2;3,3).
\]
An interval now gives at least zero and a long rung
even more, impossible against \(O_L\ge5\). A unit rung
requires one or two moves to reach a new pair. With one
move it closes a square through \(t\), with two it closes
a square through the old rung.

If the left step is also a rung, the two disjoint mark
pairs require both rails to move, again a square.
The left step is therefore an interval. At its right
pair the clean minima from \(t\) are at most two and
\(H_R=-2\). Use the [join across one interval](ordinary_short_prefix.md#one-step-between-two-prefixes).
In the disjoint case, for proper minimum matching sums
\(p,q\),
\[
  4\ge H_L+H_R+G-2A\ge S-4+\max(4,p,q).
\]
Indeed the two clean short paths joined by a matching
give \(Z_L+Z_R+A\ge2d\), and the two clean long
families can use the unrestricted matching. Thus \(S=4\)
and each proper minimum is at most three. Starting at
the bare left arm gives \(d\le1+3+2=6\).

In the active case write \(a,w\to z,w\) with \(w\)
stationary and moving distance \(D\) avoiding \(w\).
Let \(M,N'\) be the unrestricted interval maxima to
\(w\) from \(a,z\) respectively. Using the two switches
for the long paths and the stationary and moving short
joins gives
\[
       4\ge H_L+H_R+M+N'-2D\ge S ,
\]
since \(M,N'\ge D+2\). Thus \(S=4,\ N'=D+2\).
An internal link to \(w\) can follow a path from \(z\)
through \(a\) to its foot in the moving block by a
two-fan at \(a\). The part up to \(a\) has length at
least \(D\), leaving an \(a,w\) route of length at most
two. Starting at the bare left arm, reach \(w\) directly
or via this route, then use the clean right approach.
This gives \(d\le1+2+2=5\), again impossible.

## Order scope

The proof of the two-mark claim works unchanged if the
initial minimization is over order at most \(N+1\). In
particular, it uses the three-unit margin only on proper
subgraphs, and the disjoint argument uses no one-defect
comparison on the whole graph. The initial reduction to
the two core cases already allows \(N+1\). This extension
does not invoke the bivalent theorem at order \(N+1\).

Separately, a bare terminal triangle still needs a move
before an interval in such a minimum at order \(N+1\).
As in the [degree argument](repeat_rung.md#a-bare-triangle-forces-one-bare-move),
both nonterminal corners would otherwise have degree at
least four. Delete the edge joining those corners. They
retain degree at least three, the terminal still joins
them, and no path is added. This contradicts the size
tie-break without having to compare the order of the
graph obtained by deleting the terminal.
