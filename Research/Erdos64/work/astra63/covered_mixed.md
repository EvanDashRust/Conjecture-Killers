# Triangle and pentagon coverage with independent isolated triangles

29 December 2026 UTC. Finite argument with a [local arithmetic certificate](check_covered_mixed.py). No minimum or order bound is assumed.

**Theorem.** Suppose a nonempty finite simple cubic graph is covered by triangles and pentagons. Suppose no triangle meets a pentagon and no edge joins two disjoint triangles. Then it has a simple cycle of length a power of two at least four. The pentagons can overlap.

More precisely, use disjoint sites P (pentagons), T (triangles), and X (three internally disjoint paths of lengths 2,3,3 between the same two vertices). Each bivalent in a site has a socket. Suppose one seam is present at each socket, going to another site's socket. Assume triangles are independent and no T sends two seams to the same P. Then their union has a dyadic. This form requires no global hypothesis about other short cycles or unused edges in a larger graph.

To deduce the first version, suppose the graph is dyadic-free. The triangles are then disjoint by the degree bound and square exclusion. On the rest use [the pentagon partition](pentagon_coverage.md#choosing-the-pieces), valid in the triangle-free subcubic remainder. Every vertex of the remainder is covered by a pentagon there. Its overlap components have exactly types P and X. Alternatively use the [seven-type classification](six_clusters.md#pieces-and-their-turns) and the no-intersection hypothesis. A double seam from a T to a P would either close a square or give a pentagon using two seams, one triangle edge and two pentagon edges. The latter violates the hypothesis. The other internal seam exclusions hold by simplicity, square exclusion or triangle coverage.

## Prices, groupings and notation

Work in the second version, assuming there is no dyadic. Count one outgoing seam per visited site. The following are the complete prices. A simple circuit of **distinct sites** permits all the independent sums. Each seam uses its physical endpoints, and one passage per site keeps every vertex distinct. Two parallel seams give a two-site circuit. No pair of visits to the same site is implicit.

| Site | Letter | Description | Prices |
|---|---|---|---|
| T | T | Any | 2,3 |
| P | p | Adjacent | 2,5 |
| P | t | Diagonal | 3,4 |
| X | a | 34,56 | 2,5,6 |
| X | b | 13,14,15,16 | 3,4,6,7 |
| X | c | 35,46 | 3,5,6 |
| X | d | 36,45 | 4,5,7 |

Here X has rim \(01234\) and additional path \(2,5,6,0\). An edge name such as 34 means the unordered pair 3 and 4. Lower-case t denotes a bad P turn. The ordinary turns are T,p,a,b. We group some sites so that the surviving ordinary sites have good separation at the end of a path.

First group all quotient triangles TPP according to [Vivian 435's addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/8c0f3c76/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-435-Addendum.md). The proof there is entirely on the T and P sites, with the remainder unused. The P turns must both be adjacent. Two such triangles cannot share a T, since their outer square would have a diagonal pivot. If they share only a P, match their four sockets there by the crossing pair of lengths one and two. The other two excursions have prices 5 and 8 available, giving sixteen. Hence only disjoint triples or doubles sharing the P-P edge occur. Write L for a triple and B for a double. Use the following physical numbering.

* L has a triangle on 0 through 2, pentagons on 3 through 7 and 8 through 12, in the indicated orders, and seams \(03,18,49\).
* B has pentagons on 0 through 4 and 5 through 9 and triangles on 10 through 12 and 13 through 15. Its seams are \((0,5),(1,10),(6,11),(4,13),(9,14)\).

No extra seam internal to either group is possible. T-T edges are absent and two seams between the same two original sites here are impossible. There are no parallel seams from either group to X, by the physical table check below.

On the remaining X and P use the [double-incidence grouping](periodic_overlap.md#from-the-physical-graph-to-a-simple-quotient) on that subgraph only. The only possible parallel pairs use d at one end and a or p at the other. Two such doubles cannot meet by the disjoint matching tests there. Write Y and Z for the first fusions and W for the subsequent Y,P fusion if needed. Their actual constructions add the following seams, translating local site numbers by the indicated offsets.

| Name | Sites | Seams |
|---|---|---|
| Y | X, P+10 | (3,10), (6,11) |
| Z | X, X+10 | (3,13), (6,14) |
| W | Y, P+20 | (1,20), (13,22) |

Call Y,Z,W,L,B groups. All remaining seams give a loopless multigraph Q. Its T,P,X sites are the original ungrouped ones. In particular there is no remaining TPP triangle. The following checks work even for all pairs of sites in Q, so we need no assertion that arbitrary groupings preserve simplicity.

## Physical table tests

A socket is thick if it belongs to an original T, including in L or B. For a turn write \(c_0=1-z\), where z counts its two thick sockets. On a circuit
\[
                    w=\sum c_0
\]
counts **seams with two nonthick ends**, since each thick socket costs one and no seam uses two. A through menu includes the outgoing seam. Use its slack S, maximum minus twice minimum. Thus the bonuses \(S-c_0\) on T,p,t,a,b,c,d are respectively \(0,0,-3,1,0,-1,-2\). Use all actual simple passages at a group, together with the one outgoing seam. Call a group turn high if \(c_0\ge0,\ S-c_0\ge3\), excluding turns between two of \(21,23,24\) in W.

Here and below the control is run with assertions enabled. Its graph step constructs the pieces and enumerates each simple passage by growing an unused-neighbor path up to the exit. The resulting group data have 41 distinct price and thick-count combinations. Every group turn has bonus at least minus two, every successive gap is at most six, and each arrival has at least two high exits. The special price row
\[
                         y=\{2,5,9,10,12\}
\]
as a high turn occurs only at \(12,13\) and \(13,14\) in Y.

The two-site table with a group has these only possible misses:

* T against \(12,14\) in Y or \(5,7\), \(10,12\) in L. This would give a T-P double on one original pentagon.
* T against \(5,10\) in L. This would have given the double TPP grouping at the first step.
* t against \(1,13\) in Y or \(6,11\) in L. The former belongs to the W grouping. We need no structural exclusion for the latter. It cannot be a good-exit digon at P.

Thus among T,P,X sites there are no parallel pairs, and the only possible remaining double is between P and L with the indicated t turn at P. A good pair of exits from one P can have a common destination in principle. We test their suffixes individually first.

### A finite sum check with no cutoff on length

Let ordinary letters plus all high group rows be the allowed list. For the next three rules every position except the specified ones has to be on that list.

1. If the word contains a group and has at most one arbitrary pivot, it hits except for the two-site cases or \(y,t,p,p,p\).
2. With one specified t, a high group row and one arbitrary T,P,X pivot, require \(w\ge1\). Again the only possible miss is \(y,t,p,p,p\).
3. With one specified t, at least six p positions and an arbitrary group pivot, require \(w\ge7\). There is no miss.

To check rule 1, prescribe a group pivot, or a T,P,X pivot and any high group. For rules 2 and 3 use the indicated seed rows. In each case call the required lower bound on w the threshold. From the sum of \(c_0\) of the seed subtract the threshold, obtaining b. If negative, include \(-b\) of the remaining letters of \(c_0=1\) in the seed, enumerating their types. Otherwise include up to b remaining T's. All remaining letters can now be partitioned into packets consisting of a single allowed non-T, or a T and an allowed letter of \(c_0=1\). Indeed the only remaining negative letter was T. Every packet has nonnegative slack and gaps at most six.

Compute the exact sum of a seed, appending packets in all nondecreasing orders. At each visited word either the exact power check suffices for that word or it is recorded as a miss. In either case continue to extensions unless there is a full interval of width at least five and slack at least minus two. The presence of this interval certifies the whole subtree, since the translates by the next packet overlap or abut and no slack is lost. All actual circuit prices start at least at four. This test stops all branches, with maximal packet depths at most 7, 5 and 3 respectively. Reaching a depth limit without the interval would fail the checker. No bound on the length or order of the graph was used.

The same check with T and one X turn (taking a nonordinary X if present), no groups and otherwise T,p,a,b shows that with no t and at most one nonordinary X the only possible misses containing both T and X are exactly \(T,a,p\) and \(T,a,a\).

## Path rule

Choose as starting site any site other than X when possible. If Q consists entirely of X, the assembled graph is triangle-free since each socket is incident with only one seam and no X contains a triangle. Then the [pentagon coverage proof](pentagon_coverage.md#verification-and-full-scope) applies. Take a longest oriented simple path \(x_0,\ldots,x_m=v\) starting at the chosen site, minimizing the number of t turns among ties. Require ordinary internal turns at T,X and high internal turns at groups. At P allow p and the following two types of t. Indices increase in the direction of the path.

* **Long permission at s.** The previous seven edges lie on a run from \(x_{s-7}\), which is P or X, with the six strictly intervening sites all P and good.
* **Short permission at s.** For \(i=s-3\) or \(s-4\), \(x_i\) is X, all sites strictly between i and s are P with good turns, and two seams go from \(x_s\) to \(x_i\) and \(x_{i+1}\). They use the two exits adjacent to the incoming socket at \(x_s\). At \(x_{i+1}\) the seam to \(x_s\) makes a diagonal turn with the edge to \(x_i\).

The X in a short permission is not the start by our choice. The two kinds of t will be charged differently, but both are counted in the tie-break. A path of positive length exists, since there are no loops and all individual sites have free sockets with seams.

An exit is tested at v when it makes an ordinary or high turn there. It must lead to an old site. The closing edge to such a pivot i gives a suffix circuit, with arbitrary **forward** turn there (closing seam and next path edge). The **backward** turn uses the preceding path edge instead. Two exits at distinct pivots \(i<j\) give the middle circuit \(x_i,\ldots,x_j,v,x_i\), using the forward turn at i and backward turn at j.

### The price of a complete short section

When \(x_i,\ldots,x_s\) of a short permission lies strictly inside a suffix, keep the entrance at \(x_i\) and departure at \(x_s\). The same comparison works when \(x_s=v\) and the departure is a bad exit to an index strictly before i. The forward X turn on the circuit closed from \(x_i\) up to \(x_s\) and back by their seam is c for \(s-i=3\), b for \(s-i=4\), by the single-X tests. Indeed its other turns there are all p. Three passages of the whole section are available:

* the old section with the original a or b at X, the intervening p turns and t at its end,
* just X and the last site, using their seam and the corresponding backward turn at X,
* X, its successor and the last site, with the original X turn and t at the successor.

The two bypasses give p and t respectively at the last site in some order. The local checker tests the 48 possibilities for the three X sockets, section length and that order. The union of the actual prices contains \([l,2l+5]\) for some \(l\ge4\). In particular the section can be treated on this circuit as one visit with two nonthick sockets, bonus at least four, and a full interval of width at least five. Pricing each passage uses only one entry and exit at each visited site. Short sections are disjoint since another t cannot occur in the open run and a short section starts at X. There is no use of a bypass along with a second visit inside the bypassed interval.

### Charging old diagonals

In any suffix closeable by an ordinary or high exit, compress the complete short sections strictly inside it as just described. Let r count the remaining old t turns strictly inside. For \(r\ge1\),
\[
                      w\ge1+7(r-1).                       \tag{4}
\]
The first such t has a nonthick incoming seam within the suffix. Here an incoming P edge has another P or X at its other end. After the first remaining t, each later one must have long permission, as a later short section would have its X strictly inside the suffix. The seven preceding edges run between the counted bad turns and cannot be removed by short compressions, since the six intervening sites must be ordinary good P. These charges are distinct.

A suffix with even one complete short section now has a full interval by absorption. Its slack is at least \(w+4-3r-3\), allowing any pivot. This is at least minus two by (4), also for \(r=0\). Thus none occurs. If \(r\ge2\), two t's give width two and a p on the intervening run brings this to five. All remaining sets can be added fully. Then \(w-3r-3\ge-2\) again. Hence **at most one old t** is strictly inside.

The three finite rules above exclude all suffixes containing a group, except for \(y,t,p,p,p\) and the already excluded good-exit digons. To check the case with one old t, if the pivot is a group, the old t must have long permission with its six intervening p's and seven nonthick seams wholly on this suffix. Otherwise the group visit is high. This is exactly the distinction in rules 2 and 3.

No group is terminal. Otherwise every high exit must give that same exceptional word, hence the same pivot and a turn y. Even if both exits made y on arrival through socket 13 of Y, the exits 12 and 14 cannot reach the same P by the two-site prices. For all other terminal types, a group pivot cannot give the exceptional word. It would require an internal t, which needs the preceding long run in this case. Thus the following two ordinary exits always have **distinct pivots other than the predecessor**:

* both at T or P,
* two b's on arrival at the central X socket 1, and a and b on arrival at an outer X socket.

At T or X a suffix with the exceptional word is impossible. At P let \(i<j\) be the good pivots. If the longer suffix contains y, its other four sites are P. The Y site is internal and cannot be at j. If after j, the shorter suffix contains y at length less than five and hits. If before j, the middle circuit has y, at least two t turns (at v and either at i or at an old t before Y), and at most one more t. An old t in the longer suffix cannot occur later than Y since it would need a longer preceding run or a short permission starting at X. The middle has at most four sites. These sums all hit by the local check. Thus no group lies on the longer suffix.

## The two ordinary exits with a triangle in the longer suffix

Use \(i<j\) for the pivots as above. The longer suffix has at least four sites. Assume a T occurs.

**No old t.** A circuit with T and a diagonal pivot t has a full interval. A miss requires \(w=0\), no a and lower price one above a power, by slack at least \(w-3+\#a\). In particular the terminal must be T, and the suffix alternates T with P or X. With no diagonal pivot and some X the last finite packet test leaves only three-site circuits, impossible on this longer suffix. With at least two triangles and no X the full interval hits unless there is a diagonal pivot.

In the alternating case the shorter suffix also alternates. It has at least four sites as it is even and cannot be a digon. Its pivot must again be P with forward turn t. Indeed with a normal P turn or any X pivot it has at least two T's, with slack at least minus two. Call the two powers just below the minima \(D_i,D_j\). In the middle circuit the minimum is
\[
                         D_i-D_j+5\quad\text{or}\quad D_i-D_j+6.
\]
In subtracting the shorter suffix we remove the forward turn at j of price three and keep its old turn of price two, which must become two or three. The terminal T contributes two. Both powers are at least eight and \(D_i>D_j\) since j is farther along the alternating sequence. The minimum is therefore five or six modulo eight, with preceding power at least eight. Since the prices fill an interval (T and t) with slack at least minus six, the next power is attained.

In the single-T case with all other turns p, the old comparison is direct. At a T terminal the shorter suffix also needs a p pivot since it has a nonthick seam. The good old and forward turns at j force a bad backward turn. This gives a middle circuit with one T, one t and a nonthick seam, a hit. At a P terminal the middle circuit has t at v. If the T lies up to and including j, that circuit has one T and one or two t's and hits. For two t's this follows also from its full interval with loss at most five, even minimum, and the direct test on three sites. In fact at three sites with one T and two t's the minimum is eight. For four or more sites the loss is at most four. If the T is after j, both the forward and old turns at j are good, leaving a pure P middle circuit with two t's. This hits.

**One old t.** Write s for its position. Its incoming edge has two nonthick ends. If i is X then the last portion from i to s has at least three consecutive nonthick seams, by either permission and the absence of a complete section. More precisely the only possibility with fewer than seven such edges starting at that X is for it to be the start of the short permission. Thus a miss requires a t at i. Indeed T and the old t give a full interval. An X pivot costs at most two further bonus units, paid by \(w\ge3\), and an ordinary pivot costs no further units.

With t at i, a miss needs \(w+\#a\le3\). Hence \(d=s-i\) is 1,2 or 3, with all intervening sites good P. This uses the same preceding-run or truncated-section argument. We give the full specification of the finite three-circuit test used for this case. It avoids a bound on the number of alternating pairs.

1. Prescribe the two ordinary exits and their mutual turn at v. At j prescribe the old, forward and backward turns in this order, on three distinct sockets. Drop a T-T closure. Use the full menus in the table. Place j strictly before, at or strictly after s. In the first two cases its old turn must be p or t respectively. In the third it must be ordinary.
2. Fix the segment from i through s with its given d. If \(j\le s\), only the open segment after s before v remains. Otherwise the open segments between s and j and between j and v remain. For each open segment let h be the number of its **two boundary sites** of type T, let t' count the T's in its interior and n all other interior sites. Its number of seams with neither end T is
\[
                         w'=1+n-t'-h .
\]
Use \(0\le w'\le3\) and retain only choices with \(d+\sum w'+[v\ne\mathrm T]\le3\). Count \(0,1,2\) a turns, subject to n. Other interior nontriangle turns are p or b.
3. For \(t'<6\), use \(n=t'+w'+h-1\) and try all counts of b. Order in the open segment cannot affect a sum. For \(t'\ge6\), use **all 16 residues** of the lower price and exact slack \(w'-1+h+\#a\) for this segment. Every tested circuit using it contains it entirely, has a full interval by the T choices, and has minimum at least 16.

4. On the longer suffix use t at i, the old turn at j and the first exit at v. On the shorter use the forward turn at j and second exit at v. On the middle use t at i, the backward turn at j and the mutual exit turn at v. Use exactly the internal sites on the respective segments, with their original turns elsewhere. Each test not using a long row has its exact sums. For each using a long row, a miss needs
\[
                  2\left(1+((L-1)\bmod16)\right)<-S
\]
where L is that circuit minimum and S its slack. Indeed the preceding power must be a multiple of sixteen, and doubling it has to overshoot the maximum. If the minimum is itself a power the circuit already hits.

The [last loop of the checker](check_covered_mixed.py) uses these rules. Of 593 cases retained for the longer-suffix test after the other two miss screens and seam bound, nine survive it. Every one requires a shorter suffix of type T,p,p. This triangle was grouped in the first step. This excludes the last case with T. In particular no T can be terminal.

## Without T or groups on the longer suffix

Use the [P and X price tests](pentagon_coverage.md#prices-on-quotient-circuits), with its upper-case G,T,A,B,C,D corresponding to p,t,a,b,c,d here. The length in this paragraph counts sites. With a single t and at least one X the prices hit, even allowing one nonordinary X turn. With no t and at least two X the same holds, still allowing one nonordinary X turn. With two t's and all other sites p except at most one X, all lengths from four onward work. With several X, all normal, two t's still work at those lengths since the full interval has slack at least \(h-6\) at length h. The pure P tests are [those of the factor proof](pentagon_factor.md#three-local-tests).

An X terminal is impossible. Its longer suffix would need just this one X, no t and all other turns p. In particular the later pivot has a p forward turn too by the one-t rule. Its good old turn forces t backward. This gives a one-t middle cycle with an X, impossible.

Suppose v is P. The mutual turn of the two good exits is t. If one old bad turn s lies strictly inside the longer suffix, its other turns must all be p. In particular i is P. If \(j<s\), j needs a good forward turn and has a bad backward one, giving two t's on the middle circuit. If \(j>s\) the middle circuit has at least four sites and two or three t's, again a hit. If \(j=s\), its backward turn must be good. Rotate to \(x_0,\ldots,x_j,v,x_{m-1},\ldots,x_{j+1}\). Both new turns are p and every earlier bad turn keeps its preceding section with all the witnessing seams. This eliminates s and contradicts the tie-break. Thus no old bad turn is strictly after i.

If there is an X on the longer suffix, it is the only X there and there is no t. If it is after j, the same test works as at an X terminal, with the resulting two t's on the pure P middle cycle. Otherwise the middle contains X and one or two t's. Thus the only possible exception has length three, X at i and t backward at \(j=i+1\). Then \(m-i\ge3\). If \(m-i\le6\), the prices on the longer suffix force distance three with c or distance four with b, by the displayed table. The two chords and backward diagonal are precisely the data of the short permission. For \(m-i\ge7\) the long permission applies instead.

In the pure P case, as in [the final rotation calculation](mixed_factor.md#the-remaining-rotation-and-exits), the middle either has just t at v or is an all-bad triangle. In the former case \(j-i\ge3\) and the old and backward good turns at j force t forward, giving \(m-j\ge4\). In the latter \(j=i+1\) and the suffix at i has one t. It cannot have length three, four, six or seven, or five since the shorter suffix would have four sites. Again \(m-i\ge7\). Thus a bad exit is legal in every remaining case.

### The two other exits

Each reaches an old site. Consider first a pivot k before i.

* In the short case use the full short section ending at v with the indicated bad exit. The earlier interval argument gives slack at least \(w+4-3r-3\), with r the remaining old diagonals. Their charge (4) still holds, since the short section contains no earlier bad turn. This gives a hit.
* In the long case compress the complete earlier short sections as before. The terminal bad turn has its own final seven nonthick seams, disjoint from those counted in (4). Hence \(w\ge7\) and \(w\ge7r+1\) when \(r\ge1\). The slack is at least \(w-3r-6\), sufficient. A complete section, or a second t with the six intervening p's, yields the full interval. If there is just the terminal t, a group at the pivot is covered by rule 3, and a high group elsewhere by rule 2 (the order of an arithmetic sum is irrelevant). A T provides the second unit switch, and an X without groups or T gives the one-t test.

Consequently neither bad exit can give a suffix with a group, a T, an X or an old internal bad turn. For a pivot at or after i the same assertion uses the one-t test if there is an X and the physical no-parallel tests on the remaining P and X. More explicitly, the only possible X in this range is at i, already joined to v, and no second seam there survives. A repeated P pivot likewise cannot occur. Both additional pivots are P with good forward turns by the pure two-t test. They are distinct and neither is the predecessor.

In the short or long exception with X at i, both of these pivots are after \(j=i+1\). Name the exits in order from the incoming socket A,B,C,D, with A,D giving i,j respectively. The middle from j to the B pivot k with the two closing edges has t at v and t backward at k. It therefore must be an all-bad triangle, giving \(k=j+1\). The four-site circuit \(x_i,x_j,x_k,v,x_i\) now uses the original good turn at j, a good turn at v (A with B), t at k and the X at i. It hits.

The remaining four pivots lie on a pure P tail with no old t strictly after its first pivot. Use the [final diagonal-pair test](pentagon_factor.md#the-other-two-exits). Unless A,D give an all-bad triangle, A has good forward turn. On A,C both forward turns are then good and the later pivot has t backward since it was old-good. Its middle hence has exactly two t's. In the all-bad case D has bad backward turn. The diagonal pair B,D must have a bad backward turn at its later pivot, so it too gives an all-bad triangle. These two triangles would share the seam at D and give a pure P square. This proves the theorem.

## Verification and scope

[Python replay](check_covered_mixed.py) with [output](check_covered_mixed.txt) uses the standard library. It computes the actual group menus, checks the listed exceptions, proves termination on the finite sum tables and checks the compressed triangle count and the three possible local routes in the short sections. The additional dependencies are the cited earlier price and grouping results. This is a written computer-assisted proof with no Lean graph verification. In particular it assumes the indicated cover. It does not force triangles and pentagons to cover a general graph, exclude unrestricted contacts between triangles, or treat a vertex jointly on a triangle and a pentagon in the first statement.
