# Long windows with many ordinary prices survive a coarse edit

2 January 2027 UTC. A unit pair on its own costs one change. A set of ordinary prices of high enough cardinality, even with large gaps, gives enough **savings** to make the last part of a shortening unnecessary. This allows physical windows of any fixed power below the path length in [the linkage application](timed_prices.md). We use the [tunable edit](edit_target.md#1-a-tunable-edit) and [uneven sumset theorem](../../astra63/uneven_sumsets.md#an-uneven-sumset-test).

## 1. A test on a cycle

Take X simple and dyadic-free on n sites with bisection at \(T=n^{o(1)}\), on the inputs of the tunable edit. Fix \(0<\chi<1/12\). Let C be a simple cycle of length \(M\ge n^{12\chi}\). Mark edge-disjoint intervals of C of lengths \(l_i\), each with a family of simple paths between its tips. The family includes the old portion. All open sites across its options avoid the rest of C. Different families have disjoint open supports and avoid one another's tips. Adjacent windows may share an endpoint. In this section assume the old option has **maximum** length. Let \(A_i\) be the available savings from that maximum, so \(0\in A_i\).

If every retained interval satisfies
\[
        l_i\le M n^{-10\chi},\qquad
        \gcd(A_i)=1,\qquad
        |A_i|-1\ge l_i n^{-\chi},                                \tag{1}
\]
then at sufficiently large n
\[
                            \sum_i l_i<0.7 M .                  \tag{2}
\]
The estimate holds also with a fixed constant times \(M n^{-10\chi}\) in (1). In particular a unit pair anywhere in a family suffices for the gcd condition. There is no density requirement on the unmarked edges.

Suppose (2) fails. Write D for the largest power of two through \(4M/5\), so \(2M/5<D\le4M/5\). Set \(G=\lceil M n^{-2\chi}\rceil\). Shorten from C until first reaching length at most \(D+3G\). Each time at length m use the tunable edit with **current** order m as its comparison scale, parameter \(\nu=\chi\), and this same G. Indeed \(2M/5<m\le M\) before every step and
\[
       m^{2/3+\chi}\le G\le m/2,\qquad
                 F=G^3/m^{2+\chi}\ \ge M n^{-7\chi}.
\]
Each shortening drops \(u\le G\) current edges and inserts \(v\le u/F\) others. It keeps a simple cycle. The sum of all insertions is at most \(2 n^{7\chi}\) since \(v\le 2(u-v)/(M n^{-7\chi})\). The final length m satisfies
\[
                        2G<m-D\le3G .                           \tag{3}
\]

If b final edges are outside C, then \(b\le2 n^{7\chi}\). The number of C edges missing is \(M-m+b\). At most \(2b\) intervals are only partly retained, by the endpoints of the new edges. An interval retained in full is still consecutive in the new cycle because its old internal sites have both their cycle edges. It can lose an option if an open site of that option outside C is now occupied. Such sites on the new cycle number at most b and each affects at most one family. Thus the total length of intact intervals with **every** option usable is at least
\[
              0.7M-(M-m+b)-3b\,\max_i l_i\ \ge M/11
\]
eventually. These choices are jointly usable, reversing any family whose old portion is now taken in reverse.

For these families put \(K=\sum_i (|A_i|-1),\ W=\sum_i\max A_i,\ H_*=\max_i\max A_i\). Then
\[
         M n^{-\chi}/11\le K\le W\le M,\qquad
               12H_*W/K=O(M n^{-9\chi})=o(G),\qquad G=o(W).
\]
The uneven sumset theorem gives every integer from \(12H_* W/K\) through \(W-12H_* W/K\). This includes \(m-D\) by (3). Substituting the corresponding options on the intact portions of this one cycle contradicts dyadic avoidance. This argument counts all lost options at the level of their physical support. It does not assert they avoid the intermediate cycles.

## 2. One path with a cheap return

Fix \(\epsilon>0\), \(0<100\sigma<\epsilon\le1\), and write \(\theta=\epsilon-100\sigma\). In the same host there cannot be a sequence of simple paths P of length \(p\ge n^{\epsilon-\sigma}\) with ends at distance \(n^{o(1)}\) and the following data.

* Edge-disjoint windows of P cover \((1-o(1))p\) edges. They have the same independence as in §1, now relative to P.
* A window of length l has simple options including that portion, of length at most \(l n^{o(1)}\), all through \(n^{\theta+o(1)}\). Its price list contains a consecutive pair and has excess cardinality at least \(l n^{-6\sigma}\), meaning cardinality minus one. All subpower allowances are uniform.

Take a shortest return of length d. Split at successive visits to P, and choose an inclusion-minimal cover of the edges of P by the resulting coordinate intervals. Such a cover exists since the visits connect the two ends. It has multiplicity at most two, since for three intervals meeting in an edge the leftmost and rightmost together suffice on their union. At each chosen interval discard all windows cut at either end or having any open option site on the interior of the corresponding return leg. The interior misses P. The total number of old edges missed in the cover is at most twice the originally uncovered length plus \(O(d n^{\theta+o(1)})=o(p)\). Indeed a site off P belongs to the open support of at most one family and there are at most d legs. Intervals shorter than \(n^{\epsilon-2\sigma}\) cost only another \(o(p)\). Thus one long interval remains with a vanishing uncovered fraction. It and its own leg make a simple cycle. The leg cost is negligible on this scale.

Choose the longest option of every retained window simultaneously on that cycle. The order M thus attained is at least \(n^{\epsilon-2\sigma}\), and the covered fraction is still \(1-o(1)\). Now take \(\chi=8\sigma\). We have \(M\ge n^{12\chi}\), and the new maximum lengths are through \(n^{\epsilon-100\sigma+o(1)}\le M n^{-10\chi}\). Excess cardinality is at least the new length times \(n^{-\chi}\), and translating and reflecting the consecutive pair gives gcd one. This contradicts §1.

## 3. Private ears are enough

For the price hypothesis of §2, it suffices on a window of length l to have at least \(l n^{-5\sigma}\) changes of either of the following two kinds, counting their **combined** number. All elementary option lengths are \(n^{o(1)}\). Their open parts are confined to the window and its private support.

1. Independently available unit increases on disjoint portions.
2. Ears internally off the old path with a unit pair at each, disjoint in their open parts between ears, having different **right** tips along the window. A left tip may be repeated. Each price option here must be genuine, and the selected ears must have distinct edges off the old path. It suffices that each option has an open site.

The selected ears can skip old portions that contain some of the increases. There is no need to select an ear and an increase simultaneously. Either type on its own supplies a unit pair of window prices. If at least half the changes are of the first kind, choose them independently. Otherwise choose one price different from the old span on each of the second kind. Reverse the orientation and apply [bounded changes at distinct positions](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) to the old window and those ears. That gives excess cardinality at least the ear count divided by the product of \(10^{18}\) and the number of different ear prices. All counted paths use at most the old length plus the sum of ear lengths, hence at most \(l n^{o(1)}\). Include also the original window and both costs of an individual ear. Thus the required excess is at least \(l n^{-6\sigma}\) eventually. The theorem counts actual simple paths, without the sum of the ears being itself a path.

The [checks](edit_prices_check.py) and [receipt](edit_prices_check.txt) concern losses of whole families, integer filling and path pricing. The underlying chord theorem and the ambient edit remain separate inputs.
