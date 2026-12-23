# Towards a uniform margin for ordinary two-poles

Working note. All results here use the physical comparisons below the one-defect minimum N in site_deficit.md and weighted_crossing.md. No assumption on maximum degree or a three-connected completion. This is a route via the four-port intervals in core_budget.md. It isolates a uniform gain in one of their difficult cases. It does not itself establish a uniform margin at arbitrary poles.

## A quantitative observation on nearly rigid routes

Let P be a path of m edges, indexed from 0 to m, in a graph T. Every simple path between its endpoints costs between m−e and m+e where e≥0. Consider one component W off P and the set of distinct P sites that it touches. If this set contains x<y as extreme points, its cardinality is O(1+e). Here T may omit other protected routes, and no minimum degree assumption is made in this observation.

In fact let Q be a proper x,y route through W. Its length is y−x±e by substitution. For each P foot z other than x,y choose a shortest link from z to the interior of Q through W, with no other P site, stopping at first hit. Write t_z≥1 for its cost. Write f for distance in T from the start of P. Then z−e≤f(z)≤z by appending the P suffix and erasing loops. A link hits Q at a point of f-coordinate within t_z of f(z). Along Q in forward order, f starts at most x and ends at least y−e. Its total downward variation is at most 2e by the length upper bound and the edge Lipschitz bound.

The defect g(z)=z−f(z) on P is nondecreasing of total increase at most e. Exclude every integer position in any positive-length integer interval where the g-increase exceeds one quarter of its length. There are O(e) excluded sites. Indeed a greedy disjoint subfamily in decreasing length has length sum ≤4e and its triples cover all such intervals. Thus for any two unexcluded centers z<z' we have f(z')−f(z)≥3(z'−z)/4.

Take pairwise disjoint closed intervals [z−4t_z,z+4t_z] among the remaining centers, greedily in decreasing radius. Their triples cover those centers. The f-coordinates of two selected centers differ by more than three times the sum of their two t's. In particular their links are disjoint since a meeting would give distance at most that sum. On Q delete from this list both participants of every inversion of the hit order relative to P. This costs O(e) in total t. Indeed for an inversion the larger center hits Q earlier at a larger f-value, and the downward passages of f on Q between those hits cover all intermediate values. They cover the intervals of values at distance t_z to 2t_z from f(z) towards the other center for each participant. One such interval per deleted center is enough. All are disjoint and their total length is at most the downward variation by linear interpolation.

For the remaining links the two x,y routes obtained by switching rails at each successive link, one starting on each rail, are individually simple by the common order. Their summed length is y−x plus the length of Q plus twice the remaining t sum. Each can replace P[x,y]. Hence the remaining sum is at most 3e/2. This proves the cardinality bound by the triple cover. It bounds distinct feet even with arbitrary reuse of hosts inside W.

### An untouched interval is impossible

Now assume T comes from a dyadic-free physical graph below N by deleting a protected set Z. Let m=O(n) with n growing and e=o(n), and suppose every off-path component used below plus its P neighbors is dyadic-free with degree ≥3 at each component site unless incident to Z. Assume the same degree condition on the open P. Call a P foot marked if directly incident to Z, or touching a component of T−P that is incident to Z. Then every subinterval of P of length at least any fixed positive multiple of n contains Ω(n) marked feet. Here the ends of P can be exceptions, and an arbitrary o(n) additional defects at P sites are harmless.

Suppose a positive relative interval J has o(n) such feet. Shrink it slightly at both ends. Any unmarked component W with a foot in the smaller interval and another outside J must have successive-foot gaps o(n), uniformly. Indeed at any gap use (10) of weighted_crossing.md on that single component with labels its P neighbors and coordinates the P indices. Every proper passage has price between its span minus e and its span plus e. The lower comparison holds with h=e, all prices are O(n), and there are O(n) labels. The order requirement |W|+2<N holds as the physical graph contains at least two further sites. A crossing over the gap has price at least twice its span minus o(n), proving the gap assertion.

There are only boundedly many of these components for any fixed shrinkage. Two different ones crossing the same fixed positive-width strip of J have feet at o(n) spacing throughout the strip, and one can pick alternating feet in the two components with the middle overlap of positive relative length. Substitute their two proper passages with P reversed in the overlap. This gains twice that overlap minus at most 2e, impossible. Use the two strips lost in shrinking J. By the preceding cardinality bound these components account for o(n) feet.

To apply the same argument with an actual finite section, take a closed subinterval I of J strictly inside it of positive relative length. Retain I and all unmarked components with all their feet in I, with all available edges between retained sites. Apart from o(n) marked feet and the ends, any missing incidence inside I is to an unmarked component crossing an end of I. For each fixed ε>0 the crossing components reaching εn inside I cost o(n) feet by the two-strip argument, and the two remaining bands cost at most 2εn+O(1). Chords longer than one on P require the same accounting. A chord skips all but one edge of its span, so the set of vertices in all nontrivial chord spans is O(e) by the same disjoint interval proof as for g. Thus the site deficit is o(n). Apply site_deficit.md on the section between its ends. The local minimum is at least |I|−e by substitution, where |I| counts edges. Its maximum is at most |I|+e, contradicting doubling up to o(n). This proves the assertion.

In applications a long leg of a prescribed route can be used as P while the other legs, except the shared junctions, are deleted as Z. All upper and lower bounds must be proved for replacements missing the other legs, not just for routes disjoint from all the old leg interiors.

## Uniform four-port gain when a chart omits the critical type

Use the disjoint interval assumptions of unprotected_matching.md with actual physical graph X of order below N. Denote the left ports by a,b and right by c,d. All crossing lengths use the physical graph with ab and cd omitted. Put A=min(u+q,p+r) for the proper crossing minima
\[
 u=d_{ac},\qquad p=d_{bc},\qquad r=d_{ad},\qquad q=d_{bd}.
\]
Write L for the proper maximum on ac, M the unrestricted maximum on any crossing, R the maximum from a to either right port avoiding b, and S the maximum to c from either left port avoiding d. A chart omitting ac is exactly a simple traversal a,d,b,c in that order using three proper legs. Assume such a chart exists.

**Claim.** For all sufficiently large A, uniformly in real h,k≥0,
\[
     \max\{L+h+k,\;M-h-k,\;R+h-k,\;S-h+k\}\ \ge\ (1+\epsilon) A
\]
for some absolute ε>0. A and the four lengths need not come from a shortest ambient terminal path. These are the four comparisons used in critical_interior.md for prescribed unrestricted input and output sites a and c.

Suppose not. Divide all lengths by A along a subsequence tending to infinity. Write limits with unchanged letters, inequalities ignoring terms tending to zero, and H=1−h−k. Thus
\[
   L\le H,\quad M\le2-H,\quad R\le H+2k,\quad S\le H+2h .
\]
The chart supplies M≥p+r+q. Since p+r≥1 and u+q≥1 we obtain u=H=L, p+r=u+q=1 and M=u+2q. Each leg is shortest up to o(A) and longest to the same accuracy when the other two legs are protected. We also have u≤q. Indeed if u>q then p+r=u+q with p or r below u. The complementary charts of chart_ports.md either supply a traversal omitting bd, giving M≥u+p+r, or traversals omitting ad and bc, giving M≥u+q+max(p,r). Both alternatives force u≤q. All scalar limits exist after thinning. In particular q≥1/2 and h+k=q.

For a point of the first leg let α be its distance along it to d. Write β for distance from d on the middle leg, and τ for distance from b on the last one. Any extra connection internal off the three legs, with physical length l in the same units, obeys the following restrictions.

* For a connection from first to middle with the middle hit different from d, bypass d. The path a to c so obtained has length r−α+l+q−β+p ≤ S. Thus l≤α+β−2k. Also l≥|α−β| by the proper lower bounds on ad and bd, provided both hits are interior to their own legs. If the middle hit is b use just l≥β−α, from the proper bd lower bound when the first hit is internal. Hence an interior first hit requires α≥k.
* By reflection an interior last hit connecting to the middle away from b requires τ≥h. In particular for a middle hit and last hit both interior we have q−β≥h and τ≥h.
* For a connection from first to last with first hit internal and last hit beyond b, the proper ac route gives r−α+l+p−τ≤u, so α+τ≥q. Reflected versions use the corresponding open boundaries. A hit exactly at b or d is handled by the adjacent-leg bound or the same inequality when permitted.

Consequently if k>0, p<q and r>0 a small fixed positive interval of the first leg just before d has no contacts with either other leg away from d. The untouched-interval result gives a contradiction. The reflected exclusion applies if h>0, r<q and p>0. If p=0 then r=1 and R≥r forces k>0, impossible. Similarly r=0 is impossible. Thus k>0 implies p≥q, and h>0 implies r≥q. For k,h both positive this forces u=p=r=q. If k=0 then h=q>0, r≥q and r≤R≤u≤q, giving the same conclusion, and similarly if h=0.

### The balanced case

We now have u=p=r=q=1/2 in the limit and L=u, h+k=u. Use a shortest proper ac route as P in X−{b,d}. All its competitors have length u up to o(A) in the scaled notation above. Choose a fixed closed interval J of positive width strictly inside
\[
                        2h/3 < x < u-2k/3.
\]
Choose it a positive distance from u/2 as well. The untouched-interval result requires a positive fraction of A distinct feet in J marked by b,d. No direct contact is possible, since a contact to b at x would give p≤u−x, and one to d gives r≤x.

Consider any component W of X−(P∪{b,d}) touching J and one or both unused ports. Each contributes o(A) P feet by the quantitative observation. Write B(x),D(x) for lengths of arbitrary proper approaches from x through W to b,d respectively where present. These prices are at least x and u−x respectively in the limit, by the proper minima p and r. All proper passages through W between P labels have prices within o(A) of their spans. All b,d passages through W have price at least q=u. The upper prices for all pairs are O(A). For P,b or P,d append a P tail on the appropriate side to get a crossing, and the other types are immediate.

Take two small closed strips of positive relative width in the displayed open interval, strictly to left and right of J. Except for at most two components we can find an open gap of fixed positive width without P labels in each strip. Indeed if two components both put a label in each of four ordered small separated bins in the same strip, use the alternating reversal contradiction. Work with those same four bins for every component. For W touching b choose a missing bin on the left, and otherwise one on the right. Use exterior labels all the P neighbors together with the unused ports touched, placing b at coordinate zero, d at coordinate u. Use the actual unscaled P length for the latter before taking limits. Both sides of the chosen gap are occupied. All crossing lower bounds needed in (10) of weighted_crossing.md hold up to o(A), with no low sites of W. Thus some crossing costs at least twice its coordinate span up to o(A). It cannot be a P,P crossing.

If the witness is b,x, its price is at least 2x up to o(A), with x greater than 2h/3 by a fixed positive amount. Take any **other** W' touching b with a P contact z in J different from x. It supplies a b,z price at least z. Replacing P between x and z by these two disjoint arms adds at least
\[
                2x+z-|x-z| \ge 3\min(x,z)>2h
\]
in scaled units, with room to spare, giving an ac path avoiding d longer than S. Such another W' exists whenever the b-witness groups charge a positive relative number of sites of J. Each W accounts for only o(A) feet, and the single forbidden site x costs one. This deals in particular with arbitrary repeated witness labels. The d,x case is symmetric.

It remains that b,d witnesses account for a positive relative number of sites of J. Fix one witness of price at least 2q up to o(A). For any different such W' take a site z in J that it touches. Approach b via this second W' after the P prefix, and use the first witness to d, giving M≥2z+2q. From the other end use the reflected route to get M≥2(u−z)+2q. Thus z tends to u/2, impossible by the choice of J. This proves the uniform gain claim in the chart-omission case.

## Uniform gain in the alternating sum on *every* disjoint interval

Here is a simpler use of near-rigid routes that does not require choosing a critical type or testing for its chart. In the notation of disjoint_core.md, let A be as above, B the larger matching sum of proper maxima, G the larger matching sum of unrestricted maxima. Assume the disjoint four-port interval hypotheses as above.

**Theorem.** There is an absolute ε>0 such that, for all sufficiently large A,
\[
                      B\ge (1+\epsilon) A.
\]
Consequently G+B≥(4+ε)A by complementary charts.

Suppose B/A→1, A→∞. In units of A we have u+q=p+r=1 in the limit, and each of the four proper types has maximum equal to its minimum in the limit. At least one minimum has limit zero. Indeed if all were positive, express these four limits as row plus column potentials (possible by equality of matching sums). In any component off the four ports touching the two sides apply weighted_crossing.md (9) on the two sets of its labels. All nonports here retain all incidences and every distinct-label passage costs O(A). The next paragraph checks the price hypothesis also for same-side passages. Assign the weight on each port's incidents to be a large common constant minus its potential in the scaled units, rounding to integers after rescaling. Then every weighted minimum has the same limit in units of A, and every proper price with doubled weights falls short of twice this limit by the positive corresponding type minimum. This contradicts the weighted crossing estimate. A component meeting both sides exists since a single edge costs o(A).

For the price check one may assume G=O(A) when proving G+B≥(4+ε)A. For B alone, in a component C meeting both sides every path between different labels of one side has length at most twice the maximum proper length on the opposite-side crossings. Join an actual opposite label to this path via C, stopping at first hit, necessarily internal. Its two continuations give proper crossings, so the bound follows. Thus (9) itself applies since the number of labels is at most four, |C|+2<N and the error is o(A).

By permuting the two names on either side, take ac a zero type. Thus u=0, q=1, p+r=1. By exchanging the two sides if needed take p≥1/2. Take as P a shortest proper b,d path in X−{a,c}, from b at coordinate zero to d at coordinate q. Use the untouched-interval result for Z={a,c}. It applies since the maximum proper b,d cost differs from the minimum by o(A). Fix a closed interval J of positive width strictly inside (0,p). There are Ω(A) marked P sites in J.

A marked foot x here cannot contact a directly or through a component off P∪{a,c}, since then by its P suffix r≥q−x up to vanishing errors, whereas x<p=q−r. A direct edge to c would give p=x up to vanishing errors by the P prefix. Thus it touches a component W seeing c but not a. For every P label y other than d of that W we have y≤p+o(1) in the scaled units, **every** proper y,c route through W costs p−y up to o(1), and every proper P,P passage through W costs its span up to o(1). The y,c assertion follows by prefixing to y from b, provided y differs from d. If d itself is a label, a d,c approach bound requires care, as the P prefix then hits d. We handle this case next.

Use all P labels of W with their P coordinates, and c at coordinate p. The preceding y,c assertion and coordinate bound apply for y **other than d**. If d occurs its coordinate q is at least p. All d,c prices are O(A) in original units by linking the chosen x through W to a first hit on the interior of the d,c passage and extending both ways, as both x,c and x,d prices are O(A). Thus (10) of weighted_crossing.md applies to any gap of coordinates strictly between x and p, with all prices crossing that gap equal to their coordinate differences up to o(A). The exceptional d,c pair never crosses such a gap. All these gaps are therefore o(A). Every such W puts P feet at spacing o(A) on a fixed strip strictly between J and p. At most one W is possible by the alternating reversal argument above, and it touches o(A) distinct P sites by the quantitative observation. This contradicts the marked feet count and proves the theorem.

For bounded A the strict inequality B>A is not needed. The alternating sum e=G+B−4A is uniformly positive by the existing finite argument of disjoint_core.md. Indeed e<1 implies e=0, and any nontrivial off-port part behind a two-cut of the local cap gives e≥9 by that argument. With the cap three-connected the cell_two.md gain applies. This use of the cap proof requires the standard whole-interface deletion condition of the physical chain. Thus for the actual chain intervals one can take a single constant c>0 with G+B≥(4+c)A for every A.

## Active overlaps also have uniform alternating gain

In an active overlap {a,w} to {z,w}, use D,B for the minimum and maximum proper a,z price avoiding w. Use M,N for the unrestricted maxima on a,w and z,w. We have
\[
                         B+M+N\ge(4+c)D
\]
for a uniform c>0. Indeed take two disjoint-interior proper a,z routes in the moving block. One of them, or a modification of the pair, admits a link from w to its interior meeting neither route elsewhere. To see this take a contact of w in the open block and go to first hit of the pair avoiding a,z. If there is none in that component of the open block, take a new a,z route through the component, retaining the other route outside it. The possible link from outside the block at the contact has interior disjoint from the block by the active-overlap geometry. With Q the linked route, use the other route P in either direction, then Q back to the link. This gives M+N≥2|P|+|Q|+2≥3D+2.

Consequently the only possible failure has D growing and B=D+o(D). Keep these two proper routes. Apply the untouched-interval lemma on P in the graph with w deleted, noting that the moving block and all components incident with it except at the ends have full interior incidences apart from w. In every fixed positive relative interval there are Ω(D) marked feet. The component off P containing the interior of Q has only o(D) P feet by the quantitative observation. Thus one can take a link from w to an interior point of P at distance o(D) from a, avoiding Q and meeting P only at its last point. This follows by taking successively smaller fixed intervals and diagonalizing. Now traverse Q from a to z and go backwards on P to the link, obtaining M≥2D−o(D). Reflect to get N≥2D−o(D), contradiction. This proves the assertion, including bounded D by the initial estimate.

## A consequence on ordinary poles and the exact obstruction to this summation

Consider an ordinary two-terminal connected dyadic-free graph below N with terminals of degree two and all other degrees at least three. In any 2-connected member with the disjoint-mark ordering from overlap_run.md, suppose that the chain between the extreme two-mark cuts has only disjoint intervals (extra pair resources may be omitted). This needs only a physical decomposition of the stated kind. It does not assume an arbitrary pole has such a decomposition. Write T for the sum of the four private end-arm minima, and A_i for the disjoint interval parameters. Let λ=2+γ.

One useful extremal formulation is to minimize (b−2d−5/2)/d over the nonbridge full blocks in a fixed physical graph, allowing all full connected two-terminal subgraphs that are 2-connected with bivalent terminals. The minimum γ is positive by full_third.md. A nonbare private arm with k≥1 nonbridge blocks then has
\[
 B_{arm}-\lambda d_{arm}\ge(5/2)k-(1+\gamma)(k+1)
                           \ge 1/2-2\gamma
\]
when γ is small. Indeed the chain cannot have consecutive bridges, each open nonbridge block retains all its interior degrees, and both block terminals must be bivalent by the one-defect test. A bare edge pays −1−γ.

For disjoint intervals the two alternating assignments of proper and unrestricted maximum matchings in disjoint_core.md give
\[
 4b\ge 2\sum_{arms} B_{arm} +\sum_i(G_i+B_i),\qquad
 2d\le T+\sum_i A_i .
\]
The pair resources omitted can only help these bounds. Hence on a minimizing sequence with γ tending to zero,
\[
 10=4(b-\lambda d)
    \ge -8(1+\gamma)+(c-2\gamma)\sum_i A_i .
\]
Thus the total proper matching cost in this branch is absolutely bounded. The two-pole blowup cannot escape through an unbounded chain made only of disjoint cells. If the original distance is large in this branch it must be carried by one or more end arms. The combined maximum matching prices are bounded as well by the first display with the arm estimates. This leaves a bounded central transit with potentially large private physical expansions at its ends.

For mixed chains the tempting assignment of the active prices B,0 on its proper matching and M,N on its unrestricted matching is **not justified**. A stationary w may be visited by the unrestricted step before the active step, then avoided by the a,z route, then visited by the unrestricted step after it. This repeats w. On a stationary string this obstruction can persist through many moves. Nor may one replace the two simultaneous families in the definition of the alternating sum by an unrestricted concatenation using both paths through w. For mixed chains the valid one-sided transfer still uses the maximum unrestricted plus minimum clean prefix quantity Φ of gap_transport.md. The chart-omission estimate above targets exactly that transfer. The alternating gain theorem alone does not give the same gain for Φ.

## The corresponding near-equality classification for Φ

The following is a further reduction. Retain the four-port notation above and assume real h,k≥0 give
\[
 \max(L+h+k,M-h-k,R+h-k,S-h+k)\le A+o(A)
\]
along A→∞. Use scaled limits as in the chart argument. In particular H=1−h−k≥L, M≤2−H, R≤H+2k, S≤H+2h. Then necessarily
\[
 u=L=H=0,\quad q=1,\quad R=L_{ad}=2k,\quad S=L_{bc}=2h,\quad h+k=1.
\]
Here the two missing proper types use the notation of unprotected_matching.md. The unscaled structural consequence on the surviving subsequence is a single open a,c block T with a single mixed component attached at an interior vertex v, as detailed below. Terminal incidence into the mixed component is **not** presumed cubic.

### A rigid channel with one protected terminal

First take any three-contact component C with contacts b,d,v. Use just the edges incident with C. Suppose proper b,d prices through C (avoiding v) all equal q>0 up to vanishing scaled errors. Let p₀,r₀ be its proper v,b and v,d minima and P₀,Q₀ the corresponding maxima. Assume all proper prices and the simple crossings used are O(A) before normalization. Then
\[
                Q₀\ge q+2p₀,\qquad P₀\ge q+2r₀.
\]
For the first take a proper b,d geodesic from coordinate zero to q. The untouched-interval result shows that every fixed positive interval has Ω(A) sites in contact with v, directly or via off-path components. When p₀>0 choose a small interval strictly between 0 and min(q,p₀), near 0. Direct links to v are impossible by prefixing to the link. Each contacting component accounts for o(A) sites. Place the v label at p₀, and use the P coordinates for all P labels of each such component. For x<min(q,p₀) every proper x,v route through the component costs at least p₀−x by prefixing from b. On a second fixed small strip to the right of the chosen interval but still below min(q,p₀), all except at most one of the contacting components have an empty one among four ordered separated bins, by the alternating reversal. Thus (10) of weighted_crossing.md across a missing bin gives some proper y,v route of price ≥2(p₀−y) up to vanishing errors, starting left of the bin. A P,P crossing would give the usual contradiction. If y differs from b the y,v route can be prefixed along P from d, giving Q₀≥q−y+2(p₀−y). If y=b instead, choose the original interior foot x near zero in that same component. Join x through the component to a first hit z on the interior of the b,v witness, and follow it to v. The resulting x,z,b route costs at most x+o(1) by rigidity. Thus the part of the witness from b to z costs at most x+o(1), and prefixing from d to x now gives a proper d,v price at least q+2p₀−2x−o(1). Take both intervals arbitrarily close to zero. When p₀=0, use simply a marked foot arbitrarily close to zero and append an arbitrary link, proving Q₀≥q. Reflection proves the second assertion. The bound on proper prices needed in the application of (10) holds since appending the appropriate prefix or suffix in P to a P,v passage gives a v,b or v,d proper passage. At a P endpoint use the passage itself.

### Near equality without an omission

No chart omits ac by the uniform gain result. There are thus charts in both orders
\[
            a,c,b,d \qquad\hbox{and}\qquad c,a,d,b .
\]
Call them I and II. Reflect the names if necessary so r≥p and put Δ=|u+q−p−r|. Their excesses over u+p+q and u+r+q are at most r−H−Δ and p−H−Δ respectively. This yields
\[
 r\ge p\ge H+Δ,\qquad q\ge r+H-u,\qquad 1\le u+q .
\]
In particular H≤1/2 and q≥1/2.


The case p=r=u=H=1/2 is already excluded by the balanced case above. Otherwise q>1/2. Indeed q≥1−u with u≤H≤1/2, and equality at 1/2 would force all four values equal.

Form T as in critical_no_omission.md, the chain of all proper a,c routes in X−{b,d}. Every nonempty component off T in this deletion has all its external neighbors among b,d and at most one T site. There are at least two neighbors by 2-connectivity of the cap. Call a component with all three contacts mixed and name v its T attachment. Components with just two contacts are private, and we will include a possible direct T-to-port edge as a private approach of length one. Every use of a private approach of minimum m can be lengthened independently to at least 2m−1 by the ordinary physical comparison. At most o(A) error is needed for the −1 after scaling.

For a mixed component at v write P,Q for its proper v,b and v,d maxima, and s_v,t_v for maxima in T from a,c to v respectively. Then
\[
  P+Q\ge 2q,\qquad S\ge t_v+P,\quad R\ge s_v+Q,
  \qquad u\le s_v+t_v\le 2(1−q)\le 2u.
\]
Use three_port_sums.md and the physical continuations to the corresponding ports. In particular when T is a single nonbridge block and v is internal, s_v+t_v≥3u by the two orders through the opposite end. Indeed a to c to v costs at least u+dist_T(c,v), and the opposite order costs at least u+dist_T(a,v). Hence such an internal attachment requires u=0. Also L≤s_v+t_v by linking v to any a,c route at first hit.

No mixed component can have proper b,d maximum q in the limit. Otherwise all such routes cost q up to o(A). For internal v its v,b and v,d proper minima p₀,r₀ satisfy p₀+r₀≥1−H. Indeed append the two portions of a proper a,c route through v to the appropriate arms to see p₀+r₀≥p+r−L. At the endpoints the first bound is replaced by r₀≥r for v=a and p₀≥p for v=c. In these cases the following arithmetic requires only p₀+r₀>1−q if q>1/2. This follows from p≥H and 1−q≤u≤H unless p=H=u=1−q, or similarly for r. In that exceptional numerical equality use the additional term s_v+t_v≥u in the next bound. Indeed the rigid one-protected-terminal result gives
\[
        2\ge R+S\ge s_v+t_v+2q+2(p₀+r₀).
\]
The right hand side is strictly larger than two for internal v or an end with u>0. When u=0 and p=0 the end v=c needs separate care, and likewise if r=0. These endpoint exceptions are handled just below. The upper-price assumption of the rigid result follows from the displayed bounds on P,Q and from M for b,d.

To remove those exceptions note that p=0 forces u=H=Δ=0, q=r=1, and the second chart c,a,d,b is tight. Indeed p≥H+Δ and 1=min(u+q,p+r). Its middle leg a,d has every replacement avoiding the other legs shortest and longest to within o(A). Since R≥r, k≥1/2. An interior point of that middle leg at small fixed positive distance γ from d cannot link to the last leg away from d. Bypassing d with this connection gives a crossing to c avoiding d, priced at most S≤2−H−2k. Comparing the proper d,b minimum forces γ≥k, exactly as in the previous chart calculation. Nor can it link to the first leg away from a since the a,c proper bound is L=0 while the portion back to a alone costs 1−γ. The untouched-interval result forbids this. Thus p>0 and r>0. In particular for an end with u=0 the displayed arithmetic is also strict. Only strict excess over 1−q, or equality with u>0, is needed at an end.

### The entrance at d in the second chart

It must be mixed. To verify this, the a,d leg follows T up to some v≠c and then goes to d directly or through an off-chain component. Any private approach from there to d has minimum ≥r−L. If used by this leg, replacing it by its maximum gains at least r−L over the leg's mandatory minimum r. This follows by retaining the original portion to v, which can also precede the minimum. The chart II budget p−H−Δ then requires r=p, H=L, Δ=0. Furthermore every mixed component would supply an independent proper b,d traversal after that approach, necessarily of maximum q, which is impossible. No private d,b piece can occur from d to b either by its additional positive gain ≥q over minimum. If r>H, any passage of the last leg via T requires yet another private d contact of positive minimum r−L, impossible as well.

This leaves the special possibility p=r=L=H=1/2 and q=1−u>1/2. Both chart budgets vanish. With no mixed component the final d,b leg must enter T at j and leave at j' via private approaches of o(A) physical cost. Indeed their gains over the corresponding shortest choices have to be o(A), and the choices are independent. Each a,c path in T through j has a suffix to c of o(A) edges, since its prefix can precede the approach to d and r=L. Likewise a,j' prefixes have o(A) edges. The two short portions to c and from a are disjoint. More precisely their interiors avoid both a,c. An intersection would give a path j to j' avoiding a,c of cost o(A), impossible by the proper d,b minimum q and the short contacts. Join the two short portions by the segment of the actual j,j' passage in T between consecutive hits of opposite portions. This segment still costs q up to o(A), since restoring the unused short parts would give a proper d,b route. It yields a proper a,c path longer than L. The same argument forbids such a final leg via **two private approaches** whenever both chart budgets vanish, whether or not mixed components exist.

### Exclusion with two or more mixed components

Suppose there are at least two mixed components. For a mixed W at v extend the s_v or t_v approach through W to b or d, respectively, and then take a proper b,d route in another mixed W' in the appropriate direction. If B' is the latter component's proper b,d maximum, we obtain
\[
       M\ge B'+\max(s_v+P,t_v+Q),\qquad
       s_v+t_v\le4u-2H-2(B'-q).
\]
Here 2M≤4−2H, P+Q≥2q and 1≤u+q. Thus u>0 and H<3u/2 since B'>q.

Let v be the T attachment used by the a,d leg of II and let w be the T departure for the c,b leg of I. Their approaches from a and c are disjoint. In a chain with at least two blocks the v approach cannot use the far junction of the first block, since its preceding c,a path did. The w approach is similarly confined to the last block. In a single block v=a by the two-fan estimate and u>0, and the approach to w misses a. Thus w must also use a mixed component, different from the one at v. Otherwise an independent proper d,b route in any other mixed component would complete a chart omitting ac. The same reasoning excludes a third mixed component. Denote the two components by W and W'.

If the chain has at least two blocks write g₁,g₂ for the minimum transits on its first and last block. If v≠a then v is internal in the first nonbridge block and
\[
                  s_v+t_v\ge u+2g₁.
\]
Use the two opposite orders through its other endpoint or a within that block, summing as for the single block, then add the remaining minimum to c. Thus g₁<(3u−2H)/2 by the independent bound. If v=a, no b-only approach is possible from T away from a. Otherwise use the passage a to d in W, a proper d,b route of W', and the b-only approach followed by a path to c avoiding a in T. Similarly if w=c no d-only approach exists away from c. In every case a b-only approach outside the first block minus its far junction is impossible. It could be reached from c avoiding the fixed a,v approach, giving the same omission. Apply the reflected statement to d-only approaches at the other end.

Consequently the entire middle chain has full interior degrees, also including the first block if v=a, and the last if w=c. Include the intervening junctions except at the two new ends. Each such site has no lost contact, since there are no other mixed components. Let g be the distance of this middle part and put g₁=0 or g₂=0 in the sum if the corresponding block was included. It is harmless to have a trivial middle part. Then H≥L≥u+g by the ordinary block-chain comparison up to vanishing errors. On the other hand g₁+g₂<3u−2H implies g=u−g₁−g₂>2(H−u), impossible. In a single block v=a and w=c, so T has full internal degrees and H≥2u, also impossible.

### The single mixed component

We have just one mixed W, used at v in chart II. The part of II from v through d to b is internal to W except at d and the two ends. Indeed after reaching d another use of W cannot leave via the already occupied v. Leaving d instead via a private d,T connection would also require a private T,b connection, since entering W via v is impossible. If r>H this already exceeds the chart allowance by the d contact if r−L>p−H−Δ, and otherwise r=p>H and both gains are positive, summing to more than the allowance. If r=H the short-contact argument for two private approaches applies. A private d,b route itself is excluded by the gain q over its minimum, larger than p−H−Δ since q≥r+H−u and H≥u. In the possible equality q=p and H=0 one would have u=0 and p≥q≥1, while r≥p and Δ≤p forces an additional positive Δ. Thus the strict inequality holds.

Whenever the approaches in T from a to v and c to the departure w of I are disjoint, w≠v and its continuation to b is private. Use the a,v approach, the v,d,b route just proved and the reversed approach from b to c. This is a chart omitting ac. Thus those two approaches intersect. The block argument above forces T to be one block with v an internal site. Indeed if v=a the opposite approach misses it, and v cannot be c. Hence u=0 and s_v+t_v=0, giving L=0 and q≥1. Now 2≥P+Q≥2q gives q=1 and P=S, Q=R.

Use site_deficit.md on W with v,b,d and just the incident edges. Every b,d path has length at least 1 in the limit, even through v, since the proper v,b and v,d minima sum to at least p+r−L≥1. The only possible defects are the three specified vertices. Thus M≥2, forcing H=0. Since v is internal in T it has links to a avoiding c and to c avoiding a. Appending the respective Q or P passages makes proper a,d and b,c crossings. This yields exactly the asserted classification.

### Interpreting it as a one-sided transfer

At the left pair take arbitrary maxima F_i,U_i, with U_i≥F_i for clean and unrestricted families. At the right pair take the corresponding extended maxima F'_j,U'_j. The only required extension rules are actual ordinary concatenations. Subtract a common constant from all incoming and outgoing maxima to normalize max U=h and min F=−h. Write max U'=A+k+o(A) and min F'=A−k+o(A), so the outgoing sum max U'+min F' exceeds the incoming sum by only 2A+o(A), the borderline case of the Φ comparison. Relabel so U_a=h and F'_c=min F'. Since h,k≥0 and the extension at c via a is available, both are O(A).

Extending the best unrestricted family at a through a proper a,c path gives L+h≤A−k+o(A). Extending clean families through any crossing gives M−h≤A+k+o(A). Extending at a via crossings avoiding b gives R+h≤A+k+o(A). Extending clean families to c via crossings avoiding d gives S−h≤A−k+o(A). These are exactly the comparisons above. Thus in units of A the classification holds, without assuming right incoming data. In particular
\[
 F'_d\ge h+L_{ad}=h+2k=1+k,\qquad
 U_b\le 1-k-L_{bc}=-h.
\]
So max U'−max F' tends to zero and U_b=F_b=−h. Let θ=max U−max F. Using the chart a,c,b,d from the clean family at a gives
\[
              1+k\ge F_a+u+p+q=h-θ+p+1 .
\]
Indeed F_a=max F since the other clean value is the minimum. Consequently k≥h+p−θ, and p is strictly positive by the exclusion above. By contradiction using subsequences this has a uniform meaning in the original units. There is an absolute c>0 such that on any sequence with A→∞ and one-sided gain o(A), one has
\[
             θ_{out}=o(A),\qquad h_{out}\ge h_{in}+cA-θ_{in}
\]
eventually. Here h anywhere is (max U−min F)/2, unaffected by common translation. Also writing γ=min U−min F, the ordinary alternating comparison gives
\[
         (γ-θ)_{out}-(γ-θ)_{in}\ge cA-o(A).
\]
Indeed extend both unrestricted inputs via a proper maximum matching, and both clean inputs via an unrestricted maximum matching. Then add, using the identity
\[
         \sum F_i+\sum U_i=2(\max U+\min F)+γ-θ.
\]
No uniform four-comparison lower gain for Φ alone in the single-mixed case has been inferred. These are necessary numerical changes along any failed positive-gain transfer.

### Additional bound useful at active steps

Individually M,N≥4D/3−O(1) in the above active notation. For N take the unrestricted minimum n from z to w within the overlap. On the full overlap with ports a,z,w the physical detour estimate gives N≥2n−O(1). Also N+n≥2D. Indeed if a shortest z,w path uses a this follows from n≥D and N≥n. Otherwise, let x be its last site in the moving block before w and t the remaining length. The part to x stays in the block since every external component there excluding w attaches to the block just once. For internal x a two-fan in the block makes a z,a,x path of length at least D+dist(a,x) in that block. Append the t tail, and use D≤n−t+dist(a,x). End contacts have been removed in an active step, so x is internal. This proves the bound and the reflected case.

When both sides of the same disjoint interval have the near-flat comparison with opposite incoming data at its two pairs, one can use a as the actual maximizing left unrestricted label and c as the actual maximizing right unrestricted label. In the joint comparison normalize each side separately so max U=h or k and min F=−h or −k. If every admissible sum of normalized prefixes and one physical crossing is ≤A+o(A), the preceding classification applies, since each of its four comparisons uses one or two clean sides. On the chart a,c,b,d use both clean prefixes, the left at a with cost at least h−θ_L and the right at d of cost at least −k. The resulting inequality is θ_L≥h+p−k in scaled units. Reflection gives θ_R≥k+r−h. Thus
\[
                          θ_L+θ_R\ge p+r\ge1
\]
in the limit. In particular one of the two incoming gaps max U−max F must pay at least (1/2−o(1))A in actual units. The individual one-sided estimates are valid with a virtual right choice as well, as shown above.

### Two middle levels are paid on every near-flat disjoint step

The one-sided statement actually gives γ_in=o(A) from U_b=F_b=−h. There is also the lower bound γ_out≥k+r−h in scaled units. Indeed the chart c,a,d,b extends the clean input at b to an unrestricted output at c of cost at least −h+u+r+q=1+r−h, while the other output at d is a maximum. Equivalently, along a one-sided near-flat step in original units,
\[
\begin{aligned}
 (\max F)' &\ge \max F+A+p-o(A),\\
 (\min U)' &\ge \min U+A+r-o(A).
\end{aligned}
\]
Both p and r here denote the *unscaled* proper minima and both are bounded below by an absolute positive multiple of A by compactness and the p=0 exclusion. Therefore both middle quantities, after subtracting half the common normalization max U+min F, increase linearly. In terms of the previous notation these normalized quantities are h−θ and γ−h. This also gives θ_in+γ_out≥A−o(A). The gain is simultaneous in the numerical inequalities only.

### A bounded equality test

For the exact integer Φ comparison suppose max U'+min F' = max U+min F+2A. Use the one-sided h,k as above, now half-integral, with h+k integral. Then M≤A+h+k, R≤A−h+k, S≤A+h−k, L≤A−h−k. The prescribed input estimate unprotected_plus_two.md gives M+R,M+S≥2A+2, hence h,k≥1. If h+k≥3 and each is ≥3/2, the exclusion in critical_interior.md applies directly. In the no-omission case it uses only M+L≤2A, R+S≤2A and A−L≥3. In the omission case the chart gives M+L=2A, hence M−R≥2h≥3 and M−S≥2k≥3, exactly the extra requirements. The following rules out h+k=2. It assumes the usual whole-interface deletion test of a physical chain interval.

Then h=k=1, M=A+2 and R=S=A by the preceding bounds. Complementary charts give 2M≥3A, hence A≤4. If L<A−2 the no-omission case is already excluded and the omission case impossible by M+L<2A. Thus L=A−2, and A=3 or 4.

The cap is 3-connected. Indeed a nonport side behind a pair supplies a proper traversal with spread ≥9 by disjoint_core.md and the physical private comparison, impossible for M≤6. A different two-cut is excluded by the hypotheses on the interval and whole-interface deletion. Consequently there is no component with only two attachments off the a,c chain T in X−{b,d}. Every remaining such component W has one T attachment v, and neighbors b,d. Every site in W lies on a proper v,b passage and a proper v,d passage. For the former, an excluded portion would be behind its one attachment to the v,b chain and d, impossible. Thus if P=2 or Q=2 in the mixed notation, then W is a singleton by uniqueness of a common neighbor. Such a singleton joins v,b,d.

If A=3, T is the edge ac. At a mixed attachment a we have P≤S−1=2, and at c the reflected Q≤2. With no mixed component, b and d lack their required degrees since q≥2 forbids bd. With two singletons there is a square through b and d. With one singleton at a, c must see b for degree and we have a square through a,c,b and the singleton. Reflect for the other attachment.

If A=4 and u=1, T is a triangle with common neighbor j. At a or c a mixed component again has P or Q at most two by using the two-edge T route. At j the same holds using the length-two routes from either end through the other. A singleton contradicts q≥3. Without a mixed component, both b,d must use j since bd is absent and b,d have at least two physical neighbors, also impossible by q≥3.

Finally A=4 and u=2 gives just T=a,j,c. A mixed component at a or c is again a singleton, say at a. Every other mixed component must have b,d maximum at most two. Indeed traverse T from c to a, use the singleton to d and then the other component to b, for total at most six. This gives two common neighbors of b,d, impossible. Then j needs its third edge to b or d, making a square through a and the singleton. With no mixed component at a or c, degree forces ad and bc, contradicting A=4. This proves that any exact equality must have one of h,k equal to one, the other at least two, and a chart omitting ac.


## Uniform Φ gain on all sufficiently large disjoint steps

A further argument **excludes the last single-mixed case above**. The key is the near-equality analysis of three-contact components proposed by the parallel active-overlap investigation. I give the portion used here in detail. This part needs no ambient isometry hypothesis beyond the indicated three distances, and it does not require the moving part to be a single block.

### Equality with three contacts

Use a connected nonempty component W with exterior contacts b,d,v and all the edges incident with W. Assume all interior degrees at least three and the physical hypotheses of three_port_sums.md. Scale by A→∞. Proper means internally in W. Let D be the proper b,d minimum, p₀,r₀ the proper b,v and d,v minima and P,Q their respective maxima. Assume in the limit
\[
                     P+Q=2D,\qquad p₀+r₀\ge D .
\]
All these quantities are O(A) in original units. We claim
\[
                    p₀=P/2,\qquad r₀=Q/2
\]
in the limit. Moreover in any simple v,d,b route with its interior in W apart from d, the two passages reaching and leaving d can each be independently lengthened to gain Q/2 above their own *minimum* contribution at d. In particular
\[
                \max |v,d,b|\ge D+3Q/2
\]
whenever this order exists. An individual proper d,b route of length at least D can likewise be chosen to cost at least D+Q/2 by maximizing just its d approach. The reflected statements hold with P at b.

To verify this, follow the middle proof of three_port_sums.md. Keep S, the union of all proper b,v routes, in the graph with d deleted. Every W neighbor of b or v lies on this chain. An approach to S from d is a direct edge to a site x or passes through a component off S with its unique chain attachment x. Such a component has just d and x as external neighbors. We have x in W, since all the W neighbors of b,v belong to S. Write δ,T for the approach minimum and maximum. They satisfy T≥2δ−1 in the original units and T≤Q by appending a suffix to v inside S avoiding b.

**Every such x has distance o(A) to v inside S−b.** All estimates in this verification suppress o(A) terms in original units, including the fixed losses of one edge. Choose a b,v path through x in S and let y be the first site after b. Let J be the chain of x,v paths in S−b.

* If y belongs to J, put h=dist in S−v from b to x. We have D≤h+δ and P≥h+dist_{S−b}(x,v) using the chosen route. A path in J from x to v through y costs at least h−1, by prefixing its reversed x,y portion with by. Thus Q≥2δ+h up to the fixed error. Summing proves the assertion.
* Otherwise let u be the unique attachment to J of the component at y of (S−b)−J. The chosen b,v route goes through u and stays in J thereafter. As in three_port_sums.md enlarge this component by all parts off S attached in it, obtaining a region with contacts b,u and possibly d. If d occurs, the proper b,d minimum of this region is at least D. The two proper maxima to u sum to at least 2D in that region. Each extends through the chosen u,v portion in J passing through x. Hence that portion is o(A).
* If d does not occur, let l be the proper b,u minimum through the enlarged component and t the distance u to x in J−v. The b,u route, this latter path and the d approach concatenate to give D≤l+t+δ. The b,u maximum followed by the chosen continuation gives P≥2l+t+dist_{S−b}(x,v) up to the fixed loss. An x,v route in J through u costs at least t, hence Q≥2δ+t up to the fixed loss. Summing proves the assertion also here.

It follows that r₀≤δ+o(A)≤Q/2+o(A). The reflected estimate is p₀≤P/2+o(A), proving equality in both by the hypothesis on their sum. Thus **all** d approaches to S have minimum Q/2 and maximum Q up to the vanishing errors, uniformly by choosing arbitrary failing approaches. Any proper d,b route starts by one such approach as far as its first S hit, because all neighbors of b lie in S. The remaining portion costs at least D−δ since it could follow the shortest approach. Similarly a v,d,b route uses two such approaches with distinct S attachments. A repeated attachment would repeat that site, and a repeated off-S component would require that same attachment. Neither remaining portion can meet a used approach interior again since those interiors are private to their two contacts. Thus replacing both approaches by maxima gives a v,d,b route of price at least r₀+D+Q in the limit, as asserted. No simultaneous optimization between the b and d versions of this argument is used.

### Application to the remaining mixed component

In the single-mixed case D=q=1 in the notation just used. Its proper b,d minimum in W itself is at least q and at most (P+Q)/2 by the three-contact estimate, hence equals q in the limit. The other proper minima p₀,r₀ are at least p,r by the negligible T approaches. Thus p₀+r₀≥p+r≥1. The preceding equality result applies. It gives p₀=p, r₀=r, P=2p, Q=2r and p+r=1.

We already exhibited the route of order v,d,b within W, so M≥1+3Q/2 after approaching v from c through T. For the reflected order examine the c,b leg of chart I. If it leaves T through W it uses v, and the subsequent b,d leg must also stay in W. A departure into T would require two private approaches, as v was already used. They gain at least p+r=1 over their minimum contributions, exceeding the chart I allowance r since p>0. A private b,d piece alone is impossible by the same comparison. This gives the v,b,d order and hence M≥1+3P/2 by approaching from a.

If that c,b leg instead uses a private approach from T to b, its minimum is at least p in the limit. Indeed its T departure is different from a and reachable from c on a proper a,c path of vanishing relative length. Its maximum is thus at least 2p=P. Retain the initial portion a,c and the T approach of chart I, take this private maximum to b and then **any proper** b,d passage in W maximized at its first b approach. Its price is at least 1+P/2 by the individual result above. These concatenate since the W passage is internal to W, avoiding even v. Thus again M≥1+3P/2.

We have M≤2, forcing P,Q≤2/3 and contradicting P+Q=2. This excludes near equality completely.

### Result

For all disjoint four-port intervals under the physical hypotheses there is an absolute ε>0 such that for A sufficiently large and all h,k≥0,
\[
   \max(L+h+k,\ M-h-k,\ R+h-k,\ S-h+k)\ \ge\ (1+\epsilon) A .
\]
In particular the one-sided transfer across any such interval gives
\[
 (\max U'+\min F')-(\max U+\min F)\ \ge\ (2+2\epsilon) A.
\]
Indeed normalize the input to h,−h and write the output maximum unrestricted and minimum clean as C+k,C−k. The four extension inequalities bound the displayed maximum by C. This puts a **linear** payment into the original Φ transport, irrespective of any intervening active overlaps or reused stationary port. It is stronger than the alternating gain, the conditional single-mixed classification and the two middle level consequences earlier in this note. The bounded-A equality test still concerns separate finite steps.


### Finishing small strictness, including a deficit of only two

The following excludes the last equality from the preceding bounded test. Use reflection so h=1, k≥2, and a chart a,d,b,c. All notation is now unscaled integer physical lengths. As in critical_interior.md,
\[
        u=L,\quad q=h+k\ge 3,\quad p+r=u+q=A,\quad
        M=u+2q,\quad R\le M-2,\quad S\le u+2.
\]
All three legs have their minimum lengths r,q,p and are rigid when the others are retained. The chain T of proper a,c routes is rigid of length u. A site at level j has a prefix of length j and suffix of length u−j. We will repeatedly use the following two immediate facts.

1. If all routes along one leg are rigid with the other legs protected, no component off the full traversal can have its entire neighborhood on that one leg. With three or more contacts this follows from the quantitative observation at e=0 (two extreme contacts and even a single intermediate contact would allow a positive switch gain). With two contacts it follows from the private spread. One contact is excluded by the cap. Likewise a nontrivial chord on the leg is impossible. A connected interior with two actual contacts cannot be traversed at all by this tight chart, since the traversal is simple and an independent variation is possible.
2. In a mixed component W at x, every neighbor of d used by a tight chart is on the chain of proper x,b routes. Otherwise a part off that chain would have only the chain attachment and d as contacts, contradicting the first fact about private pieces. Thus if n_d is the minimum proper x,d price there, its maximum P on x,b satisfies P≥n_d+q−2. Split such an x,b path at the neighbor of d and compare both portions using the edge to d. The reflected observation holds for a used neighbor of b.

Fix one chart a,d,b,c. The first leg must reach d by a direct edge from a site v of T. Otherwise it would enter d via a mixed component, since a private piece cannot be traversed. Retain its approach up to that component, take the x,b path of fact 2 and then the last leg from b to c. The last leg cannot use this same mixed component, since both approaches would need its one T attachment. This is a crossing to c avoiding d of price at least r+q−2+p=M−2>S, a contradiction. The approach in T to v has length r−1. Its level is exactly r−1, since a shortest prefix to v in T would give a proper a,d route by that direct edge. The site v is not c, so r≤u and
\[
                         p=u+q-r\ge q\ge3 .
\]

For every mixed W at x of level j, let P,Q denote its proper maxima on x,b and x,d. We have
\[
              P\le j+2,\qquad
          \min |x,b|\ge p-u+j\quad(x\ne a).
\]
Indeed use the T suffix to c and the two bounds on b,c paths. If x=a the second bound is unnecessary and P≤2 already. Hence in all cases the proper x,b spread is at most two provided q≥u. This last inequality follows from complementary charts as in critical_interior.md. If no chart omits bd, the other two omissions yield q≥max(p,r), again sufficient.

**Any mixed W unused by the outer legs is very small.** Every proper d,b path there has length q, by replacing the middle leg. Consider its rigid chain with d,b ends. Any component off it attaches at a single site y and sees x, giving a private x,y arm of spread at least nine. This is impossible. Indeed y is internal, since every neighbor of d,b in W lies in the chain by connectivity. Following the arm by the y,b suffix of a d,b passage varies the proper x,b price. Thus all bivalents internal to the chain see x by actual edges. Each nonbridge block would contradict the rigid-block lemma of apex_width_one.md applied with that apex. Hence it is just a path, all interior sites seeing x. Three successive interior sites give a square through x. Therefore q=3, W consists of the two interior sites, and the proper prices from x to each of b,d include both two and three. Such a component cannot be used between one of b,d and T by the middle leg, since these two choices are independent of the rest of that leg. A return to W later through its sole T contact would repeat that site. An immediate return through the same contact x, visiting x only once, would already cost at least 2+2, impossible since q=3.

**If the middle leg reaches T**, its first and last links to T are direct edges. Indeed it cannot reach a mixed component's attachment already used on an outer leg, nor use one of the two variable connections just proved. The middle cannot leave and return to T between these links, since every off-chain part has just one T attachment or uses d,b. For its d,b neighbors in T let their levels be i,j. They are internal. The proper lower bounds give r≤i+1, p≤u−j+1, hence
\[
                u-2\ge i-j\ge q-2\ge u-2 .
\]
Thus i=u−1 and r=u. Both the first leg's v and the middle's first site are neighbors of c and d, a square.

**The middle cannot run entirely in the mixed component used on the last leg.** Suppose it does, and write w for the T attachment of that component and n for the minimum proper w,b price there. Write y for the b-neighbor on the last leg. The part from w back to b has length n. To see this even if the alternate route could meet the middle, use the last-leg T tail. Its cost t plus n is at least p by the proper b,c distance, and t plus the actual price is p. In particular P≤n+2 for this component. Moreover Q≤n+q−2. Indeed the first leg to d, any proper d,w route in the component and the tail from w to c form a crossing avoiding b, of cost at most M−2.


The site y has a third incidence. It cannot end on the same leg by rigidity. Starting with this incidence gives a link to the middle leg other than b, internal off the full chart, since otherwise a component with all attachments on the last leg would contradict fact 1. Here all W exits are at w,b,d. Consider any such link of length l ending i≥1 edges along the middle from b. For a hit different from d use both the continuation back to b and the continuation to d, giving
\[
         n-1+l+i\le n+2,\qquad n-1+l+q-i\le n+q-2.
\]
Thus i≥l+1 and i+l≤3, forcing l=1, i=2. This gives a square through y and b. No middle hit except d is possible.

Every available y,d link internal off the chart costs exactly q−1. The lower bound follows by prefixing by, and the upper bound by the proper w,d route as in the second comparison. Thus no direct edge is possible. The component C off the chart reached by the extra incidence sees y,d and no other middle sites, including b by the rigidity of the single edge yb. It has at most one further contact y' on the last leg, by the e=0 observation applied with the middle protected. If it has no such contact the y,d price cannot be rigid by the private spread. Thus the contacts are precisely y,d,y'. All y,y' passages internal to C have the same length by the last-leg rigidity. In the rigid chain of y,d routes through C, every component off the chain would give a private arm to y' varying the y,y' price, as before. Hence all internal bivalents see y' by an edge. The same rigid-block argument implies the chain is a path with every interior site adjacent to y'. In particular there is a y,y' passage of length two, and thus also a length-two interval y,y' on the last leg, a square. This exhausts the extra incidence at y.

**Finally suppose the middle is entirely in an unused mixed component.** Then q=3 and the structure above applies. The only exceptional possibility to consider first is a last leg using a different mixed component at w. Its proper w,b routes are rigid, since the initial T approach and the middle component are independent of it. Write n for that price. As before Q≤n+q−2 on w,d routes by using the first leg and the T tail. Thus Q≤6 since n≤p≤u+2≤5. In the rigid w,b chain a component off the chain would give a private connection to d with a transit of at least fourteen by spare.md, impossible. Therefore the chain is a path whose internal sites all see d by the rigid-block argument. The site adjacent to b now gives q≤2. Thus the last leg uses a direct contact w,b.

The level i of v is r−1≤u−1 and the level j of w is at least one and at most u−p+1 by the proper minimum. Hence i−j≥q−2 and i−j≤u−2, giving u=q=p=r=3 and i=2, j=1. Let x be the attachment of the middle component. It has a proper x,b route of length two and one of length three. It must be interior to T, since a or c would give a corresponding proper cross price of at most two to d or b. At level one it equals w or can be reached by ax avoiding the last approach from c. At level two use a length-two prefix to x. If x lies on the last approach then it is adjacent to w. Otherwise that prefix misses the last approach unless it uses w (the first internal site is at level one). Any approach to x from a missing the last approach gives the crossing avoiding d in fact 2, using the x,b route through the mixed component and the fixed last leg. Its length is at least r+q−2+p=M−2>S. If x=w the edge wb and the length-three option give a square. If x is adjacent to w the length-two option gives a square with xw and wb. This finishes the contradiction.

Consequently the disjoint one-sided Φ transfer has gain at least **one** in its original integer formulation at every finite size, and by the asymptotic result has gain at least cA at every size for a single absolute c>0. This is for the disjoint physical interval with the standard cap and whole-interface hypotheses. It does not yet pay each possible intervening private bare step.


### Payment through private gaps

In the notation of core_budget.md, the strict disjoint estimate gives **O'≥I+c'A** with a single c'>0 for every disjoint interval. In fact if θ=0 the original O'≥H₀+2 suffices for O'≥I+1. If θ≥1, then I=Φ and use Φ'≥Φ+1 and Ψ'≥Φ+2. For large A simply use O'≥Φ'−1 and I≤Φ+1. This supplies a linear payment even after applying the I,O bookkeeping across adjoining private runs. It requires the integer data of the physical Φ comparison for the small sizes. Changing the coefficient of Z does not affect the max-versus-minimum gaps, and on a step increasing Z by at most A one may subtract an additional γA when using 2+γ instead of 2.

### Exact zero active steps, and a correction at every active scale

Use g_i=dist(s,i) in the entire physical graph and Z=g_1+g_2, instead of prefix minima. Every upper bound on the increase of Z persists by the triangle inequality. At a final join use analogous distances to t, so the sum of the four distances is at least 2d as required. Use Θ=max U−max F, γ=min U−min F, S=max U+min F, as in the auxiliary potential of pole_transport.md. Below we prove that its inequality (A) actually holds at **all** positive D when taken with the ordinary integer comparison O'−I.

Take an active step a,w→z,w in the physical setting of overlap_run.md, below N. Use proper maxima B,P,Q on az,aw,zw, the az proper minimum D and unrestricted M,N₁ on aw,zw. Write E=S'−S−2D and b₀=D−(g_z−g_a). Put X=g_a−g_w, Y=g_z−g_w.

The inequalities B+P≥2D and B+Q≥2D of three_port_sums.md are **strict** here. For example, in case B+P=2D use any mixed component W off the three ports meeting all of them. All three prices B,P,D are then attained in W. In the proof of that inequality let S₀ be the proper aw chain in W, and consider any z approach to v in its interior, of minimum q and maximum T. For an aw route through v with prefix price k we have D≤k+q, B≥k+T and P≥k+1. A nonbare approach has T≥2q+1 by the private comparison, impossible. Thus every approach is bare, B=P=D, and the remaining suffix is an edge vw. Every z neighbor in any mixed component therefore sees w. There can be at most one by square exclusion. The moving block has two internally disjoint az paths, so at least one runs outside all mixed components. A nonbare two-contact route then has positive spread, while a direct az edge would give D=1, impossible since mixed az routes cost ≥2. This proves strictness and its reflection.

Suppose P+Q=2D. In every mixed component apply the proof of that inequality in three_port_sums.md to every z approach. If y belongs to J in that proof, the inequalities D≤h+q, P≥h+1 and Q≥T+h force T=2q−1 and the original chosen suffix at v to have length one. The case where R* sees z gives a strict gain. In the remaining case the three estimates using r,t,q again force T=2q−1 and the u,w continuation via v after the longest initial piece to have length t+1, hence vw is an edge. In all cases every approach is therefore bare by the private comparison, again leaving at most one z neighbor in the mixed components. Since P,Q≥2 we have D≥2. The second internally disjoint az path outside the mixed components must now use a nonbare two-contact region, giving B≥2D+1. Such a longest private leg followed by a mixed zw path gives M≥2D+3.

If E=0 the inequalities of active_overlap.md force, with j=min(B,P) and l=min(B,Q),
\[
   j+l=2D,\quad F_a=\min F,\quad
   \min F'=F_a+j,\quad \max U'=\max U+l .
\]
In case P+Q=2D the preceding bound B≥2D+1 forces U_w=max U by the z extension from a. Also F'_w=F_a+P since F'_z≥F_a+B. Thus max U=U_w≤F_a+P by the clean extension at w. Now F_a+M≤max U'=max U+Q, contrary to M≥2D+3. Together with the strict inequalities already proved this leaves **only**
\[
  B=D,\quad P,Q>D,\quad U_a=\max U>U_w,\quad
  F'_z=F_a+D<F'_w,\quad U'_z=U_a+D .
\]
The strict ordering of U uses the extension U_w+Q.

In this rigid case the moving block minus a,z has at least two components. Indeed two internally disjoint az paths cannot have a connector between their interiors there, since switching separately at that connector in opposite directions gives two routes with total length greater than 2D. The extra parts off the block after deleting w attach at one internal site only. Hence any proper zw route can be preceded by an az path through a different component and similarly for aw. With the upper bounds M≤D+Q, N₁≤D+P this gives equalities. At least one private nonbare w link from an internal site of that block exists. Otherwise every internal bivalent of it sees w by an edge, impossible by the rigid-block lemma in apex_width_one.md. The link has maximum ≥14 by spare.md and both approaches to its contact inside the block on a single az path are nonempty. Thus
\[
                P,Q\ge15,\qquad \Theta\ge P
\]
where the latter uses F_w=max F and F_w+N₁≤max U+D.

We have further exact bounds
\[
                     P\ge D+|Y|-2,\quad Q\ge D+|X|-2 .
\]
Take an az path of length D and its penultimate vertex v (D≥2 since the moving block is rigid and 2-connected). A third incidence there cannot be a chord. If an edge to w, it suffices. Otherwise the corresponding off-path component also sees w. Indeed if not, three or more path sites as contacts are impossible by the quantitative observation at e=0, two by the private spread and one by the outside connectivity test. Thus we can append a v,w link avoiding all other path sites, at cost at least |Y|−1, after D−1 edges. This proves the first inequality and reflection proves the other.

Here are the details for the auxiliary potential of pole_transport.md. Use
\[
 H(T,X)=-T+\tfrac65\operatorname{clip}(X,-3T/4,3T/4),\quad
 J=\min_{i\ne j}H(U_i-F_i,g_i-g_j),\quad V=J+\tfrac{11}{10}\gamma .
\]
Assume now E=b₀=0, so Y=X+D. Normalize F_a=0, write t=U_a and s=U_w=γ. We have t≥P,Q by the clean extensions through N₁,M, and t≥s+Q−D. In the whole step site_deficit.md gives M≥2|X|−2, N₁≥2|Y|−2, since the moving ends have degree at least two, and w at least one. Thus for W₀=max(|X|,|Y|),
\[
      t\ge \max(D+W₀-2,2W₀-D-2)\ge3W₀/2-2 .
\]
Since t≥15 and the data are integral, W₀≤3t/4 (for t=15 use W₀≤11). Hence the moving clips at discrepancy t are inactive. By the exact formula at w and the rigid equalities above,
\[
      U'_w=\max(s,D+Q),\qquad F'_w=\max(s,P).
\]
If the moving candidate attains J', we have V'−V≥D/10 directly since γ'≥s−D. This includes s>D+Q, when T'_w=0 and the stationary candidate is zero. In the remaining case s≤D+Q and the stationary candidate attains J', so T'_w=D+Q−max(s,P) and γ'=Q. Using H(T,−Y)≥−1.9T and J≤H(t,X), we obtain
\[
\begin{aligned}
 V'-V &\ge t-1.9(D+Q-\max(s,P))-1.2X+1.1(Q-s)\\
 &\ge 1.8P+.2Q-1.7D-1.2Y\\
 &\ge .6P+.2Q-.5D-2.4 .
\end{aligned}
\]
The second bound uses t≥s+Q−D and 1.9max(s,P)−.1s≥1.8P. The last uses Y≤P−D+2. The result is ≥D/10, by P,Q≥max(15,D+1).

For the original comparison G=O'−I with coefficient 2, the strict active bound gives G≥0, with G=0 possible only when Θ≥3 and Φ'=Φ. Indeed O'≥H₀+3, Ψ'≥Φ+2, and I=max(Φ,H₀+1). Then E=b₀=0. Also G≥E+2b₀−2. Thus (A) together with the bounded-scale crude estimate in pole_transport.md implies **at every scale**
\[
                          V'-V\ge cD-C G
\]
for some absolute c>0, C. The bounded-scale case uses integrality of positive G. For unbounded D absorb the additive constant into cD. This last deduction is conditional on the large-scale proof there.
