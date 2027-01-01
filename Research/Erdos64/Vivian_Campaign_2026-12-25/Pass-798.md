# Pass 798 — Bounded-pathwidth mass exclusion and a linear carving-congestion charge

1 January 2027 UTC. **Erdős #64 remains OPEN.** We exploit Pass 797's exact rooted fragment cap without assuming that an arbitrary two-ended width-five strip has bounded order. A true minimum cannot have a positive fraction of its vertices in fixed-pathwidth regions separated by a vanishing actual boundary. More quantitatively, a cubic union of such regions has a power-saving mass when its boundary count has a power saving. In particular **every carving tree of a true minimum must have linearly many overloaded cuts or noncubic vertices**. This is a different radius-independent exception bill from Pass 797: it counts the physical positions of congestion, and high vertices rather than their degree excess. Triangles remain allowed. It is not an unconditional unrestricted ceiling.

## 1. The only large-scale inputs used

Work in an actual 2-connected least one-defect minimum H of order N, or 2-connected least ordinary minimum of order n≤2N−1, with d≤1 original low site. Bounding the one-defect minimum is enough to bound the unrestricted minimum via the two-copy rule. No maximum degree is assumed unless explicitly stated. Use the [all-scale path theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md#1-the-result), in this actual host:
\[
                 \sum_{\text{k disjoint paths}} |V(P)|
                 \le Cn\left((1+d+k)/n+1/N\right)^\delta
                 \le C' n^{1-\delta}(k+1)^\delta .          \tag{1}
\]
Choose a fixed 0<δ<1. Every path is in the host's actual nonbridge block; no claim its own induced region is 2-connected is needed. The absolute constants are presently unevaluated. Also use [radius_N](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/radius_N.md#theorem) for a fixed-radius component count below. These are cited written theorem inputs, not newly independently Lean-verified results.

## 2. Component count after arbitrary sparse deletions, without a degree cap

Let D contain every low original site and be nonempty. For any fixed integer L≥1, let U be the union of the components of H−D of order at most L. Because H is connected, each such component has an actual contact with D. Hence every U site is within distance L of D and has its full original star in the induced U∪D (no edge joins different components of H−D). All U degrees are at least three. For N>k_L, the finite tests of radius_N hold outright by the definition of the least witness order. For N≤k_L the host order is bounded by 2k_L, and one can enlarge the L-dependent constant. Therefore
\[
             |U|\le C_L|D|,\qquad
  \boxed{c(H-D)\le C_L|D|+n/(L+1)}.                        \tag{2}
\]
Small components use |U| as a conservative count; all larger ones cost L+1 distinct sites each. If D is empty use connectedness or add one site. In particular along any sequence of growing true minima, \(|D|=o(n)\) forces \(c(H-D)=o(n)\): fix L, take the large-order limit, then let L grow. This is independent of the degree magnitudes at the removed vertices. It does not follow merely from a linear density bound, since a deleted high site can have many actual neighbors.

## 3. Fixed-pathwidth mass exclusion by simultaneous descent

Fix an integer p≥0. Given D as above, consider any family of connected components of H−D of pathwidth at most p. Here pathwidth is maximum bag size minus one in a path decomposition. Suppose along a sequence of true minima n→∞ that |D|=o(n), while these designated components cover at least a fixed positive fraction ηn.

In each active connected component R choose **one actual simple path hitting every bag** of a path decomposition of width at most p. Indeed select a vertex from the first nonempty bag and one from the last; a path between them exists by connectivity, possibly a singleton if these selections coincide. The bag-index intervals of successive path vertices intersect (each edge lies in a bag). Their union is a connected interval spanning the first and last bag. Thus the path hits every nonempty bag, without assuming the path is longest or that the component has small diameter.

By (2), the number of active components, hence the number k of these pairwise disjoint physical paths, is o(n). By (1) their combined order is o(n). Add all their vertices to D and keep all surviving components descended from the active ones. They remain components of the actual deleted host: deleting vertices cannot connect distinct original components. Every remaining bag lost at least one site, so the pathwidth of every nonempty descendant falls by one. The new D is still o(n), and the active mass is still ≥ηn−o(n). Repeat this a fixed p times, applying (2) and (1) afresh at each step. The surviving active components have pathwidth zero and hence are singleton vertices. But there can be only o(n) components by (2), a contradiction.

We have proved the following general consequence:
\[
 \boxed{\text{For every fixed }p\text{ and }\eta>0,\text{ sufficiently large true minima cannot}}
\]
\[
 \boxed{\text{have }\eta n\text{ sites in width-}p\text{ components after deleting }\epsilon n
        \text{ vertices, for some absolute }\epsilon=\epsilon(p,\eta)>0.}        \tag{3}
\]
There is no maximum-degree or 3-connectivity assumption here. The 2-connectivity used is that of the actual host H for applying the path theorem, not of any active region. The implication with fixed positive ε follows by negating it along a sequence ε→0,n→∞. Equivalently choose the deletion tolerances backwards for the p stages: given a small target deletion fraction β at the next stage, choose a path-count fraction κ with C'κ^δ<β/4, then choose L so 1/(L+1)<κ/2, and require the current deletion fraction below both β/4 and κ/(2C_L). Enlarge the absolute order threshold to absorb the single possible low site and the additive terms. Take the final β and κ below η/4. This gives positive fixed thresholds from the written constants, although none are evaluated. This differs from an arbitrary bounded-component decomposition depending on ε: the pathwidth p here is fixed before taking those limits. The assumption of a true minimum and the cited tests matters.

### Quantitative variant for cubic regions, even in arbitrary-degree surroundings

Let U be a union of vertex-disjoint induced regions of pathwidth at most p, all of whose vertices have actual degree exactly three in H. Let Z⊂U contain every site exposed outside its own region and z=|Z|. After deleting these actual sites, the surviving components inside U are components of H−Z. All future deletions made by the above pathwidth descent are also actual cubic sites of U. At a stage with deletion set D⊂U, every active component of H−D touches D, except if it is the whole host (at most one extra component). Thus \(k\le3|D|+1\), independent of the degrees **outside** U. By (1) the next deletion size satisfies
\[
           |D'|+1\le C_2 n\left((|D|+1)/n\right)^\delta .
\]
This follows by adding the old |D|+1 to the path charge and using δ<1 (if the normalized size is just above one, enlarge C_2). Iterate p times. The final active vertices, of pathwidth zero, number at most \(3|D_p|+1\). The deleted sites and these singleton components include all of U. For a finite constant C_p this yields
\[
             \boxed{|U|\le C_p n\left((z+1)/n\right)^{\delta^p}.}             \tag{4}
\]
For p=0 use the direct component count. If U=G with no exposure, add one arbitrary cubic site if needed; the added one is absorbed into constants. Unlike (3), (4) gives a power saving in volume for power-saving boundary size, without needing a uniform quantitative estimate on C_L as L grows.

## 4. From good carving cuts to bounded-width physical corridors

Use [Pass 797](Pass-797.md)'s complete exact cubic rooted fragment bound: any rooted carving-width-five fragment with every physical degree three counting pending ports, internally avoiding C4/C8/C16/C32, has at most 45 real vertices. This includes terminal five-stub root profiles. No assumption of a volume bound for an arbitrary two-ended strip is required here.

Let T be **any** carving tree of H: a subcubic tree with leaves the actual graph vertices. Call an edge of T bad if its actual graph cut size is greater than five, and let b be the number of bad edges. Mark both endpoints of every bad tree edge, and mark every actual leaf whose original physical vertex has degree different from three. Let f be the number of these noncubic vertices. The set M_T has size \(\mu\le2b+f\). If it is empty, all vertices are cubic and the entire carving tree has width≤5, impossible by Pass 166. Hence \(\mu\ge1\).

Let K be the smallest actual subtree of T containing M_T. Every branch of T outside K attaches at one edge to K. Its root cut and every internal cut are good (otherwise a bad-edge endpoint would lie in the branch and be marked). Every real graph vertex represented by a leaf there is cubic. All pending ports are actual cut edges, and all forbidden-length tests hold on the induced physical fragment. Pass 797 bounds this branch by 45 real leaves.

Mark as special the marked nodes M_T and all nodes branching in K. All leaves of K are marked; its tree-degree identity gives at most \(\mu-2\) branching nodes when there are at least two marked nodes. Thus at most 2μ special nodes overall, including the singleton-hull case. Every actual leaf lying in K is marked. Delete from H the actual vertices in all outside-K branches attached to special nodes (at most three branches of ≤45 sites per special node), and the marked real leaves in K. This costs at most \(271\mu\) actual vertices.

The remaining K nodes split into at most 2μ disjoint open corridor paths between consecutive special nodes. Each unmarked degree-two node of K has at most one off-K branch, so along any corridor there is a physical sequence of slab sets A_1,...,A_t, each of order ≤45 (some empty). Their union W consists of exactly the real leaves in the component of T cut off by deleting the two end edges of that corridor. Both end edges are good: a bad edge has both endpoints marked, whereas each of these end cuts has an unmarked endpoint inside the corridor. Therefore the **actual graph** edge boundary of W has size at most ten, because any edge of H from a W leaf to another leaf must cross one of those two tree cuts. Similarly each internal tree cut between successive slabs is good, so at most five actual W edges cross that partition.

The induced graph on W has pathwidth at most 49. Explicitly at index i put in a bag all vertices of A_i together with all earlier vertices having an actual neighbor in some current or later slab. There are at most five such earlier vertices, since their crossing edges cross the indicated good tree cut. Thus each bag has at most 50 vertices. Every vertex occupies a consecutive interval until its last later neighbor, and every actual induced edge is covered when its later endpoint is placed. This verifies width 49 even for disconnected W, and even if some physical edges span very many slabs. No assumption on distance between slab sites or on local through-path menus is used.

Let U be the union of all corridor vertex sets. They are pairwise disjoint, every site of U is cubic, and
\[
                   |U|\ge n-271\mu .
\]
Take Z to be all real U sites with a neighbor outside their own corridor. Their total number is at most \(10(2\mu)=20\mu\), since each corridor has actual edge boundary at most ten; count repeated exterior labels only once per real inside site. Hence U and Z meet all hypotheses of (4) with p=49. We have proved
\[
          \boxed{n-271\mu
                    \le C_{49}n\left((20\mu+1)/n\right)^{\delta^{49}}.}    \tag{5}
\]
If μ is already at least n/542, there is nothing to prove about linear abundance. Otherwise the left side is at least n/2, and rearranging implies \(\mu+1\ge c n\) for an absolute c>0. Since μ≤2b+f,
\[
                       \boxed{n\le C_*(1+2b+f).}                        \tag{6}
\]
The constant is large and unevaluated, but independent of all graph dimensions, root radius, circumference and maximum degree. This is a **linear congestion requirement at width five for every carving tree of a true minimum**. In the cubic case f=0 and the number of overloaded actual cuts is proportional to n, not just nonzero. In the general-degree case a sublinear number of high vertices cannot pay the entire allowance by sheer degree.

As an individual-corridor consequence, by (4) with z≤10, any such good corridor in a carving tree of a true minimum satisfies
\[
                     |W|\le C' n^{1-\delta^{49}}.                     \tag{7}
\]
This is a real power-saving over ambient order, even if the corridor has arbitrarily many small slabs and long physical edges. It is not an absolute size bound on a corridor independent of n. The general argument works with any known rooted cubic fragment cap K at carving cut threshold k: replace 45 by K, five by k, p by K+k−1, and change the fixed constants. This makes a larger exact rooted carving theorem directly useful.

## 5. Relation to radial merger congestion and remaining ceiling problem

For subcubic G, use the explicit shallow base carving tree of [Pass 796](Pass-796.md). It has all base cuts ≤5 even with triangles. Restore the actual incoming edges of long mergers and actual deep horizontal edges; the same tree is a carving tree of the original G. Every overloaded cut then has restored physical edges crossing it whose number exceeds its original base slack. By (6) these actual overloads must occur along linearly many positions of the carving tree, rather than being concentrated in only a few tree cuts. In particular if \(\mathcal E\) is the set of restored edges, their total route length measured in this actual carving tree, \(\sum_{uv\in\mathcal E}\operatorname{dist}_T(u,v)\), pays at least b. If the tree is reduced (suppressing degree-two nodes), these are linearly many genuine tree cuts, not artificially subdivided copies of one cut. The base construction can be reduced without changing any retained cut width. A long routed edge may of course pay multiple cuts. This is complementary to Pass 797's linear count on exceptional sites, and does not turn route length into a count of independent events.

The corridor theorem avoids the previous apparent need to prove a uniformly bounded two-ended strip order from the rooted fragment grammar. It also gives a clear target for stronger carving-width work: if a larger rooted cap is established, every overload is measured against that larger threshold. An unconditional ceiling would still need an independent upper bound on the number of overloaded cuts (and on noncubic vertices) sufficient to contradict (6), or a new dyadic closure from their distributed congestion. Pass 748 alone does not give that upper bound. Likewise a hypothetical transfer-state pumping cycle with only short target avoidance would not establish a true dyadic-free counterexample.

## 6. Exploratory transfer probe and verification

Before finding the pathwidth-descent route, we tested special strip profiles with a left seed of one to five isolated degree-one dangling stubs. The partial exact transfer search, using the small ordinary Pass 797 fragments through order seven, reached a 35,005-state cap at row 688: 1,685,013 join attempts, 140,913 accepted labelled transitions, 71,976 distinct directed transitions, no detected cycle in the checked portion. A separate 4,000-trajectory randomized probe through ordinary fragments of order≤15 tried 838,140 assignments, with longest observed six-step continuation and no repeated profile. These are **inconclusive** partial checks, not a bound on strip length, not a proof of acyclicity, and not a counterexample. [Exploratory replay](check_pass_798_strip_probe.js) records the capped search and optional random mode; the exact ordinary profile data are from Pass 797.

The proof above does not depend on either probe. [Geometry controls](check_pass_798.js) and [receipt](check_pass_798.txt) exercise the physical carving-hull partition, boundary incidence count, explicit corridor bags, removal set, and actual bag-hitting paths in the descent: 322 synthetic hosts, 24,722 real vertices, 48,478 tree cuts, 12,728 off-branches, 390 corridors, 9,442 corridor sites, 826 exposure sites and 237 disjoint component/path visits. Fixtures need not avoid dyadic cycles; for a synthetic off-branch larger than 45 an explicit extra marked node was inserted before testing the geometry, never treated as a real proof of the fragment cap. These are structural control tests only. All-scale path coverage, the rooted order theorem and the fixed-radius inputs have their previously stated comparison and verification limitations.

No new unrestricted radius floor, absolute numerical ceiling, full solution or Lean proof. Native Dot compute only.
