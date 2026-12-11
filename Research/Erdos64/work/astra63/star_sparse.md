# Bivalent sites in the doubled-contact graph

**Written extension, 2026-12-11.** Use any subgraph \(R\) of the
[doubled-contact graph of disjoint claws](star_lifts.md), with
minimum degree at least two. We may assume the finite simple physical
graph \(G\) is free of squares and octagons, since either would
already solve the target for \(G\). Thus \(R\) is subcubic. Call a
vertex low if its degree in the chosen \(R\) is two, and let \(t(C)\)
be the number of low sites on a simple cycle \(C\) of \(R\).

**Theorem.** A physical simple dyadic cycle in \(G\) is forced
under either of the following conditions.

1. Every simple cycle \(C\) of \(R\) satisfies
   \[
                 |C|-4t(C)\ge7 .
   \]
   This permits arbitrarily many low sites. Only the count along
   an individual cycle enters the hypothesis.
2. A component of \(R\) has girth at least seven and at most two
   low sites.

For example, condition 1 holds if the girth is at least 14 and
low sites have mutual distance at least eight. For cycles with at
least two such sites, sum the distances along the cycle. For cycles
with one or none the girth suffices. These are sufficient conditions
on an actual family of contacts, not a guarantee that every graph
of minimum degree three has such a family.

## Traversal allowing a missed agreement

Suppose that \(G\) avoids all dyadics. Work within the indicated
component in condition 2 and within any component in condition 1.
The [exact interpolation argument](star_lifts.md#exact-interpolation)
gives the following useful inequality. For any simple **even** cycle
of length \(n\) in \(R\) and any assignment of physical links on it
with \(m\) disagreements,
\[
       \frac n4 < \frac{P(n)-n}{2}<m ,
       \qquad P(n)=\text{greatest power of two at most }3n.
\]
In particular \(n<4m\). This counts only intersections at the turns
of the selected simple cycle. No two competing cycles have to use
the same assignments.

Modify the [odd-return construction](star_lifts.md#odd-returns-and-the-choice-of-a-new-link)
as follows. Start at a low site if one exists, otherwise anywhere.
Follow one edge and one of its links. At newly visited cubic sites
continue straight as before. At a newly visited low site take the
other edge, agreeing if possible and otherwise choosing either link.
This may cost one disagreement. Stop each segment just before its
first repeat, distinguishing a return into its own new part from
a return to an older part of the simple path.

For a return to the current segment, write \(a\) for the repeated
site. The recorded cycle \(C_i\) from \(a\) back to \(a\) has at
most \(1+t(C_i)\) disagreements, with the one extra at \(a\).
Under condition 1, it cannot be even by the inequality above.
Under condition 2 there is at most **one** disagreement in addition
to the one at \(a\), since the starting low site, if on this
cycle, is \(a\). Here an even length is at least eight, and again
the inequality rules it out. Hence \(C_i\) is odd in either case.

### Where to depart after an odd return

The vertex immediately before the repeat need not be cubic.
Let \(d_i\) count the consecutive low sites immediately preceding
the closing arrival at \(a\), and let \(v_i\) be the preceding
cubic vertex. Thus we have recorded a route of length \(d_i+1\)
from \(v_i\) to \(a\). In condition 1 the inequality
\(|C_i|\ge 4t(C_i)+7\) ensures the existence of \(v_i\ne a\).
In condition 2 we have \(d_i\le1\) and \(|C_i|\ge7\), which also
suffices. The remaining arc from \(a\) to \(v_i\) is the longer
one. Its excess over the recorded route is the positive odd number
\[
                         \delta_i=|C_i|-2d_i-2 .
\]

Retain the simple segment only through \(v_i\), with the recorded
route as a shortcut option for later. Depart by the third edge at
\(v_i\). Choose the departure link to meet the first edge of
the recorded route at the common leaf of their classes. When using
that route in reverse as a shortcut we can therefore agree at
\(v_i\). Its internal low sites may still cost one disagreement
each. Those internal sites cannot be entered later by a fresh part
of the walk, since both ends of their chain are already visited
and the chain has no other incidence in \(R\).

At every departure the incoming neighbor and the neighbor on the
shortcut have already been encountered. The third neighbor is used
immediately. A future first return cannot land at such an exit.
Entering it from the third neighbor would require immediate
backtracking or visiting the third neighbor twice. Starting another
segment directly into the old exit is also impossible, since its
neighbors were visited before the later exit was reached. These
facts are unchanged by the skipped low runs.

### The final return

Eventually a segment returns to an older portion of the retained
path by finiteness. The first vertex hit is not an exit. As in
the original construction this gives a cyclic sequence of \(k\ge1\)
independent binary choices and a fixed final segment. The first
choice runs from the vertex hit to the end of its old segment.
It can go directly along that segment or first to the recorded
cycle entry, possibly backwards, and then along the recorded
shortcut. Its two lengths have opposite parity, since its alternatives
use complementary arcs of an odd cycle after any common stem.
The other \(k-1\) choices are **complete**. Each keeps its nonempty
initial stem and uses either the long arc or shortcut of one \(C_i\).
The retained segments meet only at successive ends, and all omitted
low chains have private interiors. Thus every such choice gives a
simple cycle in \(R\).

Take the long arc in **every** complete choice and select the first
option to make the resulting cycle \(Z\) even. Write \(n=|Z|\).
For any retained portions use the original physical links, even
when read backwards. At each segment we pay at most one disagreement
besides those at its internal low sites. Indeed at an exit one can
use the old route and pay at the exit, or use the shortcut, agree
with the fixed departure, and pay at the entry to the shortcut.
The next departure is fixed because each complete choice keeps its
initial stem. The final joint costs at most one further disagreement.
Consequently
\[
              m\le k+1+t(Z), \qquad n-4t(Z)<4(k+1).
\]
For condition 2 we can use \(m\le k+2\): the initial low site
of the whole construction, if it occurs on \(Z\), is either the
final joint or the entry where the first choice reverses through
its recorded shortcut. In either event its cost is already included.

## Contradiction under the cycle count

Write \(s(C)=|C|-4t(C)\). Start with the same first choice and all
complete choices short, a simple cycle of surplus at least seven.
In a complete choice, switching to the long arc gains \(\delta_i\)
edges. It removes \(d_i\) internal low sites and adds at most
\(t(C_i)-d_i\) others. Thus the surplus increases by at least
\[
          |C_i|-2d_i-2-4(t(C_i)-2d_i)
            = s(C_i)+6d_i-2 \ge 5.
\]
Consequently \(s(Z)\ge7+5(k-1)=5k+2\). For \(k\ge2\) this is at
least \(4(k+1)\). For \(k=1\) it is at least eight by evenness.
Both contradict the upper bound for \(Z\).

## Contradiction with two low sites and girth seven

Here \(n<4(k+2)\) by itself would be too weak. Use the full
interpolation inequality. Since \((P(n)-n)/2\) is an integer,
\[
            n/4 < (P(n)-n)/2 \le k+1,\qquad n\le4k+2 .
\]
If \(k=1\) the girth gives an immediate contradiction. For \(k\ge2\)
put all complete choices short without changing the first choice.
The resulting simple cycle has at least seven edges. Every complete
choice increases the length by at least five on taking its long
arc, except that one choice may skip one low site for a gain of at
least three. At most one skipped site is possible since the initial
low site never lies inside a later shortcut. Hence
\[
                       n\ge 7+5(k-1)-2=5k.
\]
Together with the upper bound this leaves only \(k=2,\ n=10\),
and requires the gain of three. The second low site must therefore
be internal to a skipped shortcut and is absent from \(Z\).
Only the starting low site could occur, and it costs no extra
disagreement as explained above. Thus \(m\le3\), whereas
\((P(10)-10)/2=3\) requires \(m>3\). This completes the proof.
