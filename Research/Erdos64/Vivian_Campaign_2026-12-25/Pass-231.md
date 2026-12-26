# Pass 231 — Beyond exact tightness: four-label cancellation with slack, and a multi-row count

**Status: OPEN.** This pass strengthens [Pass 230](Pass-230.md) in two ways. First it drops exact equality, the no-overlap assumption on the high-neighbor sets, and even the minimum-degree-two assumption on the crossing graph in a range of bounded deficit slack for the two-defect comparison. In particular balanced five-edge or six-edge maximum cuts can be treated on the appropriate low-slack side for a fixed high-site count. Second, in the exact tight setting, the number of opposite sites of degree at least five is at most the high-site count on the first side minus k (when such opposite sites exist); this is a multi-row consequence with no Ramsey bound. Neither result forces a small high-site count or a low-slack cut in an arbitrary minimal counterexample.

The principal's [new trunk papers](https://github.com/EvanDashRust/Conjecture-Killers/blob/9916343182ea7044755fe7e35c378d650be19a5d/Research/Erdos64/work/astra63/trunk_one.md) and [two-ended exclusion](https://github.com/EvanDashRust/Conjecture-Killers/blob/9916343182ea7044755fe7e35c378d650be19a5d/Research/Erdos64/work/astra63/trunk_two.md) are under the original growing embedded hypotheses. The finite statements here do not require that law or establish the missing finite-to-growing bridge.

## 1. A one-sided slack parameter and robust loss counting

Use the two-defect comparison (k=2), either the least order M or at an actual rank-minimum two-defect graph J as in [Pass 226](Pass-226.md). Let X be simple bipartite dyadic-free, with parts A,B of sizes a,b and independent high sites. A smaller order comparison is available on projections on either part if both have fewer than M sites; alternatively X is a physical bipartite subgraph of the rank minimum, with the physical projection comparisons below. Degrees in X may be zero or one: all defect sums use positive deficit from three.

Write delta=b-a and d_A,d_B,E_A,E_B for the two deficit and excess sums. For the direction of projection onto A define the slack

    sigma = d_B - 2delta - 4.

Here sigma>=0 by the two-free-column polynomial bound of [Pass 223](Pass-223.md) whenever a>=5. Assume a>=sigma+6; if a is smaller, the maximum row degree is bounded by sigma+5 already. Notice that this is a bound on one directional slack only, not on the size of the graph or the count of high rows.

Trim each high row of X to three arbitrary incidences. The total retained edge count is 3b-d_B. Define the below-two deficit of the resulting columns to be sum_A max(2-deg_trim,0). It is at most sigma, **for every trim**. If not, choose at most sigma+1 columns whose aggregate below-two deficit exceeds sigma. By the shadow clique number at most four, two free columns with no common retained row can be chosen avoiding these columns (at least five others are available). Run the two-free polynomial proof. Each constrained column reduced to degree one loses one possible polynomial degree and degree zero loses two. Hence the total product degree is less than

    b+2(a-2)-sigma = 3b-d_B,

the number of Boolean incidence variables. This contradicts the nonzero parity sum. The independence of the two free columns is the physical condition needed in pruning possible two low free sites. In the rank comparison, if the whole original edge graph were selected with all used rows of degree two, there could be at most two rows (the two original bivalents), which cannot give a nonempty eligible projection with the indicated independence/degree condition; proper selections have lower rank.

Now choose a high row z of degree r. After a trim as above delete its three remaining edges and the row itself. Denote by w the total below-two deficit of the columns *after* this deletion. Then

    0 <= w <= sigma+3.

No high column loses an incidence since the high sites are independent. Every neighbor I of z which is not an original cubic column now of degree two has contributed at least one below-two unit: it was either originally low, or cubic but lost at least one additional incidence. Thus at least r-(sigma+3) distinct neighbors are usable, with exactly their two other incidences retained. Call them clean I_i. We will use only these labels, and do not assume high rows have disjoint neighbor sets.

For clarity about possible leaves, an originally low column's loss is entirely counted as below-two waste, and an original cubic column consumes one lost incidence before counting any additional loss as waste. The below-two deficit before any losses is d_A minus the number of original low columns (this also includes isolates). The number of still-cubic columns after the deletion is consequently

    a-t-d_A-E_B-3+w,

where t is the number of high columns. Indeed the initial cubic count is a-t-(d_A-w_initial), and the total lost incidence count E_B+3 minus the increase of below-two deficit w-w_initial is precisely the number of original cubic columns hit at least once. These still-cubic columns' incidence vectors are independent by physical projection, as before.

In the binary quotient W on the remaining b-1 rows, modulo those ordinary cubic columns, and the incidence map phi:U->W of the t high columns, this gives

    dim W = b-a+t+d_A+E_B+2-w
          = dim U-2t+6+c,     c=sigma-w <= sigma.               (1)

Here E_B-E_A = -3delta+d_B-d_A by degree sums, so the formula follows without exact tightness or balanced parts. All high-column incidences survive, and each U block is the even-subset model of its coordinates. Put C=ker phi, d=dim C, and h=dim(W/phi(U)). Then

    d = 2t-6-c+h.                                               (2)

## 2. Projection tests with overlaps permitted

Let s_i denote the sum of the two actual row images at each clean I_i. Restore selected I's by pairing at most two via z; select ordinary cubic columns to enforce all other retained-row parities. All used rows then have exactly two selected incidences, except omitted rows with zero. The resulting projection is simple by square exclusion, and any dyadic lifts at double length. For the rank comparison it is a **proper** physical edge selection (z had original degree at least five, and at most two of its edges are used). Suppression preserves rank. The following three tests hold:

* A nonzero representative of zero has at least two bad high-column blocks (physical weights one or two). With zero or one bad block, the projected graph yields a smaller witness after pruning the possible leaf, exactly as in the earlier one-defect projection. No assumption of independent resulting projected high vertices is needed in this test.
* Every representative of a pair sum s_i+s_j for distinct clean indices has at least **three** bad blocks. The two restored I columns have degree three. If there are at most two bad high columns, they can be pruned as usual. The possible extra issue relative to the tight case is that the two bad high columns may be adjacent in the projection. If both are leaves they then form a separate single-edge component; discard it. The restored degree-three I sites are in another nonempty component. If one is a leaf adjacent to the other when it is bivalent, prune the leaf and then the newly created leaf, leaving at most one new bivalent; any other pruning follows the prior two-leaf argument. Thus a lower comparison still results. In particular all pair sums are nonzero.
* Every representative of a sum of **four distinct** clean labels has at least one bad block. Select the four clean columns' two remaining edges each; pair just two at z. The other two are bivalent. If no high column is bad, every other active column has degree at least three, giving the forbidden physical projection with at most two bivalents.

These qualifications matter: we do not assert three bad blocks on every nonzero element of C. Two high columns sharing a retained row can give an isolated edge there. The weaker kernel test above suffices.

For t>=1 the product of the (1+q_j) factors over any t-1 blocks on C is precisely the indicator of zero, because every nonzero c has at least two actual edge blocks. Therefore d<=2t-2 by its polynomial degree. For t=0 the map domain and C are zero. By (1)-(2),

    h <= 4+c <= 4+sigma      (t>=1),
    h = 6+c <= 6+sigma       (t=0).                              (3)

In particular there are at most 2^(6+sigma) quotient classes of clean labels. If t<=2, no pair difference of clean labels can be in phi(U) by the three-bad-block test. Hence the number of clean labels is bounded by 2^(6+sigma), and r<=2^(6+sigma)+sigma+3. For t>=3 we can use a homogeneous family to obtain a much stronger structural contradiction.

## 3. Homogeneous labels without any surjectivity assumption

Suppose r is arbitrarily large for fixed t and sigma. By (3) choose arbitrarily many clean indices whose s_i lie in a common coset of phi(U). Fix one such base index. Representatives Q_i in U of s_i+s_base now exist, irrespective of whether s_base or any s_i itself is in the image.

Use the pair-color argument of Pass 230 (equality in each block and actual edge-activity bits at every c in C). Here d<=2t-2; there are at most

    Q = 2^(t(2^(2t-2)+1))

colors. Choose homogeneous size

    L0 = 6t*2^(2t-2)+50.

A sufficient degree threshold to give this many homogeneous clean labels after the quotient pigeonhole is

    B(t,sigma) = sigma+4+2^(6+sigma)*Q^(L0*Q+2).                (4)

In an active varying block, the translated pair differences must again be star edges at zero, with activity exactly the zero-image directions. This is precisely the distinct-edge argument of Pass 230: a nonzero translating J has support at most six and allows at most 22 distinct edges at a base, impossible for our chosen L0. Thus write V for the active varying blocks, with v>=3 by the pair three-bad-block test; the other l=t-v blocks L are either constant or never active on the homogeneous family.

Choose seven distinct indices free across all V blocks, excluding the base symbol and all symbols in images psi_j(c) of weight at most six (at most 6*2^d per block). For a four-element subset S of the seven indices let

    omega_S = sum_{i in S} Q_i.

This is a representative of the sum of the four specified labels in W, since the base occurs four times. In any V block it is the four different free symbols (the star center cancels), plus an arbitrary C image when considering representatives. Such a block is never an edge: an image of weight above six cannot be reduced to weight two by four symbols, and for an image of weight at most six all four free symbols survive.

Therefore by the four-label projection test, every representative of omega_S has an actual edge in L, for **each of the 35 four-element subsets** of these seven indices. No translated-base representative for an odd label and no edge-in-a-specified-block observation is needed for this argument.

## 4. Four degrees of cancellation, then the truncated-product contradiction

Let the linear block projections from C be psi_j and put

    P(c) = product_{j in L}(1+q_j(psi_j(c))).

For every weight-four subset S of the seven indices, the translated L product P_S(c) with block shift omega_S is identically zero. At the empty subset the translated product is P itself. To exploit **all 35 translations simultaneously**, introduce seven Boolean bits e_i and the function

    H(c,e) = product_{j in L}
                 (1+q_j(psi_j(c)+sum_{i=1}^7 e_i Q_i^j)).

Its total Boolean polynomial degree in c,e is at most 2l. Sum this function over the 36 choices e=0 and all e of Hamming weight four. The only contribution as a function of c is P(c), because each weight-four translation vanishes. But every multilinear monomial in e of degree zero, one, two or three sums to zero in F2 over those choices: the counts are respectively

    36, 20, 10, 4.

Therefore only terms with e-degree at least four survive. Their c-degree is at most 2l-4, proving

    deg(P) <= 2l-4.                                             (5)

If 2l<4 this already contradicts P(0)=1. This is a four-degree cancellation independent of the ranks of the affine L predicates, stronger than the one-degree translation cancellation of Pass 230. (A single four-label shift gave only one degree; the full weight-four incidence family is essential.)

For a nonzero c with P(c)=1, every L block is a nonedge. Thus no L block is active at any homogeneous pair; the pair test forces at least three zero V blocks. The weaker kernel test guarantees at least two actual edge blocks in V; in particular at least one. Consequently the V quadratic-bit vector has Hamming weight between one and v-3. As in Pass 230 use the truncated Boolean product

    F(x) = sum_{S subset V, |S|<=v-3} product_{j in S} x_j,
    x_j(c)=q_j(psi_j(c)).

It is one at zero and zero for weights 1,...,v-3. Hence P(c)*F(x(c)) is exactly the zero indicator on C, of degree d. But by (5), the total degree is at most

    2l-4 + 2(v-3) = 2t-10.                                     (6)

Using (2), this is impossible whenever c-h<=3. In particular it is impossible for sigma<=3, regardless of the growth of the number of opposite high sites, and also impossible for t<=4 for **any fixed sigma** (then the degree upper bound is negative and the product cannot be the nonzero zero indicator). This proves:

**Theorem.** For the two-defect comparison above, for each fixed high-column count t and one-sided slack sigma, if sigma<=3 or t<=4, all opposite degrees are bounded in terms only of t,sigma. More precisely a row of degree at least (4) can survive only with c-h>=4, where c=sigma-w and h is the actual post-deletion quotient codimension. The other comparison assumptions are as stated in section 1. No equality, no disjoint high-neighbor families and no minimum-degree-two hypothesis on X were needed.

For the small t branch use the direct quotient bound before (4); for a<sigma+6 use the trivial size bound. This is a conditional finite degree bound, not a maximum degree cap for arbitrary dyadic-free min-degree-three graphs.

### Consequence for maximum cuts of a finite minimum

Let J be a least two-defect graph, or a least rank two-defect graph, and X its spanning crossing graph for any bipartition losing b0 edges. Its high sites are independent because they were originally high in J. It may have degree-one or degree-zero sites. Total crossing deficit is at most 2+2b0 (some lost incidences may instead spend degree excess). Provided the parts are large enough for both two-free tests, the two nonnegative directional slacks sigma,tau satisfy sigma+tau=d_A+d_B-8<=2b0-6. If b0<=6, at least one direction has slack at most three.

If the high-column count t on that low-slack side is bounded, the new degree theorem bounds the opposite crossing degrees. Remove from J all high columns of X and the endpoints of the b0 noncrossing edges. The remaining physical graph has bounded maximum degree; its deleted set has size at most t+2b0. Use [Pass 223](Pass-223.md) or its [rank extension](Pass-226.md) to obtain a ceiling in terms only of these bounded parameters. If a part was small, the one-free comparison already controls the imbalance from the bounded total deficit, hence bounds the whole order. The same conclusion for arbitrary fixed b0 holds if t<=4, even in the higher-slack orientation. Thus we no longer need the exact tight four/eight-deficit structure for these finite conditional ceilings. The existence of a cut with bounded b0 and the requisite bounded high count is still open in a general minimum.

## 5. A multi-row count within the exact tight regime

Return to the hypotheses of [Pass 230](Pass-230.md) at exact total deficit 4k, k=1 or 2. Retain its all-trim conclusions, especially high-site independence, cubic neighbors, no shared high-neighbor sites in each color. Let t count the high columns. Suppose there are q>=1 distinct opposite high rows of degree at least five. Delete *all* those q rows, and trim every other high row to three. All lost incidences have distinct original cubic endpoints; the deleted rows' neighbor sets are disjoint and all their affected I columns are clean (each retains two edges).

The number of remaining cubic columns equals a-t-d_A-E_B-3q. The quotient W on the remaining b-q rows now has dimension

    dim W = dim U-2t+2k+2q.

For each deleted row separately choose any triple of distinct neighbor indices, and augment phi:U->W by the two pair-sum directions from that triple. The augmentation has 2q new coordinates. Its kernel projects injectively into U: if x=0 and a nonzero combination of those directions maps to zero, some deleted row has a selected pair of its I sites. Selecting full ordinary cubic columns to restore parity, and pairing the indicated I's **separately at each deleted row** gives a nonempty min-degree-three physical projection. Contradiction. Likewise every nonzero projected kernel vector has at least k+1 actual edge blocks: all selected I sites are restored in the same physical projection, and at most k bad high columns could be pruned as in Pass 230 (high columns share no row neighbors in this tight setting).

The kernel dimension is at least 2t-2k by dimension subtraction and at most that by the polynomial degree of the product of t-k chosen factors. We use this dimension equality in the case t>=k. For t<k retain the separate small-t degree bounds from Pass 230; no multi-row count is asserted here.

For t>=k, equality forces the augmented map onto for **every choice of a triple at each deleted row**. Mod phi(U), the union of the 2q selected pair differences therefore spans V=W/phi(U) for all these choices.

Here is the new elimination. Fix the triple choices at all but one row. Quotient V by the span of those rows. In this quotient the two differences from an arbitrary triple of the remaining row must span the entire quotient. Thus its dimension is at most two, and if it is one, three of the at least five label indices coincide, while if it is two, two indices coincide. Choosing such a triple contradicts spanning. So the quotient is zero: **the other rows alone span V for every choice of their triples**. This is true for any row and can be repeated after removing the first row from the spanning list, since the universal quantifier over the remaining triple choices has been preserved. Inductively remove them all. Hence V=0 and phi is onto.

It follows that dim W<=dim U, proving

    q <= t-k.                                                  (7)

For t=k this in particular rules out any opposite high row of degree >=5. For t>k this bounds the **number** of degree>=5 rows by a simple linear parameter, not their actual degrees (the latter have the general finite Ramsey cap of Pass 230). It does not bound the degree-four row count.

If the two parts have high counts t,u both at least k, and t_4,u_4 count their degree-four sites, applying (7) in both directions (trivial when the relevant q=0) gives

    u-u_4 <= t-k,   t-t_4 <= u-k,
    t_4+u_4 >= 2k.

In particular not every high site can have degree at least five in both parts of a tight exterior. The argument does not yet remove the substantial degree-four family, nor force either side's high count to be bounded.

## 6. Verification and next steps

The native replay checks the Boolean weight-four cancellation exactly (36,20,10,4 counts), verifies the resulting degree drop of four on finite incidence-style quadratic maps independently by truth-table multilinear transforms, checks elementary waste identities including original isolated/leaf columns, and reproduces the small quotient dimensions. The multi-row deduction is written binary dimension and projection arithmetic and does not rely on a finite graph census.

The next target is controlling the remaining degree-four high populations, or extending the cancellation to larger directional slack using additional physical restored rows rather than simply assuming higher-weight label shifts are allowed. Stated finite comparisons and the original non-effective many-hub ceiling remain conditional. No Lean certification or unrestricted proof.
