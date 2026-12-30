# Pass 531 — Adaptive fan windows and weighted payment by one physical short-cycle bank

30 December 2026 UTC. Written deduction from Mabel's [fan failures](https://github.com/EvanDashRust/Conjecture-Killers/blob/a8daa8a58c3048dff61923c1c1304cdc9aacfe1c/Research/Erdos64/work/astra63/fan_failures.md) at a8daa8a5, [shared boundary](https://github.com/EvanDashRust/Conjecture-Killers/blob/a8daa8a58c3048dff61923c1c1304cdc9aacfe1c/Research/Erdos64/work/astra63/shared_boundary.md), and [local path pricing](https://github.com/EvanDashRust/Conjecture-Killers/blob/a8daa8a58c3048dff61923c1c1304cdc9aacfe1c/Research/Erdos64/work/astra63/local_path_cut.md). It removes the ambient-path logarithm from a whole fully armed stretch, without assuming that the folds all succeed or that their true labels are the same. It also locates the genuine two-edge-cut restriction in the faithful case. This is not an unrestricted extraction or a new end-to-end Lean proof.

## 1. Data and conclusion

Let G be finite simple dyadic-free of order at most the one-defect minimum N. Take h>=1 actual labels H including all sites of degree below three. Let there be r vertex-disjoint bare paths off H, with t sites in total. At **every** site supply one actual branch to H, as in fan failures §6. The branch is connected with its base, has at least one label incidence, and its open interior misses H and the bare paths. Its interior has degree at least three in the supplied branch together with its actual boundary incidences. A direct edge is allowed. All branch interiors across all paths are mutually disjoint, and the only meetings between branches outside H are their own distinct bases. Extra G edges may be ignored. No assumption of small physical order of a branch is made.

Fix ell>=4 and one maximum-cardinality packing of vertex-disjoint cycles of length at least ell in G-X, with X a subset of H containing the deficiencies. Let R=R(ell) be the short cutoff and B=B(ell) the error coefficient from shared boundary. Short means length at most R within this **one** packing. Increase B and absolute constants as needed. Let T be an integer >= C_0 B (in particular >=4); put W=256T.

We construct a bank of actual paths with two ends in H, or actual simple cycles meeting H at exactly one site. Their nonempty open interiors are disjoint and all avoid H. Give each member a positive integer weight w_j<=W. Its actual length p_j exceeds T w_j. Write M=sum w_j and let u count short packing members wholly off H in the components of G-H touched by the constructed bank.

There is an absolute, unevaluated C such that
\[
 \boxed{\displaystyle
       t \le C\{T(r+h\log(2T))+B u/T\}.}                        \tag{1}
\]
In particular if t>=C_1 B(r+h log(2t)) (with a sufficiently large constant C_1), choose T proportional to t/(r+h log(2t)), rounded down. The bank in (1) then certifies
\[
                     u\ \ge\ c\,\frac{t^2}{B(r+h\log(2t))}.    \tag{2}
\]
All logarithms can be taken base two. For a growing collection with t a positive fraction of |G|, r+h=o(t), this branch is excluded: choose T diverging sufficiently slowly that T(r+h log(2T))=o(t) at fixed ell. Equation (1) forces u/t to diverge, whereas u<=|G|/ell. The condition of fully armed consecutive stretches is essential; this does not assert that every large minimum has such a collection.

We further prove a weighted flow refinement: for T>=C_2 B R there are many separate approaches from the **same** selected bank to different actual short members, with simultaneous quotas proportional to w_j on all but a controlled sum of weights. See §4.

## 2. Adaptive folding, with successful prefixes used rather than wasted

Reserve one site at the beginning of each nonempty bare path, and omit its branch from the window tests. This costs at most r sites and guarantees strict comparison order even when every remaining branch is enormous. On the remaining consecutive run start at its first position and extend a prefix until its fold first fails, or until the run ends. For each prefix fold only its selected branch label ends to one fresh apex, keeping its bare path and the actual interior incidences. A failure is a repeated edge or a dyadic cycle. Its witness opens to an **actual** path of power length Q>=2 between different real labels, with interior only inside that window and its branches. For a repeated edge this is the actual two-edge path through the repeated endpoint. For a dyadic, the folded cycle must use the apex and its two incidences must belong to different true labels, since otherwise the original G would contain that cycle. The comparison uses at most the original sites, replacing the original labels by one vertex and omitting at least the reserved site. The successful fold is strictly below N.

Take the entire first failed prefix (including its final position) as a window, and continue immediately after it. The preceding prefix of that window is successful by definition. Any final unfailed suffix is itself a successful window. Windows and branch interiors are disjoint.

* A failed window of v<=W sites is called short. If its witness Q<=Tv, put it on the low-power list. Otherwise retain the actual witness as a bank member of weight v. Its length is >T v.
* A failed window of v>=W+1 sites has a successful prefix of s=v-1>=W. For an unfailed suffix of s>=W use the whole suffix. Mabel's fan theorem on that successful fold gives at least 3s/40 positions with actual arm maxima p>floor(s/64)>=4T and no whole-arm interval [a,2a-1]. Each such arm has both external leads and only unit block joins, in particular a **unique** final label edge. Its entire price menu lifts to that one true label. Choose a longest arm path at each of these positions. Pair successive selected positions along the bare prefix, dropping at most one, and join each pair by its actual intervening bare segment. The result is a simple path between two different H labels or a simple cycle meeting H at its one repeated label. All open interiors remain disjoint even if other pairs use the same labels. There are at least s/40 pairs (s>=W>=128), each of length >8T. Give each weight one. Thus the large window contributes weight >=v/80 (or s/80 for an unfailed suffix).
* An unfailed suffix shorter than W is left out, at cost <W per original run.

No witnesses from large failed windows are used concurrently with their successful-prefix pairs. No comparison in one window borrows an arm from another.

The low-power list has Q<=TW. At a fixed power Q the corresponding actual paths projected on H give a simple 2-degenerate graph. A parallel pair would lift to a simple cycle of length 2Q; a dyadic circuit lifts with multiplier Q; and a projected subgraph of minimum degree three would be a smaller counterexample, since its order is at most h<N. Thus at most 2h such windows occur at a fixed price. Their total number of sites is at most 2Wh(1+floor(log2(TW))). We have proved
\[
 t \le r(W+1)+2Wh(1+\lfloor\log_2(TW)\rfloor)+80M .           \tag{3}
\]
Unlike an unconditional equal-width partition, this does not spend W sites on *every* successful large window for just one exported route. It converts a linear fraction of every long successful prefix into genuinely private returns, and only the small failed windows use a weight exceeding one. The witness list and pair list need not have equal numbers or prices.

## 3. A weighted route ledger allowing actual loops

Here is a bound on **any** subfamily I of the resulting bank (or any bank of the stated geometry and weights). Let Q be an arbitrary extra cut outside H. Write M_I=sum_{j in I}w_j, k_I=|I|. Let u_I(Q) count short members of the same fixed optimum wholly in components of G-(H union Q) touched by surviving interiors of I. Then
\[
                 M_I\le C_3\{Wh+B(|Q|+u_I(Q))/T\}.            \tag{4}
\]
All constancy is independent of the original path lengths, the maximum host degree, and the number of cut labels.

To prove it, split each loop at one private interior site chosen so that both pieces have at least two edges. This is possible since each loop costs >T>=4. Add these at most k_I sites to H as well as Q. Split every original source at all newly cut sites on it, keeping the real incidence edges there. There are at most 2k_I+|Q| new fragments (the open interiors of the original sources were disjoint). A fragment between consecutive cut sites without an open interior is simply kept as its fixed edge. In particular its signed price plus eta times its length costs at most 1+eta. Apply shared boundary §2 to the other fragments in the union of touched components at this enlarged boundary. The count of short members wholly in those components is at most u_I(Q). Keep the same original optimum in G-X. Its protection set X is contained in the enlarged boundary. The fragments have distinct ends within each path, and simultaneous disjoint interiors even when several use the same cut sites as ends. The total sum of nonnegative errors, including the fixed edges, is at most
\[
                    C_4 B(h+|Q|+k_I+u_I(Q)).
\]
Rejoin at the fixed cut sites in their original order. The supports avoid the enlarged boundary internally, and different original paths used no common internal cut sites. Thus the rejoined intervals [l_j,u_j] correspond to actual routes with the original true-label endpoints. For a loop this is a simple physical cycle with that one true label. Each has an error e_j>=0 satisfying
\[
                      2l_j-u_j\le-\eta p_j+e_j .
\]
This is not an application of the two-distinct-end path theorem to a loop directly: the split and the fixed joining sites are part of the comparison.

Call a source good if e_j<=eta p_j/2. A good loop is impossible, since its interval extends to twice its lower endpoint. The good nonloops project to a forest on H, since any simple circuit (including parallel pair) combines their actual intervals, with total upper endpoint at least twice the lower and minimum at least four. There are at most h good sources, of combined weight at most Wh. For every other source,
\[
                        w_j<p_j/T< 2e_j/(\eta T).
\]
Thus
\[
  M_I \le Wh+\frac{2C_4 B}{\eta T}(h+|Q|+k_I+u_I(Q)).
\]
As k_I<=M_I, T>=C_0 B allows absorption. Also B h/T is absorbed by Wh. This proves (4), including an empty subfamily. Put Q empty, I entire bank, and substitute in (3) to obtain (1). For (2), note W=256T; choose T=floor(c_0 t/(r+h log(2t))) with sufficiently small absolute c_0. Under the given lower threshold it is >=C_0 B, at most t and at least a positive constant times t/(r+h log(2t)); the first term on the right in (1) is at most t/2. Rearranging gives (2).

## 4. Actual simultaneous weighted approaches

Let the target cycles be the short members wholly off H in the original touched components of G-H, each with one unit of capacity. Take each surviving open interior as a source group; a source loop has its H site deleted here. Use vertex capacity one, and take a target hit as terminal (no outgoing physical advance). Let E=C_3 Wh and alpha=C_3 B R/T. Increase C_3 to cover all preceding constants.

First allow every source site without group caps, and prohibit incoming physical arcs at *all* source sites. A minimum cut of value f deletes at most f single sites or target groups. Deleting the whole selected cycles costs at most R f sites; take these sites as Q. A component of G-(H union Q) that contains a surviving source and a short cycle wholly inside would allow an access by trimming at its first target and last source. This contradicts the cut, so u_I(Q)=0 for the whole bank. Equation (4) gives M<=E+alpha f. There are at least (M-E)/alpha direct disjoint accesses, with no internal hit on any source. The count is vacuous when the lower bound is negative.

For weighted quotas allow physical paths to traverse other source interiors, and impose request
\[
                   d_j=\left\lfloor \frac{w_j}{2\alpha}\right\rfloor
\]
on its own source group. For T>=4C_3BR, alpha<=1/4 and d_j>=w_j/(4alpha). In a minimum cut let I be the groups not cut at their source request arcs, and let f be the remaining site and target group capacity. As above Q costs at most Rf, and u_I(Q)=0 for that subfamily: any surviving source in one of its groups reaching a wholly uncut target would violate the minimum cut. This time no last-source trim at another group is needed. We use (4) on **that** subfamily, not a bound that charges every omitted group's loop split. It gives M_I<=E+alpha f.

Writing D=sum d_j, the capacity of the original cut is at least
\[
 \sum_{j\notin I}d_j + f
 \ \ge\ D-\sum_{j\in I}d_j+(M_I-E)/\alpha
 \ \ge\ D-E/\alpha .
\]
An integral flow therefore loses at most E/alpha requests in all. A group receiving fewer than half its request accounts for at least w_j/(8alpha) of that loss. Hence all but a collection of groups of combined weight <=8E receive at least w_j/(8alpha) accesses to different actual short members, simultaneously. Trim at the first target and, if desired, the last site of the same source. This quota flow is distinct from the ungrouped no-other-source-hit flow; no claim of both properties for the same flow is made.

In particular with t much larger than T(r+h log(2T)), the adaptive construction forces M=Omega(t), and when Wh=o(t) nearly all the served weight has the quotas. The price P_j>T w_j was only a lower bound; no cycle is counted merely because it meets an artificial folded apex.

## 5. Stronger fixed windows when the branch stars are faithful

Now additionally suppose that every branch interior has its **entire** actual star in G represented in that branch and its true boundary, and G is 2-edge-connected (no bridges). The bare paths need not be induced. Fold fixed disjoint 128-site windows, reserving one site per run as before. In a successful window the fan theorem gives at least 3*128/40 distinct two-lead failures. Each selected nonunit arm has a unique edge at its base and a unique edge to one label, with all internal stars represented. Hence its open interior is a real two-edge-cut shore of G. This is impossible in a 3-edge-connected host. Even with two-edge cuts, each of the selected arms consumes a *different* actual incidence from H to a true two-edge-cut shore, counted once.

Let a_H be the number of edges incident with H leading out of H that belong to some two-edge cut. Successful windows therefore cost O(a_H) sites. Every failed window yields one distinct-label power opening with private interior, as above. Those of length <=T cost O(h log(2T)) windows by the fixed-power bound. Keep the others with weight one; no loops are needed. Use §3 with weight cap one (so replace Wh by h) to obtain the sharper bound
\[
          \boxed{\displaystyle
       t\le C\{r+a_H+h\log(2T)+B u/T\}.}                       \tag{5}
\]
Here u is for the actual bank of long failed-window openings; no new optimum. In the 3-connected cubic branch a_H=0; the same statement works at arbitrary degree under 3-edge-connectivity and faithfully represented arm stars. The fixed-window form also gives unit-weight quotas with exception O(h), rather than O(Th).

For the genuine one-defect block ring, the 2-edge-cut cost can be sharpened according to actual cut classes. In a connected bridgeless graph associate to each edge the set of simple cycles containing it. Two distinct edges are a cut pair exactly when these sets are equal: any cycle crossing one cut edge also crosses the other, while if deletion of both leaves the graph connected, a path between the ends avoiding both closes one edge alone. In a class with at least two edges, at most two of its edges are incident to any given vertex, since some simple cycle contains **all** class edges. In particular, the class of the two edges at the genuine bivalent q costs at most 2h label incidences, even if the ring has many blocks or the label degrees are arbitrarily large. Any fixed number of such classes can be absorbed in the h term of (5). Equivalently the needed a_H in (5) need count only actual two-edge-cut incidences outside the q class (or outside a fixed finite chosen set of classes). We do **not** assert that all cut pairs in the genuine minimum belong to q's class. If there are many other genuine classes, this is a precise remaining alternative; it cannot be dismissed by the block-ring reassembly alone.

## 6. What this does and does not close

The general bound (1) turns fully armed consecutive path mass into a single-bank short-cycle bill even when separate folds fail and true labels repeat. A path system with d unserved or forbidden positions can be split there, provided the remaining branches avoid those positions and still have their prescribed stars. Its served mass t is then distributed over at most r_original+d runs. Hence d=o(t) and r_original+h=o(t) suffice for the same growing full-density contradiction. This does not turn a two-foot omitted side into a one-base branch by silently deleting its other foot; that missing-star and privacy issue remains for the nested-side service extraction. Weighted source quotas account for the actual long opening in a small failed window, rather than comparing only the number of windows. The fixed-window variant localizes the failure of this approach in the faithful block-ring geometry to genuinely different two-edge-cut classes at the labels. An order ceiling still needs an extraction of a sufficiently large fully armed bank from every possible obstruction, or a new argument that the mandated short members cannot coexist with the original optimum. The theorem is conditional on the named physical layout and Mabel's written fan and pricing results; it does not claim an evaluated unrestricted finite search or Lean closure.

The controls check adaptive segmentation, true-label opening of failed folds on small synthetic geometries, and the exact weighted cut arithmetic. Numerical synthetic geometries are not claimed to have full degree stars or satisfy minimality; the order comparisons are the written argument.
