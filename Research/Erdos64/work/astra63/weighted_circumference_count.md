# A polynomial lower bound for the number of distinct weighted cycle lengths

Let Q be a finite simple 2-connected graph of minimum degree at least three. Give every edge a real weight in [1,W], with W>=1. Let k be the number of distinct sums of weights of simple cycles, and let L be the largest such sum. There is an absolute constant c such that

    L <= c W(W+1)(k+1)^12.                                          (1)

There is no upper bound on the degrees. The weights used below are physical edge lengths or shortest-transit half-edge allocations. Integrality of individual weights is unnecessary. The conclusion concerns weighted circumference, which can stay bounded even as the order grows at unbounded degree. The distinct-length conclusion alone does not force a specific cycle length.

## Feet and losses on a longest cycle

Fix a maximum-weight cycle C, and denote its weight L. Write S for the set of all cycle weights. A bridge of C is either a chord or a component off C together with all its edges to C. Its feet are its distinct sites on C. Every nonchord bridge has at least two feet by 2-connectivity. For any pair of feet on a bridge there is a simple path between them through that bridge with all internal vertices outside C. We refer to each such path, or the chord, as an ear. Distinct bridges have disjoint off-cycle interiors.

Fix a foot x of a bridge. For another foot y, an ear of weight p and either of the two cyclic arcs between the feet make two simple cycles. If a is the clockwise distance from x to y, their difference is 2a-L. These distances for the different y are strictly distinct. Thus each bridge has at most f=k^2+1 feet. For every ear its price p is at most the weight a of its shorter C-arc, since otherwise replacing that arc increases L.

Take all closed shorter arcs admitting an ear with strictly positive loss a-p, including either tied arc when it applies. In any family of vertex-disjoint such arcs a single bridge can witness at most f arcs. Select one per witnessing bridge. All chosen substitutions are jointly physical on C. Switch them one at a time. Each gives a strict decrease, and all resulting cycles are simple because the closed arcs have disjoint sites and the replacement interiors avoid C and one another. There are at most k-1 chosen substitutions. The original disjoint family therefore has at most fk members. At most fk+1 sites hit all the positive-loss arcs. Indeed fix one site, take all arcs containing it as hit, and stab the remaining intervals on the cut-open line greedily at the first right endpoint. The selected intervals are disjoint.

Include a bounded number of additional marked sites so each remaining open sector has weight-distance between any two of its sites less than L/2 along that sector. For example mark the endpoints of the at most four edges containing the quarter-points on the weighted metric circle, marking both incident ends if a point is a vertex. There are h<=fk+12 marks. Between feet in the same open sector **every** ear on their bridge costs exactly their intervening arc. Otherwise this closed shorter arc missed all marks while having a positive loss.

## A bridge cannot hide its third incidences inside a sector

Three ordered feet a,b,c in one open sector cannot belong to one bridge. Connect them by a tree in that bridge with the three feet made leaves (choose one edge per foot into its connected component). Trim to their tripod. Exact neutrality for its three routes would give the sum of its a,b and b,c lengths equal to its a,c length. Their difference is twice the positive arm from b to the branching point.

A nonempty off-cycle component whose only feet x,y are in one sector is impossible too. Let F consist of the component and all its edges to x,y. The completion F+xy is 2-connected. After deleting one vertex, any surviving part of F must reach a surviving foot, by 2-connectivity of Q, and the completion joins the surviving feet. All edges of F belong to a simple x,y path in F. For example in the completion any edge and the new edge xy lie on a common cycle, by two-connectivity or subdivision followed by Menger. Every x,y path in F has the same weight, hence is shortest. Orient every edge by increasing shortest distance from x. All edges have this unique orientation and lie on directed x,y paths.

Here is an elementary obstruction to that orientation with full interior degrees. Take a topological order and the earliest vertex v with at least two predecessors. Such a merger must exist: without one, the union of the directed paths to y is just one path. A nonempty interior on that path would have degree two. Let u be the latest predecessor of v. It is internal, has only one predecessor, and has degree at least three, so choose another outgoing edge and continue on a directed path to y. This tail cannot encounter v: doing so would enter v from a predecessor later than u. Reach v via an earlier predecessor, reverse the edge uv, then take that tail. This is a simple undirected x,y path. The earlier prefix is before u except for v, and the tail avoids v and is strictly after u. If v=y, the necessary directed tail would itself already contradict the choice of u. Either way not all paths can be geodesics. Simplicity of F excludes parallel outgoing edges to v.

## Bounding the number of feet exposed across sectors

Treat the marked sites as singleton sectors in addition to the at most h open sectors. For ordered distinct sectors I,J count distinct feet in I belonging to a bridge that also meets J. For each of those feet x choose one such bridge and one of its feet y in J. By retaining one choice per bridge we retain a fraction at least 1/f, with distinct x and pairwise disjoint bridge interiors. The y sites may repeat. Order the x sites along I. If there are m retained choices, there is a subsequence of length r>=sqrt(m) on which the y sites are monotone in one direction along J, by the increasing/decreasing subsequence lemma (break ties arbitrarily). The weak monotonicity after forgetting ties suffices. The singleton case on the second side is allowed.

Fix an ear of price p_i for each choice in the subsequence. Put z_i equal to the sum of its two rail positions measured in the selected directions; z_i strictly increases because the first positions do. For all i<j the two ears and their in-sector intervals form one physical simple cycle of weight

    H_ij = z_j-z_i+p_i+p_j.

If the y sites coincide, the second interval has length zero and the two distinct ears meet there; the first feet remain different. The two sectors are disjoint. For 1<i<r the identity

    H_1i-H_ir+H_1r = 2(z_i-z_1+p_1)

has strictly different right sides. The left side belongs to a fixed translate of S-S. Consequently r<=k^2+2 and the original ordered pair of sectors has at most f(k^2+2)^2 such feet, independently of degrees or individual ear costs. Counting over at most (2h)^2 ordered pairs shows that the marks and all feet of bridges spanning sectors make a set E of O((k+1)^12) sites. This includes all feet even for a bridge meeting more than two sectors.

Every other site has a third incidence by minimum degree. All its off-rim incidences must be chords within its sector by the preceding arguments. Each is neutral and therefore spans weight at most W, hence at most W edges along C. Two such chords with strictly interleaved ends a<b<c<d in one sector cannot occur. Replacing the arc a..d by the chord ac, the reversed arc c..b, and the chord bd strictly increases L by twice the weight of b..c. This is a simple replacement.

There is no run of more than 2 ceil(W)+4 consecutive sites outside E. Otherwise a middle site has a neutral chord whose endpoints and whole shorter arc lie inside the run. Choose a chord of minimal span among those inside this arc. Its endpoints cannot be consecutive on C since Q is simple. An internal site has a chord which must stay inside the chosen arc, since leaving it strictly crosses the chosen chord. Even a chord to an endpoint has smaller span. This contradicts the choice. The marks ensure E is nonempty. The order of C is thus O((W+1)(k+1)^12), proving (1).

This written bound is deliberately coarse. It implies that for fixed W and C_0 the weighted cycle spectrum of a graph with arbitrarily large weighted circumference cannot be confined to the union of fixed-radius C_0 neighborhoods of dyadics **if the cycle sums lie on a fixed lattice**. Under that additional hypothesis there would be only O(log(L+2)) admissible values. For real nonlattice sums, the polynomial count still holds but that last cardinality argument need not apply. A large simple bounded-degree 2-connected graph has large circumference since any two far-apart sites lie on a cycle.

Small physical checks and the application to three-port regions are in the accompanying files. No Lean kernel verification is claimed here.

## A chosen cycle, unbounded link prices, and genuine bivalents

The proof also gives a useful tradeoff when there is no constant upper bound on individual link prices. Let the edges have any real weights at least one, of total T. Fix *any* simple cycle C, of q logical sites. Allow z bivalents in the 2-connected ambient graph, with all other sites of degree at least three. With k distinct cycle weights, put M=(k+1)^12+z. Then

    q^2 <= c M (T+q).                                                (2)

For weights at most W the stronger q<=c(W+1)M holds. Both inequalities use z additively in the number of exceptional sites. This also includes the pure-cycle case by increasing c.

Here the stabbing argument cannot assume longestness. Take the closed shorter arc for each ear whose substitution has any *nonzero* change. In a disjoint packing, retain one per bridge and at least half with the same sign: there can then be at most k-1. Also stab all closed intervals [a,d] in a fixed linear order around the cut-open rim containing two strictly interleaved neutral chords ab' and b d with a<b<b'<d, neutral on their indicated internal intervals. Their combined substitution using the first chord, the reversed middle interval and the second chord increases the cost of C by twice the middle interval, without using any other site of C outside the replaced portion. Disjoint such intervals permit independent strict increases, so at most k extra stabbing sites suffice. All relevant post-refinement sectors avoid the root cut. The resulting h is still O((k+1)^3). Neutrality in an open sector, and noncrossing of its neutral chords, now follow for the chosen cycle whether or not it is longest.

A two-foot nonchord bridge wholly within one sector with all paths neutral must contain a genuine interior bivalent by the directed merger proof. All such bridges are disjoint off the rim and each accounts for just two extra feet, at most 2z in total. Mark them, and mark all bivalents of C. There are O(M) exposed sites after the intersector bound. No chord can have both ends and its entire same-sector interval inside a consecutive run of unexposed sites, by the innermost chord argument. Every site at depth j (in number of rim edges to the nearer end of the run, including the exposing site) therefore has a neutral chord of weight at least j. Each chord can be charged at most twice. A run of length a has sum of its depths at least a^2/4. Summing over runs and using Cauchy-Schwarz proves (2), treating a cycle mostly occupied by exposed sites separately via T>=q. With bounded chord weights every run instead has length at most 2 ceil(W)+4, giving the stronger bounded-weight assertion.

For a cubic 3-connected logical graph on n sites, a known lower bound on ordinary circumference exceeds a constant times n^0.8 (indeed the published bound is at least that power times a constant). With total edge price T=O(n), (2) therefore forces a polynomial number of different weighted cycle lengths, even for widely disparate positive link prices. Only the ordinary number of vertices on the selected cycle is used for this application. [Liu, Yu and Zhang, Circumference of 3-connected cubic graphs](https://arxiv.org/abs/1708.08865).
