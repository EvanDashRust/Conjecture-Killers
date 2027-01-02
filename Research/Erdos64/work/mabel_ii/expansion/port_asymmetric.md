# Shortening a long cycle with few new edges

2 January 2027 UTC. On changing a simple quotient cycle, the two directions of the edit pay different physical costs. We need a power saving on the number of old edges dropped and a much smaller bound on the number of new edges.

## 1. Statement

Let F be a finite simple connected graph with the property that every site of a geodesic lies within distance T of every competing simple path at its two ends. Suppose \(T=n^{o(1)}\) on a growing scale n. The order of F need not be n. Fix \(0<10\delta<\epsilon<1\). For every simple cycle C of length \(m\ge n^\epsilon\) in F and every specified edge e of C, at large enough n there is a strictly shorter simple cycle \(C'\) through e with
\[
     \boxed{\displaystyle
           |E(C)-E(C')|\le m/n^\delta,\qquad
           |E(C')-E(C)|\le n^{5\delta}.}                       \tag{1}
\]
Edges here are undirected. The bound for new edges may also be written \(n^{4\delta+o(1)}\). There is no assumption of forbidden lengths in F.

## 2. Rebalancing the trimming lengths

Apply the proof of [the metric price estimate](metric_price_power.md#2-the-initial-domain) in its specified-edge case to the \(m'=m-1\) edge path \(P=C-e\). Put
\[
 \begin{split}
   g&=\lfloor m'/n^\delta\rfloor,\qquad k=1+\lceil m'/g\rceil,\qquad
   r=\lceil100(T+1)\rceil,\\
   b&=10^4r,\quad R=10^9kr,\quad
   q=\lceil10^5r\rceil,\quad Q_0=q+10,\quad
                       U=\lceil m'/k^4\rceil .
 \end{split}
\]
We change U from the balanced choice there. Suppose there is no strict shortening dropping fewer than g old edges and adding at most \(n^{5\delta}\) new edges. The following checks keep both restrictions on this denial.

* In [the domain argument](metric_price_power.md#2-the-initial-domain) every allowed link of price through r has span at least g. Otherwise direct substitution adds at most r edges. We have the actual return e, forbidden on the new path. There is no use of the ordinary-distance step testing a portion of an unrestricted geodesic up to length \(g/8\). Coverage either produces a link or contradicts bisection, using only the short walks through r. Robust-crossing selection uses the span lower bound alone.
* In [the centers and lists](metric_price_power.md#3-centers-and-ordered-lists) an intersection test uses at most \(2r\) new edges. A same-bin test on the short ears costs at most r. A reversed middle preserves its old undirected edges, hence the interleaving test adds at most \(2r\). The four-link reversal adds at most \(4r\). All tested spans or sums of separations fit strictly below g as there. Only inequalities about ears through r or portions of such ears are needed. Thus the \(O(k^2)\) centers and rectangles are available.
* In [the projection argument](metric_price_power.md#4-projection-forces-a-stellar-exit-in-a-run), the q steps, covering walks and stellar exits are unchanged. The geodesic and the return there are comparison paths only. No edge count is charged for installing them. The number of small steps needed at an end is unchanged. We have
\[
       R=o(U),\qquad qk^2 U=O(m' k^{-2}n^{o(1)})=o(g),\qquad
       q(k^2+m'/U)R=O(k^5 n^{o(1)})=o(g).
\]
The hypothesis \(k^5r^3=o(m')\) there holds too. These are the two **separate** bounds for the hub lengths and for the central trimming. Their equality in order is not needed.
* Thus [the exposed ends](metric_price_power.md#5-exposed-parts-and-the-number-of-offers) give \(O(k^2)\) central pairs and \(O(q(k^2+m'/U))=O(k^4 n^{o(1)})\) peeled portions. The hub construction has the same latter bound on the number of intervals, before or after thickening and joining. Projected ranges of length up to U are portions of the **old** path. The [conflict and forest tests](metric_price_power.md#6-conflicts-and-real-landings) involve direct shortcuts of at most \(3r\) new edges. A shortcut from a departure to its own hub is also excluded by this budget. One uses only one selected candidate at a changed end.
* In [the final path](metric_price_power.md#7-one-path-and-the-old-edges-actually-lost), every newly inserted edge belongs to one of the selected short links or the forest portions to landings. Each end costs at most \(2r\) such edges, including the converted alternatives. All portions toward a hub in the mixed case are old edges, as are joins along actual hubs. Consequently at most \(O(rq(k^2+m'/U))=n^{4\delta+o(1)}\) edges have been inserted. The number omitted is bounded by
\[
                 O\big(q(k^2+m'/U)(R+b)+k^2 Q_0 U\big)=o(g).
\]
The positive saving and simple-path assembly are unchanged since each switched segment end has the same clearance and the newly assigned landing is chosen before the endpoint permutation.

This contradicts the restricted denial. Restoring e proves (1). For the finer bound use the same sufficiently large constant times \(rq(k^2+m'/U)\) as the denial budget throughout.

For use in [the physical interval argument](port_transition.md) take F the simple contraction of **all** parts of a connected partition in X. By [the metric projection](shared_power_cut.md#1-a-projection-lemma) its bisection parameter is at most \(3T_X+1\), without any diameter bound on the parts. A single real edge is fixed for each adjacency before this contraction is used. Subpower bisection is available from [the original host estimate](metric_damage.md#4-application-to-damage) on its stated inputs. Nothing here presumes that deleting all omitted vertices preserves bisection.
