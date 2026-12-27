# A finite packing quota from two complementary colors

This applies to an arbitrary graph with true integer edge prices. It allows overlapping high-degree sites. It uses no order bound, no growing-sequence assumption, and no inference from a contracted cycle without an actual lift. The new quantity is a weighted cost of a set of edges whose deletion leaves a spanning forest. In particular this is a different test from the signed cost of moving individual paid joins in an intact comparison.

There are two conclusions. A graph avoiding dyadics must have many different even supports built out of cycles of restricted lengths, with a parity condition under arbitrary low-cost erasures. Conversely a failure of the test forces a **packing of dyadic cycles** paying the same quota. This is a conditional nonvanishing test. The final example shows why positive quota by itself does not establish nonvanishing.

## Weighted data

Let G be a finite loopless graph. Parallel edges are allowed and give formal digons. Each edge e has a positive integral price \(w_e\). Write \(w(F)=\sum_{e\in F} w_e\). Require that every simple circuit has price at least three. In applications each circuit expands to a simple cycle of its price, with independent physical realizations for distinct edges. A **packing** consists of edge-disjoint simple circuits. No vertex disjointness condition is imposed here. A dyadic circuit has price \(4,8,16,\ldots\). Define
\[
             d(u)=2^{\nu_2(u)}\quad(u>0),\qquad d_e=d(w_e).
\]
Thus \(u-d(u)\) is zero exactly for powers of two.

For a spanning subgraph F, including isolated vertices, let
\[
  r(F)=|E(F)|-|V(G)|+c(F),\qquad
  R(F)=\min_{T}\sum_{e\in E(F)-E(T)} d_e ,
\]
where T ranges over spanning forests with the same components as F. This minimum can be computed by a maximum-weight spanning forest at prices \(d_e\). In particular \(R(F)=r(F)\) at unit prices. Each edge set S denotes also its spanning subgraph.

For each even edge set S in G (all degrees even), define
\[
 B(S)=\min\left\{
 w(S)-R(S),\;
 \max_{\mathcal A:\,\bigsqcup_{C\in\mathcal A} E(C)=S}
             \sum_{C\in\mathcal A}\big(w(C)-d(w(C))\big)
                         \right\}.
\]
The maximum uses partitions into simple circuits, and the empty support has bound zero. Put
\[
                  B(F)=\max_{\substack{S\subseteq E(F)\\ S\ {\rm even}}} B(S),
         \qquad  \Delta(F)=R(F)-\lfloor B(F)/2\rfloor .
\]
Any upper bound on B can be substituted, decreasing the guaranteed quota. At unit prices \(B(F)\le |V(G)|-c(F)\) since \(|S|-r(S)=|V(G)|-c(S)\). The first estimate improves when a large support must have several spanning components. The second test can further improve it when the lengths have large powers of two as factors.

For any edge set A let \(\rho(A)=R(G)-R(G-A)\). We have
\[
         0\le \rho(A)\le\sum_{e\in A}d_e,\qquad B(G-A)\le B(G).       \tag{1}
\]
For the first inequality restrict an optimal forest of G to \(G-A\) and complete it. For the second, extend a forest of \(G-A\) by edges in A. The assertion about B follows by restricting the candidate supports.

## Two complementary colors

All polynomial calculations are over \(\mathbb F_2\). Put \(p_l(t)=t^l+(1+t)^l\). Define
\[
 Z_F(t)=\sum_{\substack{U,V\subseteq E(F)\ {\rm even}\\ U\cap V=\varnothing}}
              t^{w(U)}(1+t)^{w(V)}.
\]
The empty pair is allowed. Then
\[
       (t(1+t))^{R(F)}\mid Z_F(t),\qquad
       \deg Z_F(t)\le B(F).                                        \tag{2}
\]
In particular \(Z_F=0\) whenever \(\Delta(F)>0\).

To prove the multiplicity, first consider \(W_K(1+t)=\sum_{V\ {\rm even}\subseteq E(K)}(1+t)^{w(V)}\) on any spanning subgraph K. The coefficient cost of selecting edge e in the product expansion of
\[
   \sum_{V\ {\rm even}}\prod_{e\in E(K)}
            \big(1+\mathbf1_{e\in V}((1+t)^{w_e}+1)\big)
\]
is at least \(d_e\) in t. For a set of selected edges I its multiplier is the parity of the even subsets containing all of I. This is zero unless the remaining graph \(K-I\) is a forest. Indeed either no such subset exists or the solutions form a translate of the cycle space of \(K-I\). Thus the lowest possible t-degree is at least \(R(K)\).

For fixed U in \(Z_F\) take \(K=F-U\). Its term has multiplicity at least \(w(U)+R(F-U)\ge R(F)\) by (1). Exchanging colors gives the bound at one and proves divisibility. For the degree at infinity fix the union S. Its contribution is
\[
                     t^{w(S)}W_S(1+1/t)
\]
since either color on S determines the other. It therefore has degree at most \(w(S)-R(S)\).

For the other degree estimate we use the exact identity
\[
                  Z_F(t)=\sum_{\mathcal A}
                              \prod_{C\in\mathcal A}p_{w(C)}(t),    \tag{3}
\]
summing over circuit packings. For each even subset, the number of partitions into simple circuits is odd. To see this by induction fix one edge e. Exactly \(2^{r(S)-1}\) even subsets of S contain e when \(S\ne\varnothing\) is even. If S is a circuit the statement is immediate. Otherwise \(r(S)\ge2\). Each proper even subset containing e has an odd number of partitions by induction. Group those partitions by their circuit C at e. For fixed C the remaining proper even subsets of \(S-C\), including the empty one, number \(2^{r(S-C)}-1\), odd. By induction their partitions contribute the same parity. Thus the number of choices C is odd, and each can be completed in an odd number of ways. This is also the [square-zero code identity](support_trace_product.md#a-binary-code-identity).

Apply this count separately to U and V. It gives (3), also separately on each union S. Since \(p_l\) has degree \(l-d(l)\) by Frobenius, with constant one in the power case, we obtain the remaining bound of (2). In particular an overlapping system at a higher-degree vertex has been counted with its actual partition parity.

## The test and a packing conclusion

Let \(N_F(t)\) be the sum in (3) over packings with **no dyadic member**, including the empty packing. There is the inverse identity
\[
                 N_F(t)=\sum_{\mathcal D}
                        Z_{F-\bigcup_{C\in\mathcal D} E(C)}(t),    \tag{4}
\]
where \(\mathcal D\) ranges over packings consisting only of dyadic circuits. In (3) each such circuit has factor one. Thus a given packing with j dyadic members occurs \(2^j\) times on the right of (4), proving the identity.

If \(N_G(t)\ne0\) as a polynomial, some packing of dyadic circuits has union A satisfying
\[
                       \rho(A)\ \ge\ \Delta(G).                  \tag{5}
\]
Indeed a nonzero summand of (4) requires \(2R(G-A)\le B(G-A)\le B(G)\). Conversely if no such packing exists, \(N_G(t)=0\). For any erasure I with \(\rho(I)<\Delta(G)\), nonvanishing on \(G-I\) forces a dyadic packing avoiding I and satisfying \(\rho(I\cup A)\ge\Delta(G)\). This criterion can be used under independent price selections. It does not assume every erased edge can be deleted in an order-minimum comparison.

At a primitive cube root \(\omega\) over \(\mathbb F_2\) we have \(1+\omega=\omega^2\) and
\[
           p_l(\omega)=[\,3\nmid l\,].
\]
Thus **odd parity** of the number of packings of nondyadic circuits of prices prime to three, counting the empty one, is sufficient for (5). For instance if all nondyadic circuits of price prime to three are met by I and \(\rho(I)<\Delta(G)\), this test succeeds after dropping I. There is a version for every odd \(b>1\). At \(t=\xi/(1+\xi)\) with \(\xi\) a primitive b-th root in an extension field, \(p_l(t)=(1+\xi^l)/(1+\xi)^l\) vanishes exactly at multiples of b. For this choice the sum generally needs its field weights, not just an unweighted count.

## A lower quota on distinct supports

Suppose G avoids dyadics and let \(\Delta=\Delta(G)>0\). Fix any of the above scalar evaluations, or use t as an indeterminate. For each even support S let
\[
               a_S=\sum_{\mathcal A\ \mathrm{partitioning}\ S}
                                  \prod_{C\in\mathcal A}p_{w(C)}(t).
\]
Under the avoidance assumption these are also the coefficients for \(N_G\). In particular \(a_\varnothing=1\). At the cubic root each nonzero support coefficient means an odd number of partitions into circuits of price prime to three. All their prices now have a prime divisor at least five. The word support, rather than the number of partitions of the same word, will be counted.

Let h be any positive integer such that \(\rho(I)<\Delta\) whenever \(|I|<h\). For instance use the first number of largest \(d_e\)'s whose sum reaches \(\Delta\). One may instead take the least size of an erasure with \(\Delta(G-I)\le0\), since only vanishing on smaller erasures is needed. There are at least
\[
                            2^h                                     \tag{6}
\]
different S with \(a_S\ne0\), including the empty one. More locally, after fixing the exact membership pattern on j prescribed edges, \(j<h\), each nonempty family of these supports has at least \(2^{h-j}\) members. At the cubic root this is a binary parity test. At other roots it still counts different supports, each having a nonzero total coefficient in the field.

Indeed \(\sum_{S\cap I=\varnothing}a_S=0\) for every \(|I|<h\) by (2). Inclusion-exclusion shows the same vanishing sum when fixing *any* membership pattern on fewer than h edges. In any occupied pattern of size \(j<h\) the nonzero coefficients must include at least two supports since their sum is zero. Choose an edge on which two differ and subdivide the pattern into its two occupied extensions. Repeat down to depth h to get (6). This allows different prescribed edges at different descendants. The same proof pays a varying branch cost if every erasure along such a branch has \(\rho<\Delta\).

At any choice of the odd modulus b, a nonempty contributing support is a union of circuits whose prices are not multiples of b and not powers of two. Thus the quota is on **physical combinations of different circuits**. Independently, a single circuit of this kind exists after any erasure of cost less than \(\Delta\), since the remaining sum is zero and the empty support contributes one. Greedy erasures of entire chosen circuits allow prescribing a different odd b at each step until the union of the erasures has reached charge \(\Delta\).

For fixed costs one can identify the vanishing coefficients exactly without enumerating the partitions:
\[
                a_S(t)=\sum_{V\subseteq S,\ V\ {\rm even}}
                              t^{w(S)-w(V)}(1+t)^{w(V)}.          \tag{7}
\]
At the cubic root this is \(\omega^{w(S)}\sum_{V\ {\rm even}\subseteq S}\omega^{w(V)}\), giving an explicit binary support filter in any degree. For a subcubic graph (7) becomes the simple test that every component cycle of S has price prime to three. If a filtering rule is used to detect dyadics by computing the left side of (4), it is essential to exclude dyadic circuits individually before that test. Equation (7) alone treats all circuits.

## Consequences at an actual minimum

For any connected graph with unit physical edge costs and order n,
\[
              \Delta\ge r-\lfloor(n-1)/2\rfloor .
\]
At minimum degree at least two and with \(\epsilon\le1\) bivalents let \(\sigma=\sum_v(d(v)-3)_+\). Then \(2r=n+\sigma-\epsilon+2\) and
\[
              h=\left\lceil\frac{3+\sigma-\epsilon}{2}\right\rceil       \tag{8}
\]
is always valid. This gives a finite requirement even for the cubic branch with no bivalent, where \(h\ge2\), and with unbounded high degrees it pays the total excess above three. It uses the graph under test, independently of any minimum-order comparison, and is not an edge-density estimate.

For a cubic connected graph the same proof gives \(h\ge\lceil(2+\kappa)/2\rceil\), where \(\kappa\) is the minimum number of components of a spanning even subgraph including isolates. In fact \(B(S)\le n-c(S)\). The degree calculation (8) is uniform when no estimate for \(\kappa\) is available. At a genuine defect keep its two physical incidences. Omitting both by first suppressing the defect with a unit edge need not give the same test.

### Crossing circuits only

In a [true rigid torso](rigid_connector_budget.md) retain the genuine exterior path as a marker of its **actual** price, when needed. Work at any fixed choice of a true through price on each real logical edge, including all leads. The assumptions are met because every simple logical circuit has a genuine simple lift, and two distinct chosen slots have private interiors. For root applications the marker cost is two. There is no requirement here to obtain a single common price at different slots.

To localize to the [second quotient](weighted_second_quotient.md), keep inside each original group a tree connecting its chosen actual arrivals and keep the desired singles, with an actual outside return for any marker used. Choose true prices on the edges of these trees too. Compute (1)–(7) on **that graph**, prior to contracting the groups. Each counted simple circuit uses a single or the actual marker, since the interiors of the groups are trees. Thus the packing test here cannot be discharged by circuits internal to a donor. When only three arrivals are used in each group one may shorten the central tree to the median and add the three branch distances to their corresponding incident prices. Indeed the three arms inside one group are disjoint except for that median, allowing zero arms when arrivals coincide. In higher degree one must retain all true branching sites. These reductions work at unsaturated as well as saturated quotients.

When taking the power option on each slot, \(d_e=w_e\). A power option exists in each genuine bare or nonbare slot by the direct edge, common neighbor or endpoint merger in [the circuit argument](rigid_connector_budget.md#counting-joins-around-any-circuit). Then \(R(G)\) is exactly the sum of the weights outside a maximum-weight spanning forest. If the resulting prices happen all to equal a common power c, the quantities \(2R-B\) and \(2\rho\) scale by c before rounding. Thus the same erasures satisfy \(2\rho<2R-B\) and the unit-price quotas apply. When prices are unequal the charge must be computed. In particular it need not be positive on every compressed support. Full physical graphs have the unconditional (8), which concerns all physical circuits.

### Sharp limitation

Even a positive charge at every scale is not itself a dyadic certificate. Use the [weighted four-vertex example](double_cover.md#an-exact-two-step-control-and-the-limitation-of-weighted-compression) with a triangle of unit edges and three spokes to the fourth site of price two. It has three additional bivalents when realized as subdivisions. It is dyadic-free with simple circuit prices \(3,5,6\). Here \(R=3\) by the three spokes forming a maximum-weight tree. Every even nonempty subset is a circuit, and \(B=4\) by the price-five or price-six circuit. Thus \(\Delta=1\). In the two-color polynomial (3) the surviving nonempty terms are one triangle and three circuits of each of the two other prices. In characteristic two,
\[
                    p_3+p_5+p_6=1 .
\]
For the cubic-root filter, the three price-five circuits and the empty packing give exactly four supports of nonzero coefficient.

Take b such copies meeting at the single central vertex and with all other vertices distinct. All circuits stay in one copy. The cycle code and weighted spanning-forest calculation separate, and \(B=4b\) by independently maximizing the per-copy scores. Thus \(\Delta=b\) can be arbitrarily large in this relaxed class. There are \(4^b\) supporting words at the cubic root. Each copy retains the same three subdivisions. This is not a full-degree realization at the one-defect minimum. It distinguishes a necessary quota from a nonvanishing proof using the full degrees. Arbitrarily many projections imposing only the parity identities in this note are consistent with this example.

There is also an unsaturated simple marker example. Take the triangular prism in this edge order
\[
                  01,12,20,\quad34,45,53,\quad03,14,25
\]
with prices \(2,4,4,\ 4,4,4,\ 4,4,8\), respectively. Use 01 as the actual two-edge return. The opened graph J has six sites and eight edges, one below the simple maximum \(2n-3\). With no free joins and no doubled trees, the degree and marker incidence tests hold. Indeed the subgraph on the four internal sites is connected, and retaining any internal vertex at degree three forces retaining them all when all internal vertices must stay full. A proper selection with at most one bivalent cannot exist either. A selection keeping both terminals would already require two bivalents. If just one terminal survives as the sole bivalent its two internal neighbors must be full, forcing the entire connected interior with all its original degrees and hence both terminals. If both terminals are omitted the remaining graph is the triangle 345 and the pendant edge 25. Its only cyclic subgraph of minimum degree two has three bivalents. The cap itself is simple, cubic and 3-connected.

All fifteen circuit prices lie in \(\{10,12,14,18,20,22,24,26\}\). Here \(R=14,\ B=24,\ \Delta=2\), with ten different contributing supports at the cubic root. Thus the fixed-return price, unsaturated incidence conditions, power options and strictly positive weighted quota can coexist. This fixture uses one selected price per link. It does **not** give the further menu choices or internal degrees of a true paid slot. The pressure must use more than these single-price data to close that case.

The outstanding step is to force a violated parity or support test, or otherwise use full degree to force a single dyadic, in the actual surviving torso. Nothing here asserts that the two density inequalities of Vivian 296–298 meet.

## Replay

Run `python -B check_support_quota.py` with assertions enabled. The [control](check_support_quota.py) computes the binary even supports, weighted forest bills, physical circuit partitions, erasure and parity tests independently on small examples. The [receipt](check_support_quota.txt) is separate from the proof. No finite-order frontier search or asymptotic estimate is used.
