# A positive first disjoint step under the one-unit bound

Work in the disjoint-mark case of the
[smallest critical graph](smallest_critical.md).
Take a disjoint step \(X\) which is the first region from
a two-mark end. Include all earlier private arms, rails and
rungs on that side, and no pair resource of the output pair.
Use the [prefix notation](core_budget.md#the-cost-of-one-step),
with primes after \(X\). There is no assumption about the
type of region on the opposite side.

**Lemma.** Suppose \(O'=1\). The incoming data come from
two bare arms, possibly a unit rung and then at most one bare
move on each rail. Thus \(H_0=-2\), both clean maxima equal
\(Z-1\), and the possible pairs \((f_i,F_i)\), up to exchange,
are
\[
  (1,1),(1,1),\qquad (2,2),(1,2),\qquad (2,3),(2,3).
\]
Also
\[
       \Psi'\ge3,\quad \Phi'=1,\quad Z'=Z+A,\quad
       M+S_x\le2A+3 .                                      \tag{1}
\]
Here \(A,G\) are the smaller proper minimum and larger unrestricted
maximum matching sums of \(X\), \(M\) is the largest unrestricted
crossing length, \(x\) is any exit minimizing \(F'\), and
\(S_x\) is the maximum length of an input-to-\(x\) path in \(X\)
avoiding the other exit \(w\), allowing the other input.

## Terminal arms and rails

The [disjoint transport gain](narrow_interior.md) gives
\(I\le O'-1=0\). Its proof applies in the smallest critical
graph, since it uses only the two-contact minimum and spread
comparisons and the three-contact bounds, all available here.
Also \(H_0\le-1\) by \(O'\ge H_0+2\).

The [terminal list](critical_one_disjoint.md#approaches-to-the-interval)
applies since it needs only \(I\le2\) on this approach.
For clarity the required alternatives follow directly as well.
The total surplus of the two arms and all moving rails is at most
one, since the initial \(I\) is at least the arm surplus sum
minus one, and moving rails add their surpluses in transport.
Thus there can be at most one nonbare piece among them. It must
have surplus one and minimum at least nine by the nine-edge
spread. The initial rung, if present, is unit by the budget.

Mixed initial arms cannot move further by the
[balance test](critical_rungs.md#balance-at-either-end).
A bare pair moves only after the terminal triangle. After
one rail of minimum \(m\), maximum \(B\) moves, the new clean
minima are \(1+m,1\) and maxima \(1+B,2\). With both moving,
the minima are \(1+m_i\) and maxima \(2+B_i\). A further rung
could only be unit by \(H_0\ge-2\). With bare moves such a
rung gives a square through the terminal or the initial rung.
With one nonbare move no further movement after that rung is
possible by the same balance test, taking \(x=1+m\) for the
nonbare site and \(y=1\) or \(2\) for its mate.

In particular a nonbare piece gives \(H_0=-1\) and, at the
longer site \(a\) with mate \(b\),
\[
                   f_a-f_b\ge6,\quad F_a\ge2f_a-1 .
\]
This is impossible. Indeed \(G-2A\ge4\) by the
[matching comparison](small_matching.md), giving
\(\Psi'\ge H_0+4\ge3\). Hence \(\Phi'=1\), forcing
equality in the reversed [prescribed-input estimate](input_equality.md)
by prescribing the exit of minimum clean maximum. For this
comparison extend the two clean approaches to different inputs
separately, one by a crossing to that exit avoiding the other
exit and the other by the unrestricted crossing. Their total
is at least \(2Z+H_0+2A+2\) while \(Z'\le Z+A\).
Every proper minimum is now at most three by the equality
classification, so \(Z'\le2f_b+6\) using approaches via
\(b\). Both clean maxima are at least \(F_a+1\ge2f_a\),
giving \(\Phi'\ge4(f_a-f_b)-12>1\).

## The two unrestricted maxima

Suppose \(\Psi'\le2\). Then \(G\le2A+4\) by extending
an unrestricted matching with the incoming clean maxima,
both equal to \(Z-1\). The
[matching list](small_matching.md) applies. Both graphs have
a length-four path between the two inputs, so two moves are
impossible by the exterior length four. Thus a length-two
exterior path exists, excluding the two triangles and requiring
the \(a,b\) input side of the hexagon \(a,c,u,b,v,d,a\) with
chord \(uv\). If \(f_a=1\), both exits have clean minima
two, and each unrestricted maximum is at least six via \(a\),
impossible. Thus the prefix is the one-move triangle followed
by the exceptional hexagon with \(f_a=2\), which gives
\(O'=0\) by the [explicit computation](unprotected_triangle.md).

We conclude \(\Psi'\ge3\), so \(\Phi'=1\).
Both incoming clean maxima are \(Z-1\), so
\[
     \max U'\ge Z-1+M,\qquad F'_x\ge Z-1+S_x .
\]
The reversed prescribed-input estimate gives \(M+S_x\ge2A+2\).
Together with \(Z'\le Z+A\), this proves (1). In particular
both legs of any shortest matching realize the individual
output minima with their own short approaches.

## Local chart bounds

Use \(c,d\) for the inputs, with complementary traversals
\(x,d,w,c\) and \(w,c,x,d\). Put
\[
 u=f'_x,\qquad p=f'_w,\qquad z_i=u-f_i,\qquad p_i=p-f_i .
\]
Every path from \(i\) to an output avoiding the other output
costs at least \(z_i\) or \(p_i\), respectively. Either
input's short clean prefix can precede such a path. Set
\(S=S_x\). In particular \(S\ge\max(z_c,z_d)\).
By (1), any traversal \(x,d,w,c\) with excess \(e\)
over \(z_d+p_d+p_c\) satisfies \(S+e\le z_c+3\).
Any traversal \(w,c,x,d\) with excess \(e'\) over
\(p_c+z_c+z_d\) satisfies \(S+e'\le p_d+3\).
Consequently \(u\le p+3\), and by the
[first-exit bound](critical_first_bias.md) \(p\le u+3\).
In particular
\[
                    e\le3,\qquad e'\le6 .                  \tag{2}
\]

Keep the union \(J\) of all \(c,d\) paths in \(X-w\).
It is a chain of blocks through \(x\) by the second chart.
The graph \(X-w\) is connected since in the cap minus \(w\)
the added edge \(cd\) on the inputs can be replaced by this
chart path. Every component off \(J\) has a unique attachment
there and also sees \(w\) by 2-connectivity of the cap.
Call a transit through one such component to \(w\), or a direct
edge to \(w\), a contact. Every nonedge contact varies by
at least nine. Thus no such contact can occur in either of
the indicated traversal orders, since it can be varied with
the remaining channels fixed, contradicting (2).

## Several blocks give a short approach

**Claim.** If \(J\) has at least two blocks, then \(p\le5\).
Let \(C\) be its end block at \(c\) and \(v\) its junction
with the rest. Suppose first \(x\notin C-v\). Every contact
at a site of \(C-v\) is direct. Indeed use this contact from
\(w\), then a path in \(C\) from its site through \(c\)
to \(v\), then continue along the chain through \(x\) to \(d\).
Use a two-fan at \(c\) in a nonbridge, allowing a contact at
\(c\) itself. This gives the second traversal in (2).

All \(c,v\) lengths in \(C\) have spread at most three,
since they can be extended by a common continuation from
\(v\) to \(x\) and the resulting lengths lie in
\([z_c,S]\). In a nonbridge every internal bivalent sees
\(w\) by degree and directness of contacts. Hence the
[width-three list](apex_width_three.md) applies. In every
row the specified end \(c\) reaches a forced neighbor of
\(w\) in at most two edges inside \(C\). If \(C\) is a
bridge then \(c\) must itself see \(w\) since the chart
doubling \(c\) requires degree at least two in \(X\).
Thus \(p\le f_c+3\le5\).

If \(x\in C-v\), take the opposite end block \(D\) with
junction \(y\). A path from \(x\) through \(c\) to \(y\)
exists by a two-fan at \(c\) and then following the chain.
Its length is at least \(z_c+1\), since \(c\ne y\).
Every \(y,d\) path in \(D\) can follow it, so all have
length at most \(S-z_c-1\le2\). There is a contact
in \(D-y\) by the first chart, whose first channel uses
\(y\). Any such contact is direct, by taking the path
from \(x\) to \(y\) of that first chart and going through
\(d\) to the contact site in \(D\). The last channel from
\(w\) to \(c\) of the same chart avoids \(D-y\).
Thus this is still the first chart order. The contact site
lies on a \(y,d\) path, so is at most one edge from \(d\)
in \(D\). Hence \(p\le f_d+2\le4\).

## Bounded search

**Claim.** Under \(O'=1\), we must have \(p\ge7\).
In particular \(J\) is a single block. A two-fan then gives
a path to either input through the other, with at least two
edges between the inputs. Thus \(S\ge\max(z_c,z_d)+2\),
whence
\[
                        p-3\le u\le p+1 .
\]

Here is the computer-assisted proof of the claim. The
[replay](check_disjoint_positive.py) uses the path and graph
helpers in [the small matching search](small_matching.py).
Graph vertices \(0,1,2,3\) are \(c,d,x,w\) respectively.
Assume \(p\le6\). Enumerate \(f_c,f_d\) independently in
\(\{1,2\}\), with \(u,p\ge1+\min(f_c,f_d)\) and
\(|u-p|\le3\). By (1), \(A=u+p-f_c-f_d\).
For every simple path to an output avoiding the other output,
from either chosen input, require length at least its floor,
respectively \(\max(1,z_i)\) and \(\max(1,p_i)\).
Keep separate lower bounds on \(M,S\), initially

* the sum of the three floors for \(w,c,x,d\) for \(M\),
* the larger floor at \(x\) for \(S\).

Start with the simple path \(x,d,w,c\), assigning each
of its three legs its floor plus any nonnegative excess.
The leg sum plus the initial bound on \(S\) cannot exceed
\(2A+3\). This covers all starts by (1). The partial graph
is always a subgraph of the target in any surviving realization.

Reject a partial graph if any path falls below a required
floor, or if the larger of each initial bound and its
corresponding observed maximum gives \(M+S>2A+3\).
Compute these observed maxima over all paths from either
input to either output for \(M\), and to \(x\) avoiding
\(w\) for \(S\). Also reject any \(c,d\) path of length
two or six in the zero-move case, two, five or six for
one move, four or five for two moves. Indeed the terminal
prefix supplies respectively length two, lengths two and
three or lengths three and four between \(c,d\), and the
edge \(cd\) is omitted. The zero-move case ignores any
extra edge of the prefix, a relaxation.

### Extensions without a connectivity assumption beyond the cap

At every stage the partial graph with \(cd,xw\) added
is 2-connected. Initially the added edges close two cycles
sharing a nonempty path. Each extension adds an edge, an
open ear or a tripod with distinct old feet and all other
sites fresh, preserving 2-connectivity. Consider a current
vertex of degree below two for a port or three otherwise.
At least one incident edge of the target is missing. If
this is an edge to another current vertex, try that edge.
Otherwise some component outside the current sites has
the chosen vertex among its feet, meaning its neighbors
in the current graph. It has at least two feet, since all
ports are already present and the target cap is 2-connected.

* With at least three feet choose any three including
  the chosen one. A tree connecting these three by one
  incident edge each through the connected component
  contains a tripod with those leaves. Try all such
  tripods, recovering positive integer arm lengths from
  their three pair sums by half differences.
* With exactly two feet take a shortest path through
  the component of length \(t\ge2\). Its interior is
  unmarked and all degrees are retained in the component
  with the two feet. Completion by the feet edge is
  2-connected by the one-deletion test in the cap.
  Thus the [private piece bounds](smallest_critical.md#the-underlying-graph)
  give another passage of length at least
  \(\max(2t,t+9)\). These passages need not be disjoint.
  Require that both lengths pass the separate ear tests
  with exactly the same feet, adding just the short
  passage to the partial graph.

Accordingly the replay may choose a deficient vertex with
the fewest options. When none are deficient, test the actual
proper shortest matching sum against \(A\) and record
successes. Still try every extension without fixing a foot.
The only memoization within each parameter choice is by
the full labeled adjacency list.

### Ear tests

An ear between two old sites occurs in an unrestricted
crossing of the enlarged graph. Indeed subdivide the added
cap edges once each and join the subdivision sites by a new
edge. In this 2-connected graph a cycle through that edge
and an ear edge gives such a crossing, since the ear has no
other incidences at its internal sites. Thus its length is
strictly below \(2A+3\).

For each pair of feet compute the same path data with a
compulsory zero-cost jump between the feet when either is
first reached. Neither foot can be used again. A path using
a new ear is exactly a path with this jump plus the length
\(t\) of the ear. This gives lower bounds on \(t\) from
the floors. For example if the jump maxima for \(M,S\)
are \(m_*,s_*\) and the current bounds are \(m,s\),
the test on the sum is precisely
\[
            \max(m,m_*+t)+\max(s,s_*+t)\le2A+3 ,
\]
ignoring an absent jump family. Forbid lengths creating
a square or octagon with any old path between the feet,
and those producing a forbidden \(c,d\) length using
the jump. Length one is disallowed for duplicate edges
or omitted pair edges. For a tripod test all three ears.
Every new cycle uses exactly two arms because it cannot
repeat the center. Retest the full child graph for the
crossing bounds since its two maxima may use different
arms.

### Result

Run `python3 -B check_disjoint_positive.py` with the standard
library and assertions enabled. The [recorded output](disjoint_positive.txt)
has 1,790 starts, 9,196 states of order at most 36, 620,292
ear queries, and only two states with all degree requirements
met. These counts are outcomes, with no depth or order cutoff.
Both states are the exceptional hexagon in the one-move case,
with the moving input adjacent to both exits. This has already
been excluded since \(O'=0\). Thus \(p\ge7\), as asserted.
