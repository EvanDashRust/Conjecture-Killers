# A whole half-density branch at the full maximum scale

31 December 2026 UTC. Written application of [the window theorem without a width hypothesis](unclipped_windows.md). A hypothetical superlinear maximum price now forces one branch accounting for a fixed fraction of **the entire maximum**. Its prices have both lower and upper half density on every interval above K. All contributions of its maximizing descent other than the two-unit plain moves together cost \(O(K)\). No width failure at any enclosing logical opening is assumed.

## 1. Statement

In a sequence of actual ordinary derivations strictly below the one-defect minimum N, use \(D\le M\le K=O(D)\) from [minimum pricing](cardinality_prices.md). Let R be the greatest sum of whole slot maxima on one marker-free logical circuit in the derivations. Suppose \(R/K\to\infty\).

Then some **proper** raw X has maximum p with \(p=\Theta(R)\) and the following properties.

1. Its terminal menu A has width \(O(K)\). On every interval \(I\subseteq[0,p]\) of length T with \(K=o(T)\),
\[
                           |I\cap A|=T/2+o(T).                 \tag{1}
\]
   Each proper descendant menu, including a whole nonbare slot in X, has the same assertion in its own coordinates. In particular this applies on windows arbitrarily far below its own maximum. The upper bound also applies to any subset of A after the corresponding translation of the window.
2. No actual terminal template inside X, including one obtained through several levels, can offer two independent proper raw or whole nonbare slot prices **both** above \(C K\) for an absolute constant C, even with an arbitrary fixed additive translation. In particular on a step to a raw of maximum above \(C K\) the **whole movement** has maximum \(O(K)\).
3. Follow any maximizing descent taking the largest raw child used at each chosen template until the remaining price is at most a suitable constant times K. It has
\[
           p/2+O(K)\ \text{plain steps},\qquad
                     \sum_{\rm nonplain}\Delta=O(K).           \tag{2}
\]
   Here \(\Delta\) is the entire movement maximum. Thus all but \(o(R)\) steps are in a union of \(o(\sqrt R)\) actual uninterrupted runs of length \(\gg\sqrt R\), by [the two-frame test](square_root_runs.md). As throughout, \(\gg\) means a diverging ratio.

The construction supplies a **set of actual closing lengths** for X with lower half density on every window above K over a range at least three times p. The closing paths may meet one another. Each is used only with the whole X in the one comparison for which it is asserted.

## 2. A low enough descendant

On a circuit attaining R, [raw clipping](clipped_routes.md#2-simultaneous-independent-pieces) gives a proper raw of maximum \(p_0\ge cR\), \(c>0\) absolute. Starting there use any maximizing traversal and descend to a largest child on it. Write \(p_j\) for the successive maxima, \(U_j\) for the movement menu to the next chosen raw, \(\Delta_j=p_j-p_{j+1}=\max U_j\). Costs of sibling terms and real leads are included. The equality with the maximum follows from the independence of the selected child on any of the allowed movements and the attainment of the parent maximum on the chosen route.

Stop at the first s with \(p_s\le p_0/4\). This is possible for large ratios and \(p_s\ge c' p_0\) with \(c'>0\) absolute. Indeed on each chosen route, (3) of [the window theorem](unclipped_windows.md#2-inputs-and-the-diameter-cut) gives \(p_j\le Jp_{j+1}+O(K)\), and an empty child list could only give an \(O(K)\) parent. Put \(X=X_s,\ p=p_s,\ S=p_0-p_s\). In particular \(S\ge3p\).

For each j below s choose an actual exterior of the j-th raw at price \(e_j\le K\), from a parent circuit at minima. This comparison may be different at every j. The coordinate on the **opposite** side from X is
\[
                  z_j=p_{j+1}-p,\qquad
                  [z_j,z_j+\Delta_j]=[p_{j+1}-p,p_j-p].
\]
These adjacent intervals tile \([0,S]\), starting with the last descent step. Construct a set V as follows.

* At every nonplain step include \(z_j+U_j+e_j\). Traversing all intermediate steps below j through the chosen child at the selected outside maxima pays exactly \(z_j\) outside X. Choices of the movement at j and of the exterior of that parent are independent of this traversal.
* At a plain step include \(z_j+2+B_j\), where \(B_j\) is the **opposing** branch menu. Here close directly by that opposed alternative in the parallel node. The two leads are paid on the continuing side, so the near end of the translated price range is measured from \(z_j+2\).

For each \(v\in V\) and every \(a\in A\), \(v+a\) is a real simple cycle length. This uses the actual parallel or parent circuit, and the single nested substitution in its child. Terminal orientation is immaterial. No two different closures from this list are concatenated.

## 3. Paying all small movements

We record
\[
                  \sum_{j<s,\ \mathrm{nonplain}}
                            \min(\Delta_j,K)=O(K).             \tag{3}
\]
Here is a short proof independent of (1). Take any consecutive stretch of total drop at most \(p/8\). Its last child has maximum at least p and minimum at most K. Each parity is available in every interval of length \(C_2 K\) inside that child's range by [the diameter cut](unclipped_windows.md#2-inputs-and-the-diameter-cut). In the sum of the nonplain movements on the stretch there cannot be a full interval or a progression of step two of width \(2C_2K+4\) or larger. Indeed fix all other steps there at the chosen values and close the first raw at exterior price at most K. Adding the last child fills the integer interval from \(C_2K\) to \(p-C_2K\) up to the shift by the bottom of the progression, the fixed other costs and the exterior. The total shift is at most \(p/8+K\). The width between available extremes more than suffices to hit a dyadic. For step two select the child price of matching parity just below each target minus the shift. Enlarging \(C_2\) for integer endpoints is harmless.

Thus the steps without a unit change have total maximum \(O(K)\) on this stretch, since they have bounded maximum and independent changes of two. For those with unit changes apply [the independent list test](width_rank_budget.md#1-bounded-rank-along-a-descent) with width cap \(2C_2 K+4\), using their linear excess cardinalities. This proves (3) on a stretch. There are boundedly many stretches and isolated steps of larger drop since \(\sum\Delta_j=S=O(p)\). For instance greedily take a longest possible next stretch of sum at most \(p/8\), treating a single overrun as an isolated step. Two consecutive parts together cost more than \(p/8\). This proves (3).

Hence there are only constantly many nonplain tiles with \(\Delta_j>K\), and the summed lengths of the remaining nonplain tiles are \(O(K)\). On each large nonplain tile the corresponding translated V set has at least half the length minus lower-order loss on any subinterval of length \(T\gg K\). To verify this take the maximizing template for \(U_j\), omitting the one selected raw child. Its units and the summed maxima of all but boundedly many other terms are \(O(K)\) by raw clipping. Use the other terms at maxima and translate by \(e_j\). After losing at most \(O(K)\) at the two ends, any desired interval can be covered by the sum range of the remaining bounded list. Split its length among individual interval lengths up to the respective maxima. Distribute the left endpoint among their unused capacities. These allocations are possible by integer filling. For the terms receiving only \(o(T)\) width one needs an actual price inside their intervals. Equivalently first fix those terms at nearby actual prices and shorten the target by \(O(K)\) per term as detailed next.

For a precise allocation, give every term of maximum at least \(2C_2K\) a mandatory interval length \(C_2K\), and fix the smaller terms at maxima, at total cost \(O(K)\). Give out the remaining desired length greedily among unused capacities, then distribute the left endpoint as above. All intervals now have a price, and along subsequences those of length comparable with T have at least half that length minus \(o(T)\) entries by [unclipped windows](unclipped_windows.md). The other lengths total \(o(T)\). Ordinary integer addition on this single template proves the assertion.

## 4. The exterior lower bound on all windows

We prove that for every interval \(I\subseteq[0,S]\) of length \(T\gg K\),
\[
                           |V\cap I|\ge T/2-o(T).             \tag{4}
\]
Cut at the bounded number of large nonplain tiles. The contribution from any cut pieces of length \(o(T)\) may be ignored by subselection. The large nonplain pieces of comparable length were handled in §3. Consider a remaining stretch J of length t comparable with T. All but \(O(K)\) of its length is tiled in twos by plain steps. At each of their right ends \(u_i=z_i+2\) there is a closing set \(u_i+B_i\). Here we index in the **original** downward order, so \(u_i\) decrease.

For any choice of one power \(P_i\) from each opposite branch, including a direct unit, the values \(u_i+P_i\) are distinct. Indeed for \(i<j\) equality gives \(u_i-u_j=P_j-P_i>0\). Close the two opposing choices by the original intermediate tracks, of cost \(p_i-p_j\). This gives \(2P_j\), a dyadic since the larger power cannot be one. Such a power is always available by [the actual plain-step comparison](interrupted_alignment.md#4-application-to-actual-nested-steps).

Large displacements of these images cannot be dropped without a count. We give a covering proof that uses the whole opposing menu instead. Fix a small \(\alpha>0\). Choose finitely many disjoint ranges
\[
                      [\lambda^2,\lambda),\qquad 0<\lambda<\alpha ,
\]
more than \(2/\alpha\) ranges in all, fixed before taking limits. For some such \(\lambda\) at most \(\alpha t\) of the plain sites in J have \(\max B_i/t\) in the range, by counting all sites once. For every origin in J with \(\max B_i\ge\lambda t\) mark the interval \([u_i,u_i+\lambda t]\) clipped to J. Retain a minimal subcover of their union. It has \(O(1/\lambda)\) members since all untruncated lengths are the same, overlapping intervals in a minimal cover have depth at most two, and at most one extending beyond the right end is needed. Split their union at the retained endpoints. On every resulting part of length comparable with t there are at least half that length minus \(o(t)\) prices in V by the single opposing menu covering the part and [unclipped windows](unclipped_windows.md). Each nonunit opposing menu is a true whole slot, including its two leads. Parts of length \(o(t)\) in this bounded list can again be ignored by subselection.

In each complementary interval count the plain origins there, excluding a right margin of length \(\lambda^2t+2\). The combined margins cost \(O(\lambda t)+O_\alpha(1)\). Apart from the \(\alpha t\) intermediate exceptions, the remaining powers have price less than \(\lambda^2t\). Their distinct images lie in the same complementary intervals. The count of available origins before the margins and exceptions is at least half the total complementary length minus \(O(K)+O_\alpha(1)\), by the original tiles. Thus the total lower bound on J is \(t/2-O(\alpha t)-o_\alpha(t)\). All choices of the range have fixed constants for fixed \(\alpha\). Let \(\alpha\) decrease to zero to obtain (4).

## 5. Upper half, nested tests and the actual row

Fix the first power Q at least p, so \(p\le Q<2p\). Every test interval I in (1) reflects by \(a\mapsto Q-a\) into \([0,S]\). Disjointness of \(Q-A\) and V gives the upper bound in (1) by (4). The lower bound is [unclipped windows](unclipped_windows.md). An interval in A of length \(\gg K\) would violate (1). This proves the width bound. The same upper conclusion on every descendant or whole slot follows by fixing an actual exterior translation of its inputs inside A, using any route through that occurrence. Each such menu has its own lower bound by the cited theorem.

Suppose there is a translated independent sum inside A of two genuine descendant menus whose maxima both exceed K by a diverging factor. With T their smaller maximum, [the full-sum estimate](unclipped_windows.md#1-scale-and-conclusion) leaves only \(o(T)\) holes through T. If the translating cost is nonnegative, as on an actual template, its translate of \([0,T]\) lies inside \([0,p]\). For a purely numerical translation, at most \(O(K)\) can lie below zero by the two minimum bounds, and the endpoint at the top is again in range. Both violate (1). This proves the uniform two-term exclusion by contradiction on subsequences, with the constant fixed by the upstream uniform estimates. Consequently on any template using a child above that threshold, every other child is at most that threshold. By raw clipping the **sum** of all other prices and the units is \(O(K)\) at their maxima. This works for every template through the child, proving the movement assertion.

Finally take the indicated maximizing descent in X. While the parent exceeds a sufficiently large constant times K, a largest selected child exceeds the two-term threshold by (3) of the window theorem. Hence the individual nonplain maxima are \(O(K)\). Apply [width rank](width_rank_budget.md#1-bounded-rank-along-a-descent) in X with the common upper bound \(C'K\) on its width, enlarging the cap to dominate the movement maxima. This gives the full sum bound of (2). Each plain step pays exactly two, and the last unexpanded price is \(O(K)\). This proves (2).

For the application of [square-root runs](square_root_runs.md), the opposing maxima above \(\epsilon p\) are at just \(o(p)\) sites for fixed \(\epsilon>0\), by [the one-scale test](half_linear_prices.md#4-a-chain-with-many-plain-steps) applied on this chain of total cost p. Each such opposing cap is a whole slot of maximum at most p, with half density up to \(o(p)\). The test uses just the two-position condition, at the downward positions with the actual outside maxima. Use a slow cutoff, discard the vanishing exceptional fraction and apply the two-frame argument. Thus the number n there is now \(\Theta(R)\), with summed interruption cost only \(O(K)\).

## 6. What is still possible

The conclusion permits an arbitrarily large number of plain parallel alternatives. The two independent menus excluded in §5 have to add, so the assertion does not forbid **opposing** large alternatives of a single parallel fork. Also there is no pointwise description of prices below K. Equation (1) does not force the availability of an odd difference of exterior costs independently of each plain arm. Both the original numerical ceiling problem and the unrestricted finite comparison remain open.

The [finite tests](check_half_branch.py) and [receipt](check_half_branch.txt) concern the tile placements, charging of the omitted scales and full-sum placements. The density and graph estimates are written inputs.
