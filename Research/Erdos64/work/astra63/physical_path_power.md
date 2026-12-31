# A fixed power saving for every path in a two-connected physical graph

31 December 2026 UTC. This uses [the circumference power saving](physical_circumference_power.md) twice, [the vine](vine_triples.md#a-vine-and-the-path-intervals-it-omits), [diagonal jumps on a ladder](vine_diagonals.md#few-ranks-have-any-long-jump) and [the terminal interval estimate](linear_omission.md#1-statement). At an isolated rung we restore its entire neighboring rail window, including every incidence there from that rung component. This keeps the number of new low sites small even when one rail site has arbitrarily large degree.

## 1. Statement

Let N be the least one-defect order, allowing infinity. Let G be finite, simple, dyadic-free, 2-connected and of order \(n\le 2N\). Suppose G has at most \(C_0n^{1-\epsilon}\) sites below degree three for some fixed \(C_0\) and \(\epsilon>0\). There are constants \(C,\xi>0\) depending only on those two parameters such that
\[
                     |E(P)|\le C n^{1-\xi}
\]
for **every** simple path P of G. There is no degree bound. Thus the same length bound holds after any deletions, without rechecking degrees. The estimate is relative to original order n. As with the circumference bound it does not exclude a finite first minimum.

Write c for circumference and z for the low count. By the cited circumference result, choose a fixed small \(\delta\in(0,1/20)\) such that, for large n,
\[
                            c+z\le n^{1-5\delta}.
\]
Apply the same theorem with parameters \(C_0'=1,\epsilon'=\delta\), obtaining an exponent \(\eta\in(0,1/2)\), decreasing it if necessary. Use any \(\xi\in(0,\delta\eta)\). Suppose that \(m=|E(P)|\ge n^{1-\xi}\) along a growing sequence.

## 2. A ladder with most of the length on its rungs

We recall the construction to specify which contacts will be counted. Number P from 0 to m. A bypass has distinct ends on P, no other P site and no P edge. At every interior position an open spanning bypass exists by 2-connectivity, where spanning means its ends lie strictly to either side. Indeed use a path from 0 to m avoiding that site and compare successive hits on P.

Take the bypass \(x_1=0\) to largest possible \(y_1\). Successively take a bypass from \(x_{j+1}<y_j\) to largest possible \(y_{j+1}\), stopping at \(y_h=m\). The right ends increase strictly and \(y_{j-1}\le x_{j+1}\) whenever defined, with \(x_2>0\). Bypass interiors are pairwise disjoint since an intersection would have allowed the earlier bypass to reach the later right end. A single bypass would close the entire P, impossible.

The bypasses, joined by the path intervals
\[
                 [0,x_2],\quad [y_j,x_{j+2}],\quad [y_{h-1},m],
\]
make one simple cycle as in the vine proof. One arc from 0 to m uses the odd bypasses, the other the even ones. The omitted edges are the intervals \([x_{j+1},y_j]\). Each joins the two arcs, is off them internally, and has length at most c by closing with a cycle arc. The number of intervals is at most c. Within each index parity these intervals are vertex-disjoint and their tips are strictly ordered the same way along both arcs.

Choose one parity and one dyadic length class \([L,2L)\) containing k omitted intervals, so that
\[
                     kL\gtrsim m/\log(2n).
\]
Both \(k,L\ge n^{4\delta}\) for large n, since \(k,L\le c\). The chosen intervals are rungs of ranks \(1,\ldots,k\) in the two common forward orders. As rails A,B use the subpaths of the respective arcs between their first and last chosen tips. The rails are disjoint, with combined length at most c. Denote their rung tips by \(a_i,b_i\) and give the whole i-th rung coordinate i. Interpolate strictly along the gaps on the rails.

## 3. Isolation with no bound on degrees

Call a path additional if its distinct ends lie on the ladder, it misses the ladder internally and uses no ladder edge. All edges of G are permitted so long as these conditions hold. The following consequences of the diagonal-jump proof use no further hypotheses.

* Apart from \(O(c/L)\) ranks i, no additional path from an interior site of rung i reaches a ladder site with coordinate distance at least eight.
* Apart from \(O(c/L)\) ranks i, the component of \(G-(A\cup B)\) containing the interior of rung i contains no other selected rung interior.

For the first assertion, any additional path has coordinate span at most \(\lceil c/L\rceil+3\). Otherwise close it by advancing through the intermediate ranks, using those rungs as switches except for at most one to reach the correct rail. At an end inside a rung take a portion of that rung to a rail tip. This would be a simple cycle longer than c.

Group additional paths by components outside the ladder, with each single unused edge making its own group. In each group witnessing the first exception take a path of greatest span subject to one end being in a rung interior. For coordinates \(u<v\), all the group's contacts lie within \(v-u\) of that interior endpoint, by maximality and connectivity. Place the closed integer interval \([\lfloor u\rfloor,\lceil v\rceil]\) of width w. All groups whose intervals touch either extreme rank together cost \(O(c/L)\) ranks by the span bound. Among remaining intervals keep a disjoint collection greedily in decreasing width. All exceptional ranks in these groups lie within twice the respective selected widths of selected intervals: each discarded interval meets a selected one of at least its width.

In each selected interval use the additional path, taking partial end rungs if needed to get two jump tips on different rails. Extend this jump on its two rails to the lower and upper boundaries, respectively. Connect the remaining two boundary sites by advancing through the largest odd number of rungs with ranks strictly between u and v. There are at least \(w-1\) such ranks and these switches cost at least \((w-2)L\). The two paths are disjoint, since the moving path initially and finally uses the rail opposite the jump, and all switches are strictly intermediate. Use both paths in every selected window, following the rails elsewhere. Their additional interiors are in different groups. The extreme rungs close the resulting two tracks in one simple cycle for either accumulated pairing. Hence \(\sum w\le 2c/L\), proving the first assertion.

For the second assertion take a rank i not lost to the first. If another rung interior can be reached off both rails, take the portion between the last visit to i and first visit to a different rung. This is an additional path and the two ranks differ by less than eight. Join its ends to the two A tips of the respective rungs or to their two B tips. The lengths of the two possible returns sum to at least \(2L\), so one has length at least L. Discard the boundedly many ranks within eight steps of the extremes and select remaining such i greedily at pairwise rank distances above 32. The selected returns have disjoint ladder portions, and a common additional interior outside the ladder would link two of these starting rung interiors, impossible by the first restriction. Replace the corresponding disjoint intervals on the two rails by all the selected returns. The two extreme rungs again close a simple cycle. Thus there are \(O(c/L)\) ranks to discard in all. This justifies both assertions without using any bounded-degree part of the original triple argument.

## 4. The physical window and its two caps

Keep nonexceptional i with \(9\le i\le k-8\). There are \(k-o(k)\), since \(kL\gg c\) with ratio tending to infinity. Write \(W_i\) for the component in the second assertion. These components are disjoint. **Every** rail neighbor of \(W_i\) has coordinate within eight of i. Indeed for a contact other than the two own tips take a path in \(W_i\) to its first hit on the rung and add the contact edge, obtaining an additional path by isolation.

Use the actual graph \(X_i\) induced by \(W_i\) and both closed rail windows from rank \(i-8\) through rank \(i+8\). Denote its order and low count by \(n_i,z_i\). Then
\[
             n_i\ge L,\qquad \sum n_i=O(n),\qquad
                                 \sum z_i=O(c+z).
\]
The open components retain every incidence, and a rail site is in at most 17 of the windows. All rail sites in these tests can be counted as low. This is why we did not discard edges to the rails as if the number of sites losing a neighbor there were bounded by the length of those rails.

Delete the \(O(1)\) tests of order at least N and require
\[
                        n_i\le L n^{2\xi},\qquad z_i\le L n^{-\delta}.
\]
Only \(o(k)\) additional tests are lost since \(kL\gtrsim n^{1-\xi}/\log(2n)\). In particular \(z_i\le n_i^{1-\delta}\). The circumference \(c_i\) of each surviving \(X_i\) satisfies
\[
             c_i\le C' n_i^{1-\eta}\le C' L n^{2\xi-4\delta\eta}
                              =o(L)
\]
uniformly. This is the second use of the circumference theorem, which allows \(X_i\) to have cut vertices.

A right cap means a simple path in \(X_i\) from \(a_{i+8}\) to \(b_{i+8}\). A left cap uses \(a_{i-8},b_{i-8}\) instead. Either choice has a maximum of at least L by approaching rung i from that face and using the rung. The window is connected and of order below N. By [linear omission](linear_omission.md#1-statement), for each of the two pairs its actual path lengths contain an integer interval \([u,v]\) with
\[
                     v-2u\ \ge\ c_0 L-C''(c_i+z_i+1)
                                    \ \ge\ c_0 L/2
\]
for a fixed \(c_0>0\) and all sufficiently large n. We will use just one cap of any window.

## 5. Closing two facing windows

Select \(\Omega(k)\) surviving indices at pairwise rank distances greater than 16. Consecutive selected windows have intervening rail segments of summed lengths at most c over all the gaps. Since \(c=o(kL)\), some consecutive i,j have a gap of combined length \(w=o(L)\). Take a right cap in \(X_i\), the two joining rail segments, and a left cap in \(X_j\). Each choice gives a simple cycle. The two windows are disjoint including their contact sites, and each gap meets a window only at its designated tip. Other unused edges in G do not matter.

The cycle lengths therefore contain an integer interval of excess at least \(c_0L-w>0\), forcing a dyadic. This proves the path assertion. In particular the long-rung argument did not use a simultaneous through state and a cap in any one window, or a repetition of the same rail vertex to restore different open components.

The [finite control](check_physical_path_power.py) and [receipt](check_physical_path_power.txt) test the two-track exchanges and the final cap layout. They illustrate the geometric reductions, with no formal verification of the asymptotic inputs.
