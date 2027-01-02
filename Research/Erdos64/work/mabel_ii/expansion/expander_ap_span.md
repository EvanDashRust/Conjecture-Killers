# The mandatory pole power is longer than its rail span

2 January 2027 UTC. We apply the first restriction of [the short occupied-pair argument](../../astra63/ladder_station_modulus.md#1-two-preliminary-restrictions) to [the matching on the original rails](radial_ap_match.md#1-statement). Here the power can exceed the square-root scale of a rail. To retain just **one** power of the price cap in the loss we orient conflicts by the arms making extra visits. No maximum-length assumption on an original carrier is needed.

## 1. The matching and the two powers

Use the hypotheses and matching of the cited result, with \(m=qD^{1+o(1)}\) sites in \(qD^{o(1)}\) original unbroken intervals I of the first kind. Take fixed g sufficiently large, and keep the true ordinary incidences, price caps and fold assumptions of [the owner calculation](radial_ap_owner.md). Write
\[
                         E=m/\sqrt g+o(m).
\]
The \(O(E)\) costs have absolute leading coefficients. One may use the [one-family uncrossing](expander_ap_uncross.md), with the same omission order, though nesting is unnecessary for the main conclusion here.

At a pair \((x,v)\) use x for the failed end and v for its served partner. Both are on one I, at rail distance s. The matched owners are disjoint off their own exterior labels B, with their different endpoints genuinely unshared. Use the physical realization of the individual comparison, folded at its own B contacts. Undo the fold on each chosen arm before making any rail comparison.

* At v take a true power arm of price a avoiding x.
* At x take a true power arm of price p **through v**. Indeed the [owner power](radial_ap_owner.md#5-actual-last-names-and-the-pole-prices) exists by identifying x with the folded label or taking two through a common neighbor. The original v is still allowed as a possible bivalent. A power missing v is excluded in the matching. Thus this arm has exactly one other rail visit **before its last label**, at v itself.

Use \(H=D^{1-\xi}\) with fixed \(\xi>0\) small enough for both prices, decreasing the margin once for the stated uniform guards. No selected power above that cap is needed. In fact **one may choose a minimum p** in each such actual list. The two arms at one pair may intersect freely within their owner. Their last labels need not agree and neither label is on the source I by [the missing-end result](radial_ap_missing.md#1-setting).

After \(O(E)\) omissions, a set Z of \(qD^{o(1)}\) true labels contains **both** last labels at every retained pair and
\[
                        \boxed{ \qquad s<p\le H .\qquad }         \tag{1}
\]
Every retained I site used as a station can be required to have distance greater than \(30H\) along its own I from both ends and every site of Z there. The matching still covers \(m-O(E)\) original positions. One may thus use the two powers at the original contacts on the resulting family. This statement does not assert simultaneous use at one pair.

## 2. Move the contact test without moving the power

Use the true v arms themselves to test their last names. For each x arm to a label y we may instead test a proper x,y access. Take the last ordinary base w of its final decoration, follow a true x,v passage through w just up to w, then use the original final decoration to y. This is [the name test from the other end](expander_ap_mixed.md#2-moving-just-the-name-test). The final base lies in the through core. A direct last incidence is treated as a one-edge ending. If the last base is v itself or for any of these choices, the suffix of the given power arm from v to y is also a proper name witness. Indeed it cannot revisit x or v. In particular one can just use **all those suffixes** as the second list. The suffix list has different starts since the high sites are matched. Each list separately has no internal contact with any original rail, a genuine proper logical realization in the physical opening, and a fixed power saving on every price. The two lists need not miss each other.

For either list the labels off the source I can be on other intervals, including on other parts of its original carrier. Color the intervals independently red or blue and retain starts on red intervals whose labels lie off all red intervals. This keeps any one start with probability at least \(1/4\). On a list larger than \(30000m/g\), fix a coloring retaining at least a fourth. Its red order is \(qD^{1+o(1)}\) at fixed g. The [off-rail name theorem](expander_ap_names.md) applies since the labels used there number at most \(|B|\le qD^{1-\epsilon}\) and the arms have a fixed price saving. It charges all but \(3000m/g+o(m)\) retained starts to \(qD^{o(1)}\) names.

Remove all occurrences ending at those names, including occurrences not sampled, and repeat with fresh colors. The remaining count decreases by a fixed factor at each step through the threshold. This leaves \(O(m/g)+o(m)\) unpaid starts without paying a factor of \(\log g\) on that error. Unite the lists from both tests to obtain Z. Drop the whole pair whenever either name was lost. Return to the two **original** powers at the paid pairs.

Omit both sites of a pair if either lies within \(30H\) of the ends of its own I or any Z site on that interval. This costs \(O((qD^{o(1)}+|Z|)(1+H))=o(m)\) more stations, with no dependence on the number of names on the old B list.

## 3. An extra entry at each short power

Use the least dyadic \(U>4H\), so \(U\le8H\). Index positions by integers on each I. At each v put two entries \(v+a\) and \(v-a+U\). At every x with \(p\le s\) add one more entry:
\[
            x+p\quad\text{if }x<v,\qquad
            x-p+U\quad\text{if }x>v.
\]
We compare entries only on the same I. Consider a coincidence of two entries at different sites \(i<j\), with their respective prices u,w. There is never a coincidence from the same station.

* For two plus entries, \(j-i=u-w<u\). If i uses an extra entry, its v lies strictly beyond j since its span is at least u. An extra entry at j visits only its own v to its right.
* For two minus entries the reflection gives \(j-i=w-u<w\), and the v used at j lies strictly before i when j uses an extra entry. An extra entry at i visits its own v to its left.
* With opposite signs the minus entry is at i, the plus entry at j, since \(U>u+w\). Both possible extra visits are on the exterior sides of the interval.

In particular a comparison never tests two arms of one pair, and all extra visits are outside the intervening rail portion. The two arms and that portion therefore give a genuine simple passage between their actual labels. Its price is respectively \(2u,2w,U\). Equal labels would give a simple forbidden cycle. The span length is through U, and the entire intervening portion misses Z by §2. The test used at most one visit to either marked owner, with all open arm sites off every rail except the stated visit to a partner.

## 4. Simultaneous charge at a fixed power

Pair entries in every bucket, omitting at most one. At each power T resulting from these pairings, first take a maximal family with disjoint closed rail spans on all intervals. Every span is of length at most T. This initial thinning costs \(O(T)\) pairs per retained span: a pair meeting it lies within its T-neighborhood on that line, with at most two entries at any one site.

In this retained family there are at most two extra partner visits per passage. A partner visit can hit at most one other retained span. Orient the corresponding conflicts away from the visiting passage. The same bound on outgoing conflicts holds in every subfamily. An intersection in the open part of a matched owner would require uses at the two tips of that same matched pair, since the retained spans already separate all station sites. It would therefore be charged by the visit at the served pole as well. Common final labels are allowed and there is no other possible intersection. In particular a long span might receive many visits. **Only the outgoing count is needed.** The total number of conflicts on any subfamily is at most twice its size. Greedy coloring by deletion of a vertex of degree at most four preserves at least a fifth of the spans with no such conflict.

This gives disjoint open passages off Z. [Fixed-power projection](angle_restart.md#5-where-the-activated-material-is-and-the-true-endpoint-tests) bounds the retained count by \(2|Z|\). Summing over T, the original pair count is \(O(U|Z|)=o(m)\) by the geometric sum. There is no second factor U. The total number of buckets is \(m+O(qD^{o(1)} U)=m+o(m)\), and the two high entries already account for \(m-O(E)\) entries. Thus at most \(O(E)\) extra entries occur. Omitting their pairs proves (1).

[Controls](expander_ap_span_check.py) and [receipt](expander_ap_span_check.txt) test both orientations, simultaneous extras and the bounded-outdegree conflict charge.
