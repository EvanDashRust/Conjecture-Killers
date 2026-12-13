# A local bound with arbitrary triangles

**Written theorem, 2026-12-11.** In a finite nonempty simple graph of
minimum degree at least three with neither a simple \(C_4\) nor a
simple \(C_8\), every vertex \(r\) of degree \(d\) satisfies
\[
                  |B_G(r,4)|-1\ \ge\ 7d/2 .
\]
Here the ball includes its center. The statement applies in particular
to any counterexample to Erdős 64, without assuming regularity,
triangle-freeness, minimality or connectivity. It strengthens
[the earlier representative count](arbitrary_root.md).

## Representatives and short paths

Write \(S=N(r)\), \(F=G-(\{r\}\cup S)\). Two consecutive edges in
\(G[S]\) would give a square, so \(S\) consists of \(t\) matched
vertices and \(s=d-t\) isolated ones. Each vertex of \(F\) has at most
one neighbor in \(S\), its *label* if present. Call a labeled vertex a
host. Nonhosts have degree at least three in \(F\), and hosts at least
two. Every matched label has at least one host and every isolated
label at least two.

We use the following rules on simple paths in \(F\) between hosts.

* At distance two along a path the labels must differ, by square
  exclusion. At length four they must agree, or the two label edges
  and the return through \(r\) complete an octagon.
* At length three, if one label is matched, the other must equal it
  or its mate. At length two, if both are matched they must be mates.
  For distinct labels outside the same matching edge, one can extend
  the return through \(r\) by one or two matching edges respectively,
  giving an octagon. Hosts of mate labels cannot be adjacent by
  square exclusion.
* If two hosts of one label each touch a host of a different label
  from their own, those two external neighbors are distinct and have
  equal labels. Coincidence gives a square. Different labels give
  an octagon using the two contacts, the two-edge path through the
  common label and the four-edge route via \(r\). Fixing one choice
  shows the other is unique, by square exclusion.

Choose one host per matched label, giving \(M\). Representatives of
mate labels are called partners. Write \(R_1,R_2\) for the vertices
at distance exactly one and two from \(M\) in \(F\). At most one host
of any isolated label touches \(M\), by the last rule and uniqueness
in \(M\). Choose two representatives per isolated label, giving \(U\),
choosing both outside \(R_1\) whenever possible. Thus each of the
\(h=|R_1\cap U|\) chosen contacts has exactly one other host of its
label in the entire graph.

Put \(U_0=U\setminus R_1\). Let \(V\subset U_0\) be the \(h\) other
representatives of the touched labels. The remaining \(W=U_0\setminus V\)
comprise \(j=s-h\) complete pairs. Let \(X\) consist of sites in
\(F\cap B_G(r,4)\) outside \(M\cup U\cup R_1\cup R_2\). Set
\[
 k=|R_1|,\qquad m=|R_2\setminus U|,\qquad \lambda=|X|-s .
\]

## The isolated labels give \(\lambda\ge0\)

Call a site of \(U_0\) active if it has a neighbor in \(U_0\). Every
site of \(V\) is inactive by the external-neighbor rule, applied with
its counterpart's contact in \(M\). A site of \(U_0\) has no neighbor
in \(R_2\setminus U\) by the length-three rule, and has at most one
neighbor in \(R_1\), by the length-four rule or a square. If it has
one, it is inactive by the length-three rule. It then needs a neighbor
in \(X\), and each such neighbor is private to it among \(U_0\), by
the four-edge path from \(M\) through \(R_1\). Every neighbor in \(F\)
of a site in \(U_0\) lies within distance three of \(r\).

The incidence graph \(D\) consisting of edges between \(U_0\) and
\(X\) is a forest. An alternating six-cycle violates the two- and
four-edge rules. An alternating six-edge path starting in \(U_0\)
forces its four representatives to alternate between two distinct
labels. Its first and last two-edge segments close through these
labels to an octagon. This excludes all longer cycles, and squares
are already forbidden.

Two active sites in one tree of \(D\) are adjacent in \(F[U_0]\)
and at least one has degree one there. Indeed, at tree distance two,
if each has a neighbor in \(U_0\) other than the other site, these
neighbors are distinct by square exclusion and are twins by the
four-edge path via the common tree neighbor. They exhaust both
occurrences in \(U_0\) of their label. The external-neighbor rule
would force the original sites to share a label, impossible at
distance two. At tree distance four the original sites are twins.
The middle representative is inactive, since otherwise it would be
adjacent to both by the distance-two case, a square through their
label. If both original sites have other neighbors in \(U_0\), these
are twins by the external-neighbor rule. The second four-edge path
through their label is internally disjoint from the first, giving
an octagon. Three active sites in one tree would therefore form a
triangle with no degree-one site, impossible.

Give each isolate of \(F[U_0]\) weight one, and each leaf weight one
except for weight \(1/2\) when its neighbor is also a leaf. Give all
others zero. Each tree of \(D\) has at least as many \(X\)-sites as
its total weight. A site having an \(R_1\)-neighbor has private
resources as above and constitutes the only representative of its
tree. Otherwise in a nontrivial tree with \(i\) inactive and \(a\)
active sites the edge count gives
\(i+a+|X_{\rm tree}|-1\ge2i+a\). The active weight is at most one
by the preceding paragraph. Every positive-weight site requires
an incidence.

Each complete pair contributes at least one on average. An isolate
or two leaves suffice. A leaf paired with a nonleaf of degree at least
two must be adjacent to it, or the nonleaf has two external neighbors
contrary to the external-neighbor rule. If both sites have degree at
least two, they must be adjacent with one external neighbor each.
Those neighbors are twins, are nonadjacent by square exclusion, and
have no further external neighbors by the same rule in reverse.
Their pair contributes two and can compensate only this one pair.
Together with the \(h\) isolates in \(V\) this proves \(|X|\ge h+j=s\).

## Second incidences beyond the touched labels

For each \(v\in V\) choose an \(X\)-neighbor \(p_v\) private to \(v\)
among \(U_0\) if possible. If none exists, \(v\) has no \(R_1\)-neighbor
and has at least two \(X\)-neighbors. Pick any two. Their other
representatives are distinct by square exclusion and twins by the
four-edge path through \(v\). Thus these are members of \(W\), and
each of the two \(X\)-neighbors has just one other representative,
by fixing the choice on the opposite side. There cannot be a third
such neighbor since only two occurrences exist. Pick either for
\(p_v\). Distinct such \(v\) use disjoint pairs in \(W\), since sharing
a representative gives a four-edge path between distinct labels of
\(V\). Consequently the \(p_v\) are distinct, each touches only its
own \(v\) in \(V\), and collectively they have at most \(j\) further
incidences into \(W\).

Let \(\beta\) count the \(p_v\) that are nonhosts. Apart from their
designated contacts in \(V\), the \(p_v\) have at least \(h+\beta\)
incidences in \(F\), all within the radius-four ball. None goes to
\(M\) or \(R_1\). Apart from the at most \(j\) incidences into \(W\),
their targets lie in \(X\) or \(R_2\setminus U\). No target receives
two, by the four-edge path between distinct sites of \(V\). Therefore
\[
       h+\beta\le |X|+m+j,\qquad \beta\le m+2j+\lambda .          \tag{1}
\]

## The matched labels give \(4k+3m-6t-2h+\beta\ge0\)

The graph \(F[M]\) consists of isolated sites, edges and three-vertex
paths. Two representatives sharing a neighbor must be partners.
This rules out degree three, triangles and four-vertex paths, the last
also using the three-edge rule. A shared \(R_1\)-neighbor occurs only
for isolated partners, since an additional edge in \(M\) would extend
their two-edge path to a forbidden three-edge one. There is at most
one shared site for each pair. Every site of \(R_2\) touches just one
site of \(R_1\), by a square or the four-edge rule between distinct
members of \(M\).

Group the members of \(M\) as follows. Keep each three-vertex path
together, take each endpoint of an edge component separately, group
isolated partners sharing a neighbor together, and take all other
isolates individually. Allocate each \(R_1\)-site and its \(R_2\)
neighbors to the group it meets. Allocate each chosen \(p_v\) to the
group of the \(R_1\cap U\) counterpart of \(v\). In the next four
cases \(t,k,m,h,\beta\) denote the **local** counts. We check
\[
                      4k+3m-6t-2h+\beta\ge0 .                    \tag{2}
\]

For a leaf \(x\) of a nontrivial component, a site \(b\in R_1\)
touching \(x\) has no \(R_1\)-neighbor except another site touching
\(x\). Otherwise \(x,b,b',z\) forces \(z\) to be the partner of \(x\),
and prepending the neighbor of \(x\) in \(M\) violates the four-edge
rule. At most one such neighbor touching \(x\) is possible by square
exclusion. All \(R_2\)-neighbors of \(b\) are outside \(U\) by the
three-edge rule starting from the neighbor of \(x\) in \(M\).

* **Three-vertex path.** Write it \(y,c,x\). Every \(R_1\)-site \(b\)
  at \(x\) is a nonhost. A label there would have to be the label
  of \(y\) or its mate by \(y,c,x,b\), while \(c,x,b\) would require
  the mate of the label of \(c\). Thus \(b\) has degree at least
  three in \(F\). A sole such \(b\) needs two \(R_2\)-neighbors,
  and with several each needs at least one. Each leaf contributes
  at least three to \(k+m\). Only the center can contribute to \(h\).
  Hence \(k+m\ge6+h\) and \(k\ge2+h\), sufficient for (2).
* **Endpoint of an edge component.** Here \(k\ge1\), \(k+m\ge2\).
  Each \(b\in R_1\cap U\) touching this endpoint \(x\) has no
  \(R_1\)-neighbor, since the route from the opposite endpoint via
  \(x\) and that neighbor to \(b\) has length three. Thus \(m\ge h\).
  Moreover \(p_v\) for its twin \(v\) cannot be a host. The label
  of \(b,v\) has no third occurrence, so the external-neighbor rule
  would give \(p_v\) the label of \(x\). Applying it to \(x,p_v\)
  with the opposite endpoint and \(v\) is impossible. Hence
  \(\beta=h\), giving (2).
* **Single isolate.** Here \(k\ge2\) and \(h\le k\). Only
  \(k=h=2,\ m=0\) needs an extra check. Both contacts have different
  labels by square exclusion. As above, a labeled \(p_v\) would
  have the isolate's label, and then the other contact and \(v\)
  would have equal labels. Thus \(\beta=2\).
* **Isolated partners sharing \(z\).** Here \(k\ge3\) and \(h\le1\),
  since the other contacts are excluded from \(U\) by the length-three
  path from the opposite partner via \(z\). The only problematic
  counts are \(k=3,m=0,h=1\). Write \(x,y\) for the partners and
  \(a,b\) for their respective private \(R_1\)-neighbors. Now
  \(z\in U\). A neighbor of \(a\) in \(R_2\) would be outside \(U\)
  by the four-edge path starting \(y,z,x,a\), contradicting \(m=0\).
  Its only possible \(R_1\)-neighbors are \(z,b\), since a path
  \(x,a,a',x'\) to another member of \(M\) forces \(x'=y\).
  The edge \(ab\) is excluded by \(z,x,a,b,y\). Thus \(a\) has
  just \(x,z\) as neighbors in \(F\), and likewise \(b\) has just
  \(y,z\). In particular \(a\) is a host. The path \(a,x,z,b,y\)
  forces it to bear the label of \(y\), impossible adjacent to
  the representative of the mate label.

Summing (2) and using (1) gives
\[
   6t+2h\ \le\ 4k+3m+\beta\ \le\ 4(k+m)+2j+\lambda .
\]
The radius-four ball beyond \(r\) has
\[
\begin{aligned}
 d+t+2s+k-h+m+|X|
 &\ \ge\ d+t+3s-h+\tfrac32t+\tfrac12h-\tfrac12j+\tfrac34\lambda\\
 &=\tfrac72d+\tfrac34\lambda
\end{aligned}
\]
vertices, using \(j=s-h\). This proves the claim.
