# Pass 808 — local superlinear envelope and a finite-test delayed-return reserve in thin balls

**Status: written deductions from the finite-test weak path bounds of Passes 804/806 and explicit finite terminal comparisons.** We extend Pass 807 from the whole true minimum to connected physical regions with few original low sites and blocks. More pointedly, a thin ball at **any** root forces a genuine long serial block chain and long exterior return, with a linear consecutive terminal-length interval on the chain itself. We do not need the audited but still nonuniform signed-distance or power-saving estimates. This gives a concrete obstruction to sustained near-linear growth, rather than merely a density or vertex census. The unrestricted problem remains open.

## 1. Uniform local weak path input

Let W be any connected finite simple dyadic-free graph of order w≤2N; ℓ counts the W-degree-below-three sites and b counts its actual blocks (bridges included, singleton zero). For every γ>0, Pass 804/806 gives the following for arbitrary disjoint actual paths, even if they meet several original blocks:
\[
          \sum_i |V(P_i)|\le \gamma w+C_\gamma(1+\ell+b+m).
          \tag{1}
\]
Indeed split the paths at the original block transitions, at most b, discard bridge visits and singleton exceptions at cost O(b+m), and apply Pass 806's weak path-mass estimate inside W to the remaining block-contained paths, reducing γ at the outset. The term w/N is at most two. The constants come from the explicit finite tests in no_lines and the finite margin/gcd comparisons. They do not rely on the disputed multiplicative slope or global power rate. We continue to treat no_lines as a separately cited written proof, not as an independently Lean-certified input.

## 2. Local variable-radius theorem with genuine block/degree losses

Put \(\rho=(1+\ell+b)/w\). For every 0<λ<1 and fixed multiplier A≥1 there exist absolute R and ρ_0>0 such that, if \(\rho\le\rho_0\), at most λw vertices v of W have **any** completed intrinsic radius t≥R with
\[
             |B^W_t(v)|\le A(t+1).
\]
Here intrinsic distances are actual distances in W, not distances through outside shortcuts.

Use the same decreasing-radius inner-ball packing as Pass 807, inside W: choose a witnessed t at each bad root, choose disjoint balls of radius floor(t/2) greedily, cover all bad centers by the corresponding full bad balls, and take disjoint actual geodesics of order S in the chosen inner balls. As before \(|\mathrm{Bad}|\le2AS\) and \(m\le2S/R\). Equation (1) gives, for \(R\ge4C_\gamma\),
\[
 S\le2\gamma w+2C_\gamma(1+\ell+b).
\]
Take \(\gamma\le\lambda/(8A)\) and \(\rho_0\le\lambda/(8A C_\gamma)\). This proves the assertion without any upper bound on the ambient host's order or degree.

As in Pass 807, let \(A_j=2^j,\lambda_j=\lambda2^{-j}\) and choose increasing thresholds R_j and decreasing \(\rho_j\downarrow0\) for these assertions. Define
\[
 F_\lambda(t,\rho)=
  \max(\{1\}\cup\{2^j:t\ge R_j,\ \rho\le\rho_j\}).
\]
Then at least \((1-\lambda)w\) roots in W obey
\[
      \boxed{|B^W_t(v)|\ge(t+1)F_\lambda(t,\rho)}
\]
at **every** completed intrinsic radius t. The events involve all large radii at once and their fractions are summable over j, not over individual radii. The multiplier tends to infinity whenever t tends to infinity and ρ tends to zero jointly. No numerical rate is claimed.

This is a genuinely local volume constraint: in the Pass 806 sparse-separator bank, total ℓ_i and number of regions are covered by z_*, and total b_i is bounded by \(\gamma n+C_\gamma(1+z_*)\). Thus by taking the boundary fraction sufficiently small and then the ambient order sufficiently large, all but an arbitrarily small fraction of private volume is in regions with ρ_i≤any prescribed ρ_0. In these regions almost all roots obey the local superlinear condition at every eligible scale. The statement requires the actual bank hypotheses; it does not assert that all regions have small ρ or that a private region's intrinsic and ambient metrics always coincide. The intrinsic ball is contained in the ambient one. For radii smaller than distance to the exposed set, no path can leave the region, so those balls agree exactly.

## 3. Any large near-linear ball forces a long delayed clean chain

Here the host H is the actual 2-connected true minimum of order n≤2N with at most one original low site. No maximum-degree or bipartiteness assumption is made.

**Theorem.** Fix A≥1. There are absolute constants R_0(A),c_A>0 such that for any root v and completed radius R≥R_0(A) with
\[
                 |B_R(v)|\le A(R+1),                         \tag{2}
\]
there exist radii b,c and a genuine full-star two-ended chain Q inside B_b(v) satisfying:
- \(R/4\le b\le R/2,\quad 3R/4\le c\le7R/8\);
- the chain has at least \(c_A R\) actual blocks, bridges included;
- it has a real exterior bypass in H, but **none contained in B_c(v)**;
- every real exterior bypass therefore has length at least \(2(c+1-b)\), in particular ≥R/2.

All constants depend on A and the separate finite-test path theorem, not on H or N.

### Adaptive cuts and local block count

By averaging over the indicated radius intervals choose integer b,c with both \(|S_b(v)|,|S_c(v)|\le32A\) for sufficiently large R. Both balls are proper, since c<R≤ecc(v). Put W=B_b(v), W'=B_c(v). The only sites that can lose their original stars in either ball are on the last sphere. Each local original low count is therefore at most 32A+1. The order w=|W| is at least b+1 and at most \(5A(b+1)\); w'≤A(R+1).

Take an actual v-to-sphere-b geodesic inside W, of b+1 sites. Apply (1) locally to this one path, with \(m=1\) and \(\gamma=1/(20A)\). It gives
\[
 b+1\le (b+1)/4+C_A(1+b_W),
\]
where b_W is the actual number of original blocks of W and C_A is absolute depending on A. Thus for all sufficiently large R, \(b_W\ge c'_A R\). This direct argument avoids assuming an unverified polynomial local path bound. Equivalently the local envelope of §2 rules out a near-linear ball with both small local defect fraction and small block fraction.

### Many blocks have genuinely delayed outside returns

Mark the exposed last sphere of W and any original low site. There are O(A) real marks. Use the literal block-chain construction of Passes 794 and 806: every block center and cutvertex lies in the tree hull of those marks by 2-connectivity of H; special centers and singleton chains cost O(A) blocks; the remaining O(A) multi-block chains have private open interiors, full original H-stars at interior sites, actual distinct ends, and an actual exterior bypass in H. They contain all but O(A) of the b_W blocks. This construction is a finite block-tree decomposition, not a signed cost or power-saving theorem.

Call such a chain active if it has a genuine exterior bypass wholly inside W' (avoiding its open interiors and edges), and delayed otherwise. For each active chain choose a physical terminal path through every block and choose one such exterior bypass. Their union is a simple physical cycle in W', so the end-trimmed terminal path lies wholly within one actual nonbridge block of W'. Across active chains the end-trimmed paths are vertex-disjoint. Each covers at least the chain's block count minus one actual site. There are O(A) such paths.

Apply Pass 806's uniform weak **block-contained** path theorem in W', using its actual low count O(A), path count O(A), w'≤A(R+1) and w'/N≤2. For any fixed γ'>0, the number of active blocks is at most
\[
                    \gamma' A(R+1)+C_{\gamma',A}.
\]
Take γ' sufficiently small in terms of c'_A/A and increase R_0(A) to absorb the fixed error. At least a fixed positive fraction of all b_W blocks are therefore in **delayed** chains. Since there are O(A) chains, one contains at least \(c_A R\) blocks.

Each actual exterior bypass of that chain must have a vertex at depth at least c+1, whereas the two ends have depths at most b. Any physical path from the ends through that vertex has length at least \(2(c+1-b)\), by the Lipschitz property of ordinary root distance. The chain's bypass exists in H by the physical 2-connectivity argument of Pass 794, but no claim is made that different hypothetical bypasses can be used simultaneously.

## 4. A large literal consecutive terminal menu on the delayed chain

For the chain Q just obtained, further enlarge R_0(A) if necessary. Then Q has a simple terminal-path menu containing a full interval of at least \(c''_A R\) consecutive lengths **on one actual chain**, with its two original ends fixed.

Let k be its block count. Internal sites retain full H-stars, and original low sites were marked and excluded from the open chain. Two consecutive bridges cannot share an internal joint, since such a joint would be bivalent. Thus at least (k−1)/2 blocks are nonbridges. Their total order is at most 2|W|≤2A(R+1). Since k≥c_A R, choose a fixed order cutoff K_A sufficiently large that at least \(c_A R/4\) nonbridge blocks have order ≤K_A (discard large blocks by their total order). These blocks are strictly below N for sufficiently large R because R+1≤n≤2N. Within each of these ordinary nonbridge blocks the two chain contacts have degree at least two and all other sites are full. If one contact were high, the block would itself be a smaller one-defect witness. Its two contacts are bivalent.

Use the separate finite [unit passage theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/unit_passage.md#two-terminal-consequence) in each such block: its two contacts have two actual path choices differing by exactly one. This is the local strict-sub-N comparison, not a uniform multiplicative margin. Choices in distinct original blocks of a serial chain concatenate freely; adjoining consecutive blocks share only their actual articulation. Hold all other passages fixed. With L≥c_A R/4 such independent unit options, the total menu contains an interval [a,a+L], with a+L≤|Q|−1≤A(R+1). Every length in the interval is realized by an actual simple terminal path in Q, not a collection of separate unattainable maxima.

For any actual exterior bypass of length p, the cycle lengths \([p+a,p+a+L]\) are all attained by simple physical cycles (each uses the same bypass, one terminal-path choice, disjoint open interiors). They must avoid every power of two. Hence an almost linearly sized ball carries **a forced linear-width consecutive reserve together with a return delayed by a linear radial gap**. Further interaction of these reserves is the next target; one cannot presume that a bypass's length is small enough or suitably placed for the interval to hit a power.

## 5. What this gains

The user requested mathematically rigorous general radius pressure, not vertex-order brute force. The theorem above holds at **every root** and at every sufficiently large completed near-linear ball of a fixed multiplier A, with arbitrary degree, and certifies concrete structural material that must be present. It does not require the thin ball to cover a fixed fraction of its ambient host. The conditional polynomial radial bounds remain qualified after Pass 804; (2) and the delayed-chain reserve use only the recovered qualitative finite-test path bounds plus finite below-N unit comparison. They do not guarantee multiplication by a fixed factor over a fixed number of layers or an unrestricted absolute vertex ceiling. The numerical radius floor remains six.

Geometry checks: 337 actual connected synthetic hosts, 61,842 vertices, 337 adaptive nested balls, 328 private chains containing 3,859 original physical blocks, 328 actual exterior bypasses, six literal active cycles, 322 delayed chains, all checked for disjoint interiors/full stars and actual depth-gap length. Fixtures are not claimed dyadic-free; the checker tests the geometry, not the one-defect path theorem. Replay check_pass_808.js. No external executable script or Lean proof claimed.
