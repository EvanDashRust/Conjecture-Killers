# Using sixteen at a root incident to many triangles

**Written theorem.** Let \(G\) be finite, simple, of minimum degree at
least three and without simple cycles of lengths four, eight or sixteen.
At a vertex of degree \(d\), write \(t\) for the number of its incident
edges in triangles and \(s=d-t\). Then
\[
       |B_G(r,5)|-1\ \ge\ 4d+\max\{0,(4t-7s)/10\}.
\]
In particular when all incident edges lie in triangles, the coefficient
is at least \(22/5\). The [sharpness examples](four_d.md) show why
the same improvement is impossible using only four and eight.

Use the notation and proof of [the radius-four bound](four_d.md).
Choose the representatives \(M\) to maximize the number of edges
in \(F[M]\), before choosing \(U\). If a matched-label host in \(R_1\)
touches a member \(a\in M\) of a different label, the representative
of its own label has no neighbor in \(M\). Indeed such a neighbor would
have to be different from \(a\) but have its label by the external
neighbor rule. Replacing that representative increases the number of
edges. Thus any matched label at an \(R_1\) contact is its neighbor's
own label.

Group \(M\) into three-vertex paths, individual endpoints of edge
components, isolated pairs sharing a contact, and individual remaining
isolates. Allocate the cost \(C=|R_1|+|R_2\setminus U|\) by group as
in the radius-four proof. Each \(R_1\)-site belongs to a unique group.
Each \(R_2\)-site has a unique contact in \(R_1\), so it is assigned
unambiguously as well. The surplus of a group is its contribution
to \(C\) minus twice its size in \(M\). The total is \(E=C-2t\ge0\).
Consider first the groups other than three-vertex paths.

* At an endpoint of an edge component, a contact bearing the
  endpoint's own label is impossible by the two-edge path from the
  opposite endpoint. Unless some contact has an isolated label,
  all contacts are therefore unlabeled and the endpoint costs at least
  three by the same degree count as at a leaf of a three-vertex path.
* For an isolated member \(a\) with no sharing, zero surplus means
  exactly two contacts and no contribution to \(R_2\setminus U\).
  If neither contact has an isolated label, at least one is
  unlabeled, since two hosts of the label of \(a\) cannot share
  \(a\). A private contact has at most one neighbor in \(R_1\).
  Indeed any such neighbor touches \(a\) or its partner by the
  three-edge rule. Two touching the same one are impossible by a
  square, and one touching each gives a four-edge path between
  distinct members of \(M\). The unlabeled contact thus needs
  a neighbor in \(R_2\cap U\). Say this is \(u\) at contact \(x\).
  The other contact cannot have the label of \(a\) by the three-edge
  path from \(u\) through \(x,a\). So both contacts are unlabeled
  and both have a neighbor in \(R_2\cap U\). Neither contact can
  touch any \(R_1\) site, as proceeding from its \(U\)-neighbor through
  that site to \(M\) gives a forbidden three-edge path. Each contact
  therefore needs at least two neighbors in \(R_2\cap U\). All of
  these must have the same label by the four-edge paths via \(a\),
  impossible by square exclusion. This proves that some contact
  must have an isolated label.
* Isolated partners \(a,c\) sharing \(v\) have strictly positive
  surplus. Each has a private contact. Every private contact is
  unlabeled or bears its own representative's label by the three-edge
  path from the opposite partner. Each unlabeled private contact needs
  a further site in \(R_2\) by the at-most-one argument, necessarily
  outside \(U\) by the four-edge path from the opposite partner.
  With four contacts in total the surplus is **at least two**.
  Indeed, write \(x,x'\) for the two private contacts at \(a\) and
  \(y\) for the one at \(c\), interchanging the partners if necessary.
  At least one of \(x,x'\) is unlabeled by square exclusion. Two
  unlabeled private contacts already require two distinct extra sites.
  If only \(x\) is unlabeled, then \(x'\) cannot meet \(x\) or \(v\)
  by a square via its label and \(a\), or meet \(y\) by partner
  adjacency. Nor can it meet any outside contact by the three-edge
  rule. Thus \(x'\) also needs its own extra site. Five or more
  contacts give positive surplus immediately.

  With exactly three contacts let \(x,y\) be private at \(a,c\)
  respectively. A labeled private contact cannot meet \(v\) by a
  square through its label. Thus unless a labeled private contact
  meets the other private contact, both need further sites. In the
  exceptional case take \(x\) labeled. Then \(y\) is unlabeled by
  partner adjacency, so needs a further site. Also \(v\) is unlabeled
  by \(v,c,y,x\) and adjacency to both partners. It cannot meet
  \(x\) or \(y\) by square exclusion, nor an outside contact by the
  three-edge rule between matched representatives. Hence it needs
  a further site too, outside \(U\) by the three-edge path from
  \(x\) via \(a,v\). This gives at least five in all cases.

We will allow one deduction for each individual group of zero surplus
and for each shared pair with \(v\in U\). There are at most \(s\) deductions
altogether. Each requires a contact bearing an isolated label, the
contacts belong to different groups, and at most one host of each
such label meets \(M\).

## The forced returns

On every three-vertex path \(a,b,c\), take one contact \(x\in R_1\)
at each end. The contacts at the ends are unlabeled. If an end has
just one contact, select two neighbors of that contact in \(R_2\).
If it has several contacts, select one neighbor in \(R_2\) at the
chosen contact. This is possible since each contact has at most
one neighbor in \(R_1\) and needs degree at least three. All sites
\(e\) selected in \(R_2\) are unlabeled.
For example \(e,x,a,b,c\) would force the label of \(c\), whereas
\(e,x,a,b\) would then join matched nonpartner labels at length three.
For each such \(e\) choose two distinct neighbors \(z\) in \(F\) other
than \(x\) as targets. The seven-edge return from \(e\) is
\[
 e,x,a,b,c,\operatorname{label}(c),\operatorname{label}(a),r.
\]

**Extra returns for shared pairs.** Use each shared pair \(a,c\) of
surplus one with exactly three contacts and \(v\notin U\). Write \(x,y\)
for the contacts private at \(a,c\) respectively. No contact here
belongs to \(U\), since a private contact has a three-edge path to
the opposite partner. We take two targets for the pair.

* If both private contacts have neighbors in \(R_2\), select one
  such \(e\) at \(x\) and one such \(f\) at \(y\). Take one target at
  each, using a neighbor in \(F\) other than its private parent.
  These sites have degree at least two in \(F\) even if labeled.
* Otherwise suppose \(x\) has no neighbor in \(R_2\), interchanging the
  partners if necessary. As proved above, \(x\) must have the label of
  \(a\), must meet \(y\), and \(y\) needs a neighbor \(e\in R_2\).
  This \(e\) is unlabeled. The four-edge path \(e,y,c,v,a\) would
  force the label of \(a\), impossible at distance two from \(x\)
  via \(y\). Take two distinct targets at \(e\), using its neighbors
  in \(F\) other than \(y\).

The seven-edge return at \(x\) is
\[
 e,x,a,v,c,\operatorname{label}(c),\operatorname{label}(a),r .
\]
At \(y\) use the reversed roles of \(a,c\) and their private contacts,
always traversing the shared contact \(v\) between the partners.

**Disjoint targets.** Every selected site in \(R_2\) uses a private
parent. Its chosen targets lie outside \(M\cup R_1\cup U\) by layer
uniqueness and the three-edge path back to the matched representative
via that parent. All targets are in the closed radius-five ball.

No two selected sites at a single end share a target, by square
exclusion through their common parent. For opposite ends of one group
the path between the selected sites via both private parents and
the three-vertex route in the group has length six. The middle of
that route is \(b\) in a three-vertex component or \(v\) for a shared
pair. A common target would close this path to a simple octagon.
For different groups, the two seven-edge returns have disjoint
interiors. Their matched labels are two disjoint matching edges in
\(S\), and they use representatives and contacts of different groups.
Their only \(R_2\)-sites are the distinct starts. A common target
\(z\), even if itself a selected site elsewhere, is outside both
returns. The two returns and the passage through \(z\) would give
a simple sixteen-cycle.

Write \(N\) for the number of targets. Let \(h_c\) be the number of
exposed representatives in \(R_1\cap U\) touching centers of
three-vertex paths in \(F[M]\). Of the targets outside \(R_2\), at
most \(h_c\) were used to pay for the \(2h+q\) sites of \(X\) in
the radius-four proof.

Indeed consider such a used target \(z\in X\) of a selected site
\(e\) at \(x\), orienting either type of group so \(x\) touches \(a\).
The path \(a,x,e,z,y\) rules out contact with any \(y\in U_0\).
The only payments without a contact in \(U_0\) are the extra reservation
beside a single mark or the step 2 payment beside a double mark for a
pair of active twins. There is at most one such payment per exposed
label. Write \(p\) for the mark touching \(z\), \(y\in P\) for the
host that chose it, \(u\) for the twin of \(y\), and choose
\(a'\in M\) touching \(u\). If \(a'\) is outside the selected group, use
the nine-edge return
\[
 e,z,p,y,\operatorname{label}(y),u,a',
 \operatorname{label}(a'),\operatorname{partner}(\operatorname{label}(a')),r .
\]
The label of \(y\) is isolated in \(S\). The matching edge at the label
of \(a'\) is disjoint from that of \(a,c\), since the latter are partners
and \(a'\) is a distinct representative. In \(F\), the two sites \(z,p\)
lie in \(X\), the host \(u\) is a contact of another group, and \(y\)
lies in \(U_0\). None is an internal vertex of the seven-edge return,
including in the case of a shared contact \(v\). Thus the returns have
only their endpoints in common and form a simple sixteen-cycle.
Consequently \(a'\) must be in the selected group. This is impossible
for the shared pairs used here since none of their contacts is in
\(U\). In a three-vertex component it must be the center, since all
contacts at either end are unlabeled. This proves the payment bound.

Set \(D=|B_G(r,5)|-1-4d\). The radius-four count already spends \(E\)
of this surplus on \(C\), leaving at most \(D-E\) spare sites outside
\(R_2\). Consequently
\[
 N-h_c\le |R_2\setminus U|+D-E=2t-|R_1|+D .
\]

## Summing the costs

We claim
\[
           N-h_c+|R_1|+7E/3\ \ge\ (10t-7s)/3.
\]
Each end of a three-vertex path pays at least five. With one contact
it supplies four targets and the contact. With several contacts it
supplies two targets, at least two contacts and at least one unit of
surplus, since each of these contacts needs a distinct further site
in \(R_2\setminus U\). All contacts at the center can be ignored after
subtracting \(h_c\). Thus these groups pay at least ten apiece.

For a shared pair the target contribution is \(20/3\). With surplus
at least two, the contacts and the surplus alone give at least
\(3+14/3\). With surplus one and at least five contacts they give at
least \(5+7/3\). Four contacts cannot have surplus one. With three
contacts and surplus one, two targets give \(3+7/3+2\), unless the
shared contact is in \(U\), when we allow a deduction of \(7/3\).

Each positive-surplus individual gives at least \(1+7/3=10/3\).
A zero-surplus individual gives at least one and can use a deduction
of \(7/3\). At most \(s\) deductions are used, as shown above.

Combining the two inequalities with \(E\le D\) gives
\((10t-7s)/3\le 2t+10D/3\), which proves the theorem.
