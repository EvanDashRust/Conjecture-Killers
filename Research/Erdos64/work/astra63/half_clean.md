# Half-deletions suffice on every clean single

Use [the owner accounts](charged_owners.md) for the actual minimum by order then size among unrestricted counterexamples, with \(\beta=5/2\). A single group here consists of one clean cubic component, hence a path or cycle. Its owner v has at most two neighbors off the component. Free highs always remain terminals. Single owners independently remain or are deleted from the terminal set, with probabilities of deletion at most \(1/2\). Double owners supply no contacts outside their own groups. Use **actual** exterior availability, without capping the probability at interior X sites.

**Claim.** One may choose the deletion probability of this owner to be zero or \(1/2\), with a choice of the four-edge tests and a separate eight-edge test satisfying
\[
 6\mathbb E[W-K+2\mathbf1_{\{v\ \mathrm{deleted}\}}]
       \ \ge\ 2r-1-2g-3\rho_i+\tfrac52(d-X).
                                                               \tag{1}
\]
Here \(s=3K+r\) is the order of the component, d counts dual sites, X counts unmarked sites, W is the realized four-edge weight, and g is an achievable eight-edge weight on free terminals with promotion allowed at cost two. The choices of probabilities depend only on the local word. Equation (1) uses no \(E_x,U,B\) slack or hypothesized premium for outside contacts.

The proof is written with a finite exhaustive check. It uses [real centers](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/review/RealStars.md), [binary endpoint configurations](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/parity/Configurations.md) and the conditional internal owner rule of [charged owners](charged_owners.md#projection-rule-with-a-conditional-internal-vertex). An exterior contact is always used at most once in a given local state. The only additional four-edge state using a retained owner internally is the last five-site triangle below. In particular all occurrences of X in a retained owner's real star are leaves.

## A cycle

On a clean cycle there are no \(L_2\) sites, \(d=0\) and \(\rho_i=1\). Retain v and rotate the ordinary tiling of K triples uniformly. Each X is an outer site with probability \(2K/s\le 2/3\) and loses its contact with probability at most \(1/2\). The expected weight is at least \(K-X/3\), so some fixed rotation gives this bound. This pays (1), since \(2r-1-3\le0\). This uses the actual half-deletion rule throughout.

## Conditional losses on a path

A clean path has at least two sites, exactly its two ends in \(L_2\), and \(\rho_i=0\). Use A,V,D,X for free only, owner only, dual, and neither, ignoring suppliers from other groups. The owner contacts are V or D, at least two of them. No two of these positions differ by a number in \(2,6,14,30,\ldots\), since the segment closed through v is a simple cycle.

Measure expected four-edge weights in twelfths. At a site used at the end of an ordinary triple take the following upper bounds for the loss from 12. The columns condition on v's availability.

| Site | Retained | Deleted |
|---|---:|---:|
| A or D | 0 | 0 |
| V interior | 0 | 12 |
| V endpoint | 0 | 6 |
| X interior | 6 | 6 |
| X endpoint | 3 | 3 |

A V endpoint keeps a foreign supplier on deletion with probability at least \(1/2\). An X endpoint needs two distinct suppliers to be deleted before it fails. An A or D can always use its free contact. The two outer sites of a triple have disjoint high neighborhoods, since a shared high would give a square. Thus, conditionally, they depend on disjoint sets of independent supplier choices. For losses \(a,b\) the triple earns at least
\[
                       \left\lfloor(12-a)(12-b)/12\right\rfloor
\]
twelfths. No independence across different triples is required. Use disjoint triples in an ordinary prefix recurrence with skipping allowed. Denote the resulting lower weights by \(R,D'\) for retention and deletion respectively.

On deletion, if both endpoints contact v, also try the link between their other contacts through v, disjoint from an ordinary packing on the interior. These other contacts are distinct by square avoidance through v. Thus this link earns at least \(3,6,12\) twelfths according as d is \(0,1,2\).

Put
\[
                 E=5X-4s+4g+2-5d .
\]
Because \(12K+4r=4s\), it suffices to certify either
\[
                  R+E\ge0,\qquad R+D'+24+2E\ge0.             \tag{2}
\]
These correspond to deletion probabilities zero and \(1/2\) respectively. In particular (2) accounts for the deletion bonus just once.

## Reaching a finite check

On a path interval of length t in **sites**, with z occurrences of X, the retained triple weight W in twelfths is at least \(12\lfloor t/3\rfloor-6z\). Use also the three ordinary tilings starting at positions one, two and three, taking successive triples to the end. Together they use at least \(t-2\) triples, and each X is exposed at most twice. Averaging gives \(W\ge4t-8-4z\). Both bounds hold also at \(t=0,1\). Consequently
\[
       W+5z-4t\ \ge\ \max\{-z-4(t\bmod3),\, z-8\}
                \ \ge\ -4-2(t\bmod3).                         \tag{3}
\]
In particular a path failing retention satisfies
\[
                     X+4g<6+5d\le16.                           \tag{4}
\]

For an eight-edge bound g, use the larger of the following options.

* Pack disjoint seven-site intervals with both ends marked, meaning other than X. With M intervals the promotion option gives \(g\ge M-2\). Equal high contacts at their ends would give physical octagons.
* Pack disjoint direct seven-site intervals with free contacts at their ends and up to three further disjoint triples called legs, each between an owner and a free mark. Use the direct count plus one or two for two or three legs respectively, by the pair or three-terminal label through v. These four simultaneous prefix values (one per leg count) are computed by a last-interval recurrence. Intervals and legs may use unmarked sites internally.

In the first option M can be taken maximum. Take the eligible interval with earliest right end, delete that right end and continue with the suffix. This gives disjoint selected intervals and hits every eligible interval. Each remaining interval, with z sites X, has length at most \(2z+6\). Indeed its marked set and its translate by six are disjoint in a range six sites longer. Thus
\[
                s\le 2X+7M+6\le2X+7g+20\le50
\]
by (4). This bound applies to all words failing the first test, with no prior order cutoff on the component.

## The finite verification

Run `node check_half_clean.js` with Node.js 20 or newer. The [script](check_half_clean.js) and [receipt](check_half_clean.txt) are self-contained.

For each pair of endpoint letters, up to reversal, branch over the interior letters A,V,X. At each extension try ending the path as well as continuing it. Reject the forbidden owner gaps, and impose the two-contact minimum at the end. The eight-edge lower bound G attained so far cannot decrease. Apply (4) on prefixes using G and the current X count. Here and below a lower bound for g can be used even if a later choice of terminal set for the eight-edge projection is different.

The other pruning uses the last three possible prefix lengths j up to the present position. For any specified final residue of s, use the current retained bound \(R_j\), the prefix count \(X_j\), and (3) on the suffix. Retention pays the entire word in that residue whenever
\[
       R_j+5X_j-4j+4G+2-5d\ \ge\ 4+2((s-j)\bmod3).
\]
Prune if each residue has such a witness, which may be a different prefix for each residue. At the finished words use (2). This leaves 15,759 words up to reflection.

### Interval stars

On retention, allow real stars in addition to ordinary triples, on disjoint intervals. Within an interval a leaf position must have a contact to v at distance two inside that interval. The position itself cannot contact v by square avoidance. Its other high is either free or supplied externally. If there are choices, any available one may be used. For two leaf positions \(i<j\), a length-eight turn is supplied by two owner contacts a,b in that interval with
\[
                   \max(i,a)<\min(j,b),\qquad
                   |i-a|+|j-b|=4.
\]
Concatenate the two indicated intervals through v and include one exterior high lead at each end. Thus a pair at separation at least five works automatically using its two individual distance-two witnesses. The script stores all admissible support ranges for nearer pairs. Coincident leaf labels would already close an octagon. Every clique gives a real star with expected weight bounded below by the sum of its leaf availabilities, with losses from the retention column. A missing availability merely removes that spoke. On a particular projected cycle two edges from the same star must be consecutive and are replaced by the supplied turn as one path. The center v is the dropped join. No other region can use v internally, and multiple intervals of the same group share only the terminal v. This meets the real-center hypotheses.

The script tries each final interval with its compatible subsets and the best earlier prefix. The branch bound uses the sum of all remaining leaf weights, and it can stop on any prefix already reaching the required total weight, ignoring all later sites. Rechecking (2) leaves 68 words of length at most 34.

### Further eight-edge certificates

For each such word enumerate all simple paths of six edges inside the site path with the owner and its actual incidences restored, ending at two different sites with free contacts. Append the free contact edges. Use one fixed free contact per such site. The resulting paths each have two distinct terminal ends by octagon exclusion. Enumerate all families disjoint on their seven interior sites, recording one endpoint bit per selected site. Positions with equal free high names retain separate bits. Each support witnesses one possible simultaneous realization. Between different groups only terminal highs can coincide.

If g must rise by b to satisfy (2), use the desired order \(j=g+b\). The larger expression after doubling the first bound of (2) increases by eight per unit of g. For each nonempty attained support use its row evaluating every squarefree binary monomial of degree below j on that support. Elimination tests whether the row of the empty support belongs to the span. If so a sublist and the empty support cancel all such monomials, exactly the order-j configuration requirement. Columns never present on nonempty supports and zero at the empty support can be omitted. The script uses arbitrary-precision bit masks for both supports and rows. A successful test supplies a lower bound only. There are 18, 23, 23 and 3 further certificates of requested orders one through four respectively.

### The last word

The only orbit left at this point is DAAVD. Its positions 1, 3 and 5 have free contacts. The two consecutive triples and the passage through the owner between positions 1 and 5 give a three-terminal four-edge label. Each pair has distinct free labels by the square test. Use the empty state and the three individual choices. The order is two. When the owner is retained, this state has **no endpoint at the owner**, so the conditional internal owner rule applies. When deleted it is an ordinary private label. Hence \(R=D'=24\) is available and \(E=-28\) suffices in (2) by taking deletion probability \(1/2\). This proves (1).

For clarity, DAAVVAAD needs no premium in this proof. Its two outer triples are both free-to-free, so \(R,D'\ge24\), \(g\ge1\), and \(E\ge-36\). Half-deletion pays exactly at these prices. Likewise AAVVA has \(R\ge12,\ D'\ge0,\ E\ge-18\), also sufficient. These are valid even if both exterior contacts of the owner are in \(L_1\).

The proof handles all clean singles under the half-deletion rule. It places no bound on the costs of mixed components or doubles.
