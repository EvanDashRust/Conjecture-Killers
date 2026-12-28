# Pass 378 — Bounded-radius high-degree access forces actual projected near-cycle rank

28 December 2026 UTC. **Written finite domination and connector inequalities, with independent controls.** This pass attacks the repeated-high-label escape in the maximum-scale atom. In a weak-interval logical graph, if the vertices outside a set of labels have bounded degree, we give an explicit bound on the population within any fixed distance of the labels, in terms of their number, the far population, and the rank of **cross-slot** near-cycles at a cutoff that grows only logarithmically with the number of labels. We also remove the requirement that high signed connectors individually contain a power in the packing comparison, paying for the extra connectors by true near-cycle rank. These are conditional restrictions, not a universal rank or order cap.

## 1. Actual short connectors provide a near-cycle rank test

Use the real logical setting: a finite simple logical graph G, every edge bare of price one or supplying a true interval [a,2a+c] with c>=1, from genuinely private real slots. Independent choices around any simple logical circuit give true simple physical cycles in a dyadic-free graph. Let H be a label set of h>=1 logical sites. Consider a family of logical paths, each with interior outside H, pairwise disjoint there, with two ends in H. A path with both ends the same label here means a simple circuit with only that label on it; all supports are edge-disjoint. Assume the distinct-label paths have at least two logical edges and the equal-label circuits at least four. Each has at most B logical edges. Thus its independent through interval has positive lower length, and signed cost 2*lower-upper at most B: every bare edge costs one and every chosen active interval costs at most minus one.

Make the finite multigraph M on H with one edge for each connector, a loop for the equal-label circuits. Any simple multigraph circuit (including a loop or two parallel edges) lifts to an actual simple logical circuit, with physical length choices given by summing all indicated independent intervals. Connector interiors are private, and the distinct labels of the projected circuit are visited only once. A loop uses its own actual circuit. A two-parallel-edge circuit uses the two private paths, with only their endpoints shared. Since the minimum actual length is at least four, avoidance implies that the lower endpoint A of each such sum lies just above a power D>=4 with

    A=D+j,    1 <= j < signed_cost/2 <= B*q/2,            (1)

where q is the multigraph circuit length. This follows directly from [the two-sided gap](https://github.com/EvanDashRust/Conjecture-Killers/blob/abcc646c27276119acd5529f99480a375962710e/Research/Erdos64/work/astra63/bare_terminal_count.md): [A,U] cannot cross either D or 2D, so U<=2D-1. Importantly, a connector need not contain a power, and its own physical lower price need not be bounded.

Let L=2 ceil(log_2(h+1))+1. Define R_J to be the binary rank of **logical circuit vectors** of genuine near-cycles that cross actual slots in G, with D>=4 and offsets 1<=j<=J. Put J>=max(1,floor((B L-1)/2)). Each circuit of M of length at most L thus expands to a near-cycle counted in R_J. The mod-two map from M's edge vectors to the logical edge vectors of G is injective: a nonzero vector uses at least one connector support, whose edges occur in no other connector. Therefore the span of all circuits in M of length at most L has dimension at most R_J.

Select pivot coordinates hitting that short-circuit span, and delete those at most R_J actual edges of the **projected** multigraph. This topology-only deletion is not used to manufacture a physical replacement. The remaining multigraph has no circuit of length at most L; in particular it is simple (no loops or pairs of parallel edges). It is 2-degenerate: if it had a nonempty subgraph of minimum degree at least three, then a breadth-first ball of radius r=ceil(log_2(h+1)) would have at least 1+3(2^r-1)>h vertices, since girth >2r+1 forces the rooted ball's tree branches to have distinct vertices. This is impossible on h labels. Hence there are at most 2h remaining edges. We have the explicit bound

    number of short private connectors <= 2h+R_J,
    J=max(1,floor((B*(2 ceil(log_2(h+1))+1)-1)/2)).       (2)

This is a near-rank version of the connector projection with no power-in-connector condition, no balanced-subdivision constant, and no bound on actual prices. Its offset window grows logarithmically in h rather than h itself. It does not bound the rank of actual internal cycles confined to individual slots, which are deliberately not counted in R_J. For h=1 only loops may occur, and their edge vectors are directly independent; (2) still holds.

## 2. Bounded-radius labels, arbitrary degrees at the labels

Let H contain every site of logical degree below three, and assume every site outside H has degree at most Delta, with Delta>=3. No maximum degree bound is placed on H itself. Every circuit has the genuine physical independence described in Section 1. Take rho>=1 an integer, and let F be the sites of logical distance **greater than rho** from H (including sites in components missing H); f=|F|. Put

    Q=1+Delta+...+Delta^(rho-1),
    B=2rho+1,
    L=2 ceil(log_2(h+1))+1,
    J=max(1,floor((Q-1)/2),floor((B L-1)/2)).
    R=R_J.

We prove the fully specified finite inequality

    |V(G)| <= (1+4Q+4 Delta Q^2) h
                +(1+Delta Q) f
                +(3Q+2 Delta Q^2) R.                    (3)

In particular if the entire graph is within rho of the labels, its order is bounded by the displayed h and near-cycle rank terms irrespective of arbitrarily high degrees at the labels. This extends bounded-radius domination to arbitrary fixed radii by paying cross-slot near-cycle rank. Mabel's [two-step domination](https://github.com/EvanDashRust/Conjecture-Killers/blob/abcc646c27276119acd5529f99480a375962710e/Research/Erdos64/work/astra63/two_step_domination.md) has a different, stronger at radius two, unconditional bound without the rank term or a low-degree bound. We do not replace that theorem.

### Breadth-first branches

Give every nonlabel site at distance at most rho a parent one step closer to H, fixing paths as a forest rooted at H. Delete the roots H from this forest to obtain disjoint branches, one for each chosen first neighbor. A branch contains one depth-one root, the other sites all have depth >=2. Each branch has at most Q sites since all nonlabels have degree at most Delta and depth at most rho. Distinct branch parent paths can share a label but have no common nonlabel site.

Call a branch boundary-affected if any site in it has an original G-neighbor in F. There are at most Delta*f such branches: every far site is a nonlabel and hence has degree at most Delta. Set these aside. Call a remaining branch rich if its internally induced logical graph contains a simple cycle of length at least four. Choose such a cycle in each rich branch. Its actual lower cycle price is at least four and its signed cost at most the logical cycle length <=Q, so avoidance (1) gives a real near-cycle offset at most floor((Q-1)/2). The recorded logical cycles from distinct branches are edge-disjoint. Hence the number of rich branches is at most R.

It remains to count poor branches that are neither boundary-affected nor rich. Their internally induced graph is connected, since it contains the parent tree, and every simple circuit is a triangle. The logical graph has no square: a square of all bare edges is dyadic; any active edge gives signed cost at most two and the sum interval then contains a dyadic. Thus its triangles are edge-disjoint (two triangles sharing an edge produce a square). Their vectors are independent and span the original branch cycle space. For a branch on b sites with t triangles, its number of edges is b-1+t and at least 3t, so 2t<=b-1. Hence

    2 |E(G[branch])| <= 3(b-1).

Every site of the branch has original degree at least three and none of its outside neighbors is in F. Therefore at least three incidences leave the branch for H or another branch.

One is the parent edge of its root to its own label. All further edges from this branch into labels must start at the root: any site adjacent to H has depth one, and there is only one depth-one site in its branch. A further label edge therefore gives a length-two connector to a **different** label. An edge between different branches provides a connector via their disjoint chosen arms to H; the logical length is at most 2rho+1=B.

The only unacceptable connector of this type is a circuit of three logical edges with the same label at both ends. It has to join two depth-one roots with the same label. At most one such bad outgoing edge can be incident to a given branch: all of them would have to be at its unique depth-one root, and two distinct such other roots with the same label give a forbidden logical square. In fact every logical triangle must be entirely bare (one active slot would give excess sufficient for a dyadic). We exclude these three-edge loops outright. Since there were at least three outgoing incidences and at most the parent edge and this one bad edge fail the test, every poor branch supplies a good outgoing edge producing one of the connectors of Section 1.

### Thinning and rank

Choose one such candidate for each poor branch. Each candidate uses at most two entire branches (one for an extra label edge). A branch is involved in at most 1+Delta*Q candidates: at most one chosen on its own behalf, plus at most one per incoming original incidence from other branches whose chosen candidate uses that edge. Greedily select candidates with disjoint used branch sets. This loses at most 2(1+Delta Q) candidates per retained connector. Its true parent arms are then privately disjoint away from H, and its support meets H only at its terminal label sites. If two connector ends coincide, the loop has at least four logical edges by the exclusion above. Otherwise it has at least two. Thus (2) applies to give at most 2h+R selected connectors, with B,L and cutoff J fixed above.

Combining the branch counts gives

    #branches <= Delta f + R + 2(1+Delta Q)(2h+R).

We are allowed to use R twice in this inequality: a connector's support may use a rich branch, so the two rank counts need not be independent. Each of the separate upper bounds by R is valid without pretending they add as independent cycle families. Now count all original sites as h+f plus at most Q times the number of branches. Expansion gives exactly (3).

There is no hidden bound on the size or maximum degree of the physical slot bodies. The entire rank used is the rank of logical vectors that have actual near-cycle realizations, so a large number of near-cycles confined to one private slot does not pay for many branches.

## 3. Consequence for maximum-degree escape after carrier removal

Consider the opened rigid atom of [Pass 377](Pass-377.md), with U and carrier slots C and projection rank r defined at offsets through 2U. Delete the carriers and retain all original anchors. In the resulting logical graph, choose H containing the marker ends, both endpoints of each deleted carrier, and all high-degree sites (e.g. original degree >Delta). Thus every other site has degree at least three and at most Delta. Use any rho for which

    max(1,floor((Q-1)/2),
          floor(((2rho+1)*(2 ceil(log_2(h+1))+1)-1)/2)) <= 2U.

The projected near-cycle rank R_J of this carrier-deleted logical graph is at most r by definition: each constructed actual circuit avoids all removed carrier slots. Formula (3) therefore bounds the **logical order of the whole opened atom** by explicit terms in h, r and f. In a dominated case f=0 this is a finite conditional order ceiling not using the bounded-gap or fixed global degree premises of the regional algorithm. The effect is different from counting the physical rank of a carrier's huge interior. In particular when both h and r are bounded, an atom with arbitrarily many sites must have sites beyond each admissible domination radius, or violate the cutoff requirement. For a sequence with fixed rho,Delta and h+r=o(n), for which the offset condition is met, (3) gives a positive population at distance >rho from the labels. The rank term is the explicit obstruction to extending the two-step result by this method.

This does not currently prove such a cap on h, r or f, and it does not give uniform control as rho increases. It identifies the missing alternatives at the maximum degree scale. The bounds on branch sizes and projection girth cannot be used as bounds on physical paths inside private slots.

## 4. Expensive signed connectors: charge the missing powers to rank

There is also a complementary stronger count in the high-price regime of Mabel's [signed connector packing](https://github.com/EvanDashRust/Conjecture-Killers/blob/abcc646c27276119acd5529f99480a375962710e/Research/Erdos64/work/astra63/signed_connector_packing.md). Use genuine physical connectors (not necessarily whole logical slots), each with private support intersecting the others only at named endpoints from h labels, offering interval [l,u] with signed cost w=2l-u<=B and **l>=2B** for an integer B>=1. Closed connectors are permitted if each offered realization is a simple cycle with the common label visited only once. Let S_{B-1} be the actual physical near-cycle rank for offsets 1<=j<=B-1, with S_0=0. Then the total count of these high-price connectors is at most

    4 K h + S_{B-1},                                    (4)

where K is precisely the balanced K4-subdivision constant used in Mabel's connector theorem. This removes the need for each connector interval itself to contain a power. The price paid is true near-cycle rank.

First take one representative per distinct unordered label pair of all nonclosed connectors. There are at most K h such pairs: a balanced K4 subdivision with t projected edges per branch would lift to branches with lower length >=2Bt and signed cost <=Bt, which is excluded by Mabel's [seven-interval proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/abcc646c27276119acd5529f99480a375962710e/Research/Erdos64/work/astra63/disjoint_rails_loss.md#seven-intervals). This part does not require a power in each connector. It uses only independent cycle sums with the stated branch lower and signed bounds. Among connectors whose own interval contains a power (allowing one or two on a path), her parallel argument bounds multiplicity at each pair by three. A closed such connector would already contain an actual dyadic; if the only contained power is below four, the high closed simple circuits are still covered by the no-dyadic test below (their true shortest length is at least three, and signed <=B with l>=2B prevents a lone interval [3,3]).

For a high interval missing all powers, write l=p+s, with p the preceding power of two. Avoidance and high lower length give

    1<=s,   2s+1<=w<=B,    p>=2B-floor((B-1)/2)>3B/2.  (5)

Thus p>=4 whenever such a high missing-power interval exists. Two parallel missing-power connectors with different preceding powers p<q cannot coexist: their summed lower is p+q+s+t <= q+q/2+B-1 < 2q since q>=2p>3B, whereas their summed upper is at least 2(p+q+s+t)-2B>2q. The interval contains 2q, an actual forbidden simple cycle. Hence the high missing-power intervals of each given pair all have the same preceding power p. With m of them, fix one realizing lower path and combine it separately with each of the other m-1 lower paths. Their true simple cycles have length 2p+s_i+s_1 with offset between two and B-1. They give m-1 independent edge vectors: the nonreference path in each has an edge in no other one of these chosen cycles. Different label groups have private edges, so these rank charges add. Each closed connector in the missing-power case itself yields a D+s near-cycle with 1<=s<=floor((B-1)/2), its private edges contributing one independent vector. In the exceptional possible low powers on a closed interval, the minimum cycle length is at least three; if l=3 and the interval avoided every D>=4 then u=3, signed three which violates l>=2B. Thus no closed case evades the preceding-power argument. One uncharged missing-power representative per distinct pair costs at most Kh, and the power-containing multiplicity costs at most 3Kh. All extra missing-power representatives and closed connectors charge S_{B-1}, proving (4).

This count gives a simple rank-sensitive repeated-approach test on the arcs of Mabel's [signed arm access](https://github.com/EvanDashRust/Conjecture-Killers/blob/abcc646c27276119acd5529f99480a375962710e/Research/Erdos64/work/astra63/signed_arm_access.md). Let V positions in q vertex-disjoint path arcs be available, and let F private approaches have distinct starts, labels off the arcs, lower price at least P, signed cost at most t. Divide the arcs into successive windows of L positions, and pair consecutive counted starts in each window, leaving at most one unmatched per window. Each pair joins its approaches through a real segment of the arc, giving a path between its two labels (or a true simple cycle at a repeated label). All supports are private because segments chosen on one arc are disjoint and the approach supports miss all arcs except their starts. The lower price is >=2P and signed cost <=B:=2t+L (take integer t,L>=1). If P>=2t+L, the high-price condition holds. By (4), since there are at most V/L+q windows,

    F <= V/L+q + 8Kh + 2 S_{2t+L-1}.                      (6)

The conclusion is conditional on rank, in contrast to Mabel's four-position power selection which has no rank term. It allows signed cost t comparable to P (provided P-2t grows), where the former rank-free scale condition t=o(P) is not automatic. At common scales with V=O(m), h+q=o(m), P-2t tending to infinity and some L tending to infinity <=P-2t, either these expensive repeated approaches number o(m) or the near-cycle rank at offsets <=2t+L-1 fails to be sublinear. This identifies a concrete source of *many independent* near-cycles in the high-label escape, rather than treating the failure to find a power within one connector as the end of its usefulness.

## 5. Controls and remaining issue

The independent [JS control](Pass378Control.js) and [receipt](Pass378Control.json) verify 1,750 bounded-radius branch systems on 350 synthetic square-free cubic graphs: 11,023 branches, 123 rich, 3,696 boundary and 7,204 poor; every poor branch has a good exit, and the greedy counting and actual private supports are verified across 3,586 selected connectors (337 loops). It checks the short-cycle span and its injective logical expansion in 1,750 projection systems and 180 additional multigraphs, with 1,180 and 1,245 short projected cycles respectively. The numeric tests cover 85,842 short-circuit phase rows (21,428 avoiding), plus 33,358 high missing-power parallel interval pairs (10,566 common preceding powers, 22,792 distinct preceding powers). Synthetic graph cycles are not claimed to be dyadic-free inputs. No Lean certification is claimed.

Mabel abcc646's conditional finite regional search, Clarence 83e9975 and Eastern 55ced8d were unchanged at the start of this pass. The inequalities here give explicit rank requirements at arbitrary fixed radius in low-degree sites and for high signed connectors. They do not yet prove that the rank requirements are impossible in an actual first failure, nor control the degree of the largest logical atom without the stated labels/far/rank terms.

**Unrestricted vertex ceiling remains open.**
