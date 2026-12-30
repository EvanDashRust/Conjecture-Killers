# Two terminal prices whose sum is a power

30 December 2026 UTC. An additional projection for an occupied power link that reaches a distant opposite tip before returning to the vicinity of its start. The power need not occur on a proper one-contact return to the occupied label. The first argument uses its two physical parts as links. The final argument installs whole powers on just one reserved turn.

## 1. Two choices on a passive bin

Take \(t\) bins as in [clustered power projection](clustered_power_projection.md#1-projection), basic case, with at most one record per active and passive bin pair. A record has one active contact r and two possible passive contacts x,h **on the same passive bin**. It offers one path from r to x of price a and another from r to h of price b with
\[
                         a+b \text{ a power of two},\qquad
                         a,b>0,\qquad a+b\le B .
\]
Both are proper between bins. The active r sites are distinct. All x sites are distinct and disjoint from all h sites. The h sites may repeat, and different records are private except at common h sites. There is no requirement that both choices from r be compatible with each other. For \(z\le B,\ z\to\infty\), \(\log_2(2Bt)\le z^{.0001}\), a dyadic-free union has at most
\[
                              O(t B z^{-.001})                    \tag{1}
\]
records.

Indeed the actual degree at either bin is at most B by the distinct r and x sites. Use the capped proof in [clustered power projection §§3–6](clustered_power_projection.md#3-parents-in-the-capped-case), forming the parent cycles and the main chain entirely with the primary paths of price a to x. At each active class for W record the residue of r and \((a,b)\). At a passive class record both x and h coordinates and \((a,b)\) modulo W. The number of classes per sector including all moduli \(2\le W\le W_0\) is \(O(W_0^5)\), within the original budget. No second-visit cluster condition is used. The end lists use the x option only, with the same class thresholds, sampling and peeling as in that proof. All ordinary passive bins used by the interior are off every active parent.

From the last active label, a two-link continuation may use the a option twice or the b option twice. In either case leave at an active contact in the class of the arrival and use the selected option to a fresh passive bin. Continue by the **same option** in the class of that passive arrival to a fresh active label. Both turns are zero modulo W by the class choice including the relevant passive coordinates, with equality of h sites allowed. The terminal list remains the a option. Its price residue is fixed since both a and b were kept in the classes. Every crossing uses a fresh record between fresh labels, by the same exclusions as in the basic projection.

These two extensions add \(2a,2b\) modulo W respectively, with the two residues unchanged over repeated extensions. Since their sum is a power of two, they generate the whole group modulo the odd part u of W. At most \(u-1\) nonnegative extension steps suffice to make the initial price one modulo u, by a shortest walk in that finite group. All extension costs fit the original bounds. The window, repetitions and simple end graph proof are unchanged. Every turn at a repeated h uses two distinct records on just one passive bin visit. There is never a request to pass physically between x and h on one record.

There is a version in which each passive label is instead an assigned pair of disjoint bins X,H, the different labels having disjoint pairs. On each label all x sites belong to X and all h sites to H. Require every link to avoid every bin internally, and apply the same hypotheses otherwise. Work entirely at X for parents and main chains. In each corrective extension the turns are either wholly on X or wholly on H. Record both coordinate residues as before. A label already used on a parent or an internal visit is deleted in its entirety, and an end list still uses only X. The same proof gives (1), counting the two bins of a pair as one label. In particular no imaginary edge connecting X to H has been added.

## 2. The nearby receiver without a proper price witness

Use the occupied-rail setting of [the opposite-tip result](clustered_power_projection.md#9-an-opposite-tip-at-arbitrary-distance) with power \(D\le p\le4D\). To avoid confusion use r for the opposite tip, H for the set of occupied label sites and h for its actual member. A power link goes from x to r to h, with no other rail contact. Use the x-to-r and r-to-h portions at prices a and b. Require both open portions nonempty and connected to one another in the private off-rail interior of that record. Use the same order tests for any proper paths on the specified supports. No assumption about a high price from x to h is made here.

Consider the records with **every** proper path from x to h in this support having order score below \(D/8\). Then both r-to-x and r-to-h have proper order paths of score at least \(3D/8\). Indeed at least one of a and b is at least \(D/2\). Join the two open portions by a shortest connector in the private interior, missing both portions internally. Keeping their x and h ends gives a proper path between x and h, so the omitted terminal piece of the longer r path when diverting through the connector has physical price below \(D/8\). The retained long part from r followed by the connector and the other terminal end proves the claim. Only one chosen path on a record will be used in an order test.

Let \(z\le\sqrt D\) tend to infinity with \(\log(2n)=z^{o(1)}\) and \(D=O(n)\). Take any partition of the rail into t unprotected bins of physical and score diameter at most \(D/128\). Then among these low proper-price records the number with x and h on the **same** bin is
\[
                              O(|H|+t+t D z^{-.001}).           \tag{2}
\]
The r bin is different by the high order paths. A two-coloring at constant loss makes all r bins active and x,h bins passive.

For a given bin pair, two records in order of r must have every choice of x or h on the opposite bin in reverse order, with ties allowed at h. Indeed when the contacts are different the two high order paths would otherwise improve the extremal rail. Consequently the closed intervals from x to h for the records are ordered and disjoint except possibly for shared endpoints. Each interval has positive length.

Call a pair heavy if at least nine records survive there. For the noncrossing test use the r-to-x paths with distinct tips, so there are \(O(t)\) heavy pairs. Trim the first and last two records in r order on each. The retained r-to-x hulls on the passive side are disjoint across heavy pairs by [the heavy-list ordering](close_origin_projection.md#2-spacing-and-heavy-bin-pairs). Trim one further record from each end of each list. Every remaining interval from x to h is contained in the previous retained hull, by reverse ordering against its two neighboring records. Within one pair a point belongs to at most two such intervals. Thus the total retained count is at most \(2|H|\). For the light pairs take one record each at loss at most eight, and apply (1) with \(B=4D\). This proves (2).

In particular the low proper-price records with unprotected physical distance from x to h at most \(D z^{-.0002}\) number
\[
                           O(|H|+n z^{-.0002}) .                 \tag{3}
\]
Use coarse bins of physical and score diameter \(D/128\) and \(t=O(n/D)\) as in the cited setting. Pairs crossing their bin boundaries cost \(O(n z^{-.0002})\) by **distinct x sites** near those boundaries. No count multiplies the number of records at an individual h by the number of bins.

## 3. Different source and receiver bins

For the same low proper-price records consider three different bins X,R,Y containing x,r,h. Keep the diameters \(D/128\) or smaller. Color the bins at constant loss so each role has its own color. Suppose each X has just one partner Y and each Y just one partner X. Then among starts with fewer than k others at their actual h and within physical distance z, the count is
\[
                     O(kt(1+D/z)+ tD z^{-.001}).                \tag{4}
\]
The distance test may be restricted to starts in the same X bin.

Indeed on a fixed pair R,X there cannot be four records with different h sites. Otherwise in the r order take two early records using the destination bin that occurs first after R in the rail order, and two late ones using the other destination bin. Each pair of destinations is reversed by the two-gap test, so the cyclic pattern is \(16,25,38,47\), impossible by the four-gap test. Here all four contacts on R are different, the x contacts are different, and the two h contacts used are different by selection. Thus there are at most three h sites per R,X pair. On the heavy R,X pairs use the distinct x contacts and their high order paths, trimming the two extreme records at each end. The same hull argument as in §2 leaves disjoint x hulls on each X. Each such hull of length l costs \(O(k(1+l/z))\) by considering its at most three h choices. This and \(O(t)\) trimmed records give the first term. On pairs with fewer than five records take one each at constant loss and use (1) in its paired-bin version. This proves (4).

For example let \(t=O(n/D)\). With no restriction on the number of partners, dyadic-free records on X,Y pairs of multiplicity at most \(D/z\) already cost \(O(n z^{-.001}\log(2n))\) in total by [the basic clustered projection](clustered_power_projection.md#1-projection). In that argument omit all R bins, so the whole power from x to h crosses no included bins internally. On the remaining pairs low partner degree can be tested by splitting into matchings. A graph of X,Y pairs of maximum degree at most \(z^{.0004}\) decomposes into \(O(z^{.0004})\) matchings greedily. Thus after \(O(kn z^{-.0005})\) losses every record counted by the small-companion test must use a pair of multiplicity greater than \(D/z\) and with some bin of partner degree above \(z^{.0004}\) in this high-multiplicity graph. This last assertion uses all records on those pairs to define the degrees. It does not cap the influence of a much busier Y.

The paired-bin argument requires distinct physical bins for different labels. In particular two different X bins cannot treat the same physical Y as their own private second bin. The next section supplies a different test without that restriction.

## 4. Arbitrary reuse of the receiver bins

The extra restriction on Y in (4) can be removed, with a factor k on both terms. It suffices that each X has one assigned Y, with no restriction on the number of other X bins using it. This is the benefit of installing modular corrections on **one** selected turn, after choosing a projected cycle. Here the whole power is used by going out through the opposite tip, reaching h, turning to another h on Y, and returning by a second whole power. The other bins cannot be used as if they were private copies of Y.

The heavy R,X case in §3 needed only this one-way assignment. For the remaining pairs retain one record each at constant loss. Thin the counted starts within each X at each actual h to spacing at least z, losing at most a factor k as in [the light-pair count](close_origin_projection.md#3-light-bin-pairs). Thus the graph between X and R is simple. We prove that this thinned system has \(O(t D z^{-.001})\) records.

### Reserve some opposite tips before forming the parents

Put \(B=4D\). Keep a common whole price p at cost at most three by the bound on the dyadic range. Keep the individual proper primary prices a unchanged. At each X, in order of x, split the retained records into chunks of \(s=\lfloor B z^{-.010}\rfloor\) consecutive records, ignoring the final incomplete chunk. Each complete chunk has at least \(c z^{.990}\) distinct h sites by the spacing at each h. All of them are on this X's one assigned Y.

Declare each R bin independently spare with probability one half, leaving the rest for work. Select one record per distinct h in each complete chunk. Within one chunk all selected records use different R bins, by X,R simplicity. The probability that fewer than a quarter of them have spare R is at most \(\exp(-c' z^{.990})\) by the binomial lower-tail bound. There are at most \(t B\) chunks and \(\log(2Bt)=z^{o(1)}\) in our application. We may keep a choice with this quarter in every complete chunk and at least a quarter of all records on working R bins. Indeed the latter event has probability at least one third by expectation. The two entire sets of R bins are disjoint.

### One fixed long arc on each chain

Use only the x-to-r prices a of the working records, on the X and working R bins. Take X active. There is **no** assumption on the residues of these prices. Suppose their count is at least \(t B z^{-.001}\). Use the [long parents and chain construction](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts) with \(h'=B/z\) for its mass denominator, taking the arbitrary primary prices up to the modular correction. For clarity put
\[
  N=\lceil z^{.004}\rceil,\quad
  D_0=\lfloor Bz^{.002}\rfloor,\quad U=\lceil Bz^{.005}\rceil,\quad
  W_0=\lceil z^{.014}\rceil,\quad K=\lceil z^{.120}\rceil .
\]
The weighted degree cap is z because x and r are distinct within their respective roles. No large-order argument is needed. Use the parent construction with N-edge paths, keeping the intervening contacts only on the X turns. Each of these internal X turns has at least \(h' z^{.999}/100\) other working contacts strictly inside it. This is greater than \(3s\) for large z, so it contains a whole original complete chunk strictly inside, with its spare records. Every parent has at least three such X turns by alternation.

Use the cited sector peeling and end lists, taking each X turn as one sector and each passive bin as a sector. Use the coordinate and the primary price a modulo each W for the lists. As in [the correction on one parent](occupied_light_clusters.md#4-correcting-on-just-one-parent), the variable progression uses at most \(z^{.100}\) of the K active positions for its initial construction. Keep one later internal parent separate, fixing its long arc between its arriving and departing contacts in its own X sector. The long arc traverses the other internal X turns of this parent. It thus carries one whole reserved chunk. This fixed choice adds at most U to the short baseline and removes only one turn from the progression extension.

Do not use the odd correction of the original chain construction. Keep its end-list and simple graph count, thinning to a common step \(2\le W\le W_0\) and a common uncorrected residue b modulo W, with one coordinate residue per sampled end bin. These counts require only the original order and degree bounds, not a specified value for b. There are \(\Omega(t z^{-.184})\) final edges on \(O(t z^{-.25})\) bins. Use the same consecutive even length theorem as in [the end graph closure](SignedTripodSaving.md#5-extracting-a-simple-end-graph) to get a simple end cycle of length j divisible by W. At these actual selected ends, all multiples of W in
\[
                           [jK D_0/8,jK D_0/2]                   \tag{5}
\]
are available. Indeed the common residue adds to \(jb=0\bmod W\) and the external turns are zero modulo W. The baseline cost of each chain including its external turn is below \(K D_0/8\), since \(O(z^{.100}U+KB)=o(KD_0)\). At least \(K-O(z^{.100}+W)\) turns can still reach long costs at least \(127D_0/128\) by the packet extension. All work so far misses **every** Y bin and every spare R bin. This uses the proper primary prefix, with no passage to h.

### Correcting at the actual power endpoints

Take one chain of this particular end cycle, and the complete chunk on its fixed long arc. Among its spare records with distinct h, thin to common coordinate residues of x and h modulo W, still keeping \(\Omega(z^{.990}/W_0^2)\) records. The h positions are on one Y bin. In x order take a monotone subsequence in the h positions, of size at least \(2W\) for large z by the increasing-decreasing subsequence bound. Pair successive members of an initial \(2W\)-term subsequence. The closed x intervals are disjoint, and so are the closed h intervals, in either direction of monotonicity.

For any one pair i,l the x interval can be replaced by the two **whole** powers and the intervening Y interval. The gain is
\[
                  \Delta_{il}=2p+|h_i-h_l|-|x_i-x_l|
                       \equiv2p\pmod W .                        \tag{6}
\]
All these changes can be made simultaneously. The power paths use their own distinct r sites on spare bins and miss all other rail sites except their x and h endpoints. In particular none can meet the primary paths or turns on the selected work cycle except at the prescribed x endpoints. The Y intervals avoid each other and all other traversed rail sections. No other chain uses a correction.

Choose a power P in \([jK D_0/7,jK D_0/3]\). Both P and \(2p\) are divisible by the two-part of W since they are powers larger than W, and \(2p\) is invertible modulo the odd part. Hence an initial group of fewer than W changes in (6) has summed gain congruent to P modulo W. Its absolute value is \(O(W B)=o(KD_0)\). The required price before correction is therefore available in (5), independently of the changes on the one fixed arc. This gives a genuine dyadic cycle.

We conclude with the following version of (4) for arbitrary many X partners at Y and one Y per X:
\[
                             O(kt(1+D z^{-.001})).              \tag{7}
\]
The factor k also applies to the light case here because of the preliminary spacing selection. Only the reserved records supply the whole powers in (6).

## 5. Removing the one-partner restriction and the score witness

Use the setting of [the opposite-tip result](clustered_power_projection.md#9-an-opposite-tip-at-arbitrary-distance), now omitting the demand for a high proper x-to-h order path. Keep the proper-path privacy and order tests. If an opposite tip occurs require the two open parts nonempty and joined within the private interior as in §2. The count with fewer than k other starts at the same h within physical distance z is at most
\[
                       O\!\left(k(z^{.0004}|H|+
                                        n z^{-10^{-9}})\right).  \tag{8}
\]

First take records with a proper order path of score at least \(D/8\) from x to h in the support. This includes every record without an opposite visit. The cited result still applies because \(D/8\) exceeds all dropped gap diameters \(D/128\) or smaller, which is the only use of the order price lower bound. The whole link keeps its original price \(D\le p\le4D\). This costs (5) there.

All remaining records have the two high order options of §2 above. Partition into \(t=O(n/D)\) bins of diameter \(D/128\). Charge records with X and Y the same bin by (2). For distinct X,Y, the R bin is different from both. Apply a three-coloring at constant loss to separate the roles. Put \(v=z^{.0004}\). On the X,Y pairs of multiplicity at most \(D/v\) use the basic [clustered projection](clustered_power_projection.md#1-projection) at parameter v, omitting all R bins. Since the full power links then have no additional included bin site, their number is \(O(n v^{-.001}\log(2n))\).

Every X has at most \(O(v)\) remaining partners Y by distinct x sites. Retain for each X its most frequent such Y, losing at most this factor in the count. Formula (7) gives \(O(k n v z^{-.001})\) including that factor. All these bounds fit (8). Companion losses in auxiliary subfamilies only enlarge the number that can be charged, so the count holds for the original low-companion records.

In particular, when \(D\) and z grow on separated subpower scales and \(z^{.0004}|H|\) fits the loss, an opposite-tip visit at any larger distance no longer blocks the close-companion implication. The proof does not cover a power passing through the opposite tip with one of its two open parts empty and without a high proper witness. It also does not exclude a dense cluster of starts all having many close companions at the same actual h.

## 6. When the opposite tip is far from both ends

Here is a version allowing direct edges between contacts and no reconnection in a private interior. Use the same price and privacy assumptions and the order tests for the two proper pieces themselves. Take the records with an opposite tip r at unprotected physical distance at least \(D z^{-10^{-8}}\) from **each** of x and h, allowing different unprotected sections. There is no lower score requirement on any proper path from x to h. Again the count with fewer than k other starts at the same h within physical distance z satisfies (8).

Take fine bins of diameter at most \(D z^{-10^{-8}}/128\), with number \(t=O(n z^{10^{-8}}/D)\). Now R differs from both X and Y. Keep the cases \(a\ge D/2\) and \(b\ge D/2\) separately. For a comparison using one primary path and one secondary path on two different records, the gain is positive whenever their endpoint pattern permits the two-gap replacement, since at least one of the two prices is high.

**Same bin X and Y.** In r order the mixed comparisons on any bin pair give, for \(i<j\), both \(x_i>h_j\) and \(h_i>x_j\), with the opposite bin read in its rail orientation. Thus at most two records can use any one h on that pair, since among three the middle x would have to lie strictly on both sides of h. If a is high, the x order is reversed. Every interior h then lies between the preceding and following x sites. The trimmed hull proof of §2 with two further end positions removed therefore charges \(O(t+|H|)\) records on pairs of at least nine records. If b is high, use the h contacts themselves and the primary order argument there with at most two records per h. Nine records give at least five distinct h, so trimming two groups at either end costs \(O(t)\) and the retained groups cost \(O(|H|)\). All pairs with fewer than nine records use (1) as before. This proves (2) here.

**Different bins.** Use three colors as in §5. Put \(v=z^{.0004}\). The pairs X,Y with at most \(D/v\) records cost \(O(tD v^{-.001}\log(2t))\) as stated in §5. On the remaining pairs each X has \(O(v)\) partners, so we may again fix one Y per X at loss \(O(v)\).

The assertion in §3 of at most three h per R,X pair remains valid. On four different h choices, one of the two pairs necessarily has reversed order because of the high price. One such reversal suffices. In addition to \(16,25,38,47\), both \(16,25,37,48\) and \(15,26,38,47\) close a single circuit on omitting the gaps \(12,34,56,78\). The two high paths pay the entire score cost. This uses only proper primary and secondary paths on different records.

Thin the counted x sites within each X at each h to spacing z at loss at most k. Then **every** R,X pair has multiplicity at most \(3(1+D/z)\) by the three-h bound. Thus there is no need to trim R,X hulls or assume a itself high. Use the reserved-turn proof of §4 on all these records with the following changes.

* In each complete chunk there are still \(\Omega(z^{.990})\) distinct h sites. Each R bin accounts for at most three of those distinct sites. Choose a sublist with different R bins as well as different h, by keeping a largest such sublist, at a loss at most three in size. Thus the same independent spare-bin selection works.
* In the parent and chain estimates take \(B=16D\) in place of \(4D\), so the R,X multiplicity is at most \(h'=B/z\). The mass cap per pair holds. Parent formation excludes at most \(2Nh'\) contacts per active turn when avoiding other bins of that parent. The end-list multiplicity bound is \(2Nh'\), as in [signed projection §2](SignedTripodSaving.md#2-simultaneous-classes-and-end-lists). All cited estimates there allow this bound. Thresholds, marks and the comparison between the long turns and chunk length are unchanged in order.
* The ordered corrections in (6) use the saved sublist with distinct spare R bins and distinct h positions on the one Y bin. The primary prices can be arbitrary in their allowed range.

This gives \(O(k tD v z^{-.001})\) records after the low-multiplicity test. Together with (2) and the fine bin count, these costs are \(O(|H|+k n z^{-3\cdot10^{-7}})\), sufficient for (8). This version leaves a condition on the relative distance of r to x and h. The earlier version instead allows a close visit when the open parts can be reconnected or the high proper witness is supplied.

The [finite controls](check_two_terminal_powers.py) and [receipt](check_two_terminal_powers.txt) check the three usable four-gap orderings, the mixed two-gap implications, the two available extension prices modulo odd parts and disjoint ordered changes at common residues. They do not verify the asymptotic dependencies.

## 7. The power assignments at the stopping scale

Consider [the two-power selection](two_power_prefixes.md) on records of span at least \(V_{64}\) with the stated private supports and labels of size \(O(m/V_{62})\). Use one of the chosen assignments at one tip, then the other side in a separate test. Count an assignment when its actual receiver is on A and the chosen power is at least \(V_{68}\). Use the eligible stopping domain of [the adjustable tail](adjustable_bare_tail.md#1-conclusion), discarding the bounded damage from any forbidden exterior uses or protected off-rail slots as in [exterior powers §3](exterior_power_tail.md#3-application-to-the-stopping-rail).

Set \(z=V_{69}\) and \(k=\lfloor z^{10^{-10}}\rfloor\). Up to \(o(m/V_{73})\) records, each such assignment has at least k others on the **same side of the selection**, with the same physical power, the same actual occupied receiver, and start in the same unprotected section within physical distance z. This counts companions in the original assigned family, without deleting them during the count.

Indeed an opposite-tip visit in the [first inner construction §§2–3](first_bare_rung.md#2-low-rank-cuts-out-independent-initial-pieces) can only be the retained second boundary site. Its open region was connected, and there were no edges between exterior sites in the test. Hence an arm with that visit has nonempty open pieces joined inside the private region. The later rank tests use the same separated-region construction, with the retained stub incorporated in the prefix side. This is exactly the geometric condition of §5. Equivalently it suffices to use [the connected open support of the two-end comparison](cheap_or_occupied.md#1-scope-and-result), omitting edges directly between contacts as there. The lower separation on the opposite visit follows from the logical span, with a break separating different sections. The power path itself, using whole eligible slots, has score \(O(n)\) by the cited local path bound and is tested away from the exceptional slots.

Apply (8) for one fixed power \(p=D\ge V_{68}\). Then \(z\le\sqrt D\) eventually and \(\log(2n)=z^{o(1)}\). The total loss over \(O(\log(2n))\) powers is at most
\[
   O\!\left(z^{10^{-10}}\log(2n)
       \big(z^{.0004}m/V_{62}+n z^{-10^{-9}}\big)\right)
                          =o(m/V_{73}),
\]
since \(n\le m\log^{O(1)}(2m)\). No occurrence of a label outside the eligible domain has been converted into a legitimate occupied contact by this calculation. A bank with many assignments to just one label can still meet the conclusion.

## 8. A deficit test at the stopping assignment itself

In the setting of §7 let \(L_i\) be the largest score of a proper x-to-h path on the given private support, avoiding every other A site including the opposite tip. Keep the true maximum choices on whole slots. Restrict to the occupied assignments with \(p_i\ge V_{68}\) and \(L_i\ge V_{69}^4\). No relation between these two prices is assumed.

After \(o(m/V_{73})\) losses, for each such assignment **every** proper bypass Q enclosing h strictly on an old unprotected A interval I and retaining x outside its strict interior satisfies
\[
                          w(I)-w(Q)>(2-1/z)L_i,\qquad z=V_{69}.  \tag{9}
\]
Use only bypasses within the original domain for which the score comparisons are valid, avoiding protected steps. The bypass and the arm supports need not be disjoint from one another.

Indeed fix the power p and take the subfamily violating (9), with one witness per violating assignment. On an unprotected J of score at most z, at one receiver h, there are only \(O(\log z)\) of its starts. Apply the local proof of [the individual double-deficit test §4](close_origin_projection.md#4-deficit-up-to-a-fixed-fraction-below-twice-the-arm-score) with the designated proper paths of scores \(L_i\), using threshold \(D'=z^4\), \(\theta=1/z\) and \(\delta=z\). That proof needs \(2(2\delta+4)^2<\theta D'/4\) and \(\delta<2(2\delta+4)^2\), both valid. Its proof within the cluster is independent of the later uniform range of \(\theta\) in the mixed-rim application.

For clarity on the path geometry, J misses h by the one-gap comparison. Open the rail in its linear order. If the witness I of the selected central start cuts J, exactly one of its ends lies in J and a whole side of the selected start belongs to the complement. This replaces the complementary score calculation on a circuit. All return-core comparisons drop gaps inside J or subintervals of I. The final splice uses the witness replacement and a short adjustment at that boundary. Thus these tests retain every protected step, including the artificial connector if one reads the order cyclically. In the boundary-free four-origin test the two omitted gaps are likewise unprotected. The proof uses a maximizing score only for those actual replacements.

Consequently in this violating subfamily no record has k companions on its own unprotected section within distance z for \(k=\lfloor z^{10^{-10}}\rfloor\), since the two directions cost \(O(\log z)\) together. Apply (8) to this subfamily with the **original power assignments**, not with their proper scores as prices. Summation as in §7 proves (9).

In particular this applies with \(L_i\ge p_i\) to powers with no opposite visit. For an opposite visit within \(o(p_i)\) of x or h on one unprotected section, [the reconnection estimate](clustered_power_projection.md#9-an-opposite-tip-at-arbitrary-distance) gives \(L_i\ge (1-o(1))p_i\) when the open parts join. In these cases no unprotected interval of score less than \((2-o(1))p_i\) enclosing h and retaining x can have a proper eligible bypass, with the error given by (9) and the reconnection loss. A power through a far opposite tip can have a much smaller proper score, and (9) still uses \(L_i\) in that case.

## 9. A local cut at the receiver

Fix a surviving assignment of §8. Let J be any unprotected rail interval containing h strictly and of score at most \((2-1/z)L_i\), with x outside its strict interior. Form the graph using J and all the eligible off-rail material of the domain, deleting all other rail sites. Keep only edges and slots permissible in these proper return tests. In particular neither boundary exclusions nor internals of protected slots are thereby made available.

In this graph **h separates the two sides of J**. A path avoiding h between them would have consecutive rail visits on different sides of h. Between those visits is a proper bypass of positive score with an old interval contained in J. Its deficit is strictly less than \((2-1/z)L_i\), contradicting (9). In this argument one may equivalently work with the logical graph of whole eligible slots.

For instance take each side of J to have score at most \((1-1/(2z))L_i\), truncating at breaks. Such a J necessarily misses x by the proper arm comparison. Thus all the way to this radius, no single eligible off-rail component can have attachments to both sides of the occupied receiver. The separation need not persist upon restoring the omitted rail sites. This is a geometric restriction on the actual occupied assignments, independent of how often the same label is used elsewhere.
