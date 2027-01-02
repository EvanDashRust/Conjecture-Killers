# Pass 971 — Leviathan: bounded-ratio powered arms are metrically separated, forcing independent long tripods in the damaged core

Passes 968–970 produce actual x-arms, distinct physical joints, and restored three-contact modules. The guarded signed-price input now gives a pairwise metric separation theorem, rather than just a global core-volume bill. In the bounded-relative-scale, stricter-core-gap branch, the compulsory joints cannot lie on, or even near, a bounded collection of true through paths. Each supplies an actual long private two-sided piece of the core with its independently powered arm attached.

## 1. Pairwise signed-price obstruction in the actual core

Use the multiple-arm case of Pass 963. Every U_i with its true distinct x,v_i terminals is full on its ordinary sites and q-free. Its actual minimum and maximum are d_i,P_i, with d_i>D/3. Fix R finite and consider **only** actual arms satisfying P_i<=R d_i. The graph with its two contact incidences is strictly below N, connected and dyadic-free. It has at most two sites below degree three, its true two terminals. Use Mabel's guarded arbitrary-terminal signed estimate [label_detour §1(2)](https://github.com/EvanDashRust/Conjecture-Killers/blob/cf3e3785ea5648c89587ef71be9ea1540d9a3d34/Research/Erdos64/work/mabel_ii/expansion/label_detour.md#1-statement-and-price-input). With eta=gamma/(2R), each of these real arms has a full interval [l_i,u_i] of its own actual proper prices with

    E_i=u_i-2l_i >= gamma d_i/2 - 3 C_eta.

For any different such i,j, take **any one real simple path in K** from v_i to v_j, of length c. The core is connected; all other private-arm interiors and x are absent. Using the two independent actual intervals and this one connector produces all simple cycle lengths in

    [l_i+l_j+c, u_i+u_j+c].

Its signed excess is E_i+E_j-c. If c<=E_i+E_j, its upper endpoint is at least twice its positive lower endpoint, so a power of two is attained. Therefore every true connector satisfies

    c > E_i+E_j >= gamma(d_i+d_j)/2 - 6 C_eta.              (1)

In particular (1) holds for the metric distance within the actual retained K, not just for the length of a chosen path. If D is sufficiently large (depending only on fixed R and the named finite-test constants), put L=floor(gamma D/6)>=1. Then every pair of these bounded-ratio joints has K-distance at least L. No statement about separation in H through the removed hub x or exterior low hull is intended. No simultaneous choice of three arms at x is used in the cycle comparison.

## 2. A real tube packing bound at every through path

For any true simple path Q in K of length p and any integer r with 0<=2r<L, at most

    1 + floor(p/(L-2r))                                    (2)

of the selected joints have K-distance <=r from Q. To prove this, choose one actual closest Q site for each such joint. For two selected joints assigned coordinates i,j on Q, the two selected access paths plus the intervening Q segment give a walk in K of length <=2r+|i-j|. Metric separation forces |i-j|>=L-2r. In particular the chosen coordinates are distinct, and their integer spacing proves (2). The walks may overlap; we use a distance upper bound, not a claimed simple linkage.

For a private core branch A of Pass 969, its ordinary sites are on true through paths y,w_A within that branch: an old proper other-label path meeting A has to enter from y and leave at w_A, or reverse. Every such y,w_A path has length at most P_A<=m+B by the actual continuation to another label. For fixed m/D<=R_0, B<D/3 and r=floor(L/4), (2) is an absolute bound depending only on the fixed parameters on the number of bounded-ratio joints in the r-tube around **each** real through path of A. The same upper bound sums over any chosen finite list of paths. Even a pair of overlapping tubes makes no false independence claim.

## 3. Bounded relative scale now forces dispersed real tripods within a single module

Suppose additionally H*/D is bounded by a fixed constant, with H* as in Pass 970. By Pass 967's all-incident-pair continuation inequality every original x-arm has P_i-d_i<=H*, so P_i/d_i<=1+3H*/D, a fixed ratio. Thus (1)–(2) apply to **all** original private-arm joints. In the stricter relative core-gap regime B<=(1/3-epsilon)D, Pass 969 forces at least epsilon D-4/3 deficit units in every actual private branch A. All but at most one are true distinct v_i. Hence even one restored three-contact module has Omega(D) mutually L-separated actual joints, and no bounded number of its true y,w_A through paths can cover them even with thickness r=floor(L/4). To cover the marked joints with tubes of that thickness needs Omega(D) different actual through paths. Conversely if a bounded list of such tubes covers a growing collection of original marked joints, **almost all** the covered arms must have ratio greater than any fixed R, provided the true D and m/D guards remain fixed along the growing sequence. The quantifier in this last conclusion is for each fixed R separately.

There is an additional compatible physical extraction. At most one mark is within K-distance r of y and at most one is within r of w_A, by separation. For every remaining marked v_i in A choose one real through path y,w_A containing it. Retain the r-edge initial pieces in both directions from v_i on that path. They exist because the endpoints have K-distance >r from v_i. Their entire support is in the actual metric ball of radius r about that mark. The supports for distinct marks are mutually disjoint, since 2r<L. Attach the independent true powered x,v_i path of Pass 968, with its open part outside K. We obtain Omega(D) actual three-branch trees, each with one real powered arm to the common actual x and two private core segments of length r. Their supports are disjoint except for the common x; their two new core tips are distinct. This is a physically compatible many-tripod configuration **inside one actual module**, even when there is no common rail containing a positive fraction of the original joints. No claim that the new tips already lie on two disjoint rails, or that the individual non-x arms carry powers, is made.

## 4. Scope and next obstruction

The separation uses Mabel's guarded signed estimate, with fixed R chosen before taking the limit (Pass 804 qualification retained), while the joint count uses Astra's finite below-N site deficit inequality. The purely physical interval addition and tube packing are exact finite deductions. This removes the bounded-path-cover version of the scale-bounded complete-star escape. A remaining structural target is to connect the dispersed private core segments using actual y,w_A paths, or to show that concentration on a few genuine connectors permits a smaller full-star replacement. The case of unbounded arm ratios is not discharged by the separation. Neither BC-WEAK nor BC-STRONG nor Erdős #64 is established.

[Controls](check_pass971.js) and [receipt](check_pass971.txt) check integer interval absorption at genuine connector costs and exact spacing in artificial path tubes. These are not tests of the guarded signed input.
