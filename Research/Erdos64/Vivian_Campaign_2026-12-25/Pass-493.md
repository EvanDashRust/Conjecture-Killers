# Pass 493 — Automatic parity alignment and finite progression tests on real dirty routes

29 December 2026 UTC. Continue [Pass 492](Pass-492.md), with Mabel's [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63) unchanged. An independent checkpoint identified a useful selectable residue at the short negative-one labels. We incorporate it and give two new finite price-to-geometry tests for an actual route: (i) independent bounded gcd-four variations give literal step-four packets, combined with a metric selection theorem tolerant of **varying endpoint prices**; (ii) a signed-size seed in an actual congruent route activates a whole step-four interval, even when most other slots have larger difference gcd. These tests do not assume ordinary raw-interval properties for the congruent folded-core child networks. We have not yet proved that every growing dirty band supplies either kind of route.

## 1. Actual modulo-four flip at the negative-one boundary labels

Keep Pass 492's matching from distinct clean sites to distinct dirty boundary anchors. Restrict this section to the matched **nonbare** child slots of one actual internal g=4 band. Its genuine skeleton phase function takes values 0 and 2 modulo four (after selecting an origin), and every true middle path confined to internal band links has residue phi(z')-phi(z). As in Pass 492 all selected nonbare matched supports are private off the actual folded apex v and avoid the other dirty labels internally. A route using only the dirty slots therefore misses their interiors.

At any matched label z where the short-slot comparison gave near-price P-1 rather than an exact power, the actual slot is z-w-c with a both-leaf full private w-to-v arm. The triangle test of Pass 492 supplies true w-to-v price P-2; the distinct-inward-tip cap test separately supplies a true w-to-v power P_0. Since the two inward tips were distinct, P_0>=4 (there are two genuine leads and a positive interior path). Both are actual complete passages. Using the **same existing unit z-w** on either choice gives two genuine z-to-v prices

    P-1 = 3 mod 4,        P_0+1 = 1 mod 4.

Here P>=4 as well; in fact the nonbare P-2 choice has length at least three. These are independently selectable alternatives in the same support, not two simultaneous arms, and the two exponents need not agree. This is stronger than merely having a separate nearby exact-power proxy: the original *dirty label* itself has both odd residues within the same uniformly bounded-price support. Both lengths are at most B_T+1, where B_T is the cheap-support order bound of Pass 492.

For a real internal band group the nonbare matched labels into three classes:

* the exact even-power access of length l has l+phi=0 mod four;
* the exact even-power access of length l has l+phi=2 mod four;
* the label has the just-proved odd-residue flip.

Each of the even classes is pairwise aligned: using both specified accesses and any genuine middle path inside the band gives total residue zero mod four, since -phi=phi in the two-valued phase group. In the odd class, at each label choose a **left** access with l+phi=1 and a **right** access with l+phi=3. Both choices exist at each site. Then every ordered pair is aligned with any true middle passage in the band. In particular the largest of the three classes has at least ceil(m_band/3) distinct actual boundary labels, with genuine independently selectable endpoint prices at most B_T+1.

For an exterior step-four middle progression [l,u] joining any such pair, the combined access cost c is positive and at most

    C = 2(B_T+1).

Its shifted prices are aligned with powers of two. Consequently

    u-2l >= C-4                                             (1)

is impossible: the actual endpoint-aligned interval [l+c,u+c] in step-four units has upper end at least twice its lower end minus one unit after dividing by four, and therefore contains a dyadic. This removes the endpoint congruence qualification for an explicit subbank. It does not prove that a sufficiently large dirty band supplies the required progression.

Do not extend the flip blindly to a bare seam match. A special helper that itself is a both-leaf negative-one strand gives the two-unit real prefix into w and hence even choices P and P_0+2 of residues zero and two. But this can cross real bands and may use another anchor; the matched-seam privacy and actual phase conditions must be checked separately. The main bank here uses only nonbare matches with labels in one internal band.

## 2. A variable-endpoint version of the finite dyadic selection lemma

The useful feature of the above grouping is that individual access prices may be different at every label (and in the odd class left/right choices need not be equal). There is no need for a further pigeonhole loss to obtain one exact common end correction. The following extension of Mabel's [discrete_scales.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/discrete_scales.md) sharp nested-scale count handles different bounded corrections directly.

Let actual reference coordinates be integers

    0=F_0<F_1<...<F_(r-1)=M,      r>=2,
    rho=r/(M+1).

Suppose a fixed positive integer a is given. For every eligible dyadic target D and for **every ordered pair** i<j, the available actual lengths include

    F_j-F_i+c_(ij,D)+a u,       0<=u<=j-i,                  (2)

where |c_(ij,D)|<=C, and the base term is congruent to D modulo a. We allow the correction to depend on the pair and on the target, but all the displayed lengths for a given pair really are available. For the applications below a=4, every dyadic D>=4 is eligible, and c is the sum of genuine bounded endpoint accesses. No same exponent at different labels is assumed.

Put b=ceil(log_2(4096/rho)) and let T_pad be the least power of two at least M+1. Consider eligible dyadics satisfying

    D>=2^b max(1,C),       16D<=T_pad.                       (3)

All but at most

    2 * 1024^2 * (b+4) * log(2/rho)                         (4)

of those scales have a realization for at least r/2 distinct left indices. The bound is deliberately loose; natural logarithm in (4).

### Counting regular parents, with variable corrections

At such a scale partition the padded interval into dyadic parents of 16D integer sites and each parent into dyadic children of s=D/2^b sites. Then s>=max(1,C). Define N_0=D-C. We have D/2<=N_0<=D. Call a parent regular if its count p of reference marks is at least D rho and the distribution of its marks on children has total variation at most 1/1024 from the uniform distribution.

For a mark in a child indexed u in the first 14D sites of a regular parent, use as target child

    v=u+floor(N_0/s)-1.

This is a later child within the same parent. For any left and right mark in those children, their reference separation satisfies

    N_0-3s < F_j-F_i <= N_0.

The base term in (2), even with the largest allowed correction, is at most D. Its deficit from D is at most 2C+3s<=5s. Notice that **both signs and every pairwise choice of correction** were allowed: the target child was selected using the common bound C, not a common correction.

The complete children between the source and target cover at least D/4 sites. Their reference mark mass is at least p(1/64-1/1024) by regularity, which exceeds 5s since p>=D rho and 2^b rho>=4096. Hence j-i>=5s. Provided there is a right mark in the target child, the exact congruence in (2) lets an available unit of the step-a bank reach D: (D-base)/a is a nonnegative integer at most j-i. This is an actual cycle/length choice, not a rounding of the price.

Empty target children have uniform mass at most 1/1024; the translation u→v is injective on children, so their source cells lose at most 2/1024 actual mark mass in a regular parent, by the uniform and variation bounds. The omitted final two D-sized chunks cost at most 1/8+1/1024. Thus over four fifths of the marks in each regular parent are successful left indices. The argument is uniform in every bounded family c_(ij,D).

### Entropy budget, including the endpoint correction cutoff

If a scale has fewer than r/2 successful left indices, less than 5/8 of the total marks lie in regular parents. All parents with p<D rho together contain at most T_pad rho/16<r/8 marks. Thus more than r/4 of the total mass belongs to parents that pass the mass test but exceed the variation bound.

Use the standard dyadic entropy of reference counts. At any dyadic partition into cells I let

    Phi = sum_I (p_I/r) log(p_I T_pad/(r |I|)),

omitting zero terms. It increases from zero at the top cell to log(T_pad/r)<=log(2/rho) at integer singletons. The increase on refining each parent to its children is the mass-weighted relative entropy of its conditional distribution against the uniform distribution. The relative entropy is at least twice the square of total variation, by grouping positive-discrepancy children and applying convexity to the resulting two probabilities (as in the cited count). Thus a failing scale costs at least 1/(2*1024^2) in entropy increase over its b+4 consecutive refinement levels. A level is charged at most b+4 times as the dyadic D varies. This gives (4), with no appeal to a common endpoint price or to actual graph regularity.

In a dyadic-free graph realizing (2) for every D>=4, all eligible scales fail. Counting the scales of (3) therefore yields the explicit structural restriction

    log_2((M+1)/max(1,C))
       <= b+4+2*1024^2*(b+4)*log(2/rho).                (5)

If the processed range is empty, the left side is already less than b+4 because T_pad>=M+1. Otherwise the number of powers in (3) is at least log_2(T_pad/max(1,C))-b-4, including rounding at the lower cutoff. No absolute size is inferred when C or 1/rho grows. A fixed upper bound on C and a fixed positive lower bound on rho, however, give a finite bound on M. Quantitatively the mean reference span per mark must grow at least exponentially in a constant times the square root of log(M/max(1,C)) along an unbounded family with fixed or substantially smaller endpoint budget. This is an extension of the prior selection count to actual variable endpoint choices, not a new probabilistic assumption.

## 3. Real step-four switch supply from bounded independent variations

We next specify one way a real dirty route can satisfy the previous test. Every selected passage is inside an actual private child slot through its two real poles. The concatenating skeleton route is simple and inside the one actual internal band. It has no access-arm interior in common with the nonbare matched labels, since those access supports belong to distinct retained cheap links and the present route uses the dirty links. At reference choices any intermediate original dirty anchors can be visited, but no other marked support is reused. All changes below alter only the interiors of their own distinct slots.

A switch of increment 4d means two true terminal passages whose actual lengths differ by exactly 4d>0. Their smaller length can be fixed as a reference. The two choices need not be the menu extrema. All normalized increments in the following finite argument are positive integers.

### Finite packet lemma

Let S be a nonempty subset of {1,...,H} with gcd one. Suppose there is a bank of genuine independent switches containing at least H copies of each generator d in S, of physical increment 4d. Then some two actual choices on a subpacket, using **distinct original slots**, have total prices differing by exactly four.

If a=min S is one, use one occurrence. Otherwise in the finite cyclic group Z/aZ the positive residues of S generate the full group. The directed graph of adding these residues is strongly reachable from zero (a finite submonoid of a finite group is its subgroup). A shortest route from zero to residue one has at most a-1 positive additions, hence their sum U<= (a-1)H and U=1+q a for an integer 1<=q<=H. The route never needs the zero residue a as a generator. Take at most H independent switches for these positive additions, and q other switches of increment 4a. Using the first set of increments and not the second, or the second and not the first, gives two true sums differing by four. The two configurations of the packet are available independently of choices in other slots. The shorter one is a legitimate physical reference.

The proof gives a convenient alternative where we do not already have prescribed counts of each generator. Suppose at least 2H switches can be selected from distinct slots all having the same available normalized positive difference set S⊂{1,...,H}, gcd one. Each of the at most (a-1)+q<=2H individual additions may use a different slot, because every one of these slots can supply the required chosen difference. Both reference passages for a given difference are actual; choose them once before assembling the packet. We do not need one slot to realize several distinct differences simultaneously.

There are at most 2^H possible normalized difference sets. Thus any bank of at least 2H·2^H independent variable slots, each with normalized width <=H and difference gcd one (after division by four), contains a packet of this type by pigeonhole. This is a very generous finite threshold, but it neither assumes an actual step-four change in any single slot nor an interval in its full menu. It also works for expensive absolute prices with bounded **difference width**.

### Apply the metric test to a dirty route

Choose an ordered subsequence of aligned dirty labels of §1 on one actual simple dirty-link route. Suppose there is, between each pair of successive retained labels, an independent actual step-four switch (or a packet as above producing two actual choices with that difference). The supports of all packets are disjoint, avoid the selected boundary accesses, and preserve the same real route endpoints and intermediate anchors. Choose each packet's shorter configuration as reference, giving actual physical coordinates F_i of the retained labels along the reference route. Between any two labels i<j, the j-i intervening packets can be independently switched, giving actual increments 4u for 0<=u<=j-i.

Choose their aligned access pair from §1. The resulting true cycle lengths are exactly of the form (2), a=4, with bounded positive endpoint correction c_(ij)<=2(B_T+1). All such lengths are residue zero modulo four, even if the common end cost changes from pair to pair. These are genuine simple cycles whenever a target is reached, because the path is in the dirty-slot graph and the selected access supports were on the nonbare matched cheap slots with distinct labels. No artificial shortcut or unfolded apex identification participates.

The finite metric estimate (5) now applies directly. In particular:

* At fixed cheap threshold T, with a uniform positive lower bound on the retained label density along this reference path, arbitrarily long packet-rich dirty routes are impossible.
* More generally their reference mean span per retained mark must escape at the rate quantified in (5) if C remains fixed. This is an explicit geometric/price bottleneck, not a conclusion from the existence of only one switch somewhere in a region.
* We do not require the mean of the *maximum* passage prices along the route to be bounded. The relevant span M is the true fixed reference obtained after the packet choices. If its mean grows rapidly, (5) may be compatible with arbitrarily large M and the relative reduction does not close that branch.

This supplies a bounded-width, actual gcd-four variation test even when every individual dirty slot has much larger prices than the endpoint budget. It does not assert that a general dirty R component supplies an ordered route with a sufficient number of retained labels or recurrent gcd-four packets. If the true variations in a region instead all lie in a larger lattice, the above gcd-one packet argument is not automatically applicable.

## 4. A separate signed-size seed for full step-four intervals

There is another route to actual progressions when the usable changes have **unbounded individual widths**, but no single one dominates. We transfer Mabel's integer amplification argument to congruent physical F-child menus, rather than assuming that these are ordinary bodies.

Let A_i be a complete genuine terminal menu of a physical two-terminal child network on a fixed simple path in the dirty graph. All its values have one residue modulo four. Write a_i=min A_i, b_i=max A_i=m_i, and w_i=(b_i-a_i)/4. Assume each child can be independently substituted along this path without touching other selected slots, retained labels or the two actual bounded access supports. Treat bare or fixed-price real pieces as constants. Let H>=max_i w_i, H>=1 integer.

Normalize A_i to Q_i=(A_i-a_i)/4, a finite set of nonnegative integers of width w_i. The normalization is a numerical operation only; its distinct ordinary sums correspond exactly to true independent passage choices on restoring the factor four and fixed minima. The cardinality of its signed set 3Q_i-Q_i is the same as the original 3A_i-A_i.

A useful **physical sufficient signed-size condition** is available for congruent children whose number of low-degree sites in the physical graph is not too large. Let z_i count all their physical vertices of degree below three (including the poles if low). By Mabel's [linear_signed_count.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/linear_signed_count.md), for an actual graph below N,

    m_i <= 100000 L_i (|3A_i-A_i|-1) + 5z_i+1,
    L_i = 1+ceil(log_2(m_i+1)).

Thus whenever 5z_i+1<=m_i/2 and w_i>0,

    |3Q_i-Q_i|-1 >= m_i/(200000 L_i)
                  >= c w_i / log(2w_i),                  (6)

with an absolute c>0. The last comparison uses m_i>=4w_i and the eventual monotonicity of x/log(2x) (small widths can be absorbed into c). There is no ordinary-body degree condition beyond the actual stated low-site count: in particular we are not substituting a raw V or W interval into a congruent child that may have many bivalents. Condition (6) itself can be checked directly from the actual menu, or supplied by any other valid physical signed-size theorem, without the sufficient low-degree inequality.

Call a seed menu nonconstant with difference gcd exactly four in physical units (gcd one after normalization), that satisfies (6) with a common fixed c>0. Let W_seed be the sum of their normalized widths along this route. The signed-size argument concerns ordinary independent sums only; no signed numerical expression is a physical path.

### Activation with a seed subset only

There is an absolute constant C_c, depending on c, such that if

    W_seed >= E(H):=C_c H log(2H),

the ordinary sum of **all** the normalized route menus contains a full integer interval with endpoint losses e_L,e_R>=0 satisfying e_L+e_R<=E(H). Here losses are measured from zero and the total normalized width.

Proof: group distinct seed menus by stopping whenever their total normalized width first reaches H, leaving at most one short packet. Each complete packet is a single ordinary sum B, of width in [H,2H] and difference gcd one. The signed identity 3B-B=sum(3Q_i-Q_i) and elementary integer sumset addition imply

    |3B-B|-1 >= sum_i (|3Q_i-Q_i|-1)
              >= c H/log(2H).

Apply the integer amplification theorem in Mabel's [logarithmic_amplification.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/logarithmic_amplification.md#the-integer-argument) to these packets (parameter of order log H). With sufficiently many complete packets, O_c(log(2H)) of them already give a true full integer interval of width at least 2H. The total normalized widths used in this seed are O_c(H log(2H)); choose C_c to cover the cost and the bounded-small-H regime. The W_seed hypothesis can be taken sufficiently large to ensure enough complete packets and not merely the uninformative short-packet case.

Every other slot now extends the interval by its entire normalized width, using only the two actual extrema: if a full interval has width at least H and a menu width w<=H, its shifts by zero and w overlap or abut. This holds whether the unused slot is a seed, a nonseed with larger difference gcd, a sparse menu, or a singleton. The initial seed packet cost bounds the total two-endpoint losses; all other widths are added with no further loss. Restoring factor four and minima gives a genuine step-four progression

    [ alpha + 4e_L,  beta - 4e_R ]_4,                     (7)

where alpha,beta are the full route minimum and maximum sums of physical prices including any fixed real portions. Independence of the actual slot substitutions is exactly the physical hypothesis required by the integer amplification.

This removes a potentially wasteful prerequisite: there is no requirement that every expensive child link individually have gcd exactly four or meet the signed-size test. Only the seed width large enough for activation needs it; **all** smaller-width congruent menus after activation contribute their full extrema.

An alternative seed is a collection of disjoint actual packets with packet width in [H_0,2H_0], gcd one in normalized units and signed cardinality at least c' H_0/log(2H_0), where H_0>=H. These can combine proper gcd multiples when a single child's menu does not have gcd four. The exact gcd of an ordinary sum is the gcd of the constituents' difference gcds (fix all other choices to take each individual difference); to obtain gcd one from a family whose gcd is one takes at most 1+floor(log_2 H) specially chosen nonconstant menus of width at most H, successively reducing the gcd by a factor of at least two. Other menus of the same packet can supply the signed-width mass by elementary addition. This explains a possible packet construction, not a claim that there are enough *disjoint* such gcd-corrected packets on an arbitrary real route. The same activation proof applies with H_0 in the error.

## 5. A finite high-ratio exclusion and an explicit escaping alternative

Apply (7) to an actual dirty route between two labels of the aligned bank of §1, with end budget C. Its physical excess before paying the seed losses is beta-2alpha. The two endpoint losses reduce that excess by

    4e_R+8e_L <= 8 E(H).

Hence both

    W_seed >= E(H),
    beta-2alpha >= C-4+8E(H)                             (8)

would force a genuine step-four-aligned dyadic by (1). No additional price-phase matching is needed. This is a new sufficient interval-generation test using actual signed growth, not a supposition that an expensive congruent child already offers a dense progression.

In particular take a sequence of real routes with beta growing, beta/alpha>=2+delta for fixed delta>0, fixed endpoint budget C, and largest normalized individual width H=o(beta/log(2beta)). Then the second inequality in (8) holds eventually since beta-2alpha >= delta beta/(2+delta). In a successful dyadic-free comparison the first must fail:

    W_seed < E(H) = o(beta).                             (9)

Thus along such high-ratio routes the bulk of the actual price variation cannot lie in the moderate-damage gcd-four seed class. It must be carried by larger difference gcds, physical child networks with insufficient signed-size supply, or a dominant-width failure of the stated scale hypothesis. A failed sufficient degree test on a large child entails many bivalent/exceptional sites, since 5z_i+1>m_i/2 forces z_i to be at least linear in m_i. One must examine the actual menu before declaring its signed-size supply inadequate; high damage alone does not establish that. This is a concrete alternative on the dirty route price data and not an estimate based on the apparent number of logical slots.

Together the two tests separate useful regimes: bounded-width independent gcd-four changes with adequate marker density are controlled by the variable-offset metric theorem, and sufficiently spread high-ratio actual menus with a signed-size seed are controlled by activation. The remaining real geometric work is to furnish one of those route/switch/seed configurations among the labels of growing dirty regions, or to bound the escape regimes. We have not shown that the high-degree matching of Pass 491 puts a linear fraction of its labels on one real simple route, and no such conclusion is used here.

## Controls and status

[Controls](Pass-493-controls.js) independently check the actual residue-choice inequalities on finite banks, the positive-residue packet construction with bounded copies, normalization/additive gcd and signed-sum identities, extension of a full interval by unused true extrema, regular-child margins with pair-variable bounded corrections, and the entropy inequality. The controls do not evaluate the cited integer amplification constant, prove marker-route existence, or replay the full structural theorem in Lean. [Receipt](Pass-493-controls.txt).

The main progress is that an explicit nonbare dirty-interface family is now automatically phase-aligned, with a genuine bounded choice of opposite odd residues where needed. Exact independent changes and a concrete physical signed-size criterion can now be used without fixing all access prices, or assuming that every congruent child is already an interval. No unconditional proof of the needed dirty route supply, absolute vertex ceiling or final power-of-two cycle is claimed.
