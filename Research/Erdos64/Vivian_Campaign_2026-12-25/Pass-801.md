# Pass 801 — local cut-cover descent and a square-root corridor bill, without maximum degree

**Status: new written deductions from Mabel's all-scale path and signed-forest theorems; geometric checks passed, no Lean certification.** Pass 800 made the width dependence much smaller, but it still measured each path bank in the entire ambient host and assumed bounded ambient degree on its sites. Here we remove both losses. A low-boundary 2-connected region of bounded ordered slab size and bounded crossing-cover size has **absolute bounded order**, independently of its ambient graph. For general multi-block regions the remaining obstruction is paid in their *actual blocks*. Combining this with the common-forest block bill of Pass 794 sharpens the global corridor volume to a square-root bound, including at arbitrary degrees.

## 1. A component count in the local graph, with no degree assumption

Let W be a connected nonempty finite simple dyadic-free graph of order w≤2N, where N is the actual one-defect witness minimum (possibly infinite). Let ℓ count its original degree-below-three sites, and let Y be any deleted set of size y. We use the sharpened count noted in [all_scale_paths, §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md#4-true-layouts-on-an-arbitrary-host), and give a direct proof so no quantitative radius-test constants enter:
\[
 c(W-Y)\le C(1+\ell+y\log(2+w/y)).
 \tag{1}
\]
The last summand is zero for y=0. For y=0 connectedness suffices; for finite N and y≥N the trivial bound w≤2y suffices. Otherwise 0<y<N.

Set aside components containing any original low site (at most ℓ); components of order at least N−1 (at most O(1), using w≤2N; none when N=∞); and components of order greater than w/y (at most y). In any remaining component all original degrees were at least three. Zero contacts with Y would itself be a smaller witness, and one edge to Y would yield one by dropping that edge. With two or more contacts, identify the Y ends to one vertex. If identification duplicates an edge, use the two-edge path through its physical inside endpoint between the two distinct Y labels. Otherwise the identified graph is simple, has minimum degree at least two and at most one bivalent, and has order less than N. It must contain a dyadic cycle through the identified vertex (any avoiding it is already in W). Opening gives a physical path of the same power-of-two length between two distinct actual Y vertices; coincident original Y labels would have given the forbidden cycle in W. The open part is wholly inside the component and has at most w/y vertices.

For any one fixed path length, the projected unordered pairs on the y actual Y sites are simple: two different components paying the same pair and length form a dyadic cycle of twice that length. A dyadic cycle of projected edges would likewise lift to a simple dyadic cycle in W because the open parts belong to disjoint components and the common length is a power of two. The projection has y<N vertices, so it is 2-degenerate by the definition of N (any subgraph of minimum degree three is a smaller witness), and has at most 2y edges. There are O(log(2+w/y)) possible dyadic lengths. This proves (1), with absolute constants and no edge-count assumption for large dyadic-free graphs.

## 2. Local path bills, including genuine cutvertices

Let b count all original blocks of W, bridges included; an isolated vertex has b=0. Use the same [all-scale path theorem, §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md#1-the-result). Fix one absolute exponent 0<δ<1. Any family of m vertex-disjoint simple physical paths in W, even when the paths cross original blocks, satisfies
\[
 \sum |V(P)|\le C w^{1-\delta}(1+\ell+m+b)^\delta+2b+m.
 \tag{2}
\]
Indeed split each path at original block transitions. In the block-cut tree a path never returns to a previous block without repeating an actual articulation. The total number of transitions is at most the number of original articulation sites, at most b−1 (for nontrivial connected W), since the paths are disjoint. Assign each shared transition vertex to just one adjacent visit, giving disjoint contiguous segments. Discard all visits in bridges (at most 2b sites) and original singleton paths outside nonbridge blocks (at most m sites). The remaining at most m+b segments are paths in actual nonbridge blocks of W. Apply the all-scale theorem **in W**, using w/N≤2, not in the ambient host. This is the same literal block-splitting operation as Pass 794. The singleton graph case is immediate.

## 3. Local ordered cut-cover theorem

Suppose the vertices of W are ordered into actual slabs, each of order at most K≥1, possibly empty. At every cut between successive slabs suppose there is a vertex set of size at most k covering all *actual crossing edges* (each crossing edge has at least one endpoint in the set). We can equivalently bound the maximum matching size of the bipartite graph of crossing edges, by König's theorem. This permits arbitrarily large degree and arbitrarily many crossing edges concentrated at a few sites. Fix one such cover Q_j of each cut, once for the whole argument. We do not need covers of successive cuts to be disjoint, nested or consistently on the same side.

**Theorem.** There are absolute C_1 and 0<θ<1 such that
\[
 \boxed{w\le F_k(K)(1+\ell+b),\qquad
        F_k(K)=[C_1 K\log(2+K)]^{\theta^{-k}}.}
 \tag{3}
\]
One may choose θ=δ/2, or any fixed 0<θ<δ with changed constants. In particular, a 2-connected region with fixed K,k and ℓ has bounded order **independent of ambient n**. All constants inherited from the input path theorem are unevaluated.

### Actual cover descent

Start with D_0 empty. At each stage, in every current connected component that occupies more than one slab, choose an actual simple path from its first occupied slab to its last. Delete all chosen paths simultaneously. Let m_i be their number. The paths are vertex-disjoint and m_i≤c(W−D_i).

For every original cut spanned by a surviving component C after i rounds we claim \(|Q_j\cap C|\le k-i\). Initially true. A descendant C' spans only cuts spanned by its parent C. The parent path crossed each such cut at least once, even if it skipped intermediate slabs on long edges. Each actual crossing edge meets the fixed cover Q_j; removal of the path therefore removes at least one vertex of Q_j inside C. C' is a subset of the remaining C, so the inequality decreases by one. Components within a single slab can be left alone and never acquire a wider span. After k rounds no survivor spans a cut, since an actual crossing edge in a connected spanning component would need a cover vertex. Thus each final component has order ≤K.

This is strictly more general than the former edge-cut descent: a large physical star across a cut costs just its center if chosen in that cut's cover. It uses actual vertices and edges, not path-length proxies.

### Quantitative recurrence in W

Put a=1+ℓ+b and \(x_i=(|D_i|+a)/w\), so \(x_0=a/w\). If a≥w the bound is immediate. Otherwise \(0<x_i\le 3\). By (1), using monotonicity of \(s\log(2+1/s)\) on positive s,
\[
 m_i+b+1\le Cw x_i\log(2+1/x_i).
\]
By (2), the total removed path order plus old deletion mass yields
\[
 x_{i+1}\le C_2 x_i^\theta
\]
for fixed θ<δ, since the logarithm is absorbed in the smaller power; the discarded linear term and old x_i are absorbed in the same bound (x_i≤3). The coefficient does not involve k,K or degree. Iteration gives
\[
 x_k\le C_2^{1/(1-\theta)} x_0^{\theta^k}.
\]
The final component count (1) and single-slab size yield
\[
 1\le C_3K x_k\log(2+1/x_k).
\]
The monotone function on the right implies \(x_k\ge c/(K\log(2+K))\) for absolute c>0: at \(x=c/(K\log(2+K))\), substitution bounds the right-hand side by a constant times \(c(1+\log(1/c))\), which can be made smaller than one uniformly for K≥1. Combine the last two displays and absorb constants to obtain (3).

There is a corresponding **arbitrary-degree pathwidth version**: if W has pathwidth p, use the actual path hitting every nonempty bag of an active connected component (Pass 798), rather than the slab-cover path. After p rounds every survivor is a singleton. Equations (1)–(2) again apply in W and give \(w\le C^{\theta^{-p}}(1+\ell+b)\). Neither theorem presumes W itself is a true minimum; it is a real dyadic-free graph of order at most twice the witness minimum.

## 4. Simultaneous square-root corridor bill in a true host

Now take the actual 2-connected true minimum H of order n≤2N under Pass 794's hypotheses for its common-forest block bill. Let W_i be proper, nonempty connected induced regions, with overlaps only at marked sites, and their marks Z_i containing every actual exposed and original low site. Let z_*=Σ|Z_i|, w_*=Σ|W_i|, b_*=Σ b_i. In particular the W_i-low counts are at most |Z_i| and the number of regions is at most z_* by connectivity and properness. Suppose all W_i admit ordered slab covers as above with uniform bounds K,k. Regions originally disconnected may be split into their connected components with the same slab/cover bounds and inherited marks. Assume 1≤z_*≤n; larger z_* gives no useful saving.

Pass 794, §4 gives, with no degree constraint,
\[
 b_*\le C_4\sqrt{n z_*\log(2+n/z_*)}.
\]
This invokes actual outside bypasses in H and one common signed forest across all private clean block chains, not hypothetical virtual routes or separate reuse of the full host budget. Summing (3),
\[
 \boxed{w_*\le C_5 F_k(K)\sqrt{n z_*\log(2+n/z_*)}.}
 \tag{4}
\]
The same result follows for a fixed pathwidth-p bank using its local pathwidth coefficient. Thus for *fixed* k,K an individual proper connected corridor with constant actual exposure has order \(O(\sqrt{n\log n})\), even if it contains arbitrarily many actual blocks. If it is itself 2-connected, (3) gives the sharper **absolute finite bound** for that corridor. For the width-five K=45 and width-six K=18 banks of Passes 798–800, the square-root exponent replaces their weaker global exponents 1−δ^5 and 1−δ^6 in the nontrivial exposure regime whenever those powers are larger than 1/2; the two independent estimates can always be minimized. High-degree vertices inside W_i are no longer disqualifying for the mass theorem. The root-fragment hypotheses used to construct any particular carving bank are unchanged.

The coefficient also permits slowly growing widths: put L=log(n/z_*), and suppose L→∞,
\[
 k\le (1-\eta)\frac{\log L}{\log(1/\theta)},\qquad
 \log(2+K)=o(L^\eta),\quad 0<\eta<1.
\]
Then \(\log F_k(K)=o(L)\), and (4) yields \(w_*/n\le\exp(-L/2+o(L))\) with no ambient degree restriction. This is a near-square-root gain in the sparse boundary ratio, not merely a vanishing relative mass.

## 5. Radial application: thin annuli and their hidden blocks

Take an actual interval of consecutive BFS spheres [a,b] around any root in H, with every sphere of order at most K. In the induced annulus, actual crossing edges between one layer-prefix and the next layer-suffix have their left endpoints in the last included sphere, so their crossing cover has at most K sites; no maximum degree is needed and the crude K² edge bound is unnecessary. Split the annulus into connected components and mark its two extreme spheres and any original low sites (the only possible exterior contacts). If the annulus is proper, its total mark count is at most 2K+1. Thus for fixed K we have an order bound \(O_K(\sqrt{n\log n})\) for such a multi-block annulus, and any 2-connected induced component with constant marks has absolute bounded order. For a bank of thin disjoint annuli/regions, apply (4) to the total mark count, rather than multiplying the ambient bound by the number of regions.

This excludes the possibility that a positive fraction of a growing true minimum is hidden in uniformly thin radial strips separated by sublinear actual contact sites. A large locally thin region can still exist if its size is sublinear relative to the entire host and its original block tree has sufficiently many serial blocks with genuine exterior returns. We have not shown all distance balls or all separator-bank leaves have this width property. No universal fixed-block expansion factor, absolute unrestricted vertex ceiling or new numerical radius floor is asserted.

## 6. Deterministic checks

check_pass_801.js checks the combinatorial assertions on 620 connected synthetic graphs (124 high-degree hub fixtures), 31,103 vertices, 7,790 possibly empty slabs and 7,170 crossing cuts. It constructs crossing maximum matchings and corresponding minimum vertex covers, checks 132,201 crossing edges versus 51,929 cover-site occurrences, then executes the descent with 5,393 rounds, 4,112 physical paths, 33,514 actual cover crossings and 26,332 strict descendant checks. It checks block-trace splitting against 14,908 original blocks (14,578 bridges) and the discarded-site/transition budgets. Maximum actual crossing edge load 120, maximum cover load 28 and maximum degree 121; 9,357 final one-slab components. All passed. These fixtures verify the geometry and bookkeeping, not the analytic input theorems or a census of dyadic-free graphs. No external executable repository script was used.
