# Pass 748 — direct all-bare reduction for the expansion obstruction; extend the order guard

1 January 2027 UTC. **OPEN.** This is a simplification and extension of Passes 745–747, not an additional dyadic-cycle exclusion in the unrestricted problem. For a real unweighted graph we can use Mabel's original bare-expander theorem **directly**, with no contact skeleton at all. For the constant-expander obstruction we also do not need the new odd-prime-factor refinement of Pass 744: the original common divisor greater than two is already sufficient. This reduces the proof dependencies of the radial separator theorem substantially and extends its order-comparison licence to the ordinary minimum (order at most 2N−1), including regions of order above N.

## 1. Direct all-bare application

Let N be the one-defect minimum, possibly infinite, and let U be any finite simple dyadic-free graph of order u≤2N. In particular U may be any actual induced region of an ordinary order minimum, since the two minima compare as N≤n≤2N−1 in [terminal_comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md#exact-reduction). We impose only the ordinary expansion hypothesis α up to half its order, with 0<α≤1 and α^{-1} polylogarithmic in u along the growing-order regime.

Give **every edge its bare price one**. Every simple logical cycle is now simply an actual cycle of U, so the exact physical-price avoidance condition is automatic. There are no nonbare menu or occupied-price-range conditions to verify. Set
$$
                   t=\lceil\max\{2,(\log u)^4,1/\alpha\}\rceil.
$$
It is polylogarithmic in u, with t^300≤u for sufficiently large u. Apply the original written [bare_expander_core theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/bare_expander_core.md#1-result) of Mabel, with its [weighted_core_cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/weighted_core_cut.md#1-theorem) and protected-route dependencies. This yields an actual vertex set D⊂U of order at most t^145, and J_0=U−D of expansion at least 1/(4t). Its robust-to-robust simple path lengths are multiples of the common divisor
$$
                 d=g/\gcd(2,g)\ge2.
$$
Here g>2 is the original divisor; no assumption that d is odd is made. The theorem has no relative order assumption involving N in this all-bare application.

We need a better expansion constant than 1/(4t) for the distance accounting. Prune the actual original U after deleting D to threshold α/2, by [expander_entrances §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/expander_entrances.md#2-two-elementary-expansion-facts). If D is empty pad it for this pruning by one arbitrary original site, while retaining the original J_0 as reference. Write K for all deleted actual vertices, J=U−K, β=α/2. The ordinary vertex-boundary pruning proof gives
$$
                1\le |K|=O(t^{146}),\quad |J|=u-o(u),\quad
                              \operatorname{exp}(J)\ge\beta.
$$
The first-crossing budget O(t²(|D|+1)) is o(u); arbitrary incidence mass at D is irrelevant. J is an induced subgraph of the original J_0.

**Robust nesting directly on actual graphs.** Take a site robust in J, and delete any at most two other sites of J_0. The intersection with J deletes at most two other sites. In J before these deletions, expansion β implies that the surviving giant has order at least |J|−O(1/β)=u−o(u); by robustness it contains the chosen site. This same component sits in the giant of J_0 after the indicated deletion, since its order is more than |J_0|/2. Hence the chosen site is robust in J_0. Every simple path in J between distinct robust sites is already an actual J_0 path between distinct J_0-robust sites, and so
$$
                        d\mid \text{its length}.             \tag{1}
$$
This proof bypasses all contact-skeleton constructions and all questions of high-degree shared body labels. It shows directly why the weaker expansion of the initial bare theorem can be improved for the subsequent physical accounting without losing its path divisibility.

## 2. Only one low site per small side is needed

The maximal connected small-side decomposition of J is the graph-theoretic part of [pocket_torso §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/pocket_torso.md#2-separate-all-small-sides-at-once). Each nonrobust site lies in a maximal side, with one or two robust exterior labels, order at most 2/β. Different sides are disjoint and nonadjacent. By (1) no two robust sites are adjacent. For sufficiently large u, the order of any side plus two is O(1/α)=polylog(u)<N, using u≤2N. Thus all small-side degree comparisons below are licensed even when the whole region U has order larger than N.

Every one-exit side contains a site of J-degree below three: otherwise restore its exterior vertex and prune it if a leaf to obtain a smaller one-defect witness.

Every two-exit side contains such a site too. Suppose all its interiors have J-degree ≥3. Retain the side and its two actual poles x,y with all side-incidences (omit a pole-pole edge). Trim a degree-one pole, if present, promoting its unique actual neighbor to a new pole. A newly promoted interior vertex has degree at least two after loss of this one leaf. The only possible collision is that both leaf poles have the same neighbor a. In that case remove both leaves; only a can be deficient, and since its original side degree was at least three, its remaining degree is at least one. Pruning it if a leaf again creates a smaller one-defect graph. This case is therefore impossible, **without needing to forbid a length-two path by odd divisibility**.

With distinct trimmed poles of degree at least two and full-degree other sites, Mabel's [terminal gcd-one comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md#no-fixed-congruence-for-terminal-lengths) holds. Restoring the fixed shaved leads preserves the differences of the actual pole-path prices. They have gcd one, contrary to (1), since all original pole-path lengths in J are multiples of d≥2. This proves the one-loss statement. Pass 745's stronger two-deficit charge needs the odd divisor or further argument and is not invoked here.

## 3. The actual radius bill and broader separator consequence

Let L⊂U be the set of U-degree<3 sites, m=|L|, and put S=L∪K. Each maximal side in J contains a deficient site w by §2. Its distance in the actual U to S is at most one: either w was already low or one of its U-neighbors lies in K. All other sites of that side are within its order minus one edges of w, and each robust site is adjacent to some side (J connected and robust labels independent). Therefore
$$
           \max_{v\in U}\operatorname{dist}_U(v,S)
                  \le R=\lceil2/\beta\rceil+1
                       =\lceil4/\alpha\rceil+1.             \tag{2}
$$
Every site of U\S has degree ≥3 in U itself. Use [radius_N](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/radius_N.md#theorem) with the actual partition U\S,S and constants C_R,k_R. If N>k_R, all its required finite tests pass. If N≤k_R, use u≤2N≤2k_R and S≠∅. With \(C''_R=\max(1+C_R,2k_R,1)\), obtain
$$
                       \boxed{u\le C''_R(m+|K|).}             \tag{3}
$$
This is the direct proof of the Pass 746 obstruction with an earlier, strictly smaller bundle of dependencies, the improved deletion budget O(t^146), and the extended order guard. In particular for any fixed α_0>0, sufficiently large U of expansion at least α_0 must have a positive fraction of U-degree<3 sites, regardless of ambient cut incidence or maximum degree. It uses no embedded-loss localization, no contact forest, no three-edge terminal margin, no strengthened odd divisor, and no minimum exposure qualification. One should use this route for the separator theorem rather than unnecessarily relying on Passes 742–745.

The **controlled binary split of Pass 747** now also holds for ambient graphs G of order at most 2N, instead of only below N or the one-defect minimum at equality. Its cut licence is supplied by (3). For clarity check the only other strict order comparison in its split proof: if an accepted candidate small side A with zero exterior labels has order <M and no inherited marks, it has every full G-star in A and minimum degree three. Our initial region threshold may be chosen ≥4M, and the ambient order bound implies N≥|W|/2≥2M. Thus |A|<M<N, so it is a smaller witness. All later finite-radius far-bank comparisons follow by the same k_r dichotomy as here, increasing C'_r to C''_r to allow the factor two in order. The separator decomposition does not rely on strict order comparison for a large child, except for (3), which has already been extended.

Therefore the recursive, fixed-depth separated physical banks of Pass 747 hold in a hypothetical sufficiently large **ordinary minimum itself**, including the case where it has a cutvertex, rather than only for eligible one-defect-size induced regions. The constants and depths remain unevaluated; the bank sizes are not asserted to grow by a uniform factor at successive metric scales.

## 4. Simplified route to the minimum-exposure result

If we additionally use the new odd-factor improvement [Pass 744](Pass-744.md), its initial all-bare input can also be U directly. After the same actual pruning, every robust-to-robust physical path is divisible by an odd prime, by exactly the nesting proof in §1. In this situation Pass 745's two-deficit local link law holds as written. The minimum-exposure contradiction in Pass 745 §4 follows using Mabel's pocket_torso theorem on an actual G of order at most N (the order restriction of that theorem is unchanged). There is no need to prove the contact-forest robustness transfer to obtain it, and no need to count shared terminal labels. The earlier contact-forest results remain useful for graph structure and exact price assembly, but are not logically necessary for these particular deductions.

## 5. Controls and open issue

The [checker](check_pass_748.js) and [receipt](check_pass_748.txt) exercise actual robustness nesting in synthetic induced subgraphs (68 successful nesting instances, 17,075 giant tests and 1,299 surviving robust labels), plus 3,392 distinct clean-pole trims and 47 common-root collisions resulting in a smaller one-defect-type graph. They are not admissible dyadic-free graph censuses, and Mabel's radius, terminal and bare-expander results remain written inputs, not an independent Lean proof.

The main consequence is now on the **actual ordinary minimum with no maximum-degree hypothesis**: it has weak relative vertex cuts and arbitrarily many separated real full-star banks at predetermined finite depths and radii, unless its order is bounded by the unevaluated large-order thresholds. This is structural information on all actual vertices, not an artificial weighted host. It does not yet control the shared exterior returns or relate the arbitrary depth in Pass 747 quantitatively to the original graph's radius. The unrestricted radius floor remains six, the radius-six residual case remains open, and no global ceiling, counterexample or unrestricted proof has been found.