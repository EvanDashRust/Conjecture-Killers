# Arbitrary mixtures in a string of overlaps

Use the [separator chain](separator_budget.md) in a finite simple
graph with bivalent terminals, 3-connected completion and no square
or octagon. Take a string of consecutive overlaps between two
disjoint cells. Each step has pairs \(\{a,w\},\{z,w\}\) and
moves \(a\) to \(z\). A step with no further vertex is elementary.
Keep all physical pair edges **inside** the string as rungs, using
each once. Outer pair edges are unnecessary. The adjacent cells
do not need any pair edges.

At a pair write \(f_i,F_i,U_i\) for the shortest clean, longest
clean and longest unrestricted prefix lengths at each site \(i\).
A clean prefix avoids the other site. Write
\[
 Z=\sum_i f_i,\qquad c_i=F_i+U_i-2Z,\qquad
 \Phi=\min_i F_i+\max_i U_i-2Z.
\]
In particular \(\min_i c_i\le\Phi\le\max_i c_i\). Use primes
for the output. Let \(m\) count the non-elementary steps.

Let \(\lambda,\rho\) be one if the first, respectively last,
step is non-elementary and zero otherwise. Count the two ends
separately even if the string consists of just one step.

**Theorem.** Without any restriction on changes of the moving
rail,
\[
           \Phi'\ge\Phi+2m-2+\lambda+\rho .
\]
Thus some input \(i\) and output \(j\) satisfy
\(c'_j\ge c_i+2m-2+\lambda+\rho\). In particular the charge can be transported
without loss across **every** string containing at least one
non-elementary overlap. The choice \(i\) minimizing \(F_i\) and
\(j\) maximizing \(U'_j\) works.

This controls one output, not a fixed matching of both inputs
and outputs. It complements the [moving-site rule](moving_charge.md),
which already gives the stronger gain \(2m\) if a single site
remains stationary throughout, and the [turn argument](turn_charge.md)
with gain \(2m\) when all steps are non-elementary. The rung
argument uses the physical edges of the
[elementary ladders](overlap_ports.md). There is no enumeration.

## A path through the third port

For each step let \(D\) be the shortest proper \(a,z\) length,
avoiding \(w\). It is one in an elementary step. In a
non-elementary step between **each** pair of ports there is
a proper path of length at least \(D+1\), by
[the three-route lemma](turn_charge.md#three-proper-routes).

Also there are simple paths from \(a\) to \(w\) through \(z\)
and from \(w\) to \(z\) through \(a\), each of length at least
\(D+2\). Indeed the region minus \(w\) is 2-connected by
3-connectivity of the cap, and some interior \(v\) sees \(w\)
by the degree of \(w\) in the cap. Take a two-fan from \(z\)
to \(a,v\) in the puncture. The arm from \(a\) to \(z\)
has length at least \(D\), and the other arm followed by
\(vw\) adds at least two. Start the fan at \(a\) for the
second path. No cap edge is used.

## Grouping the elementary steps

Assign two rail names to the initial sites. The new site in
a step inherits the name of the disappearing one. List as
separate operations each elementary step, each non-elementary
step and each rung at its actual pair. Break the list immediately
after each rung and after each non-elementary step. Thus every
group starts with a possibly empty run of elementary steps
without intermediate rungs.

Within such a run each rail moves at most once. Otherwise
the site introduced on its first move and removed on its
next move has only the incoming and outgoing rail edges.
All its other possible incidences would be rungs or in a
non-elementary step during its lifetime. This uses the interval
property of the chain and the definition of an elementary
step. Degree two there is impossible. This argument does not
require that the two outer pairs of a string be disjoint.

## Three bounds at a pair

Let \(\tau\) accumulate one per elementary step, \(D+1\) per
non-elementary step and zero per rung. Fix
\[
         L=\min_i F_i,\qquad H_0=\max_i U_i
\]
at the initial pair. At the start and immediately after every
rung or non-elementary step we have, for the current lengths,
\[
 \min F\ge L+\tau-1,\qquad
 \min U\ge L+\tau,\qquad
 \max U\ge H_0+\tau.                                      \tag{1}
\]
These hold initially. To prove the induction, traverse the
next elementary run and update \(\tau\). The new bounds are
\[
           \min F\ge L+\tau-1,\qquad
           \max U\ge H_0+\tau-1.                           \tag{2}
\]
In addition, either \(\max U\ge H_0+\tau\) or
\(\max F\ge H_0+\tau-1\).

Indeed follow the current rail, appending the new edge when
it moves and doing nothing otherwise. A stay costs one against
\(\tau\), and each rail has at most one stay. A stay also
makes an unrestricted prefix clean because the opposite
site has just been introduced, and a subsequent move on the
same rail preserves cleanliness. Thus for each rail with a
stay use the lower bound on \(U\) in (1), and for a rail
without a stay use its clean lower bound. Following the
maximum unrestricted prefix proves the additional alternative.
Each fresh site is outside the earlier prefix, so all lifts
are simple.

* At a rung the clean lower bounds at either endpoint transfer
  to the other endpoint with one extra edge, proving the middle
  bound of (1). The clean lengths themselves remain available.
  A maximum unrestricted prefix already at full value can be
  kept. Otherwise the indicated long clean prefix also crosses
  the rung, restoring the last bound of (1).
* At a non-elementary step use a clean prefix at \(a\) and
  proper routes from \(a\) to each of \(z,w\). Both resulting
  paths are clean at their respective outputs. From clean
  prefixes at \(a,w\) use the two paths through the third
  port to \(w,z\), respectively. Their extra unit restores
  the middle bound of (1). For the last bound, a full-value
  unrestricted prefix at either input extends to \(z\) by a
  proper route avoiding the other input. Alternatively, use
  the indicated long clean prefix with the route through the
  third port. This restores (1) after increasing \(\tau\)
  by \(D+1\).

All comparisons use separate paths. At each transition the
old and new parts meet only in the two input sites. Any
extension using both follows a clean prefix, and each proper
extension of an unrestricted prefix avoids the unused input.
A site that persists for many steps introduces no extra visit.

## Closing the estimate

Always \(Z'\le Z+\sum D=Z+\tau-m\), by keeping each
stationary shortest clean prefix and extending the moving
one by a shortest proper route. At the final pair (2) gives
\[
 \Phi'\ge L+H_0+2\tau-2-2(Z+\tau-m)=\Phi+2m-2.
\]
If the last operation restores (1), the bound on \(\max U'\)
improves by one. There is a separate improvement if the first
operation is non-elementary. At that first step both inputs
have clean lengths at least \(L\), so the proper routes from
\(a\) and the paths through the third port respectively give
\[
                \min F\ge L+\tau,\qquad \min U\ge L+\tau+1.
\]
Thus all the remaining induction works with \(L+1\) in place
of \(L\). This strengthens the final lower bound on \(\min F'\)
by one independently of the gain at the last step. The same
improvement at either end applies to a physical rung available
there. At the first pair it suffices also if the input has
\(\min U>\min F\), since (1) already holds with \(L+1\).
The separate bounds on \(\min F'\) and
\(\max U'\) also give the asserted choices of \(i,j\).

## Several strings

In particular, if the first and last regions are disjoint
cells and all overlaps occur in just one string containing
a non-elementary step, then \(b>2d\). The initial and reversed
end estimates give \(c_i\ge1\) on both sites, preserved at
both sites through the disjoint cells on their respective
sides by a perfect matching of available pairs. At the far
end of the string one transported charge and its reversed
partner now have positive sum, as in the
[one-site comparison](moving_charge.md).

The [disjoint-cell transition](transition.md) transports this same
quantity \(\Phi\) without loss. Thus no compatibility hypothesis
is needed for a sequence of such strings. More precisely use the
terminal and neighborhood hypotheses of the
[transition theorem](transition.md#the-resulting-theorem), including
the existence of an interior pair. In the portion between the
first and last interior pairs let \(r\) count maximal nonempty
strings of overlaps, \(m\) the total number of non-elementary
steps, and \(e\) the sum of \(\lambda+\rho\) over these
strings. Then
\[
                      b-2d\ge 1+m-r+\lceil e/2\rceil.
\]
Start with \(\Phi\ge1\) and end with
\(\Phi\ge1+2m-2r+e\), using all physical rungs internal to
each string and omitting the other pair edges. The opposite
end supplies both charges at least one. Join at the exit
maximizing \(U\) as in the transition theorem, and round up.
In particular \(m\ge r\) suffices, even with arbitrarily many
elementary steps distributed among the strings.
