# Pass 846 — eliminate repeated tips on ordered powered strips

**Status: rigorous further conditional extraction, removing a matching hypothesis in the monotone/ordered case.** Pass 845 sorted ownership between multiple bins for an existing matching. Here repeated real tips (potentially unbounded multiplicities) are permitted outright. If the incidence relation is weakly monotone within each occupied bin pair and ownership groups weakly ordered inside bins, a cheap near-saturated list necessarily contains a near-saturated genuine matching. Mabel's effective two-rail theorem and Pass 845 then rule it out. Deriving these order conditions in the general multiply incident case is still open. In particular we do not assume an arbitrary hub receives only one ear.

## 1. Powered endpoint count with shared tips

Take two disjoint actual rail intervals in Q of n1,n2 sites, oriented toward their intervening middle. Normalize their coordinates x,y separately to start at zero. Consider distinct physical ears connecting the rails. Their open supports are pairwise disjoint and avoid both rails and the rest of Q; no ear is a Q edge. Ears are edge-disjoint (in particular two identical direct chords cannot be counted twice). They may share either or both actual tips.

Assume the relation is weakly monotone: one may list records in order with both x and y nondecreasing. For a record write z=x+y and p for its powered price, including 1,2. For two records in this order we have a simple physical cycle of price
$$
 p_i+p_j+z_j-z_i.
$$
Indeed follow their two ears and the rail intervals between their two first and two second tips, allowing either connecting rail interval to have length zero. If both tips are the same, use the two distinct ears alone. Every positive length counted here is on the actual physical cycle, and it has at least three edges by simplicity.

For an integer M≥1 retain records of price ≤M, and let D be the least power of two strictly above 2M (thus D≤4M). The endpoint lists
$$
 L_i=z_i-p_i,\qquad R_i=z_i+p_i-D
$$
are individually injective and have disjoint ranges as sets of values. Equality of two L's gives a cycle of twice the later price; equality of two R's gives twice the earlier price. If z is equal at both records such an equality means equal prices, with the duplicated direct chord case excluded; otherwise the same real cycle argument applies. Equality L_i=R_j requires z_j−z_i=D−p_i−p_j>0, again a power cycle. All list entries lie between 1−D and n1+n2−3. Therefore
$$
 \boxed{2m_{\le M}\le n_1+n_2+4M.}
$$
This counts **records**, not just distinct source sites, with no multiplicity cap and no degree assumption. It is a genuinely stronger use of the endpoint count than a separate count of source site coverage: the same arithmetic prevents many incidences to the same tip from being consistent with cheap and almost complete two-rail coverage. The weakly monotone assumption cannot simply be omitted, since a strict inversion would insert a negative sign into the proposed coordinate difference.

## 2. Across multiple bins with weakly ordered ownership

Use the actual longest route, gap (W,H), disjoint bins of at most floor(H/5) sites, and occupied pair count J of [Pass 845](Pass-845.md). All records are powered ears between different bins, with private open supports and distinct physical edges as in §1; tips may have any multiplicity. Write n for the total bin sites, m for the record count, h for the number of bin sites incident to no record. Suppose:

1. Within every occupied bin pair the relation is weakly monotone with the two bins oriented toward their intervening middle.
2. In each bin, the groups of incident records according to the opposite bin have weakly ordered coordinates: two different groups' minimal closed physical coordinate intervals have disjoint interiors and meet at most at a common endpoint. This holds, for example, if the entire list of incident records ordered by coordinates has the label ordering of Pass 845 §3, with ties sorted accordingly.

The second premise may be replaced by the exact weaker requirement that the sum of the lengths in sites of the minimal physical group hulls is at most n+2J. This bound follows from the weak ordering: total interval length is at most covered sites plus one repeated endpoint per neighboring group, even when several singleton groups meet at one site. There are 2J groups.

Apply §1 to each pair's genuine minimal rail intervals. Summing yields, without assuming shared tips in different groups are disjoint,
$$
 \boxed{2m_{\le M}\le n+(4M+2)J.}
$$

## 3. Greedy multiplicity repair and absolute finite thresholds

Let A≥1, take C=C'_(2A) and S0 the full cutoff threshold of [Pass 845 §1](Pass-845.md) at target mean 2A. Take
$$
 M=\lceil1000A(C+1)\rceil,\quad
 K=1000(C+1)(M+1),\quad
 \Lambda=1+h+(J+1)(1+W).
$$
Then
$$
 \boxed{m\ge K\Lambda,\quad S\ge\max(M,S_0)
 \quad\Longrightarrow\quad\sum_i\min(p_i,S)>Am.}
$$
In particular by the previous logarithmic estimates all thresholds are at most exponential in A, implying truncated mean \(\gtrsim\log(2+\min(S,m/\Lambda))\) with an absolute positive constant. For a single pair J=1 the only new substantive hypothesis is weak monotonicity; arbitrary repeated tips on either rail are permitted.

Proof: Suppose to the contrary that the total is at most Am. At most Am/M records have prices above M, so §2 gives \(2m\le n+(4M+2)J+2Am/M\). The **excess incidence**
$$
 e=2m-(n-h)=\sum_{v:\deg_{\rm ear}(v)>0}(\deg_{\rm ear}(v)-1)
$$
is thus at most \(h+(4M+2)J+2Am/M\), in particular at most \((4M+3)\Lambda+2Am/M\). The degrees in this equation refer only to the abstract incidence multigraph of the actual ears on physical tips, not the full host degrees.

Delete a record incident to any tip used at least twice, until no such tip remains. Each deletion reduces this integer excess by at least one (by exactly one if the other tip loses its only incidence, and by two otherwise). The remaining **true physical matching** has \(m'\ge m-e\) and its hole count \(h'\le h+e\): the number of deleted records is at most e, and h'=n−2m'=h−e+2(m−m'). The occupied bin pairs J'≤J. This step neither changes physical positions nor duplicates any support. It does not need to preserve the monotone relation among every deleted record.

Write \(\Lambda'=1+h'+(J'+1)(1+W)\le\Lambda+e\). By the declared constants, \(e<m/2\) and \(C\Lambda'\le C(4M+4)\Lambda+2CA m/M\le(0.004+0.002)m<m-e\). (The inequality for e itself follows from the same constants and C≥1.) Thus m'>m/2 and the matching meets the hypotheses of Pass 845 at target 2A. Its truncated sum exceeds 2Am'>Am, initially impossible. This completes the reduction.

For S≥1 but the minimum in the logarithm bounded, use the trivial lower bound of one. Under its stronger shadow input H large relative to total tested rail length and W=o(m), this result excludes an almost saturated ordered list with uniformly bounded truncated prices even if no multiplicity restriction was provided in advance.

## 4. Physical limits

The argument is an actual obstacle to hiding radial volume in a many-to-one monotone spoke pattern: if the tested ears have a tip deep enough in a completed thin ball, their initial truncated prefixes cost distinct physical vertices (apart from the one start per record). A count of order R, negligible h and interaction/headroom bill, and the ordering hypotheses therefore contradict the thin ball by the same argument as Pass 845 §5. If a rail set is only partially covered, or if many records alternate in a manner that prevents monotonicity, the count is not a global solution. In particular the Mabel four-ear exclusion is proved for a matching, and applying it directly to distinct records with a shared physical tip would be invalid. Shared-tip configurations with strict reversals are the next target. The absolute series-class/vertex ceiling has not been proved.

[Controls](check_pass846.js) and [receipt](check_pass846.txt) enumerate bounded monotone records (including same-tip pairs), verify the endpoint injection and shifted disjointness, enumerate multigraph deletion and check the constants. These are finite arithmetic and incidence controls, not a graph census or a proof that arbitrary records satisfy the order conditions.
