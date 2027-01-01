# The window itself controls the logarithms

1 January 2027 UTC. This is an alternative to [summation by price classes](quantitative_windows.md). It is useful when the window lies far below the nominal maximum. The proof controls forks on a single realized descent with a common reflection budget. It allows large changes in the maximum when a parallel choice is made.

## 1. Bound

For any integer interval \(I=[a,a+t]\subset[0,p]\), in the notation and physical setting of [signed half](signed_half.md#1-statement), we have
\[
               \boxed{\quad |A\cap I|\ge t/2-CB\log^2(2+t/B).\quad}       \tag{1}
\]
Use \(B=L+E^+\) for a local test. One may use \(B=K\) for proper raw bodies and whole nonbare slots in one enclosing family. In particular the logarithms are independent of \(p/t\). In [the exact third-menu calculation](central_fill.md#1-the-two-directions-at-a-single-target) one may pay the indicated two losses at the actual test width even if the true maxima are much larger. All constants are unevaluated.

## 2. A row of nested prices

Here is a finite estimate. Suppose a list of distinct increasing integer positions \(x_v\) has span at most \(n\ge1\). At each v use a set \(Y_v\subseteq[1,m_v]\) of prices with every suffix of l sites containing at least \(l/2-D\) entries. Suppose \(m_v\ge32n\) and the following simultaneous bound holds, with \(D\ge1\):
\[
 \sum_{u<v}\#\{y\in Y_v:\ \exists z\in Y_v,\quad
               y+z+2(x_v-x_u)\text{ a dyadic}\}\le D^2
                                                    \qquad(\text{each }v). \tag{2}
\]
Then the number of positions is
\[
                                O(D\log(2+n/D)).                           \tag{3}
\]
The Y's need not agree. The restriction on \(m_v\) refers to the span of the tested sublist, with no upper bound on the heights.

Take the last position v of a remaining list. Write \(m=m_v\), \(Y=Y_v\), and r for the positive distances back to its other positions. We may omit \(O(D)\) of these at this step to have **at most D** doubly occupied arguments per distance in (2). Use the power Q with \(m\le Q<2m\), and \(h=Q-m\). For \(2r<h\) the reflection about \(Q/2-r\) compares a suffix of \([1,m]\) with itself, since its ends are \(Q-2r-m\) and m. It has radius \(m-Q/2+r\ge r\). For \(r\ge 2h\) use the power \(2Q\) instead. The suffix begins at \(2Q-2r-m\ge1\) and the radius is \(r-h\ge r/2\). When h is zero use only this second rule.

At either licensed suffix there are at most \(3D\) doubly empty sites as well. This follows by adding the two lower counts and using the double occupancy bound. Hence membership in Y reverses about the indicated center except at \(O(D)\) distances in the radius. For a group of r values using a common power with radius at least the group's diameter, the [three-midpoint argument](remote_trimming.md#2-two-elementary-rules) on Y gives \(O(D)\) values. The centers shift by exactly the differences of r's. In particular a doubling class of \(r\ge2h\) costs \(O(D)\) on subdivision into two halves.

Here are the details preventing a second logarithm. Write R for the current span and stop by spacing when \(R\le 8D\).

* If \(h>2R\), all the distances use Q with radius at least r. Summing over doubling classes above D and using spacing below costs \(O(D\log(2+R/D))\), and we are done.
* Otherwise \(h\le2R\) and \(m-Q/2=(m-h)/2\ge R\). Thus the small distances \(2r<h\) cost only \(O(D)\) **together**. The large distances \(r\ge2h\) cost \(O(D(1+\log_+(R/\max(h,D))))\). If \(h\le D\) finish by spacing on the remaining distances.
* Retain only the positions with \(h/2\le r<2h\). They have span \(R'\le\min(3h/2,R-h/2)\le 3R/4\). The omitted positions, including v, cost \(O(D(1+\log(R/\max(R',D))))\) at this step since \(R'\le3h/2\). Reapply the argument to the retained list, whose last position can have an entirely different menu and height.

The span contracts by a fixed factor and the logarithmic differences telescope. This proves (3). There is no charge proportional to the original range of heights.

## 3. Descent through one partial request

Work first at a proper raw with maximum p and target T at most p. At any current target t below a large fixed multiple of K use its minimum when needed and stop, for loss \(O(K)\). Else take the process of [one partial child](../astra63/unclipped_windows.md#4-one-partial-child-and-a-cutoff-for-expensive-steps). In a rigid opening use one maximizing template. In a parallel opening take the unique alternative of maximum at least t if unique, and use a fair choice at a fork where both reach t. All the template minima are \(O(K)\), below t. Start each individual raw at minimum, distribute to maxima greedily in a fixed order and continue just into the partial raw, if any. The surplus full terms and terms assigned minimum have genuine choices of those prices. Thus for this proof we may use **the whole target drop** as a reference advance. With \(F_v=T-t_v\) at a visited node v the sets \(F_v+A_v\) are nested on a ray. Indeed the dropped part uses only full prices, minima and true units. No partial price is asserted to be attainable.

There is a realization such that for every visited v, at every \(y\in A_v\), at most \(O(\log(2p))\) earlier forks u have
\[
                    y+z+2(F_v-F_u)\text{ dyadic for some }z\in A_v .       \tag{4}
\]
This is [the survival estimate](../astra63/unclipped_windows.md#6-counting-the-prefix-and-controlling-all-forks). For completeness fix one integer \(a\in[1,p]\). At a fork where just one alternative retains a in the common translated coordinates, surviving the choice has conditional probability at most one half. When neither retains it, it is lost. Loss is permanent. Thus survival at l such forced choices has probability at most \(2^{-l}\). Union over a suffices. For (4) use \(a=F_v+y\). At u the unchosen alternative cannot carry a, because the chosen one carries \(F_v+z\) and adding the two in u's coordinates would give a dyadic on the two different physical alternatives. This test does not require using one terminal menu twice in a cycle.

On the realized ray count the continued plain forks in a target range \(s\le t<2s\). Their F coordinates are distinct because each such step advances by two. Divide the range into at most a fixed number of intervals of span \(\le s/32\). Use (2) at the actual Y of each such v. The suffix loss is \(O(K)\) by [signed half §4](signed_half.md#4-the-bounded-frontier-for-a-suffix). Also \(m_v\ge s\) and the left side of (2) is at most \(C p\log(2p)=O(K^2)\) by [the earlier near-linear price theorem](../astra63/nearly_linear_prices.md), even for the **whole** menu. Therefore (3) gives
\[
                     O(K\log(2+s/K))
\]
continued plain forks on this target range in total. The same realization works for every range. Summing over doubling ranges through T costs \(O(K\log^2(2+T/K))\).

## 4. Nonplain charges on a nonmaximizing descent

We justify the other costs on **any** ray, without assuming the full maximum decreases by only the reference advance. For a transition let U be the entire movement menu to the chosen child, \(\Delta=\max U\). As in [the movement inputs](../astra63/unclipped_windows.md#2-inputs-and-the-diameter-cut), all these movements on a descent add independently. Each nonplain one has linear excess cardinality relative to \(\Delta\) and either a unit pair or a bounded maximum and a difference of two.

Again take calls with \(s\le t<2s\), \(s\ge C_0K\), divided into a fixed number of intervals of width \(s/32\). The last transition out of any such interval, or the terminal calculation, can be charged separately. In one interval the sum of references on the transitions with both ends in it is at most \(s/32\). The final child there has maximum at least s, and each parity is present on every interval of \(C_2K\) sites of its nominal range by [unclipped windows](../astra63/unclipped_windows.md#2-inputs-and-the-diameter-cut).

On any one such stretch,
\[
                      \sum_{\rm nonplain}\min(\Delta,K)=O(K).             \tag{5}
\]
Here the reference bill may be much smaller than the maximum bill, so we give the step needed beyond [the maximizing proof](../astra63/half_branch.md#3-paying-all-small-movements). No sublist of the movements can provide an interval or step-two progression of width \(4C_2K+8\) with lower end at most \(s/8\). Indeed fix the other movements at references and close the first parent at a true minimum exterior of cost at most K. Adding the last child now covers a full interval from \(O(K)\) above the resulting lower translation to at least \(s-O(K)\) above it. Use either parity as necessary, matching from the previous \(C_2 K\) sites at each target. The translation costs at most \(s/8+s/32+K\), giving a dyadic for \(C_0\) large enough.

For bounded movements without unit change, enough of them, stopping at \(O(K)\) terms, immediately give this progression at total price \(O(K)\). For unit movements of maximum at most \(C_3 K\), if their summed maxima exceed a sufficiently large fixed multiple of K, take a first sublist through that multiple. Their combined diameter is at least a constant times the summed maxima, and [uneven interpolation](../astra63/uneven_sumsets.md#an-uneven-sumset-test) costs \(O(C_3 K)\) at the two ends. Thus we get the prohibited interval at cost \(O(K)\). Take \(C_3\) large enough that every larger movement has a template with some other raw of maximum at least \(C_4K\), by raw clipping. All the other outside costs at minimum are \(O(K)\). At the raw use the quarter-count through \(C_4 K\) and the cheap unit pair from [unclipped windows §§2,7](../astra63/unclipped_windows.md#7-the-last-bad-scale-and-all-windows), taking \(C_4\) sufficiently large first. These are actual movement subsets of maximum \(O(K)\), unit change and excess cardinality \(\Omega(K)\). A sufficiently large **constant** number suffices for the same forbidden interval at cost \(O(K)\). The constants in these three applications are chosen before taking \(C_0\). This proves (5).

For any one call the excess cardinalities (cardinalities minus one) of the nonempty child prefixes add in the parent up to the requested target. When a continued step is plain and not a fork, the opposition gives a fresh price through t by [the plain gain](../astra63/width_absolute_half.md#3-counting-the-plain-gains), exactly enough for the two units. Charge one at the counted plain forks. At nonplain transitions with \(\Delta\le K\) just pay \(\Delta\). At every remaining nonplain transition, every last transition charged separately and the terminal calculation, the prefix count loses only \(O(K)\) beyond the partial child's deficit. Indeed raw clipping pays the units, all unfilled minima and all but boundedly many full terms at total \(O(K)\). For the other full terms use (3) of [signed half](signed_half.md#3-the-side-terms-and-the-total-count). By (5) the nonplain bill is \(O(K)\) per target range. This proves (1) on prefixes. A root target below its minimum is covered by increasing the constant.

## 5. Placement

Use exactly [the bounded frontier and interval placement](quantitative_windows.md#4-placing-any-interval) for the remaining assertions. In that proof the prefixes used to place an interval of length t have targets with **sum at most t** on the proper raw antichain. At an unqualified root or serial passage the reduced proper intervals after the trims and expansions have length at most \(t+O(B)\). Their number is bounded. Use \(b\log^2(2+(t+O(B))/b)=O(B\log^2(2+t/B))\) for \(0<b\le C B\), which follows by boundedness of \(x\log^2(1/x)\) on \((0,1]\). This proves the stated version. No inequality for arbitrary intervals was inferred by subtracting lower bounds on suffixes.
