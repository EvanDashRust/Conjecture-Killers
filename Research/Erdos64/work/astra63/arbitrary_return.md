# A polynomial bound with an arbitrary outside return

Let X be a finite connected simple dyadic-free subgraph of a finite simple 3-connected H, of order at most the [one-defect minimum](terminal_comparison.md) N. Let \(G\subseteq X\) be connected, with distinct terminals s,t, and let **one simple return** in X join s,t meeting G only there. Let B bound the circumference of X. Suppose at most \(O(B^{1-\delta})\) sites of G have lost any H incidence, and likewise for X, for fixed \(\delta>0\). Then for some \(\xi>0\) depending only on \(\delta\), eventually
\[
                      \operatorname{dist}_G(s,t)<B^{1-\xi}.      \tag{1}
\]
There is **no length requirement on the return**. Both damage budgets count sites, without a bound on their degrees. The proof needs the exterior-potential and ordinary interpolation results with all the comparisons of [connected detour](connected_detour.md). It is a written asymptotic result. We argue against a growing sequence, with full finite comparisons available because the orders would be unbounded and at most N.

The key point is to use two different geodesics. The first side can be reduced to a chain with a small set of sites touching its exterior. Along a shortest path on the other side, nearby contacts must land at nearby positions on that chain. Otherwise the first side already has a dyadic by [polynomial interpolation](polynomial_interval.md). The second side then uses ordinary menus and one of those actual outside connections.

## The first side

Set
\[
 \nu=\min(10^{-10},\delta/10),\quad
 \alpha=\nu/10^6,\quad \delta_2=\alpha/2,\quad
 \nu_2=\delta_2/10,\quad \beta=\nu_2/10^6,\qquad \xi=\beta/100.
\]
Take a shortest s,t path P in G of length \(d\ge B^{1-\xi}\). Any s,t path in G has price at most B, by the given return. Apply just the cleaning and disjoint split of [connected detour](connected_detour.md#cleaning-short-arms-and-disjoint-cells) **inside G**, with no exterior labels, exponent \(\alpha\) in place of a and \(k_1=\lfloor B^\alpha\rfloor\) cells. The proof only requires the upper bound on simultaneous terminal costs, geodesicity, the circumference bound, sparse marks and the stated comparison inputs. In the block check after cleaning, s,t paths in G already have price at most B. All fans are now in G. There is no C to omit in the private-component argument. The cell lengths are \((1+o(1))d/k_1\), and their total damage is \(O(B^{1-900\alpha})\), with no remaining exterior labels. The straight gaps cost \(O(B^{1-999\alpha})\) in all.

Put \(p=B^{1-\alpha/2}\). Retain only the straight P portion in any cell whose terminal maximum exceeds p, marking every site of that portion. There are at most \(B/p\) such cells by simultaneous substitution, so this costs \(O(p)\) sites. In each other cell keep the terminal core. Every removed hanging component contains a damaged site or has an attachment already marked or a missing H edge at an interior site. Indeed without an interior loss the component would have just its one attaching neighbor in H, impossible by connectivity. Mark the attachment at the cost of one removed mark. Join in series by the original P gaps, marking the joins and the gaps. Call the resulting graph K. Then

* P is still geodesic, every cell of K has price at most p, and the straight links between cells are shorter than p.
* Only \(O(p)\) sites of K have lost any H incidence. In particular only that many **distinct sites in K** have neighbors in X outside K.
* Fix a spanning tree of K containing P, attaching the other sites by a shortest-path forest toward P separately in each cell. Every site y has a root \(\pi(y)\) on P at distance at most p in the tree, since y in a retained core is on an actual cell passage. Use P coordinates for the roots. The tree path between y and \(y'\) has price at most \(2p+|\pi(y)-\pi(y')|\), and for distinct roots its price is the root separation plus the two lead lengths.

Any consecutive portion of this chain between cell boundaries, allowing endpoints on straight links and keeping every used cell whole, has \(O(p)\) damaged sites. We may cut at an additional two sites on the spine by omitting the two cells containing them, losing at most \(2p\) of span and using their straight connections outside. The following consequence will be useful:
\[
 \begin{gathered}
 \text{For span }n\ge B^{1-2\beta},\text{ a whole-cell portion cannot have}\\
 \text{a simple outside return in X of price } O(n).
 \end{gathered}                                                  \tag{2}
\]
Indeed the distance is n by geodesicity, the terminal maximum is at most B by substitution and the original return, and \(p=O(n^{1-\alpha/4})\). We have \(B\le n^{1+\alpha/400}\) eventually since \(2\beta\ll\alpha/400\). This is exactly the setting of polynomial interpolation with damage exponent \(\alpha/4\). The observation includes the entire chain. As usual it excludes any subsequence with a fixed bound on the return-to-span ratio.

## The second side

Use the first neighbor of s and last neighbor of t on the original outside return. If it is a single edge or they coincide, (2) already applies. Otherwise call them u,v. Let T be a shortest u,v path in \(X-V(K)\), of length l. With the two end edges it gives an outside return for K. Thus \(l>d\) eventually by (2), and \(l\le B\). Put \(k=\lfloor B^\beta\rfloor,\ h=l/k\). In particular
\[
       h\ge B^{1-\xi-\beta},\qquad p+B^{1-\nu_2}=o(h).
\]

Apply the cleaning, disjoint-cell and simultaneous shortening steps of [connected detour](connected_detour.md#cleaning-short-arms-and-disjoint-cells) to T, with deleted connected graph K and damage exponent \(\delta_2\). We specify which hypotheses on K these **steps** need. Its order is unrestricted here.

1. Every u,v passage off K costs at most B by closing through K. Clean in X, use the original fans and keep the cleaned component of T off K. All internal stars are complete counting exterior labels in K except at the \(O(B^{1-\delta_2})\) marks. Only \(O(B^{1-\delta_2})\) distinct labels can occur by the first-side bound. In the long-rung test omit at most one private component meeting K since K is connected. For the polynomial path bound in the capped block one actual simple return through K suffices, of length at most B since it closes T.
2. In the shortening test the connection between third tips in K avoids the entire T-side system. Any simple path between them in K works, since the resulting cycle has length at most B regardless of its cost. The projection and high-distance bin counts use the **number of labels**, and a pair in a price bin uses just one common label. The tests for new separators use the unchanged isometry in \(X-V(K)\). Thus no short diameter in K has yet been used.
3. We obtain k disjoint sections on intervals of T of lengths \((1+o(1))h\), with intervening gaps of order \(B^{1-1000\beta}=o(h)\), total marks \(O(B^{1-900\beta})\) and exterior labels only in K. As in [the empty run proof](connected_detour.md#no-empty-run), declare a section occupied if it has more than \(B^{1-500\beta}\) disjoint approaches to K inside the section up to the last edge, allowing repeated labels. Choose simultaneous short arms at all occupied sections, of price at most \(B^{1-\nu_2}\), avoiding the section marks and hence staying in their sections until K. They meet T only at their starts.

For an occupied index i write \(x_i\) for its start position on T, \(y_i\in K\) for its last contact and \(w_i=\pi(y_i)\). Allow the two extra entries given by the edge from u to s and the edge from v to t when bounding an empty run. Their projected positions are the endpoints of P.

## Displacement of projected contacts

For any two of these arms with distinct T starts that are at T distance \(O(r)\), \(h\le r\le B\), we have
\[
                            |w_i-w_j|=o(r).                    \tag{3}
\]
Use the extra end entries only against an arm in another section, or against each other. Suppose instead the displacement is at least \(c r\) on a subsequence for a fixed \(c>0\). The two contacts lie in different cells or on different straight portions, apart from the harmless case of distinct points on the same straight portion. Use the P span between the roots, cutting off any cells containing the two roots at its ends. What remains is a whole-cell portion of span at least \(cr-2p\), greater than \(B^{1-2\beta}\) eventually. From each end of this portion follow the omitted spine to its root, use the tree lead to the contact, the chosen arm in reverse, and join along T. The two omitted ends and their tree leads are disjoint since they lie at separated positions, and each lead meets P only at its root. The arms miss K up to their last sites and miss T except at their starts. This gives a simple outside return of price \(O(r)\) for the portion, contradicting (2). The reasoning is uniform by subselection. It does not require the projected order to agree with T.

Every section is occupied. Otherwise consider a maximal run of empty sections, of total T span r including internal gaps. Use the nearest occupied arms outside it, substituting the corresponding extra end edges at missing sides. Now \(r\gtrsim h\) and the T distance of these two starts is \(O(r)\). Their tree path in K costs at most \(2p+o(r)\) by (3), using \(\max(r,h)\) there. Clean the empty run as in [connected detour](connected_detour.md#no-empty-run), cutting access to K at cost \(B^{1-500\beta}\) per cell, restoring those cut sites marked, and using marked straight gaps. The result has distance r, maximum at most B, and damage \(O(B^{1-499\beta})=O(r^{1-400\beta})\). The two arms, their tree connector and the outside T portions to the run cost \(O(r)\) and meet it only at its ends. Polynomial interpolation with exponent \(4\beta\) gives a contradiction.

## Choosing two ends in the new metric

Let \(u_i\) be the midpoint coordinate of cell i on T. Consecutive midpoints are \((1+o(1))h\) apart and \(|x_i-u_i|=O(h)\). By (3) the piecewise linear function f interpolating \(f(u_i)=w_i\), extended constantly outside the first and last midpoints, is eventually \(1/4\)-Lipschitz. Here (3) is used on **all** consecutive cells before any thinning. Define
\[
              \rho(u,v)=|v-u|+|f(v)-f(u)|.
\]
The price of the straight T interval between chosen starts plus the arms and tree connector is \(\rho(u_i,u_j)+O(h)\). This also holds for a common root or identical contact. The error accounts for the actual starts, arms and at most two tree leads.

Take at least half the cells with maximum at most \(H_0=2B/k\) by simultaneous substitution. As in [the all-occupied argument](connected_detour.md#all-occupied-gives-a-dyadic-as-well), keep a common difference gcd (one or two), one index parity and one bit of \(x_i+\ell_i+\operatorname{depth}(y_i)\), using the actual arm length \(\ell_i\) and the fixed tree in K. There are \(\Omega(k)\) such indices. Among t intervening members of the class, \(t\gtrsim B^{\beta/2}\), the available even gains include every even integer between
\[
                 C_1 H_0^2 L^{204}/h
                  \quad\text{and}\quad c_1 th/L^{202},
                         \qquad L=\log_2(2B).                  \tag{4}
\]
The exponent check is the same with \(H_0/h\le2B^\xi,\ 2\xi<\beta/2\). The signed estimate and the gcd test in these cells use the marks and actual K labels counted above. Apply [the slope scan](no_macro_gap.md#hitting-slightly-below-a-power) to the midpoints of the class. This retains a positive fraction such that between two retained midpoints at separation \(s'\gg h\) there are \(\gtrsim s'/h\) members of the original class.

We need the following modification of the power selection. Put \(N_0=2^{\lceil205\log_2 L\rceil}\). There are two retained midpoints u,v and a dyadic \(D\ge l B^{-\beta/2}\) with
\[
                 4D/N_0\le D-\rho(u,v)\le 12D/N_0.             \tag{5}
\]
Enclose all midpoints in one cell of dyadic length between \(4l\) and \(8l\). At any tested cell of length \(2D\) take \(N_0\) equal half-open subcells of width \(s_0=2D/N_0\). For each fourth subcell in the first quarter, with center x, find the unique \(y>x\) satisfying
\[
                          \rho(x,y)=D-4s_0.
\]
For a fixed endpoint the increase with the other moving farther out on one side is between \(3/4\) and \(5/4\) times its movement. Thus y is in the same parent, beyond the first quarter for large \(N_0\). Distinct x give y's separated by at least \((3/5)\cdot4s_0\), by applying both bounds at fixed endpoints. Pair each chosen subcell with that containing its y. All pairs are disjoint. Two occupied partners give (5), since changing the two coordinates by at most \(s_0/2\) and \(s_0\) respectively changes \(\rho\) by at most \(15s_0/8\).

In the absence of (5), at least \(1/16\) of the child cells are empty at each tested parent. Iterate down to the given cutoff. As in the ordinary slope proof there are unboundedly many generations, and the smallest subcells still have length \(\gg h\). The retained set has spacing \(\gtrsim h\), so could only have \(o(l/h)\) members. This proves (5).

Finally the chosen two ends have separation \(\gtrsim D\), so \(t\gtrsim D/h\gtrsim B^{\beta/2}\). The difference between D and the actual straight price with arms and tree connector is even by the bit choice. It lies between \(3D/N_0\) and \(13D/N_0\), within (4). Indeed \(H_0^2 L^{204}/h=O(hB^{2\xi}L^{204})=o(D/N_0)\) and \(D/N_0=o(th/L^{202})\). Substitute the intervening passages only. The arms stay in the excluded end cells up to K. The tree path stays in K, with a single vertex sufficient at a shared label. This gives a physical simple cycle of length exactly D in X. It proves (1).

The statement concerns a graph G with a genuine outside return in a larger graph satisfying its own damage bound. It does not let one designate an arbitrary path of X as a return and charge just its length instead of the sites losing incidences. No new Lean check is claimed.

[Controls](check_arbitrary_return.py) · [receipt](check_arbitrary_return.txt). Run **python -B check_arbitrary_return.py**. The checks pair actual disjoint subcells in piecewise linear metrics, using all \(3^8\) patterns of eight slopes in \(\{-1/4,0,1/4\}\) at three resolutions, and a fixed-seed finer test. They also verify routes with repeated, reversed and shared-root projections, physical changes on either side, tree parity and representative exact rational exponent bounds. They do not test whether a given graph satisfies an asymptotic input.
