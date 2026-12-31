# The sharp high-girth density bound also survives sparse vertex deletions

31 December 2026 UTC. This gives a shorter proof and a stronger conclusion than [the one-apex route](degree_free_girth_density.md). Its only graph expansion inputs are [the protected link test](robust_two_step.md) and [the elementary small-side decomposition](pocket_torso.md#2-separate-all-small-sides-at-once). It uses the finite [marked tree calculation](apex_strand_tree.md), including its computer-assisted step. No assumption about an order minimum for Erdős–Gyárfás is made. All graphs are finite and simple.

## 1. Results

Let G have no cycle whose length is a power of two at least four. Suppose there are \(n=|G|\to\infty\) vertices, and deleting a set X of \(o(n)\) **vertices**, without any degree restriction, leaves graph girth tending to infinity. Forests have infinite girth. Write b for the number of bivalent sites, l for the number of sites of degree zero or one. Then
\[
 \begin{split}
                 2e(G)&\le 3n+o(n),                              \tag{1}\\
                 b+l&\ge \tfrac3{11}n-o(n).                     \tag{2}
 \end{split}
\]
When \(l=o(n)\) one has \(b\ge 3n/8-o(n)\). The constant 3 in (1) is sharp by [triple subdivisions](sharp_girth_density.md#1-result). A fixed maximum degree gives a sharper average-degree bound by that same theorem.

In particular there exist absolute constants \(g_0,C\) such that in **every** dyadic-free G, if X meets all cycles of length at most \(g_0\), then
\[
                      n\le C\bigl(|X|+b+l\bigr).                 \tag{3}
\]
Thus a maximal vertex-disjoint packing of circuits of this fixed bounded length covers a fixed positive fraction of G when low sites are negligible. This includes disconnected graphs of arbitrary degrees and without any order license. In fact for any fixed \(\gamma<3/11\), under \(b+l\le\gamma n\), the packing has at least \(c_\gamma n\) members for a sufficiently large fixed cutoff \(g_\gamma\). When \(l=0\) one may take any \(\gamma<3/8\).

The key intermediate assertion is the following **marked graph bound**. Let F be dyadic-free of bounded maximum degree, growing order m and girth tending to infinity. Mark any set A of vertices, requiring that **no two different marks are joined in F by a simple path of length 2, 6 or 14**. Then
\[
                          e(F)+|A|\le3m/2+o(m).                 \tag{4}
\]
All three forbidden distances refer to real paths, not just graph distances. The labels adjacent to the marks need not be restored in any graph in the proof of (4).

## 2. Expansion of a least weighted piece

Suppose that (4) fails by a fixed positive fraction in a sequence with \(\Delta(F)\le\Delta\) fixed. Write \(P(Y)=e(Y)+|A\cap V(Y)|\) on induced subgraphs. Choose an irrational \(\lambda>3/2\) below the contrary lower bound for \(P(F)/m\), and
\[
                         f(s)=\lambda-\xi/(1+\log s)
\]
for \(0<\xi<\lambda-3/2\). Fix an integer \(s_0\ge10\) such that \((s-4)f(s)>3s/2\) for every \(s\ge s_0\). Choose an induced H in F of least order \(N\ge s_0\) satisfying
\[
                              P(H)\ge(N-4)f(N).
\]
Here N denotes only this order. It tends to infinity because on a forest the [tree bound](apex_strand_tree.md#1-the-two-assertions) on each component gives \(P(H)\le 3N/2\). By bounded degree and deletion of a vertex, \(P(H)\le\lambda N+O_\Delta(1)\).

Let U be a nonempty set of \(s\le N/2\) vertices and B its h exterior neighbors in H. Set \(p(U)\) to be the number of edges of H incident with U, counted once, plus the number of marks in U. By using \(H-U\),
\[
                              p(U)>s f(N)>3s/2.                 \tag{5}
\]
If \(s_0\le s+h<N\), use this same comparison and \(H[U\cup B]\), whose edges together cover H. This gives
\[
         (h-4)f(N)>(s+h-4)\bigl(f(N)-f(s+h)\bigr).             \tag{6}
\]
In particular \(h\le2\) requires \(s+h<s_0\). For \(s\ge s_0,\ h\le s/2\) the right hand side is at least a positive constant times \(s/(1+\log N)^2\), since \(s+h\le3N/4\). For \(s<s_0\) we have \(h\ge1\) by (5) and the forest bound. Thus H has vertex expansion at least \(1/t\) with \(t=N^{1/1000}\).

## 3. The kernel at robust sites

By [the protected link test](robust_two_step.md) at the fixed powers one through sixteen there is an induced J missing at most \(t^{83}\) sites of H, of expansion at least \(1/(2t)\), such that no real link between robust vertices has length 1, 2, 4, 8 or 16. In particular there are no direct edges between robust vertices. A vertex is robust if it stays in the giant of J after deleting any at most two other vertices. A link may use one whole connected region W of at most \(4t\) vertices whose external neighbors in J are just its two specified robust ends, traversing an actual path with all its internal sites in W.

Use the [small-side decomposition](pocket_torso.md#2-separate-all-small-sides-at-once): the maximal connected nonempty sides of order at most \(|J|/2\) with at most two exterior neighbors are disjoint and nonadjacent, and all remaining vertices are robust. Indeed expansion bounds each side's size by \(4t\). Overlapping incomparable sides would have an intersection with at least two external neighbors, hence a union with at most two by submodularity. Adjacent disjoint sides save one neighbor each on taking their union. Such unions remain small. A nonrobust site is in a small component of a qualifying deletion, and conversely the neighbors of a small side separate it from the giant.

A dirty site in J means one losing a neighbor from H. There are at most \(\Delta t^{83}\) in all. The small sides meeting these sites contain only \(O_\Delta(t^{84})=o(N)\) sites in total. Each remaining side W, with \(s=|W|\), has all its H incidences retained, so has \(s<s_0\) by (6). By (5) and integer rounding it has \(p(W)\ge(\lambda+c)s\) eventually, with \(c>0\) fixed: \(s\lambda\) is not an integer for any of the finitely many possible s, and \(f(N)\to\lambda\). All these costs are disjoint since distinct maximal sides are nonadjacent even in H. Therefore there are \(\Omega(N)\) robust sites. Otherwise the sum of the last lower bounds exceeds \(\lambda N+O_\Delta(1)\).

Make a simple graph K on the robust sites by joining any two that are the two exterior neighbors of some maximal side. Then K has minimum degree at least three, since deleting the at most two neighbors of a site with smaller degree would separate it in J from every other surviving robust site; there is another such site. Also \(\Delta(K)\le\Delta\). Choose one representative side per edge. Mark as exceptional both ends of each representative meeting a dirty site, costing \(o(N)\) vertices. All other representatives together with their endpoints form individual trees in J when only their own incident edges are included, by the uniform size bound and high girth. Each endpoint is incident by one edge since the open part is connected.

On a nonexceptional edge the path between its two endpoints is a strand with possible pendant trees at its internal sites. Any nonempty contiguous interval of internal positions, together with all its pendant trees, gives a set U of size u having exactly \(u+1\) incident edges in H. This uses the full stars away from the endpoints. By (5),
\[
                            2|A\cap U|-u\ge-1.
\]
Thus the length is at most 20 by [the strand table](apex_strand_tree.md#3-contiguous-intervals-on-a-strand) and cannot be a power of two.

Choose a robust site whose radius-five neighborhood in K contains no exceptional site; this is possible by bounded degree and the linear robust count. This neighborhood is acyclic, since a cycle there yields a cycle of at most eleven edges there by a breadth-first tree, and the lift costs at most 20 per edge. Therefore choose a rooted complete binary tree of height five in it. Replace the chosen edges by their representative trees with the marking induced by A. Different open parts are disjoint, and the combined tree is a subgraph of F. This meets all the requirements in the [binary tree exclusion](apex_strand_tree.md#4-combining-branches), contradicting the marked path condition. This proves (4).

## 4. Passing to arbitrary degrees

Let C be an absolute constant such that every simple dyadic-free graph on h vertices has at most Ch edges, by the [average-degree theorem of Liu and Montgomery](https://arxiv.org/abs/2010.15802). We use this bound on G, on actual induced subgraphs, and on private equal-length projections. In particular any family of paths of one fixed power length at least two between distinct members of a set Y, with interiors disjoint and avoiding Y, has size at most \(C|Y|\). Equal pairs would close a dyadic by doubling, and any dyadic in the simple graph of pairs would lift at a power-of-two multiplier. The endpoints need not be globally distinct across these paths.

Choose any small fixed \(\eta>0\). There exists an integer \(D\ge4\), bounded in terms of \(C,\eta\) alone, with
\[
                       D\,|\{v:d_G(v)>D\}|\le\eta n .
\]
In fact sum this left side over successive dyadic D. Each site is charged less than twice its degree, so a sufficiently large fixed number of levels suffices. Add to X all sites of degree above D, obtaining Y of size h. Thus \(Dh\le \eta n+o(n)\) for fixed \(\eta\). There is no need for the degree at X to be bounded.

At each length \(2,4,8,16\) take a maximal set of paths as in the projection observation on Y. Let T be the union of their open interiors, so \(|T|\le 26 C h\). In
\[
                              F=G-(Y\cup T)
\]
mark the sites A with neighbors in Y in the original graph. Each sees just one Y site, by maximality at length two. No two are joined in F at lengths 2,6 or 14. Appending their Y edges would give a dyadic cycle at a common label or another eligible path at two different labels. The graph F has girth tending to infinity and bounded maximum degree, so (4) applies for fixed \(\eta\).

The edges of G internal to \(Y\cup T\) cost at most \(C(h+|T|)\). The edges from T to F cost at most \(D|T|\). There is exactly one edge to Y per marked site, already counted in (4). Thus
\[
 e(G)\le e(F)+|A|+O_C(Dh)
        \le 3|F|/2+O_C(\eta n)+o_\eta(n).
\]
Small bounded F would also satisfy the last estimate. First take the upper limit divided by n, then send \(\eta\) to zero. This proves (1).

## 5. Defect count and packing

For a general G in §1 put
\[
             z=\sum_v(3-d_G(v))_+,\qquad
             E=\sum_v(d_G(v)-3)_+ .
\]
By (1), \(E\le z+o(n)\). Delete edges one at a time at sites of degree above three while any remain. At most E edges are needed as each decreases the remaining excess by at least one. The resulting spanning subcubic graph has degree sum at least \(3n-z-E\). In that graph X has incidence cost at most \(3|X|=o(n)\) and its removal gives high girth. The sharp [subcubic bound](sharp_girth_density.md#1-result) gives degree sum at most \(9n/4+o(n)\). Thus \(z\ge3n/8-o(n)\).

To count sites, first remove all l sites of degree at most one in the original graph, simultaneously. In the remaining graph the total positive deficit is at most \(b+l\), since each removed site costs at most one further incidence. If this graph is not of order \(\Omega(n)\), (2) is immediate along a subsequence with \(n-l=o(n)\). Otherwise it still has the hypotheses of §1 with sublinear X, so
\[
                    b+l\ge (3/8)(n-l)-o(n).
\]
This implies all the bounds of §1. To justify the fixed-cutoff form, a violation at every cutoff and every sufficiently small positive loss fraction supplies a sequence with the cutoff tending to infinity and \(|X|=o(n)\), contrary to (2) or its minimum-degree-two refinement. For bounded orders X would eventually be empty, leaving a nonempty forest. Such a forest has at least half its sites of degree at most two by summing \(2-d(v)\) on each nontrivial tree, and cannot have minimum degree two. For a maximal packing use the union of the cycles as X and divide its required size by the fixed length bound.

No upper threshold in this proof is asserted to be numerically practical. The conclusions are density restrictions, not an exclusion of finite small-girth graphs with large packings. In particular they do not establish the proposed strict one-third bound for the [packing valuation](packing_valuation.md).

[Supplementary script](check_marked_density.py) and [receipt](check_marked_density.txt) test the directed residues, every palette of lengths through twenty with power-of-two gcd, small projection and deletion counts, and the degree-tail estimate. They are finite checks of these steps only. The computer-assisted input to the marked density statement is [the separate tree calculation](apex_strand_tree.md).
