# Single-price arms of bounded length to long external paths

2 January 2027 UTC. This removes the two-choice condition of [the activated donor density lemma](expander_donor_density.md) for arms of **fixed bounded** price. Direct edges qualify. A bounded residue adjustment is made once on the cycle. Middle positions give a small divisor after taking repeated differences of the two-turn identity. At the final panels use five successive contacts on a donor, obtaining one nonzero change and a small divisor even if two successive contacts alone would have changed no length.

## 1. Statement

Use the simple dyadic-free ambient X with the bounded-reserve and asymmetric edit hypotheses of [the signed interval test](shared_positive_windows.md#1-statement) and the arithmetic inputs of [the donor calculation](expander_donor_panels.md#1-statement). Fix \(0<a,c\le1\), \(0<\sigma\le a/10\), and integer \(r\ge1\). There exists a fixed \(\delta>0\) such that the following configuration is impossible at sufficiently large orders n.

* A simple cycle of length \(m\ge n^a\) has at least cm different starts of real arms of price through r.
* The arms end at sites of at most \(m n^{-\sigma}\) disjoint external donor paths of total order at most \(m n^\delta\). Every donor is off the whole cycle. No landing site receives more than \(m n^{-\sigma}\) arms.
* One arm per start suffices. Arm interiors are mutually disjoint, avoiding the donors and the cycle. Only the landing sites can repeat. No further avoidance of ambient edges is needed.

Take a common price \(d\in[1,r]\) on a fraction at least \(1/r\), writing \(c_0=c/r\). We work with that one price. No private unit choice in any arm or donor is used.

## 2. A bounded divisor in the labeled integer argument

Use the [integer batches](colored_savings.md#1-an-arithmetic-statement) with parameter p tending to infinity, integer saved-length cap W, and target T with
\[
                 p^{101}<T/W<p^{109999},\qquad
                            \ln W=O(\ln p).
\]
Suppose at every step, after any exclusion of at most \(p^{300000}\) labels, the remaining offers V contain zero with no label and satisfy
\[
               1\le \gcd V\le g,\qquad |3(V-V)|\ge W p^{-8},    \tag{1}
\]
where g is fixed. One offer uses at most two labels. Suppose at least \((T/W)p^{15}\) steps are available. Then some **bounded adjustment fixed by one residue choice** suffices. Specifically for some \(1\le d_0\le g\), every target \(T+u\) divisible by \(d_0\) with \(|u|\le C_g\) is available without using a label twice, for any fixed allowance \(C_g\).

At each step begin with no exclusions. Whenever some further at most \(p^{299999}\) exclusions increase that step's gcd, impose them. Each strict increase is to a multiple, so this happens at most \(\log_2 g\) times. All these exceptional lists are **local prohibitions**, not reserved labels. They use less than the allowed \(p^{300000}\) even including a further test. Now the remaining gcd stays fixed after any additional list of at most \(p^{299999}\) labels. Keep a common gcd class \(d_0\) of at least a \(1/g\) fraction of the steps and divide V by \(d_0\), using the floor of \(W/d_0\) for the cap. We apply this only with W growing polynomially in p. The normalized target-to-cap ratio lies within the conditions of [the modular and integer tests](colored_savings.md#2-the-modular-reserve), and the required number of steps is available.

The unit in that proof was needed to generate the whole cyclic group. Here the normalized savings still have gcd one under every additional exclusion used in the proof. Thus \(3(V-V)\) after normalization generates that group for every modulus through the new cap, and its cardinality bound is unchanged. The same translation argument gives the same small Cayley diameter and the three modular and three integer batches go through. All actually used exclusion lists fit the remaining allowance: the preassigned lists have size at most \(p^{250000}\) and the additional popular-label costs are smaller fixed powers. Multiplying back proves the stated result.

## 3. Middle positions with fixed-price arms

Use a current cycle of length M and density at least \(c_0\), and scales
\[
 \begin{gathered}
      p=M^\xi,\quad 0<\xi<10^{-10},\qquad
      \text{donor order}\le Mp,\qquad
      \#\text{donors}\le M/p^{500001},\\
      \text{arms per site}\le M/p^{10^9},\qquad
      G_j=\lceil M/p^j\rceil .
 \end{gathered}
\]
Split donors into consecutive blocks through \(\lceil p^{510000}\rceil\) sites, used as labels. There are at most \(M/p^{500000}\) labels, and at most \(M/p^{10^8}\) arms per label, at large M. A turn at a label uses the two actual arms and the unique portion of their donor block joining their landings, allowing identical landings. Its cost is at most \(p^{510001}\).

Fix
\[
        \zeta=c_0/100,\qquad \rho=\zeta/10^6,\qquad
                      g\ge \max(2r,\lceil 1000/\rho\rceil).
\]
Use [one bounded reserve](shared_edit_reserve.md#2-keeping-the-correction-until-the-final-cycle) of g consecutive prices, with at most p new edges on its installation and relative loss at most \(1/100\). Preserve its designated edge at all later edits. Take D the greatest dyadic through \(4M/5\), and the first stop at \(D+(2G_{50},3G_{50}]\). As in [the edit calculation](expander_donor_panels.md#2-one-label-per-block), the total new edges are \(O(p^{151})\), even including initial activation. Delete arms with interiors hit by an added site and all arms on donor blocks touched by an added site. Also drop arms starting at an endpoint of any inserted edge. When using the stops clear the entire bounded reserve and its two contacts of arm and block hits. These costs are \(o(M/p^3)\). A site still present at the first stop is counted only if its start and arm are available.

We claim that fewer than \(\zeta M\) arms remain there. Suppose otherwise. Use the [successive middle test](mixed_savings.md#3-the-successive-middle-tests) with panel widths \(W_t\sim M/p^{1000+t}\), through \(t=100000\), with \(\lceil p\rceil\) subpanels at each division. We may discard the initial \(O_g(1)\) panels touched by the reserve on this cycle, losing \(o(M)\) starts. The ordinary remainders and division points also cost \(o(M)\). A middle position has its block name represented on an earlier and on a later subpanel of the same current panel.

If there are at least \(\rho M\) middle positions at a level, at least \(\rho M/(2W_t)\) full panels each have \(\rho W_t/2\) or more. Work in any such panel, even after any deletion of at most \(p^{300000}\) labels. This deletion costs \(o(W_t)\) positions and does not change the middle property at any remaining label. Some subpanel therefore has at least \(\rho W_t/(8p)\) middle positions. Retain just the ones farther than \(10p^{510001}+10\) from its ends.

Take the first retained position j and the later retained k with \(k-j>10p^{510001}\) and a **different** label from j. The cap on one label and the price margins leave at least \(\rho W_t/(20p)\) choices of k. For each, take an earlier i at the label of k and a later l at that of j. The two single turns and the true reversal have positive savings, as in [the two-turn proof](expander_donor_panels.md#3-a-turn-whose-price-depends-on-both-positions). For their two actual prices x,y, these savings are
\[
               k-i-x,\quad l-j-y,\quad j-i+l-k-x-y .
\]
The sum of the first two less the third gives \(2(k-j)\). Thus the nonnegative savings menu V using at most two labels, including zero, has \(|3(V-V)|\ge W_t p^{-8}\). Also two different qualifying k are at distance at most \(100/\rho\), since they are in a single subpanel of width at most \(W_t/p\). It follows that \(\gcd V\) divides a positive integer at most \(200/\rho\). These are arithmetic tests on separate physical options.

This proves (1) after every allowed deletion. At target T equal to the first stop excess over D, we have \(T/W_t\asymp p^{950+t}\), well inside §2, and the number of good panels exceeds \((T/W_t)p^{15}\). Section 2 gives a common divisor and the required multiple after selecting a correction in the reserve. The choices use each label at most once, have distinct starting positions on disjoint panel interiors, and avoid the entire reserve. Hence a genuine cycle has price D, impossible.

Thus remove at most \(\rho M\) middle positions per level. At least \(\zeta M/2\) arms remain at the end. Each label occurs in at most \(2^{100000}\lceil M/W_0\rceil\le p^{1001}\) final panels. This argument needed positive density at the **first** stop, in place of the smaller cutoff that works when each arm already carries two prices.

## 4. Two final stops and five contacts

From the same first stop continue independently to the two stops with differences from D of opposite signs and absolute values between \(2G_{3000}\) and \(3G_{3000}\), using the [two-sided calculation](expander_donor_panels.md#4-prepare-both-directions-before-choosing-the-sign). In the downward continuation stop at first price at most \(D-2G_{3000}\). Each continuation has \(O(p^{9001})\) new edges and drops \(O(M/p^{50})\) edges in all. Retain whole final panels surviving both edits and clear all additional arm, donor-block and reserve collisions in either test. Partial panels cost at most
\[
                  O(p^{9001}M/p^{101000})=o(M).
\]
The other charges are \(o(M)\) by the per-block bound and fixed reserve order. A reserve crossing on either new cycle still has its own options. Choose one final panel per label carrying the most remaining starts for that label. There are at least \(M/p^{1002}\) starts after this choice.

There are two cases, partitioning by the number of arrivals at the **actual** donor sites. Use a class with at least half the retained starts.

**Sites with more than p arrivals.** Use just these sites as separate hubs in their assigned panels. At a hub the maps \(i\mapsto i\pm d\) are each injective. By [the signed star count](../../astra63/signed_star_count.md#1-statement) the ordinary end-to-end panel menus have total excess at least a fixed fraction of this class's count, since the number of hubs is at most the count divided by p. Each panel with a retained hub has at least three arrivals there. The three single-pair changes on them give \(2d\) by taking the two consecutive turns minus the outside turn, with the opposite sign if using savings. Thus the entire menu in that panel has positive difference gcd dividing \(2d\). Use all paths in the panel and these arms as the menu. The width is \(O_r(W_{100000})\) per panel by the number of arms there.

**Sites with at most p arrivals.** Take one arm per such site, losing at most a factor p. Group their landings consecutively in fives within each assigned donor block, losing fewer than five per block. The sum of all resulting donor spans is at most \(Mp\). Drop groups whose span plus \(2d\) exceeds \(p^{1200}\), losing \(O(Mp^{-1199})\) groups. At least \(M/p^{1004}\) groups remain. Work within the panel that owns each group, allowing the donor segment spanning it. Different groups' segments are disjoint.

Among five sites in increasing order of starts, three have monotone landing coordinates. A turn between starts i,j in that triple has price \(2d+|s_i-s_j|\), where s gives the donor coordinate. Taking differences of the three single substitutions in the panel, the consecutive donor movements add to the full one. Thus twice d belongs to the group generated by the changes. At least one single choice has nonzero change. This also works on a reversed panel. For the price count retain one such nonzero ear per group. These ears have disjoint interiors, different tips and at most \(p^{1200}\) different prices. By [the short-change count](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) the aggregate excess of the ordinary panel menus is at least \(M/p^{2300}\). Use the **full** menus with the five arms and their segment of donor at every retained group for the gcd assertion. These include all paths used in the count. Their supports are private across panels. The width at one panel is at most \(O_r(W_{100000}p^{1200})\). In total all widths sum to \(O_r(Mp)\) by the disjoint donor portions and one arm per original site.

In either case retain a class with common divisor \(d_0\mid2d\) supplying total excess \(K\gtrsim_r M/p^{2300}\). The total width W is between K and \(O_r(Mp)\). After normalizing the individual differences by \(d_0\), the endpoint losses on multiplication back in [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) are at most
\[
          O_r(W_{100000}p^{1200}W/K)=o(G_{3000}).
\]
The old panel portions were identical in price on both cycles, up to reversal. Translate the sums back to changes from those portions. Their extreme values are \(-a',b'\) with \(a',b'\ge0\) and \(a'+b'=W\gg G_{3000}\). If \(a'>4G_{3000}\), choose the upper stop, otherwise choose the lower one. The required change has magnitude between \(2G_{3000}\) and \(3G_{3000}\). A correction of size bounded in g in the preserved network makes the remaining change divisible by \(d_0\), strictly inside the attained region. All options are available on that **one** chosen cycle. This again gives D, proving the first-stop claim.

## 5. Returning to the initial density

Use the [cycle transfer](expander_donor_density.md#3-accounting-for-missing-starts-with-separately-lifted-cycles) with starting density \(c_0\). Include the first reserve installation as one of the changes. Across the first-stop chain there are \(O(p^{151})\) inserted edges. Simple cycles in the successive symmetric differences have total length at most \(0.61M\). A start missing at the first stop can be assigned to one such simple cycle at its first disappearance. Removed donor blocks and open arms have been cleared against **every** added vertex, so its arm still works there. This handles a direct edge with no internal site. The donor tip itself stays outside that cycle.

After discarding members shorter than \(M/p^{154}\), the surviving assignments account for at least \((c'-\zeta-o(1))M\) positions if the current density is \(c'\ge c_0\). Some new cycle has density at least \(1.5c'\), since \(\zeta=c_0/100\). Its order lies between \(M/p^{154}\) and M. Keep only contiguous remaining donor segments after deleting the touched blocks of the first-stop chain, giving \(O(p^{151})\) new fragments. The two further continuations were used only to prove the first-stop bound.

Choose J with \(c_0(1.5)^J>1\). For the successive stages use
\[
          \xi_J=\sigma/10^{12},\qquad
          \xi_j=(a/10^4)\xi_{j+1},\qquad \delta=a\xi_0/10.
\]
The [same inequalities](expander_donor_density.md#4-parameters-for-the-iteration) hold. The order stays above \(n^{a/2}\), the original volume fits the new \(Mp\), and the added donor count and original per-site cap still satisfy §3. The fixed r and g are absorbed at all these fixed powers. Eventually the density would exceed one, proving §1.

[Finite tests](shared_plain_donors_check.py) and [receipt](shared_plain_donors_check.txt) cover bounded divisors after extra exclusions, five-contact choices, the reversal identity and the price exponents. They check the changes to the input estimates.
