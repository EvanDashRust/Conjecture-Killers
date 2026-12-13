# A radius-four bound allowing arbitrary triangles

**Written proof, 2026-12-11.** Let \(G\) be a nonempty finite simple graph of
minimum degree at least three with no simple \(C_4\) or \(C_8\). For every
root \(r\) of degree \(d\), its closed ball of radius four has order at least
\[
                    2+\left\lfloor 18d/5\right\rfloor .
\]
In particular \(|V(G)|-1>7d/2\). This is a necessary condition on a
counterexample to Erdős 64. It does not bound the order from above.

Use the [representatives and path rules](arbitrary_root.md) with the
following choice. For \(S=N(r)\), let \(t\) count the members of the
matching in \(G[S]\) and \(s\) its isolates. Thus \(d=t+s\). In
\(F=G-(\{r\}\cup S)\) select one host per matched label (the set \(M\)),
then two per isolated label (the set \(U\)), **minimizing**
\(h=|U\cap R_1|\), where \(R_i\) is the distance-\(i\) layer from
\(M\) inside \(F\). Write
\[
 U_0=U\setminus R_1,\quad
 X=V(F)\setminus(M\cup U\cup R_1\cup R_2),\quad
 C=|R_1|+|R_2\setminus U|,\quad q=s-h .
\]
Write \(X_4\) for the part of \(X\) within distance four of \(r\).
Every neighbor of \(U_0\) in \(X\) is in \(X_4\).

The path rules hold for any actual hosts, including unselected ones.
In particular a three-edge path between a matched host and an isolated-label
host is impossible. At two matched ends of such a path, the labels must
coincide or be partners. Two matched ends at distance two along a path
also require the same matched pair, and the same label there is impossible
by square exclusion. These statements follow by closing through the
matching edges and \(r\), using only paths in \(F\) for the given segment.

The external-neighbor rule in the earlier proof also applies to any two
hosts of one label with host neighbors of labels different from their own.
The neighbors are distinct and have the same label as one another, and
each is the unique such neighbor on its side. This uses a physical
octagon and square exclusion, with no triangle restriction.

## The matched labels

We prove
\[
                  C\ge \max(2t,h).                              \tag{1}
\]
The second bound follows from \(h\le |R_1|\). For the first,
use the splitting of \(F[M]\) into isolated vertices, edges and
three-vertex paths in the earlier proof. Any extra \(R_2\)-sites charged
here are reached via private contacts in \(R_1\). Charges from different
members of \(M\) cannot coincide by the four-edge rule. Two contacts
of a single member cannot share such a site by square exclusion.

* **Isolated vertex with no shared contact.** It has at least two
  contacts in \(R_1\) by minimum degree.
* **Isolated partners sharing a contact.** The earlier proof gives at
  least three contacts with at most one in \(U\). If precisely three,
  write them \(x,v,y\) with \(v\) shared by partners \(a,c\), and
  \(x,y\) private at \(a,c\) respectively. A label at \(x\) can only be
  that of \(a\), by \(x,a,v,c\) and the square which the label of \(c\)
  would create at \(a\). Then \(x\) cannot meet \(v\) by a square through
  this label. The same holds on the other side. If both private contacts
  have labels they cannot meet each other since the labels are partners.
  An unlabeled \(x\) needs two more neighbors in \(F\), and cannot meet
  both \(v,y\), by the square \(a,x,y,v,a\). Hence some private contact
  needs a neighbor beyond these sites and the two partners. It cannot be
  in another block of \(R_1\), by the three-edge rule between nonpartners
  in \(M\). It lies in \(R_2\setminus U\), since a neighbor there of
  \(x\) has a four-edge path to \(c\) via \(x,a,v\), and similarly for \(y\).
  Thus the pair claims at least four sites.
* **Leaf \(a\) of a nontrivial component, with neighbor \(b\) in \(M\).**
  Its contacts are private. Any further neighbor of a contact other than
  \(a\) or another contact of \(a\) is in \(R_2\setminus U\). Indeed,
  another block of \(R_1\) would give a three-edge path from \(a\)
  to its partner and hence a forbidden four-edge path from \(b\).
  A site in \(U\) is excluded by the three-edge path from \(b\).
  In particular a unique contact must supply at least one extra site.
  This gives two sites per leaf on an edge component.
* **Three-vertex path \(a,b,c\) in \(M\).** Every private contact \(x\)
  at \(a\) is unlabeled. The path \(x,a,b,c\) would restrict its label
  to the pair of \(a,c\), but then \(x,a,b\) joins nonpartner matched
  labels at length two. Thus \(x\) has at least two further neighbors in
  \(F\). Whether there are one, two, or at least three contacts at \(a\),
  this gives a total of at least three sites by the leaf argument.
  The opposite leaf gives three more. The center can charge all its
  own contacts separately, including any in \(U\).

## The isolated labels

Call a label **exposed** when a chosen host \(u\in U\) meets \(M\).
There is at most one such host even among all occurrences of this label.
Otherwise the external-neighbor rule would force two members of \(M\)
to have the same label. Since \(h\) was minimized, every exposed label
has exactly two hosts in all of \(F\). Let \(P\subset U_0\) be the
\(h\) other hosts \(y\) of the exposed labels. The remaining \(q\)
labels contribute complete pairs to \(U_0\).

First, \(|X_4|\ge h+q=s\). Strengthen the incidence-tree count in the earlier
proof. In \(F[U_0]\) give weight one to each isolate and each leaf, except
that the two ends of an isolated edge each have weight one half. All
other weights are zero. The weight fits in the incidence trees on
\(U_0,X\). In a tree containing an isolate with an \(R_1\)-neighbor all
its contacts in \(X\) are private to it. In any other nontrivial tree
with \(i\) inactive hosts, there are at least \(i+1\) sites in \(X\) by
the earlier edge count. Two active hosts there must be adjacent, so
their total weight is at most one. Every positive-weight host has a
contact in \(X\).

Each member of \(P\) is an isolate. A complete pair contributes weight
at least one if it has an isolate or two leaves. If it has a leaf and a
nonleaf of degree at least two, these two must be adjacent, since
otherwise the nonleaf has two external neighbors despite the external
neighbor of the leaf. The leaf therefore has weight one. A pair of
degree-at-least-two hosts is compensated by a separate pair of leaves
as in the earlier proof. Both compensating leaves meet nonleaves, hence
weigh one each, and no compensating pair is used twice.

### Additional neighbors of exposed hosts

We now show \(|X_4|\ge 2h\). A contact of \(y\in P\) is a neighbor
\(x\in X\), and it is private if \(y\) is its only neighbor in \(U_0\).
Every neighbor of a contact outside \(U_0\) and inside \(F\) lies in
\(X_4\). Indeed the contact cannot meet \(M\) or \(R_1\) by distance,
and a neighbor in \(R_2\setminus U\) gives a four-edge path from
\(y\) to \(M\). Every member of \(P\) has a contact by the degree and
privacy rules in the earlier proof.

**Degree-two contacts.** A contact \(z\) of degree two in \(F\) must
have a label by minimum degree. It cannot have the label of its host
\(y'\in P\), already exhausted on \(y'\) and its twin \(u'\in R_1\).
Applied to \(u',y'\), the external-neighbor rule forces the label of
\(z\) to equal that of the unique \(a\in M\) touching \(u'\). Applied to
\(a,z\), it forces each to have just one external neighbor, respectively
\(u'\) and \(y'\). In particular \(z\) is private and \(y'\) has at most
one degree-two contact. Distinct degree-two contacts have distinct
matched labels, since they would otherwise force the same \(a\) to
touch different exposed hosts.

Suppose a contact \(x\) of \(y\in P\), \(y\ne y'\), meets such a \(z\).
Then \(y\) has no neighbor \(b\) in \(R_1\). Otherwise, taking a matched
representative \(c\) at \(b\), the path \(z,x,y,b,c\) gives \(c=a\).
Here \(b\ne u'\), since \(u'\) already has the unique external neighbor
\(a\). This gives the simple octagon
\[
                z,x,y,b,a,u',\operatorname{label}(u'),y',z .
\]
Thus \(y\) has at least two contacts. Every other contact \(v\ne x\)
of \(y\) is private by extending \(z,x,y,v\) to any other host in \(U_0\).
At most one contact of \(y\) can meet a degree-two contact of a different
member of \(P\). Two such degree-two contacts would have equal labels
by the four-edge path through \(y\), or a single one would give a square.

**Choosing marks.** First mark every degree-two contact, one for each
member of \(P\) that has one. For each remaining member mark one private
contact avoiding adjacency to the degree-two contacts, if it has any
private contact. This choice is possible. If a private contact must be
avoided, the preceding paragraph gives another private contact that
works. If there is no private contact, none of its contacts is adjacent
to a degree-two contact, by that same paragraph. In this last case mark
two contacts. They exist since a host meeting \(R_1\) has only private
contacts. The two marks have distinct additional neighbors in \(U_0\),
necessarily twins by square exclusion and the four-edge path through
their common host. Thus each mark has exactly one additional host from
a complete pair. In particular marks chosen for different members of
\(P\) are distinct.

Every vertex of \(X\) meets at most one mark. Two marks of one \(y\)
would give a square. Marks of different \(y\)'s would give a four-edge
path between distinct exposed labels.

**Two sites per exposed label.** A member of \(P\) with two marks has its
two sites. A single mark \(x\) of degree at least three in \(F\) needs at
least two neighbors in \(X_4\), including an unmarked site. A degree-two
mark with an unmarked neighbor in \(X_4\) can also take that site. All
these claims are distinct by the one-mark-neighbor rule.

The only remaining case is two adjacent degree-two marks \(x,z\). For
the host \(y\) of \(x\), the octagon argument above supplies a second,
private contact \(v\), which is unmarked. This contact has no marked
neighbor. A mark \(w\) of another exposed host \(y''\) would give a
forbidden path \(x,y,v,w,y''\) from a matched to an isolated label at
length four, and \(x\) already has both its neighbors. Thus these extra
sites do not interfere with the previous claims and are distinct by
privacy. The symmetric argument works for the host of \(z\).

## Combining the charges and testing equality

Write \(n_4\) for the order of the closed ball. Counting its disjoint
parts gives
\[
 n_4-1=2t+3s+C-h+|X_4|,\qquad
 C\ge\max(2t,h),\qquad |X_4|\ge\max(s,2h).
\]
Using \(C\ge2t\) and \(|X_4|-h\ge s/2\) yields \(4t+7s/2\).
Using \(C\ge h\) and \(|X_4|\ge s\) yields \(2t+4s\).
Their weighted average with weights \(4/5,1/5\) is \(18d/5\).

In fact equality is impossible. It requires
\[
 t=d/5,\qquad s=4t,\qquad C=h=2t,\qquad |X_4|=s=2h.
\]
Consequently \(R_1\subseteq U\) and \(R_2\subseteq U\). Partners
cannot share a contact since their private contacts would be outside
\(U\). No nontrivial component in \(F[M]\) can exist. For a leaf, each
contact needs another neighbor, hence another contact of that same
leaf by the leaf argument above. Adjacency of two such contacts in
\(U\) violates the three-edge rule from the other end of the leaf edge.
Thus each member of \(M\) has exactly two contacts in \(U\) by counting.
At least one of their two twins in \(P\) has no neighbor in \(R_1\).
Indeed the only possible such neighbor is its own twin by the
external-neighbor rule, and using both would give a four-edge path
between different exposed labels.

No mark can have degree two in \(F\), since its corresponding member of
\(M\) has two external neighbors. A single mark has at least two neighbors
in \(X_4\), and a double mark has at least one there because it must be
unlabeled. For the latter assertion, a label at any contact would give
the same external-neighbor contradiction as for degree-two contacts.
There are exactly as many unmarked sites in \(X_4\) as single marks.
Each single mark needs at least one such site and each such site can meet
at most one mark. Thus every unmarked site meets a mark, every single
mark needs a marked neighbor as well, and the double marks can only use
marked neighbors. Every site in \(X_4\) therefore has a marked neighbor.

It follows that no site in \(X_4\) meets an active host of \(U_0\).
Otherwise the exposed host of its marked neighbor, the mark, the site,
the active host, and an internal host neighbor of the active host form a
simple four-edge path. The last host cannot equal the first since the
first is isolated in \(F[U_0]\), and it cannot share the first host's
label since that label appears only once in \(U_0\).

Take the incidence tree of a member of \(P\) having no \(R_1\)-neighbor,
whose existence was just proved. All its hosts are inactive, and none
can have an \(R_1\)-neighbor since that would make all its contacts
private to it. Each host in this tree has incidence degree at least
two. It therefore contains strictly more sites of \(X_4\) than hosts,
giving strict surplus over the weight count. This contradicts
\(|X_4|=s\) and finishes the proof.
