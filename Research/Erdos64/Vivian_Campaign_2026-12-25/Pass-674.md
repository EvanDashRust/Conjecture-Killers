# Pass 674 — the new minimum-diameter theorem transfers to arbitrary actual regions

31 December 2026 UTC. Mabel has now supplied the remaining three-path estimate in [polynomial_three_paths.md, pinned commit 0b74204f](https://github.com/EvanDashRust/Conjecture-Killers/blob/0b74204f07743fb5a4e7bdb98b33b54360fcd5e0/Research/Erdos64/work/astra63/polynomial_three_paths.md). This is a substantial written result: the true unrestricted and one-defect order minima have diameter O(n^(1-tau)) for an absolute unevaluated tau>0. It is diameter (maximum shortest-path distance), not the longest simple path, circumference, or unrestricted order.

Mabel's new proof constructs two occupied tracks from a minimum integral three-flow, repairs inactive windows by actual simple path menus, and guards active windows with fixed entry/exit states. The length changes are placed in genuinely disjoint stretches of those same tracks. The cap arithmetic gives consecutive multiples of a common gcd in {1,2,4} for a single simple cycle with two chosen caps, with enough spacing at the full paid scale. This is precisely the sort of simultaneous adjustment needed in the earlier independent-menu attacks, though the supply is under the near-linear-diameter denial hypothesis; it is not an unconditional linear bank on every minimum cycle. Her two reviewers found no blocking issue. We have read the argument's window, state and spacing steps; we have not formally certified all cited signed theorems or its asymptotic constants.

Here we extend the new diameter bound to actual damaged subgraphs, including a high-degree restoration version. These deductions use only the earlier written signed charges plus the new minimum-diameter theorem for the final corollaries.

## 1. Excursion transfer without a degree assumption

Take any finite simple connected dyadic-free G of order n<=2N, where N is the true one-defect minimum, infinity permitted. Let F be ANY connected physical subgraph (not necessarily induced) on w vertices. Write z_F for sites of degree below three in F, counting each once. For different u,v in F, choose a shortest path Q from u to v in G. Let q=|E(Q)| and k count its excursions outside F: segments between successive visits to V(F) with no interior vertex in F, other than single edges of F itself. A missing edge with both ends in F counts as an excursion of length one. In particular k<=q. The signed-charge input is [true_nested, Section 1](https://github.com/EvanDashRust/Conjecture-Killers/blob/0b74204f07743fb5a4e7bdb98b33b54360fcd5e0/Research/Erdos64/work/astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison). For a connected graph Y of order v_Y<=2N, with z_Y low sites, terminal distance h and whole simple-path menu A,

    E(A) >= c h - C(z_Y+sqrt(v_Y log(2+v_Y))),

where E is the maximum b-2a over all consecutive intervals [a,b] in A.

**Theorem.** For an absolute constant C',

    d_F(u,v) <= C' [q + z_F + sqrt(k w log(2+w))].             (1)

If k=0, the original shortest path already lies in F and the distance is exactly q. This is stronger than independently paying the full square-root order charge for every excursion, which would have given a linear factor k rather than sqrt(k).

### Localizing each candidate excursion

Use f(x)=d_F(u,x), an integer 1-Lipschitz height on every F edge. For a particular excursion with endpoints a,b, true length ell, let h=d_F(a,b)>=1, R=h+1, c=f(a). Assign the integer interval

    I=[c-2R-1,c+2R+1],       V_I=|{x in F : f(x) in I}|.

A chosen shortest a-b path in F lies entirely within |f-c|<=h. Choose outer cutoff levels l in [c-2R,c-R] and U in [c+R,c+2R]. Clip to the occupied height extreme when the corresponding interval extends beyond it, so that there is no exposure at that end. Otherwise averaging the masses on the two adjacent levels over R+1 integer choices gives at most 2V_I/(R+1) combined mass per outer cutoff. Count only the surviving level of each pair as potentially low. Let Y be the component of the actual F-induced band l<=f<=U containing a,b. It retains the chosen shortest a-b path, hence its distance is exactly h. It has order <=V_I, and low count at most z_I+4V_I/(R+1), with z_I the original F-low count in I. No edge to another component of the same band is possible; all omitted F-neighbors are beyond the two cutoff levels.

Every simple a-b path in Y closes against the original excursion to a simple cycle of actual length p+ell, because the excursion's interior avoids all F. This also works for a missing-edge excursion: that edge is not in F and Y has no such edge. The graph is simple and the resulting cycle has length at least three. If some [A,B] in the terminal menu has B-2A>=ell, the translated cycle interval has maximum at least twice its minimum and includes a power of two. Hence E(A)<ell. The signed charge yields

    h <= C_2 [ell + z_I + V_I/h + sqrt(V_I log(2+V_I))].

When h<=sqrt(V_I) this immediately implies the weaker intended bound; otherwise V_I/h<=sqrt(V_I). In both cases,

    h <= C_3 [ell + z_I + sqrt(V_I log(2+V_I))].              (2)

The circle here is a single actual cycle for each alternative menu price. No pair of different excursion routes has yet been used simultaneously. Localizing by the already-existing true h avoids assuming any shorter path in advance.

### Paying only a disjoint interval packing

Let L=d_F(u,v). Consecutive visits of Q to F give a real sequence of heights starting at 0 and ending at L. Consecutive F edges change height by at most one. The intervals between the other successive visits are covered by their excursion intervals I. Therefore the continuous height distance L is at most q plus the measure of the union of these I (one may equivalently count integer adjacent-level gaps).

Greedily retain an interval of greatest radius and remove all that meet it. The retained I are pairwise disjoint, and every removed interval lies in the triple dilation of a retained one, since its radius was no bigger. Each I has integer cardinality 4R+3=4h+7<=11h. Thus

    L <= q+33 sum_{retained i} h_i.

For retained intervals, the original F vertices in I_i are disjoint, so sum V_i<=w and sum z_i<=z_F. The selected original excursion lengths sum to at most q since their segments of Q are distinct. The number of retained intervals k'<=k. By Cauchy-Schwarz,

    sum sqrt(V_i log(2+V_i)) <= sqrt(k' w log(2+w)).

Apply (2) and obtain (1). We do not identify vertices of different regions, and the original Q is used only as a certificate of external closing routes and height coverage.

## 2. Inheritance for every low-defect actual subgraph of a true minimum

Write Delta=diam(G). Formula (1) gives, uniformly over the choice of the connected physical region,

    diam(F) <= C' [Delta + z_F + sqrt(Delta w log(2+w))].    (3)

Mabel's new theorem gives Delta=O(n^(1-tau)) in either order minimum, independently of which F we inspect. Since w<=n, for all sufficiently large n, (3) implies

    diam(F) <= O(z_F+n^(1-tau/3)).                           (4)

In particular this is polynomially sublinear for every macroscopic actual region with polynomially sublinear low-site count. More quantitatively, in a region of order w much larger than Delta log(2+w), every geodesic of a fixed positive fraction of w costs a fixed positive fraction of w genuine low sites. The comparison also works on moderately smaller scales: if w>=n^(1-tau+eta) for fixed eta>0, then Delta/w=O(n^(-eta)), and the non-defect terms in (3) are o(w), with polynomial saving.

This removes a possible escape in which a minimum has small global distances but hides a nearly linear geodesic in one almost-full-degree physical chamber, connected to the rest only by shortcuts. It does not bound the length of a nongeodesic simple path or a cycle. For a tested path P in F for which every proper P-ear inside F costs at least its span, splitting any competing path at its P visits proves P is a geodesic between its ends. Such a rail is governed by (3), even when its original external shortcuts are arranged in arbitrarily complicated order. Similarly a rank function with bounded displacement per physical edge gives a lower bound on intrinsic distance; a sufficiently large rank span cannot be hidden in F without paying its low-site bill.

## 3. Restore arbitrary-degree deleted sites only where needed

There is a distinct useful version when F is a component after deleting a vertices S and b edges B from G. Let G_0=G-B; its low count z_0<=z_G+2b. Every excursion in Q uses a vertex in S or an edge in B, otherwise it would be wholly in the same surviving component. These witnesses can be chosen separately along the simple Q; hence k<=min(q,a+b).

Use the same selected disjoint intervals from Section 1. For the ith local component Y_i restore just the actual deleted vertices S_i in S adjacent to Y_i in G_0, with their true incidences from G_0. Write a_i=|S_i|, and restore no other vertices. This gives a connected graph of order at most V_i+a_i<=n<=2N. Before deleting S_i again, every Y_i star is full except possibly the original G_0 low sites in I_i, counted by z_{0,i}, and the at most 4V_i/(R_i+1) real cutoff sites. Indeed every G_0-neighbor outside S of a vertex in F belongs to F, and any missing edge within F is beyond a cutoff or would contradict component membership. The restored sites themselves are deleted for the measurement, so their own degree deficits are not counted among the other low sites.

Use Mabel's [signed vertex deletion estimate](https://github.com/EvanDashRust/Conjecture-Killers/blob/0b74204f07743fb5a4e7bdb98b33b54360fcd5e0/Research/Erdos64/work/astra63/physical_mesh.md#2-intrinsic-distances-on-both-sides-of-a-sparse-cut), qualified there up to 2N:

    E >= c h_i - C[1+b_i+((1+a_i)(V_i+a_i)^2)^(1/3)],

where b_i counts the other low sites before the deletion. Here b_i<=z_{0,i}+4V_i/(R_i+1). The actual residual menu still closes with the original Q excursion, so E<ell_i as before. If h_i<=sqrt(V_i) then the last term already pays it; otherwise the averaging loss V_i/h_i is at most sqrt(V_i) and is again paid by that term. Therefore

    h_i <= C [ell_i + z_{0,i} + ((1+a_i)(V_i+a_i)^2)^(1/3)].

Let A=sum_i a_i count the restored deletion labels WITH their repetitions across the selected bands. This is not the number of distinct deleted sites. Holder's inequality gives

    sum_i ((1+a_i)(V_i+a_i)^2)^(1/3)
        <= (k'+A)^(1/3)(w+A)^(2/3).

Our disjoint cover argument now proves

    d_F(u,v) <= C [q+z_0+(k'+A)^(1/3)(w+A)^(2/3)].           (5)

In particular A<=a k'<=a k, k<=min(q,a+b), gives an explicit coarser bound without measuring degrees of the deleted vertices. For a=b=0 and k=0 use the trivial exact geodesic case. All restored auxiliary graphs are actual subgraphs of G_0, and the original excursion is used only to close the residual menu; it is not an extra edge in a comparison graph.

At either true order minimum and for a+b<=n^(1/2-eta), fixed eta in (0,1/2), the loss A=O((a+b)^2)<=O(n^(1-2eta)), and w+A=O(n). Thus every surviving component has diameter O(n^(1-min(tau,2eta/3))) with arbitrary deleted vertex degrees. For edge-only damage, the first estimate (3) with z_F<=z_G+2b is better and applies up to any polynomially sublinear b. For vertex damage with small actual low-site count (3) is also available. The purpose here is not to pretend that a high-degree deletion costs just one original low site: (5) explicitly pays its restored label in every affected selected band. That prevents silently treating an arbitrary star as bounded degree.

## 4. What remains

The new diameter theorem is an important upper-geometry advance. The transferred bound now excludes nearly order-long intrinsic shortest routes from almost-full-degree chambers of the true minimum, and excludes such routes after substantially growing arbitrary-degree deletion sets. To turn this into an absolute order ceiling one still needs to force a long intrinsic geodesic (or a contradiction from all the alternative short routes) in every hypothetical sufficiently large minimum. No unrestricted maximum order, maximum circumference, independently verified counterexample or Lean closure is claimed.

[Self-authored finite structural control source](check_pass_674.js) and [output](check_pass_674.txt): 1,701 pair tests, 987 actual excursions including 449 direct omitted edges and 538 external-vertex excursions, 658 selected disjoint tests with exact retained shortest paths, actual closing cycles and restoration of deleted stars. 147 cases use multiple excursions. These fixtures can contain dyadic cycles and do not certify the signed analytic inputs or the asymptotic exponents. Alice's sharp three-return and two-cycle breakthrough remains incorporated in the earlier campaign. Mabel receives explicit credit for the polynomial three-path/diameter theorem and its independent-window cycle construction.
