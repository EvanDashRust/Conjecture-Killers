# Pass 695 — local radial growth versus a delayed serial bypass

1 January 2027 UTC. **Unrestricted Erdős #64 remains OPEN.** The owner's radial expansion priority continues. This pass localizes the global path-packing estimate of Pass 694 to an actual distance ball. There is now a uniform all-root lower bound at large scales, and a sharper **local growth-versus-serial-obstruction** theorem: a ball that fails a superlinear envelope must contain very long chains of genuine two-ended blocks, whose exterior bypass is forced outside the surrounding, larger ball. This does not yet rule out that escape. No brute-force counterexample search or user Codex task.

## 1. Inputs and scope

Write N for the least one-defect order (a dyadic-free simple graph with min degree two and at most one bivalent), and n for the order of a true one-defect minimum or a true unrestricted minimum, if finite. Thus N≤n≤2N−1. In §§2–5 assume G is 2-connected, with d≤1 original low sites. This covers the enlarged minimum; the full-minimum cut case is addressed in §6. No maximum-degree premise. All balls are actual induced physical graphs, so they remain dyadic-free and their distances from their center agree with the original distances.

Use three precise written inputs, at Mabel head 936aa2be245aa42ce01b79375ac854ce3341f482:

1. [All-scale path coverage](https://github.com/EvanDashRust/Conjecture-Killers/blob/936aa2be245aa42ce01b79375ac854ce3341f482/Research/Erdos64/work/astra63/all_scale_paths.md#1-the-result): In any dyadic-free graph of order w with z original low sites, k disjoint paths contained in nonbridge blocks cover ≤ C w ((1+z+k)/w+1/N)^δ vertices. We may take 0<δ≤1/2 by decreasing the exponent and enlarging the constant. A singleton in a nonbridge block is a path. This input has no host order hypothesis.
2. [Local signed distance at order at most twice N](https://github.com/EvanDashRust/Conjecture-Killers/blob/936aa2be245aa42ce01b79375ac854ce3341f482/Research/Erdos64/work/astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison): for a connected actual dyadic-free graph of order w≤2N with z low sites and distinct ends at distance l, let E be the greatest b−2a over consecutive attainable path-length intervals [a,b]. Then E≥c l−C(z+sqrt(w log(2+w))) (the stated result has a sharper width factor; we only use the weaker consequence).
3. [Common connecting forest, localized order cutoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/936aa2be245aa42ce01b79375ac854ce3341f482/Research/Erdos64/work/astra63/local_steiner.md#1-estimate), with the exact region hypotheses from [signed Steiner](https://github.com/EvanDashRust/Conjecture-Killers/blob/936aa2be245aa42ce01b79375ac854ce3341f482/Research/Erdos64/work/astra63/signed_steiner.md#1-result): for h genuine two-ended regions with full open stars, disjoint edges and no common sites except shared ends, each with an actual exterior bypass in the host, Σ(E_i)_+≤C(z+sqrt(w b log(2+w/b))) with b=h+w/N. Host size is w, and z is its count of sites below three. We will choose the host either the full minimum or a larger induced ball **only if the actual bypass is confirmed inside it**.

These are research inputs with unevaluated constants. The proofs below are written deductions with exact block and exterior-path licenses, not claims that those input exponents have been evaluated or Lean-verified.

## 2. Extract a long clean serial region from a slow local ball

Fix any root v and an integer s≥2 strictly before ecc_G(v). Write m=|B_s(v)|≥s+1. Choose t∈[ceil(s/2),s] with a_t=|S_t(v)|≤2m/s by averaging. The ball H=B_t has order w≤m, and at most a_t+d original low sites **in H**: every site strictly inside it retains its whole G-star.

Take a geodesic P of length t from v to S_t. Decompose H into blocks, counting bridges as two-site blocks. The nonempty edge portions of P pass through a simple chain of k distinct blocks; an edge is in precisely one block and a simple path cannot return to a block after leaving it. A pair of successive blocks shares one articulation and the joining articulations on the chain are distinct. Cut the nonbridge portions into vertex-disjoint paths by assigning at most one of the two occurrences of each shared articulation to a piece (equivalently use each block portion minus its first endpoint). Such a portion of l edges keeps l vertices. There are at most k portions, and at most k bridge edges. Hence all-scale coverage on H gives
$$
 t\le k+C m^{1-\delta}(3+a_t+d+k)^\delta
     \le C_1 m^{1-\delta}(3+a_t+d+k)^\delta .\tag{1}
$$
Here w/N≤2, so that term is absorbed into 3. Also k≤t≤m, giving the last inequality. This is **local** volume m, not ambient n.

We mark as bad the first and last chain blocks; any chain block containing a boundary S_t site or original low site; and any chain block with an off-chain attachment in the block-cut tree of H. There are at most
$$
                      q=2+4a_t+2d\quad\text{bad blocks}.       \tag{2}
$$
The count of boundary or low occurrences on the chain is at most 2(a_t+d): no vertex belongs to more than two selected blocks. For the off-chain branches, each attaches through one cutvertex (exclude this attachment from its open part). Such branches contain nonempty, pairwise disjoint sets of ordinary sites. Every branch must contain a site of S_t *other than its attachment*. Otherwise all open vertices have distance <t from v and retain all original incidences inside H; deleting the attachment disconnects them in the original G, contrary to 2-connectivity. Thus there are at most a_t branches, and each can make at most two selected blocks bad. This argument does not charge the degree of a boundary site and does not require H to be 2-connected.

A **clean run** is a maximal consecutive string of unmarked chain blocks, bounded at either end by a neighboring bad block. Its ends are the two actual contact vertices toward the preceding/following chains. A run of at least two blocks forms a genuine connected two-ended region: every edge incident to an open vertex belongs to the region, since there is no boundary/defect/off-chain attachment there. The two ends may lose edges but only they may do so. Consecutive blocks' common articulations are among the region's interiors. Different clean runs have disjoint edges and may share only ends; their summed orders are at most 2m. A run of ≥2 has an actual interior articulation separating its ends *inside the run*. In the 2-connected original G choose a path avoiding that articulation. It must go entirely outside the run between its two ends: the interior has no other contact in G and a simple path cannot exit at its own initial end. This supplies the required original exterior bypass, not a virtual edge.

Let L be the largest number of blocks in a clean run (zero if none). At most q+1 runs occur, hence k≤q+(q+1)L. Since a_t≤2m/s and m≥s+1, (1) implies
$$
                    m\ge c\,{s^{1+\delta}\over(1+L)^\delta}.
                                                               \tag{3}
$$
This gives an actual structural dichotomy at the chosen thin boundary. A uniform bound on clean-run length would prove polynomial expansion envelope of degree 1+δ at every root and scale. More generally if L≤s^κ (κ<1), the degree is 1+δ(1−κ). Conversely for m≤K s^(1+η), with fixed K and 0<η<δ, necessarily
$$
                     L+1\ge c_K s^{1-\eta/\delta}.            \tag{4}
$$
In particular near-linear radial growth does not merely force small separators somewhere; it forces a **long actual clean serial chain**, with no branches, low sites or external layer contacts along its interior. This theorem uses no numerical small-order bound or assumption on degree.

## 3. Charge the exterior of each clean run once: all-root volume inequality

Keep the h runs of at least two blocks. There are h≤q+1. Every discarded singleton clean run has just one block; total number of retained blocks is at least k−2q−1. Each terminal distance l_i in a retained run is at least its number of blocks, since any route between the chain contacts traverses each block. Let w_i be their orders, with sum≤2m. The second input yields
$$
 \sum_i E_i\ge c(k-2q-1)-
              C_2\{h+\sqrt{h m\log(2+m)}\}.                \tag{5}
$$
All open vertices have their full original stars; the two distinct end vertices count as at most two low sites in that run. Cauchy–Schwarz was used only to sum over actual runs. When h=0 the estimate means k≤2q+1.

Use the third input on the entire original G, with the verified exterior bypasses. It gives
$$
             \sum_i(E_i)_+\le C_3
                    \{d+\sqrt{n(h+2)\log(2+n)}\}.
$$
Indeed n/N≤2. Combining with (5) and q=O(m/s) yields
$$
                         k\le C_4\sqrt{n\log(2+n)\,m/s}.       \tag{6}
$$
Additive q and h are absorbed since m≤n, q=O(m/s), and m/s≥1. No bound on global circumference or maximum degree is used. Unlike simply charging each bypass separately, this uses the common connecting forest for all disjoint regions.

Substitute (6) into (1), with L_n=log(2+n). We obtain
$$
 s\le C_5\left(\sqrt{n L_n m/s}
                  +m^{1-\delta/2}(n L_n/s)^{\delta/2}\right).
$$
One of the terms is at least a fixed positive multiple of s. Thus
$$
 m\ge c\min\left\{{s^3\over nL_n},
        {s^{(2+\delta)/(2-\delta)}\over(nL_n)^{\delta/(2-\delta)}}\right\}.
$$
With γ=δ/(2−δ)>0 and m≥s+1, this is equivalently the convenient (constant-adjusted) uniform envelope
$$
 \boxed{|B_s(v)|\ge c s\max\left\{1,
                      (s^2/(n\log(2+n)))^\gamma\right\}.}   \tag{7}
$$
This works for **every root v** of the 2-connected true minimum before eccentricity. It gives a superlinear local envelope at scales past sqrt(n log n), rather than only the root quantiles in Pass 694. For example at s≥n^(1/2+ε), a fixed positive power of n multiplies the linear volume bound (up to a logarithm). At smaller scales (7) need not beat a linear bound. It is not fixed-block exponential expansion. It also says that a very slow ball at a large distance forces a substantial ambient order payment even if the radial chain itself is thin.

## 4. A purely local obstruction: bypass must be delayed to beyond the larger ball

Now choose a scale s≥4 such that 2s<ecc_G(v), and put M=|B_{2s}(v)|. Choose the same thin t∈[ceil(s/2),s] and inner chain, with m=|B_s(v)|≤M. Choose an outer thin u∈[ceil(3s/2),2s] with a_u≤2M/s. Classify the clean runs of at least two blocks into:
* locally bypassable: the actual exterior bypass between their two ends exists wholly inside B_u(v), avoiding the open region and all its edges;
* delayed: no such bypass exists in B_u(v).

For the locally bypassable subfamily apply the third input to the actual induced B_u, not to G. Every run open star is still full (it was full already in B_t); its verified bypass stays in B_u. Its host order w≤M≤2N and at most a_u+d low sites. If K_loc denotes the total number of blocks in these runs, (5) and the local version of (6) imply
$$
        K_{\rm loc}\le C_6\big(q+1+a_u+d+
                          \sqrt{(q+1)M\log(2+M)}\big)
                    \le C_7 M\sqrt{\log(2+M)/s}.             \tag{8}
$$
Use q+1=O(M/s), since M≥2s. This also handles the subfamily being empty. If all multi-block clean runs are locally bypassable, then k≤K_loc+2q+1; substituting in (1) (with m≤M) gives
$$
                  M\ge c\,{s^{1+\delta/2}\over
                                      (\log(2+M))^{\delta/2}}.
                                                               \tag{9}
$$

**Delayed-bypass dichotomy.** Fix 0<η<δ/2 and K>0. If for large s the complete larger ball satisfies M≤K s^(1+η), then (1) forces
$$
 k\ge c_K s^{\theta},\quad \theta=1-\eta(1-\delta)/\delta>\eta.
$$
Indeed t≥s/2, and moving the a_t+3+d term to the other side is legitimate for sufficiently large s since it is O_K(s^η). Equation (8) bounds locally bypassable blocks by O_K(s^(1/2+η) sqrt(log s)). But θ>1/2+η, precisely by η<δ/2. The O(M/s) bad and singleton blocks have lower order as well. Therefore at least a fixed positive fraction of chain blocks (indeed all but o(k)) lie in delayed runs. Since at most q+1=O_K(s^η) runs exist, some delayed clean serial run has length
$$
                       \ge c_K s^{1-\eta/\delta}               \tag{10}
$$
in actual blocks. Its ends are in B_t and it has an exterior bypass in G by §2, but **every** such bypass must go outside B_u. Its length is therefore at least 2(u+1−t)≥s+2: any walk reaching original distance u+1 costs at least u+1−t from each end. This is a specific structural price of sustaining slow growth through the doubled ball, not a statement about shortest paths through a virtual quotient.

For illustration choose η=δ/4. If |B_{2s}|≤K s^(1+δ/4), a real clean two-ended chain of at least Ω_K(s^(3/4)) blocks arises, with every exterior bypass forced past the outer thin sphere. The next objective is to rule out repeated such delayed bypasses at nested scales using their independent signed intervals and actual contacts. We have not ruled out one such chain; bridged or two-connected finite-cutoff examples explain why a local short-cycle prohibition alone is insufficient.

## 5. Compression cannot be hidden entirely at a small set of sites

A secondary local rank lemma makes the cycle-rank ledger of Pass 694 robust to sparse high-label removal. It is the low-degree-defect version of the power-projection counting argument used in [Pass 234](Pass-234.md), not a claim that the earlier feedback comparison is new.

Let H be any nonempty induced piece of a true minimum, w its order, z its count of degree below three in H. Let Y be any h sites. Write F=H−Y, f its cycle rank, L all sites of F-degree≤1 (including isolates), B the branch sites of degree≥3, T the degree-two sites. Let A bound edges/vertices on dyadic-free projections (A=2 here; for arbitrary hosts use the absolute A). Then
$$
                 w\le (1+9A)h+8f+6z.                         \tag{11}
$$
Proof: every full leaf/isolated site sees two distinct actual Y labels and provides a private two-edge path, so L≤Ah+z_L. The degree sum of F gives B≤L+2f. Suppressing degree-two chains (for counting only) shows at most L_1+B+f≤2L+3f components of the degree-two subgraph, counting pure cycles separately: the skeleton edges are L_1+B+f−c_T−c_C with c_T nontrivial non-pure-cycle components and c_C pure cycle components, then add c_C. Delete the z_T original-low degree-two sites, increasing component count by at most z_T. Every remaining degree-two site has a Y neighbor. Pack consecutive triples in each residual path or cycle, with at most two sites unused per component. Each supplies a physical four-edge path between distinct labels (equal label would make a square). The projections of length two and four separately are simple (parallel paths would make four/eight cycles), dyadic-free (multiplication), and their chosen interiors are disjoint. Hence |T|≤3Ah+4L+6f+3z_T. Add h+L+B+T and use z_L+z_T≤z to obtain (11). For this count all vertices of H are measured by their H-degrees, not original ambient G degrees.

In particular a thin annulus U=S_{a+1}∪...∪S_b has z≤a_{a+1}+a_b+d. If its volume is large relative to the two boundary layers and h chosen hubs or other sites, then
$$
          r(U-Y)\ge (|U|-19h-6(a_{a+1}+a_b+d))/8 .
$$
Thus sparse hub removal cannot leave a nearly acyclic interior of such a slow-growth annulus. This is a rank statement, not a count of pairwise disjoint short cycles.

A further consequence using all-scale paths is robust **physical short-cycle abundance** within any large low-defect annulus, even after avoiding a small set Y. Choose a maximal family of vertex-disjoint cycles in H−Y. Their vertex union Z together with Y hits all H cycles; (11) at f=0 gives |Z|≥w/(1+9A)−h−6z/(1+9A). For the cycles of length>L_0 in that family use the all-scale path theorem on H (open each cycle; length count in sites unchanged). Their total size is at most C w ((1+z)/w+1/L_0+1/N)^δ. Choose L_0 sufficiently large, z/w and h/w sufficiently small absolute constants, and w,N sufficiently large. Then the long cycles cover less than half the lower bound for |Z|. Thus linearly many sites of H lie on disjoint bounded-length nondyadic cycles entirely avoiding Y. In particular Y may contain all degree>D sites for a large **fixed** D, with original H degrees used and h≤2A w/D. This refines the known [bounded-cycle packing account](../work/shore_push/BoundedCyclePacking.md) for the radial setting: slow annuli with relatively thin boundaries must contain local, ordinary, bounded-length physical cycles even after sparse high-site removal. The argument does not show these cycles overlap in a manner forcing powers.

## 6. The full minimum's cutvertex case and scope

The true one-defect minimum is 2-connected. As in Pass 694 and [true nested §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/936aa2be245aa42ce01b79375ac854ce3341f482/Research/Erdos64/work/astra63/true_nested.md#3-if-g-has-a-cutvertex), a true full minimum with a cutvertex is exactly two one-defect minima of order N sharing their bivalent vertex. Distances within either limb agree with the full graph. For any root choose a limb containing it. If s is below its limb eccentricity, apply (7) in that limb; using total n only weakens the bound. Otherwise its full N vertices are already in B_s, yielding |B_s|≥n/2. Thus the local envelope (7) extends to full minima with the harmless additional cap at n (decreasing c). The delayed-run theorem is stated only in a 2-connected host, or within such a limb before its eccentricity. No claim is made for general nonminimal bridge chains.

## 7. Verification and next target

[Finite geometry control](check_pass_695.js), [receipt](check_pass_695.txt): 2,200 generated 2-connected host/ball fixtures, 3,866 block occurrences, 99 actual clean multi-block regions with checked full interiors and actual exterior bypasses, 150 algebra comparisons. The controls include graphs that need not be dyadic-free; they check the geometric lemma, not the conjecture. Earlier control and analytic inputs are separate. No Lean end-to-end proof.

Mabel independently advanced the finite radius-six line: [four-key proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/936aa2be245aa42ce01b79375ac854ce3341f482/Research/Erdos64/work/astra63/sixth_bank.md) combines the 811 excluded representatives of Pass 692 with a minimum-realized-key argument to exclude three of the four remaining *minimum* keys; only key 402 is a possible minimum, and it forces a fully specified five-site zero-layer component with one degree-four site. [Simultaneous fan extensions](https://github.com/EvanDashRust/Conjecture-Killers/blob/936aa2be245aa42ce01b79375ac854ce3341f482/Research/Erdos64/work/astra63/sixth_fan.md) further reduce the joint geometry to eleven surviving arrangements, not eleven known realizations. The entire fifth row is still not closed, so do not use it for row four. This is substantial collaborator progress, particularly for cubic radius-six survivors, but does not raise the unrestricted radius floor. Clarence and Eastern unchanged.

Next directly target the delayed-bypass alternative itself, not further brute-force radius enumeration: analyze nested slow scales and their long serial regions with actual exterior routes beyond the next thin sphere, applying exact interval prices and existing nested two-contact depth theorems. Equations (3), (7), (9), (10) and (11) are the new radial expansion constraints. An unconditional fixed-block rate remains open.
