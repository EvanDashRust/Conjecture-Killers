# The three-scale cut, long ears and short crossing reduction under raw V

Use one genuine ordinary root Y of order below the one-defect minimum N. Assume raw (V) on every ordinary comparison of **strictly smaller order** than Y, including the needed comparisons arising from successful folds. Raw (V) means an interval \([l,2l+1]\) on actual simple through paths. Make no test at Y. Write M for the largest logical circumference in its genuine derivation and take the attaining opening with a simple logical cycle C of length M. Write \(L=\lceil\log_2(2M)\rceil,\ \lambda=\log_2 L\).

This note gives the V versions of the [three-scale cut](three_scale_cut.md), [all long ears](all_long_ears.md), [short reduction](short_crossing_reduction.md) with [paid two-step prefix](paid_two_prefix.md), and [paid six-step exclusion](paid_six.md). The remaining direct and tripod layout arguments are separate. These conclusions use the following V inputs, stated explicitly so each transfer can be checked against the exact scope of the corresponding input.

* The [V price estimate](v_only_prices.md) gives \(\log_2(2+p)=O(L^2)\) on all slots, root through prices and physical simple paths.
* Use [V strands](v_strands.md) and the [V marked law](v_marked_law.md#the-bare-return-argument), including the bounded bare return patch when \(hL^4=o(r)\) and all but \(o(r)\) sites have core degree at least two.
* In the physical one-apex count and the disjoint-chamber version use the V extensions at \(L'=L^3\), which dominates the price exponent bound for large M. The forms needed are stated below. Only the original nonapex menus are used in a through path.

## The interval and circuit data

Each nonbare logical edge has an interval with unit variation, signed cost at most one, and low at least two. Here the signed cost of \([a,b]\) is \(2a-b\). Indeed in a genuine slot containing q V-passing bodies and \(j\le q+1\) ordinary joins the cost is at most \(j-q\). A raw low one would force a physical square by combining lengths one and three. A bare unit itself costs one in this convention. Thus a logical path of r steps permits a true interval of signed cost at most r. This does not bound its low by r.

The [circuit price trim](route_trim.md#price-sums-charged-to-an-actual-interval-test) now omits \(O(L^4)\) edges before bounding the remaining sum by O(j) on every j-edge simple logical cycle. In the proof of (2) there the untouched terms each have excess at least \(-1\), exactly what is needed with \(A=(1+\gamma)j\) on a circuit. Every other term has the same true slot margin, signed count and adjacent pair. Use the V price bound in the dyadic shell count. This does not invoke the open-root-path form of that proof.

The [circuit tile cut](circuit_tile_cut.md#the-cut-inequality) with maximum tile length B has error \(O(BL^4)\). Its damaged margin is unchanged. To obtain a unit step on a good tile, a nonbare slot anywhere on a through route again suffices. With none, use bare embedded loss on the genuine bare core. Off-core pieces with lost incidence are charged to omitted stars as before. The tile maximum has logarithm \(O(L^2)\) by actual physical realizability. All unselected edges contribute signed cost at most one in equation (5) there. The summation therefore has the stated error. The [weak bin bound](weak_bins.md) likewise uses only signed cost at most one per edge and a unit change on an indicated nonbare ear. In the large-price and red-bin tests the three lengths making up each bound on the signed cost are still bounded by their number of logical steps. For the adjustable test the auxiliary two choices \(p,p+1\) still exist. No all-bare path not admitting those choices is counted by this argument.

At each complete physical fold, tests on disjoint supports outside h labels lose \(O(hL^2)\) failures. Use the [projection argument](simultaneous_apices.md#joint-projection-budget) on true power paths of length at least two. Every test in this note omits at least two actual sites of Y before adding at most one new apex. The same argument counts genuine power openings after one price per path has been selected. For a successful single-joint comparison use a unit or an interval with signed cost at most one. The original [chain proof](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core) now has k ordinary blocks and at most \(k+1\) unit edges including both possible leads. Its actual nonunit offer can be restricted to \([a,2a-1]\), \(a\ge2\). Keep the full interval with the sign and low restrictions of V strands whenever applying its marked tests.

## Stations and three scales

Keep the parameters of [the station estimate](station_apertures.md), in particular
\[
       X=\lceil2^{\lambda^{5/2}}\rceil,\qquad
       U=\lceil2^{\lambda^6}\rceil,\qquad
       W=\lceil2^{\lambda^8}\rceil.
\]
For the vertex-disjoint physical tile graphs the required simultaneous-apex estimates are
\[
 \sum_i p_i\le 2^{O(\lambda^2)}
             \left(h+1+\sum_i(q_i+d_i+1)\right),\qquad
 \sum_{i:\,\mathrm{bad}} p_i
             \le L^{O(1)}\left(h+1+\sum_{i:\,\mathrm{bad}}(d_i+1)\right).
\]
Here \(p_i\) is the longest true through price, \(q_i=|3R_i-R_i|-1\) on the actual through menu, and bad means that the difference gcd is neither one nor two. Use these on any subcollection, allowing a physical rail site which is also a label to be an internal exception as in [simultaneous apices](simultaneous_apices.md). We need no estimate per label occurrence. These bounds suffice because \(2^{O(\lambda^2)}\le X^{1/10}\) eventually. The total exception count \(O(M/X)\) is unchanged. Thus all but \(o(M/T)\) stations have the full data (1) of the station estimate, where T is its dyadic tile length. The extra trim exceptions cost \(O(L^4)\) stations. The packet needs \(O(X^{1/5}\log^2(2p_i))\) terms, still \(o(X/\log X)\) with \(\log p_i=O(L^2)\).

All the other losses in that proof tolerate \(L^4\) breaks and \(O(|Z|L^2)\) openings. In particular with \(T<2dX,\ |Z|=O(M/(dW))\), the expressions
\[
                 T U (|Z|L^2+L^4),\qquad
                 T X^6(|Z|L^2+L^4)
\]
are \(o(M)\). The four-position, parity, scaled floor and final price tests in the station proof require only the stated signed bound \(10d\) and actual interval choices. Consequently the count of distinct starts remains \(o(M)\).

Use the [three-scale proof](three_scale_cut.md) with these stations. For a successful hanging fold both different true exits are still required by the three-neighbor condition. Both in \(S_2\) give a signed-cost-one arm at most, so prepending the original \(2d_1\) approach gives a valid station. The case of an entry reaching the \(S_3\) label via at most \(d_2\) steps from the joint still costs at most \(2d_1+d_2\). The longer off-cycle alternatives use (3) there only on the logical length and availability of an adjustable path. That proof uses the V form of weak bins established above. Its scale and multiplicity counts use logarithms of M since all approach lengths at repeated labels are bounded by M in logical steps. Markers and the sparse sites remain individual degree exceptions in the final tiling. The failed comparisons cost \(O(|S_1|L^2)=o(M)\) joints and \(BL^4=o(M)\) at \(B=\lceil d_3\sqrt W\rceil\). Hence
\[
          \max\{p(a_1),a_1 p(a_2),a_2 p(a_3)\}
                              \gtrsim M/(WL)
\]
for the same scales as [the original conclusion](three_scale_cut.md#packing-conclusion). The L in the denominator comes from the number of binary separations of **logical** terminal names. It is unchanged.

## Long ears

In [long ear windows](long_ear_windows.md) keep \(D\ge 2^{\lambda^6}\), \(B=\lfloor\sqrt D/32\rfloor\) and \(Y_*=\lceil2^{\lambda^4}\rceil\). The heavy-pair extraction, separation of centers and three-fan argument use only actual topology and logical lengths. The label set S still satisfies \(|S|=O(M/D+pL)\) for \(p=O(M/B)\) windows. Use \(O(|S|L^2)\) failed folds and \(O(M/B+L^4)\) records lost in the same-side trim. The maximum physical price u of a proper passage is at least D and has logarithm \(O(L^2)\). The passage comparison for any prescribed opposite pair is unchanged. It uses the actual upper bound B for physical same-side passages, and no slot chosen alternative can be forced through a deleted label.

In the physical nonapex graph of a successful fold use the single-apex V count with at most \(2B+2\) exceptional feet. It suffices that
\[
       |3R-R|\ge \max R/2^{O(\lambda^2)} - L^{O(1)}(2B+3),
                 \qquad \gcd(R-R)\in\{1,2\}
          \quad\text{when }\max R\ge D/2.
\]
The gcd follows in the required range from the V difference rule with a fixed linear exception allowance. The single-joint arm estimate above gives cost at most \(2u+1\) from a prescribed foot, as the initial prefix lies on proper passages and the last joint supplies signed cost at most one. This is enough for the actual end-arm weave, which uses the signed bound without assuming negative sign. In particular the count parameter \(F=\lceil2^{\lambda^{5/2}}\rceil\) and packet size \(s=\lceil2^{\lambda^3}\rceil\) still suffice. At most \(O(L^2)\) u classes are needed. The total bound becomes
\[
 O\left(M/B+|S|L^2+L^4+
     L^2 s (p+|S|+L^4+M/D+|S|L^2)\right)
                         =O((M/B)L Y_*).
\]
This proves exactly the same heavy bound. Weak bins on the light pairs then gives \(O(MD^{-2/9}L^{14/3})\) using the number of logical bins.

### All lengths, including bare paths

For a fixed bounded bare menu the [second adjustable estimate](all_long_ears.md#two-kinds-of-adjustable-alternatives) now uses \(O(M/D'+L^4)\) physical bins after trimming. With dyadic \(D'\le M\) the resulting count of adjustable ears at prices at least Q is \(O_K(M Q^{-2/9} L^{26/3})\), where K is the fixed menu bound.

Suppose a positive fraction of \(M D^{-2/9} L^{18}\) disjoint ears exist on a common scale \([D,2D)\) with \(D\ge 2^{\lambda^7}/2\). After the first adjustable loss write k for the remaining count. Use the two [return-core cuts](all_long_ears.md#start-with-a-contrary-scale) with
\[
                            Q=\lfloor D/L^8\rfloor .
\]
The physical cutoff Q is also used on bare logical lengths, which are equal. Both auxiliary matchings now satisfy
\[
         t=O_K(DM Q^{-2/9}L^{26/3})
               =O_K(kD L^{-68/9}),
       \qquad 26/3+16/9-18=-68/9 .
\]
Taking \(O_K(t)\) deleted sites from those matchings and \(O(M+kQ)\) for C and the original tails gives \(h=O_K(kD/L^7)\). The remaining bare core still has order \(r\ge kD/2\), with at most \(2k+2h\) low sites. For K tending to infinity sufficiently slowly, \(hL^4=o(r)\) and \(2k+2h=o(r)\), contrary to the V bare return patch. This uses the original nonbare or bounded-menu alternatives on genuine simultaneous supports, including the additional-contact choice of the patch proof. Hence for \(R\ge2^{\lambda^7}\) the total count of a vertex-disjoint family of ears of logical length at least R is
\[
                             O(MR^{-2/9}L^{18}).                \tag{1}
\]
This stronger logarithmic allowance is harmless in the [three separated scales](absolute_circumference.md#a-forced-bank-at-separated-scales). With \(f=\lceil(WL a_{i-1})^{10}\rceil\), equation (1) costs \(o(M/(WL a_{i-1}))\) records. Thus the original input to the short reduction persists.

## The first compulsory vertex and the actual prices to H

Use the [short crossing reduction](short_crossing_reduction.md), including [the earlier first test](paid_two_prefix.md). Keep its large separations. The first opportunity test is topological. On a surviving private side any nonbare through route still supplies an adjustable path with a unit difference. If all through routes are bare, take the same true full fold. At each fixed stage at most \(O(|H|L^2)\) private tests fail. This is negligible with every stated label budget. A nontrivial prefix has a connected interior with at least one contact to H, using the original three-neighbor comparison, exactly as in the original proof.

For the successful folds keep the actual V arms. Their interval at an internal bivalent is a unit or an interval \([b,2b-\sigma]\), \(\sigma\le1\), \(b\ge2\) when nonunit, with the low restrictions of [V strands](v_strands.md#data-and-results). They satisfy all the marked tests on the actual bare prefix core, since each such test can use the two arms in the successful comparison. In particular the zero-exception V result gives a path of at most three edges for a rigid prefix. There is no assertion here that adjacent arms on this path must be bare.

The signed-cost argument in the adjustable prefix case is unchanged. An interior joint with an available arm to H lies on a through path, and preceding the arm with either part of this path and the appropriate original suffix costs at most \(p+f+1\) in signed cost, where p is the longest prefix through price. Both contacts therefore have the indicated accesses in alternative 4.

The subsequent position tests can still be used in the presence of an arm at a prefix bivalent. For the two-step distinguished arm the selected first internal site x is removed in the rank test's red prefix. The whole old arm at x is either on a direct slot to H or in an attachment meeting the rest only at x and H. It cannot be used by the new outward paths. For a three-step prefix the same assertion holds for **both** internal sites, since both are deleted in that rank test and H is absent. Restoring the prescribed initial steps and any blue ear tails uses no open attachment interior. The old accesses thus remain disjoint outside H across the selected records. These arguments use precisely the [old-side privacy](paid_two_prefix.md#an-earlier-first-cut), even if some H site has unbounded degree.

### Paying the individual endpoints

All indicated logical through routes have length at most \(F^{10}\) after an \(o(M/F)\) loss by (1) of this note. Here \(F\ge f^2\). This applies to the selected longest adjustable prefix plus its original suffix, as well as to the designated routes on tripods. We retain the separation exponent 500 on the label count for the two-step distinguished arm and 100 for alternatives 3 and 4. We only use an arm as an endpoint choice on a record whose other routes are not in use.

* For a two-step tripod with distinguished contact t and first site x, or a two-edge bare path with internal site x, the actual x access is a unit or includes \([b,2b-1]\) with \(b\ge2\). From t the offered price is two or the whole \([b+1,2b]\), which contains an even integer. In the two-edge case this works from either end. For a two-step tripod no even price at a contact other than t is required. The low can be increased by at most one for the required even price. The actual endpoint is whichever label offers that selected price.
* For the length-three path or tripod let \(x_1,x_2\) be the first two sites after t. If both have unit arms to H, the two prices at t are 2,3, and the other contacts have the two consecutive prices of [the original argument](paid_six.md). If one arm is nonunit, use it at **all** contacts as alternative endpoint tests. The path from a given contact along the bare record to that internal site meets no other contact. Append its \([b,2b-1]\) interval, of width at least one. Thus at every contact there are two consecutive prices to genuine labels. Their size is addressed next. A single weak arm may be reused in these distinct tests but never within a simultaneous layout.

Each needed interval has signed cost at most \(3F^{10}\). In particular a particular attachment arm used at a different contact costs at most one plus the length of its route there. In the unit-unit case the consecutive pair also fits this bound. Use [the four-position low test](short_crossing_reduction.md#final-thinning) separately at each of the at most three contacts. Its estimate becomes
\[
        O\left((M/F^{20}+|H|+L^4)(F^{12}+F^8)
                             + |H|L^2 F^{20}\right)=o(M/F).
\]
It permits a label depending on the arm price, since each successful window uses a single real pair. After discarding exceptional records every low is at most \(4F^{20}\). Use the chosen even price at most \(4F^{20}+1\) where needed, or the low and its successor at ordinary three-step accesses. In particular these prices are below \(F^{21}\).

The two-step tripod now supplies exactly the payment at the distinguished contact required in [ordered tripod windows](OrderedTripodWindows.md#two-step-distinguished-arm). For the length-two paths and adjustable through menus use [the paid passage argument](paid_passage.md#the-paid-two-contact-alternatives). The openings count there changes to \(O(|H|L^2)\) and the number of rail exceptions to \(O(L^4)\). At its \(Z=\lceil 2^{(\log_2 F)^4}\rceil\) these are negligible in all the list losses by the stronger exponent 100. The menu and progression arguments themselves use only the bare through paths, the actual endpoint prices and the independent physical rail transits. No interval of signed cost zero at x is needed.

## Consecutive prices in place of the two unit arms in alternative 3

Use [the paid-six proof](paid_six.md), with the two changes below. Its B and U scales, contact separation and power-of-four ratio remain the same. Cutting at \(O(L^4)\) exceptional edges still gives \(O(M/B)\) bins and \(O(M/U)\) larger intervals. The endpoint sets are the actual H above. Label counts \(O(|H|L^2)\) are negligible against \(M/(BFU)\), including at the larger scale \(U=2^{\lceil(\log_2 F)^{10}\rceil}\). All of these assertions use \(|H|\le M/2^{(\log_2 F)^{100}}\).

1. In [the light-pair proof](paid_six_light.md) use an endpoint pair \(b,b+1\) on **either** type of record, \(b\le F^{21}\). Keep a common vector of three bare pair prices and common b at I, now losing at most \(O(F^{51})\) classes. After the same colors there are at least \(M/F^{54}\) records in the contrary family, still much more than \(nh z^{.999}\) in that proof since \(z\ge F^{100000}\) and \(nB=O(M)\). Both end arms can be used at the same price b or both at \(b+1\). Their total contribution to the residue can shift by two, just as before. The resulting chain count \(\Omega(nz^{-.127})\) exceeds \(O(|H|L^2)\) because \(nB\ge M/F^{54}\). All incidences and turns on actual bare links in the correction remain unchanged.
2. For [the repeated-bin closures](paid_six.md#serial-closure-to-real-labels) the single-rail price identities still give six. At a reserved t position choose one of its two consecutive prices \(a_i\le F^{21}\) not divisible by three. Let \(P_i\) be cumulative baselines at the grouped boundaries. Keep one common class of \(a_i\bmod3\) and \(P_i+a_i\bmod6\). Then for \(i<j\) in this class the actual prices
\[
                       P_j-P_i+a_i+a_j+6[0,j-i]_{\mathbb Z}
\]
have common residue \(2a_i\bmod6\), either two or four. In the paired-bin refinement take \(Q=\lceil F^{21}\rceil\). Test powers with odd exponent for residue two and even exponent for residue four. Choose the initial dyadic coordinate bound so its half is in the prescribed class. Thereafter the same odd-exponent fine partition parameter preserves that exponent parity. The choice still has logarithm \(O(\log B)\), and \((\log B)^2=o(\log U)\). Thus a real power is obtained as before.

This completes the V transfer through the stated short alternatives and the paid closures 3 and 4. In alternatives 1 and 2 the remaining task is to apply the V versions of the active and bare tripod window arguments. The present proof does not infer a bare logical square exclusion from a signed-cost-one nonbare edge.

The [finite checks](check_v_crossing_transfer.py) exercise the access intervals, their differing endpoint roles, the alternating power residues and the enlarged logarithmic losses. See [the receipt](check_v_crossing_transfer.txt). The graph conclusions here are written implications of the stated V inputs. The checks are separate.
