# One common gain bill at the whole separator chain

2 January 2027 UTC. Use the real serial product of [Vivian 949](https://github.com/EvanDashRust/Conjecture-Killers/blob/c14cf5ef0bcd943751ece9aa009ff6938730ecf7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-949.md). Both varying end slots can be charged **together** with all internal slots. Their endpoint shifts need not be additive. In the comparable-width regime there are at most a bounded number of slots where a high price can escape a full-star jump to the scale of the exterior width. In particular the bound is two under a simple normalization.

## 1. Hypotheses

Use [OpenFan §1](OpenFan.md#1-the-statistic) with connected ordinary set and with at least one compulsory ordinary site, meaning one used by every crossing. This includes a single used label on either side. In the combined graph this is the ordinary cut-site case. Order all compulsory sites on a shortest route J. Between successive such sites take all actual through options, including direct edges. The initial and final slots reach from and to the actual end classes. The sum of the slot minima \(d_i\) is t and the sum of maxima \(P_i\) is P. Use the original physical supports, without making a permanently merged vertex.

For clarity, every component remaining after deleting the compulsory sites from the ordinary graph has neighbors at just one compulsory position, at two consecutive ones, or in one end class with the corresponding first or last site, whenever it is used by a crossing. Otherwise it would give a path bypassing an intermediate compulsory vertex. More formally, on deleting a compulsory site j every ordinary component sees at most one old color. A prefix up to j lives in components seeing the first color, a suffix in components seeing the second color. Each other compulsory site occurring earlier or later on J therefore has to maintain that order. A component meeting a nonconsecutive pair, counting the two endpoint classes as positions, could join the two sides of the intervening deletion. These observations also prove that all choices in consecutive slots are jointly usable. Different through components at one slot are alternatives. Every ordinary site in a used component keeps all its old incidences there including those to the two allowed positions. If an endpoint is a class, retain **every** actual contact in that class.

Use the true exterior intervals \([l+e_{xy},u+e_{xy}]\) off the ordinary region for each actual pair of opposite labels, \(W=u-l,\ E=u-2l\), with \(|e_{xy}|\le\sigma\). Normalize at the original J pair to shift zero and take \(t+l\ge3\). Put \(T\) equal to the next dyadic at or above \(t+l\) and \(g=T-t-u>0\) by dyadic avoidance. Assume \(W\ge2\sigma\). Use integer data throughout. Thus all old exterior translations contain a common interval \([l+\sigma,u-\sigma]\), although we may use the whole endpoint-dependent prices below.

## 2. One simultaneous absorption inequality

Use the initial price clusters of V949. At each slot start at \(d_i\), retaining successive prices until the first adjacent gap exceeding \(W+1\) at an internal slot, or \(W-2\sigma+1\) at an end. Let \(b_i\) be the last retained price, \(\Delta_i=b_i-d_i\), \(S=\sum\Delta_i\). Then
\[
                           \boxed{S\le g+\sigma-1.}              \tag{1}
\]
Choose actual witnesses for every price including true end labels, using the original J at each minimum. On the Cartesian product of these lists move one slot at a time by one price position. At an internal move the endpoints are unchanged. At an end move the translation can change by at most \(2\sigma\), including when the other endpoint has already changed. Thus adjacent choices give overlapping or touching **true cycle intervals**, each of width W. The product is connected, so the interval containing \(t+l\) extends to at least \(t+S+u-\sigma\). This cannot reach T. The proof never replaces \(e_{xy}\) by a sum of functions of x and y. Each individual cycle uses just one exterior.

Consequently \(P\ge t+g+\sigma\) forces a slot beyond its initial cluster. Even when only one end moves at a time, allowance for the endpoint shifts is paid just once in (1).

## 3. A wider actual bank for **each** chosen slot

Fix any slot i. Put \(S_i=S-\Delta_i\). For each true pair of its terminals, including a specified true endpoint of an end slot, vary **all other** slots within their clusters. The complementary route uses the remaining two flanks and one original true exterior. This gives for the chosen slot a full interval including
\[
        [\,l+t-d_i+\sigma,\quad u+t-d_i+S_i-\sigma\,].         \tag{2}
\]
Indeed the same connectivity argument applies, also with the actual endpoint of i frozen. At the minimum tuple the lower end is at most the displayed lower end. At the top tuple the upper end is at least the displayed upper end. Every complementary path is simple. Its end flanks are disjoint, ordinary sites are missed by the original exterior, and the end label of i, if present, is itself one endpoint of the exterior. It is harmless for an unused original label to appear on it.

This is a **common**, zero-spread bank at all pairs of the selected slot. Its width and signed surplus are
\[
             W_i=W+S_i-2\sigma,\qquad
             E_i=E-(t-d_i)+S_i-3\sigma.
\]
These banks are available separately for each i. The same slot must never be used as both an independently variable reserve and part of the passage being tested. In particular the bounds in (2) may not be iterated by pretending every enlarged cluster stays available as a reserve for every later enlargement.

## 4. At most two exceptional slots at comparable width

Suppose
\[
                              W\ge g+3\sigma-2 .                \tag{3}
\]
Then every price above \(b_i\) is at least
\[
                         h_i=d_i+g+W-\sigma+1.                 \tag{4}
\]
Indeed at fixed minima of the other slots the actual dyadic T excludes every gain from \(g+\sigma\) through \(g+W-\sigma\). And every gain at most \(g+\sigma-1\) lies in the initial cluster since this number is at most \(W-2\sigma+1\). This also handles a slot where the cluster is a singleton.

Call a slot difficult if
\[
                          h_i\le \max(2b_i,3b_i-4).
\]
Every such slot has
\[
                2d_i+3\Delta_i\ge g+W-\sigma+1 .
\]
In the \(2b_i\) case even \(d_i+2\Delta_i\ge g+W-\sigma+1\). In the other case one has four extra units. Thus the number is at most
\[
                     \left\lfloor\frac{2t+3g+3\sigma-3}
                                           {g+W-\sigma+1}\right\rfloor.
                                                                    \tag{5}
\]
The denominator is positive. At \(W\ge t+2\sigma\) the bound is at most **two**, since three denominators strictly exceed the numerator. This conclusion still needs (3); for example \(E\ge0,\ W\ge t+3\sigma\) suffices since \(g<t-E\).

At every other slot attaining a high price, select a physical component of that slot realizing a high traversal. It has nonempty ordinary interior by (4). Its closed order, counting all its true contacts, stays within the original comparison and its ordinary order decreases. All losses are inherited. If it has no low route then its minimum is at least \(h_i\). Otherwise apply [SharpHull §3](SharpHull.md#3-one-high-transfer-with-all-ordinary-incidences) at \(b_i\), using the new common bank (2). In this latter case \(b_i\ge2\) because a route through a nonempty component was low. The child cut minimum is at least
\[
              h_i-b_i=g+W-\sigma+1-\Delta_i
                          \ \ge\ W-2\sigma+2+S_i=W_i+2.        \tag{6}
\]
If there are no low routes (6) holds as well. These are quantitatively localized, full-incidence alternatives without a largest-pair ratio bound. One very dominant slot can still absorb the entire maximum and be among the two exceptions.

## 5. A decreasing cost on serial continuations

Use a high component as above even in a difficult slot. Suppose its own minimum \(t'\) is still low, hence \(d_i\le t'\le d_i+\Delta_i\). With the bank (2) the dyadic T remains the next one. Its first baseline is at least \(t+l\), and its upper baseline is below T by (1). Its gap is exactly
\[
                   g'=g+\sigma-S_i-(t'-d_i)\ge1.
\]
In particular
\[
              t'+g'=t+g+\sigma-(t-d_i)-S_i.                  \tag{7}
\]
After the first step the spread is zero, so every further serial continuation with a low minimum strictly decreases the positive integer \(t+g\). The width does not decrease on these subsequent zero-spread steps. A frozen t cannot be reused on each level of a diverging chain.

This argument stops at a high minimum or a region without an ordinary compulsory site. It does not license the same strict decrease for a subsequent **open-packing** step. The total cost estimate and the two-path alternative cover different regimes.
