# The two-thirds test on a family of paths with unrestricted landing positions

2 January 2027 UTC. This extends [mixed images](ap_mixed_images.md) to an arbitrary family of physical paths. The label count of the high prices is paid once **over the family**. In particular a small price may go to a label on the intervening rail segment in a proposed coincidence. Such a coincidence is never considered a proper opening here. Instead we use the effect of the short ear on its own interval, as in [the on-rail calculation](../../astra63/onrail_cap_service.md#3b-one-station-has-an-on-rail-label-within-w).

## 1. Statement and couplings

Work in a simple dyadic-free graph under strict one-defect comparisons, with the numerical, short-change and arithmetic inputs of [mixed images](ap_mixed_images.md). Use a parameter D tending to infinity, and \(1\le q\le D^C\) with C fixed. Take at most \(q D^{o(1)}\) vertex-disjoint physical paths with \(m=qD^{1+o(1)}\) sites in all. At some different sites take one arm each to an actual label, with all interiors private, missing every path and every label. No served position is a label. Require edges outside the paths, distinct from one another and used in only one arm. Labels may lie **anywhere**, including on a path at another site.

For some fixed \(0<\alpha<1\), the total number of labels is through \(qD^{1-\alpha}\) and every price is a positive power of two through \(D^{1-\alpha}\). For some fixed K the arms above price K all end at a common list of at most \(qD^{o(1)}\) labels. Then
\[
                       \#\{\text{served sites}\}\le(2/3+o(1))m. \tag{1}
\]

On any contrary subsequence, pass to limits of all the fractions at fixed prices by a countable diagonal. For any \(\epsilon>0\), increase K to a fixed power of two so that the sum of limiting fractions **at finite prices above K** is below \(\epsilon\). For any further **fixed** \(K'>K\), the whole range \((K,K']\) costs at most \((\epsilon+o(1))m\) sites. Drop these. Call the remaining prices small and large, respectively, and their counts l and h. This leaves freedom to take \(K'\) as large as needed in terms of K and \(\epsilon\). All the large labels still lie on the original short list. This reduction makes no tightness assumption on the price distribution.

## 2. Comparisons that miss their own interval

In the notation of [the set comparison](expander_ap_images.md), form \(H^\pm,L^\pm\) of images \(i\pm p_i\) separately on each path. All cardinalities use the disjoint union of these integer lines. Take fixed dyadic \(W>2K\), and U the least power above \(2D^{1-\alpha}\). Set \(\theta=\alpha/10\). Split each path into intervals of B sites with B the least power at least \(D^{1-\theta}\). Discard short ends and intervals containing any label of the large list, then trim a collar of \(10U\) sites at each interval end for the image count only. This costs at most
\[
            O(qD^{o(1)} B+mU/B)=o(m)
\]
sites. For **using** an interval as an unchanged path or an adjustment we still have the collar. Pair equal entries with at most one use of an entry per comparison, always on the same integer line.

The small-price same-sign comparisons and opposite-sign comparisons at shifts W and \(2W\) cost \(o(m)\). Indeed drop sites within \(4W\) of any label on the paths, costing \(O(WqD^{1-\alpha})\). Then the two active labels of any pair miss its entire span. To take a projection simultaneously, select disjoint spans at one price and note that each uses two labels, each on at most one other selected span. Thus on this family the conflict graph has outdegree at most two in the indicated orientation. It has an independent set of at least a fifth by greedy coloring in reverse order of removal at degree at most four. Project this set. Across the whole family of paths this costs at most twice the number of labels. Each selected span in a maximal disjoint family costs \(O(W)\) pairs since their starts have bounded multiplicity. The number of tested small prices is fixed.

The large-price same-sign comparisons and opposite-sign comparisons at U and \(2U\) cost \(o(m)\) too. Each such span is in a single retained interval. All its labels are outside **every** such interval. The total cost over individual powers is \(O(U qD^{o(1)}\ln(2D))=o(m)\) by the power projection in [the two images](ap_half_exits.md#4-the-two-images). We assume strict order in every such test, for instance by taking the whole physical graph here below N. The same estimate covers mixed comparisons in which the small arm goes to a large-list label.

For the other mixed comparisons take both common signs and either order of the populations at shifts U and \(2U\). All pairs occur within one interval of size B. If the small arm goes to a label outside that interval, the paired count is \(o(m)\). Here are the changes of scale in the proof of [mixed collisions](ap_mixed_images.md#3-a-mixed-list).

* A positive fraction would give \(\gtrsim m/L\) pairs at one price choice and order, \(L=\lceil\ln(2D)\rceil\). The power path they give costs S, at most \(2U\). Random selection of intervals removes all labels from the selected paths at a constant loss. The greedily concatenated \(2S\) pairs use only large labels as ends. There are \(q D^{o(1)}\) selected concatenations in all by the projection. Removing those spans and selected small labels as there costs \(O(S q D^{o(1)})=o(m/L)\). Each remaining small label occurs in a single interval within a span of length at most \(2S\). Thus \(S\ge D^{\alpha-o(1)}\).
* The interior bins have \(B_0=16S\) sites. Incomplete bins cost \(O(m B_0/B)=o(m/L)\). Dropping labels occurring a bounded number of times costs \(O_K(qD^{1-\alpha})=o(m/L)\). The same fixed-price star test gives \(\gtrsim m/(B_0 L)\) good bins each with price excess \(\gtrsim B_0/L\), common gcd dividing twice the small price, after the fixed choices. Use the same whole bin for all uses of one small label. Group within each retained B-interval using \(t=\lfloor D^{\alpha/4}\rfloor\). Losses of \(O(t m/B)\) designated stations are negligible beside \(m/(B_0 L^6)\).
* [The angular conclusion](ap_mixed_images.md#4-correcting-between-the-first-labels) gives \(\gtrsim m/(t B_0 L^6)\) disjoint power openings between large labels. Its comparison uses polynomial t, \(L=O_\alpha(\ln t)\) and the summed baseline bound \(2m\). All the used small label sets are disjoint across bins. The price of every opening is polynomial in D by the order assumption on q. The total projection budget over all powers is only \(qD^{o(1)}\), a contradiction.

Thus only mixed comparisons in which the small arm ends inside the same B-interval require a new argument.

## 3. Local small landings

At any one of the mixed comparisons suppose at least \(\epsilon m\) pairs of entries remain with small landing in the same interval. We use one pair per intersection point. Thus the small starts are distinct, the large starts are distinct, and the two populations do not share positions. There are \(\gtrsim_\epsilon m/B\) full B-intervals with at least \(\epsilon B/2\) such pairs each. Within each use the small ears only, at their actual prices through K. Their open portions are disjoint and each price is shorter than its span by the deletion within \(4W\) of every label. Orient to have distinct left tips on at least half. The [bounded change count](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) gives actual interval-end price excess at least
\[
            c B,\qquad c=\epsilon/(4\cdot 10^{18} K).
\]
The maximum is at most \((K+1)B\) by simplicity. Their difference gcd d is at most \(G=\lceil(K+1)/c\rceil\) by cardinality. Take \(K'>2G\) in §1. The value G does not depend on that further cutoff. The small contacts can repeat at the same last vertex. Only actual simple interval paths are counted.

In each such interval select a corresponding large station. Keep a common d, a common large price A and a common interval index modulo three, leaving \(\gtrsim_{\epsilon,K} m/(B L)\) intervals. Cut the original paths at every omitted **large-label** interval and at the two ends. This costs just \(qD^{o(1)}\) runs. All of the retained intervals are still whole. Along each run make every \((\lceil L^5\rceil+1)\)-st of these intervals a station interval used straight, with its large station. Thus we have \(\gtrsim_{\epsilon,K} m/(B L^6)\) stations. Between successive stations on a run, use the intervening selected intervals for their independent small-ear menus. These menu supports lie on separate intervals even at the last labels.

After subtracting minima and dividing by d, the diameters of these intervening menus are through \((K+1)B\), each has gcd one and excess at least cB. [Uneven filling](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) gives a consecutive interval of at least \(2B+1\) values in the normalized sum. Thus there are baseline coordinates \(F_i\) on each station list with increments at least B and aggregate increment sum \(O_K(m)\) across the lists. Between stations \(i<j\) on one list the two true large arms and this adjusted path admit all prices
\[
                 F_j-F_i+2A+d[0,2B(j-i)]_{\mathbb Z}.
\]
This uses distinct actual large labels or closes to a simple cycle when they agree. No interior used here meets a large label.

Take groups of \(t'=\lfloor D^{\theta/4}\rfloor\) stations per run. Rounding costs \(O(t' q D^{o(1)})\) stations. There are \(\gtrsim_{\epsilon,K} m/(t' B L^6)\) full groups of baseline span at most \(t' B L^8\). Within each group take a residue class of \(F_i\bmod d\) with at least \(t'/d\) terms. On the distinct coordinates \(\lfloor F_i/B\rfloor\) use [the variable-step comparison](../../astra63/onrail_cap_service.md#3b-one-station-has-an-on-rail-label-within-w) with allowed half-lengths P such that
\[
                              BP\equiv2A\pmod d.
\]
Indeed B, P and A are powers of two, \(A>K'>2G\), and \(2A=o(B)\). The two-part of d divides both sides and the odd part gives bounded gaps of at most G in the allowed exponents. The comparison uses \(L=O_\theta(\ln t')\) and polynomial \(t'\). It gives a pair with
\[
          (1-\zeta)P\le\lfloor F_j/B\rfloor-\lfloor F_i/B\rfloor
               \le(1-\zeta/2)P,\qquad j-i\ge\zeta P,\quad \zeta P\ge32
\]
for the local density tolerance \(\zeta\) there. Thus \(BP-(F_j-F_i+2A)\) is nonnegative, divisible by d and at most \(2B(j-i)\). One physical choice attains the power BP. Over all groups the spans and adjustment supports are disjoint off the large labels. The number of groups exceeds \(qD^{\theta/2}\) for large D, but the total projected budget is \(qD^{o(1)}\). This contradiction bounds the local mixed count at each comparison by \(\epsilon m\).

In particular we never claimed a simple path of the original image-coincidence price S at these local landings.

## 4. The final count

All the unshifted sets have their indicated sizes up to \(o(m)\), and all the shifted sets together live in \(m+o(m)\) buckets by the end losses. Apply [the two-shift calculation](expander_ap_images.md#2-the-comparison) with the mixed error. Write \(t_0=m-2h-l\). For each \(V=U,2U\) the low sets \(L^+,L^-+V\) each meet the union \(H^+\cup(H^-+V)\) in at most \(2\epsilon m+o(m)\) entries. The latter union has size \(2h+o(m)\). Hence the two low sets have differences in both directions of size at most \(t_0+4\epsilon m+o(m)\), by comparing their union to the complement plus the at most \(4\epsilon m+o(m)\) exceptional hits. Translate between U and \(2U\) to get
\[
         l-3(t_0+4\epsilon m)-o(m)
                         \le |L^+\cap L^-|
                         \le m-2l+o(m).
\]
The upper estimate uses just W and \(2W\) as in that calculation. Thus \(h+l\le 2m/3+2\epsilon m+o(m)\), and restoring the intermediate prices costs at most \((\epsilon+o(1))m\). Let \(\epsilon\downarrow0\). This proves (1). The dependence of K and the arithmetic thresholds on the chosen subsequence is harmless in this contradiction to a fixed excess.

[Finite controls](ap_mass_check.py) and [receipt](ap_mass_check.txt) also cover the disjoint paths application in [the return packing](ap_mass_returns.md).
