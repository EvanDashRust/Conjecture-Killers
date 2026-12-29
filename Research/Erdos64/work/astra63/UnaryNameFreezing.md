# Freezing auxiliary names in a dense tuple of unary labels

29 December 2026 UTC. Written proof. This complements [joint unary replication](JointUnaryReplication.md), where the extra names are activated. Here the extra names can themselves be direct unary names of rigid price. Their distances to the designated endpoints must pass the stated three-price gcd condition. In particular this holds for collinear unit spokes.

## 1. A relative version of the stationary tripod theorem

For any sequence of families of distinct tuples, use the uniform measure on their records, one record per tuple. The sizes may vary but the number of coordinates is fixed. Write i -> j if the value of coordinate j is a deterministic function of coordinate i in each family. Write i ~> j for the contrary asymptotic condition

    (# records with the current values of i,j)
     / (# records with the current value of i)  ->  0

in probability. We call this condition diffuse. After passing to subsequences and retaining a positive constant fraction of records, every ordered pair can be put in one of the two classes. Indeed if the ratio is at least epsilon on a fixed positive fraction, keep for each i-value just the most frequent j-value. This keeps a positive fraction of all records. A deterministic relation survives any restriction. A diffuse one survives a positive-fraction restriction: the records in i-fibers retaining less than a fraction delta of their original size account for at most delta of the old mass, and on all other fibers the new ratio is bounded by the old ratio divided by delta. Take delta small after fixing the total thinning factor. Thus the procedure works successively. The determination relation is transitive; two coordinates can also determine each other.

Two coordinates will be called incomparable if neither determines the other. In a dyadic-free physical projection of [StationaryTwoPairs.md](StationaryTwoPairs.md) with fixed price data of gcd a power of two, a triple of roles cannot have two incomparable pairs. This version requires only that different records have disjoint open supports and that each role is a different label from the other two within a record. The projected triples may themselves repeat.

Here is the check replacing an absolute codegree bound in that theorem. Use the two incomparable pairs as the thin pairs. If needed, thin to disjoint role classes of labels and fixed rank order, retaining a positive fraction. One may first peel to growing minimum degree when the original number of tuples divided by the total number of possible names tends to infinity, which is the application here. The retained degrees may be kept within a fixed factor of the pre-thinning ranks as there. On either thin transition the expected maximum conditional next-name probability tends to zero by the conditional square bound of the diffuse alternative. In the deterministic case of that proof a two-step return across the unrestricted pair requires a specified thin-pair transition, or a specified value of the thin pair in the chosen record. Its probability is bounded by the same maximum at the starting site. The walk is unconditioned and stationary before checking this exceptional event. Thus all bounded-word collision probabilities still tend to zero. For endpoint rerouting require the conditional maxima at the two outer steps to be at most a sufficiently slowly vanishing tau before choosing the degree scale. This loses negligible mass and the rank quantile test supplies at least delta/tau distinct candidates. The rest of the proof is unchanged. This use of stationarity counts repeated triples with their own identities and does not assume bounded absolute multiplicity.

## 2. The auxiliary-name lemma for one pair

Fix a bounded footprint with two different designated labels x,y on a set Y. In each occurrence the x,y passage has the same positive integer price c. Adjoin at least (2c+1)(2c)^2 further distinct auxiliary names w, different from x,y. For each specified role w require real fixed prices a_w from x and b_w from y, with

    gcd(c,a_w,b_w) a power of two.                             (1)

The prices can vary between roles but are fixed across occurrences. Each of the three pair routes avoids all labels internally. Different footprints are private off Y. As usual a bounded overlap degree can first be removed by selecting a disjoint subfamily. The number of **different** ordered x,y assignments is O(|Y|), with a constant depending on the fixed data.

Suppose otherwise. Select exactly one occurrence per ordered pair, and take one consistent ordering per unordered pair. Thin to a fixed bipartition of the x,y roles by random coloring, and then to the dichotomy in Section 1 on the retained list of tuples. All thinnings cost fixed factors. We still have superlinearly many different x,y pairs. Thus x and y are incomparable. Every w is comparable to both by (1) and the relative stationary theorem. It cannot determine both, since that would bound the number of different pairs by |Y|. A determination chain from x to y, or the reverse, is also impossible. Consequently both x and y determine w. This holds simultaneously for all the indicated w roles.

In the simple bipartite graph of x,y assignments, every w-value is now constant throughout each connected component. In one such component the average degree tends to infinity, and we may peel it to minimum degree tending to infinity. Its vertices avoid all the frozen names, since in every occurrence all designated labels differ.

### A detour using fresh edges

Keep 2c+1 of the frozen names with the same residues a,b of a_w,b_w modulo 2c. For a projected x,y edge the following replacement is available. First go from x to one frozen name; finish from the last chosen frozen name to y. Between successive different frozen names use a fresh auxiliary x' label, a fresh y' label, or a fresh pair x',y' in that order. The three costs modulo 2c are

    2a,  2b,  a+b+c.

For the last choice require x',y' adjacent in the dense graph. Use one different physical record per hop: an incident edge at the requisite endpoint for an auxiliary-name hop, and the actual x',y' record for that link. Each hop has the stated price and avoids all other names. The replacement path is simple, with distinct frozen names and distinct intermediate labels.

These three integers generate modulo 2c a subgroup whose gcd with the modulus is a power of two, by (1). In that group a+b-c is present, since it equals a+b+c-2c. For any sufficiently large dyadic P, the residue P+c-a-b therefore belongs to this group. Use a shortest nonnegative sum of the three increments yielding this residue. Its number of summands is at most 2c-1. Starting with one frozen name and inserting one more per increment gives a detour whose true price d satisfies

    d == P+c modulo 2c.

All possible detour prices are bounded by a constant depending only on the footprint.

To arrange privacy before taking a long cycle, reserve 2c disjoint auxiliary edges x',y' and a constant number of other distinct incident records at each of their ends for the frozen-name hops. Minimum degree tending to infinity permits these choices, including one separate record per required use. Exclude all these record identities and their x,y endpoints from the ordinary projection. We discarded only a bounded number of vertices, so minimum degree still tends to infinity. By [Liu and Montgomery](https://arxiv.org/abs/2010.15802) take an interval of consecutive even cycle lengths from log^8 X to X with X arbitrarily large. Choose a power P in [cX/4,cX/2] and the detour described above. The projection contains a cycle of even length 1+(P-d)/c. At its selected replacement edge the physical records for the first and last hops to frozen names can be chosen after the cycle, using unused incident edges at the two ends. There are only two cycle edges at each and boundedly many excluded records. Any unused endpoint names on those records are not visited by the chosen routes. The price d is independent of these last choices since the specified role prices are fixed. The result is one genuine simple dyadic cycle. This proves the lemma.

It matters here that the auxiliary names are fixed **after** conditional thinning. Bounding the number of x,w or y,w pairs by a multiple of the entire outside order would not be a hereditary bound relative to the current x,y graph.

## 3. Simultaneous assignments on a line

Fix a finite pattern of different names with direct bare unit spokes on a simple weighted tree path. Fix the chosen integer lows on the path for this test. If two sites have weighted distance s the indicated pair price is s+2. For any three distinct sites the two consecutive-pair prices sum to the extreme-pair price plus two. Thus (1) holds on every triple, regardless of the spacing.

Let C be an upper bound on the original pair prices. Assume the pattern can be extended, on this same path, by (2C+1)(2C)^2 further distinct names not already in the pattern. The extension may have a larger bounded price range. The number of distinct ordered assignments on the **original** pattern is O(|Y|). This is stronger than applying the two-name bound to each pair separately.

Choose one extension per different original assignment. On a contrary sequence, apply Section 1 to all the roles at once. Collapse mutual-determination classes and take the source classes in the resulting finite partial order, with arrows pointing from determining to determined roles. There must be at least two sources, since one source would determine everything. There can be at most two, since three give a triple of incomparable pairs. Select roles x,y of the two sources. Every further role w is comparable to each by the common triple relation. No other role can be in either source class, since it would then be incomparable with the opposite source, giving two incomparable pairs in that triple. Thus every other role is determined by both x and y. Both x,y must be original roles. Otherwise one source determines the entire original assignment, and we retained only one extension per assignment.

The tuples are now specified by different x,y pairs. Thin to one ordering and a bipartition if necessary. The common frozen-name construction of Section 2 applies, since c<=C. No added role has to pay for its own possibly much larger pair cost as the price c of the ordinary projection. This gives the contradiction.

## 4. Transfer and remaining cases

Under the same bounded-radius, residual-degree and sparse-label hypotheses as [the leaf-label recurrence proof](leaf_label_recurrence.md), the linear tuple counts imply arbitrarily many disjoint copies off Y at every eligible fixed pattern in the limiting component. To see this, count assignments using one bounded extension per realized original tuple. The loss from removing overlapping footprints is bounded by the finite size and degree budgets, using the unique Y contact of a direct unary site. For each fixed required multiplicity, an assignment with fewer disjoint copies has only a bounded number of occurrences by maximal disjoint selection. All deficient assignments then occupy O(|Y|) sites, negligible before and after fixed-radius enlargement. Pass to the limit by countable exhaustion over the finite bounds on the original pattern, its extension, the radius to the root and the requested multiplicity. Each final constellation of desired copies is finite. No actual label may be visited twice in a single physical cycle.

In particular along a line containing infinitely many distinct direct unary names, every fixed finite ordered collection of names on that line can be transferred jointly. In a one-ended tree component, for two comparable unary sites ordered along a ray to the end, any direct name beyond the higher site, meaning outside its finite descendant subtree, gives a collinear triple with them. Thus Section 2 gives their pair transfer in the presence of infinitely many such names, even if those additional sites are not collinear with one another.

This does not yet give joint transfer of all names in an arbitrary branching tree. For a pair at incomparable sites, many additional sites could give three distances with a common odd divisor. The available detours might then be confined to a residue class incompatible with powers of two.
