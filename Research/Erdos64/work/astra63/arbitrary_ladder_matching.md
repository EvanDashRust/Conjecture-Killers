# A matching of distant returns with unrestricted lengths

This removes the last cost restriction from the matching statement in [shared ladders](shared_ladder.md). The two steps are a geometric subdivision of the endpoint paths and the [adjustable projection through a ladder](exterior_ladder.md). Large **logical** length pays for the geometric step. No signed cost bound is assumed in advance.

Use an actual simple logical cycle C in the least failed weak-singleton derivation at scale M. The two rails, two caps and direct rungs are as in [the strip result](indispensable_strip.md). Here \(L=\lceil\log_2(2M)\rceil\) and
\[
                        V=\lceil 2^{(\log_2 L)^6}\rceil.
\]
Take a vertex-disjoint family of simple paths between different C sites, with open interiors off C and with the absolute difference in longitudinal coordinates at least five. Each has a designated starting site on a rail and the integer parts of these starts are all different. Direct extra edges are permitted. For every fixed b this family has size
\[
                                    o(M/V^b).                    \tag{1}
\]
The same proof works with any fixed exponent in place of six. At each use of the [short-span argument](indispensable_strip.md#bypasses-of-intermediate-span) the parameter playing the role of \(\log R\) is a fixed power of \(\log L\), whose square is \(o(\log M)\).

## A geometric cutting calculation

A finite family of objects each consisting of one closed interval on each of two disjoint ordered axes has an endpoint transversal of size at most 32 times its packing number. Here the axes can be finite vertex lists. We recall the elementary fractional proof. In a fractional packing of total weight W, independently select each object with probability its weight divided by eight. For intersecting objects, at least one of the four ends of one lies on the other. Thus the expected number of intersecting unordered pairs is at most \(4W/64\), since the loads at each endpoint are at most one. Deleting one member for each conflict leaves some packing of size at least \(W/16\). By finite linear programming duality there is a fractional transversal of total weight at most 16 times the packing number. In every object at least one interval has weight at least one half. Stab all such intervals by repeatedly using the first right endpoint among the remaining ones on that axis. The paid intervals are disjoint and have total weight at most the transversal weight. This proves the bound. Here 'endpoint' refers to the intervals, which are ordinary actual path portions below.

Suppose a matching of paths of lengths at least D joins an ordered simple path P to a family of disjoint target paths, all outside P. All open interiors avoid these paths and each other. For each pair of matches landing on the same target path take the interval between the two P tips and the interval between the two target tips. Concatenate the target orders formally for the second axis, without using any artificial edges in a physical path. In a disjoint collection replace each of the disjoint P intervals by its two matches and the target interval. This is one actual simple logical path of length at least \(2D\) times the size of the collection. Thus [the open-path bound](path_price_cut.md) makes the packing number \(O(ML^2/D)\). The preceding calculation gives that many cut sites on P and the target paths. Drop matches touching these sites and cut the two sides there. Now
\[
        \text{each pair of remaining pieces carries at most one match.} \tag{2}
\]
Indeed two on the same pair would have both intervals unhit. This property survives all further subdivisions.

## Preparing separated zones

Suppose (1) fails, enlarging the fixed positive integer b to absorb fixed losses. Put \(a=b+10\) and \(R=V^{10a}\). Matching paths of length below \(R^{60}\) are negligible even on the required scale. To see this apply the short-span and exterior-matching results with parameter V and any sufficiently large fixed exponent. They require a bound only by a fixed power of V on signed cost, which follows from this length cutoff. Their separation threshold \(2^{(\log_2 V)^3}\) obeys the stated growth check. The true price bills by powers of L in the exterior proof are stronger than those by the enlarged parameter. The simultaneous closure tests use the same original M.

Every path in the family has length at most M by closing along C. Take a dyadic scale \(D\ge R^{60}/2\) with all matching lengths in \([D,2D)\) and at least \(M/V^{b+2}\) members. By exchanging rails and taking a subfamily, assume starts on A. Thin to one residue modulo four of the integer parts of the starts. We will keep at least \(M/V^a\) members after the bounded-factor and negligible losses below.

If the targets are on caps, take one cap, use A for P and the open cap as target path. This case will use one source zone, the entire ladder.

Otherwise retain target sites on just one of A,B and take a common longitudinal span scale \(N\le |C|\), with individual spans in \([N,2N)\). The two dyadic selections together cost \(O(L^2)\), absorbed by powers of V. We may assume \(N\to\infty\) rapidly, for spans up to \(2^{(\log_2 V)^3}\) have already been excluded by the [intermediate-span argument](indispensable_strip.md#bypasses-of-intermediate-span), which required no price or length bound. More precisely one can discard spans through that threshold before the selection, so N is at least half the threshold.

We first have
\[
                            D=O(NV^{a} L^2).                     \tag{3}
\]
Choose a subfamily with disjoint enlarged longitudinal intervals and at least one intervening unused direct rung between them. The distinct integer parts of starts and span bound \(2N\) permit retaining at least order \(M/(NV^a)\) members by greedy selection. Traverse the paths in increasing longitudinal order, orienting each from its left end to its right end. Between them stay on the rails and switch by the intervening rung if needed. The resulting path is simple even when an individual path changes rail. Apply the open-path bound to it. This proves (3).

Partition the longitudinal coordinates into zones between successive rungs at spacing \(\lfloor N/20\rfloor\) with a common random shift. End zones can be shorter. Retain a fixed positive fraction whose two contacts avoid internal zone boundaries by at least two positions, by averaging over the shift. The ends are always in different zones. Independently color zones red or blue and keep a fixed fraction from red sources to blue targets. If the targets lie on B use A for P. If the targets lie on A form P by using A in red zones and B in blue zones, switching by the boundary rung whenever the zone color changes. This gives one actual simple path. Target paths are the appropriate blue rail portions, omitting the boundary rung tips. An extreme end contact in an end zone can be kept on the unused rail. Thus they miss P. The source blocks to be used later can occupy **both** rails in their red zones without meeting a target path.

Apply (2). Further split the source side by its zones, and the target side into the indicated paths. On the two rails and the targets cut also the \(O(L^2)\) exceptional edges from [price trimming on C](route_trim.md). The remaining total low cost is \(O(M)\). Split the target paths further into vertex-disjoint bins of chosen low diameter at most D by skipping steps that would overflow. Thus each target bin has at most \(D+1\) contacts. On the source side keep the subdivisions from (2) as a record only. The total number of source pieces and target bins is
\[
             O(ML^2/D+M/N+L^2)=O(M R^{1/4}/D),                 \tag{4}
\]
by (3), since \(D\le M\) and \(L^2 V^a=O(R^{1/4})\). In the cap case use one instead of \(M/N\). Only \(O(ML^2/D)\) matching records were lost to the actual path cut sites, negligible by the lower bound on D.

## There is room for large source blocks

In a source zone the endpoints on the other side can lie in only a bounded number of nearby target zones, since all spans are at most \(2N\). For each source zone let \(t_i\) be the number of its recorded source pieces plus the number of bins in those possible target zones. Then \(\sum_i t_i=O(MR^{1/4}/D)\) by bounded overlap. The matching count there is at most \(t_i^2\) by (2), and also \(O(N)\) by the distinct integer parts of the starts. Hence the total count is \(O(\sqrt N\,MR^{1/4}/D)\). The lower count \(M/V^a\) gives
\[
                              N\gtrsim D^2/R .                    \tag{5}
\]
In the single cap case use \(N=M\) for this estimate: all source and target pieces are in the one count and the same two bounds apply.

Let \(p=\lceil D R^2\rceil\). Form successive blocks of p records in intact red source intervals, allowing a block to cross any of the recorded subdivision points from (2) but no zone boundary or exceptional rail step. Discard a start if its next integer rung fails to be in the same intact piece. Since the starts are spaced by at least three and at most one assignment can straddle a given cut, the unused count is
\[
                           O(p(M/N+1+L^2))=o(M/V^a)
\]
by (5) and \(D\ge R^{60}/2\). For an arbitrary rail start take the next strictly later rung, as in [the interstitial extension](indispensable_strip.md#bypasses-of-intermediate-span). We have \(\Omega(M/(p V^a))\) disjoint blocks. Their rail totals sum to \(O(M)\). The total number of recorded source pieces met, counting repetitions across blocks, is at most the number of blocks plus \(O(MR^{1/4}/D)\), since both lists are consecutive. Thus a positive fraction of the blocks have combined chosen rail low at most pR and meet at most \(R^3\) recorded pieces. This follows also by dividing each failed total by its threshold and comparing to \(M/(pV^a)\).

In each remaining block use the two end choice intervals and middle triples of [the exterior argument](exterior_ladder.md#small-turns-between-prescribed-pairs-of-contacts). By (2), each target bin is offered in a choice interval at most \(R^3\) times. Hence each side offers at least \(cD/R\) distinct bins. The middle triples independently give the progression of width \(\Omega(p/\log R)\) at cost \(O(pR^4)\) before the two selected spokes. This calculation uses \(p\gg R^4\) and the rail bill pR, both available here.

## Projection

Sample target bins at probability \(R^{-20}\). As in [the dense simple projection](exterior_ladder.md#many-distinct-target-choices-give-a-dense-simple-projection), there is a choice with \(O(MR^{1/4-20}/D)\) sampled bins such that \(\Omega(M/(pV^a))\) source blocks each offer \(\Omega(D/R^{21})\) sampled choices on each side. The variance bound and Markov use only the count of different bins at each side. A block thus offers \(\Omega(D^2/R^{42})\) unordered pairs of distinct sampled bins. Each pair is available in at most \(D+1\) blocks by the total number of original contacts at one bin. Hall gives distinct pairs since \(D\ge R^{60}/2\). We obtain a simple projection with edge count per vertex at least order \(R^{17}\).

Each selected edge consists of the actual two matched paths, now with their chosen weak intervals, and the adjustable source passage. Each matched path has signed cost at most \(2D\). The head-turn cost in any visited target bin is at most D, negligible compared with \(p/\log R\). The rest is exactly the [two-price classification](exterior_ladder.md#expensive-spoke-pairs). For clarity, with \(U=10pR^4\), an edge of combined matching low above \(10U\) has an interval of signed cost at most \(4D+pR\le U\) before turns. Its robust subinterval after adding D to the lower endpoint has signed cost at most \(U+2D\), so the balanced four-clique obstruction permits only linearly many such edges. The other edges give a common even width of order \(p/\log R\) in unit-two progressions at cost \(O(pR^4)\). The price-class and incidence-parity selection loses a factor \(O(R^4\log R)\). A surviving class has average degree at least order \(R^{13}/\log R\). The [balanced subdivision theorem](https://arxiv.org/abs/2204.12012) then supplies clique order much larger than \(R^4\log R\). The overlapping even ranges of the exterior argument give a true dyadic. All chosen contacts and supports occur once on a projected simple circuit. Neither the path P used for the geometric cut nor any discarded turns have to be put onto this circuit.

This proves (1). The reduction uses the global logical path bound on the geometric exchanges, not a supposed length bound on the interior of an individual remote matching path.

The [joint finite controls](ladder_closure.md#controls) test the two-axis projection and the zone construction independently. They do not verify the asymptotic proof in a formal system.
