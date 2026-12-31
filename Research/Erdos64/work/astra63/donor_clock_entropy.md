# Sublinear total for ordinary nonplain movements on the scale of the initial price

31 December 2026 UTC. Written argument using [ordinary movements and their centered interpolation](polynomial_nested_depth.md#2-the-real-moves-and-the-arithmetic-data), [the incompatible split](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge) and [a fixed bounded donor](donor_trim.md#setup). This estimate measures **no part** of the opposed caps in the budget. It does not bound the number of plain moves by itself.

## 1. Result

Take any actual descending chain of elementary moves between raw ordinary bodies of order strictly below the one-defect minimum N. The initial true terminal maximum is at most p. No maximizing choice is required on the chain. Put \(\Delta_i\) equal to the maximum through advance conditional on following the chosen child, including all physical leads, joins, raw siblings and shore turns as in the movement definition. Call a step active when it is not a plain parallel advance by two.

For every \(0<\epsilon\le1\),
\[
             \sum_{i\ {\rm active},\ \Delta_i\le p^{1-\epsilon}}
                           \Delta_i
          =O_\epsilon\left(p\,\frac{(\log\log p)^{3/2}}{\sqrt{\log p}}\right).        \tag{1}
\]
Here and below bounds of this form concern sufficiently large p. At fixed \(\epsilon\) the proof uses \(t\to0\) and \(t^2\log p/\log^3(2/t)\to\infty\) to exclude a sum of at least \(tp\). In particular the **number** of active moves is \(O(p(\log\log p)^{3/2}/\sqrt{\log p})\), by applying the formula with \(\epsilon=1/2\) and charging all larger steps directly. Every choice attaining one through maximum at each move occurs together on a terminal template, so that
\[
                              \sum_i\Delta_i\le p.
\]
Opposed branches need not be on that template. The estimate remains meaningful when even the sum of the cross minima is much larger than p.

## 2. Obtaining the prices at marked levels

Use the actual \(u_i\), centers \(\lambda_i\), cumulative positions \(X_i=\sum_{k<i}\lambda_k\), prefix sums \(F_i=\sum_{k<i}u_k\), and constants \(\theta,A\) of [centered interpolation](polynomial_nested_depth.md#3-centering-the-ordinary-and-even-summands). Thus \(1\le\lambda_i\le\Delta_i\) and \(\lambda_i\ge\theta\Delta_i\). The actual through sums on any sublist of active moves of total maximum L, each of maximum at most U, realize all integers of their reference parity within \(\theta L/2-AU\) of the sum of their centers. Any movement with \(\Delta_i>U\) can be fixed at its actual center as long as U exceeds a sufficiently large absolute constant. For use at \(U<\) that constant replace U throughout by the constant. This enlargement can only increase the mass to be bounded.

Keep the same two reference tracks of each move. We need one connector between them, internally off the tracks. For a connector of true price \(p_i\) let \(a_i\in[0,u_i]\) be the sum of distances to its hits from the outer poles, measured along the tracks. For \(i<j\) the actual cycle tests are
\[
                  p_i+u_i-a_i+\sum_{i<k<j}U_k+p_j+a_j,         \tag{2}
\]
where \(U_k\) denotes the full movement menu. Equal bits \(F_i+p_i+a_i\bmod2\) ensure an even reference sum. When the endpoints have \(\Delta_i,\Delta_j\le U\), the center of (2) differs from
\[
                         X_j-X_i+p_i+p_j
\]
by at most \(3U\). This uses genuine cap substitutions on two levels. No connector is used at an intermediate level.

There is always one of the following choices, fixing the two hits once.

1. A connector costing at most \(4\Delta_i+2\).
2. A connector costing \(c_i+B_i\), where \(0\le c_i\le 2\Delta_i+2\), and \(B_i\) is the full terminal menu of an ordinary connected pole H with bivalent terminals, all other sites full. H is private to this step except possibly at its two poles. The interior vertices used by different such poles are disjoint. Its maximum is at most p.

For a parallel split this is the opposing unit or the two leads and the intervening pole. For rigid e,g with an incompatible nonbare slot h use the two expanded shores of the three-edge cut. In each nonsingleton one the h contact lies on an e-to-g path by 2-connectivity, hence has an approach to the chosen track of length at most \(\Delta_i\). Stop at the first hit. Use the whole h slot, stripping only its optional two exterior leads for the definition of H. The rest of h is exactly a connected ordinary pole with the degree conditions above. An e-terminal template using h bounds its maximum. Different levels are nested inside the chosen slot and do not use these other open interiors.

In the remaining rigid case put \(t=\max V\le\Delta_i\) for the maximum linkage total outside e and g. Each compatible logical edge has a representative linkage through it. Thus in the expanded remainder its ends and every site of the chosen passage on it have distance at most t to **one** of the two reference tracks, by a suitable linkage and substitution of precisely that passage. Indeed the linkage starts on these tracks. The same applies to compatible bare edges. There is at most one incompatible edge and it is bare. The remainder is connected, so choose a simple logical path between the two track sets and expand its slots. At every site of this path the distance bound holds, apart from no internal site on a possible single incompatible bare edge. To be explicit, take the path from the reference track sets themselves, so both ends of a lone incompatible edge lie either in those sets or on compatible steps of the path. Somewhere along the path adjacent sites see opposite reference tracks within t, unless a single site sees both. The shortest track-to-track connector therefore has length at most \(2t+1\). This reasoning includes a common mark end with one trivial track.

Choose a fixed ordinary donor H' of bounded order \(v\ge4\) as in [the donor setup](donor_trim.md#setup). With \(D\to\infty,\ D=o(p)\), for a pole H in case 2 with at least \(p/4\) spare sites of licensed order there is an actual connector
\[
       p_i=c_i+Q-\tau,\qquad
              \frac{D}{128v}\le\tau\le\frac D{32},\quad Q\le2p
                         \text{ a power of two}.               \tag{3}
\]
Indeed put H and \(\lfloor D/(64v)\rfloor\) copies of H' on a fresh ring with unit joins. This uses fewer than the spare sites, raises the bivalent terminals and creates no dyadic internal to a constituent. The forced dyadic therefore traverses H and every donor once. The cost of the donors and all joins is in the indicated range. Only the price on H is used back in (2).

One may assume \(p\) is the actual maximum at the start of the descent, or at most twice that maximum. For a more general price budget use the result at twice the actual maximum if it is large, first checking the threshold \(\Delta_i\le p^{1-\epsilon}\). Equivalently, if the actual maximum is below \(p^{1-\epsilon/2}\) the assertion is immediate, and otherwise one can use exponent \(\epsilon/2\) at the actual maximum. To simplify the proof henceforth let p be the actual initial maximum. Its order is at least \(p+1\). By disjointness of the open parts of the H's at most two of them require omission for the order test (3). Indeed at most two have more than half the initial order minus two interior sites for large p. A loss of \(O(U)\) in any ensuing weight count is harmless. No simultaneous comparison is used.

## 3. Bins, their mass and their entropy

Write \(U=\max(U_0,p^{1-\epsilon})\) for the cutoff of §2. It is enough to rule out along any sequence a weighted mass at least \(tp\), with
\[
                t\to0,\qquad
                   t^2\log p/\log^3(2/t)\to\infty.              \tag{4}
\]
Indeed if (1) fails choose t no larger than the mass ratio and tending to zero, with \(t\sqrt{\log p}/(\log\log p)^{3/2}\to\infty\), which satisfies (4). We fix \(\epsilon\). All constants below are absolute, except for dependence on the fixed inputs already listed. Logarithms in entropy calculations are natural.

For a chosen subfamily of marked active moves of maxima at most U, weight each by putting \(\lceil\lambda_i\rceil\) sample points at \(X_i+q\), for integers \(0\le q<\lambda_i\), all before the next origin. They are not new graph contacts. The total number k lies between \(\theta\sum\Delta_i\) and \(\sum\Delta_i\) for this subfamily, and any unit interval contains at most two. In each use assume \(k\ge\theta tp/6\). Use as ambient interval \([0,P)\) with P the smallest power of two at least \(p+1\). Divide cells repeatedly into K equal children, where K is the smallest power of two exceeding
\[
                          10^{12}v/(\theta^2 t).
\]
We use levels where the cell length D satisfies \(D/K\gg U\); all uses have \(U=o(D/K)\). Call a cell good if it has at least \(kD/(100P)\) points and every child has at least \(1/(2K)\) of its parent's points.

At a uniform sample point the sum over **all levels down to unit order** of the probabilities that its own cell has some deficient child (relative to the parent count) is \(O(K\log(2/t))\). Here is the elementary entropy calculation. At each nonempty cell with child proportions \(r_j\), the relative entropy to the uniform proportions is \(\sum_j r_j\log(Kr_j)\). This equals the sum over j of
\[
                  \frac1K\,[z_j\log z_j-z_j+1],
                         \qquad z_j=K r_j.
\]
Each contribution is nonnegative, with the usual zero convention, and one deficient child contributes at least \(1/(10K)\). The expected sum telescopes to the expected logarithm of final density divided by initial density. Stop at the last cell length at least one, where the number of points is at most four times the length. The upper bound on the sum is therefore \(\log(4P/k)\). At each level separately the probability of failing the first density condition is at most \(1/100\), by summing the size cutoff over its cells. In particular in any group of
\[
                         m\gg K\log(2/t)                       \tag{5}
\]
levels, with the quotient tending to infinity, at least \(9m/10\) of the expected level visits of a uniform point are to good cells.

In a good cell each child contains at least \(\theta tD/(4800K)\) points. All those in a given spatial subinterval arise from moves starting at most U before that subinterval. In particular if two sample points are separated by at least \(D/(256v)\), all the marks in complete children strictly between them, omitting the two nearest children on either side, belong to strictly intermediate movements. There are at least \(K/(512v)\) such children, since \(U=o(D/K)\). Hence the total maximum of the active moves at most U strictly between the endpoints is at least
\[
                             \theta tD/(3\cdot10^6 v).
\]
Vary all such moves, fixing all other interior moves at their actual centers. By §2 the available radius of the reference parity is at least \(100D/K\) at large p. The estimates use all intermediate active moves irrespective of whether their samples have been marked.

## 4. Dismissing cheap connectors

Set
\[
               \delta=\frac{\epsilon}{10^6K\log K}.
\]
By (4),
\[
       \delta\log p\gg K\log^2 K,\qquad
                     U=o(p^{1-\delta}/K).                      \tag{6}
\]
Call a step cheap if the first connector in §2 or the cheapest price from the second case there is at most \(p^{1-\delta}\). If the active steps below the cutoff with such a choice have total maximum at least \(tp/2\), give them these references and retain a larger weighted bit class from §2. The sample count satisfies the bound of §3. Use all levels with
\[
                 p^{1-\delta/2}\le D\le p^{1-\delta/4}.
\]
Their number is \(\delta\log p/(4\log K)+O(1)\), enough by (5)–(6). In a good cell choose points in the children starting at the relative fractions \(1/4,3/4\). Their true origins differ from the separation \(D/2\) by at most \(D/K+2U\). The endpoint prices, the endpoint errors of §2 and this positioning error together are less than \(10D/K\), since \(Kp^{-\delta/2}\to0\). The two endpoints have the same bit, so §3 forces the actual dyadic \(D/2\) in (2). This rules out the indicated cheap mass.

We now keep just the remaining active moves at most U, omitting possible order failures as in §2. Their mass exceeds \(tp/3\). Every retained move has the second type of connector and
\[
                           \min B_i\ge p^{1-\delta}/2.           \tag{7}
\]
Indeed the price \(O(U)\) in the first case is already cheap, and so is the omitted \(c_i\) allowance on its own.

## 5. Cumulative colors

For the new sample family use all levels with
\[
                 p^{1-\epsilon/2}\le D\le p^{1-\epsilon/4}.
\]
Number them from fine to coarse. There are \(m=\epsilon\log p/(4\log K)+O(1)\), again sufficient for (5). At every sample point on every level choose (3) for the associated original move at this D. Use a single choice per move per level. Color that point with the pair
\[
                    \left(Q,\;F_i+p_i+a_i\bmod2\right).
\]
By (3) and (7), the total available palette has size
\[
                               q\le 4\delta\log p+10.           \tag{8}
\]

There is a specific restriction inside every good cell on each color which appears there at the current level. **One whole child contains no point which has ever received that color at a finer level.** Indeed pick a current occurrence s of the color from movement i. Choose the point \(s+\tau_i\) or \(s-\tau_i\) in this cell going toward the side with more room. Take its child J, which is at distance within \(D/K\) of the specified displacement from s. Each point in J differs from s by at least \(D/(256v)\). If one of them was assigned the same color before, at scale at most \(D/K\), use that earlier offer on its true move j. The two discounts are \(\tau_i\) and \(\tau_j\le D/(32K)\), and the true origin separation differs from \(\tau_i\) by at most \(D/K+2U\). Thus in (2), with the moves taken in their actual order, the center is within \(10D/K\) of \(2Q\). This uses \(c_i,c_j\le2U+2\). The parity bits agree. Section 3 forces \(2Q\), a forbidden dyadic. The argument in either order uses two separate physical caps. The missing child concerns only the prior occurrence of this color, not prior choices by all points simultaneously.

Fix one color. Let its old set just before each level consist of all points that have received it earlier. These sets can only grow. On every child take the proportion \(x\in[0,1]\) of its points in that old set. Give the child the potential
\[
                          \psi(x)=x\log x-x+1,
\]
again using the zero convention. Ignore empty children. Passing to the parent cell and averaging these proportions decreases the mean potential by convexity. Adding at this level any new points of the color decreases it further, since \(\psi\) is nonincreasing here. All means are with the sample-point probabilities, including across different cells. Consecutive levels are adjacent in this K-ary subdivision.

If the cell is good, carries the color currently, and a child has no old points of this color, the averaging alone drops potential by at least \(x_0/(2K)\), where \(x_0\) is the old proportion of the whole cell. Indeed the missing child has mass \(\lambda\ge1/(2K)\). By convexity on the remaining children the drop is at least
\[
            \lambda\psi(0)+(1-\lambda)\psi(x_0/(1-\lambda))
                   -\psi(x_0)=-x_0\log(1-\lambda)\ge x_0/(2K).
\]
In particular the fraction of the cell's points receiving this color **again** now is at most \(2K\) times that drop. Over all cells and levels, the expected number of good-cell repetitions for a uniform point is thus at most \(2K\) per color, since the initial potential is one and the final one nonnegative. The first assignment costs at most one more. This calculation uses a single increasing set for each color. Summing a separate logarithmic cost for each new set at each level would not suffice.

By (5) we conclude
\[
                     9m/10\le(2K+1)q .
\]
This contradicts (8) and the choice of \(\delta\), since \(m\sim\epsilon\log p/(4\log K)\) and \(K=o(m)\). This proves (1).

[Finite checks](check_donor_clock_entropy.py) and [receipt](check_donor_clock_entropy.txt) concern the potential, placement and scale estimates only. The argument uses the true opposing cap price at each endpoint of one tested cycle, never their total over the chain. It leaves the possibility of a sparse bank of active movements and long plain stretches whose only available power prices are large.
