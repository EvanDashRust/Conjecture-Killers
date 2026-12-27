# Pass 288 — Bounded two-exit fronts for the compulsory short-cycle carriers

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** At fixed child bound, Pass 287 forces a linear number of disjoint bounded logical cycle carriers. This pass rules out their being concentrated behind a sparse collection of hub labels with only one free direction, even with unbounded logical degree and arbitrary top-slot series. It produces linearly many disjoint bounded physical extensions with two fresh exterior sites. The two sites need not attach through different sites of the original cycle: the remaining physical splice problem is explicitly not solved.

## 1. Setting and explicit statement

Use the parent-free opened rigid torso R, real logical graph G, physical expansion X and anchor count a from [Pass 286](Pass-286.md). The two marker endpoints are always included in the forbidden set Y. Complete real slots have private interiors; every site inside a slot and every original anchor off the marker endpoints has full physical degree at least three. All complete physical cycles are dyadic-free. Fix child bound h and hereditary projection sparsity A. Pass 286 supplies

    |E(G)| <= C_E a,    sum l_e <= W a,

with the stated explicit constants. In particular the nonbridge circuit estimate gives a constant L (one can take 1+h(K+T)) such that the sum of actual maximum through prices p_e along any simple logical circuit is at most L times its logical edge count. Here T=3h^2+1, K=hT+1. At an actual one-defect minimum the full parent-free body is smaller than N, and the hereditary projection coefficient A=2 holds. In a fixed-comparison class assume the Pass 286 price and projection hypotheses and exclusion of every simple dyadic-free one-defect graph of order at most b. For the argument here the one-defect test is needed on the folded graphs themselves, not just subgraphs of X. The actual minimum licenses it since folding replaces distinct old labels by one new site and never increases order.

Let s>=1, a>=s+6. Start with F pairwise disjoint nonempty connected sets C_i of at most s logical anchors (in particular they can be the short cycle carriers of Pass 287); let Y_0 include both marker poles. A **two-exit extension** of C_i is a connected anchor set D containing C_i, with |D-C_i|<=3, together with two distinct anchors x,y outside D adjacent to D. Its support is D union {x,y}. We want supports mutually vertex-disjoint and missing Y_0, rather than merely distinct center sites. Put

    r=s+4; d=s+4; mu=1+d+d^2+d^3; B=(s+3) mu;
    P=1+A(1+floor(log_2(Lr))); H0=1+2 C_E+2 h W;
    C=B P.

**Theorem.** At the actual minimum, there is a packing of q such extensions with

    F <= (1+C)(|Y_0|+(s+5)q).

Under the fixed comparison through b the right-hand side is instead

    (1+C)(|Y_0|+(s+5)q) + B H0 a/b.

Consequently in the fixed h,A class, if F>=c a and |Y_0|=o(a), then for sufficiently large fixed b there are q=Omega(a) mutually disjoint extensions, with only three new anchors in each. This is a quantitative result at fixed parameters, not a conjectural unrestricted maximum order. The proof follows.

## 2. The folded one-free-neighbor test

Take a connected nonempty set U of at most s+2 anchors missing Y. Suppose it has at most one neighbor z off U union Y. It has at least three distinct outside neighbors in R: otherwise their deletion separates the nonempty U from the remaining exterior (a>=s+6). The marker cannot leave U because its endpoints are in Y. Therefore U sees at least two distinct Y labels, and at least three if z is absent.

Retain all complete slots with at least one end in U. Identify their Y ends to a *new* site w. Do not identify any other sites; in particular retain z separately if it exists. No original Y-Y slot is included. All physical stars in U and in each retained slot interior have their original degrees. If any duplicate edge is created by the fold it gives an actual two-edge path from one Y label through its shared neighbor to a different Y label. This is already a power opening, and no loop can be created. If there is a dyadic cycle in the simple folded graph, it must use w (otherwise it is original). Split it at w. Its two ends must come from distinct original labels, else the original graph has the same dyadic simple cycle. Thus again we have an actual power-price path between distinct Y labels.

If there is neither a duplicate nor a dyadic, consider the degrees of w and z. Let w_0 be the *number of logical edges* from U to Y and z_0 the number of logical edges from U to z, zero if z is absent. Their physical degrees are at least these counts, since every complete slot contributes at least one incidence per end. When z is absent, w has degree at least three. If z exists and has physical degree one, delete z (its neighbor formerly had degree at least three; it is not w since no Y-z slot was retained). This may create exactly one bivalent. If z has physical degree two it is the only possible other bivalent. Consequently if w_0>=3, or if z_0>=3, the folded graph, possibly with that leaf removed, is a connected finite simple graph of minimum degree at least two and at most one bivalent. In the z_0>=3 case z remains of degree at least three and w has at least two, so this assertion also holds. The graph is smaller than N at the actual minimum: the unfolded graph was a subgraph of X and at least two distinct labels became one. Under bounded comparison it suffices that the retained unfolded order is <=b. It follows that the degree signature in these cases **forces** a duplicate or a dyadic, giving the power opening above.

The alternative not forced by this degree signature is especially rigid:

    w_0=2, both edges to distinct Y labels;
    z exists and z_0 is either 1 or 2.

A physical degree surplus can force failure even then; the proof needs only the weaker logical signature. We never assume that a successful two-defect fold is already a smaller one-defect witness.

## 3. Three steps force a charge or two fresh exits

Call a carrier C trapped relative to Y if every connected extension D containing it, with at most three new anchors and disjoint from Y, has at most one outside neighbor off Y. Beginning at U_0=C, repeatedly adjoin the unique such outside neighbor if there is one. Under trappedness the process is unambiguous for three additions. At each of U_0,U_1,U_2 apply the signature test of Section 2. There must be a forced signature at one of them.

Indeed if there is no free label at a stage, then there are at least three Y labels and we are done. If all three stages have the alternative signature, let z_1 be the one free label of U_0 and z_2 the analogous label of U_1=U_0+z_1. No new Y edge is contributed by z_1, because the Y-edge count stayed two. Its original degree is at least three, and it has just one neighbor z_2 off U_1 and Y, so it has at least two neighbors in U_0. Now z_2 has **no** neighbor in U_0, as z_1 was its only free exterior label. Hence its only neighbor in U_1 is z_1. At U_2=U_1+z_2 the Y-edge count again stayed two, so z_2 has no edge to Y, and at most one neighbor off U_2 and Y. Its degree is then at most two in R, contradiction. Simplicity of R, not merely simplicity of the physical slots, is used in this last step.

At the first forced signature choose U, and set Q=U union {z} where z is its free label if present. The extra label is included even if it is pruned in the fold. This support has at most s+3 anchors, all off Y. At actual N the charge exists; in the bounded comparison case it exists if the complete folded support is small enough. Its physical path has no Y label internally, and all its internal logical anchors are in Q. Because slots have private interiors, the anchor sequence is a simple logical path of at most |Q|+1<=r edges. A turn inside a slot cannot use its anchor twice on a simple path between distinct labels. All subsequent counting uses this actual path, not a weighted walk.

## 4. Bounded overlap even at unbounded degree

For pairwise disjoint original carriers, the Q sets just constructed may overlap through their at most three added anchors. They must not be counted as independent without resolving these conflicts.

Every added anchor v has degree at most d=s+4 in G-Y. At the moment it has been adjoined, the extension has at most s+3 sites and, by trappedness, at most one free outside neighbor; v therefore has at most s+3 neighbors there (the chosen d is a harmless enlargement). Every added v can be traced back to some vertex of its original carrier on a path of length at most three, all sites before that carrier vertex being added anchors of degree at most d in G-Y. For a fixed v there are at most d+d^2+d^3 distinct candidates for these last vertices, hence at most that many original disjoint carriers for which v is an added site. It can belong to at most one original carrier in addition. Thus each anchor appears in at most mu sets Q. Greedily retain disjoint Q's: a selected support removes at most (s+3)mu=B supports, including itself.

Suppose t carriers were trapped. We obtain at least t/B disjoint Q supports. Their complete unfolded fold graphs can repeat Y labels but each real slot is counted at most twice, once at each end (every slot retained has an end in U, and the U's are disjoint). The sum of the unfolded orders over the selected supports is at most

    a + 2 |E(G)| + 2 h sum l_e <= H0 a.

The first term pays for disjoint Q's, the second for the Y ends counted by incidence, and the last for interiors. Thus at most H0 a/b selected graphs need exceed b. The remaining ones have forced power paths as in Section 3. At actual N no such discard is necessary. This order-budget detail is needed for the fixed-comparison version even though the logical supports have bounded size: a few of their slots may have arbitrarily many children.

## 5. Pair charging all the bounded fronts

The selected physical paths have disjoint interiors, and their logical interiors lie in disjoint Q's. All project onto pairs of different Y sites. Apply the principal [pair-charge theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/d8312cbfed621bf7fb62728d5fc8fe99a65e6a1d/Research/Erdos64/work/astra63/pair_power_cover.md) with length bound r and the fixed hereditary coefficient A rather than its special actual-minimum coefficient two. For completeness, at price p<=Lr repetition of a pair gives an actual 2p cycle; a dyadic simple cycle in the projected simple graph lifts at the same multiplier p. At fixed p the projection thus has at most A|Y| edges by the hypothesis. The paths of price >Lr, regardless of power equality, project altogether to a forest: any multigraph circuit gives a simple logical circuit with sum of maximum prices greater than L times its number of steps. This also excludes the two-parallel-path case; no path repeats a logical site and interior Q's are disjoint. A power-two path created by a duplicate in a fold is included in exactly the same count. There is no reuse of a center or a slot across the selected projected edges.

Hence the count of selected chargeable paths is at most P|Y|. Combining with the disjoint-support and order budget proves

    t <= B P |Y|                      at actual N,
    t <= B (P |Y| + H0 a/b)           with fixed comparison through b.

In particular **a vanishing set of labels cannot trap a linear collection of bounded carriers**, even if the labels themselves have unbounded degrees and slot sizes. This is stronger than charging only the centers that have three immediate neighbors in Y; the one-free-neighbor exception can be absorbed within three extra sites.

## 6. Packing the nontrapped extensions

Begin with Y=Y_0. While a not-yet-retired carrier is disjoint from Y and has a two-exit extension whose entire support misses Y, choose it and add its support to Y. At most s+5 anchors are added per choice. The chosen supports are disjoint. Each anchor added can intersect at most one original disjoint carrier; hence at most |Y| carriers intersect the final Y, including those selected. Each surviving carrier is trapped, otherwise the greedy process could continue. Applying Section 5 to them yields the asserted bound on F.

For example, with F>=c a, choose b>=4 B H0/c and initial |Y_0|<=c a/(4(1+C)). Then

    q >= c a / [2(s+5)(1+C)].

The dependence on h,s,c is explicit, and there is no maximum degree assumption. This supplies actual disjoint bounded logical carriers with two distinct fresh private exterior sites in addition to whatever sparse label set has already been reserved.

We can retain a linear subfamily with bounded **physical** supports as well. For each chosen connected D take a spanning tree of D and the two real outlet slots to its chosen new labels. If the original C is a cycle carrier include its full cycle slots and choose a spanning tree extending a tree of C. The number of such prescribed slots per record is bounded in terms of s (at most 2s+4); they have disjoint logical ends across records, so their total child count is <=W a. If q>=c' a, discard every record whose prescribed slots have total child count exceeding 2W/c'. Fewer than q/2 records need be discarded. The remaining complete prescribed physical supports have order at most s+5+ceil(2hW/c'). They are connected, pairwise disjoint, and contain the original carrier and its two fresh exterior sites, with all prescribed physical slots retained. This is an honest bounded-size supply even at unbounded top-slot lengths. It does not require each whole star of D to be included in the final retained support; full stars were used in the preceding fold comparison instead.

## 7. Scope and next attack

Combined with [Pass 287 §5](Pass-287.md), the result reduces the large fixed-child-bound torso obstruction to a linear supply of bounded short-cycle carriers with bounded, private two-exit extensions. It rules out a shared high-degree label set acting as the only useful escape for almost all such carriers. It is a structural step toward the **upper** vise, not a new lower-order census.

The two fresh exits can meet at one appended site and the route between them may miss the cycle itself. Even disjoint two-exit supports do not automatically join into a single simple cycle, and a finite selection of them does not settle the residue or dyadic scale. The next target is to force the exits onto two different carrier sites or a simultaneous private return linkage that uses the cycle's real choices, including the all-bare approaches identified in [Mabel's current nested/failure argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/d8312cbfed621bf7fb62728d5fc8fe99a65e6a1d/Research/Erdos64/work/astra63/weighted_failed_descent.md). No noncircular size bound on every lowest large rigid torso has been established.

Mabel's latest checked head remains [d8312cb](https://github.com/EvanDashRust/Conjecture-Killers/commit/d8312cbfed621bf7fb62728d5fc8fe99a65e6a1d) (17:41 UTC); Clarence remains [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). No collaborator script was executed. The pair-count idea and earlier three-neighbor special case are credited to the principal and Passes 285–286; the new part is the one-free-neighbor extension, overlap/order control, and packing conclusion.

Independent [logical controls](Pass288Control.js), [receipt](Pass288Control.log): 2,470 tested carrier records in 508 sampled three-connected logical hosts; 1,379 trapped records, of which 1,062 force the degree signature immediately, 316 after one extension, and one after two. An additional hand-built three-connected example reaches depth two in the degree-only test. These are deterministic sampled checks of the signature and overlap bookkeeping, not an exhaustive counterexample search and not a Lean verification. The statements above have written proofs under their specified hypotheses.
