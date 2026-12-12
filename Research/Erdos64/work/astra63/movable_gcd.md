# One fixed bivalent and one movable bivalent

**Lemma.** In a finite simple 2-connected graph
with at least two bivalent vertices, fix any one of them \(s\).
There is another bivalent \(w\) for which the simple \(s,w\)
path lengths are not constant and the gcd of their differences
divides **two**. First we prove the bound four, then refine it. There is no limit on the number of other
bivalents. No minimality, other cycle exclusions or computation
are used.

This is a movable-end version of the [three-port proof](three_port_gcd.md).
First, here is a useful configuration. Let \(D\) be a strand of
length at least three, with bivalent internal vertices and ends
\(x,y\) on a cycle \(C\) otherwise disjoint from it. Suppose
\(s\) has a path to \(z\in C-\{x,y\}\) disjoint from \(D\)
and meeting \(C\) only at \(z\), possibly of length zero.
On \(D\) choose \(w\) whose distances \(a,b\) along the strand
to \(x,y\) differ by one for odd length and two for even
length. This is possible even at lengths three and four.

There are four paths to \(s\) from \(w\), using either end and
either arc of \(C\) to \(z\), followed by the same approach to
\(s\). All are simple. The sum for the two through \(x\)
minus the sum for the two through \(y\) is
\[
                              2(a-b),
\]
since each pair uses the whole circumference once.
This proves the assertion in this configuration.

## Finding the configuration or a short cross edge

For a cycle choose the two arcs from \(s\) to \(w\) to
differ by one for odd length and by two for even length.
Otherwise choose any other bivalent \(t\), retain \(s,t\),
and suppress all remaining bivalents, recording actual strand
lengths. No loop can occur, since its base would be a cut
vertex. Projection after a deletion shows the resulting
multigraph remains 2-connected. It has at least four vertices,
since in a 2-connected noncycle at least two vertices have
degree above two. All nonspecified vertices have degree
at least three. Distinct strands have disjoint interiors.

If two strands are parallel, neither end \(x,y\) can
be \(s\) or \(t\), since each has at least two distinct
neighbors in the suppressed graph. If one strand has
length at least three use it as \(D\). There are disjoint
except at \(s\) paths in the suppressed graph from \(s\)
to \(x,y\), meeting neither end before arrival. In particular
they use neither parallel edge. Their expansions and the
other strand give \(C\), taking \(z=s\).
If both strands have length two, use a fixed approach from
\(s\) to \(x\) as above. To reach the first midpoint, go
directly from \(x\) or first go to \(y\) by the other
strand. This gives a difference of two. Otherwise the two
remaining lengths must be one and two by simplicity. Some simple \(s,t\) path uses the
unit edge by two disjoint links to its ends. Substitution
of the parallel strand gives a difference of one. Take \(w=t\).

Now the suppressed graph is simple. Use the
[innermost piece reduction](three_port_gcd.md#passing-to-an-innermost-piece)
treating an \(st\) edge as virtual and adding it if absent.
For clarity, repeatedly take a separating pair \(u,v\) and
a component avoiding the current roots. Such a component
exists since the virtual edge keeps both roots together
if neither is deleted. Keep just this component with its
two contacts, replacing everything else by the virtual
edge \(uv\). The two new roots have disjoint links to the
previous two roots outside the new interior by 2-connectivity,
allowing trivial links. They use no virtual edge. At each
step the completion stays simple and 2-connected, all nonroot
degrees are retained, and the order decreases. In particular
it stays at least four. Compose the links to retain two
disjoint approaches from \(s,t\) to the final roots,
missing the final interior. All retained nonvirtual edges
are actual strands of the original suppression.

In the final simple 3-connected graph with virtual edge
\(uv\), take two internally disjoint \(u,v\) paths avoiding
it, with an edge \(xy\) joining their interiors, by
[the crossing lemma](three_port_gcd.md#a-crossing-edge-in-a-simple-3-connected-graph).
The expansions of the paths give a cycle \(C\).
If the strand for \(xy\) has length at least three,
use it as \(D\), taking \(z\) the root approached from
\(s\). If it has length one or two, use the two original
paths and the two paths crossing by that strand in opposite
directions, extending each by the two approaches. The sum
of the crossed lengths minus the sum of the original
lengths is twice the strand length. This proves the result
with \(w=t\) and finishes the proof.

## Excluding a factor four

Call the originally retained second end \(t\) the trial end.
Any pair whose difference gcd divides four and has a difference
not divisible by four already works. Consider a long strand
as above. Take the two routes from the approach at \(z\) to
\(x,y\) going away from \(z\) on opposite sides of \(C\),
stopping at the first of \(x,y\) on each. Let their lengths
be \(A,C'\), respectively.

* At odd strand length, \(2|a-b|=2\) suffices.
* At even length at least six, choose \(a-b=2\) or \(4\)
  so that \(A-C'+a-b\) is nonzero modulo four. This is a
  difference, while the four-route argument makes the gcd
  divide four or eight. Thus it divides two.
* For parallel strands with longer length four, a companion
  of length one gives an odd cycle, hence both parities for
  the new pair by disjoint links to that cycle. A companion
  of length two gives a difference of two at the trial end.
  A companion of length three works as the odd strand.
  For two of length four choose \(a-b=2\), and enter the
  first strand directly from \(x\) or via the second strand
  and \(y\). The resulting difference is two.

It remains to check the cross edge of length \(l=2,4\)
in the simple innermost piece. Use \(z\) at the root
approached from \(s\), with \(A,C'\) as above and the
other root on the rest of the cycle. For the trial end the
crossed total gives gcd dividing \(2l\). Also comparing a
crossed path to an uncrossed path with the same last portion
gives a difference \(A-C'+l\).

If this difference is nonzero modulo four we are done.
At \(l=4\) in the remaining case \(A-C'\equiv0\bmod4\),
so the new strand pair with \(a-b=2\) works. At \(l=2\)
we have \(A-C'\equiv2\bmod4\). Take the midpoint of this
cross edge as **new trial end**. Its two paths via the
chosen approaches to \(x,y\) differ by \(A-C'\). Run
the argument again with this trial end. The only case
requiring another change was a cross of length two with
trial gcd divisible by four, now impossible. This completes
the refinement.

## One forbidden target

If there are at least two bivalents available including \(s\)
after forbidding a further bivalent as target, the conclusion
**dividing four** still holds in a square-free graph. Run
just the first proof with a permitted \(t\). In the long
strand case there are two choices for \(w\), exchanging
\(a,b\) while preserving \(|a-b|\), so at least one is
permitted. Parallel length-two strands cannot occur here.
In a cycle the two near-antipodal choices work in the same
way. This variant needs no exclusions on internal visits.
