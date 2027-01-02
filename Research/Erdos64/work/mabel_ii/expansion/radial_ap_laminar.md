# Shortening contacts with a complementary price

2 January 2027 UTC. On a signed interval, the elementary reversal also gives a laminar reduction **without** a short initial leg. We use this to remove all aligned or shortening ordinary jobs admitting a bare power. The same charge works for any pair of prices summing to a dyadic. The comparison uses only proper open passages before folding the decorations.

## 1. Data and result

Take an actual interval I of m edges with the [whole-interval test](expander_ap_segments.md#1-statement) at cost H for edges outside the original rail, with \(t\ge4\) and fixed \(g\ge2000\). In particular all compared options of an interval within I extend with its unchanged flanks; turning backwards on original rail edges does not spend H. On some subintervals \(J_i=[x_i,y_i]\) offer proper passages between those two endpoints, with every open site outside the original rails and all the prohibited labels. Different records have disjoint open parts and use different edges, and the initial positions are different. We orient the records from the initial position, and can split into two lists according to direction. In the right-going list \(x_i<y_i\). Let \(s_i=|x_i-y_i|\).

Suppose for every record there is an offered price \(a_i\le s_i\) and another offered price \(b_i\) at the same two ends, possibly the same price, with \(a_i+b_i\) a power of two at least four. Assume \(a_i\le H/4\). Then
\[
                              \#\text{records}=O(1+m/g).        \tag{1}
\]
Here \(H\ge g\), and the coefficient in (1) is absolute. The complementary price itself need not be in the signed window. The statement holds in the [classified family](radial_ap_owner.md) for jobs with both ends on a common I and \(a_i\) equal to any bare power through the old span. The resulting loss over the full family is \(O(m/g)+o(m)\) with m now the total order. One contact assigned at both of its tips can be charged twice. This does not remove owners whose every offered passage is longer than the old section.

## 2. Laminarity up to a small charge

Use the right-going list first, and put \(h=\lfloor g/8\rfloor\). In the test \(a_i=s_i\) is impossible since the complementary path with the original interval closes a dyadic. Thus \(s_i-a_i>g\) by the signed rule. In particular all spans are longer than h.

The following ordering step needs only one chosen price \(a_i\le H/4\) per span and the length of the spans above h. For two strictly interlaced intervals \(x_i<x_j<y_i<y_j\), let \(v_i=s_i-a_i,\ v_j=s_j-a_j\) and let w be the saving in the actual two-ear reversal. The latter uses the first passage, I backwards from \(y_i\) to \(x_j\), then the second passage. All are true paths with their appropriate unchanged flanks. Directly
\[
                  w-v_j+v_i=2(x_j-x_i-a_i).                    \tag{2}
\]
In fact \(w-v_j+v_i\) is in two signed differences using the unchanged option. Hence no earlier i can have two later strict crossings with starts in the same bin of h consecutive sites. Subtracting their two copies of (2) would give a nonzero signed sum of at most four differences of magnitude at most g. No bound on \(a_i\) in terms of g occurs in this test.

Within each bin order by start. Since each span exceeds h, a strictly increasing subsequence of three final tips is forbidden by (2). Thus the list is a union of two nonincreasing lists of final tips, using ranks of longest increasing subsequences. Give these colors consistently across bins. In each color remove the first start of each nonempty bin. If a strict crossing remains, the earlier start must be outside the later bin. Its span also strictly crossed the record at the removed first start of that later bin in the color, since the removed right endpoint was at least as far. This again contradicts (2). Thus after \(O(1+m/g)\) losses the two color lists are laminar in edges. The same assertion holds in the reflected order.

## 3. Smaller laminar intervals

In one such list consider all records of span at most H. Treat the maximal ones as roots. At a node i, consider the following menu \(A_i\) between its ends. Use either its replacement at \(a_i\) or the original rail there with independent choices in the menus of each immediately contained child interval. The children are edge-disjoint, with shared endpoints allowed. The choices give a single simple path for each option. The whole price is at most \(s_i\), and thus within the permitted off-rail cost. In particular the excess \(|A_i|-1\) is at most \(s_i/g\) by the signed test.

Write \(c_i\) for the number of rail edges in \(J_i\) outside the children. Crucially
\[
                       a_i\notin c_i+\sum_{\rm children\ j}A_j .
\]
Otherwise the witnessing path in the child union and the complementary passage at price \(b_i\) close a genuine dyadic cycle. The union path visits the two outer contacts only at its two ends. No open site or edge of the complementary passage occurs in that path. Therefore by the ordinary addition bound for sets of integers,
\[
                       |A_i|-1\ \ge\ 1+
                                      \sum_j (|A_j|-1).
\]
This counts **every node** under a root against the excess of that root. The roots are disjoint in edges so their total cost is at most \(m/g\).

## 4. Large laminar intervals

For the nodes of span above H take their own inclusion forest. It has at most \(m/H\) leaves. Split it into at most \(2m/H\) chains following a sole child, breaking at branching nodes. Across all chains the sum of the span drops from first to last node is at most m: the edges of each outer interval missing from its sole child are disjoint across these steps.

Whenever i properly contains j, the savings \(s_i-a_i,s_j-a_j\) are different. Equality would put the price \(a_i\) on the real passage using just j inside i, contradicting the same complementary cycle. Their difference is therefore greater than g in magnitude by comparing the two single replacements on I, each within the price cap. On a chain with span drop h' the savings lie in an interval of length at most \(h'+H/4\). Hence the total number of large nodes is at most
\[
                           2m/H+(m+2(m/H)H/4)/g .
\]
This proves (1). The single-interval comparisons work also for records of span above the off-rail expense limit. The many-replacement sumset was used only below that limit.

A further version of §§2–3 is worth recording. For arbitrary **strictly shortening** records with no complement assumption, their spans exceed g. In the same laminar lists below H, keep all proposed shortening choices in addition to the recursively assembled rail routes. At most \(O(m/g)\) nodes can have any one proposed price absent from the corresponding child sumset. Every other node has **each** proposed price realized by a passage on the underlying interval using only proper descendants and old rail edges. This is an exact equality of prices between disjoint alternatives, not a claim they can be used simultaneously.
