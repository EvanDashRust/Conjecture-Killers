# A density ceiling for actual connections between long logical parents

29 December 2026 UTC. Written proof. The inputs are actual disjoint cycles with private slots and private connectors. A minimum counterexample or a transfer between comparison classes is not required.

## Theorem

Fix 0<epsilon<=1/3, any real a>=0 and any positive integer m. Put g=epsilon/32. For sufficiently large D depending only on these fixed constants, let

    R = ceil(D (log_2 D)^a).

Take any nonempty family of vertex-disjoint logical parent cycles of lengths r in [D,R]. All slots have private physical interiors and supply either a bare edge or all lengths of an integer interval [l,2l+1] with l>=1. Join different parents by a bank of real connectors with all contacts distinct, at most m per unordered parent pair. Their interiors are mutually private and disjoint from every parent and every parent slot. Each connector supplies an integer interval [x,y] of attainable simple path lengths with x>=1 and

    2x-y <= gD.

All these interval choices are independent on the stated supports. There is **no upper price bound**, on either slots or connectors. If the physical graph is dyadic-free, the number E of connectors satisfies

    2E < (2/3 + epsilon) sum r.                              (1)

The same conclusion holds with 2/3+epsilon replaced by epsilon if each parent has chosen physical low A>(1+g)r. A is the sum of the chosen bare and nonbare lows around that parent. In the second statement the numerical g is still epsilon/32.

In the maximum-packing setting of Vivian's Pass 411 one may use m=8 if the logical connectors also have interiors outside the **whole** packing. The elementary monotone subsequence argument for m=25 suffices too. No minimization by phase, price, height or high count is used. The result treats aggregate density, without demanding any specified fraction of contacts at each parent. Unlike the separate physical theorem in AdaptiveParentTurns.md, the scale condition here concerns the **logical** lengths.

The proof extracts many private chains of parents. Each chain has a step-four progression of physical prices longer than a doubling interval. A residue selection on the two end contacts of each chain then gives an actual simple dyadic cycle. Two issues matter. The selection of exits producing a progression must work under adaptive choices of the next parent. Also, a progression of step divisible by an odd prime with all lengths zero modulo that prime would not suffice.

## 1. Retaining usable turns

Orient each parent arbitrarily and assign its contacts increasing coordinates modulo A by summing the physical lows. Distinct contacts have distinct integer coordinates in [0,A). For an arc with chosen low d write [d,d+w] for its actual interval. Then

    d-w = (# bare slots) - (# nonbare slots) <= r.

The two widths on complementary arcs sum to at least A-r. Call a parent light if A<=(1+g)r. Keep a light parent as one vertex of an auxiliary graph. At every other parent partition the coordinates into four half-open sectors of width A/4 and use one auxiliary vertex per nonempty sector. Each real connector gives one edge, between its two indicated vertices. A turn through one sector can use a short arc of low d<=A/4, so the two arc lows d,A-d have doubling slack

    (A-d) - 2d >= A/4.

Here and below the doubling slack of lower and upper values u,v is v-2u. A pair of arc lows need not itself be an interval. The auxiliary graph retains the identities of the original parents. A simple path of auxiliary vertices alone need not lift.

Let n be the number of parents. Give a light vertex threshold (1/3+4g)A and a sector threshold gD. Their total over all vertices is at most

    (1/3+5g) sum r

since (1/3+4g)(1+g)<=1/3+5g. When there are no light vertices the total is at most 4g sum r. If the claimed inequality fails, the number of edges exceeds the corresponding total threshold by at least 10gDn. For any induced subgraph use its edge count minus the sum of its remaining thresholds as potential. Peeling a vertex of degree below threshold increases the potential. After peeling to completion, each retained vertex has degree at least its threshold and the positive potential ensures a nonempty graph. Degrees count multiplicities. A whole parent has at most R incident edges across all its vertices.

## 2. A step-four progression from light turns

The following construction works on nonconsecutive turns as well as consecutive ones. Each contributing parent must be distinct and the allowed exits at each step may depend on all earlier choices.

At a light parent suppose that after arrival at least (1/3+3g)A other contacts are available as exits. Number them by their forward physical low y from the arrival site, giving a set Y in [1,A-1]. Choose one exit and use either complementary arc at its low. The signed difference is A-2y. We first prove an integer fact about all the available exits.

**Difference fact.** Every 4f with 1<=f<=floor(D/2) is a sum of at most 36 signed increments of the form plus or minus (A-2y), y in Y, allowing repetitions in this integer identity only.

Subtract min Y to get a set C with endpoints 0 and H=max Y-min Y. For large D, H>=A/4 and the common divisor d of C is at most two, since all multiples of any integer at least three in [0,H] would number at most H/3+1. Modulo H, take the subgroup generated by C. In its graph of steps C-C every shortest path has at most seven steps. Indeed, translates of C modulo H from two vertices at distance at least two on a shortest path are disjoint. The even-indexed translates each have size |Y|-1>=H/4, and at most four can be disjoint. As d divides 2f, its residue is reachable, so 2f is congruent to a sum of at most seven differences. The absolute value of that sum is at most 7H. Correct to 2f by at most A/H+7<=11 copies of plus or minus H, also differences. Doubling gives the assertion since 2(y'-y)=(A-2y)-(A-2y').

Set

    N = 128R,  F = floor(D/2),  L = ceil((N-1)/F),
    B = 8(2304L+1) ceil(log_2(N+1)) + 1.

Maintain a set S of attainable relative integer sums in I={0,...,4N-1}, starting with {0}. Relative means that a fixed baseline sum of one selected arc low per used turn is subtracted. For a single new exit with unsigned switch size h=|A-2y| we may choose either sign and update

    S <- S union ((S + sign*h) intersect I).

A positive sign appends the shorter arc to the baseline, a negative one the longer. The translate uses the alternative arc. This is one actual exit and one new parent. No repetition from the difference fact is used in the graph.

Let s_i be the four residue counts of S modulo four. Stop when one s_i=N, obtaining a progression of step four and span 4N-4. Otherwise

    T = max_i min(s_i,N-s_i) > 0.

For a shift h>=0 let V(h) count pairs of sites x,x+h in I with precisely one in S. In the class attaining T there are T(N-T) mixed unordered pairs. Thus some k in [1,N-1] has V(4k)>=T/2. Split k into at most L summands in [1,F]. Telescoping the indicator along the intermediate sites gives some f in [1,F] with V(4f)>=T/(2L).

Express 4f by the difference fact. To compare x with x+4f when x<2N, apply the positive shifts first and the negative shifts last. For x>=2N apply the negative shifts first. All intervening sites stay in I since the total absolute shift is at most 36(1+g)R<2N. For each step in a fixed half, translation is injective on the starting sites x. Telescoping in both halves proves

    V(4f) <= 72 max_{y in Y} V(|A-2y|).

Choose a maximizing exit. The gains for the two signs add to V(h), so the better sign adds at least T/(288L) fresh positions. One residue count s gains at least T/(1152L). The potential

    sum_i ln((s_i+1)/(N-s_i+1))

increases by at least ln(1+1/(2304L))>=1/(2304L+1). For 1<=s<=N/2 use T>=s and s+1<=2s in the numerator. For s>N/2 use T>=N-s and N-s+1<=2(N-s) in the denominator. For s=0 a positive integer gain suffices. Other terms never decrease. The range of the potential is at most 8 ln(N+1). This completes the construction within B light turns.

Once complete, on later light turns choose a contact with shorter low d<=(1/3-g)A. It exists since at most (1/3+2g)A+2 coordinates are farther than this. Its two lows have doubling slack at least 3gD. The same slack bound holds at every sector turn by Section 1.

## 3. Many disjoint chains with many choices of end parents

Set

    S0 = ceil(128R/(gD)),
    K = ceil(100(B+S0+20)R/(gD)),    p = D^(-1/4).

Here K and R/D are bounded by fixed powers of log D, hence mK=o(D). Use the nonempty graph left by the first peeling. Select each parent, independently with probability p, as an end parent. Every auxiliary vertex has at least gD/m distinct neighboring parents. The number of selected neighbors has mean at least pgD/m and variance at most its mean. By Chebyshev the expected number of auxiliary vertices with fewer than

    t = floor(pgD/(2m))

selected neighboring parents is at most 16mn/(pgD), since there are at most 4n auxiliary vertices. By summing normalized counts, there is a selection with at most 3pn selected parents and at most 48mn/(pgD) deficient vertices. For example the expected sum of the two counts divided by these respective bounds is at most 2/3.

Keep the selected parents only as potential ends. Remove their auxiliary vertices and all deficient vertices from the graph for chain interiors. This costs at most

    R(3pn + 48mn/(pgD)) = o(Dn)

in potential. End adjacencies recorded before the removal remain available physically. A deficient vertex of an end parent does not invalidate this, because ends are never used as chain interiors.

While potential is positive, peel below-threshold vertices to completion and then grow a chain of K **distinct original parents**. Choose the first edge arbitrarily. At an interior step exclude all edges to parents already used on this chain. At most mK edges are excluded from an auxiliary vertex. Every light turn still has at least (1/3+3g)A exits, because A>=D. Use Section 2, starting a fresh progression construction on this chain and switching to cheap light turns after it succeeds. A sector vertex can continue through the same sector, since gD>mK. The first and last parents have free end turns that may be chosen later using any of their t distinct recorded end-neighbor options. They are not counted toward the B light turns. Delete all auxiliary vertices of the K original parents of the chain at a potential cost at most KR and repeat. Peeling cannot decrease the potential. Thus at least

    5gDn/(KR)

chains are obtained for large D. Their interior parents, including the first and last parents, are pairwise disjoint across the chains. No end parent occurs in their interiors.

Choose one real connector to each of t distinct candidate end parents at each of the two ends of a chain. Among all these candidate lists any fixed end parent occurs at most R times, by distinctness of contacts on it. Select one option from each list independently and uniformly. A chain has equal ends with probability at most 1/t. For a fixed chain, the expected number of earlier chains making the same unordered pair is at most 2R/t^2. Indeed for each orientation of the earlier chains, the total intersections of their first lists with the fixed first list have size at most Rt. Multiply by 1/t^2 for agreement in that list and by at most 1/t for agreement in the other. This also handles coincidences in both orientations by an upper bound. As 1/t+2R/t^2=o(1), some choice keeps at least half the chains after deleting loops and repetitions. The surviving chains give a simple graph on the end parents. Every chain has a fixed actual contact on each end parent.

## 4. Prices on a chain

For each chosen chain we prove that the visits to its K parents and the K+1 connectors, excluding the two turns inside the end parents, jointly supply a step-four progression with endpoints a*,b* satisfying

    b* - 2a* >= 10R.                                      (2)

All selected alternatives have the same two terminal contacts. We use the real intervals on the connectors and may discard their last at most three prices **in total**, since their sum is a single interval that can be trimmed to step four.

First suppose the largest physical parent low A1 in the chain is at least 8R. It is a sector parent. Use its long-arc interval. Its width is at least 3A1/4-R>=5A1/8 and its doubling slack at least -R. If the second largest A2 is at least 4R, take its long-arc interval as well, of width at least A2/2. The total width is then at least A2. Otherwise the first width already exceeds A2. Every remaining turn can use either arc low, and their difference is bounded by A2. Adding each binary choice preserves an integer interval, because the two translates overlap. Its endpoints gain the respective short and long prices. Trim to step four at the end of this turn calculation, losing at most three at the upper end.

Now suppose all A<8R. If there are at least S0 sector turns, choose S0 of them. At each take the interval of the wider arc, of width at least (A-r)/2>=gD/2 and doubling slack at least -R. Their aggregate width is at least 64R, enough to absorb every other binary turn as above. Again lose at most three on trimming.

Finally, when all A<8R and fewer than S0 sector turns occur, at least B non-end light turns were available because K>B+S0+2. The construction in Section 2 has succeeded. Use its entire step-four progression, whose doubling slack is at least -2BR since all its prices are nonnegative and the maximum possible sum on the contributing turns is at most 2BR. From the remaining switches repeatedly take a nonempty group of at most four whose increments sum to zero modulo four. This is possible while four remain, by the five partial sums modulo four. Each group may be flipped jointly. Its total increment is at most 32R, well below the span 4N-4, so it extends the progression without a gap and contributes the individual short and long prices at the two endpoints. Fix any final at most three switches low.

In all three cases at most T0=B+S0+7 turns have been treated specially or are free end turns. Each contributes doubling slack at least -8R, interpreted in aggregate on the progression construction. All other turns contribute at least 3gD each. The connectors jointly contribute at least -(K+1)gD before trimming. Even charging six for trimming, the resulting slack is at least

    3gD(K-T0) - 8RT0 - (K+1)gD - 6 >= 10R

by the choice of K. This proves (2). A huge connector price cannot invalidate this argument because its full interval is retained independently of the chosen turns.

## 5. One simultaneous physical circuit

At each end parent independently choose one of the four coordinate residues modulo four and keep only chains whose contact there has the chosen residue. Each chain survives both ends with probability 1/16. Fix a choice retaining at least that fraction. Keep a largest common residue class of the initial chain prices a* modulo four, losing a factor at most four more. The remaining simple graph has at most 3pn vertices and at least

    5gDn/(128KR)

edges. This is more than six times its order for sufficiently large D, since KR/D is polylogarithmic while p=D^(-1/4).

For completeness, any simple graph with more than six times as many edges as vertices has a cycle of length zero modulo four. Take a bipartite subgraph with more than three times its order in edges by a random cut. In it take a minimum-order subgraph with u>=3 vertices and more than 3(u-2) edges. It has minimum degree at least four by deletion, since u=3 is impossible. It is 3-connected, for a separation of order at most two would give two smaller subgraphs on at least three vertices each, with total edges at most 3(u-2) by adding their bounds. Join two vertices of the same bipartition class by three internally disjoint paths by Menger. Two of the three even lengths agree modulo four, and their sum is zero modulo four.

Use such a cycle in the selected graph. It has distinct end parents. At each use the arc between the chosen contacts in the linear coordinate order, with low equal to the absolute coordinate difference. That low is divisible by four. Its actual interval has doubling slack at least -R and can be trimmed to step four at a loss at most three. The chain lows have one common residue and the number of chains is divisible by four. Hence the total step-four progression starts at a multiple of four and its upper endpoint is at least twice its lower endpoint by (2). It contains a power of two. Every chosen physical route is simple. Different chains use different interior parents and private connectors, the end parents are disjoint from them, and each end parent is visited just once. This finishes the proof.

## 6. What this rules out and what it does not

For a maximum packing whose logical lengths lie in the stated range, a dense family of direct surplus edges is excluded as soon as its usable contacts exceed the weighted threshold in (1). If every parent carries substantial nonbare price, any fixed positive usable density is excluded. The same applies to short signed-cost routes through the complementary forest if they really are private. An individual long price, a mixture of phases and very large girth of the parent graph require no further hypotheses.

This does not bound the number of short parents, the incidence into much shorter or much longer parents, or shared high contacts. In particular a count of all forest tokens cannot replace the usable bank in (1). The theorem alone gives no absolute packing or circumference bound.
