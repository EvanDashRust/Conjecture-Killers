# Pass 452 — Exact paid-pair prices on the mixed links

29 December 2026 UTC. **Written finite extension of [Pass 451](Pass-451.md).** The third departure in the sparse-label branch can be chosen at the first actual singleton, where the original arm already has a power price. This supplies the precise payment identity and lattice condition in Mabel's paid-pair theorem, without assuming that an entire two-body path gives a dyadic. The two-body branch with distinct opposite labels also admits a *variable* through menu. Separately, every genuine singleton subset has constant vertex expansion relative to its actual outside contacts; this yields a finite terminal-linkage bound without the assumption of a growing minimum qualifying core. These are steps toward simultaneous routes, not an unrestricted vertex ceiling.

The principal remaining geometric license for the paid-pair argument is to place enough of the distinct tips on common physical path bins with the required independence and density. The arithmetic alone cannot replace that. No theorem is claimed for arbitrary records having no such external route system.

## 1. Relative vertex expansion on the actual singleton population

Use H, X=H-q, original marks Z, contact forest F, bounded ordinary-body size K and singleton set S from Passes 449–451. Put S_0=S-q and let Y denote all actual contact vertices of F. None of the bare singleton sites has an edge to an open ordinary-body interior. Write C_e for the constant of [embedded loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/embedded_loss.md), increasing it to at least one.

For any nonempty set U⊂S_0 put \(W=N_X(U)\setminus U\). Keep the induced physical graph on U∪W, and mark W and the inherited Z sites. Every nonempty unmarked subset U' with at least three other vertices in this graph has at least three distinct outside neighbors. All its original X-stars are retained, and if there were at most two neighbors, a minimal subset of U' with that property would be one of the original open shores. It cannot lie entirely among singletons. Thus the embedded-loss bound gives
\[
                     |U|\le C_e(1+|Z|+|W|).                   \tag{1}
\]
This says that bare singleton subsets, rather than arbitrary subsets of the whole host, expand uniformly toward actual outside contacts. It makes no assertion about their internal degrees after cutting away all bodies.

Here is a routing consequence that will be useful when selecting many compact starts. Let D be a protected set of physical sites of X. Let R⊂S_0-D be any set of roots, and let the terminal set consist of all \(Y-D\), together with any chosen set of singleton terminals disjoint from D and R. Seek paths with singleton interiors, avoiding D, ending at distinct terminals, and using a distinct root for each path. The maximum number of vertex-disjoint such paths is at least
\[
 \max\!\left(0,\left\lceil
                  \frac{|R|-C_e(1+|Z|+|D|)}{1+C_e}
                          \right\rceil\right).                \tag{2}
\]
Indeed work in the graph on S_0∪Y, deleting D; no use of a body interior is needed. By vertex Menger (cut sites may include termini), a separating cut Q leaves a set U of reachable singleton sites containing R-Q. Its outside neighbors in X are all in D∪Q since every contact outside D∪Q is a terminal and all singleton edges are retained. If U is empty the bound follows from |Q|≥|R|; otherwise (1) applies. Rearrange \(|R|-|Q|\le C_e(1+|Z|+|D|+|Q|)\). Truncate paths at their first terminal; the interiors are singleton sites. The claimed bound follows.

For a linear root bank and a sufficiently sparse protected set, (2) gives a linear number of disjoint paths. After increasing a fixed length cutoff, a linear subfamily is bounded in length by their total actual order at most N. The endpoint of one of these paths may be that root's own body contact. The non-own-contact guarantee of Pass 451 is a different result; (2) must not be used to silently infer it.

## 2. A stronger escape alternative when the initial opposite contacts are injective

There is a useful companion to the sparse-left escape proof in Pass 451. Start with a linear matching of distinct singleton sites w_i to distinct y_i, and a choice of distinct opposite contacts x_i corresponding to the F bodies on y_i x_i. With the two-color selection of Pass 451, all three lists are disjoint and the original J_i=P_i-x_i are private. Here the x list is **not** assumed sparse. Let D protect Z and any additional small set, but not necessarily the x list. Retain the parameters a,r,lambda,c of Pass 451 §2 for this bank.

Repeat exactly its maximal non-own-contact path selection with protected D. It gives p disjoint paths of length≤r and the set \(B=D\cup\bigcup V(\text{paths})\). As before discard records with J_i or w_i meeting B. The large residual-component failures are at most \(N/(a+1)\), while each small failed component U has at most a sites and all its outside X-neighbors are in B∪{y_i}.

For this small U keep U and J_i and the same actual edges as before, but fold the label set **B∪{x_i}**, since x_i may not already lie in B. If x_i∉B it has no edge into U, because that would give a different reachable contact of distance≤a<r. All ordinary degrees are full and the folded apex has at least two incidences. A duplicate in this fold gives a power-two opening; if it uses x_i∉B this would require a retained x_i incidence and another label incidence at the same site, impossible since the only such x_i edges go to private J_i interiors. Otherwise the graph is simple and the proper one-defect comparison gives a dyadic through the folded apex.

If the unfolded endpoints both belong to B, the earlier fixed-power projection counts these records by \(2\lambda |B|\). If not, the only possible endpoint outside B is x_i, and its forced path to B necessarily traverses the full body from x_i to y_i, then a singleton passage in U to the selected B label. The raw unit change of the body also gives a unit change on this exact path interface (not necessarily consecutive to the chosen power). Because the original x_i are injective, these records form a private bank of bounded **power-and-unit arms from B to distinct opposite contacts**. Their actual label at B may repeat; no repetition at the x_i tips is needed.

Writing t for the number of these latter records, we obtain
\[
                 m\le N/(a+1)+c(|D|+(r+1)p)+t.               \tag{3}
\]
The proof counts the same failed roots and private supports as Pass 451. In a growing setting with sparse |D| and p=o(N), it therefore forces a linear bank of power-and-unit arms with sparse left label set B and injective contact tips. Equivalently, at fixed sufficiently small bounds on |D|/N and p/N it gives a positive density t and a correspondingly small B. This is an escape alternative, not a claim that arbitrarily large actual minima exist. If p is linear, many of the non-own-contact routes exist as in Pass 451. When y_i is not an F leaf the other endpoint of the target body could be y_i; Section 2 does not silently reinterpret that self-return as an open path.

## 3. A foreign departure at the first singleton itself

Now use the actual two-body records of Pass 451. Each is constructed from x_i,y_i,w_i and a genuine singleton-only escape w_i→z_i of length d_i (1≤d_i≤r), followed by an independent ordinary body P'_i whose other pole is x'_i. The two body menus are L_i,L'_i. The compound support excluding x_i,x'_i is private, neither label list meets any support, and y_i,z_i and w_i are separately injective. The left label list x_i is sparse. Every singleton of the bare connector is an original full X-degree site, since the escape avoided the original marks.

Shorten each escape within its own original vertex set to a shortest path with the same endpoints. This preserves all support exclusions and disjointness, and it makes the new escape induced: there is no nonconsecutive chord, since it would shorten it. Denote its new length again by d_i. It cannot change its singleton-only interior. Some previously long offsets may become short; apply the exact short-price charge to the **new** lengths.

The first singleton w_i has two distinct neighbors on the record passage, namely y_i and its next escape site. Neither open ordinary-body interior can have any edge to w_i by privacy. Nonconsecutive adjacency to another escape site is impossible by the shortest choice. Thus w_i has at least one additional actual neighbor outside the compound support. When both endpoint lists are sparse, put A equal to their union; these neighbors are either in A or foreign to A and the support.

For a record with such an extra neighbor v in a label set B' containing x_i, the real path from x_i via its original body to y_i, then w_i, then v has menu
\[
                                  L_i+2 .
\]
By [oriented spacing](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/oriented_spacing.md) this includes a dyadic provided K+1<N. If v=x_i the actual cycle is forbidden; otherwise it is a projected power opening. Notice that this exact power does not come from (4) of Pass 451, which might have a long offset. It uses precisely the first singleton.

Take the bipartite relation of records to extra neighbors of w_i outside support and A. A matching of maximum size nu yields a cover with record and actual-vertex parts. Remove the record part and any records whose support meets the vertex part (total at most 2nu), and append the covered vertices to A, giving a label set B'. Every remaining record's extra neighbors lie in B'; it has at least one. The preceding exact projection, with private original supports off B', gives
\[
                    p'\le 2\nu+2\ell(h+\nu),
              \quad h=|A|,\quad\ell=1+\lceil\log_2(K+2)\rceil .
\tag{4}
\]
Thus if h≤p'/(4ell), then \(\nu\ge p'/[4(1+\ell)]\). Keep a largest class of a three-coloring of the matched records' conflict graph, drawing a directed conflict when a chosen tip lies in another record's support. Outdegree is at most one and the undirected conflict graph is 2-degenerate. The resulting actual extra neighbors v_i are distinct and outside every selected support and A. Each is adjacent to **w_i itself**, not an arbitrary position of an unknown connector.

## 4. Exact paid pair in the two-sparse-label case

In the setting of Section 3, both original label lists are sparse enough for (4). Before applying (4) drop every record whose shortened escape has length at most two. They cost only \(O_K(|A|)\) by the [four-offset comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/folded_spacers.md#four-exact-offsets) on the two independent ordinary menus. Choosing the sparse thresholds sufficiently small from the prior densities leaves a linear bank.

For a surviving record with d_i≥3, let u_i be the site at distance two from w_i on the escape. It is a genuine singleton, not the terminal contact z_i. Let v_i be the matched extra neighbor from Section 3, outside all original supports. The physical through path from v_i via w_i and the first two escape edges to u_i has length three. Both tips are distinct and none belongs to the old labels. The raw left-body menu \(L_i+1\), measured from w_i to x_i, has a power c_i≥4 by oriented spacing. Choose one such actual path; it uses no escape site except w_i since the left body is private.

The same record as an alternative to crossing can pay from v_i to x_i at price \(a_0=c_i+1\), and from u_i to x_i at price \(a_1=c_i+2\). The latter goes backwards along the two original escape edges, then through the left body. Neither payment traverses the other primary tip. No simultaneous use of both payments is asserted or required. Trim all unused support beyond u_i, including the right body. Different records remain disjoint outside the labels, and the old tips are injective. For the paid-pair notation with \(b_0=3,b_1=0\) and constant menu U={3} we obtain
\[
                 a_0+a_1=2c_i+3=2c_i+b_0+b_1.               \tag{5}
\]
The two-part of b_0 is one, which divides every c_i. This is **exactly** the constant-menu lattice requirement, including the correct costs of the seams. Arbitrary long-offset two-body menus in Pass 451 did not imply such an identity. The unused right body supplied the distinct bare first stretch; no nonexistent direction or simultaneous body routes are needed in (5).

## 5. Variable paid pair in the injective-right-label case

Take instead the two-body alternative of Pass 451 with left labels sparse and right contacts x'_i independently distinct. Drop the O(number of left labels) records whose x'_i belongs to the left label set A; this is allowed because right contacts are distinct. Work now with each compound support **including** x'_i as a prospective second tip, rather than treating x'_i as a protected sparse label. Distinct right tips never meet any other compound support by the role-color construction. Put only the old left labels in A.

Use the same shortest-path replacement as in Section 3. If the extra neighbor of w_i lies inside this enlarged support, it can only be x'_i. This is the sole new possibility. First handle the records with w_i adjacent to x'_i. Their escape length is not one: the full body P'_i together with w_i and its two edges to both poles z_i,x'_i would be a smaller one-defect graph. Thus the old first escape successor v_i of w_i is a singleton distinct from z_i. Switch the bare escape to the actual one-edge path w_i→x'_i, reverse the right body, and choose its old z_i as the second tip. The old first successor v_i is now a genuine extra departure outside the shortened support. It is distinct across these records, lies in the original private escape, and misses all other shortened supports and labels. The first and second tip lists of this subfamily are disjoint. If this class is linear, retain it. In the resulting new records the escape length is one, and their variable right passage menu is unchanged by reversing its two poles.

Otherwise retain a linear subfamily having no adjacency w_i x'_i. Every extra neighbor of w_i is now outside the enlarged support. Apply the matching/cover argument (4) to the enlarged supports, with only the sparse left labels as A. The power-two-shift openings \(L_i+2\) do not depend on the right pole. The same conflict thinning guarantees distinct extra tips v_i outside all chosen enlarged supports and A. In particular none coincides with any second tip x'_j. We have again obtained a linear private bank. These records use the old x'_i as the second tip. The matching argument remains valid if an extra neighbor is the second tip of another record: covering or conflict thinning counts it as a site of that enlarged support.

In either class, let d_i denote the final singleton-escape length (one for switched records), and let the right body have raw menu \(L'_i\) in the appropriate orientation. Write t_i for the second tip. A full simple through passage from v_i to t_i has variable menu
\[
                                  U_i=d_i+1+L'_i .
\tag{6}
\]
The raw right body has a unit pair, so the difference gcd of U_i is one. Fix any chosen \(\ell'_i\in L'_i\), use \(b_0=d_i+1+\ell'_i\) and \(b_1=0\). Choose a genuine power c_i∈L_i+1 at the first singleton as before. From v_i the payment to the old left label is \(a_0=c_i+1\); from t_i traverse the fixed right-body passage, the bare escape backwards to w_i, then the chosen left power arm, giving \(a_1=c_i+d_i+\ell'_i\). These two alternatives each avoid the other tip. The exact identity is now
\[
                                  a_0+a_1=2c_i+b_0 .          \tag{7}
\]
The two-part of the difference gcd of U_i is one. This is the **variable-menu** paid-pair requirement. The chosen alternative through paths and the alternative payments are physically valid, and different records are private off the left sparse labels and their two tip lists. We did not need a power in the complete two-body menu from one old label to the other.

The through and payment data in both §§4–5 belong to a fixed finite palette depending on K,r. Hence one can thin each positive-density bank to a uniform type, including the same c and a full fixed U, at a constant factor. No limit at unbounded price is used.

## 6. What this supplies, and the remaining route problem

The exact arithmetic and privacy hypotheses in Mabel's [paid-pair occupation theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/dense_paid_pairs.md) and [serial paid-record theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/serial_paid_records.md) are now available for the two-body branches, **if** the requisite bins can be built through their actual tips outside the private supports. For the finite high-incidence-girth alternative see [finite paid tree](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/finite_paid_tree.md). Equations (5) and (7) explicitly give the payment identity; (6) gives a unit difference rather than a residue inferred from an unverified interval.

What is not supplied here is a long disjoint-bin path family carrying a positive density of these records, with all the prescribed path/label exclusions. The singleton routing bound (2) gives a direct way to link a linear bank to actual contact targets with protected cuts, but this does not by itself give that long-bin geometry, or two disjoint continuing paths per tip. A finite bank of exact payments cannot be used as if all of them were simultaneously usable on an arbitrary route. The injective first-label branch also has the escape alternative (3), not a completed transfer to the paid theorem. The new mixed obstruction is now the geometric assembly rather than simply the first local modular identity. Unrestricted Erdős #64 remains open.

## Checks and scope

The [controls](Pass-452-controls.js) test 10,000 artificial paid arithmetic choices, reversed-body accounting, induced shortest-path chord elimination, cut and covering arithmetic, and abstract folding degrees. [Receipt](Pass-452-controls.txt). They do not test arbitrary global graph inputs or prove the cited earlier theorems. This is written mathematics under those inputs, not a new Lean proof.

Mabel has just pushed [cd6e6ce](https://github.com/EvanDashRust/Conjecture-Killers/commit/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f), which contains a substantial complementary result: [bounded-ratio surplus](https://github.com/EvanDashRust/Conjecture-Killers/blob/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f/Research/Erdos64/work/astra63/bounded_ratio_surplus.md) gives an actual full interval with positive excess proportional to the physical minimum in every sufficiently large ordinary body whose maximum/minimum ratio stays bounded. Thus growing raw-menu failures require unbounded ratio. The toll routing, adaptive owner pool and stationary binary-depth arguments are new written dependencies. This proof is separate from our fixed bounded-record arithmetic. It offers a possible next closure in conjunction with the earlier high-ratio donor trimming, but does not itself give a bound on the entire counterexample. Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf), East [fb78a85](https://github.com/EvanDashRust/Conjecture-Killers/commit/fb78a85e9135fe1edbc5f3e470981d93cf4874cb).
