# Pass 860 — Leviathan: genuine contact-class separation inside a saturated short-span owner

**New high-arity branch exclusion.** The real missing gain bands of Pass 859 imply a common absent band in *all proper pair menus* of a short-span owner. Its low maximum labels form exact equivalence classes. A bounded number of these classes cannot support moderate same-pair ratios between the classes, even if each class contains arbitrarily many actual contacts. This combines the actual independent gain selection with Mabel's prescribed-cut signed test. It excludes the mechanism of hiding a giant detour in a fixed number of internally cheap contact clusters. An unbounded hierarchy of such classes or a genuinely high ratio on a pair across classes remains open.

## 1. Protect all contacts, not just the starting label

Maintain Pass 859's actual shortest receiver route Q of length d, original full bank interval [l,u], E_B=u−2l≥0, W=u−l and its actual chosen independent-ear gain S. Let K_*=⌊c₀d/ln(2d)⌋ and c>0 be Mabel's guarded pure-exposure constants in [Pass 859 §§1–2](Pass-859.md#1-mabels-new-cutoff-pure-site-strengthening-and-dependency-audit). The pure frontier has at least cd/2 sites with the joint exceptional incidence properties there, for any fixed preceding cutoffs.

Fix R≥2, J≥2, and choose fixed θ<min(c/128,γ/100,1/8), where γ>0 is Mabel's connected signed coefficient. This time take
$$K=\lfloor\min(K_*/2,(W+1)/(4R))\rfloor,\qquad L=\lfloor\theta K\rfloor.$$
Assume d,W→∞. Then K→∞. Run the **same actual** independent-ear saturation of Pass 859 §3 (choices of span≤L, gains between K and W+1+S, starts spaced farther than 2L). Let B=T−d−u−1<d−E_B be the dyadic reserve cap. At most B/K ears were chosen.

Now discard all Q sites within **3L** of any chosen start, rather than 2L. The discarded number is at most (6L+1)B/K< (6θ+o(1))d, so linearly many pure sites remain with fixed positive density. If a remaining pure site x meets an owner Z whose whole contact span is ≤L, then **every contact y of Z** lies more than 2L from every chosen start. Consequently the saturation exclusion applies to every actual starting label of this owner, not merely x:
$$\forall y,z\in L_Z,\ y\ne z:\qquad
\text{no actual gain }p-|y-z|\in[K,W+1+S].$$
Here |y−z| denotes Q-coordinate separation. The actual open graph Z and all its incidences are kept separate from the bank and other owners; no contraction of labels is used.

Define absolute lower and upper cluster thresholds
$$a=K+L-1,\qquad b=W+S+2.$$
Every proper pair price in Z lies in [2,a] or [b,∞). Indeed a price in [K+L,W+1+S] has gain in the excluded interval for any label separation ≤L. Since κ_Z>K_* and a<K_*, some proper price is high. This is a single **common** price hole for the entire owner's proper menu system. All-pair maximum P_Z≥b; each label has some high price, by the maximizing cut or the proper maximum triangle of Pass 857. The new thresholds satisfy 2a−2<b and R a<b. Neither threshold depends on an assumed degree cap or physical owner order.

## 2. The low-maximum classes and their genuine internal metric

On the actual contact labels put y∼z if y=z or their maximum proper price p_yz≤a. This is an equivalence relation: when y,z,w are distinct, the exact maximum triangle p_yw≤p_yz+p_zw−2≤2a−2<b, and the common hole implies p_yw≤a. Both symmetry and the repeated-label cases are immediate. There are at least two classes because P_Z≥b.

Every pair of distinct labels in the same class has **all** proper prices ≤a. Every cross-class pair has maximum ≥b. A high price on a cross pair may coexist with a low minimum on that pair; this is precisely the mixed-price alternative we must test. In particular if every such pair is individually ratio-moderate p_yz≤R d_yz, then d_yz≥b/R>a, and by the common hole every cross pair has **all** proper prices at least b.

There is actual representative stability as well. For actual y,y' in one class and z,z' in a different class,
$$|p_{yz}-p_{y'z'}|\le2a,\qquad |d_{yz}-d_{y'z'}|\le2a.$$
Use the proper-maximum triangle of Pass 857, and [the minimum-with-one-maximum comparison](Pass-856.md#1-the-ordinary-path-triangle-with-one-maximum), twice, in both directions. Omit a step when the corresponding labels agree. Thus a low-maximum class acts as a genuinely bounded-price collection, not merely a cluster of near coordinates on Q. A class may contain unboundedly many labels, and these comparisons do not assert vertex-disjoint simultaneous linking paths.

## 3. The prescribed cut forbids any comparable-scale separation

Use Mabel's guarded [radial_cut_power §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/ddc24dcfaa6f20d138a17367a126c1d50d98b70b/Research/Erdos64/work/mabel_ii/expansion/radial_cut_power.md#1-result) at α=1/2. For any nontrivial partition of the actual labels of our Z, let D_cut and P_cut denote its genuine cross extrema. For each fixed C, a cut with D_cut≥b and P_cut≤C D_cut is impossible for sufficiently large d. The owner test has strict order below N, connected open part, all actual star incidences, at most one ordinary low site; its number of labels k_Z≤L+1≤b≤D_cut. Take η=γ/(4C). Some fixed true pair across the cut then has an actual interval with excess at least
$$\gamma D_{cut}-\eta P_{cut}-C_{1/2,\eta}(2+\sqrt{k_Z})\ge \gamma D_{cut}/2$$
eventually. The error is o(D_cut) uniformly within these guards. Close each path by the **same actual Q subsegment** between those two labels, length ≤L. Since L≤θK≤γ D_cut/100, the closed interval has nonnegative signed excess and contains a forbidden power of two. A proper path's open interior lies wholly in Z and that subsegment lies outside Z, so every closed cycle is simple. This conclusion uses only the indicated guarded signed inputs and not a comparison of any artificially folded graph.

In particular suppose the proper maximum P_Z≤C b. Draw a graph on actual labels with an edge when the proper **minimum** is ≤a. It must be connected, because a partition into different connected components would have D_cut≥b, P_cut≤C b≤C D_cut, impossible by the preceding test. But the low-maximum class partition is nontrivial. A spanning tree in the low-min graph contracts to a connected graph on its low-maximum classes. Thus for h low-maximum classes at least h−1 distinct class-pair connections have actual witnesses with d_xy≤a and p_xy≥b. Each of these is a **same-pair** ratio at least b/a>R, not a disparity between unrelated pairs. Their realizations need not be disjoint.

More generally any cut with D_cut≥b must have P_cut/D_cut larger than every fixed C, uniformly as d increases along a surviving sequence. Do not substitute the all-pair P_Z for the transverse maximum unless using it as an upper bound. The comparison does not bound ratios when D_cut<b.

## 4. No fixed number of genuinely cheap clusters with bounded cross ratios

Suppose instead P_Z is entirely uncontrolled. Assume each cross-class pair has p_xy≤R d_xy and the number h of low-maximum classes is at most J. (No same-pair ratio cap is needed *within* a class.) Every cross minimum is at least b by §2 otherwise its maximum would be at most R a<b.

On the h class names put the complete numerical graph weighted by the **least actual proper minimum** among pairs of labels in the two classes. Take an MST and let t be its largest edge weight. In particular t≥b. A cut of this tree at a largest edge, or the components of edges of weight <t, supplies a two-color split of all actual labels with cross minimum ≥t.

On any class tree route of j edges, choose for each edge one pair of actual labels attaining its weight; its maximum price is at most R times its weight. For entry/exit in an intermediate class use the maximum price ≤a, also for the original route endpoints. Applying the exact maximum triangle inequality along this list of actual labels, with each possible repeated consecutive label omitted, gives
$$P_Z\le R(h-1)t+h a\le\{R(J-1)+J\}t.$$
The inequality compares independently attained numerical prices; no routes are claimed simultaneously traversable. The selected two-color cut therefore has P_cut≤C_J t≤C_J D_cut with fixed C_J=R(J−1)+J and D_cut≥t≥b. This contradicts §3.

**Conclusion.** At a fixed positive proportion of actual Q sites (the surviving pure set in §1), every incident short-span owner must have one of the following:
* an actual pair from *different low-maximum classes* with p_xy>R d_xy, with p_xy≥b; or
* more than J genuine low-maximum classes.

Both bounds apply for every separately fixed choice R,J, with an eventual threshold independent of N. A dependence on the fixed cutoffs is allowed in the threshold, not in the positive-density constant. It is legitimate to take slowly diverging R,J by diagonal selection. In the special P_Z≤C b regime the first alternative is compulsory, without any bound on the class count. In the long-span branch (span>L) these common-band conclusions are not claimed.

This is a sharper failure mode than raw arity alone: adding arbitrarily many contact labels to a bounded number of cheap groups cannot save a short-span giant receiver from the same-pair high-ratio obstruction. Every contact class is defined by actual proper maxima, not an invented quotient distance. It also isolates the needed next move: control simultaneous detours or low-site loss when the family has an unbounded number of genuinely separated low-price classes, or extract a usable smaller physical test from a cross-class high-ratio pair. We have not established either.

**BC-WEAK: open. BC-STRONG: open.** Strongest series-class bound remains the conditional two-group bounded-ratio ceiling of Pass 850. Price separation and class equivalence are exact finite-input results; the positive-density origin uses Pass 859's local guarded inputs, and the class elimination uses the named guarded prescribed-cut signed theorem. The new family cannot satisfy bounded cross-pair ratios and bounded low-price class count at a short-span owner. No claim for arbitrarily many classes or long-span contact owners, and no circular use of Archimedes' Broken Chain consequences.

[Finite controls](check_pass860.js) and [receipt](check_pass860.txt) test actual proper menus of connected open graphs and explicit subdivided trees, class equivalence and representative inequalities, mixed transitions and MST cut bounds. The finite controls are not a verification of the guarded signed estimate or proof of the remaining obstruction.
