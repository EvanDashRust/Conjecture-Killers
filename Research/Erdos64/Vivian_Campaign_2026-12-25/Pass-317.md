# Pass 317 — Polynomial odd-core rectangle bound and the rigid-ear alternative on a longest cycle

28 December 2026 UTC. **Written structural theorem, finite controls.** We return to the actual cycle rather than a quotient. A chord-rich cycle forces polynomially many different odd cores, regardless of how large the odd cores are. The same argument bounds short *strictly shortening* private ears on a longest cycle. In a cubic host with bounded spectral complexity, the remaining long-cycle obstruction is therefore a quantitatively large packing of exact equal-length physical ears, not arbitrary unaccounted detours. This is a structural reduction, not a proof that the odd-core spectrum is uniformly bounded, or a solution of #64.

Write o(l)=l/2^{v_2(l)} for the odd core of positive l, and let s be the number of distinct odd cores of all actual simple cycle lengths in the host. We never assume a bound on the magnitude of those odd integers. We will use the explicit polynomial

    F(s) = 2s [1+(2s²+2s−1)²]     (s≥1).

## 1. A two-coordinate arithmetic obstruction

**Rectangle lemma.** Let z_1<...<z_t be distinct ordinary integers, and let h be a fixed positive integer. If all values

    z_j−z_i+2h,  i<j,

have odd parts in a set of size s, then

    t ≤ 2s²+2s−1.

Proof: Set u=floor(t/2) and use the first u and last u positions as the two sides of an ordered complete bipartite graph (u=0 is trivial). Color edge ij by the odd core of its value, at most s colors. For any fixed two left sites i<i' and fixed color b, **at most one** right site j can have both edges of color b. Indeed

    (z_j−z_i+2h) − (z_j−z_i'+2h) = z_i'−z_i > 0.

If both values have odd core b, the difference equals b(2^k−2^l), with k>l≥0. A positive difference has at most one representation of this kind for a fixed b: after dividing by b, its two-adic valuation determines l and the remaining odd part determines 2^(k−l)−1. Thus the two values are fixed, and z_j is fixed. This excludes a monochromatic cross rectangle, even when b itself is arbitrarily large.

At each right site the u incident edges are divided among at most s colors. The number of pairs of them with equal color is at least (u²/s−u)/2 by Cauchy–Schwarz (padding zero counts). Summing across all u right sites gives at least u(u²/s−u)/2. Counting instead by each unordered pair of left sites and each color gives at most s u(u−1)/2. Hence

    u²/s−u ≤ s(u−1),
    u < s(s+1).

Since u is an integer, t≤2u+1≤2s²+2s−1. Notice that this is a quadratic count bound rather than a bound depending on the maximum integer z_t or on powers modulo a fixed odd modulus.

## 2. Chords and fixed-price active ears

Take a simple cycle C of length c in a finite simple graph. A private ear P joins distinct vertices of C, uses no C edge and meets C only in its ends. Consider a family of k such ears, all of one fixed physical length h, with all endpoints distinct and all interiors pairwise disjoint. Chords are the case h=1. Choose the shorter C arc for each ear, breaking a tie arbitrarily. Say an ear is active (in this section) if its chosen arc has length d>h. In a longest cycle every ear has h≤d: replacing the shorter arc by P gives a cycle of length c−d+h, which cannot exceed c. A chord of a simple graph is always active since d≥2.

**Active fixed-price ear theorem.** If every ear in the family is active, then k≤F(s).

First let r be the maximum number of chosen shorter arcs that are vertex-disjoint as closed arcs of C. For such a subfamily the ear replacements are independent. The saving of each replacement is the positive integer d_i−h. Their total is at most c−rh<c. Of these r positive savings choose floor(r/2) of the smallest. Their sum is strictly less than c/2, because their average is no greater than the overall average. Replace those chosen arcs one at a time. We get floor(r/2)+1 distinct actual simple cycle lengths strictly in (c/2,c]. They have different odd cores, since two positive lengths with the same odd part differ by an integral power-of-two factor, and the interval contains no ratio of two. Thus

    r ≤ 2s−1.

There is a set of at most r+1≤2s actual vertices of C meeting every one of the chosen shorter arcs. To see this, take any vertex p_0. All arcs that contain it are met. Cut at p_0; the remaining arcs are intervals on a line. The ordinary earliest-right-endpoint greedy algorithm selects one stabbing point per disjoint interval in a packing of these intervals. It therefore needs at most r additional actual vertices. (Closed-interval endpoints are included in the greedy test.)

One of these at most 2s stabbing sites p meets at least k/(2s) of the shorter arcs. Discard at most one ear having p as endpoint, by endpoint distinctness. Every other arc in this subfamily has p strictly inside. Because its length is at most c/2, its two endpoints are at positive distances x_i and y_i on opposite sides of p along C, each strictly less than c/2. This provides two disjoint actual rails on C and pairwise distinct coordinates on each one. The shorter arc length is x_i+y_i. Sort the ears by increasing x_i. Write q for their remaining count. Erdos–Szekeres guarantees a subsequence of t ears, with y_i strictly increasing or strictly decreasing, such that q≤t². For completeness, if maximal increasing/decreasing subsequence lengths are a,b, each site has a distinct pair of lengths of the longest increasing and decreasing prefixes ending there, so q≤ab≤max(a,b)².

For a pair of ears in this monotone subsequence, use both real ears and the two disjoint rail segments between their corresponding endpoints. This is a simple physical cycle with length

    |x_j−x_i| + |y_j−y_i| + 2h = z_j−z_i+2h  (i<j),

where z_i=x_i+y_i in the increasing case and z_i=x_i−y_i in the decreasing case. In either case z_i is strictly increasing. The rectangle lemma applies, so t≤2s²+2s−1. Consequently

    k/(2s)−1 ≤ q ≤ (2s²+2s−1)²,

which is exactly k≤F(s).

The important distinction is that we use two-ear cycles with disjoint actual rail subpaths, not an arithmetic difference that might correspond to a repeated walk. The lemma works for any constant common ear price h regardless of its magnitude. For several prices at most H, partition the active ears by their price and apply the theorem separately; there can be at most H F(s) such active ears. In particular:

> Every simple cycle in a graph of maximum degree three has at most F(s) chords.

The maximum-degree-three condition makes the chord endpoints distinct. This gives a finite spectral consequence independent of any known odd-core magnitude cap.

## 3. A polynomial conditional order ceiling for the chord-rich cubic branch

Let G be cubic with n vertices and a cycle C of length c. Let k be the number of its chords. The one unused incidence at each site of C is either one of the 2k incidences of chords or one of the distinct edges leaving C. The latter number is at most 3(n−c), by the full degree count outside C. Thus

    2k ≥ 4c−3n.

For a proposed fixed epsilon>0, if c≥(3/4+epsilon)n, then

    n ≤ F(s)/(2 epsilon).

For a Hamiltonian cubic graph, k=n/2 and n≤2F(s). These are polynomial conditional bounds in the NUMBER of odd cores alone, even when the spectrum values are unrestricted. They improve the previous count-based very large diameter threshold in this structural branch. A universal Hamiltonian or large circumference fraction claim is not made.

## 4. Use all outside incidences to force the exact equal-price alternative

The preceding argument also supplies structure when a long cycle has few chords, including cycles much shorter than n.

Let G be a simple cubic **3-edge-connected** graph, and let C be a longest cycle of length c. Every connected component of G−V(C) has at least three edges to C. Each such edge has a distinct tip on C by cubicity. For a component with l such incidences, include its copy of the l cut edges to the C tips and choose a spanning tree. Prune nonterminal leaves. The retained tree is subcubic and its leaves are exactly the l designated tips on C. It contains floor(l/2) vertex-disjoint leaf-to-leaf paths. Here is an elementary rooted-tree proof: root at an internal site. Process upward, letting each subtree send either zero or one unused terminal-open path. At any nonroot site there are at most two children. If both send a path, join them at that site and send nothing; if one sends a path, extend it toward the root. Completed paths are disjoint from the open path. At the root at most three arrive; pair two if possible and discard at most one. All but at most one leaf are used. Project these paths into G, using their original cut edges. They are actual ears of C, with disjoint interiors and distinct tips, also across components. Since l≥3, floor(l/2)≥l/3.

There are c−2k edges leaving C, so the construction yields at least (c−2k)/3 disjoint ears. For any integer H≥2:
* At most (n−c)/H of these ears have physical price h>H, since they use at least H private interior vertices each.
* At most H F(s) of the remaining ears are strictly shortening, by §2 (pigeonhole at exact integer price).
* Every other ear has exactly the length of its shorter C arc, by longest-cycle maximality. In particular its length h≤H and the arc together with the ear gives a genuine even cycle of length 2h. If G is dyadic-free, h cannot be a power of two (h≥2, as these ears go outside C).

Thus there are at least

    T = max(0, (c−2k)/3 − (n−c)/H − H F(s))

distinct-tip, internally private **exact equal-length ears** of price at most H. We can thin these to at least ceil(T/(3H+1)) ears with mutually disjoint shorter C arcs. For any arc of length at most H, any other such arc meeting it has a tip within the arc enlarged by H positions on each side. This enlarged interval has at most 3H+1 actual vertices, even if it wraps all the way around C. Tips are distinct. The greedy disjoint selection therefore charges at most 3H+1 of the candidate arcs per selected one. The selected ears and their C arcs form vertex-disjoint even cycles, each exposing two actual equal-price passages along its two arcs.

An explicit asymptotic corollary emphasizes the structural obstruction. If s is bounded, [Pass 315](Pass-315.md) and the weighted long-cycle theorem for cubic 3-connected graphs yield c≥n^(4/5). Since k≤F(s), eventually k≤c/4. Take H=ceil(12n/c), at most 13n/c. Eventually H F(s)≤c/24. It follows that T≥c/24, and the selected packing size is at least c/[24(3H+1)] ≥ c²/(960n) ≥ n^(3/5)/960. Its even cycles have length at most 2H≤26n/c≤26n^(1/5). This does not prove that s is bounded. Rather, it identifies a specifically **rigid** equal-price geometry that must be addressed in the branch with bounded spectral complexity and circumference not near n. The equal-price condition is extra information beyond a generic many-short-cycles theorem: the two alternate paths have precisely identical physical length and one is a segment of a globally longest cycle.

## 5. Why zero-price-change ears cannot simply be included

The activity condition is essential. Use r cells, each consisting of two internally disjoint paths of length three between two ports. Join the output of each cell to the input of the next by one edge in a ring. Inside each cell there is a cycle of length six. Every other simple cycle crosses every cell, selects exactly one three-edge passage in each, and traverses all r connecting edges, giving length 4r. For r=3·2^j both lengths have odd part three and neither is dyadic. A longest ring cycle has r disjoint ears of equal price three, using the other passage in each cell. The number of such ears is unbounded, while s=1. This is a subcubic control with many bivalent sites, **not** a counterexample to #64, and it does not satisfy the full-degree comparison hypotheses of an actual minimum. Its purpose is to identify the exactness obstacle behind §4; path counts alone cannot remove it.

## 6. Verification and exact remaining burden

[Pass317Control.js](Pass317Control.js) and [receipt](Pass317Control.json) check:
- 8,800 strictly increasing integer sequences, including exponentially spaced coordinates using BigInts; 1,518,000 cross entries and 550 same-color pair nonrepetition checks.
- 960 labelled subcubic cycle-and-matching fixtures, 20,562 physical two-chord arc cycles, and 750 strictly-shortening independent switches on cycles; all enumerated lengths agree.
- 2,310 subcubic tree fixtures with 46,770 actual disjoint leaf pairs, checking the routing count, endpoints and edges.
- 13 exact equal-price bivalent ring controls.

These are independently executable deterministic finite checks, not Lean kernel replay. The counting and graph arguments are written proofs. The long-cycle asymptotic corollary cites the [Liu–Yu–Zhang theorem](https://arxiv.org/abs/1708.08865) through Pass 315. The rectangle bound itself is elementary and requires neither that result nor any one-defect comparison.

Next exact objective: exploit cubic full-star constraints on the equal-price paired paths of §4, or transfer the same rectangle method to the actual weighted return bank of [Pass 316](Pass-316.md), finding a power in a genuine interval rather than merely many odd parts. Even a global spectral count cap would now split into a chord-rich polynomial bound and a concrete sparse/rigid-ear geometry. But there is no established uniform bound on s, no unrestricted vertex ceiling, and no independently verified counterexample.

Collaborators at start: [Mabel 69297e8](https://github.com/EvanDashRust/Conjecture-Killers/commit/69297e84f5cc786c83a8a959975ac6d35f89bef2), [Eastern 55ced8d](https://github.com/EvanDashRust/Conjecture-Killers/commit/55ced8de339b97fe1ba9069918c8357455269cb4), [Clarence 83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). No different branch result inferred. Unrestricted #64 remains open.
