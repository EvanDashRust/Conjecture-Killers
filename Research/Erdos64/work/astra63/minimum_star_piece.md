# Small pieces or concentrated neighborhoods in a graph without dyadic cycles

30 December 2026 UTC. This removes the input expansion hypothesis from [the routing test](expander_entrances.md) at the cost of a precise small-set alternative. Instead of a total degree deficit we retain the **locations** of the original star losses. The minimizing induced set need not itself be 2-connected. This argument is inspired by [Ma's minimum-deficit extraction](https://arxiv.org/abs/2612.42014), with two disjointness observations needed to charge damaged pieces.

## 1. The reduction

Let G be any finite simple 2-connected graph with minimum degree at least three and no dyadic cycle. There is no order restriction. For \(U\subseteq V(G)\) put
\[
                b(U)=|\{v\in U:N_G(v)\not\subseteq U\}|.
\]
Alternatively allow low sites of G and add to the set being counted **every** low site lying in U. Everything below uses this latter convention if necessary. Fix \(0<a\le1/4\) and \(\delta>0\) and write
\[
               f(x)=a/(1+\log x)^{1+\delta},\quad x\ge1 .
\]

Among nonempty subsets of any prescribed set of vertices satisfying
\[
                           b(U)\le |U| f(|U|)                     \tag{1}
\]
choose one of least order n. There is such a set when the prescribed set itself satisfies (1), in particular for the whole graph at minimum degree three. Write \(H=G[U]\). Either \(n\le C(a,\delta)\), or a set of at most \(n^{83/1000}\) sites of H has at least \(n^{981/1000}\) distinct external neighbors **in H**.

In particular at maximum degree bounded by any fixed \(\Delta\) the least U has bounded order depending only on \(a,\delta,\Delta\). When the original graph satisfies (1), for any allowed a this forces an actual nonempty bounded piece with at most an a fraction of its vertices exposed. Its lower size is sensitive to a. A proper piece with at least two sites has at least two exposed sites by 2-connectivity. The size bound obtained here does not by itself rule out a finite graph.

The same proof works for a graph of order at most N under its one-defect comparison, allowing low vertices counted as above, **without** 2-connectivity. In this comparison only, the cleaner estimate on exposed sites for proper pieces need not apply.

## 2. Expansion at U

Put \(t=n^{1/1000}\). We will apply the buffer construction from [entrance §§2–3](expander_entrances.md#2-two-elementary-expansion-facts). For a nonempty \(V\subset U\) of size \(s\le n/2\), put \(B=N_H(V)\setminus V\), \(h=|B|\). If \(V\cup B=U\), the desired expansion is immediate. Otherwise both \(V\cup B\) and \(U-V\) are proper. Only members of B can have new exposure in either smaller set. Hence
\[
   (s+h)f(s+h)+(n-s)f(n-s)< b(U)+2h\le n f(n)+2h.
\]
For every \(y\in[s,n)\), one has \(y f(y)\ge s f(n/2)\) when \(s\le n/2\) and n is large. On \([s,n/2]\) this follows by monotonicity of f, and above \(n/2\) by monotonicity of \(y f(y)\). Applying only this bound to \(y=s+h\) yields
\[
      2h>s(f(n/2)-f(n))=\Omega_{a,\delta}(s/(\log n)^{2+\delta}).
\]
So H has vertex expansion at least \(1/t\) for large n.

## 3. Counting the lost sites once

Deny the concentrated neighborhood alternative. Make the buffers and consider any one step with its current pruned graph J as in [entrance §§3–4](expander_entrances.md#3-reserving-connected-sets-before-choosing-the-supports), applied within H. Mark in J every originally low site and every vertex missing an incidence **from G**. Let E be this set. We have
\[
                  |E|\le n f(n)+t^{981}=O(n f(n)),
\]
since \(H-J\) contains at most \(t^{83}\) sites. We require an improved count in §4 of that proof since this estimate is too large to pay a factor of \(t^3\) even once.

For a connected set W in J of size at most \(t^3\), with at most \(q\le 2t\) different exterior neighbors there, let \(E_W=|E\cap W|\). Include W and those neighbors and apply minimality of U. This is a nonempty proper subset of U, all of whose exposure apart from E in W is charged to the included neighbors. With \(D_n=(1+\log(2t^3))^{1+\delta}/a\) one obtains \(|W|\le D_n(E_W+q)\). We need the **smaller** multiplier
\[
                    D_*=O_{a,\delta}((1+\log\log n)^{1+\delta}).
\]
It applies whenever \(|W|+q\le(\log n)^A\) for a fixed A. For this, use instead the upper bound on \(1/f(|W|+q)\) in that range.

To achieve this, throughout this application keep the stronger expansion from §2. In the original buffer proof the expansion of J after one pruning is at least half the initial expansion. Thus the small sides after deleting one or two sites have order \(O_{a,\delta}((\log n)^{2+\delta})\). The sets consisting of an \(O(\log n)\)-cycle and the small components after deleting it have order at most \(O_{a,\delta}((\log n)^{3+\delta})\). We can and do use \(D_*\) for both families, by fixing \(A>5+\delta\). All coarser power bounds used for the buffers remain valid.

**First disjointness.** Take the inclusion-maximal nonempty connected sets of size at most half of J with at most two different exterior neighbors. They are pairwise disjoint. Each has size at most twice the reciprocal expansion of J. If two different ones meet, their union is connected and below half the order. The intersection has at least two outside neighbors since both differences are nonempty and each set is connected. The vertex boundary is submodular, by counting the union of closed neighborhoods and subtracting cardinality. Hence the union has at most two exterior neighbors, contrary to maximality.

Mark E and every one of these maximal sets containing a member of E. The resulting dirty set has order at most \((1+3D_*)|E|\), by disjointness and the estimate on W. This covers every small component after at most two deletions that contains any current exposure.

**Second disjointness.** As in [the wider-degree argument](even_expander.md#4-wider-degrees-under-dyadic-avoidance), take a disjoint family of \(O(\log n)\)-length cycles C in J whose union has order \(\Omega(n)\). Here \(|E|=o(n)\) suffices. If working below N use only the simple projection and one-defect test of [entrance §4](expander_entrances.md#4-finding-a-cycle-free-of-damaged-small-sides). For each C let \(D(C)\) consist of C together with all small components after deleting C. These sets are nested or disjoint. Indeed if one of the cycles lies in the other's small side, the latter's giant survives and gives nesting. If each cycle lies in the other's giant then \(D(C)\), connected and missing the other cycle, lies wholly in that other giant.

If every \(D(C)\) meets the dirty set, take the distinct maximal such sets. Their count is at most the size of the dirty set. All vertices of each \(D(C)\) except those of C and \(E\cap D(C)\) retain their original full stars inside \(D(C)\), since no small component touches the giant after C is removed. Thus by the same minimality bound each maximal set has size at most
\[
                       D_*(|C|+|E\cap D(C)|).
\]
By disjointness their total size is at most
\[
                 O(D_*^2\log n\, |E|)
                  =O_{a,\delta}\left(n
                   \frac{(1+\log\log n)^{2+2\delta}}{(\log n)^\delta}\right)
                  =o(n),
\]
contrary to coverage of the cycles. Thus at **each** construction step there is a cycle C whose entire \(D(C)\) misses the dirty set.

## 4. Conclusion and repeated extraction

The rest of [the short attachment proof](expander_entrances.md#5-two-entrances-or-a-smaller-through-piece) goes through. If using 2-connectivity of G, [the local variation argument](even_expander.md#2-local-variation-without-any-forbidden-cycles) applies because every undamaged site still has its full star even in G. The small cut sides have fewer than n sites, so a cut with fewer than two neighbors in G would contradict that connectivity. If using order at most N, the one-defect proof at the same step applies. Both give the physical dyadic contradiction, proving the alternative in §1. The argument did not require that H be the entire original graph or a graph of least order among counterexamples.

For example take G as in §1 with minimum degree three and fixed maximum degree \(\Delta\), of order m. An inclusion-maximal disjoint collection of sets of bounded size satisfying (1) has union R of size at least
\[
                              \frac{m f(m)}{2(1+\Delta)}
\]
when the allowed size is the constant from §1 enlarged so that \(n^{981/1000}>\Delta n^{83/1000}\) at all larger n. Indeed if R is smaller, \(V(G)-R\) has order at least \(m/2\) and exposure at most \(\Delta |R|\), so it passes (1). Applying the least-subset conclusion there gives another disjoint bounded set. The bounded subsets need not be 2-connected. They have their indicated real external incidences and may have more than two low sites. The displayed estimate does not by itself yield a contradiction, a numerical bound on their order or a one-defect subgraph.

The [controls](check_minimum_star_piece.py) and [receipt](check_minimum_star_piece.txt) check both disjointness arguments on finite examples. The proof of the large-size implication is analytic.
