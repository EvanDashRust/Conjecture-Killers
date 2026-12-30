# Pass 583 — charge failed raw intervals on actual receiver-deleted paths

30 December 2026 UTC. Extends [Pass 582](Pass-582.md), the actual same-receiver restoration in [Pass 580](Pass-580.md), and Mabel's written two-lead spread/congruence theorems. We remove the need for an actual exterior marker route when extracting a long restored pair-through graph from an ordinary rigid body. This permits the two-lead charged-arm theorem on a genuine simple physical path, even inside a proper body with two deficient ports. Independently, for exact through networks we give a linear global charge bill and a logarithmic tradeoff between the total number of bad gates and their number on one path. The conclusion is conditional on the stated written clean-piece and charge theorems, not an unrestricted order ceiling.

## 1. Delete the receiver and keep a genuine pair-through core without a physical marker

Use an ordinary actual two-port body P, simple, dyadic-free, of order strictly below the one-defect minimum N. Its ports a,b are bivalent and other vertices are full. Suppose its opened logical skeleton R is rigid, so R including its incoming marker ab is simple 3-connected, with genuine private physical slots as in [general pole geometry](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/general_pole_geometry.md#physical-bodies-and-decomposition). No embedding into an actual finite H_N and no replacement-core fusion or actual external marker return are required for this part.

Choose any logical site y as receiver. Remove y and **all** slots incident to y, including their open interiors and slot edges. Call the remaining actual physical expanded graph Y. The input marker is still absent. If y is not a marker port, the simple graph R-y is 2-connected; after restoring the virtual marker ab its surviving through-slot expansion is 2-connected by the one-deletion test of Pass 582. That marker is a virtual edge only for this connectivity deduction. It is never used as a real path in a cycle test. Removing it leaves a connected physical graph Y whose entire block-incidence tree is the chain from a to b. Indeed adding a single edge between a,b can repair a cutvertex only if the two sides lead to opposite terminals, with no hanging block branch. If y is a marker port, R-y already lacks the marker and its expansion Y is 2-connected without any added edge.

Take distinct actual physical sites s,t in Y. Let F be the union of all simple actual s,t paths in Y (both edges and vertices), with actual minimum d, maximum b_F and spread h=b_F-d. This is the full genuine block chain from s to t, including each visited nonbridge block and any bridges (every edge in a 2-connected block lies on a simple path between any two distinct contacts). Since the entire Y has just the one chain of blocks, deleting the unused portions of Y can remove incidences at **at most two internal sites of F**: the external joints at its end blocks. If s or t is one of those joints it need not be charged as an internal site. In the 2-connected case F=Y. This is a real block argument; Y may have unbounded order and arbitrary degree.

Mark these at most two internal sites, and any original port a or b occurring as an internal site of F (at most two more). Every other internal vertex of F retains its full Y star. If it is bivalent in F, it was full in P, and hence has a lost incidence to one of the original slots incident to y. Choose that complete genuine slot as its private restoration to the actual y. This base is a logical site (no open vertex of a kept slot has such a lost incidence). The restorations are internally full, mutually private off y, and meet F only at their bases; the choice does not assert the existence of a new unit edge when the removed slot was nonbare. Thus with at most four exceptional interior sites k<=4, all other bivalents of the actual F have genuine private restorations to a common receiver. Their union and F are a physical subgraph of P, simple, dyadic-free and strictly below N. The virtual marker is not part of this union. If y is internal and (s,t)=(a,b), then F is the whole Y and k=0.

In particular the degree license here is not the true-minimum bare-hub fusion license of Pass 576; the ordinary subgraph comparison and the separately checked order requirements of the cited through-restoration theorems are exactly what is needed.

## 2. A narrow pair forces failed raw bodies on one actual physical route

Use the written [two-lead spread theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/two_lead_spread.md#statement) of Mabel, with its [explicit order checks](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/folded_spread.md#2-the-decomposition-and-what-it-costs). Normalize actual ordinary restorations as in that theorem by rearranging their real joins without changing menu, order, degree license or cycle avoidance. A **charged** arm is one with both unit leads (all internal joins unit as well) that fails to supply a consecutive integer interval [A,2A+1]. At a restored base not charged, its arm is D, W or an E arm satisfying the short-strand tests. We retain the original physical bases and raw pieces; the normalization is used only for its legal comparison.

Let U be a bound on the longest physical simple path in P, hence on b_F and all restored arm maxima. Let J_0=1+ceil(log_2(2U)), and v be the donor order specified in that theorem (v=1 if no ordinary pole is needed). Put tau equal to the maximum number of charged bases on any actual simple s,t path in F. With an unevaluated absolute C the theorem gives
~~~
             b_F <= C[1+(v J_0)^3(12h+k+tau)].           (1)
~~~
In the present geometry k<=4, or zero for the original port pair after deleting a nonport y. The actual path attaining tau is independent of the choice of maximum path length: it has physical length at least b_F-h since **all** actual through paths do.

Each charged arm contains a genuine proper ordinary raw body failing
~~~
              2 + L_raw contains [A,2A+1] for some A.    (W)
~~~
Here L_raw is its actual full terminal path menu. Indeed if each of the r raw constituents supplied such an interval, its raw interval would have excess at least three. Independent interval sums and all r+1 fixed unit joins of the charged arm then give whole-arm excess at least 3r-(r+1)=2r-1>=1, contradicting charge. All chosen failed raw bodies along the single attained path are mutually physically private, including their raw endpoints, since the original charged arms had private open interiors and both unit exterior leads. This is a physical obligation on one route, not just the existence of a large pool of off-route stopped slots.

In a family of ordinary derivations with global maximum logical circumference M, the [near-linear price theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/nearly_linear_prices.md) bounds physical cycle length in P by O(M log^C(2M)). The two-connected vine bound on longest paths (see [Pass 581 §1](Pass-581.md#1-a-finite-order-theorem-for-decorated-physical-bodies-of-bounded-path-length)) permits U equal to the square of that physical circumference. Hence J_0=O(log(2M)) without assuming a proper enclosing return at the root of P. With a fixed actual available donor v, a narrow receiver-deleted pair with b_F>=cM and h=o(M/log^3 M) forces
~~~
                    tau = Omega(M/log^3 M)               (2)
~~~
actual private failed raw bodies based along one near-maximum route. Bounds (1)–(2) rely on the named written comparison/price theorems; no numerical value of their constants has been pretended. In particular (2) is not a statement that h=o(M) alone suffices.

### A first failure of W cannot have such a narrow deletion pair

If a least-order ordinary body P failing (W) exists, then every proper raw constituent passes (W). The [first-singleton failure analysis](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/bounded_gap_singleton.md) gives a rigid opening at this root. In any receiver deletion of this root, every restored actual slot is uncharged by the preceding calculation. Therefore tau=0 in (1), giving a **lower** spread requirement at every surviving pair, of order b_F/(v J_0)^3 once b_F dominates (vJ_0)^3 and the constant losses. This applies to a first failed raw body as such, not merely to a bank of its copies with an exterior degree license.

More exactly use the written short-strand [congruence test](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/weak_two_lead_strands.md#1-the-arm-types) when its explicit strict smaller-comparison order room holds. For the old port pair a,b and any internal receiver y, we have k=0, and all restored bivalents are of the D/W/E classes. If all terminal lengths agree modulo some integer g>2 (including the exact case), then the whole actual Y must be a path of at most three edges. If the original rigid skeleton has at least six sites this is impossible: R-y alone has at least five distinct surviving logical sites and these are all in the through Y. Thus such a first-failure opening has difference gcd at most two for each of these actual y-deleted port menus, whenever the order guard of the congruence theorem is satisfied. No actual outside marker path is assumed, and neither this statement nor (1) proves that the required first failed body exists or does not exist.

## 3. Independently price the exact hierarchy by actual bad gates

This is a new elementary combinatorial calculation, using the clean-piece comparison as a single input rather than the quantitative spread proof.

Call an actual internal gate **bad** if it is an exceptional marked site or if it carries a charged arm. The total number of bad internal vertices of a through network F is r; the maximum number lying on any actual simple terminal path is t. The word bad does not imply a deficient original star; it just records the exceptional or failed-menu charge. Assume all actual terminal paths of F have the same length b (exact case). Use the clean-piece assertion established in [two-lead spread, D/W/E conclusions](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/two_lead_spread.md#why-a-two-lead-arm-with-an-interval-needs-no-charge): an exact fully restored piece in these three uncharged classes cannot be nonpath, and three consecutive internal bivalents are impossible. Consequently a sealed exact through subpiece with **no bad internal gate** has length at most three. Use the same actual smaller-comparison order license here. A sealed piece means one retaining every original F incidence at each of its nonterminal vertices; the piece may lose arbitrary incidences at the two poles. No lost internal incidence is silently excused. The assertions below use just this clean-length premise and the actual exact decomposition, and apply in any setting that proves them.

Recall [Pass 577](Pass-577.md#1-a-linear-bivalent-theorem-for-exact-square-free-through-graphs) and [Pass 581 §3](Pass-581.md#3-a-sharper-bounded-price-estimate-and-exact-pair-formula-in-exact-pieces). Every exact nonbridge block has at least two parallel branches of its full terminal length. Each parallel branch is a connected through chain of at least two blocks, whose lengths add. Splitting a through graph into this series/parallel decomposition loses incidences only at the new poles, so the sealed nonterminal condition is hereditary. All exact lengths pass to constituents by independent substitution. Each nonterminal bad site of a parallel piece lies in exactly one branch, whereas at a series node it is an internal block vertex or a chain joint (not counted in two children). Every real site is on a simple through path.

### Global linear charge bound

We prove, by induction through the actual decomposition,
~~~
                              b <= 12r+3.                (3)
~~~
A clean exact piece has length at most three. For a parallel block of length b with bad count r>0, choose a branch with at most r/2 bad internal vertices, since there are at least two branches. Induction on the smaller through piece gives the strengthened bound b<=6r+3 for that nonbridge block (if its length is at most three, the same bound is immediate).

At a series chain separate all positive-bad nonbridge blocks and the bad internal chain joints. Put R equal to the sum of internal bad counts of those blocks, n_+ their count, q_bad the number of bad joints, so r=R+q_bad and n_+<=R. Positive blocks cost at most 6R+3n_+ in total by the parallel step. Between them and the bad joints, the maximal clean runs of consecutive blocks have no internal bad gates: each is a sealed exact network, so costs at most three. There are at most n_++q_bad+1 such runs. Thus
~~~
      b <=6R+6n_++3q_bad+3 <=12r+3.
~~~
A single bridge also obeys (3). In particular at exact width, an arbitrarily large positive spread or price of the allowed uncharged arm does not permit a long through network with sublinear *total* number of genuine charged or exceptional gates. This is a charge *count*, not a bound on their volume.

### Logarithmic tradeoff with the charge on a single path

There is also a bound in terms of r and t together:
~~~
       r=0 => b<=3,
       r>0 => b <= 6t log_2 r + 15t + 3.                 (4)
~~~
To see this, choose one terminal path by descending recursively in the exact decomposition. At each parallel node of length greater than three choose the branch with the smaller internal bad count (at most half of its parent's count). Both alternatives, in fact all branches, have at least one bad internal gate since their length is greater than three. For a series node visit all its component blocks. Stop inside blocks of length at most three; also stop on clean runs as described below. Exactness makes the final path have length b for any choice of routes in these short pieces.

Let p_count be the number of visited parallel nodes of length greater than three. Organize them by the number of earlier visited such parallel decisions along their ancestry. At any one level these nodes are mutually disjoint in open interiors: between different nodes all branching choices have already been fixed, so they occupy disjoint successive portions of the selected hierarchy. Each contains a bad gate on some actual terminal path. Choose these paths independently inside that level's nodes, keeping all other routes fixed in the original hierarchy. Their marked internal vertices are distinct, so there are at most t nodes at that level. Since the chosen branch count halves each time and a long parallel node has a positive bad count, the number of possible levels is at most 1+log_2 r. Consequently
~~~
                        p_count <= t(1+log_2 r).         (5)
~~~

Every visited long series node is either the original root or the chosen branch of a visited long parallel node, so there are at most p_count+1 such series nodes. Within each, stop at short positive-bad blocks (length<=3), descend into long nonbridge blocks, and combine all remaining clean blocks into maximal clean runs split also at bad chain joints. Write n_short for the number of short positive blocks and j_bad for the bad joints encountered throughout the selected hierarchy. These short positive blocks have disjoint actual interiors, never descended further. We can install one actual route through a bad gate in each on a single terminal path, so n_short<=t. The encountered bad internal joints are distinct sites on the selected route, so j_bad<=t. There are at most the number of long series nodes plus the number of long blocks descended into plus n_short+j_bad clean runs; thus at most 2p_count+1+n_short+j_bad clean runs. Each clean run costs at most three by the sealed clean premise, and each short positive block costs at most three. Their pieces partition the chosen terminal traversal in edges. We obtain
~~~
       b <= 3(2p_count+1+2n_short+j_bad)
         <= 6p_count+9t+3,
~~~
which gives (4) by (5). For b<=3 the assertion is immediate.

For example, if r is polynomial in b and b grows, (4) requires t=Omega(b/log b) on one genuine path, without a logarithm of the potentially enormous restoration prices. Conversely t=o(b/log b) requires superpolynomially many distinct bad gates, and more precisely
~~~
                     r >= 2^((b-15t-3)/(6t))             (6)
~~~
when t>0. Together (3) and (6) distinguish the two ways depth could hide failures: many charges on an actual terminal route, or a very large physical bank of charges in unused branches. No claim of an infinite branch in one finite graph follows. When e exceptional sites are separately bounded, all but at most e of these bad gates are true charged arms, each supplying its own private W-failed raw body.

## 4. Exact-run transfer in a genuinely nonexact through network

Return to any F of §1 with spread h, bad gate count r and maximum bad count t on an actual s,t path. Its block-chain spreads add, and every nonexact block has positive integer spread. Consequently there are at most h nonexact blocks and at most h+1 maximal consecutive exact runs separated by them. Any such run of exact nonbridge blocks and bridges is an actual sealed through subgraph with additive exact length b_i; it inherits the real restorations at its internal gates. Its terminal contacts can be arbitrary and need no restoration in that run. Distinct runs have disjoint open interiors. Mark counts r_i sum to at most r, and maximum bad-path counts t_i sum to at most t because their chosen paths can all be installed independently on the whole chain (with the nonexact blocks taking any actual through path). No exact window cut that discards unaccounted incidences is involved.

Writing B_exact for the total genuine maximum price of the exact blocks, including bridges, (3) gives
~~~
                         B_exact <= 12r+3(h+1).           (7)
~~~
If r>0, (4) gives
~~~
             B_exact <= 6t log_2 r+15t+3(h+1).           (8)
~~~
For r=0, (7) suffices. If h=o(b_F) and a fixed positive fraction of b_F lies on exact blocks, the **whole** rooted physical comparison must have linearly many bad gates, and if those total gates have polynomial order in b_F, a single actual path carries Omega(b_F/log b_F) of them. Uniform restore exceptions of size at most four in §1 do not affect this conclusion. Unlike a low-price or maximum-degree assumption, equations (7)–(8) pay by real failed/exceptional sites even if their private restorations have unbounded price.

If instead the nonexact blocks carry the large through mass, this exact-run argument does not control them; there are at most h of them, so in a small relative spread regime some genuinely large nonexact blocks are forced. Those remain subject to (1) and the prior real narrow-window and price-localization arguments. The distinction is important: one cannot simply transfer exact constraints to every nearly exact pair.

## 5. Independent controls and remaining work

[check_pass_583.js](check_pass_583.js) and [receipt](check_pass_583.txt) contain independently authored structural and combinatorial controls. In 190 synthetic rigid receiver deletions with actual through-slot substitutions, 2,215 one-deletion tests on the capped remaining graph and 1,706 enumerated actual pair-through cores agree, including 358 cores with omitted tails and 363 internal cut contacts. No core incurred more than two extra internal contact losses. These hosts need not be dyadic-free and this is not an ordinary-body census.

For the exact-charge combinatorial calculation 3,000 generated series/parallel trees were screened for the clean-subpiece premise; 453 satisfied it. All 18,365 eligible subpiece linear controls and 4,833 positive-charge logarithmic controls passed. The selected smaller-branch traversal recorded 397 long parallel nodes and 1,504 clean runs, each obeying the disjoint-charge, level, and terminal partition checks. A further 1,000 mixed exact-run budget controls satisfy (7)–(8). The screening premise is mathematical, not inferred from random body menus. The controls do not verify the upstream D/W/E or Mabel donor comparisons.

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7, Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf, Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at start. New progress is a route-specific failed-raw obligation without needing a true-minimum external marker, plus a sharper charge-depth alternative when exact mass is large. A finite upper bound on the price of the failed bodies, an exclusion of the first W failure, or a genuine upper volume bound meeting (6)–(8) would be a further crucial step. No unconditional ceiling, full proof, verified counterexample or new Lean closure.
