# Pass 512 — Price escalation around every high-surplus mark

30 December 2026 UTC. Follow [Pass 511](Pass-511.md). We remove the arbitrary classification of all uncontrolled restorers as potential nearby bad labels. In the actual full private ordinary-slot geometry their best signed interval surplus is never a fixed negative fraction of their maximum at growing price. Consequently a high-surplus mark is physically isolated not just from the other controlled marks, but from **every restoration up to any fixed multiple of its own surplus scale**. In its private metric ball the only escape is many restorers of strictly larger scale or genuinely exceptional core sites. This makes the mixed tail hierarchical, and yields a quadratic physical-volume bill at an arbitrarily larger price scale. In particular, if the largest restoration price outgrows the logarithm of the bipartite core order, the entire top-price bank has vanishing relative minima and surpluses, and each near-largest arm requires a private dominant raw ordinary body. These are relative and structural bounds, not an unrestricted ceiling.

## 1. Actual ordinary geometry and the signed lower bound

Retain the genuine private-restoration comparison below the one-defect minimum N, with bipartite original physical core F on n sites and common actual apex v. The bipartiteness follows, in particular, when all physical through lengths agree mod an even g or are exactly equal: a physical odd cycle would give two opposite-parity through paths by distinct disjoint terminal accesses as in Pass 511.

Mark every old unresolved/exceptional site, including the two poles, in Z, of order z. At other actual bivalent sites retain one exception-free full private two-ended arm or the direct incidence to v. Arms meet F at their own joint, and share only v. For each let A_i be its whole true terminal menu, d_i=min A_i, p_i=max A_i, and best genuine interval excess

    E_i=max{u-2l : [l,u] is a full integer interval in A_i}.

In this full ordinary geometry each such arm is a literal direct edge or a true serial chain of ordinary bodies with independent passage menus. Here is why the chain condition is licensed rather than postulated for an arbitrary price set. The complete selected support is connected with full interior stars and only its actual endpoints as external interfaces. A branch off the block chain between those endpoints attaches at one joint, contains no other contact, and would yield a smaller one-defect graph by retaining that branch and its joint (prune the joint if it is a leaf). Thus all blocks belong to the terminal chain. Each nonbridge block has its only possible external incidences at the two chain ports and both port degrees at least two inside it. A port of degree >=3 would make the block itself an actual smaller one-defect witness, so both are exactly bivalent. Thus they are actual ordinary bodies. Consecutive bare bridges cannot occur because their intermediate site would be an unrestored bivalent in the full private support. The total real unit-edge join/lead cost u is at most k+1 for k ordinary terms, with k=0 covering only the direct edge. Any zero-cost identification only lowers this cost. This is the ordinary-slot construction used in Pass 474; if a particular side lacks the full geometry, it must instead stay in Z.

We can therefore use the uniform arbitrary-ratio signed inequality of [Pass 453 §2](Pass-453.md#2-transfer-the-bounded-ratio-theorem-to-whole-actual-slots), from Mabel's bounded-ratio surplus theorem and the genuine serial activation:

    E_i >= c_* d_i - eta p_i - C_eta                         (1)

for an absolute c_*>0 and each fixed eta>0, with a finite C_eta depending on eta. Use the same eta in every arm of the comparison. This includes the direct edge by increasing C_eta. No proportional positive surplus on an individual high-ratio term is presumed. In particular E_i >= -eta p_i-C_eta, not a uniform lower bound independent of the price.

The second inherited input is the physical bipartite volume theorem from [Mabel, physical_three.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/physical_three.md#minimum-and-odd-cycles), in the precise Pass 511 form: unless N is already in the bounded one-defect witness range, every induced physical core subgraph X has |X|<=C times its number of degree-below-three sites, where C>=2 is an absolute integer increased if needed. This applies because F is bipartite; no logical quotient is substituted into that volume estimate. Neither C nor C_eta is evaluated.

For any distinct selected marks i,j and real shortest core path between them, the actual independent full interval cycle test of Pass 495 gives

    dist_F(i,j) >= E_i+E_j+3.                                (2)

This remains true when one or both excesses are negative.

## 2. Local price escalation at arbitrary factor, with disjoint charges

Select a bank I of marks, assigning each a positive scale w_i, and suppose

    E_i >= a w_i - B,     0<a<=1, B>=0.                      (3)

For example take w_i=p_i at controlled marks with a=delta and B=C0; or take w_i=E_i at all positive-excess marks with a=1,B=0. All other ordinary-slot restorations need satisfy only (1). No assumption of control among them is made.

Fix **any factor L>=1**, independently of the size of F. Choose eta=a/(8L) in (1). Choose a threshold T0 large enough depending only on the fixed constants and C_eta, for example

    T0 >= max(8(B+C_eta+1)/a, 64C/a, 8/a).

Select every indicated bank member with w_i>=T>=T0. For each take the real core ball of radius

    r_i = floor(a w_i/4).

It contains no other ordinary restoring mark j having p_j<=L w_i: otherwise (1),(2),(3) imply

    dist(i,j) >= 7a w_i/8 - B - C_eta + 3
               > r_i.

The balls of two selected bank members are disjoint by (2),(3) and the radius choice, even if their prices differ arbitrarily. In particular no ball can contain a different selected center. Thus **every other ordinary restoration inside a selected ball has price > L w_i**, and is outside the bank. For the controlled-price choice w_i=p_i, this means that any such larger-price restoration inside the ball is uncontrolled (if it were controlled, its larger price would put it in the selected bank). For the surplus choice w_i=E_i, it lies below the selected surplus threshold. Old exceptional sites Z may also occur.

Assume the bank after thresholding has at least two members. Each center then has a geodesic to another selected mark outside its own ball, so every layer through r_i is nonempty. Denote by b_i the number of original Z sites plus ordinary restoring marks inside its ball with price > L w_i, excluding i itself. These are the only possible internal degree exceptions other than the center, for the underlying physical core in that ball. At radius t<=r_i every site at distance <t retains its full original core incidences. Thus, writing V_t for the ball order and l_t for its outer layer order, the volume theorem gives

    V_t <= C(l_t+b_i+1),    V_t >= t+1.

Use the identical clean-ball growth proof of Pass 511: for t>=2C(b_i+1), l_t>=V_t/(2C), and hence with lambda=2C/(2C-1),

    |B_{r_i}(i)| >= lambda^max(0,r_i-2C(b_i+1)).             (4)

We now split the disjoint balls according to what the bad marks inside actually cost.

### Small-bad-label balls pay exponential core volume

Call a ball lightly damaged when b_i+1<=r_i/(4C). Equation (4) makes its order at least lambda^(r_i/2). Since r_i>=a w_i/8 for the specified threshold, this is at least lambda^(a w_i/16). Put kappa=a log(lambda)/32 and A=lambda/kappa (a harmless generous constant). Then

    w_i <= A exp(-kappa T) |B_{r_i}(i)|.

Indeed x exp(-kappa x)<=1/(e kappa) for x>0; the extra factor lambda also covers harmless rounding. Summing over these private balls gives a total scale bill at most A n exp(-kappa T).

### Heavily damaged balls pay distinct much-larger restorers

For a heavily damaged ball we have b_i+1>r_i/(4C). Because r_i>=8C, this gives b_i>=r_i/(8C)>= a w_i/(64C). Put K1=64C/a. Thus w_i<=K1 b_i.

All bad labels in all selected balls are disjoint. Each is either one original exception or a **nonselected** restoration with price > L w_i >= L T. In the controlled-price application the latter is genuinely uncontrolled, not simply another large controlled mark (which would be selected and outside). Therefore the entire bank satisfies

    sum_{i in I, w_i>=T} w_i
       <= A n exp(-kappa T)
          + K1 ( z + #{j outside selected bank : p_j > L T} ).        (5)

The constants A,kappa,K1 can be fixed from a,C and do not grow with L; the finite threshold T0 may grow through C_eta. If the selected bank is empty the result is vacuous. If it consists of a singleton we may exclude that singleton from the charged sum; no exponential bound using a nonexistent second mark is asserted. Equation (5) applies without removing an exceptional member when the bank contains at least two.

There is a stronger **physical mass bill**, not just a count of labels. Split each heavily damaged ball according as at least half its bad labels are original exceptional sites or not. In the first class we have w_i<=2K1 z_i, charging only its private original exceptions. In the second class there are at least b_i/2 >= a w_i/(128C) distinct private restorations j of price > L w_i inside that ball. Consequently

    sum_{j charged in that ball} p_j
                        > (a L/(128C)) w_i^2.

Each such restoration includes at least p_j-1 genuine private interior vertices (one simple terminal route already has that many), so for p_j>=2 it charges at least p_j/2. Thus the physical private interior mass of the charged larger-price supports, summed over all such price-damaged balls, is at least

    (a L/(256C)) sum_i w_i^2.                               (6)

Distinct ball labels use distinct actual private restorations; no group is copied and no through path is counted twice. This proves the following three-way alternative at any fixed L: the selected high-scale marks are paid by exponentially large original-core balls, by a linear number of old exceptional labels, or by a **quadratic physical restoration-volume bill involving strictly L-times-larger prices**.

In particular one can use (6) inside a finite successful comparison of order U: the last class has sum w_i^2 <= (256C/(aL)) U. Since w_i>=T there, its sum w_i <= (256C/(aLT)) U. This is an actual physical count irrespective of the order of the individual restorer groups. It improves the uncontrolled-label term in Pass 511: uncontrolled marks of merely comparable price cannot be used as cheap damage absorbing a high controlled mark.

## 3. Global top-scale bound independent of the number of uncontrolled marks

Assume at least two ordinary restorers in the bipartite core, and let P=max_i p_i (here P is the maximum restoration price, not the core through maximum). Fix arbitrary eta>0 and write

    beta=ceil(eta P+C_eta).

By (1) every other restoration satisfies E_j>=-beta. Thus for any mark i with E_i>=beta, the radius r_i=E_i-beta ball contains no other original restoring mark by (2). There is another restoring mark outside this radius, so the clean-ball expansion (4) applies with bad labels only among the original exceptions Z, at most z. Its volume cannot exceed n. Consequently, even for an individual mark,

    E_i <= beta + 2C(z+1) + log_lambda n.                    (7)

The same bound is automatic when E_i<beta. This applies to **all** ordinary restoring marks, not only to a controlled positive bank. It is a simultaneous upper bound because the same P and eta were used. It does not require a small number of uncontrolled arms. Combining again with (1),

    c_* d_i <= 2 eta P + 2C_eta + 1
                                + 2C(z+1) + log_lambda n.   (8)

In particular in any growing sequence with

    P / (1+z+log n) -> infinity,

we can choose fixed eta first, take that limit, then let eta tend to zero. Hence

    max_i max(E_i,0) = o(P),     max_i d_i=o(P).              (9)

If the core has only one selected restoration the pair test cannot give this conclusion; that case is explicitly outside (7)–(9).

This is an all-bank signed-price restriction, not just a statement about the largest ordinary body in isolation. In the indicated regime any restoration with price p_i>=epsilon P for a fixed epsilon>0 has both E_i^+/p_i ->0 and d_i/p_i ->0. Every genuinely controlled restoration (E_i>=delta p_i-C0 at fixed delta>0) must instead have p_i/P ->0. In particular, the top-scale controlled bank cannot hide a positive fraction of the largest restoration price simply because many unrelated low-surplus marks are present. The comparison at all labels, not their bounded degree or true order, is what removes that escape.

## 4. Dominant private raw bodies at the same top scale

Take the exact raw-chain geometry of §1 for an ordinary restorer of maximum p_i, with k raw terms of true maxima b_j and fixed unit-price cost u<=k+1. Put S_i=sum b_j and T_i=max b_j. Then p_i=S_i+u<=2 S_i+1. The actual independent low-gap activation from [Pass 477 §4](Pass-477.md#4-the-large-price-interval-failure-must-be-price-concentrated), using the charged detour margin and the unit differences in every ordinary term, supplies an actual interval with

    E_i >= gamma S_i/2 - 1 - 2 H(T_i),
    H(T)=2^38 T (1+ceil(log_2(T+1))),

for an absolute gamma>0 and the previously stated dependencies. In particular this estimate applies to all arms of this geometry, not just ones already known to fail the raw V predicate.

In the regime (9), if p_i>=epsilon P then E_i=o(p_i); the above lower estimate implies

    T_i log(2T_i) >= c_epsilon p_i,
    T_i >= c'_epsilon P/log(2P)

eventually. Thus **every** near-top restoration arm contains a distinct actual ordinary raw body of nearly that maximum price scale. Distinct original arms have private interiors, so these raw bodies, except possibly their actual shared exterior ends, do not reuse physical interior vertices. This extends Pass 477's dominant-body conclusion from failure of a weak interval (bounded or negative E_i) to entire near-top banks with even growing but sublinear surplus. A large raw body's actual price itself implies at least that many physical vertices in its support. We have not supplied an absolute upper bound on the order or longest true price of these inner bodies.

## 5. Scope and reproducibility

The [control](Pass-512-controls.js) and [receipt](Pass-512-controls.txt) independently exercise the signed price separation from (1)–(3), the disjoint weighted ball-growth/exception count, the clean and dirty price-mass bounds and the top-scale surplus cap. They do not evaluate the absolute bipartite-volume constant or the arbitrary-ratio interval tolerance constant C_eta. The geometric proof uses actual unit distances and actual private support order, with no logical weighted cycle as a replacement for physical adjacency.

The uncontrolled escape has narrowed: expensive positive-surplus marks can only be obstructed nearby by still larger prices (or true old damage), and in a restorer-dominated comparison the highest prices necessarily have sublinear minima and excesses, carried in genuinely private dominant raw bodies. The global next obstacle is a descent or an actual cycle that eliminates those near-top raw bodies. We have not bounded P or N unconditionally, and no new Lean verification or completed proof is claimed.
