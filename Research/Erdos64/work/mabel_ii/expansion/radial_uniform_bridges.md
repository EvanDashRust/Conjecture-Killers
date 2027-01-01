# A local price bill for all paths using two-edge-cut classes

1 January 2027 UTC. This sharpens [Vivian 814](https://github.com/EvanDashRust/Conjecture-Killers/blob/f8295f5c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-814.md) and [815](https://github.com/EvanDashRust/Conjecture-Killers/blob/f8295f5c/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-815.md). It applies to any collection of disjoint paths in an exposed subgraph, at any root and at the actual scale. One weaker estimate uses just [the guarded path exponent](radial_uniform_all.md) and [the elementary deletion of one block](radial_uniform_serial.md#1-whose-minimality-is-used). The stronger estimate uses also [the fixed-ratio detour input](radial_uniform_detour.md) and the fixed donor in [serial neighborhood](serial_neighborhood.md). Neither asserts that the ambient graph is 3-edge-connected.

## 1. The finite quantities

Let H be a 2-connected actual order minimum of either class with order \(n\le2N\), where N is the one-defect cutoff. Let X be a subgraph of order w with z marks including every missing H incidence and any original low site present. Let \(\mathcal P\) be any k disjoint simple paths in X of total order S. Put \(h=1+z+2k\). In particular the marks and h do not count incidences at a single marked high site. Fix \(0<\delta\le1/4\) at most the exponent in [the uniform path estimate](radial_uniform_all.md#1-statement-and-order-convention).

In H identify edge names exactly when their coordinates on the binary cycle space agree. These are series classes as in [the exact series comparison](turn_nesting.md#3-two-edge-shores-and-physical-series-classes). Every pair of distinct edges in one class is a two-edge cut. Write \(m_X\) for the maximum number of edges of a single such class lying in X, using one if there are no edges. More precisely for a finite list of actual edges let its class count refer to the number of classes it meets, without counting repeats.

There is a subset of \(\mathcal P\) edges of size B, meeting \(O(h)\) classes, such that, writing \(\mu=\delta/(2-\delta)\),
\[
             S\ll w(h/w)^\mu+w((h+B)/w)^\delta .                \tag{1}
\]
With the additional fixed-ratio inputs the **same** subset satisfies
\[
                        S\ll w(h/w)^\delta+B .                  \tag{2}
\]
One may take precisely the ordinary edges joining consecutive nonbridge blocks of the clean chains actually used by the paths. In either formula \(B\le C h m_X\). In (2) only the bounded-price chains need be counted in B, and outside \(O(h)\) further entries their terms obey [the local obligatory cycle tests](radial_uniform_serial.md#3-two-elementary-changes-giving-unit-gain).

## 2. Proof of the two estimates

Assume \(1\le h\le w\), since otherwise the order bound is immediate. Add all path ends to the marks. As in [the true terminal forest](radial_uniform_all.md#7-true-layouts-and-universal-consequences), mark real sites also in every nonbridge block of order at least N and in any still unmarked leaf off its attachment. Their extra number is \(O(1+w/N)=O(1)\). There are \(O(h)\) special blocks of summed marked and joint count \(O(h)\), and \(O(h)\) clean chains of full private H stars. Each edge at any marked site lies in a special block. A used chain is traversed by exactly one path from end to end, and all its individual nonbridge terms are strictly below N. The total price on special blocks is \(O(w(h/w)^\delta)\): there are \(O(h)\) visits in all, drop the endpoints and bridge visits, then use the path estimate on X. The same bound holds for the sum of the largest nonbridge prices \(U_i\) of the individual chains, taking one maximum passage per chosen block and deleting its end sites. Use \(U_i=1\) if there is no such block. The low count in X is at most z and \(w/N\le2\).

For the used chains i that have any nonbridge terms, write \(k_i\) for their number, \(f_i\) for the number of internal identifications, and \(B_i=k_i-1-f_i\) for their internal bridges. Leave the possible two outer bridge leads untouched. Every simple cycle of H using one of those \(B_i\) edges must traverse the entire chain since it cannot close internally using a bridge, and only the two ends lead outside. Thus all such edges are in a single series class per chain even if the route is now evaluated in H. Let \(B=\sum B_i\). This proves the asserted class and edge bounds. Put \(m=\sum k_i\) and let D be the sum of the actual maxima of the m individual nonbridge terms.

The order-decreasing rule gives \(f_i\le\min_j d_{ij}\), where \(d_{ij}\) are the nonbridge minima, so
\[
     \sum_i f_i^2\le\sum_i f_i k_i\le D,\qquad
                  m\ll h+B+\sqrt{hD}.
\]
Every term gives one path of its maximum length contained in a block of X. Drop its two ends to make the families disjoint even at identified contacts. This costs at most \(2m\) and \(m\le w\) up to a fixed factor by the block sum. Hence
\[
               D\ll w((h+m)/w)^\delta,\qquad
               S\ll w(h/w)^\delta+B+D.
\]
If the square-root term dominates in the bound on m, divide the resulting inequality on D by \(D^{\delta/2}\). Otherwise charge \(h+B\) directly. This proves (1) since \(B\le w\).

For (2), [the serial price dichotomy](serial_neighborhood.md#3-a-dichotomy-for-all-constituent-prices) applies with fixed constants. Its ratio test \(p<16v(d+1)\) at the chosen donor order v is supplied by [the finite-context detour proof](radial_uniform_detour.md#5-fixed-catalogues-and-scope). Every chain above its fixed price cap has summed maxima \(O(U_i)\). On all others the nonbridge maxima are bounded separately by the same fixed cap, and there are only boundedly many identifications per chain by the one-block deletion rule. Their sum is therefore \(O(B+h)\), counting now just those chains. The bounded-catalogue occurrence claims on modifiable terms use (3) of [strict serial descent](radial_uniform_serial.md#2-a-linear-bound-on-all-admissible-increases). This proves (2). A separate family of exterior returns was never installed simultaneously.

## 3. Every root

Take any root in H with a completed radius R. Set \(W=|B_R|\) and let \(m_R\) be \(m_X\) measured on the ball. Take \(r\in[R/2,3R/4]\) with \(|S_r|\ll W/R\). In \(X=H[B_r]\) mark the last sphere, the old possible low site and use a geodesic of length r. Thus \(h\ll W/R\). Since \(w\le W\), (1) gives
\[
             R\ll W R^{-\mu}+W(m_R/R)^\delta .
\]
In particular
\[
              \boxed{\quad W\gg R^{1+\mu}
                                \quad\text{or}\quad
                           W\gg R^{1+\delta}m_R^{-\delta}.\quad}  \tag{3}
\]
If there are no two-edge cuts, or more generally \(m_R=O(R^{1-\mu/\delta})\), the all-root bound \(W\gg R^{1+\mu}\) follows with just the weaker inputs. The same proof at \(W\le A R^{1+s}\), \(0\le s<\mu\), forces \(B\gtrsim_A R^{1+s-s/\delta}\) joining edges lying on the selected path and \(m_R\gtrsim_A R^{1-s/\delta}\). This follows by keeping B in (1) until the last inequality.

With (2) at hand,
\[
                 R\ll W R^{-\delta}+m_R W/R
     \quad\Longrightarrow\quad
       \boxed{\displaystyle |B_R|\gg
             \frac{R^{1+\delta}}{1+m_R/R^{1-\delta}}.}            \tag{4}
\]
This gives the endpoint exponent \(\delta\) at **every** root under \(m_R=O(R^{1-\delta})\). It also isolates the only large-class obstruction to this deduction when H has two-edge cuts. At \(W\le A R^{1+s}\) for any \(0\le s<\delta\), the bounded-price chains use \(B\gg R\) internal bridges. At least one actual class supplies \(\Omega_A(R^{1-s})\) of them. They lie on the same geodesic. There are even \(\Omega_A(R^{2-s})\) distinct two-edge cuts on these edges, by summing \(\binom{B_i}{2}\) over the \(O_A(R^s)\) chains. Pairs from different chains are never counted twice. This is a local statement requiring no information on the length of the exterior return.

When an ordinary minimum has a cutvertex, one can apply the same reasoning on the two genuine one-defect lobes, using a half-length subgeodesic and a contained smaller ball as in [the mixed-radius transfer](radial_uniform_turn.md#6-disjoint-and-mixed-radii). The witnessing bridge pairs there are also two-edge cuts of the entire graph since the other lobe attaches at one vertex only. These alternatives alone do not bound the largest two-edge-cut class uniformly.

The [geometric annular refinement](radial_uniform_annuli.md#3-a-local-all-root-bound-in-a-genuine-minimum) improves both exponents by paying only the next separator, and in the stronger version forces \(\Omega(L/\ln(2+L))\) actual edges in one class in a ball of insufficient growth.
