# Eliminating triangles from the radial charge

1 January 2027 UTC. This strengthens [the binary child count](radial_count.md) by allowing arbitrarily many triangles at **zero charge**. We use a potential on the mandatory tree. The only forbidden cycles used are actual C4 and C8. The finite table below is a local inequality on at most four grandchildren and has a small [replay](radial_check.py).

## 1. Statement and boundary form

For any finite connected simple graph G avoiding C4 and C8, at any choice of root, use n, z, \(\sigma\), x and e from [the count](radial_count.md#1-result). Thus z counts degree-below-three sites, \(\sigma\) is the sum of positive degree excesses over three, x counts multiple-parent mergers of mandatory jump at least five and e counts horizontal edges of mandatory LCA height above two. Then
\[
               \boxed{n\le54+22z+106\sigma+70x+44e.}               \tag{1}
\]
No radius, treewidth, maximum degree or order comparison is assumed. Every long merger is counted once in x, regardless of its number of inward neighbors. In particular even the subcubic specialization allows triangles and needs no C16 exclusion.

If A is a nonempty connected vertex set in a graph of minimum degree at least three, use the actual induced graph \(G[A\cup\partial A]\), where \(\partial A\) consists of distinct outside neighbors. Then
\[
     |A|\le54+21|\partial A|+106\sigma+70x+44e.                     \tag{2}
\]
The three terms on the right after the boundary are local to this induced graph. This charges the degree deficiency of any exterior label just once. Its true degree excess in the induced graph is retained. On an induced ball of radius r in a graph with at most \(d_0\) original deficient vertices, \(z\le a_r+d_0\), giving
\[
              n_r\le54+22a_r+106\sigma_r+70x_r+44e_r+22d_0.
\]
This is a linear demand for long mergers, deep horizontal edges or degree excess at every root of a growing weakly separated region.

## 2. Geometry and the potential

Use the dominator tree D, the sets U, S, X and the actual child counts \(q_v\) from [the local structure](radial_count.md#2-local-structure-of-the-incidences). In particular \(q_v\) counts just the children in U, vertices whose **only** inward neighbor is v. There may be further D children. A short merger in S has jump three, uses distinct branches via two unique-inward steps, and is a direct child of its jump root in D. The endpoints of a horizontal edge of height one are siblings in U. A height-two horizontal edge or an inward edge into S uses as its equal-layer contact a W site two unique-inward steps below a vertex with at least two U children. These are all possible geometries after exempting deep horizontal edges and inward edges into X.

For U and S, call an index damaged if it has degree different from three, or has a deep horizontal incidence or an actual outward edge into X. Write \(B_U,B_S\) for the counts of these two exceptional incidence types at U and S respectively, so
\[
                   B_U+B_S\le 2e+\sum_{X} p_v\le2e+3x+\sigma_X .
\]
Here \(\sigma_J=\sum_{v\in J}s_v\) for \(s_v=(\deg v-3)_+\), and \(p_v\) counts inward neighbors. Let \(z_J\) count low vertices in a set J.

Give the root and X potential zero, and every S site potential 10. On a U site v define \(\phi_v\) as follows.

* \(q_v=0\) gives \(-1\), and \(q_v\ge3\) gives \(-3\).
* \(q_v=1\) gives \(-2,9,10\) when the sole U child has respectively zero, one, or at least two U children.
* When \(q_v=2\), let u and t be the two U children. Let b be the bit for actual adjacency of u and t. Use the sorted pair of numbers \(q_u,q_t\) in this table.
\[
\begin{array}{c|rrrrrr}
  (q_u,q_t)&00&01&02&11&12&22\\ \hline
  b=0&-3&6&3&5&6&11\\
  b=1&-3&6&-&11&-&-
\end{array}
\]
A dash or larger number gets \(-3\). There is one increase at \(b=0,11\). If u and t have horizontal edges to two distinct vertices \(u',t'\in U\), respectively, whose sole inward neighbor is the **same** vertex \(v'\ne v\), assign 15 in place of 5. These edges and neighbors give the actual path \(u-u'-v'-t'-t\). Neither \(u'\) nor \(t'\) can be u or t by the different unique parents. This is the *flag* in the table below.

A flagged v cannot support a short merger. Indeed that merger would join the same u and t by a four-edge path using two W sites and the merger. The three open sites of this path are deeper than u and t, whereas the displayed four-edge path has all sites at their depth or earlier. They make a simple C8.

## 3. The local gain

Write
\[
                      g_a=\sum_{v\text{ child of }a\text{ in D}}\phi_v-\phi_a .
\]
We want \(g_a\ge1\). X children may be ignored, and S children each give 10. All claims here are local in D with the actual physical checks of §2.

**Single U child.** For \(a\in U,\ q_a=0\) the inequality is automatic. For \(a\in U\cup S,\ q_a=1\) let u be its U child. Assume no U grandchild reached by two U steps is damaged, and \(\deg u\le3\). When \(a\in S\), assume u itself is undamaged. In this last case \(q_u=2\), since it has no sibling in U, and its parent is not in U, so no height-two or short-merger cost can use u.

For \(q_u=0\) we have \(\phi_a=-2,\phi_u=-1\). For \(q_u=1\), the sole U child w of u has no sibling, and cannot have a height-two or short-merger cost since \(q_a=1\). It follows that \(q_w=2\), so \(\phi_a=9,\phi_u=10\). Finally if \(q_u=2\) the two grandchildren have no costs of height two or to short mergers, again since \(q_a=1\). They each have two U children or, if adjacent, one each. In both cases \(\phi_u=11,\phi_a=10\). This proves the gain.

**Two U children at \(a\in U\).** Again assume no U grandchild reached by two U steps is damaged, and both U children have degree at most three. Name the U children u,t and let \(i=q_u,j=q_t\). Put b equal to their adjacency bit, so \(0\le i,j\le2-b\). Let W consist of their \(i+j\) U children. All short mergers rooted at a use one W on each side. The actual incidences on each W site, apart from its inward edge and its U children, consist exactly of

* a possible horizontal edge to a sibling in W,
* horizontal edges to W sites on the other side,
* edges to mergers rooted at a.

On each cross pair of W sites independently enumerate no edge, a horizontal edge, a merger with these two parents, or both. A second merger on the same pair would make a square. The sibling edge is optional on each side of size two. Reject any incidence count above three on u,t or W, and reject every C4 or C8 in this subgraph including the edges to a. For flagged a reject every merger as just proved. The lists are a superset of the possible local data.

For each W site w the number \(q_w\) is exactly three minus its degree in this subgraph. Compute the two child potentials from these counts. A guaranteed flag at one child uses the two W sites in its branch with distinct horizontal contacts in the opposite W branch. Any further genuine flag only increases the corresponding child contribution. The following are all table minima, including 10 per merger. The input counts are ordered by side before symmetry, the table combines both orders.
\[
\begin{array}{c|c|c|r|r|r}
 b&\{i,j\}&\text{flag at a}&\text{patterns}&\phi_a&
      \min\sum_{\text{child}}\phi\\ \hline
 0&00&0&1&-3&-2\\
 0&01&0&2&6&9\\
 0&02&0&4&3&10\\
 0&11&0&4&5&6\\
 0&11&1&2&15&18\\
 0&12&0&32&6&11\\
 0&22&0&82&11&12\\
 1&00&0&1&-3&-2\\
 1&01&0&2&6&9\\
 1&11&0&2&11&20
\end{array}
\]
This gives \(g_a\ge1\) at all these nodes. The [standalone exact calculation](radial_check.py) enumerates just the listed optional incidences, recomputing forbidden cycles as simple paths with closing edges. In the critical \(b=0,22\)-children row, two cross-branch horizontal links and one sibling edge can give one child with score \(-3\). The other then has score 15, exactly sufficient. Counting only the four degrees would miss this correction.

## 4. Paying failures once

The total of the \(g_a\)'s is zero by the potential of the root. Thus
\[
                       n\le\sum_a(1-g_a)_+ .
\]
In all cases the shortfall at a is at most \(1+\phi_a+3q_a\), by the lower bound \(-3\) on U and nonnegative contributions from all other children. We list the payments.

* The root pays at most \(10+3s_o\). Sites of X pay at most \(4x+3\sigma_X\) in total, since \(p_v\ge2\).
* A site of S with \(q=0\) pays at most 11. For \(p_v=2\) it must be low or have an exceptional incidence counted in \(B_S\), since it cannot be a height-one or height-two endpoint or a W of another short merger. Write \(S_3\) for the other sites of S with \(p_v\ge3\), including those with nonzero q. Charge at most \(11(z_S+B_S+|S_3|)\). A site of S with \(q\ge2\) pays at most \(11+3q\le17s_v\), since \(q\le1+s_v\).
* A U site with \(q\ge3\) pays at most \(3q-2\le7s_v\), since \(q\le2+s_v\).
* For the tests in §3 that can fail, the shortfall is at most 22. The failure needs a U child of degree above three, a damaged U child of an S site, or a damaged grandchild reached by two U steps. Each U site has only one physical inward parent. It therefore pays at most once as the damaged child of S or as a damaged grandchild reached by two U steps, since those two roles require its parent to lie in disjoint sets. A high U site can pay once more in the child-of-U role. The total is at most \(22(z_U+B_U+2\sigma_U)\).

To count \(S_3\), only a with \(q_a\ge3\) can supply them. As in [the branch count](radial_count.md#3-two-estimates-at-a-branch),
\[
       \sum_{a:q_a\ge3}|W_a|\le
       2\sum_{a:q_a\ge3}q_a+\sigma_U\le6+7\sigma .
\]
Each such W site has at most \(2+s_w\) spendable incidences after its inward edge. Thus \(3|S_3|\le2(6+7\sigma)+\sigma_U\le12+15\sigma\). This pays those mergers even when the root has many physical neighbors.

Finally \(B_U+B_S\le2e+3x+\sigma_X\). Outside \(11|S_3|\), the coefficients on the disjoint excess masses \(\sigma_U,\sigma_S,\sigma_X,s_o\) are at most \(51,17,25,3\), respectively. Adding \(11|S_3|\le44+55\sigma\) proves (1), including the singleton.

## 5. Scope

The calculation leaves three escape terms in place of the four in Pass 791. In particular triangles cannot by themselves support arbitrarily long weakly separated corridors with sublinear remaining exceptions. A dense region of long jumps or deep horizontal edges can still evade the bound. All statements are on actual induced regions, and no conversion of radial growth into arbitrary-set expansion is made here.

Run `python -B radial_check.py` for the [table and physical controls](radial_check.txt). The separate audit of the original source is [here](radial_audit.md).
