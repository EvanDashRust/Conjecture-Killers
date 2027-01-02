# Counting positions supplied from two different directions

2 January 2027 UTC. At a short interval of a rail, a true prefix service and a possibly unrelated true suffix service can together count as one position. No concatenation of these two options in that interval is needed. All prices used below are edge lengths and every comparison concerns simple physical paths.

## 1. Statement

Take a simple dyadic-free graph admitting the fixed-power projection on a set Y of labels, as in [the arm comparison](../../astra63/arm_complements.md#removing-the-conflicts-once). In particular this holds in a strict-order test with \(|Y|<N\). Use b vertex-disjoint rails off Y, of total order m. In each rail mark disjoint closed subpaths called panels, with at most w edges apiece, \(w\ge1\), allowing singletons. Orient each rail, using integer coordinates from zero. In one panel \([a,c]\) a record consists of an integer position \(i\in[a,c]\) and a positive power of two p. The required two paths are:

* from a to a label, of length \(i-a+p\),
* from c to a label, of length \(c-i+p\).

They need not end at the same label, agree at site i, or coexist. Each path must be simple with just its final contact in Y. It may use its own panel freely. It must miss every other rail, its own rail off the panel, and all supports assigned to other panels, allowing common final labels. Count each \((i,p)\) only once.

Require \(p>2w\), except that **ordinary** records of any power are allowed. For these the two paths must be the corresponding panel portions followed by one true arm at i, missing the rails and labels internally. Arms at different ordinary sites must be disjoint except for possible common last labels. Different options at the same site can overlap arbitrarily. In particular there is no disjointness requirement between the ordinary arms and high records on the same panel.

If P is the maximum recorded power, the total number t of records satisfies
\[
                      2t\le m+
                O\big((b+|Y|)(P+w)\ln^2(2+P+w)\big).           \tag{1}
\]
With a single power scale the logarithms are unnecessary. In particular, for the inputs m and q of [the family return proof](ap_mass_returns.md#1-every-sparse-cut), if \(b+|Y|\le qD^{o(1)}\) and \(P+w\le D^{1-\alpha}\) for fixed \(\alpha>0\), we have \(t\le (1/2+o(1))m\).

## 2. Proof

Take the least dyadic \(U>4(P+w)\). Use the two integer images \(i+p,i-p+U\) on each rail, keeping the rail name in the bucket. There are at most \(m+O(bU)\) buckets. Pair entries arbitrarily in each, omitting at most one. There is no pair at one coordinate. For a same-sign coincidence the separation is the positive difference of the two prices, and
\[
                     |i-j|+p_i+p_j=2\max(p_i,p_j).
\]
For an opposite-sign coincidence the sum on the left is U. In each case we obtain a power S. The separation is at most U. Two positions in one panel at a coincidence must both be ordinary. Indeed an opposite-sign pair has separation above w. In a same-sign pair using a high record the larger price exceeds \(2w\), and the smaller is at most half as large.

At a same-panel coincidence use the two ordinary arms and the intervening rail. At different panels use the **suffix** path to the label of the earlier record, the untouched interval between the panels, and the **prefix** path to the other label. Reversing the first path gives one passage between the labels of cost S. It is simple unless both final labels agree, in which case we have a simple forbidden cycle. Its interior misses all of Y. Even if there were no common station in a panel for the two proposed directions, this is the required physical realization.

At each fixed S take a maximal list disjoint on the rails after enlarging each span to include both endpoint panels. The open supports are now disjoint between the selected passages, even across different rails, because every used off-rail portion is at one of these panels. By fixed-power projection there are at most \(2|Y|\) passages. In detail, a repeated pair of labels would give price \(2S\) on a physical cycle. A simple dyadic cycle of projected edges also lifts to a forbidden simple cycle. The simple projected graph on fewer than N vertices is therefore 2-degenerate by the strict order test. This uses no lower bound on any degree in the projection.

Each chosen span intersects spans using at most \(O((S+w)\ln(2+P))\) pairs, by the length bound on the enlarged spans and at most \(2(1+\log_2 P)\) entries per rail coordinate. Summing over the possible dyadic S through U proves (1), since each pair accounts for just two entries. At one scale with all p equal there is just the opposite-sign price U and there are at most two entries per coordinate. More generally, at a single record per position one can omit both logarithms. For \(S<w\) only ordinary records are possible. At each such S use disjoint true spans with no panel enlargement and sum the resulting \(O(S|Y|)\) costs geometrically. At \(S\ge w\) the enlarged spans cost the same order.

## 3. How to supply a record

Fix any baseline passage of L steps through a given panel, and some other true passages through it, of arbitrary lengths. A station on one such passage with arm price p to Y supplies a left entry a' at that price if it has an actual approach from the left end of length a' followed by that arm. The approach and arm must concatenate simply. Use the analogous entry c' from the right. Whenever
\[
                            a'+c'=L,\qquad p>2w ,
\]
the position a' steps after the baseline entrance is a record. **The two entries can use different stations on different alternatives.** Use the union of all left entries at that price, intersected with the reflection of the corresponding union on the right about the baseline midpoint.

For instance take two distinct positions \(a_0<b_0\) on a path and separate outside approaches of lengths \(u,v\) to labels starting there, followed within those approaches by arms of identical power p (additional to \(u,v\)). If
\[
                         a_0+u=b_0-v,
\]
the left realization from \(a_0\) and right realization from \(b_0\) supply that coordinate. This uses the path between them as part of the unchanged baseline. No use of both outside approaches together in one panel is required.

## 4. A nested family with a common rung length

Here is a way to obtain many records even from **one** line of served sites. At a panel the baseline goes in along one side from rank 0 to rank H in unit steps, crosses a rung of length r and returns on the opposite side. Thus its length is \(2H+r\). At every earlier rank there is a separate rung of the same length r, with all open sites disjoint from the whole ladder outside that rung. Use any rank j with
\[
                       H=j+kr,\qquad 2k\le j,\qquad k\ge0
\]
at integers \(0\le j\le H\). Suppose t different internal sites of this one rung have arms of power prices, each above \(2w\), to Y, otherwise missing the ladder. Keep the panel privacy of §1. Then this panel supplies at least
\[
                           (2k+1)t                               \tag{3}
\]
different records. It even suffices that every price on the one rung be the same power, of **any** size, provided these are the only records in that panel. Indeed then no same-sign coincidence can occur there, and the proof of §2 still works.

Take such a site at distance z from the first side along its rung. For each \(0\le i\le2k\) start from the left baseline end, proceeding inward along the sides, switching at i different earlier ranks in order. This approaches the j-th rung from the first or second side according as i is even or odd. Continue to the indicated site and take its arm. Before the arm the cost is
\[
           j+ir+z_i,\qquad z_i=z\ (i\text{ even}),\quad
                                            z_i=r-z\ (i\text{ odd}).
\]
From the right baseline end use \(2k-i\) such switches, approaching on the other side. The two costs before the arm sum to \(2j+(2k+1)r=2H+r\). They give a record by §3. All coordinates are distinct, since the open intervals of r positions for consecutive i do not overlap. Each individual route is simple by inward progression. The two routes supplying a single coordinate need not be disjoint and are never combined with one another.

For example, let \(H,r\to\infty\) with \(r=o(H)\) and take j least congruent to H modulo r with \(j\ge 2H/(r+2)\). Then \(j=o(H)\). At \(t\ge (1/2+\epsilon)r\) for fixed positive \(\epsilon\), (3) exceeds half the panel order by a fixed proportion. This is impossible on disjoint such panels accounting for \(m-o(m)\) rail sites under the size margins of §1. The labels on the selected arms can all be different. The argument does not by itself guarantee this ladder pattern or these prices.

[Controls](expander_ap_returns_check.py) and [receipt](expander_ap_returns_check.txt) test the separate physical legs, their placement, and the nested obstruction used for comparison.
