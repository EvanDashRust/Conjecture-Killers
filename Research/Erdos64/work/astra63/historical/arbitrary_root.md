# Root packing allowing arbitrary triangles

**Written result.** Let \(G\) be a nonempty finite simple graph with
minimum degree at least three. If it contains neither a square nor an
octagon, then for every vertex \(r\) of degree \(d\)
\[
                       3(|V(G)|-1)\ \ge\ 10d .
\]
In particular this is necessary for every counterexample to Erdős 64.
No restriction on triangles, connectedness or maximum degree is used.
All the sites counted lie within distance four of \(r\), so the same
bound holds for the order of that closed ball. The proof below uses
only degree bounds and paths of bounded length.

## Representatives

Let \(S=N(r)\) and \(F=G-(S\cup\{r\})\). The graph on \(S\) is a
matching plus isolated vertices, since a two-edge path there closes
to a square. Write \(t\) for the number of vertices in matched pairs,
and \(s=d-t\) for the number of isolates. Every vertex in \(F\) has
at most one neighbor in \(S\), called its label. Its degree in \(F\)
is at least two.

Select one representative in \(F\) per matched label (the set \(M\)),
and two per isolated label (the set \(U\)). These choices exist by
minimum degree. All representatives are distinct. The mates of the
two labels of a matching edge correspond to **partners** in \(M\).
Leave additional occurrences unselected. All path statements below
refer to simple paths in \(F\), regardless of shortcuts.

* Distinct representatives of one label cannot share a neighbor in
  \(F\). The two endpoints of a four-edge path, when both are
  representatives, have equal labels. Otherwise the path closes
  through the two labels and \(r\) to an octagon.
* A path between a member of \(M\) and a member of \(U\) cannot have
  length three. A path between nonpartner members of \(M\) cannot
  have length two, three or four. For length three use the extra
  matching edge on one end of the return via \(r\), and for length
  two use both matching edges. All label vertices used are distinct
  and outside \(F\). Partners cannot be adjacent, since that would
  give a square.

## Charge for matched labels

Write \(R_i\) for the vertices of \(F\) at distance exactly \(i\)
from \(M\) inside \(F\) and put \(h=|R_1\cap U|\). We show
\[
             |R_1| + |R_2\setminus U| \ \ge\ (4t+h)/3. \tag{1}
\]
Every two neighbors in \(M\) of a common vertex in \(F\) must be
partners, so at most two exist. A path on four vertices of \(M\)
would have its first and third, and its second and fourth, partners,
making its endpoints nonpartners at path length three. A triangle in
\(M\) would make adjacent vertices partners. Thus \(F[M]\) consists
of isolated vertices, edges and three-vertex paths.

A shared \(R_1\)-neighbor can only join two isolated partners. Indeed
if \(x,x'\) share \(b\) and \(x\) has a neighbor \(y\in M\), then
\(y,x,b,x'\) is a forbidden path between nonpartners. Two partners
share at most one neighbor by square exclusion. If they share one,
their other \(R_1\)-neighbors are outside \(U\) by the same three-edge
test. They therefore claim at least three distinct sites with at most
one in \(U\), enough for (1). An isolated vertex with no sharing claims
at least two sites. For any \(k\ge2\) private sites, \(k\ge(4+k)/3\).

For a leaf \(x\) of a nontrivial component of \(F[M]\) with neighbor
\(y\), all its \(R_1\)-neighbors are private to it among \(M\).
If there is only one, say \(b\), take a second neighbor \(c\ne x\)
of \(b\) in \(F\). This \(c\) cannot belong to \(M\) by privacy.
If in \(R_1\), it cannot touch \(x\) by uniqueness. Hence the three-edge
path from \(x\) through \(b,c\) to another representative in \(M\)
must end at its partner. Prepending \(y\) gives a four-edge path
between distinct matched labels. Thus \(c\in R_2\), and
\(y,x,b,c\) excludes \(c\in U\). These extra sites for distinct leaves
are distinct by the four-edge test through their private neighbors.

Each endpoint of an edge component therefore claims at least two
sites, enough for its share of (1). On a three-vertex component each
leaf has all its \(R_1\)-neighbors outside \(U\) by the three-edge test
from the opposite leaf. The two leaves together claim at least four
sites. The center can charge any of its own \(R_1\)-neighbors separately
including any contributions to \(h\). This proves (1).

## Charge for isolated labels

Put \(U_0=U\setminus R_1\), and \(X=V(F)\setminus(M\cup U\cup R_1\cup R_2)\).
The vertices selected from \(X\) below have a neighbor in \(U_0\).
We claim
\[
                          |X|\ge h+(s-h)/2 .                         \tag{2}
\]

We use a rule for two representatives with one label. If each has
a representative neighbor of a different label from its own, the two
neighbors must have the same label as one another. Otherwise the
two edges, the two-edge path through the common label, and the
four-edge route through the other labels and \(r\) give an octagon.
Coincident neighbors are ruled out by a square. Each of those external
neighbors is unique by fixing the other and applying square exclusion.

It follows that at most one member of each pair of \(U\) can touch
\(M\). The other member of a touched pair is isolated in \(F[U_0]\),
since no label in \(M\) is represented in \(U\). Thus there are
\(h\) such isolates. The \(s-h\) complete pairs give at least \(s-h\)
sites of degree at most one in \(F[U_0]\). To see this, if both sites
of a pair have degree at least two, they must be adjacent to each
other and have one external neighbor each, by the rule. These neighbors
form another complete pair. They cannot be adjacent by square exclusion
and have no other external neighbor by the same rule in reverse.
Each such compensating pair has degree one at both sites and serves
only one original pair.

A vertex \(b\in U_0\) cannot meet \(R_2\) outside \(U_0\), by the
three-edge test from \(M\). It has at most one neighbor in \(R_1\):
two would give a square or a four-edge path between distinct matched
labels. If it has one, \(b\) is isolated in \(F[U_0]\) by the three-edge
test. It needs a neighbor in \(X\), and each such neighbor is private
to \(b\) among \(U_0\) by the four-edge test from \(M\).

Form the incidence graph of \(U_0\) and \(X\). It is a forest, as in
[the marked proof](incidence.md). The argument only uses squares and
octagons. An alternating six-cycle contradicts the rules at distances
two and four. A six-edge alternating path starting in \(U_0\) forces
its four representatives to alternate between two distinct labels.
The first and last two-edge segments close via these labels to an
octagon. In particular any two sites of \(U_0\) in a tree are at
distance two or four there.

Call a site active if it has any neighbor in \(U_0\), including its twin.
Each incidence tree has at most two active sites. In fact two active
sites \(a,b\) in one tree must be adjacent in \(F\), and at least
one must be a leaf of \(F[U_0]\).

* At tree distance two, suppose they have neighbors \(a',b'\) in
  \(U_0\) other than one another. The neighbors are distinct by
  square exclusion. The four-edge path via the common tree neighbor
  forces equal labels on \(a',b'\). Both occurrences of that label
  are now used. The rule on external neighbors forces equal labels
  on \(a,b\), impossible at distance two.
* At tree distance four, \(a,b\) are twins. The middle representative
  cannot be active since it would be adjacent to both by the preceding
  case, giving a square through their label. If both have neighbors
  in \(U_0\) other than each other, the rule forces equal labels on
  these two neighbors. The route via their label is a second four-edge
  path with disjoint interior, giving an octagon.

Three active sites would consequently form a triangle with no leaf,
which is impossible by the pair assertion. Trees containing an isolate
with an \(R_1\)-neighbor supply at least one private site as already
shown. In every other nontrivial tree with \(i\) inactive and \(a\)
active sites, counting edges gives
\(i+a+|X_{\rm tree}|-1\ge2i+a\), hence \(|X_{\rm tree}|\ge i+a/2\).
Every isolate and every leaf of \(F[U_0]\) needs an incidence, proving
(2). All charged sites in \(X\) are within distance three of \(r\).

Finally \(|F|=t+2s+|R_1|-h+|R_2\setminus U|+|X|\). Combining (1)
and (2) gives \(|F|\ge 7t/3+5s/2-h/6\ge7d/3\). Adding \(S\) proves
the bound. In particular every dyadic-free graph of minimum degree
at least three satisfies this local restriction at every root.
