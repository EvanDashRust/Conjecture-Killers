# Short returns and long isometric cycles

**Written theorems, 11 December 2026.** A large gap among simple
path lengths separates the graph into the union of short paths and
components with widely separated attachments. The sharp threshold
below uses no degree assumption. In the setting of
[chain returns](chain_returns.md), the separation is on the scale
of the entire chain. If there is a long component, each of its
attachments gives a long cycle isometric in the full least graph.
These conclusions leave the case of large separated components open.

## A sharp gap theorem

Let \(R\) be a finite simple graph and \(x,y\) distinct sites.
Use ordinary edge lengths and simple paths. For integers \(b\ge3\)
and \(h\ge 3b-4\), assume that there is an \(x\)–\(y\) path of
length at most \(b\) and none of length in \((b,h]\). Let \(T\)
be the union of all \(x\)–\(y\) paths of length at most \(b\).
Then

1. Every simple \(x\)–\(y\) path in \(T\) has length at most \(b\).
2. Every path in \(R\) with distinct ends on \(T\), interior
   outside \(T\), and edges outside \(T\), has length at least
   \(h-b+1\). In particular \(T\) is induced.

To see sharpness of the first threshold for general graphs, use
two internally disjoint \(x\)–\(y\) paths through \(u,v\),
respectively. Give the two segments of the first lengths
\((b-1,1)\) and those of the second \((1,b-1)\). Join \(u,v\)
by a fresh path of length \(b-2\). All edges belong to length-\(b\)
paths. The only other possible length is \(3b-4\), attained using
the two long segments and the joining path. Take \(b\ge4\).
No degree condition or dyadic exclusion is claimed for this example.

### Growing the union

Start with one short path. Add each further short path in portions
between consecutive contacts with the current union, omitting edges
already present. The new portions have disjoint interiors outside
the previous union. Call one such portion an ear.

At the start of a step let \(X\) be the graph already built.
Every vertex of \(X\) is on an \(x\)–\(y\) path in \(X\).
This persists after adding even one ear. Indeed, completing \(X\)
by the edge \(xy\) gives a 2-connected graph if there are at least
three vertices. After deleting any site, every remaining site on
an old path still reaches at least one surviving end, and both ends
when present are joined. For any two distinct sites \(u,v\) there
are vertex-disjoint paths in \(X\) from \(x,y\) to them in some
order. Apply the set version of Menger's theorem in the completion,
using trivial paths for coincidences. Neither path can use the
completion edge since both roots are needed separately. For
\(X=xy\) the assertion is immediate. Thus an added ear with ends
\(u,v\) lies on an actual return.

Suppose inductively every \(x\)–\(y\) path in \(X\) has length
at most \(b\). Every cycle of \(X\) missing \(y\) has length at
most \(2b-2\). Join \(x,y\) disjointly to two distinct cycle sites
as above, trimming to first contacts. The longer cycle arc yields
a return in \(X\) using at least half the cycle and at least one
edge outside it. The same holds for cycles missing \(x\).

A return in the enlarged graph using the new ear has disjoint
fragments \(P:x\to u\) and \(Q:y\to v\) in \(X\), naming the
ends of the ear accordingly. One can replace \(P\) by an
\(x\)–\(u\) path in \(X-V(Q)\) of length at most \(b-1\).
For this, take an old return through \(u\) and its maximal segment
through \(u\) disjoint from \(Q\). Enter the segment at its first
contact along \(P\). Follow it through \(u\) to an end adjacent
along the old return to \(Q\), then take that edge and finish
along \(Q\) to \(y\). If the segment reaches \(x\), the entry
is already \(x\), so following it toward \(y\) works. Otherwise
both ends lead to \(Q\). If the entry is \(u\), either direction
leading to \(Q\) works. The resulting old return is simple by first
contact and disjointness. Its prefix through \(u\) has the desired
bound.

Pass from \(P\) to the replacement in \(X-V(Q)\) by changing
one arc of a simple cycle at a time. At the first disagreement
follow the desired path to its first later contact with the current
one and replace the intervening arc. Each step increases the
matching prefix, and the fixed part of the return is avoided.
This is the elementary substitution from
[ReturnGapLens](../shore_push/ReturnGapLens.md).
The length changes by at most \(2b-4\), as the cycle misses \(y\)
and both arcs are nonempty. After changing \(P\), use the same
argument to shorten \(Q\) while holding the new \(P\) fixed.

If the two fragments are nontrivial, the ear cost is at most
\(b-2\) because it was a portion of a short path with both ends
different from \(x,y\). The final return therefore has length at
most \(3b-4\). With a trivial fragment, its length is at most
\(2b-2\) or, if both are trivial, at most \(b\). By the gap
hypothesis it is short. No substitution could jump from above
\(h\) to at most \(b\), since this requires a decrease of at
least \(h+1-b>2b-4\). Thus the starting return was short too.
This proves assertion 1.

### Short disjoint tails

Order the vertices of \(T\) from \(x\) to \(y\) so each internal
site has an earlier and a later neighbor. Such an order follows
from the construction, starting with the first path and inserting
each new ear's interior in sequence between its ends. Orient
each edge forward. Every vertex lies on a directed return, and
every directed return has length at most \(b\).

For two sites related by a directed path, take the outside segments
of one directed return passing through both. These give disjoint
tails from \(x,y\) of total length at most \(b-1\). For unrelated
sites take a directed return through each. Both assignments of
prefix and suffix are disjoint, as a meeting would give a directed
path between the sites. The two possible total costs sum to at
most \(2b\), so one costs at most \(b\). Attach the path in
assertion 2 using the cheaper tails. It has an edge outside \(T\),
so the resulting return must be longer than \(h\). This proves
assertion 2. Also \(\operatorname{diam}(T)\le b\), by using
the shorter of the two walks through \(x\) and through \(y\)
along short returns through each given site.

## Application to a least one-defect obstruction

Use exactly the hypotheses and notation of
[chain returns](chain_returns.md), including a possible cubic
least graph, and assume
\[
 k\ge256(M^3+Mr),\qquad C=M^2,\qquad
 b=2r+2C-1 .
\]
Let \(D\) be the largest dyadic strictly below \(P+C\).
Set \(h=D-4C\) and \(d=h-b+1=D-6C-2r+2\).
Then there are no returns in \((b,h]\).
Indeed in the chain estimate the negative terms satisfy
\(b_i-2a_i\ge-M\), so
\[
 Q-2P\ge-4C+1-r,\qquad
 P-D<(5C+r-1)/2,\qquad Q-2D>-6C+1-r.
\]
The last two inequalities use \(Q<2D+C\) and \(P>D-C\).
An exterior return in
\[
 [2D-Q+C+r,\ 2D-P-C+r]
\]
would make a cycle of length \(2D\) by the chain interval.
Its left endpoint is less than \(7C+2r\le k/(32M)\), and
its right endpoint exceeds \(D-4C\). This overlaps the
[polynomial exclusion](chain_returns.md#a-polynomial-exclusion-using-two-different-returns).
Here \(D\ge k/2\ge512(C+r)\), so \(h\ge3b-4\) and \(d>b\).

Consequently the induced graph \(T\) of short returns has only
short returns, and every \(T\)-ear outside it has length at least
\(d\) **even in the whole graph** \(H\). In fact an ear entering
the chain must cross it between \(x,y\), of cost at least
\(P-r>D-C-r>d\). In particular the metric on \(T\) is unchanged
in \(H\), since all exterior ears cost more than its diameter.

If \(R=T\), the upper bound on \(k\) in the chain theorem with
\(s\le b\) gives \(k<384\cdot 2^\tau(M^3+Mr)\), since \(M\ge4\).
Otherwise take any component \(W\) of \(R-V(T)\). Its neighbors
outside it are at least two distinct sites of \(T\), called its
feet, by 2-connectivity of \(H\).

### A long isometric cycle at each foot

For each foot \(c\) of \(W\), take the shortest simple cycle in
\(H\) using an odd number of the edges from \(c\) into \(W\).
Such cycles exist by going through \(W\) to a different foot
and returning inside \(T\). This cycle is **isometric in \(H\)**,
meaning that distances between any two sites on it are their
shorter cyclic distances. Otherwise some path with ends on the
cycle and interior off it would be shorter than both arcs.
Indeed split a shortcut at its successive visits to the cycle
and use the triangle inequality for cyclic distances. Adding
the offending segment to either arc gives two shorter simple
cycles. The two edge counts from \(c\) into \(W\) sum modulo
two to the original odd count. One shorter cycle therefore
contradicts the choice.

Starting at \(c\) toward \(W\), stop at the first new contact
\(c'\) with \(T\). There must be one, since returning to \(c\)
through \(W\) would use two counted edges. The complementary
arc must be a shortest path in \(T\) from \(c'\) to \(c\).
A longer arc could be replaced while keeping a simple cycle
of odd count, and a route outside \(T\) costs more than its
diameter. Thus this cycle consists exactly of one \(W\)-ear
and such a short return to its first foot. It has length at
least \(d+1\). In particular
\[
       \operatorname{diam}(H)\ge \lfloor(d+1)/2\rfloor .
\]
Cycles from different feet are not asserted to be disjoint.

**Separated midpoints.** In fact, if there is any such \(W\),
\(\operatorname{diam}(H)\ge d\). In each component \(W\) take
a shortest ear between any two distinct feet with interior in
\(W\), and take a shortest \(x\)–\(y\) path in the chain as
well. Each length is at least \(d\). A middle vertex of each
chosen path has distance at least \(d/2\) from \(T\), using
that \(d\) is even. Indeed, if a shorter route from the middle
reached \(T\), stop at its first contact. Follow the chosen
path from an end different from this contact to the middle,
then use that route. Removing repetitions gives a shorter ear
in the same component, with distinct feet. The same argument
applies in the chain, where only \(x,y\) are available.
Every path between two of these middle vertices meets \(T\),
so they are pairwise at distance at least \(d\).

### Necessary incidences and forced ear lengths

For every \(W\) at least one of its feet other than \(x,y\)
has degree two in \(T\) and has no neighbor in any other exterior
component. There are at least two such feet if \(H\) is cubic
or its defect lies in \(W\). In fact removing \(W\) retains
minimum degree two, since its feet retain two neighbors in
\(T\) or are outer ports with two neighbors in the chain and
one in \(T\). The smaller graph is dyadic-free. By minimality
it has at least two bivalent vertices, at most one inherited
from \(H\). The new bivalent sites must be the stated private
feet.

Further, \(W\) supplies a physical ear of dyadic length at
least \(D\), with just one possible exception to this form.
Every site of \(W\) has at most one edge to \(T\), by
\(d>2\). Add a new vertex to \(W\) adjacent to all sites of
\(W\) having such an edge. If this vertex has at least three
neighbors, or the possible defect lies outside \(W\) or is
absent, this is a smaller graph of minimum degree at least
three apart from at most one bivalent vertex. A forced dyadic
must use the new vertex. Restoring the two original attachment
edges gives an ear of that length. Equal feet would close the
same simple dyadic in \(H\), impossible. Its length is at least
\(d>D/2\), hence at least \(D\).

The exceptional case has the defect in \(W\) and exactly two
sites there with edges to \(T\), necessarily to distinct feet.
Add an edge between those two sites instead. There is no such
edge already, since it would give a three-edge ear. This restores
degrees and forces a dyadic using the new edge. Restoring the
two true attachment edges gives an ear of length one more than
a dyadic, again at least \(D+1\) since \(d-1>D/2\).
All these applications use minimality in the enlarged one-defect
class. They do not force a dyadic cycle in the original graph.
