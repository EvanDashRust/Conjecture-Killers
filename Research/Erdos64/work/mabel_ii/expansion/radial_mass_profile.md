# Where a robust set of physical terminals must concentrate in every level tree

2 January 2027 UTC. We combine the [actual separator along a geodesic](expander_integral_routes.md) with [the simultaneous width bound](radial_thin_packing.md). The terminal lower requirement need only hold for physical vertex deletions. There are no connectivity or expansion assumptions on an individual level. In particular a terminal set chosen for volume retention can be moved to one **small-diameter** part while preserving retention at a constant factor.

## 1. One physical graph, arbitrary root

Use X simple, 2-connected, dyadic-free with \(n\le2N\) and z original low sites. Require the inputs of [the integral separator](expander_integral_routes.md#1-statement) and use
\[
       2<Q<3,\qquad p=Q-1,\qquad L=\lceil\log_2(2n)\rceil,\qquad
           B(r)=(1+z)\ln(2r)+n r^{-p} L^E
\]
at a sufficiently large fixed power E. The global logarithm suffices. For the set of levels and their diameters use [the difference-count transfer](price_difference_seed.md#3-iteration-consequence) at this same Q. Corresponding weaker ranges work with the smaller exponents of the earlier tests.

At any root o let \(f=d_X(o,\cdot)\). Take the actual [tree of parts](radial_thin.md#4-layers-and-arbitrary-connected-pieces). A node u at depth i represents the level-i sites of one component \(C_u\) of \(X[f\ge i]\). Its whole descendant subtree, including u, consists precisely of the projections of the physical sites in \(C_u\).

Assign nonnegative mass to actual vertices, of total M. For \(0<t\le M/2\) let \(N_t\) be the number of nodes u with
\[
                            t\le \operatorname{mass}(C_u)\le M-t.
\]
Suppose any deletion separating two sets of mass at least t costs at least \(F_t\) actual vertices. Both separated sets must survive the deletion in this convention. For example

* at unit vertex masses take \(M=n,\ F_t=\alpha(X)t\), by applying expansion to the smaller side,
* at unit mass on each of h robust terminals take \(M=h,\ F_t=t/(10C)\). Here robust means that after deleting any j sites with \(j\le h/(10C)\), some component retains at least \(h-Cj\) of the original h terminals, \(C\ge1\) fixed.

There is a fixed \(C_1\) such that for any sufficiently large integer r with \(C_1 r L\le F_t\),
\[
                   \boxed{\displaystyle
                N_t\ll (M/t)rL+L B(r).}                         \tag{1}
\]
Consequently, at another fixed logarithmic power A,
\[
 \boxed{\displaystyle
     F_t\ge C_2 (nt/M)^{1/Q} L^A
        \quad\Longrightarrow\quad
       N_t\ll L^A\big(1+z+n^{1/Q}(M/t)^{1-1/Q}\big).}            \tag{2}
\]
In particular the premise with robust terminals holds at \(t^{Q-1}\ge C_3(n/h)L^{AQ}\) and with volume at \(t^{1-1/Q}\ge C_2 L^A/\alpha(X)\). The constants in the robust case can depend on C. For example take \(r\) a sufficiently large constant multiple of \(\lceil(nt/M)^{1/Q}\rceil\) in (1), and then \(A>E+2\).

## 2. Simultaneous losses in disjoint open bands

For a node u at depth a and a strict descendant v at depth b put
\[
        U_{uv}=C_u-\big(\{f=a\}\cup C_v\big),
        \qquad l_{uv}=b-a.
\]
Every edge leaving this open band goes to one of its two boundary levels. Choose an o-geodesic P to a level-b site of \(C_v\). For this P the branch function g of [the actual separator proof](expander_integral_routes.md#1-statement) satisfies
\[
      \{g\ge b\}=C_v,\qquad
      \{g\le a\}\supseteq V(X)-C_u,\qquad
                       \{a<g<b\}\subseteq U_{uv}.
\]
Indeed g is the greatest level at which the point remains in the high component of the final P site, so these follow by nesting. It is 1-Lipschitz. The chosen P projects to this ancestor chain.

Here is the simultaneous version of the [bad interval bound](expander_integral_routes.md#1-statement) needed below. Use **different** P if necessary at different bands, assuming just that their open sets \(U_{uv}\) are disjoint. Let \(l_{uv}\ge C_0 r L\) for a sufficiently large constant. For each take the separator candidate in \(a<g<b\) constructed in that proof, the sites of its fixed supporting paths in this range. These candidates have size \(O(l_{uv})\). If none of the candidates separates its own \(\{g\le a\}\) from its \(\{g\ge b\}\), then
\[
                          \sum_{uv} l_{uv}\ll L B(r).                \tag{3}
\]

We verify precisely which counts are shared in (3). In each individual argument let \(p_{uv}\) be the length of failed r-windows on P, counting only windows wholly in the indexed interval, \(e_{uv}\) its exceptional-level count and \(w_{uv}\) the failure length on its shortest avoided route. Take \(w_{uv}=0\) if the interval was already paid by exceptional levels. The [single-walk comparison and binary shifts](expander_integral_routes.md#4-a-long-time-away-from-the-supports-is-impossible) give
\[
               l_{uv}\ll L(r+p_{uv}+e_{uv}+w_{uv}).
\]
This use is individual. All physical additions and removals are in the original X, and no two circuits from different bands have to coexist. Write j for the number of bands.

* Omit P windows meeting the two limiting levels, at cost \(O(jr)\). All remaining tested intersections of two open r-balls lie at strictly intermediate g-levels except at the two window ends. Indeed g is 1-Lipschitz and takes the correct endpoint values. The tests are disjoint across bands. Within a band alternate windows as in [the compressed interval count](expander_binary_intervals.md). This bounds \(\sum p_{uv}\ll jr+B(r)\).
* The shortest avoided routes are chosen separately, each avoiding its own original support. All their tested windows lie inside the given open band by [the end buffers](expander_integral_routes.md#3-rungs-and-protected-windows-on-w). Different bands therefore use disjoint tests also on these routes, and alternating windows inside each route is valid by their geodesicity off the support. Thus \(\sum w_{uv}\ll B(r)\). No assumption of disjointness from the tests in the first count is required.
* Each exceptional level t has one site at \(f=g=t\) farther than r from \(P_t\), connected to it at levels at least t. Omit levels within \(20r\) of a boundary of their band, costing \(O(jr)\). For every remaining witness its ball of radius \(10r\) is wholly inside the band by g. Across different bands these balls are disjoint. Within the same band greedily pick levels at separation greater than \(12r\), at a loss of a factor \(O(r)\). Apply [the all-root packing estimate](radial_thin_packing.md#1-the-distance-test-and-the-count) at \(\lfloor r/3\rfloor\) to all picked sites. This bounds \(\sum e_{uv}\ll jr+B(r)\).

These three sums suffice. Increasing \(C_0\) absorbs \(O(jrL)\) and proves (3). The argument also works using P windows strictly within the band throughout the original proof.

## 3. Counting the heavily loaded nodes

Nodes whose descendant mass is at least t form a rooted subtree. Its leaves have disjoint masses at least t, so their number and the number of branching nodes are \(O(M/t)\). The sum of degrees at the branching nodes is also \(O(M/t)\). Delete these branching nodes from consideration. The remaining nodes form \(O(M/t)\) disjoint ancestor chains. On each retain just those with descendant mass at most \(M-t\), a final interval by monotonicity. This covers all but \(O(M/t)\) of the \(N_t\) nodes.

Tile each chain of remaining nodes by disjoint node intervals having \(\lceil C_0rL\rceil\) edges each, omitting at most this many nodes at one end. Their open bands are disjoint. Indeed for two incomparable top nodes this follows by disjoint component sets. If one top node is strictly above the other, the second must descend from the bottom node of the first interval. Otherwise there would be a branching node of the mass-at-least-t subtree inside the first interval, or they would have overlapping node intervals. The first band excludes the whole descendant subtree of its bottom node.

For each such interval the two sets \(\{g\le a\}\) and \(\{g\ge b\}\) each have mass at least t. With \(C_1\) sufficiently large in §1, the candidate of size \(O(C_0rL)\) cannot be a separator, by the definition of \(F_t\). Hence (3) bounds all their lengths. Summing the omitted nodes and replacing lengths by node counts proves (1).

## 4. Projecting retained terminals to an actual compact level

One can keep a genuine lower witness even when it is inconvenient to use the terminal sites returned by a block calculation. Let h sites Y be robust as in §1. Take a centroid in the level tree with unit weights on their projections. Let S consist of the actual vertices in that one part. Every component of \(X-S\) has at most \(h/2\) Y sites, since projected edges stay within one part or follow the tree. Then
\[
 \boxed{\displaystyle
       \text{some }Y'\subseteq S,\qquad |Y'|\ge h/(10C),\qquad
          \operatorname{diam}_X Y'\ll_b z\ln(2n)+n^b
                           \quad(b>1/3).}                         \tag{4}
\]
Use the [difference-count hypotheses](price_difference_seed.md#3-iteration-consequence) at this power, or \(b>1/Q\) at a weaker exponent. The set \(Y'\) is robust at coefficient \(C+1\), with the **same volume guarantee** as the original Y whenever such a guarantee holds.

Indeed the distance bound follows from [the all-level proof](radial_thin.md#4-layers-and-arbitrary-connected-pieces). For the lower assertion, a deletion of fewer than \(h/(10C)\) sites cannot hit every Y-to-S path, allowing trivial paths and terminal hits. Otherwise the giant carrying at least \(9h/10\) terminals after that deletion would have to miss S and be inside one component of \(X-S\). Thus Menger supplies at least \(h/(10C)\) vertex-disjoint paths from distinct Y sites to distinct S sites. Use the latter as \(Y'\). After any further deletion of \(j\le |Y'|/(10(C+1))\) sites, take the guaranteed component for Y in X after **that deletion alone**. At most Cj chosen starting sites are missing from it and at most j linking paths were hit. Therefore the same component contains at least \(|Y'|-(C+1)j\) projected terminals. The metric diameter is measured in X. We have not asserted that the paths witnessing the diameter are contained in S.

For example, in a growing induced 2-connected lower test K from [the nested selection](nested_lower.md#1-physical-statement-and-the-returned-alternative) put \(v=|K|,\ \alpha=\min(1,\alpha(K))\). Use [mass terminals](mass_terminals.md#1-integral-selection-with-a-prescribed-pool) at \(h=\lfloor \alpha v/16\rfloor\), with the whole K as the pool. If h grows, for every root one actual level part contains \(\Omega(h)\) distinct sites with the previous deletion conclusion, retaining at least
\[
                             v-(1+1/\alpha)j
\]
physical sites in the same component. At \(z\le v^{1-a}\) that part has diameter \(O_b(v^b)\) for every \(b>\max(1-a,1/3)\) at the additional inputs. The metric guarantee can be much smaller if the actual z is smaller. When \(z\ln v=o(h)\) and \(h\ge v^{1/3+\eta}\) for fixed \(\eta>0\), this concentrates a robust terminal list of linear size in h in a set of diameter \(o(h)\). Neither a linear upper bound on the order of that set nor a positive internal expansion coefficient for its induced graph follows from its small diameter.

## 5. A restriction on a balanced gap at a physical lower witness

Suppose on one root branch an interval of length d has both endpoint masses at least t on the indicated opposite sides. For every sufficiently large r with \(C_1r L\le F_t\) we get
\[
                      d\ll L\{r+B(r)\}.                            \tag{5}
\]
Apply §2 to disjoint successive subintervals of length \(\lceil C_0rL\rceil\) on that branch, leaving at most one remainder. On the volume choice \(t\gtrsim n\), if
\[
                       d\gg (1+z)L^2+n^{1/Q}L^{E+3}
\]
with sufficiently large coefficient, then
\[
                  \boxed{\displaystyle
           \alpha(X)n\ll (n/d)^{1/(Q-1)} L^{E+4}.}                    \tag{6}
\]
Indeed choose \(r=\lceil C_3(n/d)^{1/p}L^{(E+2)/p}\rceil\) at large enough constant. This makes (5) impossible by the lower bound on d. Thus \(F_t\le C_1r L\). The same argument for robust terminals with t a fixed positive fraction of h gives (6) with h on the left, including when the guaranteed component retains almost all physical sites. At \(d\) comparable to \(\sqrt n\), and \(z=o(\sqrt n/L^2)\), (6) gives every fixed power above \(1/4\) as an upper bound on the size of such a robust list divided between those two sides.

A volume separator may put the two large sides at much smaller ordinary distance than d. In that case (6) supplies no upper estimate at this scale. Formula (4) locates many actual terminals without assuming a balanced gap but still gives no small-order carrier with their full stars.

[Finite checks](radial_mass_check.py) and [receipt](radial_mass_check.txt) test 425 disjoint open bands, 120 pruned subtrees, 110 actual centroid projections and 4,332 retention inequalities after deletion. Run `python -B radial_mass_check.py` with NetworkX. The arithmetic separator bound relies on the specified analytical inputs.

## 6. One common metric region for every robust terminal projection

Fix a robust set Y of size h at coefficient C. For every deletion of at most \(k=\lfloor h/(100C)\rfloor\) sites there is a **unique** component containing more than half the surviving terminals, and it contains at least \(h-Ck\) original terminals. Call a physical set essential for this list if it meets that component after every such deletion. Any set containing more than \(Ck\) of Y is essential. Every centroid part S constructed in §4 is essential too, since all components off it originally contain at most half of Y. This includes **all choices** of root and centroid, without a bound on the number of choices.

Any two essential sets A,B satisfy, at every sufficiently large r with \(C_1rL\le k\),
\[
   d_X(A,B)\le\operatorname{diam}_X A+\operatorname{diam}_X B
                                +O(L(r+B_{\rm loss}(r))) .         \tag{7}
\]
Here \(B_{\rm loss}\) denotes the function called B in §1. For a proof take a shortest path of length d between A and B, with its own first end as root. Its 1-Lipschitz branch projection starts at zero and ends at d. All A sites project to levels at most \(\operatorname{diam}_X A\), and B sites to levels at least \(d-\operatorname{diam}_X B\). If any intervening levels remain, every cut across them must cost more than k. A smaller one would leave points of the two sets in the same component. The proof of (5) along this path gives (7) on the intervening length. No assumption on how far the preliminary projection paths travel is used.

In particular fix \(b>1/3\) and take \(Q<3\) with \(b>1/Q\). If \(h\ge n^b\), then the union of **all the actual centroid parts of Y at every root** has diameter
\[
                              O_b(z L^2+n^b).                      \tag{8}
\]
Choose \(r=\lceil n^{1/Q}\rceil\), so \(C_1rL\le k\) eventually. The term \(L(r+B_{\rm loss}(r))\) is \(O_b(z L^2+n^b)\), and each individual diameter is covered by (4). Apply (7) to every pair. The polynomial exponent in (8) can be strictly smaller than that on h if h has any additional power margin. More generally all essential sets of diameter at most R fit in the same diameter bound with an additional \(O(R)\).

There is a volume interpretation. If \(h\) was chosen as in §4 from expansion \(\alpha\), every set of more than \((1+1/\alpha)k\) sites is essential by the preserved volume inequality. In fact **every vertex set S whose removal leaves components of order at most \(n/2\)** is essential, since that same guaranteed component at a deletion of k sites has order greater than \(n/2\). Thus, at \(\alpha n\ge 32n^b\), all balanced separators of diameter at most R are in the same metric region of diameter \(O_b(R+zL^2+n^b)\). This conclusion is on actual vertex sets. It places no upper bound on the number of their sites or on the number of times a high-degree vertex can serve there.
