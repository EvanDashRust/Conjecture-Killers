# A signed terminal count with just one logarithm

Use the notation and one-defect order assumptions of [length growth](length_growth.md). In a finite simple dyadic-free graph of order at most N prescribe two distinct connected vertices and a longest simple path P between them, of length m. Count vertices below degree three by z. Let K be the actual nonnegative path savings from m, including zero. In sumsets, repeated sets allow independent elements. Put
\[
               q=|3K-K|-1,\qquad L=1+\lceil\log_2(m+1)\rceil .
\]
Then
\[
                  m\le 100000 L q+5z+1.                        \tag{1}
\]
This is an additive restriction on the menu, independent of the almost-linear **single** menu count. A signed expression does not assert any simultaneous physical passage.

## A single cut for arbitrarily many feet per component

A component of the complement of P is assigned some of its adjacent P vertices as leaves. Assign each site at most once. Choose one edge at each assigned site, and inside its component connect the resulting neighbors by a tree. All assigned sites are pendant leaves in the augmented tree. Different components have disjoint interiors and disjoint assigned leaves.

In an interval of P with a cut between consecutive sites, consider only components assigned entirely within it with leaves on both sides. For each fix one right leaf y, and make one record from each left leaf x to that y along the tree. Denote the cost by p, saving \(s=y-x-p\). Let \(K_I\) be the savings for paths with the interval ends using only P within it and these trees. These are actual savings by concatenation. In particular put \(q_I=|3K_I-K_I|-1\). If there are \(b_I\) such components the number of left leaves is at most \(2q_I+2b_I\).

Scan by increasing x. When y is strictly above the preceding minimum, use an earlier minimizer i and the current record j. Their components are different and the four tips strictly interlace. The physical reversal has saving
\[
            H=x_j-x_i+y_j-y_i-p_i-p_j .
\]
Consequently
\[
                  s_i+s_j-H=2(y_i-x_j)
\]
is a strictly decreasing positive signature, since the running minimum never increases. This counts at most \(q_I\) records, using \(0\in K_I\). Different power scales are not involved.

The remaining weak prefix minima have nonincreasing y. Within a constant y group take the earliest x and use its tree path to any later x of that group. These options have distinct nonnegative savings. Indeed for leaves \(a<b<c\) the lengths from a differ by at most the b,c tree distance minus two, by the two pendant edges. That distance is at most \(c-b\) by longestness. The initial saving from a to the second site might be zero. In a group of t leaves the \(t-1\) savings are strictly increasing and nonnegative. Including zero gives at least \(t-2\) excess choices. The ranges of the different groups are disjoint and their components distinct, so these menus add physically. Thus the total count on the left is at most \(2q_I+2b_I\). This is sufficient for (1). Reflection proves the same for the right.

## Aggregating the cuts

Let M count the chords of P and the full components off P, where full means every interior site has degree at least three. By [the power selection](length_growth.md#5-Counting-all-full-connections) choose one ear per full connection, including each chord. At price p, necessarily a power including one or two, all selected spans strictly exceed p. Take one ear for each left tip. The [linear three-summand theorem](linear_ear_signatures.md) bounds their number by \(4096q\), since all subsystem savings belong to K. The same holds for right tips. The physical projection at that price is simple and dyadic-free. Its edge count is at most three times its order even at equality with N, as in [the order-boundary argument](length_growth.md#7-At-the-comparison-order-and-through-every-edge). Therefore
\[
                         M\le 24576 L q .
\]

Assign each interior site of P with a third incidence to just one chord or component. At most z sites are unassigned. For each off-P component with at least two assignments take the **smallest** node of the successive bisection of P containing them all. The split necessarily has assignments on both sides. Use the preceding argument at that cut. At each depth all intervals are disjoint and no component was used at two different nodes. Thus the corresponding \(K_I\) add physically, their four-term signed sets add inside \(3K-K\), and the sum of \(q_I\) at that depth is at most q by the elementary sumset bound. With at most L levels this gives at most \(4Lq\) excess assignments, beyond at most four per off-P component. Singletons and chords also meet that constant. There are at most z nonfull components. Hence \(m-1\le4Lq+4M+5z\), as required.

## Scope

The strict difference argument at the running minimum cannot just count every record. On \(P=[0,4r+3]\), take r private ears with \(x_i=2i,\ y_i=4r-2i+3,\ p_i=4(r-i)+2\) for \(0\le i<r\). The spans are strictly nested with saving one. An end-to-end simple path can use at most one, because taking one closes access to every strictly interior span. Equivalently delete the outermost used ear and consider the two remaining sections, which must be the original prefix and suffix as unused exterior ears are forbidden. A cycle uses one ear and its span, or two ears and the P gaps between their respective ends. Indeed after an outer ear its return uses at most one strictly inner ear by the same path argument. The lengths are \(2p_i+1\) or \(2p_i\) for the outer index i, never dyadic. Here K is just \(\{0,1\}\), and many vertices have degree two. This illustrates why arbitrary variable-price incidences cannot replace the constant-price argument or dispense with the separate payment for the number of components. No counterexample to the conjecture is asserted.
