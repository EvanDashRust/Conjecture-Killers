# Pass 696 — quadratic activation and the amortized cost of radial stalls

1 January 2027 UTC. **Unrestricted Erdős #64 remains OPEN.** The primary objective is guaranteed radial expansion in a true minimum. This pass combines Mabel's new thin-ball weighted-tree theorem with the actual-bypass localization of Pass 695 and the intrinsic-distance estimate after deletion. It gives a new **conditional amplification with an explicit exponent:** a sufficiently large thin ball obliges an enclosing ball at the scale when its delayed chains first all acquire exterior bypasses to have volume at least a constant times its radius to the power (8/7), up to a logarithm. There is also a quadratic activation cost and a variable-width amortized budget for slow radial intervals. These are not uniform doubling by a fixed number of layers. Constants and the initial thin exponent remain unevaluated, so no new numerical vertex floor is asserted.

## 1. Mabel's new input and its scope

Use [thin balls §§1–4 at 1235a241](https://github.com/EvanDashRust/Conjecture-Killers/blob/1235a24164ede20a6a372b8039b1b2fe6b091dc0/Research/Erdos64/work/astra63/thin_balls.md). In a true minimum let n be order and N the least enlarged one-defect order. We first work in a 2-connected such host, n≤2N and at most one low site. Here "thin" at radius r means (m=|B_r(x)|\le K r^{1+\epsilon}) for a fixed K and a sufficiently small absolute (0<\epsilon\le1/4). The center must have eccentricity at least r. For all sufficiently large r the argument constructs, entirely inside a thin j-ball with r/2≤j<r:

* a family of genuine two-ended **multi-block serial regions** A_i, with disjoint open parts, shared ends only, all interior incidences retained and actual exterior bypasses in the original host;
* numerical traversal weights 0<w_i≤1 from its marked block tree; for each integer a≥0 the class (2^{-a-1}<w_i\le2^{-a}) is an antichain of total weight at most one;
* with E_i the largest b−2a of any true consecutive terminal price interval [a,b] *inside* A_i,
$$
                 \sum_i w_i(E_i)_+\ge c r.                    \tag{1}
$$
There are O_K(1+m/r) regions. The constant c is absolute after fixing the permitted thin parameters.

This is exactly the weighted region construction in Mabel §§3–4, not a new assumption on arbitrary regions. Independently checked the block-tree license: mark center and thin sphere, prune unmarked branches; an omitted block center would give an actual cutvertex of the ambient graph because its open side has no boundary mark. There are O(m/r) marked or branching incidences. Each multi-block chain has a genuine exterior path by 2-connectivity avoiding its internal joint. The aggregate individual-block and chain circumference charges are o(r) for the chosen small ε (see [block path power §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/1235a24164ede20a6a372b8039b1b2fe6b091dc0/Research/Erdos64/work/astra63/block_path_power.md#3-local-and-aggregated-savings), [linear omission](https://github.com/EvanDashRust/Conjecture-Killers/blob/1235a24164ede20a6a372b8039b1b2fe6b091dc0/Research/Erdos64/work/astra63/linear_omission.md)). Every tree route to a first mark is at least j in physical distance, so the remaining signed excess must pay a linear amount on each route. Adjacent chains in a route are separated by a genuine splitting node; this gives the antichain weights. We retain the original comparison/order qualifications on these written inputs. Numerical weights are not physical walks.

Mabel's resulting global count is at most O(n log(2+r)/r²) disjoint thin r-balls, and the near-quadratic ambient penalty for even one thin ball is already explicit there. The following transfers add locality at the time of **bypass activation** and variable-scale radial-block accounting.

## 2. A local activation curve for signed excess

Fix a thin B_r(v), its A_i,w_i,E_i as above, and an integer u≥r. Call a region activated at u only when there is an actual path between its two ends wholly in B_u(v), avoiding all its interior sites and its edges. The definition does not assume that original exterior bypasses are already available locally, and it does not require different regions' bypasses to be mutually disjoint. Once activated it stays so.

Write m_u=|B_u(v)| and z_u for the number of vertices with degree below three in the actual induced graph B_u. For u<ecc(v) we have z_u≤|S_u(v)|+d, d≤1; for u≥ecc(v), z_u=d. Then
$$
             \sum_{i\;\mathrm{activated\ at}\;u}w_i(E_i)_+
                  \le C\left(z_u+\sqrt{m_u\log(2+m_u)}\right).  \tag{2}
$$
Proof: use the [signed Steiner forest theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/1235a24164ede20a6a372b8039b1b2fe6b091dc0/Research/Erdos64/work/astra63/signed_steiner.md#1-result) with host B_u for just the activated members of each antichain class. All open stars of their regions were already literal full original stars inside B_r, and all required actual exterior paths now exist in this host. The count in class a is at most (2^{a+1}). The monotonicity of (h\log(2+m_u/h)) in h>0, followed by the geometric sum of (2^{-a/2}), gives (2), with the z_u term summed against (2^{-a}). There is no fictitious simultaneous use of exterior paths.

Let (U=\max(r,\max_i u_i)), where u_i is the **first** actual radial scale at which A_i activates. Ignore E_i≤0 in this maximum (they contribute nothing to (1)). It exists and is ≤ecc(v) unless r already equals that eccentricity; ambient exterior paths exist. Put (T=\min(2U,\operatorname{ecc}(v))) and (M=|B_T(v)|). If 2U≤ecc(v), select u∈[U,2U] with |S_u|≤M/U; otherwise use the entire host at u=ecc(v). In that ball all the retained regions have activated. Combine (1)-(2):
$$
             r\le C\left( M/U+1+\sqrt{M\log(2+M)}\right).
$$
Since U≥r, this yields the quadratic-volume activation cost
$$
                           M\ge c\,{r^2\over \log(2+r)}.        \tag{3}
$$
If M≥r² the bound is immediate; otherwise log(2+M)≤2log(2+r) and one of the two nonconstant terms must pay a fixed fraction of r. This is a localized version of the global thin-ball penalty: it must be paid **by the scale when every positive chain contribution is activated**, up to a factor two in radius, even if the whole graph is much larger.

More generally at any u≥r with (M'=|B_{\min(2u,\mathrm{ecc}(v))}|\le c_1 r²/\log(2+r)), for sufficiently small fixed c_1 and large r, at least half the lower bound (1) remains delayed past u. Use a thin outer radius in [u,2u] (or the whole graph if necessary), and monotonicity of activation. Since there are O_K(m/r) original regions, there is an unactivated region with
$$
                         E_i\ge c_K r^2/m\ge c'_K r^{1-\epsilon}.
                                                               \tag{4}
$$
This is a large *actual consecutive menu surplus*, not a mere block-count lower bound. A single high-degree vertex opening many previously blocked paths cannot resolve these weighted obligations while the enclosing volume stays below (3).

## 3. Self-consistency of the final activation scale: explicit polynomial amplification

Use [Mabel excursion cover §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/1235a24164ede20a6a372b8039b1b2fe6b091dc0/Research/Erdos64/work/astra63/excursion_cover.md#1-statement). In a connected dyadic-free host with order ≤2N and z low sites, deleting a vertices and b edges, the intrinsic distance in any surviving component of order w satisfies
$$
 d_{\rm remaining}(s,t)\le C(d_{\rm host}(s,t)+z+b+(a+b)^{1/3}w^{2/3}).
$$
We use only vertex deletions and a pair of ends known actually connected in the complement. This written theorem includes arbitrary high-degree deleted sites.

If U=r, (3) directly forces a nearly quadratic enclosing volume. Otherwise choose a positive region whose first activation radius equals U. Use the thin host B_u of §2, at u≥U, with order ≤M and z≤1+M/U (or the full original host). Delete the **open vertices** of this region; their number is at most m. This removes every edge of the region: a multi-block chain has an internal articulation separating its two ends, so it has no direct edge between them. The ends lie in one remaining component by the already verified exterior bypass in B_U. In the undeleted host their distance is ≤2r, by their paths to v in B_r. Consequently the excursion theorem supplies an actual exterior path within the chosen host of length at most
$$
                      C(2r+1+M/U+m^{1/3}M^{2/3}).
$$
Every vertex of that path has original distance at most r plus its total length from v, because its initial end is within B_r. By **first** activation at U this gives the self-consistency inequality
$$
                 U\le C_2(r+M/U+m^{1/3}M^{2/3}).              \tag{5}
$$
The same inequality is immediate in the U=r case. In particular if U≥2C_2 r then either M≥c U² or M≥c U^(3/2)/sqrt(m). Thus, in that case,
$$
                         M\ge c_K\,{U^{3/2}\over r^{(1+\epsilon)/2}},
                                                               \tag{6}
$$
using thinness (m\le K r^{1+\epsilon}). Combine (3) and (6) by a weighted geometric mean with exponents α=(1+ε)/(5+ε) and 1−α=4/(5+ε). The powers of the initial r cancel; log(2+r)≤log(2+U). If U≤2C_2r, (3) is even stronger. In all cases:
$$
 \boxed{|B_T(v)|\ge c_K\,
          {T^{6/(5+\epsilon)}\over
               (\log(2+T))^{(1+\epsilon)/(5+\epsilon)}}},
 \qquad T=\min(2U,\operatorname{ecc}(v)).                      \tag{7}
$$
In particular, since 0<ε≤1/4,
$$
                      |B_T(v)|\ge c_K\,
                        {T^{8/7}\over(\log(2+T))^{5/21}}.      \tag{8}
$$

This is a **conditional amplification at a specified later scale** with an explicit exponent >1.14, not merely the unknown small exponent in global path coverage. A thin initial ball creates genuine positive signed regions, and the graph pays either a quadratic volume before activation or still more volume when delaying a bypass. This does not imply (8) at every radius, or unconditionally at R. If the original ball was never thin, this construction does not start. The constants and the allowed initial thin exponent are unevaluated, so this is not a numerical bound at R=6.

Two further useful formulations:

* If a fixed slow envelope |B_t|≤K' t^(1+η) is maintained through T, then (3) requires (U\ge c r^{2/(1+\eta)}/(\log(2+r))^{1/(1+\eta)}). But (5) under the same premise implies, for η<1/2, (U\le C_{K'}(r+m^{1/(1-2\eta)})) after absorbing the U^η term for large U. If (1+ε)(1+η)<2(1−2η), equivalently η<(1−ε)/(5+ε), those exponents are incompatible for large r. For example η=1/10 works for every ε≤1/4. Thus a slow profile cannot persist all the way through the actual activation scale. No assertion that activation must occur within any particular scale merely from slow growth *before* that scale.
* The same excursion theorem in the full G gives a crude finite **upper** activation radius
$$
                      U\le C(r+m^{1/3}n^{2/3})
$$
(clipped at eccentricity) for all the regions, by choosing an exterior path after removing each one's open vertices. Thus by the enclosing radius twice that value the quadratic volume cost has been paid. This upper range depends on ambient n, not solely the original r.

For true full minima with a cutvertex, work in either actual one-defect limb containing the root and before its limb eccentricity. Distances within the limb agree with the original graph, and its volume lower bound is also a lower bound on the full graph's corresponding ball. No extension of the activation theorem across arbitrary nonminimum cut chains is asserted.

## 4. An amortized budget for radial stalls of arbitrary widths

Here no activation radius is fixed. Take *any* collection of k pairwise disjoint thin balls of possibly different integer radii r_j with centers of eccentricity≥r_j in a 2-connected true minimum. Fix the same allowed thin exponent and multiplicative threshold K for all of them. Mabel's per-ball construction (1) is independent of other radii. All region families from the different balls are private. Starting each ball with mass one gives for its weight classes the same antichain property; each class over the k balls has total probability at most k and hence at most 2^(a+1)k regions. The signed forest bound in the original host and the weight sum give, exactly as in the equal-radius theorem but without using equality of the radii,
$$
          \boxed{\displaystyle
          \sum_{j=1}^k r_j\le C_K\sqrt{n k\log(2+n/k)}.}      \tag{9}
$$
The same bound applies to any subcollection. Bounded radii can be absorbed since k≤n and k≤sqrt(nk); for a full minimum with its one possible cutvertex transfer each ball to a disjoint subball of radius floor(r/8) in one limb as in [Mabel thin balls §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/1235a24164ede20a6a372b8039b1b2fe6b091dc0/Research/Erdos64/work/astra63/thin_balls.md#2-which-graph-contains-the-balls), then apply and sum the two limb bounds. The radius changes and resulting volume threshold are constant factors.

A second useful form is a variable-radius quadratic budget:
$$
                     \sum_{j=1}^k r_j^2\le C_K n\log^2(2+n). \tag{10}
$$
Proof: within one ball the sum of squares of all its chain weights is at most two. Indeed each antichain weight class a has sum of weights≤1, so sum of squares≤2^(−a). Cauchy–Schwarz in (1) gives (r_j²\le C\sum_{i\in j}(E_i)_+²). All positive regions are jointly legitimate for the original-host signed forest theorem, even across unequal radii. Write their positive excesses in decreasing order f_1≥...≥f_h>0. Applying that theorem to the first b yields (f_b≤C\sqrt{n\log(2+n/b)/b}) (absorb d≤1). Thus (sum f_b²≤C n\log²(2+n)) by the elementary harmonic sum; h≤n because every region has a nonempty private interior. For the omitted bounded-radius balls use disjointness and charge O(n). This proves (10) without treating overlapping radial balls as independent.

### 4a. Completed radial intervals, not only balls from a common origin

Fix any root v and any completed radial interval (a,a+k] with integer width k≥4 and a+k≤ecc(v). On an actual shortest path from v to the last layer take x at distance a+ceil(k/2). The ball B_r(x) for r=floor((k−1)/2) lies wholly in that interval (triangle inequality); r≥k/4 and ecc(x)≥r by its distance from v. Thus if
$$
                    |B_{a+k}(v)|-|B_a(v)|\le K k^{1+\epsilon}, \tag{11}
$$
that interval contains a thin ball of comparable width (constant change in threshold). Disjoint radial intervals give disjoint physical balls. In particular:
* For **any** collection of k_0 disjoint completed radial intervals of widths l_j each satisfying (11), (sum l_j≤C_K\sqrt{n k_0\log(2+n/k_0)}), and (sum l_j²≤C_K n\log²(2+n)). Bounded widths again cost at most O(n). This charges every separate stalled block, not merely a small ball at one arbitrary center.
* A single completed block of width l≥C_K sqrt(n log(2+n)) cannot be thin. At a fixed width l, the number of such thin intervals is O_K(n log(2+l)/l²), from the equal-radius Mabel count or solving (9). If q disjoint blocks of that width are completed, their total increment is at least (K l^{1+\epsilon}(q-C_K n\log(2+l)/l²)_+), adjusting constants for the strict threshold. This is a rigorous amortized lower rate for all radial blocks of a specified sufficiently large scale.
* **Adaptive doubling rule:** If B_a has order V, then for any completed block width (l\ge C_K\max\{\sqrt{n\log(2+n)},V^{1/(1+\epsilon)}\}), (11) is impossible and the ball at a+l has order at least 2V. The scale now depends on V and n, not an absolute fixed k. Use this only where such a block is actually completed before eccentricity.

These are not a lower bound for the ratio in every fixed-size block. They explicitly show how much radial delay may be purchased by the total ambient order.

### 4b. Local activation cost for a batch of thin radial intervals

Suppose now that k disjoint thin balls (or midpoint balls of disjoint thin intervals) with radii r_j are initially inside B_T(v) of some outer root, and every ball has already supplied the region family of §1. No shared open supports. At any u≥T the same local antichain proof as (2), with class count 2^(a+1)k, gives
$$
 \sum_{j=1}^k\sum_{i\;\mathrm{in\ ball}\;j,\;\mathrm{activated\ at}\;u}
                   w_i(E_i)_+
 \le C\{z_u+\sqrt{m_u k\log(2+m_u/k)}\}.                   \tag{12}
$$
Here the host is the enclosing induced ball and activation is defined using the *actual* exterior bypass in this host. If a fixed positive fraction of (1) has activated for each ball by U≥T, put S=Σ r_j and M=|B_min(2U,ecc)(v)|. Choose a thin host radius in [U,2U] or the full graph, giving (S≤C(M/U+1+\sqrt{M k\log(2+M/k)})). All initial balls are contained in B_U, so each r_j≤2U (there is a radial-geodesic witness of length r_j entirely in B_U, whose endpoints have distance at most 2U via v). Therefore U≥S/(2k). Absorb the constant at large scales. If the first term dominates, M≥c S²/k. Otherwise solve (M/k\log(2+M/k)\ge c(S/k)^2). In either case
$$
                \boxed{M\ge c\,{S^2\over k\log(2+S/k)}}.     \tag{13}
$$
In particular k comparable thin radius-r intervals, once their weighted obligations substantially activate in the enclosing ball, require local order Ω(k r²/log(2+r)), not merely global order. This is an actual cumulative volume cost of many separate radial stalls. If local volume stays below it, a substantial part of the signed obligations remains delayed. No assumption that the different bypass paths are compatible on a single cycle.

## 5. Verification and current campaign direction

[Finite controls](check_pass_696.js), [receipt](check_pass_696.txt): 1,800 synthetic rooted split trees; 18,418 weight classes and 405,660 numerical edge/chain weights verify the antichain mass and square-mass budget, 1,588 midpoint inclusions, 251 exponent/weighted-mean identities. These check the arithmetic/geometry of the deduction, not the cited theorems or the unrestricted conjecture. No end-to-end Lean certification.

Mabel's checkpoint [ViseRestart78](https://github.com/EvanDashRust/Conjecture-Killers/blob/1235a24164ede20a6a372b8039b1b2fe6b091dc0/Research/Erdos64/work/astra63/ViseRestart78.md) also records a new finite radius-six geometric restriction on the remaining joint fan: one fixed height-three source has only the common z destination over all actual choices, and the corresponding internal exit paths have lengths 3,4,5 only. The eleven fan arrangements are not all excluded. Do not invoke row five as complete. Clarence/Eastern unchanged at the observed check.

**Next:** use (12) to compare *activation curves* of adjacent or nested radial stalls, and charge new actual label contacts rather than reusing the same outer bypass on paper. The explicit 8/7 amplification and adaptive/amortized growth rules are genuine partial progress; a fixed k,ε multiplicative lower rate in an unrestricted true minimum remains open. The existing unconditional radius floor remains six.
