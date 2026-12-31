# Two power tests at every pair and a simultaneous four-contact projection

31 December 2026 UTC. This is a finite restriction at the one-defect or unrestricted order comparison. It applies, in particular, to the [bipartite four-loss obstruction](half_linear_prices.md#6-the-only-possible-parity-change) to linear maximum pricing. There is no bound on either high-degree count. All projection choices use genuine length-two paths through distinct middle sites.

## 1. Main conclusions

Take a simple dyadic-free bipartite graph W of minimum degree at least two with **exactly four bivalents**. Its order must be at most the least unrestricted counterexample order, allowing infinity. This includes order at most the one-defect minimum N. A dyadic below means a power of two at least four. Use either side as branches A and the other as middles B. Trim every middle independently to three contacts if above that number, keeping all other incidences.

* For any two distinct branches p,q with no common **retained** middle there are simple physical p,q paths in the trimmed graph of lengths \(2D\) and \(2D'-2\), where \(D,D'\) are dyadics. The two tests can use different states. For any one prohibited incidence there is still a path avoiding it of at least one of these two forms.
* At a middle m of degree at least four, choose **any four** distinct neighbors p,q,r,s. Require the neighbors of m to be cubic. In the original W, delete m and all its neighbors except these four. The remaining graph contains two vertex-disjoint paths joining \(\{p,q\}\) to \(\{r,s\}\), in some pairing, with total length \(2D-4\). With the four incidences to m these are two cycles meeting only at m whose lengths add to a power of two. We are not treating them as a single cycle. One can prescribe the omitted incidences of all the other high middles by arbitrary trims.
* In fact one **fixed** proper projection off m supplies successful linkages for all three partitions of this quartet. At least two of the three pairing types occur. For any designated member q of the quartet, we can choose that projection so that each pair among the other three sites also has a physical path of length \(2D-4\) avoiding q and m. D is allowed to vary.

In particular every turn at m with the stated hypothesis lies on a cycle of length \(2D-2\). At the first two conclusions a physical p,q pair sharing a high middle may become a pair without a common retained middle by a suitable omission. A pair sharing a middle of degree two or three is not generally included in the first conclusion. In the pricing application high-high incidences in W can be removed first until all high sites are independent, preserving the four bivalents. A bivalent cannot be adjacent to a high by [the tight trimming rule](capacity_shores.md). Thus every remaining high site is eligible.

## 2. The projection budget

Put \(a=|A|,\ b=|B|\) and use b here for the size of the entire middle side. Every side has at least three sites by minimum degree and square exclusion. In the notation of [weighted capacity](linear_pocket.md#weighted-incidence-theorem), the two inequalities sum to equality because W has four bivalents. Hence for any trimming as in §1 the binary space T of selections even at each middle has
\[
                   \dim T=\sum_{y\in B}(d_{\rm trim}(y)-1)=2a-2.
\]
An occupied middle gives exactly two selected incidences and one projected edge. A duplicate would be a square in W, and projected simple cycles lift with doubled length. A nonempty selection full at all used branches except possibly one is impossible by [the one-free comparison](capacity_stars.md#physical-license-for-a-free-branch). That exclusion holds even when the trim is changed to permit any one needed pair at each middle.

For the further comparisons take a selection with at most two exceptional used branches, each of degree one or two, and let U be its projection on all active branches. If it has u vertices then
\[
                          u\le a,\qquad 3u-4\le2b .
\]
Consequently \(2u-1<a+b\) for \(u\ge5\). The only case of fewer than five vertices that can occur is a single edge. Indeed with three active sites two low ones could not leave any full vertex. On four sites two full vertices give a square.

Apart from that case, any simple graph on at most u sites with minimum degree two and at most one bivalent must have a dyadic. Indeed it is smaller than W, and if necessary identifying the sole bivalent in two disjoint copies gives minimum degree three on at most \(2u-1\) sites, with each cycle confined to one copy. This is the order license throughout. It does not forbid U itself with two defects.

## 3. Two moments on the same set of states

Free p and q, using the [incidence polynomial](forced_two_defects.md#1-a-two-defect-projection-for-every-remote-target) on all other branches. For x in T let
\[
        P(x)=\prod_{v\in A\setminus\{p,q\}}
        \left(1+\sum_i x_{vi}+\sum_{i<j}x_{vi}x_{vj}\right)
             \quad\text{over }\mathbb F_2 .
\]
A factor is one exactly at weights congruent to zero or three modulo four. In particular it excludes one and two. Call a state nontrivial if \(P(x)=1\) and \(x\ne0\). Every nontrivial state uses both p and q at degree one or two, or the one-free comparison fails.

Since \(\deg P\le2a-4=\dim T-2\), summation over T kills P and also its product with **every linear function** of the incidence bits. In free binary coordinates every expanded monomial omits a coordinate. Removing zero now gives the following conclusions.

1. The number of nontrivial states is odd. Each individual incidence belongs to an even number of them.
2. In an odd number p has degree two. Indeed the sum of the incidences at p, reduced modulo two, counts leaves modulo two. Interchanging p,q gives the analogous statement.
3. In an odd number the degrees at p and q are equal, by adding the two linear functions and one.

Suppose no retained middle sees both p,q. Then they are nonadjacent in U. At any state with at least one of them bivalent, add pq. There is now at most one bivalent, forcing a dyadic by §2, hence a p,q path of length \(D'-1\) in U.

At any state of equal degrees, identify p and q. If both are bivalent, there is at most one common neighbor by square exclusion in U. Simplify the possible duplicate edge. The merger has degree at least three and only the common neighbor could have become bivalent. If both are leaves the two neighbors are different. Otherwise deleting both leaves reduces just one full branch to degree at least one and leaves a nonempty one-free selection, impossible. Thus in this case the merger is the only bivalent. In either case a dyadic is forced at the merger. It uses incidences which must lift exclusively to opposite original ends, since using two available at the same end would lift to an old dyadic. Hence it opens to a simple path of length D.

The second and third moment conclusions give the first two lengths after doubling. **Every** nontrivial state supplies at least one of them. The first moment therefore gives the avoidance assertion, even with a prescribed homogeneous linear equation on the selected incidence bits. A linear equation on the whole state need not hold on the resulting single path. The assertion about a particular avoided incidence does pass to the path.

## 4. One bank off a high middle

Choose m and four neighbors as in §1 and keep at m precisely q,r,s. Free p and q and choose a nontrivial state with p bivalent. Such states have odd count. We record why the pair selected at m is forced.

* If m is unused, use pq there in place of nothing. The only possible remaining low branch would be q, impossible.
* If m uses q, replace that incidence by p. Again only q could be low, possibly disappearing.

Both changes choose a legal physical pair at m after retrimming, without any other change. Therefore m supplies **rs**. No other neighbor of m beyond the four can be used, since it lost the m incidence and was originally cubic. Also p,q have no common retained middle, by square exclusion in W.

Delete rs in U to obtain V. Each of p,r,s has degree two there, and q has degree one or two. All other vertices are full. V has the same vertex set as U. Its marked sites \(p,q,r,s\) are independent, since any adjacency lifts to a square with m. Moreover V has **no** path of length \(D-1\) between any two different marked sites: double it and close by the two edges at m. This test is on a single actual path in W, regardless of additional marks it may visit. Every other marked-to-marked path, too, has a literal double using no m.

Adjoin any perfect matching on these four sites to V. Every vertex other than q is now full, and q has degree at least two. A forced dyadic must use both new edges by the path exclusion. Removing them gives disjoint simple paths of total length \(D-2\), joining the two pairs across that matching. This is true for each of the three choices of matching in **the same V**. A single terminal pairing would fail when that very pairing is added, so at least two types occur. In particular V is connected: no component without a mark is possible by the one-free test and disconnected marked components could accommodate at most one pairing. Nor can a bridge separate the marks two against two, which would exclude both cross pairings.

Instead adjoin two edges from q to any two of p,r,s. Only the third remains bivalent, and a forced dyadic again uses both new edges. Thus the chosen two have a path of length \(D-2\) in \(V-q\). All these additions are auxiliary comparisons on at most u sites. The doubled paths and linkages in W use only the old V edges with their own private middles, so the lengths at §1 follow. The linkages have no other marked visits since all four ends are prescribed and disjoint. The same doubling of a single path in \(V-q\), with the two real edges at m, gives length \(2D-2\) through its prescribed turn.

## 5. Repetition, multiplicities and two exclusions

Fix every trim outside m. For one quartet let \(n_0\) count the possible exterior selections away from m giving degree two at all four. Let \(n_q\) count those with a leaf at q and degree two at the other three. Impose all the other branch factors as in §3, and require that the remaining neighbors of m be unused. Then
\[
                         n_0+n_q\equiv 1\pmod 2                \tag{1}
\]
for **each** choice of q. In fact after choosing any p different from q in the quartet, the exterior states in these two counts correspond bijectively to the p-bivalent states in §4 by adjoining the pair rs. The degree at each of r,s becomes three and its factor is one. Conversely the pair was forced. Thus either some one exterior selection works without a leaf, or there are at least four exterior selections, one at each location for the leaf.

Whenever q is a leaf its one neighbor in V must be cubic. This neighbor is unmarked. If it had degree at least four, delete q and add an edge between two of the three bivalents. Only one would remain and a forced dyadic would supply an excluded path of length \(D-1\). Thus deleting q leaves another four-bivalent graph, with one new bivalent. The old q now stands for an extra edge in reading prices to the shifted site.

Selections for different quartets at m are different since their intersections with the neighbor set of m are different. Hence at least \(\binom{d_W(m)}4\) different exterior selections occur at m. No count of edge-disjoint projections is intended.

There are two useful exclusions.

* If the four chosen neighbors can be separated two against two after deleting m and its other neighbors, using a cut consisting of at most one outside vertex or one edge, the required linkage across that partition is impossible. This test applies even in any fixed trim at the other high middles. A cut site which is one of the terminals can also be treated directly by testing for the two disjoint paths.
* If \(M_2\) denotes the least order in the two-defect comparison and \(d=d_W(m)\), then \(a\ge M_2+d-4\). Indeed when no leaf is present add a single edge on a marked pair of V. When q is a leaf, delete it first and add an edge between two of p,r,s. The resulting graph with two bivalents is dyadic-free by the \(D-1\) exclusion. Thus \(|V|\ge M_2\), and even \(|V|\ge M_2+1\) in the leaf case. V misses at least \(d-4\) branches. The [physical screen](paid_extended.md) gives \(M_2\ge41\). These are additional size tests and do not presume that \(M_2=N\).

This extends [the two-high-site extraction](bipartite_exterior.md) by allowing arbitrarily many high sites, and allowing a single leaf in the exterior projection. The extra room of one free branch after pruning or after adding two edges is essential. None of the auxiliary matchings treats two different projected edges through m as a valid physical lift.

[The finite checker](check_bipartite_bank.py) and [receipt](check_bipartite_bank.txt) test the moment sums, branch transitions, path-length accounting and the nonvacuous local patterns. The incidence array is the [earlier square-bearing control](terminal_comparison.md#limitation-of-the-orientation-parity-alone). It has the stated one-free selection exclusion but allows repeated projected pairs, so the matrix checks count incidence choices with multiplicity. The separate path checks verify the two overlapping cycle lengths, without using that array as a physical example. They are separate from the order comparisons and prove no existence claim for W.

## 6. A parity cover by genuine cores

Here is a strengthening valid in each fixed trim, also when a pair has a common retained middle. A core C is an actual projected selection with precisely two bivalents \(a_C,b_C\) and every other active degree at least three and congruent to zero or three modulo four. Distinguish selections by their incidences. At either bivalent a let
\[
     L_C(a)=\{v:\text{some unused middle sees both a and v},\ v\ne a\},
                \qquad E_C(a)=\{a\}\cup L_C(a).
\]
Every such v is inactive since a pair av through that middle would otherwise leave at most one low site. The two L sets are disjoint, since restoring both edges to the same v would make just one new bivalent. Their two middles are necessarily different by the same one-free rule. Each v uses a unique middle at a by square exclusion.

Write \(e_i\) for a unit column on A and \(1_S\) for an indicator column. Over the binary field, with J the all-ones matrix, we have
\[
   J+I=\sum_C\big(
            e_{a_C}1_{E_C(b_C)}^{\mathsf T}
            + e_{b_C}1_{E_C(a_C)}^{\mathsf T}\big).              \tag{2}
\]
Indeed for distinct p,q the right side counts the states of §3 with p bivalent. A leaf q cannot be attached to p, since removing the leaf would give a nonempty one-free state. Its neighbor must have degree three for the same reason. Remove q and its one selected pair to give the indicated core. Conversely extend by that leaf using any of the recorded choices, raising the old site to degree three, or use the second bivalent as q itself. Every construction is reversible. The count is odd by §3.

One can count the two-free states with both labels equal in degree as well. If both leaves are adjacent they constitute a single edge, since otherwise the remaining active graph contradicts the one-free comparison. If nonadjacent their neighbors are distinct by the argument of §3 and must both be cubic. Thus the parity matrix for equal degrees has the same off-diagonal ones, from the three types of contributions

* The actual single edges through each retained middle.
* Each core's two bivalents paired together.
* The complete bipartite graph between \(L_C(a_C)\) and \(L_C(b_C)\), once per core.

All pair additions in this last accounting are independent since the two candidates are distinct and their unused middles differ. In matrix form the adjacency of the retained middle pairs is
\[
      \sum_C\left(1_{L_C(a_C)}1_{E_C(b_C)}^{\mathsf T}
             +1_{L_C(b_C)}1_{E_C(a_C)}^{\mathsf T}\right).
\]
Indeed add the equal-degree formula and (2), expand \(1_{E_C(a)}=e_a+1_{L_C(a)}\), and use symmetry of the resulting matrix to transpose it.

In particular if the greatest retained branch degree is k, every p is a bivalent in at least \((a-1)/(2k-3)\) different cores, where a again denotes the number of branches. Indeed each other bivalent can account for at most \(1+2(k-2)\) q positions in (2). There are at least \(a(a-1)/(4k-6)\) cores, and at least \(\lfloor a/2\rfloor\) by matrix rank.

There is also an incidence prescription. If a retained middle y sees p and q, take one of the states with p bivalent. Its pair at y must use p. Otherwise if unused one could add pq. If occupied it must use q, since y has degree at most three, and one can switch q to p. Both operations leave at most one low site. If q is a leaf, it cannot be adjacent to p in the projection, so pruning does not lose the required incidence. Thus **every retained incidence occurs at its own bivalent in a core**. At a middle of degree two, p and q are necessarily the actual two bivalents of that core and joined through y.

The parity cover does not assert that chosen cores have disjoint internal vertices. For the simultaneous four-contact calculation of §4 only one state at a time is projected.
