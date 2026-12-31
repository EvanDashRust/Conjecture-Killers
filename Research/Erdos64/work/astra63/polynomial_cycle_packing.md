# Polynomial loss for a physical packing of long cycles

31 December 2026 UTC. This transfers a single-cycle circumference saving to packings at arbitrary degrees. The two ideas are a fixed charge per cycle in an optimal family and sampling private pieces after a global cut. Contacts on much larger occupied cycles are included. Splitting one of those cycles costs no charge proportional to its order.

## 1. Statement and dependency

Let N be the least one-defect order, allowing infinity. Take any finite simple dyadic-free graph G of order \(n\le2N\) with \(O(n^{1-\epsilon})\) vertices of degree below three, where \(\epsilon>0\) is fixed. For every fixed \(\delta>0\) there is \(\eta>0\) such that **every packing of pairwise vertex-disjoint simple cycles, each of length at least \(n^\delta\), covers \(O(n^{1-\eta})\) sites**. Cycles in any subgraph of G are permitted. In particular the assertion is simultaneous over arbitrary subsequent deletions. No connectivity or maximum degree hypothesis is needed.

The input is the single-cycle conclusion in this setting for each fixed positive exponent on the low-site loss. Equivalently it excludes a sequence of such graphs of order \(w\to\infty\) with one cycle of length \(w^{1-o(1)}\). See [reserve placement and preparation](small_star_circumference.md#2-getting-the-reserve-and-exact-setting), [the tight matching](tight_two_pole_ladders.md), [the uniform modulus](ladder_station_modulus.md) and [the parity closing test](ladder_final_turn.md). The deduction below needs only this single-cycle input.

For \(0<\delta<1\) decrease \(\epsilon\) if necessary so \(0<\epsilon\le\delta/100\), and put \(\rho=\delta/10\). For \(\delta\ge1\) the claim follows directly. Use this same \(\epsilon\) throughout. Write \(A(a)\) for the assertion at exponent \(a\in[\delta,1]\), allowing constants in the hypothesis and conclusion. The case \(A(1)\) follows from the single-cycle input. Given \(A(b)\), prove \(A(a)\) whenever
\[
                   \delta\le a<b\le1,\qquad b\le (1+\rho/2)a .      \tag{1}
\]
Use the finite list starting at \(\delta\) with successive entries \(\min((1+\rho/2)a,1)\), applying the implication backwards. The power savings obtained need not be uniform as \(\delta\) goes to zero.

## 2. An optimal family

Fix a and b as in (1). If \(A(a)\) fails, we may take a sequence of orders tending to infinity with fixed constants in the hypotheses and packings at threshold \(n^a\) covering \(n^{1-o(1)}\) vertices. Set
\[
             M=\lceil n^a\rceil,\qquad c=M/4,\qquad
             w=\lfloor c/(100\log n)\rfloor ,
\]
with natural logarithms. At each order maximize
\[
                            \sum_{C} (|C|-c)
\]
over all packings of cycles of length at least M, with no upper cutoff. Each cycle earns between three quarters and all of its length, so the optimizing family still covers \(n^{1-o(1)}\) sites. Call the cycles of length at least \(n^b\) large. By \(A(b)\) their union V has order \(O(n^{1-\gamma})\) for some fixed \(\gamma>0\). The remaining cycles \(C_1,\ldots,C_k\), called small, have union R of order \(n^{1-o(1)}\). Use \(k\le n^{1-a}\). At every cycle, in a chosen cyclic order, make consecutive bins of w sites with a possibly shorter last one. At most
\[
                          K=O(n^{b-a}\log n)
\]
bins occur on a small cycle.

A connector is a simple physical path with endpoints on different optimizing cycles and no other visit to any optimizing cycle. In all counts below the connectors in a family are **vertex-disjoint including all their endpoints**. Their lengths are unrestricted.

## 3. Small-to-small connectors

Use any such collection between small cycles. Independently select a uniformly random bin on each small cycle. Retain each path with both tips selected. The multigraph of retained paths on the small cycles is a forest. In fact suppose it contains a simple circuit on r vertices, allowing two parallel edges as a circuit. At each participating cycle use its complementary long arc between the two distinct selected tips, dropping at most w edges. These arcs and paths make a single cycle missing all uninvolved cycles, of length at least \(r(M-w)\ge M\). The cost at most rw is strictly less than the saved charge \((r-1)c\). This would improve the objective.

Thus at most k paths remain, and each path has probability at least \(K^{-2}\) to be retained. The original collection has size at most \(kK^2\).

## 4. Small-to-large connectors

Now take a disjoint connector collection from small to large cycles. Select one random bin per small cycle as before. On each large cycle color its bins, in their cyclic order, by at most five colors so bins one or two steps apart have different colors. This follows by greedy coloring of a graph of maximum degree four. Select a uniformly random color among five independently of the small-cycle choices. Thus on any one large cycle between two consecutive selected bins there are at least two full or partial intervening bins, of which at least one is full. This holds in both directions when exactly two are selected.

A path is retained if its small tip is in the selected bin and its large tip is in a selected bin. Use the bipartite multigraph with one vertex per small cycle and **one vertex per selected large bin**, and an edge per retained path. Suppose it contains a simple circuit of length \(2r\le 10\log n\), allowing \(r=1\) for a parallel pair. It uses r different small cycles and r different large bins. Let u be the number of different large cycles touched, \(1\le u\le r\).

Keep the complementary long arc on each of these r small cycles. On each of the u large cycles cut out only the short path between the two connector tips **within each used bin**. Different cuts there are disjoint, and all remaining segments have length at least w. With one cut this uses the cycle length \(\ge M\), and with several cuts it uses the spacing of selected bins. Keep every remaining segment. Join the kept pieces using all \(2r\) connectors of the circuit.

This gives a graph of degree two on its used sites, with no repeated sites except at the required joins. Its components are genuine simple cycles, since the original graph is simple, the connector interiors avoid all the optimizing cycles and distinct connectors have distinct tips. Every component contains at least one kept small arc and at least one remaining large segment. This follows by tracing across either kind of piece, since every connector joins unlike types and no whole uninvolved cycle was included. So each new cycle has length at least \(M-w+w=M\), and there are at most r of them. The total loss in length is at most \(2rw\), less than c, while the number of cycles replaced exceeds the new count by at least u. This strictly improves the objective. The argument permits a large cycle to be split, and does not use it twice at an occupied site.

The multigraph therefore has no parallel pair or cycle of length at most \(10\log n\), so its number of edges is at most twice its order. Otherwise it has a nonempty subgraph of minimum degree three by iterating low-degree deletion. A breadth-first search from one vertex out to \(\lceil\log_2 n\rceil+1\) contains a cycle of length at most \(2\lceil\log_2 n\rceil+3\), since without one the consecutive tree layers at least double and there are at most n vertices. This contradicts the exclusion for large n.

There are \(O(n/w)\) large bins, counting final partial bins. Every original connector survives with probability at least \(1/(5K)\). Taking expectations bounds the original collection by \(O(K(k+n/w))\). The order of the large cycles was bounded by n at this step. We do not pay a factor inversely proportional to the saving exponent \(\gamma\) in \(A(b)\).

## 5. A cut separating the small cycles, with the large cycles available

Encode the k small cycles by distinct bit strings of length \(\lceil\log_2 k\rceil\), zero if \(k=1\). For each bit consider the two unions of small-cycle vertices according to its value. A vertex-disjoint linkage between those unions is taken in the **entire** G. On each path retain a subpath between consecutive visits to different small cycles, with no small-cycle vertex internally. If this misses V it is a connector of §3. Otherwise trim it at its first visit to V. This leaves a small-to-large connector of §4. The disjointness including tips is preserved and the two estimates apply separately. Hence the linkage has size
\[
                     O\big(kK^2+K n/w\big).
\]

By vertex Menger, allowing separator vertices in both terminal sets, there is a separator of this order for each bit. Take S to be the union of the separators. Then
\[
                  |S|\ll n^{1-a+2(b-a)}\log^3 n
                         =O(n^{1-\delta/2}).                     \tag{2}
\]
Here \(2(b-a)\le a\rho\) and \(a\ge\delta\). In particular V was **not** included in S as a whole. Every component of \(G-S\) meets at most one of the small cycles. The separator can meet those cycles arbitrarily often.

## 6. Sampling the private pieces

Select a length class \([D,2D)\) of the small cycles, D dyadic, containing a total of \(n^{1-o(1)}\) sites. There are at most \(1+\log_2 n\) classes, so this is possible. Write h for the number in the selected class. Then \(hD=n^{1-o(1)}\).

For each of the h cycles take the union \(A_i\) of the components of \(G-S\) meeting \(C_i\), possibly empty. These are pairwise disjoint by §5. With
\[
                      q=\max(1,\lfloor h n^{-\rho}\rfloor),
                   \qquad \pi=q/h,
\]
choose a uniform q-subset I of those cycles. Keep the induced graph
\[
                              G'=G[S\cup\bigcup_{i\in I} A_i].
\]
Every \(C_i\) with \(i\in I\) is present in full, since all its S vertices were restored. Every retained site outside S has all its original neighbors in \(G'\). Only at S might we have created new low sites. No bound on the number of incidences to S is required.

If z is the original number of low sites, we can choose I with
\[
                    n'=|G'|\le |S|+4\pi n,\qquad
                    z'\le |S|+4\pi z .
\]
Indeed the expected orders and old low counts of the sampled unions are at most \(\pi n,\pi z\) by disjointness. Use Markov's inequality for each positive expectation. The selected cycles cover at least \(qD=\pi n^{1-o(1)}\) sites deterministically. Since \(\pi\ge n^{-\rho}/2\), (2) gives
\[
       (\pi n)n^{-o(1)}\le qD\le n'=O(\pi n),\qquad
             |S|=o((n')^{1-\epsilon}).
\]
In particular \(n'\to\infty\), the chosen cycles have \( (n')^{1-o(1)} \) covered sites, and \(n'\le n\le2N\).

If \(q=1\) on a subsequence, then \(z'=O((n')^{1-\epsilon/2})\), since \(\pi n^{1-\epsilon}\le(\pi n)^{1-\epsilon}\). The one retained cycle contradicts the single-cycle input with that fixed exponent. Otherwise \(\pi\le n^{-\rho}\), so the exact original exponent is preserved:
\[
              \pi n^{1-\epsilon}
                      =\pi^\epsilon(\pi n)^{1-\epsilon}
                      \le n^{-\rho\epsilon+o(1)} (n')^{1-\epsilon}.
\]
Here \(n'=O(n^{1-\rho})\). By (1) we have \(b(1-\rho)<a\), hence every selected cycle has length at least \(n^a\ge(n')^b\) for all sufficiently large n. This contradicts \(A(b)\), which applies to \(G'\) with the same \(\epsilon\). This proves the induction.

The argument uses sampling of entire private components with **all** separator vertices restored. It makes no copies or identifications of separator vertices, even when they lie on cycles of other length classes. A change in the optimal packing is used only as an individual finite comparison in §§3–4.

[Finite controls](check_polynomial_cycle_packing.py) and the [receipt](check_polynomial_cycle_packing.txt) check the physical splice with repeated large hosts, a spacing obstruction, samples including entire cycles inside the separator, and the strict exponent inequalities. They do not test the separate circumference theorem.
