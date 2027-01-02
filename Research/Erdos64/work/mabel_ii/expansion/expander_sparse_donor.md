# One short single-price arm in every subpower interval

2 January 2027 UTC. This extends [the bounded-arm comparison](shared_plain_donors.md). The starts can be sparse, each arm can have one arbitrary subpower price, and no signed-sum assumption at the arm or panel is needed. We charge the actual length around each start. One [small interval support](expander_reserve.md) pays the whole arithmetic correction, including when its divisor grows.

## 1. Statement

Use X and the input hypotheses of [the reserve-window theorem](expander_reserve_windows.md), and the finite arithmetic and price-count inputs of [the donor argument](shared_plain_donors.md). Take a simple cycle or path of length \(m\ge n^a\), with fixed \(0<a\le1\). Mark starts with pairwise edge-disjoint intervals, each of positive length at most \(s=n^{o(1)}\), one different start belonging to each corresponding closed interval. The **weight** of the start is that interval's edge count. Assume total weight at least cm for fixed \(0<c\le1\).

At each start use one simple arm of price at most \(r=n^{o(1)}\) to a site of a simple external donor path. Allow singleton donors. These paths are vertex-disjoint from one another and the reference cycle or path. Arm interiors avoid each other, the entire reference and all donors. Only the final sites can repeat.

For fixed \(0<\sigma\le a/10\) there is a fixed \(\delta>0\) for which this is impossible at large orders if
\[
 \#\{\text{donors}\}\le m n^{-\sigma},\qquad
 \text{total donor order}\le m n^\delta,\qquad
 \max_v\#\{\text{arms ending at }v\}\le m n^{-\sigma}.             \tag{1}
\]

In particular if every \(s=n^{o(1)}\) consecutive reference positions include a start, take successive disjoint groups of s positions and use a full weight interval at each, dropping end remainders and spacing groups by one site if needed. One can take \(c=1/4\), using length one intervals at distinct starts also for \(s=1\). For a formula valid uniformly in s use \(2s\) consecutive edges per group, one start in its first s positions and weight \(2s\).

## 2. A weighted stage

Use a cycle first. Set
\[
       \zeta=c/100,\qquad \rho=\zeta/(10^6s),\qquad
       h=\left\lceil 10^4(1+r+1/\rho)\right\rceil .
\]
Take one h-reserve K of subpower order. Install it as in [the exterior-portion selection](expander_reserve_windows.md#2-installing-a-formal-edge-on-an-exterior-portion), using **weighted intervals** instead of variable windows. Use the same installation anew on every current genuine cycle of length \(M_0\), weighted density \(c'\ge c\). Retain a synthetic cycle of length M between \(M_0/p_0\) and \(M_0+n^{o(1)}\), for any \(p_0=M_0^{a\xi/10}\) at the fixed tiny exponent for this stage. Indeed there are only subpower many portions, and shorter portions cost \(o(M_0)\). There are at most two weighted intervals per covered vertex. Drop intervals meeting K or the approaches, arms whose interiors are hit, and arms landing at any hit donor site. Split the donors by deleting those sites. These costs are \(o(M_0)\) in weight by the per-site cap verified in §5 and the subpower bound on weights. The retained density is at least \(c'-o(1)\).

Use \(p=M^\xi\) with the following margins, checked below:
\[
 \xi<10^{-10},\qquad \text{donor order}\le Mp,\qquad
 \#\{\text{donors}\}\le M/p^{500001},\qquad
 \text{arms per site}\le M/p^{10^9}.
\]
Here every subpower cost in n is \(p^{o(1)}\). Split the donors into blocks of at most \(\lceil p^{510000}\rceil\) consecutive sites, one label per block. There are at most \(M/p^{500000}\) labels, at most \(M/p^{10^8}\) starts per label and a turn between two starts with the same label costs at most \(p^{510001}\). Use the actual donor segment joining their two landings, possibly trivial.

Edit only in the synthetic component of the preceding proof, retaining both marker edges. Let D be the greatest dyadic through \(4M/5\), and \(G_j=\lceil M/p^j\rceil\). Make the first stop at \(D+(2G_{50},3G_{50}]\). By [the edit estimates](expander_donor_panels.md#2-one-label-per-block) the total inserted edge count is \(O(p^{151})\). Delete every weighted interval meeting any inserted edge endpoint and any start hit on its open arm or its label block by these sites. This costs
\[
                 O\big(s p^{151}(1+M/p^{10^8})\big)
                              =o(M/p^3)
\]
in weight. Undiscarded intervals stay whole until their first loss. We claim that fewer than \(\zeta M\) weight in them survives at the first stop. Otherwise the number of surviving different starts is at least \(\zeta M/s\). All their true arms miss K and their assigned donors are still usable, even when an edit reversed the order of starts.

## 3. Middle positions and a varying divisor

Follow [the middle test](shared_plain_donors.md#3-middle-positions-with-fixed-price-arms) with the new \(\rho=p^{-o(1)}\). Cut at the marker. Use panels of width \(W_0=\lfloor M/p^{1000}\rfloor\), refined 100000 times into \(\lceil p\rceil\) subpanels, \(W_t\sim M/p^{1000+t}\). Drop incomplete parts, division points and marker panels. This costs \(o(M/p^3)\) starts. At a level a middle start has its label in an earlier and a later subpanel of the same panel. If at least \(\rho M\) middle starts occur, at least \(\rho M/(2W_t)\) full panels each have \(\rho W_t/2\) or more. This remains a supply of \(\gg (T/W_t)p^{15}\) panels at \(T\asymp G_{50}\).

At any such panel, even after any \(p^{300000}\) label deletions, pick a subpanel with at least \(\rho W_t/(8p)\) remaining middle starts. From its first interior middle j, with both ends trimmed by \(10p^{510001}+10\), there are at least \(\rho W_t/(20p)\) later k of a different label farther than \(10p^{510001}\) and still in this trimming. The per-block cap pays these exclusions. With an earlier i at k's label and later l at j's label, use the two outward turns at their actual costs x,y. Their savings and the two-turn reversal have
\[
                 (k-i-x)+(l-j-y)-(j-i+l-k-x-y)=2(k-j).
\]
Each is an actual positive saving, and the positions and labels in the reversal are distinct. With zero available, the menu V using at most two labels per choice satisfies \(|3(V-V)|\ge W_t p^{-8}\). Two choices of k differ by at most \(100/\rho\), so \(1\le\gcd V\le200/\rho\le h\).

The [stabilization and integer selection](shared_plain_donors.md#2-a-bounded-divisor-in-the-labeled-integer-argument) still work at this allowance h. At each panel impose additional lists of up to \(p^{299999}\) forbidden labels while these increase its gcd. At most \(\log_2 h\) increases are possible, so there is room even for another test. Keep one stable divisor d over a fraction at least \(1/h=p^{-o(1)}\) of the good panels. Suppose the reserve interval at the actual two marker ends is \([b,b+h]\), with \(b\le |K|\). Pick a price z in it such that
\[
                           T'=m'-2+z-D
\]
is a multiple of d, where \(m'\) is the first-stop synthetic length. Thus \(T'\asymp G_{50}\). Normalize the choices and target by d and use the floor of \(W_t/d\) as cap. The normalized target-to-cap ratio is still \(\asymp p^{950+t}\), in the strict range of [the integer batches](colored_savings.md#1-an-arithmetic-statement). The count for three differences is unchanged. Only generation of the cyclic group was needed from a unit, and the stable gcd is now one. The preassigned and popular exclusions used there cost at most \(p^{250000}+p^{40}\), within the remaining allowance. Thus enough independent panels give the required saving without a repeated label. Finally substitute the actual K path of cost z for both marker edges. This is a simple dyadic cycle, impossible.

Hence there were fewer than \(\rho M\) middle positions at each level. Remove them successively. At least \(\zeta M/(2s)\) starts remain and each label is present in at most \(2^{100000}\lceil M/W_0\rceil\le p^{1001}\) final panels.

## 4. Final panels

Take the [two continuations](expander_donor_panels.md#4-prepare-both-directions-before-choosing-the-sign) from this stop, to lengths above and below D by \(2G_{3000}\) to \(3G_{3000}\). Both preserve the marker. They each drop \(O(M/p^{50})\) edges and insert \(O(p^{9001})\) edges. Keep whole panels present on both cycles, dropping all other arms and clearing every new arm or block hit. This costs
\[
          O\big(M/p^{50}+p^{9001}(W_{100000}+1+M/p^{10^8})\big)
                          =o(M/p^3)
\]
starts. Retain one panel of greatest count for each label. We still have \(\ge M/p^{1002}\) starts. The larger of the following classes has at least half of them.

* At actual sites with more than p arrivals, take one most frequent price among the arms landing there, retaining at least a \(1/r=p^{-o(1)}\) fraction. The two signed maps are injective at each such site. As in [the star count](shared_short_menus.md#3-bounded-divisor-on-one-panel), the total excess of ordinary panel-end price menus is at least a fixed fraction of the retained starts. Here the number of occupied sites is negligible since each has \(p^{1-o(1)}\) retained arrivals. The three single turns on any three arrivals at one site show that the difference gcd in a contributing panel divides twice that site's chosen price.
* At sites with at most p arrivals keep one arm per site and group the landings in fives in order within each block. Drop groups whose span plus \(2r\) exceeds \(p^{1200}\). At most \(O(Mp^{-1199})\) such groups occur by the donor order. At least \(M/p^{1004}\) groups remain by the label count.

   Among five ordered starts three have monotone landing coordinates. For this triple, the sum of the changes from the two successive single substitutions minus the change from the outer one is twice the price of the **middle arm**, even with variable prices. Thus in the panel menu containing the three options and unchanged panel the difference gcd is positive and at most \(2r\). Use one nonzero ear per group for [the short-change count](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions). These ears have distinct tips, disjoint open interiors and prices through \(p^{1200}\), giving total excess at least \(M/p^{2300}\). Keep full menus in each panel using the disjoint five-arm groups with their donor segments, including the old price.

In both cases all contributing menus have positive difference gcd through \(2r\le h\), individual width \(O(W_{100000}p^{1200})\) and total width \(O(Mp)\). Different panels have private supports since each label was assigned once. Keep a class of common divisor d with total excess at least \(M/p^{2301}\), possible since \(h=p^{o(1)}\). Normalize at d and apply [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). After multiplying back the endpoint loss is at most
\[
                   O(W_{100000}p^{1200+1+2301})=o(G_{3000}).
\]
The sumset of the changes from the old panels has extrema \(-a',b'\), both distances nonnegative, of total width \(\gg G_{3000}\). If \(a'>4G_{3000}\) take the upper continuation, otherwise take the lower one. On that one cycle use a true price in \([b,b+h]\) making the required signed change divisible by d. This alters the offset by \(O(|K|+1)=p^{o(1)}\), so the endpoint loss is covered. The chosen substitutions, with the K path, would give one real simple D-cycle. This proves the first-stop claim.

## 5. Weight transfer and margins

Go back to the first-stop edits. Use only their symmetric differences, with [the whole-interval rule](expander_reserve_windows.md#4-increasing-the-covered-fraction). A weighted interval that first disappears intact belongs wholly to a single real member cycle in that symmetric difference. Its start can be an endpoint because the interval itself, including both endpoints, is present on that cycle. Its arm is still legal. As the marker edges cancel there is no synthetic edge on any assigned cycle.

The total member length is at most \(0.61M\). Members shorter than \(M/p^{154}\) cost \(O(M/p^3)\) length and hence at most that much assigned weight. Other members retain at least \((c'-\zeta-o(1))M\) weight. One has weighted density at least \(1.5c'\). Retain just it. Remove all hit blocks of the first-stop stage, joining the remaining contiguous donor portions again. This adds \(O(p^{151})\) donor paths, besides the subpower loss at the initial installation. The resulting donors miss the entire retained cycle. Use this new genuine cycle at the next stage.

Choose J with \(c(1.5)^J>1\), and set
\[
          \xi_J=\sigma/10^{12},\qquad
          \xi_j=(a/10^4)\xi_{j+1},\qquad \delta=a\xi_0/10.
\]
Use these \(\xi_j\) in successive stages from \(j=0\). From input length to installed length at the same stage the loss factor is at most \(n^{a\xi_j/10}\), and the next genuine cycle costs at most another factor \(n^{154\xi_j}\). Thus the installed lengths are at least \(m n^{-a\xi_j/10-155\sum_{i<j}\xi_i}\). For the volume allowance one needs the loss for installation to be smaller than the gain \(p=M^{\xi_j}\).

Indeed
\[
              \delta+a\xi_j/10+155\sum_{i<j}\xi_i<a\xi_j/2.
\]
Thus \(M\ge n^{a/2}\), \(p\ge n^{a\xi_j/2}\) and the donor order fits. Also \(a\xi_j/10+155\sum_{i<j}\xi_i+10^9\xi_j<\sigma\). The original multiplicity cap fits at every step and even the accumulated extra donor count \(O(\sum_{i<j}n^{151\xi_i})+n^{o(1)}\) is negligible relative to \(M/p^{500001}\). These are the margins in §2. A bounded number of stages would force density greater than one, proving the cycle version.

For a path close by a shortest return in X of subpower length. Remove all starts whose weighted intervals or arms meet the return, splitting the donors at hit sites. As at installation these costs are \(o(m)\) weight and subpower additional donors. Consecutive visits of the return in path order give sections each closing with a true return portion. Drop those below \(m n^{-\epsilon}\), with \(\epsilon>0\) arbitrarily small fixed. Their total cost is \(o(m)\). One resulting real cycle has weighted density at least \(c/2\). Use the cycle result at \(a/2,c/2,\sigma/2\) and take the original \(\delta\) and \(\epsilon\) both smaller than a quarter of the resulting allowance and of \(\sigma\). This ensures all donor hypotheses at that cycle, proving (1).

## 6. Returning to the same cycle or path

Replace the donor condition of §1 by one arm per weighted start landing at a different vertex on the reference cycle or path. Arm interiors are disjoint off the reference, the arms use no reference edges, and their true prices differ from their linear span or shorter cyclic span as applicable. Then under the same premises **some one landing receives \(m n^{-o(1)}\) starts**. If an edge could occur in opposite directions one can first choose starts of one color landing in the opposite color at random, retaining at least a quarter of the weight with distinct edges. The same device allows a site to be both a start and another arm's landing initially.

First for every fixed \(0<\gamma<a/2\) the starts with spans through \(m n^{-\gamma}\) have weight \(o(m)\), with no multiplicity hypothesis. Tile in panels of \(\lfloor m n^{-\gamma/2}\rfloor\) edges, dropping the remainder and starts within distance \(m n^{-\gamma}+s+1\) of a boundary. This costs \(o(m)\) weight by disjointness of the weighting intervals.

Otherwise panels of a fixed positive weighted density of remaining starts cover a positive fraction of the reference. In each such panel order the rail so a half of those starts have their arms pointing right. At length L this gives \(\Omega(L/s)\) different left tips and at most r prices. Use [the short-change test](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) on these ears. The full panel menu has excess at least \(L n^{-o(1)}\) and maximum at most \(L(1+2r)\), since the union of all these arms has at most \(2Lr\) edges. Whole panels have independent supports, including when several tips inside one panel land at the same site. Maximum panel price is at most \(m n^{-\gamma/3}\) and excess is at least the maximum times \(n^{-o(1)}\), uniformly there. This contradicts [wide windows](expander_reserve_windows.md#6-wider-intervals-with-near-linear-counts).

If the conclusion fails, the maximum receiving multiplicity is at most \(m n^{-\sigma}\) at some fixed \(0<\sigma<a/10\) on a subsequence. Take \(\gamma>0\) smaller than \(\sigma/10\) and a tenth of the volume allowance in §1 for \(a/2,c/3,\sigma/2\). Tile by sections of \(\lfloor m n^{-\gamma}/2\rfloor\) edges. Weight in the remainder and in intervals crossing section endpoints is \(o(m)\). Some full section has at least \(c/3\) of its length in retained starts at spans above \(m n^{-\gamma}\). All landings are off that section on at most two complementary paths, excluding the section tips. The section is a polynomial length path with weighted external arms, satisfying (1) at the chosen parameters. This contradiction finishes the proof.

Equal-price returns of span equal to their actual price were not used. In particular an original path edge alone gives no positive change. The argument counts only one visit to any named external site in each final realization.
