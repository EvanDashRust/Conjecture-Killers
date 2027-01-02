# Cheap adjustments across every prescribed incidence cut

2 January 2027 UTC. This strengthens [the proper-path budget](expander_sparse_prices.md) in an ambient 2-connected graph. Only the actual **cheapest** crossing of a prescribed partition is paid initially, without a tree spanning the other labels. It is possible to split even the incidences at a single label into two colors. The proof adds physical passages between contacts, using short cycles in the entire ambient graph. Their outside portions need never lie in the working component.

## 1. One connected open region

Let X be simple, 2-connected and dyadic-free, of order \(n\le2N\) with z sites of degree below three. Use a numerical one-defect cutoff N with strict comparison. Take a nonempty connected proper vertex set W, let Y be its actual exterior neighbors, and let I be the set of **edges** from Y to W. Let \(z_W\) count X-low sites in W. Write
\[
             M_W=1+z_W+|Y|,\qquad
             \Lambda(X)=\sum_{i\ge0}\lambda_{2^i}(X)
\]
with \(\lambda\) as in [sparse prices §1](expander_sparse_prices.md#1-statements). We allow \(Y=\{v\}\), in which case \(W=X-v\). There are at least two different edges in I by 2-connectivity.

Give each edge of I one of two colors, using both. A crossing is a simple path with its open part in W and its first and last edges in I of different colors, allowing coincidence of the two Y ends only. With coincident ends the crossing is a genuine simple cycle through that label. The length of a crossing includes the two boundary edges. Let d be its smallest possible length, finite by connectivity of W. Fix \(k\ge1\).

**Theorem.** For a sufficiently large constant \(A_k\) from the finite inputs of [the terminal local test](expander_sparse_prices.md#3-keeping-the-open-choices-away-from-an-arbitrary-number-of-terminals), assume
\[
                                 |W|>A_k M_W .                  \tag{1}
\]
Then there is a crossing with fixed first and last incidences and k vertex-disjoint bounded ordinary two-port bodies entirely inside W, with full X stars at their nonports. They give k independent unit changes, all prices at most
\[
                 d + O_k(M_W+\Lambda(X)).                       \tag{2}
\]
In particular the extra cost under the [guarded quotient inputs](radial_uniform_turn.md#1-parameters-and-statement) is
\[
                 O_k\big(1+|Y|+z+n^{1/q}\ln^{p/q}(2n)\big)
\]
by [sparse prices (1)](expander_sparse_prices.md#1-statements), with \(p=1/(1-\delta),\ q=1+p>2\).

Giving every incidence at a label the same color gives a proper path across any prescribed nontrivial bipartition of the actual labels. With \(Y=\{v\}\) and just one incident edge e of its first color, d is exactly the shortest cycle through e. Consequently **every** edge e at large \(n/(1+z)\) is retained on an adjustable simple cycle at price \(O_k(z+\Phi(n))\) under those inputs. Indeed the nonzero coordinate at e is witnessed by a basis cycle, so \(d\le\lambda_1\). For general incidence colors the end labels may coincide, and there is no fixed crossing promised simultaneously for different colors.

## 2. A physical carrier with just two formal endpoints

In the region with stars of W restored, replace the Y ends of its boundary edges by x or y according to their color. Keep the original incidence records, including parallel edges. Add a single formal edge \(xy\) as marker. A simple x-to-y path other than that edge is exactly a crossing with the original incidences restored. Two real endpoint records at one label give a simple cycle since the open part avoids all labels and a length-two return to the same site on distinct edges is impossible in a simple graph. No order comparison or exclusion of a dyadic is made before restoration.

Start with a shortest crossing of cost d. Keep a physical graph P consisting of its real edges, always retaining the folded copy with the marker separately. The physical graph is connected. The folded carrier with marker is 2-connected, allowing parallel edges. Use the following round at threshold D.

* Take every simple cycle of X of length at most D. Its trace in W consists either of one cycle entirely in W, or of separate passages with nonempty interior in W and two boundary edges. This includes a cycle with just one Y site, whose trace is a single passage returning to that site. Ignore cycles avoiding W. Retain each trace part having an **edge** in P, adding those actual edges and sites to P.
* In the folded graph each such part is a cycle, possibly of length two, or a simple x-to-y path, the latter closed by the marker. Each meets the previous folded carrier on an actual edge. Augment by these cycles with the marker. This preserves 2-connectivity by union along an edge. In the parallel-pair case it merely adds another incidence on two old sites. Physical P stays connected as each part shared a true edge too.

The same procedure works one designation at a time. Suppose a crossing through a specified old edge is known. To move that designation onto a new edge of one of the added trace parts sharing the specified edge, proceed as follows. A part from x to y is already a crossing of cost at most D. For a cycle part use [the marker move](radial_rank.md#2-moving-a-return-without-disturbing-the-reserved-choices), retaining the formal edge. For a parallel pair exchange the old edge for its parallel one when required. This increases price by at most D. Restoring actual records at the endpoints never introduces a repeated interior label because every internal site is in W.

These steps require neither connectivity of \(X-Y\) outside W nor 2-connectivity of the graph consisting only of W and its contacts.

## 3. The growth bound

Let b count the sites of \(V(P)\cap W\) missing any incidence of X. Whenever \(b=0\), connectivity of W implies all its sites and edges and all boundary incidences have arrived. Mark these b sites, the low sites in W and all Y occurrences of P. If the local test has not succeeded, then, writing m for the physical edge count, for \(m>B_k M_W\) we have
\[
                               b\ge a_k m                       \tag{3}
\]
with \(a_k>0\) fixed and \(B_k\) sufficiently large. Here use hereditary sparsity in P, and the terminal version of the local test with T the set of labels. The local proof uses only membership in T and works also for a single label. At \(b=0\) success is guaranteed by (1).

At each of the b sites take parity on the P incidence list in the binary cycle space of X. Every coordinate is nonzero since \(X-v\) is connected at the tested site v. **Every short generator with this parity odd pays a new edge at v in §2**. Indeed the retained and missing incidences occur consecutively on that real cycle at v in W. The trace part containing the turn uses both. This remains true when the new edge has the same projected ends as a previous one.

For \(b>0\), taking \(D=\lambda_1(X)\) thus increases m strictly. Use this for all small stages \(m\le B_k M_W\). Again take the **last** such carrier as a fresh start, or the initial path if there is none. Each real edge there admits a crossing of length at most \(d+B_k M_W\) through it, since any such edge and the marker belong to a common simple cycle in the augmented 2-connected carrier. For a parallel edge use its own copy on that cycle. At most one round at the small-stage charge remains.

At a large stage the rank of the b coordinates is at least
\[
                         b/2-|Y|/2 .
\]
Indeed count all physical frontier sites of the connected P in X by [the frontier rank lemma](expander_front_rank.md#1-lower-bound-for-any-edge-wave). The full rank is at least half the total frontier by connectedness. Omitting the at most \(|Y|\) frontier coordinates outside W removes at most their count in rank. Thus with a large enough \(B_k\) the retained rank is at least \(a_k m/4\). Use \(j=\lfloor a_k m/16\rfloor\ge1\), \(D=\lambda_j(X)>0\). At most \(j-1\) dimensions are lost on restricting to cycles through that threshold, so m increases by a fixed factor by the preceding per-coordinate test, paying at most two sites per new edge. As in [the sparse budget proof](expander_sparse_prices.md#4-growing-a-connected-carrier), the prices of all large rounds sum to \(O_k(\Lambda(X))\). Hence all designations on the successful carrier admit real crossings at the cost in (2).

## 4. From the local alternative to the colored crossing

Apply [the terminal test](expander_sparse_prices.md#3-keeping-the-open-choices-away-from-an-arbitrary-number-of-terminals) to P with all Y sites marked, using \(4k+8\) for its requested number of choices. In the long-string outcome we may and do require **both contacts** of U to be in W. Indeed the two end blocks of the original string may be removed before forming U, keeping several more blocks spare at both ends. The new contacts are formerly interior unmarked articulations. This precaution is needed because the incidences at a single actual contact could receive two colors.

* A local proper path between Y sites has fixed end incidences. If their colors are different the conclusion already holds. Otherwise fold them to the same vertex to obtain a simple cycle Q with the chosen changes wholly off the folded label.
* A local simple cycle meeting at most one Y site also gives a folded cycle Q, unless the edges at that site have distinct colors. In that case it already gives a crossing. Drop at most one body touching the label to fix both end incidences. For the Q case, drop it likewise before folding.
* In the open-set case designate an edge inside or incident with U. A crossing obtained in §3 must traverse U properly, since both contacts are in W and the marker lies outside. Replace its traversal by the indicated choices, wholly inside U.

For Q, designate an edge of it and take the simple folded cycle D given by §3 through that edge and the marker. The segment of D containing the marker between consecutive contacts with Q has distinct ends. It can be joined to either Q arc. Discard at most two bodies touching these ends and retain an arc carrying k choices. All these changes stay independent by the true nonport stars as in [the two-arc proof](expander_edge_tail.md#2-retaining-a-specified-edge). In the folded graph those stars still have no exterior incidences off the ports. In particular a nonport could not have had a boundary edge to Y in X, since the chosen bodies are entirely in W. Removing the marker and restoring the two actual incidences gives the claimed physical crossing. The bounded support in the local test costs only \(O_k(1)\) extra. This proves (2).

## 5. Simultaneous price tests at all cuts, including shared labels

Assume \(z\le1\) and take \(R\ge3\). Let \(\mathcal W\) be a family of open connected sets as in §1, pairwise disjoint **and with no edge between different sets**. Their exterior labels can repeat without bound, as happens for components off an arbitrary fixed set. Assume (1) for every test. With the same guarded quotient inputs there are two exceptional lists \(\mathcal E_1,\mathcal E_2\subseteq\mathcal W\), independent of the colors, such that
\[
 \begin{split}
           |\mathcal E_1| &\ll_k nR^{-p}\ln^{2p}(2R),\\
           \sum_{W\in\mathcal E_2} M_W
                          &\ll_k nR^{-q}\ln^{2q-1}(2R).           \tag{4}
 \end{split}
\]
In every remaining W **each** coloring has an adjustable crossing at prices
\[
                             d+O_k(M_W+R).                      \tag{5}
\]
The tests need not use the same exterior or the same k bodies. For one choice in each W the open supports are disjoint. This alone does not turn a repeated label walk into a simple physical cycle.


Use the [localized rank tail](expander_basis_moment.md#1-statements) and its [numerical comparison audit](expander_front_rank.md#2-the-compact-union-at-arbitrary-scales):
\[
                      \tau_D\ll nD^{-q}\ln^{2q-1}(2D).
\]
For the quotient by the cycles of length at most R take a minimum connected representative. Discard to \(\mathcal E_1\) every W containing any site incident with a **cyclic** edge of that representative. Use the empty list if the quotient is zero. The [connected support bound](expander_quotient_support.md#1-the-support-bound) and the same substitution as in [the incidence estimate](expander_basis_moment.md#3-occurrences-at-shared-sites) give the first line of (4), since the W are disjoint. Thus at every site v of a remaining W, every nonempty proper subset of its star has odd parity on some R-short simple cycle. Otherwise its parity would vanish both on the short span and on the representative, hence everywhere, contradicting 2-connectivity. The whole star is tested here. Belonging to one global edge-overlap class alone would not justify an individual turn at v.

Now suppose a list of remaining W has a coloring each for which (5) fails, fixing the implicit constant large enough below. Run the small phase in §3 in each at threshold R. As just proved, progress is always possible. On leaving this phase, each designation has a crossing of cost at most \(d+B_k M_W+R\), by restarting at the last small carrier. Success would already give (5). Thus each remaining carrier has \(m_W>B_k M_W\). This includes initial paths longer than that threshold.

Continue from all these carriers for at most \(C_0\lceil\log_2(2R)\rceil\) simultaneous rounds at
\[
                          D_j=\lfloor R/(j+1)^2\rfloor,\qquad j=0,1,\ldots ,
\]
where \(C_0\) is fixed below. Bounded R can be absorbed in the first list, so assume R large enough that all these cutoffs exceed two. Every designation still costs at most \(d+B_k M_W+3R\), so §4 would give (5) if any test succeeded. Use this to fix the constant in (5). Therefore (3) holds throughout, separately in each W.

Form the union of the real carriers, with shared labels restored only once. Its edge count \(m=\sum m_W\) is additive by nonadjacency. Its internal frontier has \(b=\sum b_W\ge a_k m\) sites, since other carriers use none of the edges incident with W. At most \(\sum |Y_W|\) other frontier coordinates and at most one component per carrier cost \(O(m/B_k)\) in [the frontier rank lemma](expander_front_rank.md#1-lower-bound-for-any-edge-wave). For \(B_k\) sufficiently large the internal parity rank is at least \(a_k m/4\). Every internal site at which some short cycle has odd parity gains a new edge in its own trace part, by §3. Therefore if \(\tau_{D_j}\le a_k m/8\), the total m grows by a fixed factor \(1+c_k>1\).

The initial edge count is bounded by \(O_k(n R^{-q}\ln^{2q-1}(2R))\). Otherwise on a contrary sequence its ratio to this expression tends to infinity. At every round \(\tau_{D_j}\ll nR^{-q}(j+1)^{2q}\ln^{2q-1}(2R)\). Since \((j+1)^{2q}/(1+c_k)^j\) has a finite maximum, induction gives the fixed growth factor throughout. Choosing \(C_0\) sufficiently large contradicts the hereditary linear edge bound. Taking one failed coloring per failed W now proves the second line of (4). There is no union bound over the number of colorings.

## 6. Equivalent threshold connectivity

For a single W use all its actual boundary incidences as vertices of a finite auxiliary graph. Join two by an ordinary edge of weight equal to their minimum crossing price with those two incidences, allowing the coincident-label convention. In another graph join them at weight u if some fixed-incidence crossing with the k choices costs at most u for all choices, taking the least such u. At a threshold t the second graph is a subgraph of the first. Conversely the connected components of the first at t are each contained in a component of the second at \(t+E\), where E is the error in (2) or (5). Indeed any failed containment gives a two-coloring by a component cut with an ordinary crossing of price at most t and no adjustable crossing at \(t+E\), a contradiction. One may merge incidences by their actual labels in this assertion as well, then discarding self-loops.

This need not supply a single adjustable path between an arbitrary requested pair at that price. It controls every cut in their finite graph of admissible individual passages.

## 7. Finite checks

Run `python -B expander_colored_checks.py` with NetworkX. The [script](expander_colored_checks.py) measures 4,640 actual two-color cuts, 7,787 rank steps, 6,807 parallel exchanges and 35,945 closed real lifts. It treats multiple trace parts of a single ambient cycle separately and checks newly paid turns at the full basis price. [Receipt](expander_colored_checks.txt). The tests include small graphs without the dyadic exclusions. They check the carrier and the physical restorations, independently of the large-order local choice theorem.
