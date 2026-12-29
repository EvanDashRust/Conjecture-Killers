# Summing over all logical parent lengths

29 December 2026 UTC. Written proof using [LogicalParentDensity.md](LogicalParentDensity.md) and the private two- and three-foot supports of [ComplementaryTreeTransfer.md](ComplementaryTreeTransfer.md). The scale concentration hypothesis can be removed.

**Theorem.** In an opened logical atom with the private slot intervals of Vivian 364, independent high anchors and marker deficit d, let q be the maximum packing cardinality, L the sum of logical lengths of any such maximum packing, S the high excess, and n the order. For every epsilon>0 there is an absolute finite C_epsilon such that

    (1/3-epsilon)L <= S+d+C_epsilon q.                       (1)

In particular, for every eta>0 there is an absolute finite C'_eta with

    n <= (7+eta)(S+d) + C'_eta q.                            (2)

When S=o(n) and d is bounded, this forces q=Omega(n). So in that regime a positive proportion of all the logical vertices must lie on pairwise disjoint cycles of bounded logical length. A physical realization of a short logical cycle may have arbitrarily high prices. No comparison with the unrestricted edge minimum enters.

The proof uses a different auxiliary graph at each dyadic logical scale D. A longer parent can be cut into many disjoint *paths* when seen from a smaller scale. Its contribution to the threshold is sublinear in D per path. The same physical graph need not realize the routes chosen in different scale tests simultaneously. Within each test all choices used on a final circuit are simultaneous.

## 1. A density inequality allowing short path pieces

Fix 0<g<=1/96. Active parents in one test have logical lengths in [D,2D). Write L_D for their total logical length. Include P_D other pieces which are vertex-disjoint paths on at most floor(gD/8) logical sites, disjoint from these active parents. Write T=ceil(D^(9/10)). A support is as in the two- or three-foot extension of ComplementaryTreeTransfer.md, with each foot on a distinct piece, at most one foot on a path piece and at least one on an active parent. Require all contacts distinct, signed connector cost at most gD/8, and at most m supports through a given pair of pieces, with m fixed. For any fixed g,m and all sufficiently large D, dyadic avoidance implies

    sum over supports of (number of feet - 1)
           <= (1/3+6g)L_D + 2T P_D.                         (3)

Here are the modifications proving (3). Use the light parent vertices and the four separate sector vertices of LogicalParentDensity.md with parameter g, counting actual parent labels for exclusions. A path piece is a single additional label and vertex. A turn on it uses the unique subpath between the two indicated contacts. This supplies a full integer interval with signed cost at most gD/8 by adding the private slot intervals. There is no upper price hypothesis on the short path pieces.

The degree thresholds are (1/3+4g)A on a light vertex of physical low A, gD on each sector, and T on a path vertex. Every active parent costs at most (1/3+5g) times its logical length. The support potential uses max(0,k-1) for k remaining feet and subtracts the vertices' thresholds as in ComplementaryTreeTransfer.md. Failure of (3) would give an initial potential at least gL_D+T P_D. Since the initial support sum is at most L_D by the restriction to at most one path foot per support, failure would also imply P_D<=L_D/(2T).

After peeling below-threshold vertices, every retained vertex has degree at least T for large D. Let n' count all the original labels including path pieces. Then n'<=L_D/D+P_D=O(L_D/T). Use the same independent end-label selection with probability p=D^(-1/4), now requiring t=floor(pT/(2m)) distinct neighboring end labels per retained interior vertex. There are at most 4n' auxiliary vertices. Chebyshev and the same sum of normalized counts bound the chosen end labels by 3pn' and the deficient vertices by 48mn'/(pT) simultaneously. Set aside all supports touching end labels and remove deficient vertices as before. Since a label has at most 2D incident supports, this costs at most

    O(D n' (p + m/(pT))) = o(L_D)

in potential. The exponent of D in the leading factor Dp/T is -3/20. End incidences were recorded before these removals.

Use R=2D in the definitions B,S0,K of LogicalParentDensity.md. Thus K=O_g(log D), and mK=o(T). Greedy carving of K-label chains works with the three-foot exclusions. No two consecutive interior labels are path pieces. Each chain therefore has at least (K-1)/2 active parents, of which at most two are its free end turns. Removing every visited label for a chain costs at most 2DK in potential. We obtain Omega_g(L_D/(DK)) disjoint chains. The endpoint conflict estimate is O(1/t+D/t^2)=o(1) since t has order D^(13/20). Keep a positive fraction of the chains as distinct simple edges with no support conflicts. The number of end labels is at most 3pn'=O(pL_D/T), giving a ratio of edges to end labels of order at least T/(pDK) tending to infinity.

In the price proof the three alternatives concern only the active turns. If no physical low reaches 8R and fewer than S0 sector turns occur, there are still at least B non-end light turns, because (K-1)/2>B+S0+2. Exceptional active turns are at most T0=B+S0+7. The path-piece intervals can be added to the connector intervals as one contiguous interval. The aggregate doubling slack on a chain of stride four is now at least

    3gD((K-1)/2 - T0) - 8RT0 - (gD/8)((K+1)/2 + K+1) - 6
       >= 10R.

This follows directly from K>=100(B+S0+20)R/(gD) and R=2D. The same endpoint residue selection works on path labels by their increasing cumulative low coordinates. A path-label turn has signed cost at most gD/8 before trimming. The remaining graph after thinning has more than six times its order in edges, and its zero-modulo-four circuit gives the forbidden physical cycle as in Section 5 of LogicalParentDensity.md. This proves (3).

## 2. Assigning supports to scales

Clip excess high incidences while preserving the packing, as in Section 2 of ComplementaryTreeTransfer.md. This gives private two- or three-foot supports using at least L-S-d contacts, and at most 2L+S+d logical edges of support in total. Every support uses its own exterior subtree or one direct edge. Whenever two of its feet are chosen, their route avoids the third foot. At most 3q supports have two feet on the same parent, by Alice's disjoint-return argument. After deleting those supports the multiplicity per pair of parents is at most 25 by the monotone subsequence argument, so fix m=25 in (3).

Take D0 a sufficiently large dyadic depending only on g. Also discard supports touching parents shorter than D0, at most D0 q supports, and supports using more than gD0/8 logical edges, at most 8(2L+S+d)/(gD0). Write W for the sum of k-1 on the remaining supports with k feet. Since k-1>=k/2 and every discard costs at most two in this sum,

    W >= (L-S-d)/2 - 6q - 2D0 q - 16(2L+S+d)/(gD0).          (4)

For each dyadic D>=D0 use the original parents of lengths [D,2D) as active. Split every longer parent of length at least 2D into consecutive vertex-disjoint linear paths of at most floor(gD/8) sites. Omit the edges between the paths in this test. No unused path needs a turn. Use all the actual contacts on each path, even at its ends. These disjoint logical paths have disjoint private slot realizations and miss all active parents. Their total number is bounded by

    P_D <= 32L/(gD).

Assign each retained two-foot support to the smaller of its two parents' dyadic scales. If a three-foot support has scales D1<=D2<=D3 with D1=D2, put it intact at D1. If D1<D2, use its first-to-second pair at D1 and its second-to-third pair at D2. These are different tests. Each assigned support has at most one path foot. Within a test the supports are private and no original contact occurs twice. Their signed-cost and multiplicity bounds hold by restriction to the given pair paths. Each original support contributes exactly k-1 across the tests, even in the split case.

Summing (3) therefore yields

    W <= (1/3+6g)L + [128/(g(1-2^(-1/10)))] D0^(-1/10) L.   (5)

Indeed T<=2D^(9/10) and the sum of D^(-1/10) over the dyadic scales starting at D0 is geometric. There is no count of physical price bands in (5).

## 3. Consequences

Combining (4) and (5), first taking g sufficiently small and then D0 sufficiently large depending only on g and epsilon, gives (1) after division by the coefficient of S+d. The coefficient of L tends to 1/3 in these successive limits, and the cost multiplying q is an absolute finite constant for the stated epsilon. The forest computation gives n<=2L+S+d, which yields (2). These are finite inequalities with no actual computation of an optimal threshold.

For the last assertion of the theorem, if q>=c n then fewer than cn/2 parents can have length greater than 2/c, by disjointness. At least cn/2 parents have bounded logical length, and each is a real cycle of at least three logical sites.

Neither (1) nor (2) controls the case of a high surplus comparable to the order with a large coefficient. Even a linear packing does not rule out many small parents. The argument supplies no unconditional order bound and no strict reduction of the original failure.
