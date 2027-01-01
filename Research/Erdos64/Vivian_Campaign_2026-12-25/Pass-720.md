# Pass 720 — a stronger fixed-factor density threshold, \(19/15\)

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 719](Pass-719.md) eliminated the limiting density-\(5/4\) configuration through sixteen-edge service routes. We can improve the threshold materially by using the **length-three** service through the partner of a paired degree-two vertex. The resulting length-eight projections rule out almost all two-edge paths among paired-served high sites unless their endpoints are mates. Actual squares and octagons then force that residual graph into very short paths. Counting its missing incidences gives the explicit boundary inequality
$$
                         e_H(U)\ge {19\over15}|U|-23|\partial U|.
$$
Thus every fixed internal density gap below \(19/15\simeq1.2667\) yields an absolute one-layer expansion factor. This is stronger than the previous threshold \(1.2502\), but not yet a theorem for all distance balls.

## 1. Statement and inputs

Let H be a true order minimum in the unrestricted or one-defect class, finite and simple, with the same genuine dyadic-cycle avoidance and at most one original bivalent site. We use only the smaller-order degree-three comparison, connectedness, and the actual power-route projection from Pass 718. Let U be a nonempty proper induced vertex set, \(u=|U|\), \(B=\partial U=N_H(U)\setminus U\), \(b=|B|\ge1\). Then
$$
               \boxed{\displaystyle
                  e_H(U)\ge \frac{19}{15}u-23 b .}             \tag{1}
$$
Consequently for any fixed \(\alpha>0\),
$$
 \boxed{\displaystyle
  e_H(U)\le(19/15-\alpha)u
                 \quad\Longrightarrow\quad
                        |N_H[U]|\ge(1+\alpha/23)u.}            \tag{2}
$$
For example a ball of edge density at most \(63/50=1.26\) has a next-layer increment of at least \(1/3450\) of its present order, since \(19/15-63/50=1/150\). This is a mathematically fixed positive factor without a maximum-degree assumption or unevaluated signed constants.

For notation use the partition of the real induced U as before:
$$
   L=\{d_U\le1\},\quad T=\{d_U=2\},\quad Y=\{d_U\ge3\}.
$$
Let \(l,y\) be the cardinalities of L,Y. The induced graph on T has components that are isolated vertices (total \(t_0\)), paired vertices (components of order two, total \(t_1\)), and long components of order at least three (total \(t_\ell\)). Let
$$
         X=\sum_{Y}(d_U-2),\qquad D=\sum_L(2-d_U).
$$
Thus \(u=l+y+t_0+t_1+t_\ell,\ y\le X,\ D\le2l\), and exactly
\(e_H(U)=u+(X-D)/2\).

We recall the elementary projection inputs from Passes 718–719, writing the bounds with b≥1:
$$
               l\le3b,\quad t_\ell\le15b,\quad D\le6b.          \tag{3}
$$
The repeated-recipient estimate of Pass 719 says: for \(k_z\) the number of **ordinary** small-T sites adjacent to \(z\in L\cup Y\), before choosing their service orientations,
$$
                 \sum_{z:k_z\ge2} k_z\le24b,\qquad
                          2t_0+t_1\le y+29b.                  \tag{4}
$$
The latter counts the at most two nonT incidences of the skipped original defect and the at most l unique L recipients. These are actual adjacencies before any projection. They follow from independently choosing one of the one or two nonT neighbors at each ordinary small T site, projecting the real length-two routes from B to \(L\cup Y\), and using a second length-four projection on right vertices with at least two chosen services. Every outcome has total chosen incidence count at such repeated recipients≤6b; each actual incidence at a repeated recipient has probability at least 1/4 of being counted. This yields (4) by finite averaging. In particular, substituting for \(t_1\) in (4) using u and (3) yields
$$
                              t_0\le2y-u+47b.                  \tag{5}
$$
We will keep these as explicit accounting inequalities rather than assume that the entire high core has degree three or that its service graph consists of triangles.

## 2. Length-three services from ordinary paired T sites

Let P be the set of all high sites \(z\in Y\) satisfying the following:
* z has exactly one **ordinary** small-T neighbor a; that site lies in a size-two component \(\{a,c\}\) of \(H[T]\);
* its mate c is ordinary as well (exclude the possible true defect and its one mate).

Here ordinary means not the original degree-two defect of H. The service for z is now the real **length-three** route \(z,a,c,x_c\), where \(x_c\in B\) is one chosen outside neighbor of c, which exists since c has internal degree two and is ordinary. Let \(p=|P|\). Any ordinary paired T site has exactly one nonT neighbor. Those sites whose recipient is in L or has repeated ordinary small-T incidences can cost at most \(l+24b\) paired sites (unique receivers in L, and all repeated incidences). At most two paired sites are excluded for the genuine defect or its mate. The rest give distinct high recipients qualifying for P. Thus
$$
                     \boxed{p\ge t_1-29b.}                    \tag{6}
$$
We do not require the vertices of P to have actual internal degree three. This is a useful improvement over restricting to the clean cubic triangle core of Pass 719.

There is a partial matching on P: two distinct high recipients are mates if their chosen paired T sites belong to the **same actual T-pair**. When both recipients are in P, there is a real length-three connection \(z,a,c,z'\) between them. The interior is exactly this T-pair. Different pair connections have disjoint interiors. Mate vertices cannot be adjacent in H[P], as their length-three connection and that edge would close an actual four-cycle. A T-pair either serves one recipient in P or serves two mated recipients. In particular two of our length-three services can conflict in their interior only when their starts are mates; sharing an exterior label is allowed.

## 3. Disjoint length-two paths with nonmated ends are expensive

Take any vertex-disjoint collection of k actual two-edge paths in \(H[P]\) whose endpoints are **not** mates. We say only the endpoints must be nonmated; the middle can be any P vertex. At each endpoint use its length-three service of §2. Each such local route is a genuine physical length-eight route between exterior labels in B: two length-three services and the length-two core path. For a single path the two T-pairs are different by nonmatedness, and no service interior in T intersects a P site. Equal exterior labels would give a forbidden eight-cycle.

Across different paths there is a possible service-interior conflict if their endpoints are mates. Make the graph of these conflicts on the k paths. Each path has just two endpoint services and each has at most one mate in P; vertex-disjointness of the paths ensures its conflict degree is at most two. Greedily take an independent subfamily of at least k/3 paths. Their actual length-eight routes have private open supports outside the boundary labels, so the power-route projection onto B yields at most \(2b\) such routes. Thus
$$
                              \boxed{k\le6b.}                  \tag{7}
$$
The service conflict graph is only a selection aid. The projected edges after selection correspond to equal-length actual power routes, all with private real interiors. We have not treated the paired links themselves (length three) as a dyadic-preserving projection.

Choose a maximal such family in H[P], and remove its path vertices R, so \(|R|\le18b\). In the actual induced graph \(H[P\setminus R]\), every length-two path has mated endpoints, by maximality. This strongly constrains its physical components:

* No vertex can have three distinct neighbors: three two-edge paths through that vertex would require the three pairs of its neighbors all to be in the partial matching, which is impossible.
* There is no triangle: a two-edge path in a triangle would have mated endpoints that are adjacent, forming a square with their real length-three paired connection.
* There is no path of length three, with distinct vertices \(v_0,v_1,v_2,v_3\). Its first and last length-two paths would force the matched pairs \(\{v_0,v_2\}\) and \(\{v_1,v_3\}\). These correspond to two distinct actual T-pair links, with disjoint two-vertex interiors. Together with the actual edges \(v_0v_1\) and \(v_2v_3\) they give a forbidden simple eight-cycle (3+1+3+1).

Hence each residual component is a path of order at most three or an isolated site. Cycles of order≥4 contain a three-edge simple path, and triangles were excluded. Its actual edge count is at most \(2|P\setminus R|/3\). The sum of induced-U degrees of R itself is at most \(3|R|+(X-y)\), since all its vertices are in Y. Charging all edges in H[P] touching R by that degree sum is conservative and preserves any unbounded internal degrees. We get
$$
 \boxed{\displaystyle
                 e_H(P)\le \tfrac23 p+54b+(X-y).}              \tag{8}
$$
No assumption that the served high sites are all cubic or belong to any fixed-size component before the packing has been used. This is the improvement over the near-density-5/4 triangle argument.

## 4. Pricing the interface to the unserved high sites

Let \(Y'=Y\setminus P\). Count actual edges \(e(P,Y')\) between the served high set and the other high sites in U.

A site of P has exactly one ordinary small-T neighbor. Across the whole set P, the remaining nonY incidences in U cost at most \(l+2t_\ell+2\le35b\): use the internal degree sums of L and long T, and at most two incidences of a skipped original small-T defect. So the total P-to-(L∪T) cut has at most \(p+35b\) edges. All P sites have internal degree at least three. Formula (8) gives the real lower bound
$$
 \begin{split}
 e(P,Y')
       &\ge 3p-(p+35b)-2e_H(P)\\
       &\ge \tfrac23 p-2(X-y)-143b .
 \end{split}                                                   \tag{9}
$$

For the opposite bound, the actual induced-U degree sum on \(Y'\) is at most \(3(y-p)+(X-y)\). Every ordinary isolated T site has two different nonT neighbors, and neither can be in P, because a P site has exactly one ordinary small-T neighbor and it belongs to a pair. The total nonT incidences from isolated T to Y' are therefore at least \(2t_0-2-l\): skip the two possible incidences of the original defect and use the degree sum bound on L. These consume actual degrees of Y' and are disjoint from the P-to-Y' edges. Thus
$$
 \begin{split}
 e(P,Y')&\le 3(y-p)+(X-y)-(2t_0-2-l)\\
         &\le X+2y-3p-2t_0+5b ,
 \end{split}                                                   \tag{10}
$$
using \(b\ge1\) and \(l\le3b\). This upper bound may discard other required neighbors of Y', which only improves its safety.

Compare (9) and (10):
$$
                          9X\ge11p+6t_0-444b.                  \tag{11}
$$
Now (3) and (6) imply \(p\ge u-y-t_0-47b\). Insert this in (11):
$$
                       9X\ge11u-11y-5t_0-961b .
$$
Using (5) and \(y\le X\),
$$
     9X\ge16u-21y-1196b\ge16u-21X-1196b,
             \qquad 30X\ge16u-1196b .
$$
Consequently \(X\ge(8/15)u-(1196/30)b\). By the exact induced edge identity and \(D\le6b\),
$$
 \begin{split}
       e_H(U)&=u+(X-D)/2\\
              &\ge(19/15)u-(1196/60+3)b\\
              &\ge(19/15)u-23b .
 \end{split}
$$
This proves (1) with explicit constants. In particular there is no loss solely for a bounded number of vertices: we absorbed the one possible defect logically using b≥1, so (2) follows directly even for small proper sets.

## 5. New growth threshold and the structure at its limiting value

The improvement from \(5/4+1/5000\) to \(19/15\) follows from the recursive **paired** services, not from choosing a slightly smaller numerical constant in the triangle argument. In particular length-three services at the two ends of a real two-edge path produce equal length eight, and overlapping service pairs are handled by an explicit maximum-degree-two conflict graph. This forces a residual matched-end structure for the served core. The final density calculation charges its actual missing incidences into the unserved high set; a high-degree deleted site is paid by the true excess \(X-y\).

At a ball \(U=B_r(v)\) before eccentricity, \(b=|S_{r+1}(v)|\). So (1) yields an ordinary one-layer growth inequality
$$
      |B_{r+1}|-|B_r|\ge
                  \frac{(19/15)|B_r|-e_H(B_r)}{23}.             \tag{12}
$$
If this last expression is negative it is only a vacuous lower bound. For every fixed density margin below \(19/15\) it is a positive constant factor as in (2), and any consecutive run of such balls grows geometrically over that run. Conversely slow growth with \(b=o(u)\) requires internal edge density at least \(19/15-o(1)\). The ordinary all-scale polynomial floor from Pass 712 and the boundary-adaptive two-layer inequality from Pass 710 remain complementary, not superseded.

The equality-pressure picture is now more informative. In a near-extremal sequence with b small relative to u and \(\rho=e_H(U)/u\) close to \(19/15\), the inequalities push \(X\) close to y, so most high internal sites have actual induced degree three. The actual contact multiplicities in (4) must be small, and the served-core component and interface bounds constrain the proportions of isolated and paired T sites. One should next analyze the shapes forced close to equality, particularly the private length-three paired links whose endpoints are high sites, and possible service banks through the unserved high core. This is not yet an exclusion of density \(19/15\) or higher. The current theorem's fixed expansion remains conditional; arbitrary near-linear balls need not meet its density hypothesis.

[Deterministic controls](check_pass_720.js), [receipt](check_pass_720.txt) check actual private length-eight services, conflict-graph degree and selection, the matched-end square and overlapping matched-P4 octagon witnesses, residual component order, and the density algebra. Generic fixtures may contain forbidden cycles and are not true minima. No end-to-end Lean verification or numerical radius floor improvement is claimed. The ordinary radius floor≥6, five p5 arrangements and unrestricted ceiling remain open.
