# A radius-independent count by unique inward children

1 January 2027 UTC. The argument uses the shortest-path geometry of [Pass 782](https://github.com/EvanDashRust/Conjecture-Killers/blob/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-782.md) and the short merger classification of [Pass 784](https://github.com/EvanDashRust/Conjecture-Killers/blob/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-784.md). It replaces the path-union estimate in [Pass 791](https://github.com/EvanDashRust/Conjecture-Killers/blob/2aecaa89/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-791.md). We give the proof from the graph definitions. It needs neither the rooted width-six computation nor an order comparison.

## 1. Result

Let G be finite, connected, simple, without cycles of length four or eight. Root at any vertex o. Degrees below are degrees in G. Use the following quantities.

* \(z=\#\{v:\deg v<3\}\), \(s_v=(\deg v-3)_+\), \(\sigma=\sum_v s_v\).
* \(x\) counts vertices with at least two inward neighbors and mandatory jump at least five. The jump is the distance difference from a vertex to its closest strict dominator in the shortest-path DAG toward o.
* \(e\) counts actual horizontal edges at mandatory LCA height greater than two. \(T\) counts triangles.
* \(t_1\) counts height-one horizontal edges. Let \(t_{23}\) count triangles made by a height-two horizontal edge and the two edges to a common outward neighbor which is a jump-three merger with exactly two inward neighbors.

Then
\[
             \boxed{\displaystyle n\le36+8z+25x+16e+
                              16t_1+7t_{23}+52\sigma .}          \tag{1}
\]
In particular one may replace the two triangle terms by \(16T\). No degree bound is required. With maximum degree at most three the last term vanishes. For example a connected triangle-free subcubic graph under these two cycle exclusions with every jump at most three and every horizontal edge of height at most two has \(n\le36+8z\).

For an induced ball of radius \(r\ge1\) at o, let \(n_r\) denote its size and \(a_r\) its last sphere size. Use \(x_r,e_r,\sigma_r,T_r\) inside the ball. If there are at most \(d_0\) original sites of degree below three, then
\[
       n_r\le36+8a_r+8d_0+25x_r+16e_r+16T_r+52\sigma_r .          \tag{2}
\]
All shortest paths to o from inside this ball stay in the ball, so the jumps and LCA heights there agree with the original ones. The low-site bound is by actual sites, since all earlier spheres keep their full stars. In the notation \(A_r=14\sigma_r+4x_r+2e_r+2T_r+d_0\) of Pass 791, (2) gives \(n_r\le36+8a_r+8A_r\).

## 2. Local structure of the incidences

Write \(p_v\) for the number of actual inward neighbors, those one layer closer to o. A vertex dominates v if it is on every v-to-o shortest path. Dominators of one vertex form a chain in order of distance to o, since each such path contains them all. If a nearer vertex on this chain did not dominate a farther one, a fixed shortest prefix to the latter followed by a shortest path missing the former would contradict domination. Thus the closest strict dominator defines a tree, and a nonroot vertex has jump one exactly when \(p_v=1\).

When \(p_v\ge2\), two internally disjoint directed shortest paths run from v to its closest strict dominator a. Otherwise a single internal vertex separates them by vertex Menger in the directed shortest-path DAG, contradicting that closest choice. Their union is a genuine simple cycle of length twice the jump. Hence jumps two and four are impossible. Partition the nonroot vertices into U of unique-inward vertices, S of jump-three mergers and X of longer mergers.

For every \(v\in S\) all the shortest segments to a are
\[
                            a-u_i-w_i-v .
\]
Here each \(u_i\) has sole inward neighbor a. Every inward neighbor of a \(w_i\) is such a \(u_i\), by extension to a shortest path from v. Two different inward neighbors of \(w_i\) give a square through a, and two different \(w_i\)'s from the same \(u_i\) give a square through v. Thus all \(u_i,w_i\) lie in U and are distinct, and these arms are in bijection with all the \(p_v\) inward neighbors. This statement uses all shortest paths.

At a horizontal edge of height two the endpoints and both intervening parents likewise lie in U, using the absence of jump two and extension through the common mandatory ancestor. The two intermediate parents are distinct, or the height would be one. At height one both endpoints have the same unique inward neighbor, giving a triangle. A triangle containing a height-one edge has only one such edge, since the common inward neighbor completes the only possible triangle on that edge by square exclusion. Its layer pattern is one site below two. The triangles counted by \(t_{23}\) have the reverse layer pattern, with a unique horizontal edge, so \(t_1+t_{23}\le T\).

For each a, let \(q_a\) be its number of children in U, and let \(W_a\) be all vertices whose sole inward neighbor u belongs to U with sole inward neighbor a. The sets \(W_a\) are disjoint. A site in \(W_a\) lies in the branch of that u. Every height-two horizontal edge joins different branches of some \(W_a\). Each merger rooted at a acts on \(W_a\) by using one site in each of at least two distinct branches. Let \(m_a\) count those mergers, \(m_a^{(2)}\) those with just two inward neighbors.

Call the incidences of these height-two edges and these mergers on \(W_a\) the local incidences. Write \(f_a\) for the number of sites in \(W_a\) bearing at least two local incidences. Put \(s(U_a)=\sum_{u} s_u\) on the U children of a, \(s(W_a)=\sum_{w\in W_a}s_w\). Write \(\tau_a\) for the contribution to \(t_{23}\) at a.

## 3. Two estimates at a branch

For \(q_a\le1\), there are no local incidences. At \(q_a=2\), regard each merger as an edge across the two branches. All are two-parent mergers. Two merger edges cannot agree by square exclusion. They cannot have four distinct ends because the two different four-step paths between the U children via the mergers would make a simple eight-cycle. Thus the merger edges form a star, possibly empty or with just one edge. Height-two horizontal edges form a matching by square exclusion through the opposite U child.

We claim
\[
                   f_a-m_a^{(2)}\le s(U_a)+\tau_a
                                  \qquad(q_a=2).                 \tag{3}
\]
With no merger the count is zero. With just one, both its ends could have horizontal incidences to other sites only by a forbidden eight-cycle. Indeed, writing the merger as \(wv w'\) with w in branch u and \(w'\) in branch \(u'\), the two horizontal contacts would be \(w b'\), \(w'b\) with \(b'\ne w', b\ne w\) in the respective opposite branches. The actual cycle is
\[
                            a-u-b-w'-v-w-b'-u'-a .
\]
Its eight sites are distinct. If the two ends instead use their own common horizontal edge it is counted in \(\tau_a\). This proves (3) for one merger. With \(m_a\ge2\) center the star at w in branch u. Only the center and the \(m_a\) leaves could be counted in \(f_a\). To exceed \(m_a\), every leaf needs a horizontal neighbor. Either a leaf goes to w itself and pays a triangle, or the matching needs \(m_a\ge2\) other distinct sites in branch u besides w. In the latter case \(q_u\ge3\) and \(s_u\ge1\). This proves (3).

For \(q_a\ge3\) just use
\[
                   f_a-m_a^{(2)}\le |W_a|\le 2q_a+s(U_a).
\]
Since \(2q\le6(q-2)\) when \(q\ge3\), and \(q_a\le2+s_a+{\bf1}_{a=o}\), we obtain
\[
                 \sum_a(f_a-m_a^{(2)})
                    \le6+6\sigma+\sum_{u\in U}s_u+t_{23}.        \tag{4}
\]
Here the U children over distinct a are disjoint.

We also have
\[
                 \sum_{a:q_a\ge2}(|W_a|+m_a)
                   \le6\sum_a(q_a-1)_+ +3\sum_{u\in U}s_u .      \tag{5}
\]
Indeed for \(q_a=2\), \(|W_a|\le4+s(U_a)\) and the center of any nonempty star gives \(m_a\le2+s(W_a)\). For \(q_a\ge3\) charge two incidences per merger to W sites after their own inward edges, so \(m_a\le |W_a|+s(W_a)/2\). Then \(|W_a|+m_a\le4q_a+2s(U_a)+s(W_a)/2\), and \(4q_a\le6(q_a-1)\). Sum using disjointness of both families separately.

## 4. Cancellation of short mergers

Let \(U_0=\#\{u\in U:q_u=0\}\) and
\[
 K=\sum_a(q_a-1)_+,\qquad
 B=2e+2t_1+\sum_{v\in X}p_v .
\]
Use \(B_U,B_S\) for incidences of this exceptional list at U and S respectively, counting an inward incidence into a long merger at its **shallower** site. Thus \(B_U+B_S\le B\). The sum of all \(q_a\) equals \(|U|\). For \(n\ge2\) the root has \(q_o\ge1\), whence
\[
       K+1+\#\{v\in X:q_v>0\}=U_0-\#\{v\in S:q_v>0\}.
\]
Indeed \(\sum_{u\in U}(q_u-1)=\sum_{u\in U}(q_u-1)_+-U_0\), and every other positive q contributes one beyond its positive part.

A site counted by \(U_0\) is low, uses an exceptional incidence, or must have at least two local incidences. So \(U_0\le z_U+B_U+\sum f_a\). On the other side, every two-parent merger in S must have at least one U child unless low or using an exceptional incidence. A merger cannot itself be a W site of a height-two edge or of another short merger, by §2. Therefore
\[
         \#\{v\in S:q_v>0\}\ge\sum_a m_a^{(2)}-z_S-B_S.
\]
Combining and applying (4) gives
\[
                  K\le 5+z+B+6\sigma+\sum_{u\in U}s_u+t_{23}.    \tag{6}
\]

Every U site with \(q_u<2\) is low, uses an exceptional incidence, or lies in a \(W_a\) with \(q_a\ge2\). There are at most K sites with \(q_u\ge2\). Since \(\sum m_a=|S|\), (5) gives
\[
           n=1+x+|U|+|S|
              \le 1+x+K+z+B+6K+3\sum_{u\in U}s_u .
\]
Insert (6) and \(B\le2e+2t_1+3x+\sum_{X}s_v\). This yields (1), using \(10\sum_U s_u+8\sum_X s_v\le10\sigma\). A one-site graph satisfies (1) directly.

## 5. From a physical boundary to a local obstruction

For a nonempty connected set A in a larger graph of minimum degree at least three, use the actual induced graph \(G[A\cup\partial A]\) and any root in it. Here \(\partial A\) denotes the distinct outside neighbors. Its low sites all belong to \(\partial A\). In particular (1) gives
\[
      |A|\le36+7|\partial A|+
                       52\sigma+25x+16e+16t_1+7t_{23}.           \tag{7}
\]
All other terms here are measured **inside that graph**. No loss is charged per incidence of a boundary name. More generally any original deficient sites of A cost eight each. This has no implication that the four exceptional quantities are small in a weakly separated region. Rather, at every choice of root their weighted sum must reach \(|A|-7|\partial A|-36\). A separator alone therefore cannot use the old factor of radius to account for the unmarked volume.

The [control script](radial_check.py) and [receipt](radial_check.txt) test both displayed radial bounds at actual roots, and provide the [triangle elimination](radial_triangle.md) table. The latter proof pays an explicit excess term. The [separate expansion argument](clean_boundary.md) eliminates excess degree while retaining triangles.
