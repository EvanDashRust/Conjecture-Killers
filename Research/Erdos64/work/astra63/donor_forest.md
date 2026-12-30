# Joint donor tests for arbitrary terminal labels

30 December 2026 UTC. These are finite comparisons inside an actual expansion below the [one-defect order N](terminal_comparison.md). The labels are genuine vertices. Several labels may occur arbitrarily often, including on the original rim outside the tested rail segments. There is no bound on either the price or the number of distinct prices of the arms used to reach them.

## 1. Acyclicity without a sum over powers

Fix a set Y of h labels. Take a family of records consisting of two arms ending at prescribed members of Y and a connecting passage between the other ends of the arms. The two labels of one record can agree. All supports are private off Y and have no other label visits. For one record the arms and the passage are simultaneously simple and private except at their indicated joins, and if its labels agree the resulting circuit is simple. Require simple physical lifting of a loop, a two-edge circuit or a simple longer circuit of these records. This follows directly for genuine disjoint rail segments with private arms to Y, with the segments missing Y and both arms of each record at different sites.

An arm is a fixed logical path using its true whole slots, allowing all their independent raw choices. In particular each arm is a list of ordinary raw bodies in series with actual units, with its **same** final label at every price. If there are g logical steps in the two arms together and k raw bodies, the number u of actual units satisfies \(u\le k+g\), by the slot formula (at most \(j+1\) units for a slot of j bodies). Arbitrary unit-only arms are allowed.

Use the bounded ordinary donor of [donor trimming](donor_trim.md#setup), with order v, minimum a and \(R=v/(a+1)>2\). If any nonbare slot occurs such a donor exists with absolute bounds by the bare-leaf comparison. If there is no donor, use \(v=R=3\) in the numerical test and invoke the direct no-body argument below. Suppose each connecting passage really offers **all** integers in some interval \([l,b]\), independently of the arm choices, with
\[
                        b-Rl>(R-1)g+3v.                         \tag{1}
\]

**Conclusion.** The multigraph of records on Y is a forest. In particular the number of records is at most h, with no factor for the range of arm prices.

Indeed use one simple circuit in the multigraph, allowing a loop or two parallel edges. Sum \(l,b,g,u,k\) over its edges, with the same letters for the sums. The physical lengths include
\[
                           u+\sum_{\nu=1}^k A_\nu+[l,b],
\]
where \(A_\nu\) are the actual raw menus of the arms. The order of this support is at least \(\sum_\nu(v_\nu-1)+u+b\), using one simultaneous traversal at b and the private raw bodies of orders \(v_\nu\) themselves. Apply [the independent donor inequality](donor_trim.md#a-version-independent-of-slot-boundaries) once to this **whole circuit**. It gives \(b-Rl\le(R-1)(u-k)_++3v\), contradicting (1). If no nonbare slot exists, directly use \(b\ge2l+u\) on the whole circuit, which forces an actual dyadic for the large intervals in use. A genuine positive price of at least three is understood for the physical circuit in this case.

In particular an upper bound on the true maximum of the two exterior arms is unnecessary. Multiplying the label count by the number of possible dyadics would lose information here. An arm at a merged label that can change its actual destination with the price does **not** meet the premise.

## 2. Producing the interval by optional turns

In one record let a ground rail path of true length L connect the two arm starts. Take n disjoint proper subintervals with private replacement paths and actual integer menus \(S_i\). Suppose, for some \(D\ge1\), \(A\ge1\), \(\delta>0\), that
\[
       D\le\max S_i\le AD
\]
at every place. At least \(r=r(A,\delta)\) of the menus must have a unit step and \(|S_i|-1\ge\delta D\). Either the old subinterval or its replacement can be used independently at each place. The supporting paths must be private off the rail even when used in separate records.

For a sufficiently large absolute \(C=C(A,\delta,v)\), if
\[
                           n\ge C(1+(L+g)/D),                  \tag{2}
\]
then (1) holds. Indeed the [uneven sumset inequality](uneven_sumsets.md#an-uneven-sumset-test) applied to r good menus gives an interval of width at least \(AD\) with upper endpoint at most \(rAD\). The diameter sum is at least \(r\delta D\), the ratio of total diameter to total excess cardinality at most \(A/\delta\), so the endpoint losses are \(O_{A,\delta}(D)\) independently of r, as required. Keep those r replacements permanently. On the rest use the better of the old path or the largest replacement. Each gain is between zero and \(AD\). Adding each optional gain in turn preserves the interval, since the old width is at least \(AD\). Its lower end is at most \(L+rAD\) and its upper end at least \((n-r)D\). This proves (1) with room for its strict inequality.

An example uses two disjoint short rails with an ordered matching of rungs, taking consecutive pairs as the replacement opportunities on the first rail and the intervening second-rail turn at each pair. If n such pairs have combined true prices in \([D,AD]\), and r of these have total maximum in nonbare slots at least \(\delta' D\), then the cardinality test in §2 holds for some \(\delta>0\). Indeed the [linear ordinary count](linear_terminal_unbounded.md) and a unit step on every nonempty raw term give excess cardinality at least a fixed positive fraction of each raw maximum. These bounds add on a list, and the nonbare unit cost is at most twice the number of raw terms. This application does not allow an arbitrary logical path of length D with just one tiny variable slot to stand for a good menu.

## 3. A direct access bound at each price scale

Now take disjoint physical rail intervals of total price L, each realized once, and a family of direct **logical edges** from distinct rail sites to arbitrary actual labels Y off those intervals. Their slots have open interiors private and off all rails and labels. Put \(D\ge D_0\) and count only accesses whose full true maxima lie in \([D,2D)\). Given any bins of price diameter at most \(\epsilon D\) on the rails with \(\epsilon>0\) sufficiently small absolute, let b count bins. The number of **distinct** occupied (bin, label) pairs satisfies
\[
                                e\le C(b+h).                   \tag{3}
\]
There is no bound on the number of accesses belonging to one such pair. The same conclusion holds if different edges may use the same rail site, provided the circuit lifts below are simple. In particular two distinct labels at one site can use a trivial rail turn there.

To prove it, one slot of maximum p in this class has a unit step, excess cardinality at least \(\delta p\), and minimum d with \(p-2d\ge\gamma p\) for fixed \(\delta,\gamma>0\). Use the raw sum and the [two-unit margin](bare_count_prices.md#1-statement-and-charging-convention). For r raw terms with u units the margin is at least \(2r-u+\gamma_0\sum p_i\), with \(u\le r+1\le2r\). A positive fraction of p is raw. The cardinality calculation is the one just given.

Use a single representative of each pair in the simple bipartite incidence graph. A simple cycle of s edges uses every participating label exactly once, and one turn in each participating bin. These are simultaneous choices. The physical price family is a sum of s of the indicated slot menus and at most \(s\epsilon D/2\) units. Apply the same uneven sumset estimate with endpoint losses \(O(D)\). For \(\epsilon<\gamma\) and s above a fixed absolute constant it gives an interval with top exceeding twice its bottom, impossible. Thus the incidence graph has bounded circumference. The same is true in each nonempty subgraph. A longest-path endpoint has all neighbors on that path, and degree d there gives a cycle of length at least \(d+1\) when \(d\ge2\). Consequently the graph has bounded degeneracy, proving (3).

For instance cut disjoint rails greedily at that price diameter. Then \(b=O(\#\text{rails}+L/D)\). If consecutive sites are separated by a high-price edge, cut that edge when necessary rather than inserting extra bins for its interior. A simultaneous physical choice of the intervening edges suffices.

## 4. Many appearances of the same label inside a bin

Even without a bound on multiplicity, take one pair of distinct sites at each of several labels in **one** bin, on a common fixed scale as in §3. In the resulting order on the rail there cannot be an arbitrarily large collection in order
\[
                       i_1,\ldots,i_q,\quad i_1,\ldots,i_q .
\]
Indeed take q large and odd, replacing it by one less if necessary. Join consecutive positions 1 and 2, 3 and 4, and so on in this displayed list, using disjoint subpaths of the rail. Join equal names through their two actual slots. This is **one** cycle, since on the names the first half supplies \(12,34,\ldots\), the second supplies \(23,45,\ldots\), and the middle turn joins q to 1. The large-cycle interval calculation of §3 applies, contradiction.

There is a second exact restriction. If a label y occurs twice inside this bin, the intervening open interval cannot contain more than an absolute number of disjoint intervals joining repeated labels other than y, when the latter labels are all distinct. The two arms at y give a loop in §1. The repeated internal labels give private optional turns of prices between \(2D\) and \(4D\) on a segment of length at most \(\epsilon D\), with linear cardinality and unit steps. Thus (2) holds once there are sufficiently many. This same loop argument works for arbitrary prices on the **outer** y arms.

Neither (3) nor §4 rules out all sites being serviced by one repeated label without interior adjustable detours. Such a claim using only opaque arm tests would face the [one-hub arithmetic obstruction](no_raw_linear_fan.md). Equally, summing (3) over a growing palette could charge h many times. These are distinct restrictions on the present estimate. The proofs are written arguments and not formal certifications.
