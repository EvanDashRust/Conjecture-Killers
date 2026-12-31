# Projection at unrestricted point degrees with no order logarithm

31 December 2026 UTC. A scale-free version of the projection needed in [the tripod argument](sparse_tripod_labels.md). The point role has only one actual contact but may be used in arbitrarily many records. We use [the protected-bin count](point_core_cut.md), [the large-order signed test](SignedTripodCore.md) and the [thick-pair arithmetic](sparse_reachers.md#4-rearranging-the-visits-of-thick-pairs). No minimum-degree or comparison hypothesis is needed on the ambient physical graph.

## 1. Data

Take disjoint ordinary path bins of at most B sites each and a set of points Y outside them. Use disjoint owner classes of the bins. Each record involves one or two ordinary bins **of the same owner**, distinct when there are two, and one y in Y. A point can occur at most once at a given owner, but there is no bound on its number of owners. All ordinary contacts are distinct. Require one of the following settings.

* A link from its ordinary contact to y of power price, allowing one and two.
* A link with two available prices differing by one.
* A genuine tripod with the ordinary contacts on two different bins and its third leg, to y, of length one or two. Each pair of bins is used by at most \(h=\lfloor B^{.95}\rfloor\) records.

The prices, including each full pair price in a tripod, are at most \(P=\lfloor B^{10^{-14}}\rfloor\). Each link or tripod is private outside its named contact vertices, avoids other bin sites and points, and shares no edge with a different record. In a tripod the three legs meet only at the center. Use at most one passage per record in any actual test. The union is simple and dyadic-free. Put
\[
                       \tau=10^{-16}.
\]
Then, with t the number of all bins and points, the number of records is
\[
                                 O(tB^{1-\tau}).                 \tag{1}
\]
The constants are absolute and unevaluated. We may take B sufficiently large throughout by the ordinary contact cap. The two link cases can be treated separately. The varying-link case already follows from [repeated passive changes](repeated_passive_changes.md#1-uniform-saving); no large-order proof for that case is needed.

In the tripod case take a bipartition of ordinary bins and keep records crossing it, preserving at least half. Call their ordinary roles I and J, with point role K. A link has roles I and K. At a point the price of a turn within its bin is zero. We use this only for a single visit of a simple route.

## 2. Many replicas at a small set of actual points

In **any** induced subsystem on u bins and points with
\[
           \log_2 u>B^{10^{-10}},\qquad R=\max(B,\lceil\log_2(2u)\rceil)
\]
take any set D of at most \(\exp((\log(2R))^C)\) points for a fixed C. We prove that \(O(u B^{1-2\tau})\) records can end at D. In this section keep just those records. Put
\[
                                  E=\lceil B^{10^{-12}}\rceil .
\]
Divide each ordinary bin into subintervals of E sites except possibly the last. The arms need not meet disjoint subintervals on different record choices within one owner.

Suppose at least \(uB^{1-2\tau}\) records end there. In the case of tripods we first provide helpers. At each J subinterval group records by their price q from that contact to its point y. Take successive groups of four in the subinterval order, ignoring at most three per q. We lose \(O(u(B/E+1)P)=o(uB^{1-2\tau})\) records before grouping. Keep each third member as a main record. It has two helpers on its left and one on its right, at the **same q**, with the three helper labels also in D. The four records are distinct and their helper groups are disjoint as lists of records. In the link case simply call all records main and require no helpers.

There are \(\Omega(u B^{-2\tau})\) ordinary I bins each carrying at least \(c B^{1-2\tau}\) main records, for some fixed c. This follows by counting with the upper bound B per I bin. In each keep a subinterval with at least \(c' E B^{-2\tau}\) of them. Group by the price p from the I contact to its point and by the coordinate residue modulo p, retaining at least \(c' E B^{-2\tau}/P^2\) records in one list. Thus the list length b satisfies
\[
                                   b\gg E^{2/3}
\]
with ratio tending to infinity. All names of the b points and, for tripods, all their \(3b\) helpers are different: every record involved has the owner of this very I bin and the groups were disjoint.

Record the ordered list of coordinates in the subinterval, with all its main and helper names, its p and each tripod's prices q, I-to-J price r, length \(\ell\) toward y, and its three helper contact offsets in J. The helper price toward its own label is exactly q. It is immaterial which J subinterval it is, since all distances needed to use one main record with its helpers are included. For a power link record just its actual name, position and price. The number of possible data lists is at most
\[
                  \big(B^{C_1}(1+|D|)^4\big)^{C_2 E}=u^{o(1)} .
\]
Indeed \(E(\log(2B)+(\log(2R))^C)=o(\log u)\) by the lower bound on \(\log u\), including when \(\log u\) is much larger than B. Thus some one list occurs on at least \(4E\) different I bins. These occurrences have **different owners**, since they repeat even the first point label. All ordinary sites in one occurrence, including its J bins, are therefore private from the ordinary sites in the others. The arms share no open sites.

## 3. Correcting a repeated price on one I interval

For a link the b labels have private witnesses, in arbitrarily chosen separate occurrences up to the \(4E\) available, of the prices
\[
                             2p+|x_i-x_j|
\]
between different labels at I coordinates \(x_i,x_j\). Since p is dyadic, [the permutation calculation](sparse_reachers.md#4-rearranging-the-visits-of-thick-pairs) with B there equal to E gives a forbidden cycle for \(b>256 E^{2/3}\). Recall that one needs at most b actual witnesses, each in a different occurrence. This gives the bound of §2 for links.

In the tripod case p need not be dyadic. The same base prices are available and we will correct their residues without ever using two routes of one record. Work at one main position x of one occurrence, with its parameters \(p,q,r,\ell\). They satisfy
\[
                              p+q-r=2\ell .
\]
The direct route from this I site to y costs p. As an alternative cross on this main record at price r to its J site u. Choose one helper at a J site \(u_z\) and label z. Take the J gap to \(u_z\), then reach z using its q arm. In **a different occurrence** return from z to the corresponding J position, traverse the gap to u and use that occurrence's q arm to y. This increases the price over p by
\[
                 g(z)=2(q+q+|u_z-u|-\ell).
\]
For two different helpers z,w instead, between the first arrival at z and the last approach from w to y use another fresh occurrence to move from z to w through its J interval. This gives the increase
\[
          g(z,w)=2(q+q+q-\ell)
                            +|u-u_z|+|u_z-u_w|+|u_w-u|.
\]
Each stated price uses as many separate occurrences as there are required J portions, at most three including the original I passage. In every single occurrence the two contacts whose J gap is used belong to distinct records. On a link between two main I positions, take the **other** end with its ordinary direct p arm in the first occurrence. Its record is disjoint from the helper group in use, and its path to the point misses all J sites. Thus the route just described is simple. Its only extra point visits are the actual helper labels.

Writing z for the farther left helper and w for the nearer left one gives
\[
                      g(z,w)-g(z)=2q .
\]
Writing z,w for opposite helpers gives
\[
                 g(z)+g(w)-g(z,w)=2(q-\ell).
\]
Consequently the gcd of all these nonnegative increments, including the unchanged choice zero, divides \(2\ell\), a power of two. Every change costs at most \(10E\). This inference uses both the common q on one side and the presence of a helper on the other side.

To state precisely how to use the permutation calculation, do it on the b I coordinates with numerical bound E, scaling the differences by p there. All labels are distinct. Use the alternating quartets, reserved monotone positions and \(2p\) fixed connectors in that calculation. The numerical bound on the sum of increases \(D_0\ge b^3/(5120 E)\) implies \(D_0/E\to\infty\). For a power target take the first power strictly greater than the initial cost plus \(20pE\); for large B this is within the initial cost plus \(2pD_0\). On each fixed connector use the changes from **one** of its main positions above, for example its initial one. Their gcd with \(2p\) may vary.

Here is the correction even with this variation. Put \(a=\min(4,2^{\nu_2(2p)})\). Each connector's set containing zero generates a subgroup modulo \(2p\) containing all multiples of a. If the current sumset is not invariant under the multiples of a, the next addition must strictly increase its size. Otherwise it would be invariant under every increment being added and thus under all their integer sums. After \(2p\) additions it contains every multiple of a. The target difference is a multiple of a, as the initial cost is zero modulo \(2p\). These corrections total at most \(20pE\). Now use the quartet swaps and reserved insertions for the exact remaining multiple of \(2p\), which lies in \([0,2pD_0]\).

Each chosen transition takes at most three occurrences, and the cycle uses at most b transitions, so the designated \(4E\) occurrences suffice. Take fresh ones at every use. Each main position supplies a correction at most once, and all its helper labels are different from the other helper groups and the main labels. Between different transitions only the joining main labels are shared. No other point or used J portion is repeated. This is a simple physical dyadic cycle, completing the contradiction in §2.

## 4. Passing to small order

If (1) fails use the minimal induced system F of [the incidence estimate](point_core_cut.md#1-data), with the h specified above also for power links. The active ordinary roles and the point role described here meet all its hypotheses. A sufficiently large constant in the contrary bound ensures the initial system has enough mass. At this minimal u the mass exceeds \(k(2(u-100)-f(u))\) or equals that threshold. For large u the record count is at least \(khu\). All induced systems keep the original physical bins, points and price data.

We claim that \(\log_2 u\le B^{10^{-10}}\). Otherwise §2 gives exactly condition (3) of the incidence estimate, so its expansion and protection conclusions apply. Use [the signed core proof §§2–4](SignedTripodCore.md#2-routing-conventions-and-reserves) with its \(R=\max(B,\lceil\log_2(2u)\rceil)\). Here are the necessary checks for the extension.

* The incidence graph has at most \((1+B)u\) vertices with expansion at least \(c/R^4\). All pruning, breadth-first reserves and short-linkage counts use this expansion and diameter, starting with \(u\ge R^{4000}\). They need no bound on degree for choosing exactly a given number of vertices on a breadth-first prefix. At every fresh-system step the pruned expander E has omitted \(O(R^{504})\) vertices. By the incidence estimate all but \(o(u)\) bins are protected and \(o(u B^{1-\tau})\) records are lost through omitted or unprotected bins. The omitted record vertices themselves also cost \(o(u B^{1-\tau})\). Thus there are still \(\Omega(uB^{1-\tau})\) central candidates. This replaces the discarded-neighbor estimate using maximum degree in §3 of the old core proof.
* In an ordinary bin use the original flank margin of \(20h\) contacts at each end. At a point discard it if it has fewer than \(40h\) remaining records, and otherwise use any further records there as flanks, with the same distinct-neighbor exclusions. These losses are \(O(hu)=o(u B^{1-\tau})\). A point is one vertex. Two different flanks there meet just at that vertex and both have turn price zero. For a tripod take the point as the distinguished foot. The signed relation is exactly the one in §3. In the link case a theta between the two central contacts again has genuine exterior branches. All four protected neighbors can be taken distinct since at most h records are lost per forbidden neighbor. No use of one unused third contact is made.
* In the incidence expansion the point remains one vertex. Every selected path or circuit visits it only once. Formal half-integral signed prices at a record are as in the signed core argument. A complete record traversal costs its actual integer pair price. The only difference in the short-stem count could be the number of edges at a point. In a simple path the single point is still one vertex, and two incident edges used there require no intermediate vertices. The count of exceptional expanded vertices is at most B per exceptional bin, including a point, and just one per record outside the bins. Thus the \(O(R^{25})\) bounds and the \(O(R^{10})\) pricing of each central circuit are unchanged.
* Use the three stems for one circuit at a time and the same three signed changes per circuit, summing to its price. The nine entries, selected in different physical systems, sum with signs to \(2\ell\) for a tripod or twice the link price for a power link. The directed-cycle and padding argument of that proof therefore applies unchanged. In the final lifted circuit each active point is used once, since it has a single incidence-graph vertex. In particular a high-degree point was never split into several visits to help routing.

This contradicts the signed core construction and proves the claim.

## 5. The small-order estimate

For power links apply [the basic repeated-contact estimate](occupied_power_bins.md#1-a-simple-projection-with-repeated-passive-contacts) directly to F, with its \(T=B\). The bin graph is simple since there is only one use of y per owner. From §4,
\[
                 \log_2(2Bu)\le (B^{.00001})^{.0001}
\]
eventually. Thus the number of records is \(O(u B^{1-10^{-8}}\log(2u))=o(khu)\).

For tripods use [the capped point proof and sampling](sparse_tripod_labels.md#4-the-remaining-bin-pairs-with-a-degree-cap-at-h) on F. In the capped case the only size comparison required in that proof is \(\log^3(2u)=o((4B/h)^{.004})\) and the logarithm of the progression parameter is \(O(\log B)\). Both hold by §4. One K point still has at most one record per owner, including in this induced system. Thus sample by whole owners as in §5 there. Both bin ends of a record survive together and the conditional degree estimate of the sampled point is unchanged. The point degree is at most u, since each owner uses at least one different I bin. There are \(O(\log(2u))\) classes and the resulting bound is
\[
                         O(uB^{1-.00005}\log(2u))=o(khu).
\]
This is a contradiction in both cases and proves (1). These bounds involve neither \(\log t\) nor a degree moment.

The [local control](check_point_labels.py) and [receipt](check_point_labels.txt) check the two-sided helper adjustments, the arithmetic with different increment groups and the cut bounds on finite examples. They are separate from the large-order proof.
