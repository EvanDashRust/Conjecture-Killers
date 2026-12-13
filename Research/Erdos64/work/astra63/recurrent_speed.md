# Excluding every positive-density pair

Take the setting of [positive metric speed](line_speed.md).
Almost surely **all** distinct lines are diffuse. For every
fixed radius \(h\), the fraction of the first \(n\) sites of
one line within distance \(h\) of the other tends to zero in
both directions. Neither invariant amenability nor a degree
bound is needed here.

This extends the recurrent part of the
[bounded-degree proof](../shore_push/InvariantLinePackingAlternative.md).
In particular, two-connectivity suffices. We use three
disjoint rays for a linkage and the metric speed to control
the order of the contacts.

## A finite list at either end

For fixed positive integers \(h,J\), use pairs of sites
\(a,b\) on different lines \(A,B\), at distance at most
\(h\), with **both** radius-\(2h\) balls of order at most
\(J\). We call these pairs contacts. For a specified ordered
pair \(A,B\) the indices of \(A\) with a contact to \(B\)
have a limiting frequency, equal on the two tails, almost
surely simultaneously for every pair. We recall the
token argument to justify the quantifiers.

Put a token at \(a\) for each other line contacted there.
There are at most \(J\) tokens there. The set of tokens
for any particular \(A,B\) is finite or unbounded both
ways. An infinite set with an extreme would send infinite
mass to the extreme with bounded outgoing mass per site.
On the doubly infinite sets, root at a token, weighting
the original root by the number of such tokens and choosing
one uniformly. If they occur at all with positive probability
this gives a finite nonzero normalizing constant by mass
transport. Moving to the next token for the same pair
preserves this law, by the transport along that bijection.
Apply the ergodic theorem to the gaps and their truncations.
The forward and backward mean gap agree, possibly being
infinite. Indeed on the invariant events of bounded
conditional mean use integrability there, and on infinite
mean use truncations. Inverting the cumulative sums
gives the claimed frequencies, with zero in the infinite
mean case. This holds at all such tokens by mass transport.
Finite sets have frequency zero.

If the conclusion fails, then for some fixed \(h,J\)
some pair has positive such frequency. In fact the sites
of \(A\) with radius-\(3h\) ball of order greater than
\(J\) have frequencies tending to zero as \(J\) increases,
by stationarity on every line and local finiteness.
Every other close approach qualifies. Positive frequency
in one direction of the pair also gives positive frequency
for the reversed pair. By positive speeds, contacts from
\([-n,n]\) lie in \([-Cn,Cn]\) on the other line for some
finite \(C\), choosing arbitrary origins. At most \(J\)
different sites can use the same contact site. Apply
the existence of the reversed frequency.

Thus for some fixed \(p>0\) we have a nonempty graph on
the lines joining pairs with both frequencies at least
\(p\), with positive probability. Its maximum degree is
at most \(J/p\), by adding the frequencies over any finite
set of neighbors. We may study **each** ordered adjacent
pair with stationarity on its first line. Weight a line
root by its line's degree in this graph and select a
neighbor uniformly. Moving to the next site of the first
line still preserves the law by mass transport. As before,
any exceptional sites of probability zero in this law are
absent simultaneously for all these pairs.

## A choice avoiding the other line

There are infinitely many lines on the event under study by
[the finite multiplicity exclusion](line_speed.md#finite-multiplicity-is-impossible).
Use the [universal regions](universal_turns.md) containing
the starts of three vertex-disjoint rays. Take the family
of all such regions giving two choices at each boundary
pair differing by \(u\), where \(u=1\) in a nonbipartite
graph and \(u=2\) otherwise. This is a nonempty invariant
family. Only finitely many adjacent pairs can meet every
such region, since the lines are disjoint and their
adjacency degrees bounded, and even one fixed region
meets just finitely many lines. Thus none do, since
otherwise their union would supply an invariant nonempty
finite family of lines, again impossible by the finite
multiplicity exclusion applied to just that decoration.

For an adjacent pair choose such a region disjoint from
\(A\cup B\). There are **three disjoint paths** from
it to \(A\cup B\). After any two deletions the region
still meets an infinite component by the three rays.
So does the union by its four tails. These components
agree by one-endedness, so apply Menger, trimming the
paths to first contacts on either side. Two end on the
same line, say \(A\). Their ends on the region are
distinct boundary sites. The choices inside it replace
a finite section on \(A\), missing the rest of \(A\)
and the whole of \(B\), with two lengths differing by
\(u\). We need only one of the two possible organizing
lines, so choose one for which this works.

By the ordered-pair stationarity above there are such
choices with positive frequency of starts on \(A\),
for some bounded order of the support (original section
and both new paths). Bound also the ball of twice this
order at each start, retaining positive frequency. As
in the [speed proof](line_speed.md#stationary-ingredients)
there are therefore at least \(\beta n\) disjoint bounded
supports in the first half of any sufficiently long
initial interval of \(n\) edges on \(A\), for some
\(\beta>0\). This assertion, like the frequency argument,
holds simultaneously for all eligible ordered pairs.

## Closing

Fix one physical corridor between \(A,B\) of length at
most \(h\), missing both lines internally. Use the two
endpoints as origins. From positive frequency, for each
large real \(t\) find a contact on \(A\) at index \(t+o(t)\).
Trim a shortest path to its partner to get another such
corridor. Trimming moves the \(A\) endpoint by \(o(t)\)
in index, by the uniform metric estimate on \(A\).
Indeed the new index is \(O(t)\) by positive speed
and its distance from the old site is bounded. By the
origin distance estimates the absolute index of the
new \(B\) endpoint is \((v_A/v_B)t+o(t)\). The corridors
are disjoint for large \(t\) by escape from the origins.
They close the two true segments of the lines into a
simple cycle of length
\[
                    (1+v_A/v_B)t+o(t).
\]

Let \(d=1+v_A/v_B\), and take a sufficiently large dyadic
\(D\). First select \(\lfloor\lambda D\rfloor\) disjoint
switches in the first \(\lfloor D/(4d)\rfloor\) edges of
\(A\), where \(\lambda>0\) is sufficiently small depending
on \(d,\beta\) and the support order bound \(C\). Require
\((C+2)\lambda<1/10\). Let \(a\) be the total signed change
from using the shorter versions, so \(|a|\le C\lambda D\).
Choose
\[
                        t=(D-a-\lambda D/2)/d.
\]
The resulting cycle contains all the designated sections.
Discard supports meeting the two corridors, losing at
most \(2h+2\) switches. The others can be used independently
since they avoid \(B\) and the exterior on \(A\). The new
minimum length is \(D-\lambda D/2+o(D)\), and we have
\(\lambda D-O(1)\) increments of size \(u\). This gives a
simple cycle of length exactly \(D\), since when \(u=2\)
the graph is bipartite. The contradiction proves diffuseness.
