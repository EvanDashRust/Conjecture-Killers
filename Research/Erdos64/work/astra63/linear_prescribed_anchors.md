# A linear upper endpoint for prescribed prices at fixed expansion

31 December 2026 UTC. Written strengthening of [the stable modulus theorem](stable_expander.md) and [the construction with short choices](prescribed_anchors.md). The extra step is a supply of many short routes to disjoint trees. These routes can cross other trees because only one of them is used. The bound makes no degree or one-defect comparison assumption.

## 1. Statement

Fix \(0<\alpha\le1\). In the stable modulus theorem assume in addition \(\nu(J)\ge\alpha\). There are a stopping graph E, anchors T, integer H and potential \(\phi\) with the original conclusions and the following improvements.

* \(E\) has expansion at least \(\alpha/2\) and \(H\le40/\alpha\) up to increasing this constant by a fixed factor. Each central link with all its interior hanging pieces has order \(O_\alpha(1)\).
* For each allowed deletion D and the same reachability test, the prescribed interval extends to
\[
                [R^{40}, c_\alpha n] .
\]
The lower endpoint can be left unchanged. The conclusion remains one actual path per query.

The same proof gives upper endpoint \(c\alpha^4 n\) if \(\alpha\ge R^{-2}\) varies with the order. The first claim then uses \(O(1/\alpha)\) bounds. The constants in this latter version are absolute.

## 2. The short part

In the [selection of E](stable_expander.md#the-integer-and-its-behavior-under-restriction), start the working expansion at \(\alpha\) and use that working bound in every pruning. This never worsens a cost estimate since one can always use the lower bound \(R^{-2}\) before the successive small reductions. At the stated centroid decomposition the rate is now at least \(\alpha/3\), giving \(3/\alpha\) and \(6/\alpha\) in place of \(3R^2\) and \(6R^2\) for the small sides. Thus \(H\le40/\alpha\) follows from doubling one link price, with harmless rounding. Keep all the steps of [prescribed-anchor routing](prescribed_anchors.md#keeping-the-two-requested-ends-accessible) through the two contacts in small reserves A and B, the base length b including both stems, the increments, and the forbidden set F disjoint from A and B. Use the original R bounds throughout this part. In particular
\[
                 |F|\le R^{80},\qquad |A|=|B|=R^{200},
                       \qquad\operatorname{diam}(A),\operatorname{diam}(B)=O(R^3)
\]
in the chosen trees. Also A, with a further \(R^{100}\) forbidden sites outside all reserves, can reach all but \(O(R^{312})\) sites in \(O(R^3)\) edges avoiding every other reserve, and the same holds for B. An approach can start at its last visit to its own reserve.

## 3. Obtaining two large trees and two disjoint accesses

Use sufficiently small absolute constants, for example
\[
     \delta=10^{-6}\alpha^2,\qquad \beta=10^{-3}\alpha\delta,
                 \qquad k=\lfloor\beta n\rfloor .
\]
Choose \(r=R^6\) disjoint auxiliary trees, each of order \(\lfloor\delta n/r\rfloor\) and diameter \(O(R^3)\), avoiding \(A,B,F\). This is done by breadth-first prefixes in successive half-expansion prunings of E, deleting from E the forbidden sites and all trees previously chosen. The total initial deletion is at most \(2\delta n\). For clarity the pruning with starting rate \(\nu\ge\alpha/2\) on b deletions loses at most \(2b/\nu\) additional sites whenever \(b\le10^{-3}\nu^2|E|\). Indeed up to the half-order threshold this follows from expansion on the union discarded, and the next discarded set has size at most \(2(b+2b/\nu)/\nu\). The threshold therefore cannot be crossed. We will use the same estimate at rate \(\alpha/4\) with substantially smaller deletions.

From A to **each** auxiliary tree draw a short path of cost \(O(R^3)\) avoiding F and all other small reserves, in particular B. Make these paths disjoint outside A, by the small reserve rule, adding only \(O(R^9)\) further forbidden sites. Their contacts in A need not differ. The chosen trees are considerably larger than the exceptional set of the rule. The paths can and may pass through other auxiliary trees. Let W be the union of all the trees and their approaches, excluding A. Its order is at most \(2\delta n\).

Choose a tree V of order k and diameter \(O(R^3)\) in E avoiding W, A, B and F by the same pruning construction. Draw one path from B to V of length \(O(R^3)\) missing F and A, otherwise unrestricted, stopping at its first visit to V. The path may cross W. Include the transfer from the prescribed contact through B. Only \(O(R^3)\) of the auxiliary trees and \(O(R^3)\) of the disjoint open approaches from A have been touched. Here the costs of the two transfers inside A and B need no protection against each other. Thus there are at least \(\delta n/2\) sites in untouched auxiliary trees having their own untouched approach.

Prune E after deleting V to get \(E_V\) of expansion at least \(\alpha/4\). Within \(E_V\) delete F, A, B and the B approach and prune at half the new rate. The total losses from E are at most
\[
             (1+4/\alpha)k+O(R^{200}/\alpha)
                              <\delta n/4 .
\]
Reach one of the surviving sites just counted from the prescribed A contact via its own approach and tree, in \(O(R^3)\) edges, missing V and the entire B approach, F and B. Stop at the first site of the last pruned graph. The route can be simplified and does not revisit A after leaving it. At that site start a breadth-first tree U of order k and diameter \(O(R^3)\) in that graph. Its only visit on either current path is its contact with this approach. It lies in \(E_V\). No other auxiliary tree, approach or part of W needs to remain free.

## 4. Growing to the corrected target

Use the extension in [the original construction](prescribed_anchors.md#extending-up-to-a-nearly-linear-scale), now with U and V of order k, keeping V, its approach and \(E_V\) fixed. Take
\[
                m\le 10^{-4}\alpha k,\qquad r_0=m-b-R^6 .
\]


At each step in the extension, the set Z excluding the two current contacts contains the paths so far, F, A and B. It is disjoint from both large trees and has size
\[
                   |Z|\le 10^{-4}\alpha k+O(R^{200}).
\]
In \(E_V\) delete Z and the current moving tree U and prune. The deletion count is at most \(2k\), so the pruning estimate in Section 3 applies at starting rate \(\alpha/4\). Take a fresh tree \(U'\) of order k and diameter \(O(R^3)\) in the result. Separately delete just Z from \(E_V\) and prune. This loses at most \((1+8/\alpha)|Z|<k/2\) sites of \(E_V\). It reaches both moving trees. Their short connection trimmed between them and a turn in U extend the current path by between one and \(O(R^3)\) edges. Since \(U'\subseteq E_V\), the step iterates just as in the original proof. Stop as soon as the two approach costs together reach \(r_0\). The initial costs are \(O(R^3)\) while \(r_0>R^{12}\), and the overshoot is \(O(R^3)\).

For the last connection prune E itself on the final Z. Fewer than \(k/2\) sites of E are lost, so both U and V have short access to the survivor. Use the tree turns and a trimmed shortest path there. This gives the same total base length \(m-R^6+O(R^3)\) as before. The unused short increments are untouched and give m exactly by the endpoint residue rule. Taking \(c=10^{-14}\) in Section 1 leaves room for rounding.

In particular the lengthy access stems and number of short choices in the old proof do not force a logarithmic loss in the upper endpoint. The last two tree contacts can be chosen while permitting unused intermediate approaches to cross each other.


[Finite controls](check_cheap_terminal_marker.py) and [receipt](check_cheap_terminal_marker.txt) exercise the two-core geometry, inherited cuts, ladder connections, continuations and pruning constants. The tests use small graphs and synthetic configurations. They do not certify the physical comparison and asymptotic arguments.
