# A strict gap improvement for the list of all simple cycles

2 January 2027 UTC. Without a prescribed edge the occupied cycle can be cut at any position. At the limiting ratio \(3/2\) a short jump must have both circle spans between one and two in gap units. The points where a span of one occurs are then tightly constrained. Three of the short jumps suffice to contradict the gap.

## 1. Statement

Take the order, low count, comparison, arbitrary-multiple inputs and error scale t of [the price gap theorem](jump_prices.md#1-results). For consecutive attained lengths \(a<b\) among **all simple cycles**,
\[
               \boxed{b\le (3/2-\sigma)a+C t}                   \tag{1}
\]
for a fixed positive \(\sigma\) and finite C at those fixed inputs. No numerical value of \(\sigma\) is extracted. We do not infer that the same argument preserves an arbitrary marked edge.

Suppose otherwise. There is a sequence with \(g=b-a\), \(g/t\to\infty\) and \(b/g\to3\), by taking \(\sigma\downarrow0,\ C\to\infty\) and applying the earlier \(3/2+\eta\) result at every fixed \(\eta>0\). Use a cycle P of length b and rescale its circular coordinate to circumference three by \(3/b\), asymptotic to \(1/g\).

Take a short jump to mean a physical chord or an ear internally off P cheaper than the shorter circular span. Closing with **either** arc forces
\[
              \min(\text{two spans})\ge g+p
\]
in physical edges, at jump cost p. Indeed the longer closure costs strictly below b and hence at most a. Both closures are simple. Take the compact limit of normalized jumps with \(p\le g\), in both orientations, keeping the pairs at limiting jump price zero as in [the path argument](jump_prices.md#2-a-normalized-set-of-short-jumps).
Lift the first coordinate x to the real line, representing the other tip by \(x+h\) with \(1\le h\le2\). Write \(H(x)\) for this set of h. The graph is closed, periodic of period three and
\[
                         h\in H(x)\ \Longrightarrow\
                              3-h\in H(x+h).                    \tag{2}
\]
Every x has a nonempty set. Indeed a clean open arc gives the exact one-window contradiction of [the clean-section proof](jump_prices.md#3-one-open-interval-suffices). For that argument the first shortening on a short walk measured by **circular** distance is a jump, so all the displacement checks hold, without fixing a cutting edge.

For \(0<\delta<1/2,\ h\in H(x),\ h'\in H(x+\delta)\), we have
\[
                 h'\le h-\delta
                  \quad\text{or}\quad h'\ge h+1-2\delta.       \tag{3}
\]
Indeed if \(x+\delta+h'>x+h\), actual tips eventually interleave. The realizing ears of cost \(o(g)\) have disjoint open parts, since a meeting would connect x to \(x+\delta\) cheaply. Use both and the two remaining arcs, omitting the arc between the first tips and the arc between the last tips. This gives a single simple cycle with normalized saving tending to \(2\delta+h'-h>0\), so this limit must be at least one. If the displayed ordering fails we have the other alternative.

## 2. The points with an extremal span

Let R consist of points where H contains 1 or 2. In fact it contains both there, and nothing else.

* From 1 at x, the shifts immediately to the right must tend to 2 by (3). From 2 at x, the shifts immediately to the left must tend to 1. Closedness gives both at x.
* An intermediate value at x would violate (3) when compared to the shifts on the immediate left.

By (2), R is invariant under translation by one. By (3) any two points of R have separation at least \(1/2\) on the line, comparing their unit shifts.

On a compact interval disjoint from R all h are uniformly separated from 1 and 2. Thus only the first alternative of (3) is possible at sufficiently small positive steps. Subdivision shows that \(x+h\) is nonincreasing there, for arbitrary choices at different x. Consequently no such interval has length one. In particular R is nonempty.

Rotate so that \(0\in R\). In each unit of the line either there is no further point of R in its interior or the midpoint is also in R, by separation and invariance. In the former case \(x+h\) is nonincreasing throughout \((0,1)\), with both end limits equal to two. Thus the partner of each \(0<x<1\) is exactly 2. This is impossible since the reversed shift there would be \(1+x\) by (2), whereas \(2\in R\). It remains that R consists of the half-integers, including the integers.

## 3. One closing with three jumps

For j equal to 0, 1 and 2, choose a position \(x_j\) just left of \(j+1/2\) and one partner \(y_j=x_j+h_j\). As these positions approach the specified half-integers, \(y_j\to j+3/2\). In fact
\[
                       y_j>j+3/2
\]
since the partner position is nonincreasing on this open half-unit and an exact half-integer partner violates (2) there. Choose the three positions **fixed** and sufficiently close that, in circular order, the six different tips are
\[
                     x_0,\ y_2-3,\ x_1,\ y_0,\ x_2,\ y_1.
\]
The three gaps between the first and second, third and fourth, fifth and sixth tips are positive and have sum strictly below one.

Take actual realizing jumps along the sequence, each of cost \(o(g)\). Every two have a pair of tips on one of these short positive gaps, so their open parts are disjoint by the same first-meeting check as in (3). The matching of tips is \((1,4),(2,5),(3,6)\). Together with the **other** three arcs this is a single simple physical cycle, in the order
\[
                        1,4,5,2,3,6,1.
\]
Its normalized saving tends to the indicated sum, strictly between zero and one. This violates the gap and proves (1). The freedom to use either side of **each individual jump** was essential for the interval \([1,2]\) in §1.

For the stronger statement retaining a specified edge use [the classification on the line](shared_jump_equality.md). [The finite controls](jump_switch_check.py) and [receipt](jump_switch_check.txt) test the three-jump closing on actual paths around a circle. They do not enforce a common gap on those fixtures.
