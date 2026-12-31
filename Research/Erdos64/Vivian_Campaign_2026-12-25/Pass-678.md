# Pass 678 — independent switch cubes with one fixed outside pairing

31 December 2026 UTC. Mabel's [fixed_pairing_rank.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/81e7ccc0bfcb21261f988dc965af959f7639efc8/Research/Erdos64/work/astra63/fixed_pairing_rank.md) gives a linear **nested chain** of connected switch states with one fixed outside pairing. Her new [uniform_switch_rank.md, pinned 61107992](https://github.com/EvanDashRust/Conjecture-Killers/blob/61107992508a37f74f2ef743c2e4c66b14f969f1/Research/Erdos64/work/astra63/uniform_switch_rank.md) uses that chain with small same-sign steps, or variable palettes of suitable gcd/residue, and a separate short reserve, to rule out excessive rank on sufficiently long cycles. In [Pass 677](Pass-677.md) we obtained an independent binary cube of almost square-root rank and a polynomial exact equal-step bank by arithmetic differencing; we deliberately did NOT claim its outside pairing was fixed.

Here we combine the two types of information. A large circuit rank supplies **independent groups with the same actual outside pairing for every subset**, not just a sequence of connected states. If we permit more than a constant number of fixed switches in the new reference, the rank dependence remains almost square-root for a bounded number of outside strands. This enables equal-step banks within a genuinely reservable region even when its switches reorder the strands. We do not claim that an arbitrary palette yields a short enough step or a wide enough progression to force a dyadic.

## 1. Statement and boundary test

Use Mabel's reference circuit and two-pairing switch matrix A. Each ordinary switch is visited exactly twice. Principal nonsingularity over the binary field is equivalent to one circuit. Designate h>=1 pairwise disjoint nonempty outside strands carrying no switch visits, with their 2h named end ports; cutting them exposes a path pairing in the region. Put f=2(1+choose(h,2)), r=rank(A), and L_r=1+floor(log_2 r) for r>=1.

**Fixed-pairing cube.** There are disjoint groups of at most four switches, and a disjoint fixed set, so that the fixed set plus **every union of groups** gives one circuit and exactly the same pairing of the named outside ports. The common pairing need not be the original one. The group count is

    Omega(sqrt(r/(f^3 L_r)))-O(1).                         (1)

The number of fixed switches can be bounded by twice the number of groups plus one. If instead one insists on at most two fixed switches, the group count is still

    Omega((r/(f^3 L_r))^(1/4))-O(1).                       (2)

Both constants are absolute. In particular (1) has the same almost square-root-rank dependence as the unrestricted independent-group theorem of Pass 677 when h is fixed. The new groups may need four switches rather than two.

Use Mabel's [test switch encoding](https://github.com/EvanDashRust/Conjecture-Killers/blob/81e7ccc0bfcb21261f988dc965af959f7639efc8/Research/Erdos64/work/astra63/fixed_pairing_rank.md#2-recording-the-outside-connections), with two tests for each other strand relative to strand 0 and fixed distinct visits in known order. In the extended binary matrix write

    [ A    B ]
    [ B^t  D ].

The test principal matrix in a connected state determines the direction and order of the outside strands, therefore their named-port pairing. With a nonsingular principal selected set S, it is changed precisely by the symmetric response

    B_S^t A[S]^{-1} B_S.                                  (3)

This follows by Schur complementation on the chosen real switches; tests are purely abstract bookkeeping, always unchanged, and have no lengths. At the reference tour, each ordinary switch's two visits lie in gaps between the h outside strands. The row of B depends only on the unordered pair of distinct gaps, or is zero if both visits lie within the same gap. This is the same encoding as the cited chain theorem.

Color ordinary switches by their diagonal and unordered pair of distinct gaps (merge all same-gap cases into one zero-gap class). At most f colors. In a class their B rows are identical. Cut the displayed word at an outside strand. In a class whose visits lie in two fixed distinct gaps, all interval representations have their first visits in the earlier gap and their second visits in the later gap; they share a common interior. Consequently a nonalternating subfamily of such a class is not an arbitrary forest but a **strictly nested chain**. This stronger property is why a constant outside response can be retained with many independent choices.

## 2. A homogeneous family with the same exterior color

Choose a nonsingular principal block of order r (a coordinate basis modulo the symmetric form radical). At least r/f switches have a common color in the original reference. Apply the [balanced endpoint-median coloring of Pass 677 §2](Pass-677.md#2-a-larger-homogeneous-family-without-a-ramsey-loss) to this class. It supplies a homogeneous alternating or nonalternating family H of size

    k >= sqrt(r/(f L_r)),

with a common diagonal and a common exterior B row b. The following cases use the whole original block only as a nonsingularity license; every group is formed from actual coordinate switches.

* Nonalternating with diagonal one: A[H] is the identity. Group switches into pairs. Any union is nonsingular and its response (3) is |S| bb^t=0 since the union has even cardinality.
* Alternating with diagonal zero: any even subset has A[S]=J+I, which is its own inverse. Its response is again zero because \(1^t A[S]^{-1}1=0\). Group into pairs.
* Alternating with diagonal one: hold one family member on. Its pivot changes the remaining word by reversing the segment between visits and turns the remaining homogeneous block into a nested zero block. The whole remaining principal matrix is nonsingular by Schur complementation. The updated B row for every other H member is b+b=0, since its mutual entry with the held member was one. We now work in the reference with this one switch frozen.
* Nonalternating with diagonal zero: H is a laminar zero principal block; its B row is either zero (same-gap color or incident test row zero), or it is a nested chain (two distinct gaps).

In the zero-row cases the laminar forest extraction in [Pass 677 §3](Pass-677.md#3-a-laminar-forest-gives-linearly-many-independent-pairs) gives at least |H|/12 groups that pair one H index with one outside column, with an invertible mixed square matrix T for every subset of pairs. Indeed the selected principal matrix is

    [ 0    T ]
    [ T^t  U ],

with nonsingular T. Its inverse is

    [ T^(-t) U T^(-1)    T^(-t) ]
    [ T^(-1)            0      ].

The H rows of B are zero, so (3) is zero regardless of the B rows of the other members. This proves both assertions in these cases (possibly after the one initial frozen switch). All that remains is a nested zero block with common nonzero B row.

## 3. A triangular interval matrix with common test colors

Order the nested family H from outside in. The H rows against the rest of the nonsingular block are independent. For any other switch, its ones on H are consecutive: the H intervals containing each of its two visits form prefixes of the nested chain, and their symmetric difference is one consecutive range. The first row is a first one of some column because its row is nonzero. At every boundary between adjacent H rows, their distinctness gives either a first one at the later row or a last one at the earlier row. Distinct start and end events count separately; no event can witness two different boundaries. Thus the number of distinct first rows plus distinct last rows is at least |H|.

Take the larger class of such rows and match each row to a witnessing outside switch column. First witnesses use the outside-in order; last witnesses use its reverse. The columns must be distinct because their first (respectively last) one is unique. We get at least |H|/2 matched pairs of actual switches, with triangular mixed matrix having unit diagonal. Thin the matched columns to a common diagonal e and common B row c. There are at most f possibilities, by the physical test-color property. At least

    p >= k/(2f)

pairs remain. They keep their order. Since the selected H rows form an ordered subchain, the ones of each thinned column are precisely a **consecutive range beginning at its own row**. Write R_i>=i for the last one of column i. The mixed matrix has

    T[j,i]=1 iff i<=j<=R_i.                                (4)

Every selection of matched pairs restricts this matrix to a nonsingular lower triangular matrix. The same B row b on the H side, and c on the other side, and the same diagonal e on the latter side are retained for all selections.

For any nonempty selection of pairs, use its restricted T and put \(u=T^{-1}{\bf1}\), \(q={\bf1}^t u\) in the binary field. The response of this principal block is

    q [ e b^t b + b^t c + c^t b ].                         (5)

Here b,c are row vectors of test entries. Indeed the lower-right block of the inverse is zero. The mixed contribution is \(q(b^tc+c^tb)\). The upper-left contribution is \(u^t U u\, b^t b\), and \(u^t U u=e\sum u_i=e q\) since U is symmetric over the binary field and its diagonal is constantly e. Thus the only response datum left is one bit q. This exact formula does not assume anything about the off-diagonal entries of U.

## 4. Greedy sentinels make every subset have the same response

This is the main new step. View column i in (4) as the closed interval [i,R_i] on the matched-pair index list. Starting at the earliest remaining index, retain it as a fixed sentinel and put every following index up through R_i in its optional block. Then repeat at the next uncovered index. The sentinel intervals are pairwise disjoint. Every optional index is covered by precisely one earlier sentinel interval. Each optional column may itself extend much farther, even across many other blocks. That does not affect the argument.

Suppose first the number of optional indices is at least the number of sentinels. Hold all sentinel pairs on, and let every optional pair be an independent two-switch group. For any selection containing the sentinels and any subset of optional indices, solve the restricted triangular equation \(Tu={\bf1}\) in its inherited order.

* A sentinel row sees no earlier sentinel one. If earlier optional coordinates are zero, its coordinate must be one.
* An optional row sees exactly one earlier sentinel one, so its coordinate is zero, assuming earlier optional coordinates are zero.

Induction gives \(u_i=1\) at exactly the sentinels and zero at every selected optional index. This is true even if an optional column reaches many later rows: its coordinate is zero, so it contributes nothing to those equations. Thus \(q\) is the number of fixed sentinels modulo two, the same for **every** subset of optional pairs. The full principal block is nonsingular for every choice because T is triangular with unit diagonal, and (5) gives identical test response, hence identical real named-port pairing. There are at least p/2 independent groups and at most that many fixed pairs.

Otherwise the sentinels outnumber the optional indices. Discard the optional ones and keep the sentinel indices only. Their disjoint intervals make T the identity. Group the sentinel pairs two at a time (four switches in each group). Every union has an even number of matched pairs, so \(q=0\). Once again all choices are nonsingular with constant response. There are at least floor(p/4) independent groups and no fixed switches in this case.

This gives (1) since p>=k/(2f). In the earlier cases the counts are no worse. In the greedy case with many fixed pairs their count is no larger than the number of optional groups; thus the number of fixed actual switches is at most twice the group count. The initial pivot case has at most one fixed switch. The stated count bound follows.

The key distinction from a constant-response **chain** is that the fixed sentinel choice works simultaneously for every subcollection, not merely when successive changes occur in an assigned order.

## 5. Version with at most two fixed switches

If holding many sentinels would be inappropriate for a particular geometry, there is a weaker bound with a small fixed set. Use the interval graph of [i,R_i]: two indices i<j are adjacent iff T[j,i]=1. An interval graph on p vertices has a clique or independent set of size at least sqrt(p). Indeed color by maximum simultaneous overlap using greedy interval coloring in increasing left endpoint order (reuse a color only after its previous right endpoint is smaller than the next left endpoint). If the overlap number is omega, one color has size at least p/omega, and omega is attained by an actual clique.

On the independent case T is identity on all chosen rows and columns; pair the matched pairs, obtaining constant q=0. On the clique T is the all-ones lower triangular matrix, and for any nonempty subset \(T^{-1}{\bf1}\) has first coordinate one, all others zero. Hold one matched pair; then every subset of the remaining individual pairs has q=1 in (5). At most two switches are held. The count is Omega(sqrt(p))-O(1), i.e. (2); the other cases of §2 need at most one fixed switch and already exceed this rate.

## 6. A reservable exact equal-step progression

Assume all actual switched states under consideration have positive integer individual savings, with every physical switch supported privately as required in Mabel's circuit model. We do not infer such signs from rank alone. The groups from (1) have at most four switches and positive aggregate savings. The common fixed set defines a genuine connected base choice (possibly with many changes). Every subset of independent groups yields a genuine connected choice with the same external port pairing. Thus the exact repeated-step extraction of [Pass 677 §5](Pass-677.md#5-turn-arbitrary-integer-savings-into-an-exact-arithmetic-progression) applies **inside this fixed boundary pairing**. For bounded h, polynomially large rank in n and polynomially bounded individual physical prices, it gives a polynomial-size bank at a common positive step d, all on the same named outside pairing. For each recentered group its two states are assignments inside disjoint original supports, so this cannot alter the equality of outside pairing between subsets.

There is a useful geometric difference from Pass 677. Suppose the switches are all supported in a physical region of order U meeting the reference cycle in a bounded number of arcs, with their fixed outside paths between. Take one of the new connected states as reference \(C'\). The region meets \(C'\) in the simultaneous disjoint paths of its **new** fixed pairing; those are the arcs to reserve. All subsequent equal-step choices are then realizations of that identical boundary pairing in this physical region. They can be frozen for Mabel's outside descent exactly as [reserved_arcs.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/1f6658d6df9d625d28808596a02f9fd897b3c9ad/Research/Erdos64/work/astra63/reserved_arcs.md#1-holding-private-regions) requires. This does not mix its original pairing with the new one. All outside strands are unchanged, so \(C'\) shares them with the original actual cycle and remains in the same ambient block. The length change is bounded by the order of the private region, independently of how many switches are held. This is why the larger sentinel fixed set in (1) does not invalidate a small-order physical reservation.

Explicitly, if the region's price list contains the exact progression

    a+d[0,K] (integers)

and a separate private reserve in an unchanged outside strand provides an integer interval of width H, then for d<=H+1 their sum contains a consecutive interval of width Kd+H. If the total physical reserved order and arc count obey the cited W and h limits, and Kd+H>=g'-1 for the descent cutoff g', this contradicts dyadic exclusion. Thus such a bank under those geometric conditions must either have a step larger than the available reserve can bridge, or insufficient width. Other hypotheses of that theorem, including the low-site, damage and original block distance bounds, must still hold.

A further exact **two-bank arithmetic** condition can help when no individual step is small. If two independently supported fixed-pairing regions supply steps d_1,d_2, counts K_1,K_2, put d=gcd(d_1,d_2), p=d_1/d, q=d_2/d. Suppose K_1>=q-1 and K_2>=p-1. Their joint savings contain every d-multiple in the central range

    d(p-1)(q-1) <= value <= K_1 d_1 + K_2 d_2 - d(p-1)(q-1).

Proof after dividing by d: for a target t in the range choose the unique x_0 in [0,q-1] with p x_0 congruent to t modulo q. At x_0 the complementary integer y_0=(t-p x_0)/q is nonnegative (the lower bound makes it strictly greater than -1). The last x in [0,K_1] of that same residue is at least K_1-(q-1). Its y is <=K_2 by the upper target bound. Along the sequence of permissible x values, y falls by p; taking the first y<=K_2 gives y>=K_2-p+1>=0 if y_0>K_2. Thus both bounded counts can be met. This uses only independent choices on the two simultaneously reserved real regions. With a third compatible reserve of width at least d-1 the central grid becomes a consecutive interval, again subject to the physical reservation budget. No pair of numerical grids is added unless their actual path choices are compatible.

The new cube does not supersede Mabel's linear chain result for bounded prices. In particular [uniform switch rank](https://github.com/EvanDashRust/Conjecture-Killers/blob/61107992508a37f74f2ef743c2e4c66b14f969f1/Research/Erdos64/work/astra63/uniform_switch_rank.md) can exploit a linearly long chain under its small-step or palette-residue conditions, whereas our independent bank is only almost square-root rank before differencing and weaker after. Its additional feature is independence with a fixed physical outside pairing, needed to combine arbitrary equal-step choices with other genuine reserved menus.

## 8. Finite checks and remaining target

[Independent controls](check_pass_678.js) and [receipt](check_pass_678.txt) checked the actual named-port pairing directly by cutting the port circuit at the designated strands, and independently computed the binary test-matrix response. They cover 65,300 word/diagonal instances across the two versions, 150,934 subset-state checks, 6,020 nonzero-color nested cases, and 160 specifically constructed nested-column fixtures for the two triangular response outcomes (each run for both versions). The greedy sentinel variant is included, as are both kinds of fixed pivots. The two-bank arithmetic separately checks 1,795 bounded coprime grid pairs and 260,747 central-grid prices. These controls test finite algebra and arithmetic, not the existence of the required large physical rank/regions on an arbitrary minimum, not a Lean proof, and not a dyadic capture.

The remaining difficulty is to obtain actual reserved banks of sufficient width and compatible residues (or to force a contradiction from their absence), together with ensuring the long-cycle hypotheses hold at every hypothetical large minimum. Mabel's uniform rank bound and the physical owner-damage results restrict possible configurations but do not give an absolute order/circumference ceiling yet. Alice's original sharp three-return and two-cycle breakthroughs are retained in the campaign. No unrestricted proof or independently verified counterexample is claimed.
