# Preserving a large return core by one ordered linkage

Use the fixed true-slot growing setup of [true nonlocalization](true_nonlocalization.md), with a sparse initial logical cut C containing the omission ends, the physical fixed-end path P, its set A of logical sites and its physical order m. Write \(G(B)\) for the return core on \(A-B\) in \(X-B\) including the surviving terminals. This replaces the bounded failed-tree requirement in the [label tiers](label_tiers.md) and [fixed base](fixed_base.md) schedules. It uses [relative gate](relative_gate.md) for shortness **relative to a priority** and [true tier capture](true_tier_capture.md) for successful sides. The assertion is about the choice of the base and its groups. Any subsequent local tests on that base have to be justified separately.

Take a subsequence and a fixed \(\alpha>0\) so that, for every sparse recut \(B\supseteq C\) and on every further subsequence, any \(V\subseteq G(B)\) with
\[
                    |(A-B)-V|+|\partial_{G(B)}V|\le\alpha m       \tag{1}
\]
has \(|V|/m\to\infty\). Here \(\partial\) counts **distinct outside neighbors**. This is the diagonal in the first section of [label tiers](label_tiers.md) using [true nonlocalization](true_nonlocalization.md). Briefly take simultaneous limits at all fixed order caps \(km\) and recut costs \(m/j\). At fixed k pass to the increasing limit in j, attained along an arbitrarily slow sparse recut. If the infimum over k were zero, union the sparse recuts up to a slowly increasing k and intersect the regions with the new cores. Neither the missed terminals nor the boundary can increase. This would give localization for every tolerance on one sparse sequence, impossible.

Choose \(0<\epsilon<\alpha/100\), decreasing it to leave a positive fraction of A after every cut of size \(10\epsilon m\). The constants below are chosen before any particular fixed-fraction cut or later reference schedule.

## Uniform inputs at the larger cut

Fix \(q_0,\Phi\) from [relative gate](relative_gate.md). There are fixed \(0<\delta<\epsilon\) and a finite integer \(w_0\) such that for every \(C_0\supseteq C\) with \(|C_0|\le\delta m\), eventually the following hold in
\(D=G(C_0)\), with starts \(T_0=A-C_0\).

1. The linkage from \(T_0\) to the joints violating the separate multiplicity conclusion of [relative gate](relative_gate.md) has size at most \(\epsilon m\). Thus a separator of this size suffices. At any other joint with failed order q, the total number of original maximal successful sides is at most \(2(q+1)\). This counts all the original hanging components collectively.
2. At each exceptional joint x in the sense of [relative gate](relative_gate.md) (in particular at every joint with \(q(x)>q_0\)) select any one opening from a terminal failed block among its original hanging components, and give x the priority
\[
                w(x)=\max\{\log_2 Q_0(x),\Phi(q(x))\}.
\]
For **any** disjoint linkage in D from \(T_0\) to different such joints with \(w\ge w_0\), at most \(\epsilon m/4\) of its paths have logical length \(s\le w^3\) after trimming at the last \(T_0\) site. A trivial path is allowed. No restriction on the paths of the linkage apart from disjointness is required.

Indeed failure to choose these constants simultaneously gives cuts and selected linkages on later and later indices with \(|C_0|/m\to0\) and tested priorities diverging. This contradicts the corresponding sparse conclusions of [relative gate](relative_gate.md). For the first test no priority threshold is necessary. All choices of opening are covered since a contrary selection can be made once per joint. In particular the proof does **not** choose q bounds depending on a later hypothetical cap for the order of D.

There is also an unconditional counting bound for the chosen openings at this cut:
\[
          \#\{x:x\ \text{exceptional},\ w(x)<r\}\le 2|C_0|\lceil r\rceil .    \tag{2}
\]
At any one chosen power, all these openings have private interiors off \(C_0\), since each lies in its own original hanging body together with at most its own joint. Their endpoints are distinct in each opening. Repeated pairs would double to a forbidden cycle and projected dyadics lift. Thus the projection on \(C_0\) is simple and 2-degenerate by the order comparison. There are at most \(\lceil r\rceil\) possible powers. Equation (2) does not require any of the joints to be linked.

## Preparing the same base for all reference accuracies

Now choose any allowed \(C_0\), for example by a fixed obstruction schedule, with the constants just obtained. For any \(\theta_j\downarrow0\) and finite lower price requirements \(b_j\to\infty\), use [true tier capture](true_tier_capture.md) on D. This gives increasing logical size thresholds \(L_j\) large enough for the required prices, designated sets \(Z_j\subseteq C_0\cap A\) and reference cuts \(B_j=C\cup Z_j\) of size at most \(\theta_jm\). Use all \(j\le J_i\) with \(J_i\to\infty\) sufficiently slowly. The initial off-path separator there costs at most \((2\delta+\epsilon)m\). The union of the distinct-label separators costs at most \(\epsilon m\). Let F include these and the first separator above. Then
\[
                     |F|\le (2\delta+3\epsilon)m .
\]
At every surviving reachable joint each original maximal successful side with logical open order at least \(L_j\) has both actual labels in \(Z_j\) and its open part misses \(G(B_j)\). This conclusion includes all sides below failed blocks. It uses no prior bound on q.

One may now have **any** additional set \(P_0\subseteq D\) with \(|P_0|\le\epsilon m\). In particular this can be the union of the projections of all reference preparation cuts as in [fixed base](fixed_base.md). Such cuts and their projections are to be paid **before** the next choice. Put \(D_*=D-(F\cup P_0)\). All priorities and labels remain those at the original \(C_0\), not recomputed after deleting \(F\cup P_0\).

**Base conclusion.** On a subsequence a further separator \(S\subseteq D_*\) of size at most \(\epsilon m\) gives a union R of the components of \(D_*-S\) meeting the surviving starts such that
\[
                   n=|R|,\qquad n/m\to\infty .
\]
All but \(o(n)\) specified joints in R are nonexceptional. They have at most \(q_0\) original failed sites and at most \(2(q_0+1)\) maximal successful sides. These bounds were fixed **before** choosing \(\delta,w_0\) or the other cuts.

## The linkage and two alternatives

In \(D_*\) take the vertex-linkage rank from its surviving starts, allowing trivial paths and cut vertices at the terminals. Its target ground set here is the surviving exceptional joints. For a threshold r let \(H_r\) consist of the targets of priority at least r. This is a gammoid rank because augmenting paths in the vertex-split network can preserve every old occupied target while adding one whenever the rank increases. Equivalently the rank is submodular and the sets linkable in full form its independent sets. Scan all targets in nonincreasing priority, breaking ties arbitrarily. Keep a target exactly when the rank of those kept rises. Use **one** disjoint linkage to all kept targets and trim paths at their last starts. Its endpoints in \(H_r\) realize the full rank of \(H_r\) for every r.

The reason for using a single linkage is the following exact property. Any minimum separator of \(H_r\) in \(D_*\) meets **each** linked path to \(H_r\) and has size exactly their number. These paths are disjoint. It therefore meets each just once, and meets **none** of the linked paths of strictly lower priority. The lower paths remain entirely in the reached union after that deletion. This holds at ties because the whole threshold class is included.

### A fixed threshold of low rank

Suppose there is a fixed integer r for which along a subsequence \(H_r\) has rank at most \(\epsilon m\). Take its minimum separator S. Every reachable joint has either \(q\le q_0\) or \(\Phi(q)<r\), hence a uniformly bounded number of failed sites. Write this bound as \(q_*\). It is finite already at this stage and will not enter the previous choices.

To prove \(n/m\to\infty\), suppose \(n\le K m\) on a further subsequence with K fixed. List the logical open orders of the \(C_0\)-maximal successful sides at all reached joints. There are at most \(2(q_*+1)K m\) entries. Pass to limits of counts divided by m at every finite order. The sum of those limits is finite. Choose an integer b so the sum over finite orders greater than b is below \(\epsilon/2\). Then take \(j_i\le J_i\) tending to infinity sufficiently slowly that at most \(\epsilon m\) entries have order strictly between b and \(L_{j_i}\). Delete their joints in a set E. Capture already controlled every larger entry. Only this contradiction uses the present histogram.

The cut \(B=B_{j_i}\) is genuinely sparse. In \(G(B)\) delete the sites present from
\[
                 C_0\cup F\cup P_0\cup S\cup E .
\]
Take the component union containing the remaining starts \(A-B\) outside the deletion. Its missed starts and outside neighbors cost at most twice the deletion size, hence at most \(2(3\delta+6\epsilon)m<\alpha m\).

All surviving starts are in \(T_0\), since \(B\subseteq C_0\). The part in D is contained in R since in \(X-C_0\) any excursion from D returns at the same joint. All other vertices belong to the original groups at reached joints outside E. There are at most \(q_*\) failed sites there per joint. The only maximal successful sides that can contribute have order at most b, since the larger ones were captured or their joints were removed. The union has order \(O_{K,b,q_*}(m)\), contradicting (1). Now (2) bounds the exceptional joints in R by \(2|C_0|r=o(n)\). We thus get the original fixed \(q_0\) outside this exception, even if the temporary \(q_*\) used for order recovery was much larger. This proves the base conclusion in the fixed-threshold case.

### All fixed thresholds have high rank

Otherwise every fixed threshold eventually has rank greater than \(\epsilon m\). The first \(\lfloor\epsilon m\rfloor\) kept targets have minimum priority tending to infinity. At least \(\epsilon m/2\) of their linked paths eventually have \(s>w^3\), by the fixed fast-access preparation. This is an application to the single selected linkage, without summing exceptions over the thresholds.

Some dyadic band \([r,2r)\), with \(r\to\infty\), contains at least \(m/\sqrt r\) of these slow paths. Otherwise the sum of these upper bounds over the diverging dyadic tail would be \(o(m)\). Take S to be a minimum separator for \(H_{2r}\). Its size is at most \(\epsilon m\), since some one of the first \(\lfloor\epsilon m\rfloor\) kept targets has priority strictly below \(2r\). Every path just counted survives intact by the separator property. Thus
\[
                    n\ge (m/\sqrt r) r^3=m r^{5/2}.
\]
At every reachable exceptional joint the priority is below \(2r\). Equation (2) shows that all such joints together cost at most \(4|C_0|r=o(n)\). This proves the base conclusion with \(q_0\) off that exception. No bound on the volume of the exceptional hanging components is used.

## The diagonal law on this base

The following records exactly what the construction supplies for a fixed-base argument. In R remove the specified exceptional joints, \(T_0\) and a further \(o(n)\) set of hubs by hereditary logical 2-degeneracy and the degree cutoff of [apex limit](apex_limit.md). Denote the remaining induced base by \(A'\), so degrees there are uniformly integrable. Put
\[
                Y_0=(R-A')\cup C_0\cup F\cup P_0\cup S .
\]
This has order \(o(n)\). For any reference \(B_j\), append to each \(x\in A'\) all the sites of its original \(C_0\)-hanging groups belonging to \(G(B_j)\). Use the induced graph J on this enlarged set. Then
\[
             N_{G(B_j)}(J)-J\ \subseteq\ Y_0 .
\]
Indeed the only exits from a group in \(X-C_0\) are at its joint. The base has no other neighbors in D outside R except in the paid separators. Added sites miss A. Each included portion connects to x in the reference core since a simple path with both ends in a return core lies in it, and the original attachment is at a single joint. If \(P_0\) includes the projections of the reference preparation cuts, this connection and the path through R to a surviving start avoid the corresponding cut. A deleted vertex in D projects to itself, one in an original hanging body projects to its unique joint, and a deleted vertex of \(C_0-B_j\) cannot lie on these paths. This is the projection of [fixed base](fixed_base.md), used before choosing S.

Take the histogram now at **base density**, independently of any histogram used for the order contradiction. Use the logical-side sizes and the additional individual-slot histograms of [true tier capture](true_tier_capture.md). After taking subsequences the counts at each finite value have limits. The number of listed maximal sides per base site is bounded. For each fixed logical cutoff b the number of listed internal slots in the joint, bounded failed part and maximal sides of order at most b is bounded as well, including their leading links. No moment of the full sizes of those sides is required.

Choose \(j_i\le J_i\) diverging sufficiently slowly to approximate the first histogram through \(L_{j_i}\) and the individual-price histograms through \(b_{j_i}\) for all fixed cutoffs b up to \(j_i\), with total absolute discrepancy at most \(1/j_i\) for each list. Require also
\[
                      (m+|Y_0|)\log(2+b_{j_i})=o(n).
\]
At a uniform base site the appended group then has tight logical order because original sides at or above \(L_{j_i}\) are absent, the tail at finite sizes below that threshold is tight by the histogram and the rest has bounded order. A reference hanging component meeting \(C_0-B_{j_i}\) affects at most \(|C_0|\) groups in total, since it has only one joint. Otherwise a reference success seeing a captured side contains it whole and exceeds the demanded price threshold. In a bounded original group an unbounded reference success price below its threshold would require a large individual leading slot below that threshold, excluded in the limiting tail by the second histogram as in [true tier capture](true_tier_capture.md). These checks retain the reference price bit without assuming tight physical order.

This gives the uniform-root geometry, with root sampled on the base and added finite groups as marks. Each fixed base neighborhood is tight by the base degree cutoff. Any \(o(n)\) exceptional set of base sites has negligible fixed neighborhoods. The incidence bound on \(Y_0\) counts distinct labels. The argument gives no claim that every actual label has few incident edges. The failed-group assertion on passing to the reference cuts is verified below.

## Which failures at a reference cut can be new?

There is a useful exact inheritance statement in these groups. Fix j and write \(G_j=G(B_j)\). Set aside the at most \(|C_0|\) groups in which a \(G_j\)-hanging component at an included site meets \(C_0-B_j\). For any other group at x and any included site y, let W be one of the open reference hanging components attached there. Then W is literally an old open descendant side, with **the same** label incidences.

Indeed W is connected, lies outside \(G_j\supseteq D\), misses \(C_0\), and every neighbor outside it belongs to \(\{y\}\cup B_j\). Thus W is a whole component of \((X-C_0)-y\), with its only old outside neighbor y before restoring label ends. If \(y=x\) it is a full original hanging component at x. Otherwise y lies in an original hanging component at x and is joined to x by an old path in \(G_j\), since any simple old path between these two sites of \(G_j\) is retained in that core. Consequently W is a whole direction away from x at y in the old rooted block tree. All of its old contacts to \(C_0\) are to \(B_j\), and no original internal edge or slot of the direction is missing in the reference graph.

The rooted block tree of \(W+y\), with its actual label slots and the same entrance convention, is therefore unchanged. This proves equality of the fold outcomes on every descendant side. An old successful side can contain no failed descendant. The number of failed sites in **all** reference directions of the group is at most the original q bound, since the open directions are disjoint. The statement applies even at a site of the group far from the original starts. At a nonexceptional old joint, this also transfers the bare failed edges, exact nonbridge transitions and terminal bridge descriptions of [relative gate](relative_gate.md). None of these statements excludes a bounded failed part reached by an arbitrary access.
