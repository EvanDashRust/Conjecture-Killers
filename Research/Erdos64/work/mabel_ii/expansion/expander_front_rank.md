# The whole frontier is a binary rank test

2 January 2027 UTC. This short proof strengthens and simplifies [the common growth argument](expander_common_front.md). It replaces **all** distant-exit, short-contact and small-scale minor estimates there. It counts an entire star class at once. No restriction \(h\ge n^c\) is required, and the intersection moment is unnecessary. In particular this works with the connected quotient estimate and the explicit partition used for the [localized rank tail](expander_basis_moment.md), without the stronger signed-power comparison after arbitrary deletions.

## 1. Lower bound for any edge wave

Let G be a finite simple 2-connected graph. Let J be a nonempty subgraph with no isolated sites. Write b for the number of its sites incident with at least one G edge outside J, and c for the number of connected components of J. For \(D\ge3\) let \(J^+\) be the union of J and all simple G cycles of length at most D sharing at least one **edge** with J. Write \(\tau_D\) for the codimension of the span of those lengths in the binary cycle space of the **whole G**, using also the short cycles disjoint from J. Then
\[
              \boxed{|E(J^+)|-|E(J)|\ \ge\
                                b/4-c/2-\tau_D/2 .}             \tag{1}
\]
In fact one may add \(1/2\) when both J and its edge complement are nonempty. No order guard, upper degree or forbidden cycle hypothesis is used.

Make a bipartite multigraph on the nontrivial components of J and of the graph of the other edges. Use one edge for every one of the b actual shared sites, joining its two component names. Map an even edge set of G to the parity at each such site of its **entire J incidence list**. The image lies in the cycle space of the multigraph: in every J component the parity sum vanishes by handshaking, and the other incidence list has the same parity at each site. Conversely, pair the indicated odd sites within each component on either side and connect along arbitrary paths, summing modulo two. This produces a genuine binary preimage in G. Thus the rank of this map is exactly the cycle rank of the incidence multigraph.

Every component of the complement that has edges meets J at at least two different sites. Otherwise a sole common site separates a nonempty part of that component from a surviving J site in G. The argument includes an extra chord of J as a two-contact component. The complement thus has at most \(b/2\) nontrivial components, so the image rank is at least \(b/2-c\). For the improvement by one, the incidence graph is connected by connectivity of G and the absence of isolated sites in the two edge lists. Empty complements satisfy (1) trivially.

On a simple G cycle a nonzero coordinate at v requires **one** J edge and **one** other edge at v. If its length is at most D, it is therefore adjoined to \(J^+\). The entire short span projects into the coordinates where at least one new edge was added. Those coordinates number at most twice the gain in edges. The other basis directions number at most \(\tau_D\). Comparing ranks proves (1). In particular the many edges of one very long cycle are never counted as equally many independent directions. The proof does not convert an even subgraph into a price test.

## 2. The compact union at arbitrary scales

Use the hypotheses of [common growth §§1–3](expander_common_front.md#1-statement) except for any polynomial relation between h and n. In particular G has order \(n\le2N\) and at most one site below degree three. For each physical subgraph \(X_i\) of order \(h_i\ge h\) and expansion at least a fixed \(\epsilon_0>0\) take its [fixed return block](expander_universal_return.md#1-the-return-statement) \(B_i\). Write M for the number of different sites in their union, not their summed orders, and \(L=\lceil\log_2(2h)\rceil\). Use fixed positive \(\delta\le1/4\) in [the guarded support convention](radial_uniform_turn.md#1-parameters-and-statement), \(p=1/(1-\delta),\,q=1+p>2\). We obtain
\[
                \boxed{\displaystyle
                 M\ll_{\epsilon_0} n\, h^{-q} L^{132q-1}.}       \tag{2}
\]
For the shared-label or private-interior conditions in [common growth §7](expander_common_front.md#7-consequences-with-shared-labels), the same bound holds for the **sum** of the \(h_i\). In particular for t such tests
\[
                     n\gtrsim_{\epsilon_0}
                                    t\,h^{1+q}/L^{132q-1}.
\]
No additional degree assumption on low-count width tests is made beyond the indicated shared-label condition and the [separate compact extraction](expander_width_carrier.md#6-a-constant-expansion-region-in-the-concentrated-case).

For the proof let \(R=h/(100 L^{130})\). Start with the union of the edges of the \(B_i\), and at step j use (1) with
\[
                     D_j=\lfloor R/(j+1)^2\rfloor,\quad j\ge0 .
\]
Use at most \(C_0 L\) rounds at fixed \(C_0\), so \(D_j\ge3\) eventually. Every new edge is reached by a chain of overlapping cycles with cumulative length at most \(2R\). Thus the [marked-substitution argument](expander_common_front.md#2-cheap-returns-prohibit-a-bounded-substitution) applies unchanged: from a particular \(B_i\) the marked route costs at most \(O(\ln(2h_i))+2R+O(1)\), below half of its return threshold \(h_i/\lceil\log_2(2h_i)\rceil^{130}\) uniformly for large h. For this use \(x/\log^{130}(2x)\) is eventually increasing and ceiling rounding changes the comparison by a factor tending uniformly to one.

Consequently at order w of the current graph the [bounded-substitution and fixed-modulus test](expander_common_front.md#3-many-sites-with-an-unused-incidence) gives \(b\ge c_1 w\), with \(c_1>0\) fixed independently of the number of cycles. The number of components is \(O(w/h)\), since each contains a whole original block of order \(\gtrsim_{\epsilon_0} h\). Thus the edge count grows by at least a fixed factor \(1+c_2\) whenever \(\tau_{D_j}\le c_1 w/4\). Indeed use (1) and the absolute linear upper bound on the number of edges on w sites.

By the [localized rank tail](expander_basis_moment.md#1-statements),
\[
              \tau_{D_j}\ll n\, R^{-q}(j+1)^{2q} L^{2q-1}.
\]
This input applies at the stated numerical comparison, actually using the [connected support bound](expander_quotient_support.md#1-the-support-bound) in G with the [uniform path and signed displacement assumptions](radial_uniform_turn.md#1-parameters-and-statement), and the [explicit partition](expander_partition.md#1-partition-statement) for localization. The argument of [the minimum-representative calculation](expander_basis_moment.md#2-choice-of-the-subgraph) uses only 2-connectivity, the comparison and at most one original low site.

If (2) failed along a sequence, the last bound divided by \(M(1+c_2)^j\) would be uniformly \(o(1)\), since \((j+1)^{2q}/(1+c_2)^j\) has a fixed finite supremum. The initial edge count is at least M and every subsequent order w is at least a fixed multiple of the edge count. Induction therefore gives the growth factor at every step. With \(C_0\) sufficiently large the resulting edge count exceeds \(O(n)\), using \(n/M\le h^q\) on a contrary sequence. This contradiction proves (2).

## 3. A direct inverse statement

The geometry through (1) gives a lower test even without the stated rank upper tail. For the same blocks and at an integer threshold \(D\ge3\), use a constant D for J equal-threshold rounds, whenever
\[
                      JD\le h/(50L^{130}).
\]
Here J denotes a number of rounds only. If \(\tau_D\le c_3 M\) for a sufficiently small fixed \(c_3\), the edge count must increase by the same fixed factor at every round. Thus
\[
           \boxed{\quad \tau_D\ge c_3 M
                         \quad\text{or}\quad
                 n\gtrsim M(1+c_2)^J .\quad}                    \tag{3}
\]
For \(n/M\) polynomial in h this gives at least \(c_3 M\) missing directions at threshold \(D\asymp h/L^{131}\), choosing its fixed coefficient small enough. The only upper inputs for (3) are the fixed-modulus local test and the small-order localization used in common growth §3. One does not need a stronger signed-distance bound for the inverse rank implication.

## 4. Checks

The [rank script](expander_front_rank_checks.py) computes the binary image directly from a cycle basis, compares it with the component formula and measures actual added edges by enumerating simple cycles. Run `python -B expander_front_rank_checks.py` with NetworkX. There are 16,984 partitions including 3,313 with disconnected retained side, 67,114 round tests and 15,000 checks of the polynomial-to-geometric comparison. [Receipt](expander_front_rank_checks.txt). The rank inequality has no dyadic hypothesis. The fixtures do not test the separate arithmetic access or local fixed-modulus input.

## 5. Summing even at unrelated widths

For a fixed \(C>0\) let \(F_i\) be physical tests inside \(U_i\cup\partial_G U_i\) with disjoint nonempty \(U_i\), under the shared exterior convention of [common growth §7](expander_common_front.md#7-consequences-with-shared-labels). Suppose \(w_i\ge3\) are lower bounds for bag size, each test has order at most \(C w_i^{2+\eta}\) and at most \(Cw_i\) low sites **in that test**. Use \(\eta\) and the additional hypotheses of [the terminal-majority transfer](expander_terminal_majority.md), with [the compact extraction](expander_width_carrier.md#6-a-constant-expansion-region-in-the-concentrated-case). Then
\[
             \sum_i \frac{w_i^{1+q}}{\ln^{132q+1}(2w_i)}
                          \ll_C n .
\]
Indeed in each test at large width take an induced block of maximum width, paying at most four further losses by the strict one-joint test. Take \(\lfloor w_i/3\rfloor\) robust terminals in that block to obtain a compact expanding subgraph of order comparable to \(w_i\). Its expansion coefficient is fixed at C and the common hypotheses. For the tests with \(H\le w_i<2H\), use (2) to pay their count times \(H^{1+q}\) at cost \(O_C(n\log^{132q-1}(2H))\). Divide and sum over dyadic H. Bounded-width terms cost \(O_C(n)\) by disjoint nonempty interiors. The same proof works for a list of compact expanding tests directly, using their own orders as \(w_i\) and no initial damage condition.

Thus there is a supercubic moment on the actual capacities of these tests. The conclusion controls a collection chosen at all scales, but only under the stated disjoint-interior and label assumptions. An arbitrary family may have the very same large core in every test, in which case the union charge is the appropriate version.

## 6. Localizing in a host with its own damage

Let the 2-connected ambient graph now have z vertices below degree three, at order \(n\le2N\). The same union obeys
\[
        M\ll_{\epsilon_0} z+
                   n h^{-q}\ln^{132q-1}(2n).                    \tag{4}
\]
This version is useful inside a measured block of order polynomial in the scale h. Assume the contrary along a sequence. Then \(z=o(M)\), so the original low sites are negligible at every growth stage. When a stage has order at least N, restriction to a bounded number of small batches still works. Use the [sub-half partition](expander_half.md#1-result) on the ambient graph at cap \(n/8\), with z original marks, so its charge is \(O(n^{1-a}+z)=o(n)\) for fixed \(0<a<1/2\).

For clarity use the unlocalized girth argument for the connected representative at rank \(u=\tau_D\). Apart from bounded scales the rank is at most n up to a constant, by the hereditary edge bound. If needed take a fixed fraction of the quotient dimensions at most n. Its representative has girth above D on its cyclic edges by injectivity. On the minimum-degree-two part use the [entropy estimate](basis_moment.md#3-localizing-the-girth-estimate), including the number of cyclic components by their individual size above D. The cyclic edge count is \(O(z+n^{1/q}(u\ln(2n))^{p/q})\), so
\[
              u\ll z\ln(2n)/D+nD^{-q}\ln^{2q-1}(2n).
\]
Here one may take \(D\ge\ln(2n)\), which holds at every test on a contrary sequence. Indeed \(h^q/\ln^{132q-1}(2n)\to\infty\), so \(h/\ln^{132}(2h)\gg\ln(2n)\) with diverging ratio. At \(D=D_j\) in §2 the z term is \(o(M)\) and the order term is \(o(M)(j+1)^{2q}\). The same growth proof applies and gives (4). In particular the ambient n of a compact-support test can be replaced by the order of a genuine enclosing block, measuring its own low sites first. It cannot be replaced by the order of a quotient or a union in which missing stars have not been counted.

**Alternative local input.** Equation (2) and the consequential bounds at a single low site also follow by [the protected two-arc method](expander_anchored_cycle.md#4-consequence-using-the-short-edge-tail) and [the independent short-edge tail](expander_edge_tail.md). In that argument the local [bounded cycle or two-contact alternative](expander_local_alternative.md) uses the physical label-pair theorem in place of the fixed-modulus marked logical bound.
