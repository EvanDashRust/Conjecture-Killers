# Absolute half-density loss from circumference and signed excess

1 January 2027 UTC. A strengthening of [the absolute half count](../astra63/width_absolute_half.md) and [its suffix form](../astra63/uniform_windows.md). It allows **positive signed excess** in place of the longest consecutive width. The distinction matters for a wide interval far above the minimum. All comparisons are strictly below the least one-defect order N.

## 1. Statement

Let A be the through menu of a genuine ordinary raw or a serial slot, including every actual join, \(p=\max A\), and
\[
       E^+=\max(0,\ \max_{[a,b]\subseteq A}(b-2a)).
\]
Let L be the largest logical circumference **inside these raw derivations**, raised to at least three. Uniformly for integers \(0\le t\le p\),
\[
               \boxed{\quad |A\cap[p-t,p]|-1
                          \ \ge\ t/2-C(L+E^+).\quad}             \tag{1}
\]
The constant is absolute under the cited inputs. The outermost raw of this test may have no exterior. The displayed right side is a count estimate and does not assert a full interval.

There is also a bound relative to a common enclosing derivation. Write K for its largest real logical circuit sum of slot minima, raised to at least three. On any **proper** raw in that derivation, or any of its whole nonbare slots, the loss in (1) is \(O(K)\), without E or width. We prove this first for proper raws. All K comparisons through §4 are on that enclosing family. By [minimum pricing](../astra63/cardinality_prices.md), K is at most a fixed multiple of the common logical circumference.

## 2. One initial part of the maximizing descent

At a proper raw of maximum p take a template attaining p and expose its immediate raw children. If there are children follow a largest one in maximum, continuing with arbitrary maximizing templates. Each template has total unit costs \(O(K)\), sum of minima \(O(K)\), and all but a fixed number of its children have summed maxima \(O(K)\), by [clipping](../astra63/unclipped_windows.md#2-inputs-and-the-diameter-cut). These properties also hold at any off-chain proper node used below. Every proper node has an actual closing price at most K on a parent circuit. Thus its own terminal excess is at most K by the genuine independence of the closure.

We use the following implication of [the half-density branch proof](../astra63/half_branch.md#2-a-low-enough-descendant). For \(p/K\to\infty\), stop the chain at its first maximum \(q\le p/4\). Then \(q\gtrsim p\), the stopped raw has longest consecutive width \(O(K)\), and before the stop
\[
                 \sum_{\rm nonplain}\min(\Delta,K)=O(K),        \tag{2}
\]
where \(\Delta\) is the full maximum movement to the chosen child. A plain step has just two unit leads and a single continuing raw on the chosen alternative at a parallel node.

Here the starting proper raw need **not** carry a fixed fraction of the largest price in the enclosing family. We specify the input check. Its blockwise clipping gives \(p_j\le C p_{j+1}+O(K)\) while the parent is above \(p/4\), proving the lower bound on q. Divide the descent into boundedly many stretches of total maximum movement at most \(q/8\) and isolated larger steps. On a stretch the last child has a representative of each parity in every interval of \(C_2 K\) sites by [unclipped windows](../astra63/unclipped_windows.md#1-scale-and-conclusion). Nonplain movements with no adjacent pair have bounded maximum and a change by two. The others have a unit and uniform linear excess cardinality. As in [half branch §3](../astra63/half_branch.md#3-paying-all-small-movements), a progression of step one or two and width \(2C_2K+4\) on those independent costs would combine with the last menu into an interval reaching a dyadic on the first parent's closure. The movement shift is at most \(q/8\) and the actual outside price at most K. The [capped list estimate](../astra63/width_rank_budget.md#1-bounded-rank-along-a-descent) gives (2). It is a numerical test on that same sumset.

For the width conclusion use the genuine closing sets for the stopped child in [half branch §§2–4](../astra63/half_branch.md#2-a-low-enough-descendant). In the interval of length \(p-q\ge3q\) tiled by the movement maxima, only boundedly many large nonplain tiles need be handled individually by (2). Each uses just its own template with its outside shift \(O(K)\) and, by clipping, boundedly many large proper terms. For a long window on the remaining plain part, the images of the opposition powers plus their respective tile positions are distinct. In the covering calculation of [§4 there](../astra63/half_branch.md#4-the-exterior-lower-bound-on-all-windows), all large opposition menus are genuine slots, and the lower count is applied only on intervals of length divided by K tending to infinity. It imposes no upper bound on the ratio of the individual opposition price to the window. Thus every such window of the closing range has at least half its sites up to lower-order loss in the closing set. Reflect a run of the stopped menu at the first power at least q. Its image lies within the closing range and cannot meet any closing price. This bounds the width by \(O(K)\). These are the same estimates relative to q as in the cited proof. The equality \(p\asymp R\) in its original application was used to produce a long chain starting somewhere, not in this particular comparison. Applying the argument to any contrary sequence gives uniform bounds for sufficiently large \(p/K\).

## 3. The side terms and the total count

At any maximizing step every other raw child Z, of maximum b, has width \(O(K)\). In fact let an interval of Z have width w and lower end l, and let the chosen largest child have maximum \(b'\ge b\) and minimum \(d'\le K\). If \(w\ge K\) its translates by that other child's whole menu overlap by [switching at minima](../astra63/v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima). The resulting interval has excess at least
\[
                 2w-b+b'-2d'\ge 2w-2K .
\]
The remaining minimum costs on this template are \(O(K)\) by clipping. The excess cannot exceed K in the parent, proving the width bound. The case \(w<K\) needs no test.

The [old width-based count](../astra63/width_absolute_half.md#1-formula) now gives half the maximum up to \(O(K)\) error both for the stopped raw and for every other child on the preceding chain. The error is paid only boundedly many times as follows. At nonplain steps with \(\Delta\le K\) just pay their movement totals, \(O(K)\) by (2). At the boundedly many other nonplain steps count all the children of maximum greater than \(C_3K\) besides the continuing one. The rest, including units, cost \(O(K)\) per step for sufficiently large fixed \(C_3\) by clipping. Excess cardinalities add on the actual chosen template. At every plain step gain at least one in excess cardinality, exactly the necessary charge for two units, by [the plain power comparison](../astra63/width_absolute_half.md#3-counting-the-plain-gains). In particular the gain comes from a price **outside** the translated continuation. This proves
\[
                              |A|-1\ge p/2-O(K)                 \tag{3}
\]
for each proper raw, enlarging the constant for bounded ratios \(p/K\). This step would not on its own prove a suffix bound. A low price gained at a plain step need not be in the desired suffix.

## 4. The bounded frontier for a suffix

Take the entire maximizing tree of such a proper raw and call a raw node large at maximum greater than \(C_4K\), choosing a fixed sufficiently large constant. **Every antichain of these large nodes has bounded size.** Indeed on the initial chain of §2 only boundedly many nonplain steps have movement above K. A large side child can occur only at such a step, with only boundedly many per step by clipping. Each of their subtrees has width at its root \(O(K)\) by §3, and the subtree at the stop has the same bound by §2. In any one of these subtrees the whole menus of an antichain add independently into that subtree's root menu after translation. Their linear cardinalities and unit changes therefore allow only boundedly many large members by [the capped list estimate](../astra63/width_rank_budget.md#1-bounded-rank-along-a-descent), with cap a fixed multiple of K above the width. At most one further member lies on the initial chain. If the original price ratio was bounded, take \(C_4\) above that bounded threshold. Thresholds in this paragraph can all be chosen after §§2–3.

Process only large nodes, inserting children before parents, replacing the current large children by their parent at each step. The antichain sum of maxima starts at zero and increases to p, if the root is large. Each increase is \(O(K)\), since the small children of one template together with its units cost \(O(K)\) by clipping and the fixed large-node cutoff. At any target \(t\le p\) choose the last sum \(s\le t\). It differs from t by \(O(K)\). Fix ancestors and everything outside the current antichain at the original maximizing choices. We obtain
\[
                 p-s+\sum A_i\subseteq A\cap[p-t,p]
\]
from its boundedly many genuine proper menus. Apply (3) to these whole lists and add their excess cardinalities. The result is \(t/2-O(K)\). For an empty antichain use just the maximum. This proves the common-scale suffix bound for proper raws.

## 5. The unenclosed raw and a serial list

Now take the raw at its **own** logical scale L and let K be its true internal minimum-price parameter. Put \(B=K+E^+\). Every logical terminal path in the immediate opening has \(O(B)\) logical steps, and on exposing its raw children only a fixed number can be exceptional to an \(O(B)\) total maximum bill. The unit cost is \(O(B)\). These facts are the [clipping argument §§2–3](../astra63/clipped_routes.md#2-simultaneous-independent-pieces) with B as its price allowance. To verify the change, perform the same tiling at a fixed sufficiently large multiple of B steps. Omission sites per complete tile cost \(O(M)\) as there, where M in that proof can here be taken to be L. Every switching gap is at most K, hence at most B, and the actual terminal excess is at most B. The list test in §2 there needs only this gap upper bound, the charged margins, linear excess cardinalities, and the bound on units minus charges by a constant times B. Thus it gives only a bounded number of complete tiles. Return to the whole route and expose all its raw terms as there, now with unit excess \(O(B)\). This proves the claims. No assumption of an \(O(K)\) exterior at the raw root has been added.

On the maximizing template the retained exceptional children are proper in the family. Give them suffix spans \(t_i\) totalling the smaller of t and their summed maxima. This is integer capacity allocation, not a claim that the cutoff is a price. Fix all remaining choices at maximum. The resulting prices lie in \([p-t,p]\), and the retained terms' suffixes are nonempty. Section 4 and addition give at least \(t/2-O(B)\) in excess cardinality. This proves (1) for a single raw.

Finally let A be a series of ordinary raw menus plus u genuine units, \(u\le r+1\) for r terms. Take K on the family of its actual raw derivations, and \(B=K+E^+\) on the series itself. Each raw term has minimum at most K and gaps at most K, whether or not its root has an exterior. Use the [same list test](../astra63/clipped_routes.md#2-simultaneous-independent-pieces) with B, charge two on each raw and maximum interval excess at most B on the series. This leaves boundedly many exceptional terms, all others at summed maxima \(O(B)\), and \(u=O(B)\). The total minimum is \(O(B)\), including those few exceptional terms. Consequently the **individual** positive excess of each exceptional raw is \(O(B)\), by fixing all other terms at minima in the series. Apply the just-proved single-raw bound to their suffixes with the same capacity allocation. This proves (1), since \(K=O(L)\). At a whole nonbare slot in a common derivation one can instead use its exposure on a real circuit and [raw-term clipping](../astra63/unclipped_windows.md#2-inputs-and-the-diameter-cut). The exceptional children are then proper, proving the stated common-scale form.

The proof controls every **suffix** including the whole menu up to a fixed loss times the indicated scale. It does not control the difference of two suffix lower bounds, or prove a corresponding estimate on all intervals by subtraction.
