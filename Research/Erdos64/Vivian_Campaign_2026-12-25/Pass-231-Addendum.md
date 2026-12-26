# Pass 231 addendum — A bounded number of huge opposite rows at arbitrary fixed slack

**Status: OPEN.** This extends the finite comparisons of [Pass 230](Pass-230.md) and [Pass 231](Pass-231.md) in a different direction. For an arbitrary fixed one-sided slack, we need not prove an absolute maximum opposite degree: it suffices for the many-hub ceiling to bound the **number** of opposite vertices above a fixed degree threshold. We now do so for every fixed high-column count and slack, with no exact tightness, no restriction sigma<=3, and without assuming high rows share no neighbors. Consequently the finite two-defect order/rank ceiling applies to any cut with bounded slack and a bounded high count on one color, not just very small slack cuts.

## 1. Delete a bounded collection of very high rows

Fix k=1 or 2 and the physical projection comparison and bipartite X setting of Pass 231. High sites are independent; isolated sites and leaves in the bipartite crossing graph are allowed. For A,B of sizes a,b, define the directional slack sigma=d_B-2(b-a)-2k. Assume a>=sigma+6 (otherwise row degrees are already bounded); then sigma>=0 by the one- or two-free projection capacity inequality, and the below-two column deficit after trimming high rows to three is at most sigma for every such trim. The proof is exactly Pass 231 section 1 with k free sites; for k=1 any one free site outside the bad set suffices, and for k=2 use the shadow-clique test. This is a finite-degree estimate on a trim, not a bound on all original degree deficits.

Let t count high columns, and choose q opposite high rows to delete after the trim. The total below-two column deficit w after deletion is at most sigma+3q. In each deleted row, at most sigma+3q incident sites can fail to be original cubic columns now of degree two: every such nonclean neighbor costs at least one below-two unit. The clean neighbors belonging to different deleted rows are distinct, since a cubic column losing an incidence from two of these rows would have remaining degree at most one. This is how multiple selections will stay physically disjoint.

Let U have one incidence block per high column as before and W be the quotient of the remaining b-q row unit vectors by the still-cubic ordinary column vectors. High-column degrees are unchanged by the high-row trim/deletion, by independence. The same loss count as Pass 231, now with E_B+3q total lost incidences, gives

    dim W = dim U-2t+2k+2q+c,   c=sigma-w<=sigma.

Let C=ker(phi), d=dim C, h=dim(W/phi(U)). Every nonzero c in C has at least two bad blocks by the one-leaf comparison (and thus, for either k, omitting any one quadratic block gives a product which is the zero-input indicator). For t>=1 this bounds d<=2t-2. For t=0 the domain dimension is zero. In all cases we can use the harmless common bound

    h <= 2q+4+sigma,    d <= max(0,2t-2).                       (1)

The crucial physical test is now for **any nonempty collection of deleted rows**, picking one pair of distinct clean labels on each such row. Every representative of the sum of their pair labels must have at least k+1 bad high-column blocks. Indeed select their remaining incidences and pair the two clean sites separately via *each actual deleted row*. The selected clean columns are distinct across the chosen rows and are all physically restored. Select ordinary cubic columns to enforce the other row parities. If at most k high columns are below degree three, prune leaves as in Pass 231, including discarding a separate two-leaf edge component if k=2. The restored clean columns ensure a nonempty lower comparison remains. Cycles lift using the actual different rows, each at most once per cycle. The single-row pair test is included. In the rank-comparison version the physical selection is proper because a chosen high row was used only twice. This establishes the test without adding fictional pairings through a common label.

## 2. Pigeonhole several large homogeneous families with a common active pattern

If t<=k, the single-row pair test rules out any two clean labels having the same image in W/phi(U). Thus (1) bounds the size of each chosen row (for instance take q=1 in that argument). We may assume t>=k+1.

We give explicit, very coarse threshold parameters. Let

    m=2t+2,
    q=m*2^t,
    D=2t-2,
    Q=2^(t(2^D+1)),
    L0=t((2m+2)*2^D+2m+4)+50,
    B=sigma+3q+1 + 2^(2q+4+sigma)*Q^(L0*Q+2).

Suppose there are at least q high rows with degrees at least B. Choose and delete q of them in section 1. By the waste bound and (1), every chosen row contains enough clean labels in one quotient coset to supply a homogeneous set of size L0 using the exact Ramsey pair-color argument of Pass 230. For each row separately, represent within-coset pair differences using U. Color by equality and actual edge-activity bits on the common kernel C. There are at most Q colors. In an active varying block, every homogeneous pair difference is a star edge at zero, and activity directions are exactly the zero image of C, as previously proved (a nonzero shift would allow at most 22 translated edges, not L0-1). The other blocks are constant or inactive on that row's homogeneous set. For every row the active varying set contains at least k+1 blocks, by the actual single-row pair test.

There are only 2^t possible sets of active varying blocks. Among the q rows take m with one common active set V. Write L for its complement. In each j in V, each selected row's homogeneous pair differences are edges of a star with L0 distinct symbols, one per homogeneous index. These are stars in the **same** j coordinate space across the different deleted rows; their symbol sets need not be equal or disjoint.

We can choose one pair of indices per selected row so that, in each block j in V, the resulting m different two-symbol edges have mutually disjoint support and avoid the support of every image psi_j(c) of weight at most 2m+2. Indeed exclude at most (2m+2)*2^D symbols of all the latter images, and at most 2(m-1) previously used symbols in that block, and the star base if needed. Within any particular row there is at most one index per symbol for that block. Across t blocks the excluded index count is strictly below L0-2. Thus choose two indices greedily in each row. Let u_i in U be the representative of its chosen pair sum, so its j block is precisely the chosen two-symbol edge for j in V. All these choices are physical clean label pairs, not arbitrary basis vectors.

## 3. An even family of shifts gives more cancellation than its total degree

For each **nonempty even subset** S of the m selected rows, consider the label whose U representative is omega_S=sum_{i in S} u_i. It restores one pair via each actual selected row, and the test in section 1 forces at least k+1 bad blocks among all representatives.

In any V block, the representative omega_S itself has weight 2|S| with pairwise disjoint symbols, all excluded from the small C supports chosen above. Because |S|>=2 and |S|<=m, adding any C image of weight at most 2m+2 leaves all these at least four free symbols. Adding an image of weight greater than 2m+2 cannot reduce the result to weight two either. Thus **every representative of every such nonempty even shift has no edge block in V**. Each must have at least one actual edge in L.

Let

    P(c,e) = product_{j in L}
                 (1+q_j(psi_j(c)+sum_{i=1}^m e_i u_i^j)).

For every nonzero even binary vector e, this is zero for all c in C. At e=0 it is the original unshifted product. Fix c and sum the product over the even-parity subspace of binary e. That subspace has dimension m-1=2t+1, while the polynomial degree in e is at most 2|L|<=2t. Its sum in F2 is therefore zero (substitute m-1 independent coordinates and the last parity to see the ordinary Boolean parity-sum test). All nonzero even directions give zero, so the sum equals P(c,0). Hence P(c,0) would be identically zero. But at c=0 all q_j(0)=0, so P(0,0)=1. Contradiction.

This argument consumes exactly one physical restored pair per chosen row. In particular higher-weight shifts do **not** leave more bivalent sites in the projection, unlike higher-weight shifts at a single removed row. It uses the freedom to delete a **bounded** but much larger collection of extremely high rows rather than attempting a universal degree cap on each opposite vertex.

We conclude:

**For each fixed t and sigma, there are fewer than q=(2t+2)2^t opposite rows having degree at least B above.** The separate small-t direct quotient bound is stronger; the formulas can be enlarged trivially to cover those cases and the case a<sigma+6. This is an explicit, very large count/degree-band restriction. No bound on the degrees of those exceptional rows is claimed.

## 4. Finite conditional ceilings at arbitrary bounded slack

In the least-order or least-rank two-defect graph J, suppose a vertex deletion set Z gives a bipartite X with the projection hypotheses, one-side high count t, and bounded directional slack sigma. Remove Z, all t high columns of X, and the fewer than q opposite high rows of degree at least B just obtained. The physical remaining graph then has maximum degree at most max(3,B), with a deleted hub set of size at most |Z|+t+q. This is precisely the setting of the arbitrary-hub ceiling [Pass 223](Pass-223.md) or its rank-minimum version [Pass 226](Pass-226.md). There are non-effective constants giving

    M <= K_B (1+|Z|+t+q)
    or n <= K_B (1+|Z|+t+q),  R <= 2K_B(1+|Z|+t+q),

with the appropriate distinct minima M and R. This is independent of the degrees at the deleted sites. In particular if X is a crossing subgraph of the full two-defect minimum with a cut losing b0 edges, sigma is bounded by a function of b0 using the two-free capacity inequalities on both sides (small part sizes handled by the one-free imbalance bound). Remove additionally the at most 2b0 endpoints of noncrossing edges before using the physical hub theorem. Thus **any fixed b0 and fixed high-column count on either chosen color give a conditional ceiling**, with no low-slack restriction.

The algebraic row-count bound also holds in the one-defect comparison. Transferring it to an order ceiling for N with arbitrary-color removed hubs requires the separate N/M bridge of Pass 223; we do not apply the monochromatic folding theorem to a mixed deleted set.

The essential remaining problem is to force a cut with bounded slack and a bounded high count on one side, or produce another direct descent. Neither condition follows from the unrestricted minimum merely by this argument. No non-effective constant has been replaced by a numerical value, and no proof of #64 or Lean certification is asserted.
