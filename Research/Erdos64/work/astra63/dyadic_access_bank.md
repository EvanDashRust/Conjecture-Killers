# Private paths that can realize a power, across different powers at once

29 December 2026 UTC. This rederives the existing [signed connector bound](signed_connector_packing.md) with a short alternative proof of the multiplicity test and records the exact exclusion used in [short logical packing](short_logical_packing.md). It applies to unequal and arbitrarily large physical lengths. A different route is needed for a dyadic price far outside the available interval unless that price is itself covered by a qualifying interval.

Use a simple logical graph with private slots. Independent sums around a simple cycle give actual simple physical cycles and avoid \(4,8,\ldots\). Let \(Y\) be a set of \(y\) labels, with \(y<N\) for the [one-defect comparison](terminal_comparison.md#exact-reduction). Let paths join **different** members of \(Y\), with disjoint open interiors outside \(Y\) and no shared edges. Each path supplies a full interval \([l,u]\) of actual lengths with
\[
                        2l-u\le s,\qquad s\ge1
\]
and that interval contains some power of two at least **two**. Use an integral \(s\). Each route of at most \(s\) logical steps of bare edges and slots carrying \([a,2a+1]\) satisfies the signed bound. The guaranteed interval still needs to contain a power. Let \(K\ge1\) be the edge-to-order threshold for a balanced \(K_4\) subdivision as in [the pinned count](pinned_density.md). The number of paths is at most
\[
               \bigl(3K+2\lceil\log_2(4s)\rceil\bigr)y .        \tag{1}
\]

## Small lower prices

For \(l<2s\), take the first power at least \(\max(2,l)\). It lies in the interval and is at most \(4s\). At each one power \(D\), two paths on one pair of labels would give a simple physical cycle of length \(2D\), impossible. Every simple cycle of dyadic length in this projection would lift with multiplier \(D\). Thus each projection is simple and dyadic-free and has fewer than \(N\) sites. It is 2-degenerate, so at most \(2y\) edges suffice per power. This comparison is made only on one fixed multiplier at a time.

## Large lower prices

Keep one representative per pair with \(l\ge2s\). The simple graph of representatives has at most \(Ky\) edges. Indeed in a balanced \(K_4\) subdivision, if a branch uses \(p\) representatives it has lower at least \(2ps\) and signed cost at most \(ps\). This is precisely the [seven-interval obstruction](disjoint_rails_loss.md#seven-intervals) with \(B=ps\). The turns are at actual labels and the interiors of all the representatives are private. Existence of such a subdivision above an absolute threshold follows from [Luan, Tang, Wang and Yang](https://arxiv.org/abs/2204.12012).

There are at most **three** such paths on a fixed pair. Otherwise choose one available power on each of four of them. They must all differ by the parallel-pair test. Write \(D_1<D_2<D_3<D_4\) in the corresponding intervals. Every \(i<4\) gives a real cycle interval by addition to interval four. It contains \(D_i+D_4\), strictly between \(D_4\) and \(2D_4\). Hence
\[
               l_i+l_4>D_4,\qquad u_i+u_4<2D_4.
\]
The first inequality for \(i=1\) gives \(D_4-l_4<l_1\le D_1\). The second for \(i=3\) gives \(2(D_4-l_4)>D_3-s\ge4D_1-s\), impossible since \(D_1\ge2s\). This proves (1). Three is possible in the interval calculation alone, for example the intervals \([8,12],[10,16],[25,46]\) at \(s=4\). All three pair sums avoid powers. No existence of a real body with these menus is asserted.

## Local exclusion after a cut

Take a maximal such packing among the \(Y\)-to-\(Y\) paths with at most \(s\) logical steps and meeting \(Y\) only at the ends. For every active slot one may first fix one actual weak interval, or permit the choice of interval separately for each candidate path. Delete the union \(B\) of the open interiors in the packing, of size at most \(s\) times (1). For any remaining path of at most \(s\) steps with nonempty open interior outside \(Y\cup B\) and distinct ends in \(Y\), a power hit within the stated intervals is impossible. Such a path would extend the packing. The nonempty interior ensures it cannot reuse a packed direct edge. For paths returning to a **single** member of \(Y\), require a genuine simple cycle, in which case any power hit is already impossible by its length at least three. Thus all these local endpoint tests can be used as if there were a single common exterior label. This concerns individual paths. It does not identify the labels in the physical graph or license routing through the same label more than once.

The dependence on \(s\) is in the small-price count. Neither a bound on the number of physical powers nor a fixed relative gap ratio was used. The simple-graph projection claim for \(l\ge2s\) does not require a power hit. The multiplicity proof does.
