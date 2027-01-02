# Pass 909 — Leviathan: metrically priced replacement of the actual dominant three-port connector

Passes 907–908 force a three-bank residual to have an extreme actual connector and give pair-specific minimum comparisons. This pass removes a giant connector by a **single shared inexpensive hub and three new physical bank arms**, simultaneously pricing all three turns from the actual connector's shortest-path metric. The new comparison uses both the connector's initial absorbed prices and the surplus of the original banks over an available ordinary donor. In particular a residual with two surplus-rich banks and connector distance small relative to their lengths is impossible, however large and fragmented the connector's maximum. For equal-ratio banks the new necessary obstruction is a specific early, bank-width-sized gap, or a relatively large short-pair distance. This is a finite comparison, not another upper bound on order in terms of an unknown N.

## 1. Actual setting and first absorbed cluster

Use the literal three-bank theta of Pass907 in a true vertex-minimal one-defect dyadic-free H, with actual connected connectors C,R at opposite ends, and private real-joined ordinary banks i=1,2,3. Write w_C for the true order of C. Bank i consists of h_i ordinary two-terminal pieces of order at most K, with charged menu sum S_i, extrema A_i,B_i. Its actual link-inclusive connector-to-connector path price is 1+S_i. Denote by W_bank the sum of the physical orders of all three banks. Assume h_i>=K for the interval seed below. For the moment the three actual C ports are distinct. Let L_ij be their complete actual path menus with d_ij=min L_ij, P_ij=max L_ij. Let R_ij be the actual menus of the other connector at corresponding ports. The old pair-cycle prices are exactly
```
R_ij + L_ij + S_i + S_j + 2.
```
Paths through a connector need not avoid its third port, but they meet no bank interior or opposite connector. A simple cycle uses precisely two banks.

Put C0=K^2 (the symbol C0 is not the physical connector C). The seed of Pass821 gives a complete interval
```
[A_i+A_j+C0, B_i+B_j-C0]
```
in the true S_i+S_j. Let W_ij=B_i+B_j-A_i-A_j-2C0, assumed nonnegative (true for sufficiently long banks by the ordinary additive margin). Sort the actual prices of L_ij, start at d_ij, and absorb consecutive prices until the first adjacent gap greater than W_ij+1, or the end. Write p_ij for the last absorbed price. Consequently
```
[A_i+A_j+C0+d_ij, B_i+B_j-C0+p_ij]       (1)
```
is a complete actual integer interval in S_i+S_j+L_ij. This uses just overlap or touching of successive integer translates, not a uniform mesh theorem. If p_ij<P_ij then the next actual attained price is at least p_ij+W_ij+2. All p_ij refer to the INITIAL cluster of that exact pair, not a top cluster or presumed common window across the three pairs.

## 2. Exact simultaneous tripod replacement

Choose one genuine ordinary two-terminal donor graph X, for example any actual bounded bank piece; its order is w, its actual charged menu has minimum a, maximum b, ratio rho=b/a. All internal cycles of X are dyadic-free, its distinct ports each have internal degree at least two, and its ordinary sites full. Copying this finite graph in a mathematical comparison does not require that the original H has more copies of it.

Delete C and all three original banks. Retain R unmodified. Make a new singleton hub; between it and R's port i install t_i>=1 fresh actual copies of X joined only by real edges, with one real link at each outer end. Each chain thus has menu 1+t_i X (sum of t_i independent charged menus), and a cross-cycle through pair i,j has menu R_ij+t_i X+t_j X+2. Retained R ports have restored degree including at coincident labels. Hub has three distinct neighboring sites, all copied internal degrees and ports qualify, and the old possible defect is retained only if it was in R; its removal from C needs no new low site. All copies are mutually disjoint and the graph is simple. Every internal cycle is an old R or donor cycle. Every mixed cycle uses exactly two arms and one actual path in R (the hub is visited once). Thus it lifts to a genuine old cycle of identical length provided its corresponding charged pair sum lies in (1).

In particular define the exact integer intervals
```
l_ij=max(2,ceil((A_i+A_j+C0+d_ij)/a)),
u_ij=floor((B_i+B_j-C0+p_ij)/b).
```
A sufficient AND endpoint-exact criterion for containment in the three specified full intervals is
```
l_ij <= t_i+t_j <= u_ij (all pairs),  t_i positive integer.
```
If this holds and
```
1+w(t_1+t_2+t_3) < w_C+W_bank,
```
the replacement is a strictly smaller admissible dyadic-free graph, contradicting the true minimum. This is not a claim that containment in those *particular guaranteed intervals* is necessary for a more sophisticated donor to work. It is an exact finite sufficient test that preserves every cycle, not just the shortest/longest pair sums as abstract prices.

### Closed-form solution for the minimum order of this star

Put pair counts s=(s_12,s_13,s_23). Positive integral t_i exist exactly when each s is in its interval, each of the three triangle slacks s_ij+s_ik-s_jk is at least 2, and sum s is even. The recovering formulas are t_i=(s_ij+s_ik-s_jk)/2. Moreover the least total arm count is half the least total s.

If any l>u, no solution. Otherwise start at s=l. There can be at most one violated triangle; let k denote the largest pair value, and i,j the others, in this scalar triple notation. If delta=l_k+2-l_i-l_j>0, raise i,j by exactly delta total, leaving k fixed. This is possible exactly when u_i+u_j>=l_k+2. Every solution must pay at least delta total increase (increasing k does not help). At equality s_i+s_j=s_k+2, the other triangle slacks are at least 2 since both s_i,s_j>=2. Sum s=2s_k+2 is even automatically. If there was no violated triangle, the starting sum is minimal; if odd, increase **any** nonfixed coordinate by one. All its triangle slacks before the increase are odd and at least 3, so this retains the constraints. If every coordinate was fixed, the odd triple is infeasible. This gives the exact minimal-order donor star from six integer endpoints, without a search over arbitrarily many graphical templates.

## 3. Uniform near-minimum obstruction using metric tripod lengths

Because d_ij is an actual three-point shortest metric, its nonnegative tripod lengths e_i=(d_ij+d_ik-d_jk)/2 satisfy e_i+e_j=d_ij. They may be half-integers; do not identify any graph vertices according to these numbers. Choose the donor to have least b/a among the actual bounded pieces in all three banks. Then sigma_i=B_i-rho A_i>=0. Use
```
t_i=ceil((A_i+e_i+C0/2)/a).
```
The positive integer lengths satisfy a(t_i+t_j)>=A_i+A_j+C0+d_ij, while b(t_i+t_j)<rho(A_i+A_j+C0+d_ij)+2b. Hence every pair is safely contained in (1) whenever
```
p_ij >= rho d_ij - sigma_i - sigma_j + H0,
H0=(rho+1)C0+2b.                                     (2)
```
The new physical order is at most
```
1+w[(sum A_i + 3D/2 + 3C0/2)/a + 3],
D=max d_ij.
```
Here sum e_i=sum d_ij/2<=3D/2. Every parameter of the donor is bounded by K, and sum A_i<=K sum h_i. In the Pass907 extreme-connector branch P_C/max(1,D,max h_i)->infinity and w_C>=P_C+1. Therefore the strict physical order test is satisfied for every sufficiently extreme member, independently of the opposite connector order and prices. The same finite comparison applies more broadly whenever its actual order test holds.

It follows that a surviving extreme connector has some pair i,j satisfying
```
p_ij < rho d_ij - (sigma_i+sigma_j) + H0,
sigma_i+sigma_j < (rho-1)d_ij + H0.                    (3)
```
The second inequality uses p_ij>=d_ij. This eliminates a real escape by minimum-order replacement: if the connector diameter is o(min h_i), and at least two different banks have surplus sigma_i at least a fixed positive fraction of their respective piece counts (for example a positive proportion of strictly worse-ratio types than the chosen donor, at fixed K), then every pair has sigma_i+sigma_j≫D+H0. This contradicts (3), **even if p_ij=d_ij for every pair and no large connector maximum is absorbable**. No upper bound on connector order was imposed. More generally use the exact pair slack (3), rather than require all banks to be comparable.

If only one bank has macroscopic surplus and D=o(min h_i), the obstructing pair must avoid that bank. If the other two banks admit Pass908's repeated packet transfer, its forced near-power comparison is now pinned to precisely the only possible obstructing pair. Equal-ratio banks remain the important hard case, not automatically excluded by this proof.

## 4. A genuinely early gap or a square-root minimum in a central block

For any obstructing pair in (3), if p_ij<P_ij there is an actual adjacent gap of width at least W_ij+2 immediately after p_ij, with predecessor p_ij less than rho d_ij+H0-sigma_i-sigma_j. Thus if D=o(min h_i), that lower endpoint is o(min h_i); the gap itself is Omega(h_i+h_j) by the ordinary additive margin and the seed. This identifies an EARLY large gap, not merely a gap hidden at the largest maximum.

If the dominant physical C is itself genuinely 2-connected and all three ports distinct, the alternative p_ij=P_ij also costs a nontrivial minimum distance. In a 2-connected block two disjoint approaches from any specified pair to a longest cycle give an actual pair path of length at least half the circumference. The standard circumference/path bound with slack used in [Pass879 §1](Pass-879.md) bounds every simple path length by the square of the circumference, hence P_C<=4 P_ij^2. In the no-gap case of (3) we obtain
```
sqrt(P_C)/2 <= P_ij < rho d_ij + H0 - sigma_i - sigma_j.
```
Consequently either the chosen pair has a true early large gap or its shortest distance is at least (sqrt(P_C)/2-H0)/rho, with the extra bank surplus only strengthening this. In particular whenever P_C/D^2 grows without bound, the early gap alternative is mandatory. For a connector with real serial legs this 2-connected path bound on the entire connector is not invoked; the block-tree alternatives of Pass907 remain.

## 5. Coincident port labels

If two C port names coincide, say i,j, their connector price is identically zero. Their pair should not suffer a false rounding loss. Retain banks i,j literally unchanged, meeting a new common hub at the old common-port position; replace only C and bank k by a donor arm from the hub to R's third port. The old two nontrivial connector pair menus agree (the same two real endpoints); let d,p be the minimum and initial absorbed upper price using the actual bank k interval [A_k+C0,B_k-C0]. Then the price test for this one arm is
```
t=ceil((A_k+d+C0)/a),
p >= rho d - sigma_k + (rho+1)C0+b.
```
The pair i,j has exactly its old cycle spectrum, and each of the two other pairs can be lifted independently at the new single selected arm price. Order cost is 1+wt versus discarded w_C+old bank k order. Original R and retained bank stars are restored. Hence the same giant-connector branch forces the analogous one-pair failure or early gap, now without a spurious requirement on the zero-distance pair. If all three port names coincide, C is just that common vertex in a true 2-connected H, since any further C site would be separated from the entire exterior by that vertex. Such C cannot be the giant connector.

## 6. Status and independent controls

The narrower target for the three-bank remote receiver is now simultaneous **early** fragmentation or a large genuine minimum on one precise pair; surplus-rich banks are ruled out when compared to its actual metric. The exact tripod test improves on rounding and can identify a cheaper comparison for a finite certificate, but it does not imply all true bank ratios have surplus or that every first-cluster price reaches (2). For equal ratios (3) is compatible with wide gaps among physical menus absent an additional graph theorem. BC-WEAK, BC-STRONG and Erdős #64 remain open. No numerical order-dependent constant was treated as an absolute universal ceiling.

[Controls](check_pass909.js) and [receipt](check_pass909.txt) compare the closed-form three-interval integer solver to exhaustive small arm counts, and check the metric rounding and order endpoint inequalities, including cases with no connector upper reserve needed. Actual physical graph assembly is justified above; the controls neither assert model existence nor certify all inherited minimum-order inputs.
