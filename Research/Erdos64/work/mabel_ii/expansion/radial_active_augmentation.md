# Charging a long augmentation even when its short initial approach grows

2 January 2027 UTC. This improves [the activated return estimate](radial_active_return.md#1-result) by using all forward pieces of one residual path. The total cost of joining the endpoints in X is small even when the number of pieces grows. We use the same original metric estimate and the same one common y. In particular this does not assume disjoint geodesics after separate deletions.

## 1. Statement

Use the setting of [the activated return proof](radial_active_return.md), with the same I, B and fixed network size bound. Assume only
\[
                              R\le A=o(B)
\]
in place of its square condition. Count the same f distinct starts on the clean part admitting some A-approach with the open adjustable part U meeting the return core C. Then
\[
                     \boxed{f\ll n(A/B)^q.}                     \tag{1}
\]
In fact suppose we have l such approaches, with distinct starts and pairwise vertex-disjoint entire supports off y. Include all vertices of the open networks among the supports. Write H for the sum of approach lengths plus open network orders. We have
\[
                       \boxed{lB\ll 1+n^{1-\beta} H^\beta,}
                     \qquad q=1/(1-\beta),                     \tag{2}
\]
so \(n\gtrsim l B^q/A^{q-1}\) if \(l>0\). Formula (1) follows on selecting starts separated along P by more than \(4A\), keeping \(l\gtrsim f/A\) as in the earlier proof. At \(n\le D^{1+q-\epsilon}\) the exponent \(\gamma\) in [the core matching bill](radial_active_return.md#6-a-constraint-on-the-core-itself) may therefore be any fixed positive number less than \(\epsilon/q\) and one. The larger A is for the core test. In choosing the original short-wave approaches there one still uses the subpower R.

## 2. One shortest augmentation from the other contact

Use \(H_i=X-(U_i\cup\{y\})\) from the earlier proof. In each test i the adjustable network has contacts \(a_i,c_i\) in start-to-y order, both off y, and there are disjoint paths from them in \(H_i\) to distinct P vertices. Let \(F_i\) be the actual prefix from \(a_i\) back to the start \(x_i\) on P. Inside \(H_i\), split each vertex into input and output with a unit capacity gate. Use both directed arcs of each ordinary adjacency, from output to input, with no ordinary outgoing edges at P vertices. P outputs can discharge to one sink. Give ordinary and discharge arcs capacity at least three. A source has unit arcs to the two contact inputs. Install the one initial unit from \(a_i\) via \(F_i\) to \(x_i\).

There is a simple residual augmentation for a second unit by the disjoint paths. Give every ordinary forward edge cost one, including any remaining capacity on an occupied adjacency, and every other residual arc cost zero. Choose a cheapest simple residual path. It starts via \(c_i\) and its last discharge is at some other P site. The initial P discharge remains, since the sink is not visited internally. No other P site apart from \(x_i\) can be met before that final discharge, since a new P site is unoccupied and has no ordinary exit.

This path pays more than \(B/10\). Otherwise the two units after augmentation and removing cycles give two disjoint paths to different P sites, using at most \(A+B/10\) actual ordinary edges. Close them via either of the adjustment choices. One endpoint is \(x_i\) and the other lies within \(2A+B/10\) of it along P since P is geodesic off y. This gives a unit variation on a clean B-window through price \(2B\), the same contradiction as in [§2 of the earlier argument](radial_active_return.md#2-a-single-additional-separation-at-each-counted-start).

## 3. The order of contacts on the initial path

Index \(F_i\) by \(0,\ldots,h\) from \(a_i\) to \(x_i\). A new visit to it is at an input. To proceed, the augmenting path must follow a reversed initial adjacency to the preceding output, possibly continuing farther back by reversed gates and adjacencies. The initial source cannot be revisited. In particular the number of such visits, and hence the number of ordinary portions between them, is at most \(2h+3\).

When an ordinary portion goes from an old output of index p to the next old input of index b, we must have \(b>p\). For \(b\le p\) one could instead use the zero-cost reversed chain back to input b and omit the positive-cost portion. Even a residual walk suffices for a cost improvement since loops can then be erased. The sum of all backward displacements on the reversed adjacencies is at most h by simplicity. Thus the total of these **positive** old index advances is at most \(2h\). This counts actual distances along \(F_i\) between the endpoints of complete intermediate portions, independent of the number of returns to it.

Let
\[
           S_i= V(F_i)\cup U_i\cup\{y\},\qquad S=\bigcup_i S_i.
\]
Cut the residual path at the end of its first \(b_0=\lfloor B/100\rfloor\) paid edges. Every visited site off \(F_i\) is reached at a free gate. It also has an ordinary route to \(x_i\) in \(X-y\) of cost at most \(b_0+2A+O(1)\), using only this prefix and its initial approach support. Indeed go back to the most recent \(F_i\) site and follow \(F_i\) to \(x_i\), or reach \(c_i\) and use the given approach in reverse to \(x_i\). The prefix meets no \(S_j\) for \(j\ne i\) before that cut. A first such hit would be off \(S_i\) and at no ordinary P site. Continue to \(x_j\) in the other approach's support, reaching the first P site there and augmenting at cost at most \(b_0+2A+O(1)<B/10\). The ordinary continuation avoids \(S_i\) by the assumed disjointness.

Keep the consecutive ordinary portions of the prefix strictly outside \(F_i\), deleting the edges at each \(F_i\) visit as well. Omit singleton pieces. Every remaining edge costs one and lies in \(X-S\). There are \(O(h+1)\) pieces and the retained length is \(b_0-O(h+1)\).

Write \(s_E,t_E\) for the two physical ends of a retained piece E, and use \(\lambda_E\) for its length. Then
\[
                         \sum_E d_X(s_E,t_E)=O(A).              \tag{3}
\]
For pieces between two old visits use their former index advances and the two edges lost to the gates, in total \(O(h+1)\). The initial endpoint \(c_i\) has X distance at most A from \(x_i\), as do the old path sites.

Only a possible truncated final ordinary portion needs care. Consider its **full** maximal off-\(F_i\) portion before truncation. Both ends of this portion in the physical graph are within \(O(A)\) of y. It begins at \(c_i\) or next to \(F_i\), and ends at a P site or next to \(F_i\). Here every P site has X distance at most R to y. This portion is geodesic between its ends off \(S_i\): a shorter ordinary connection there could be used in the residual network, stopping at the first extra P site if one occurs. Nothing off \(S_i\) is occupied. Simplifying the resulting residual walk would contradict minimum cost. The set \(S_i\) together with the two ends therefore has X diameter \(O(A)\). By [the compact-label observation](radial_private_bypass.md#4-all-the-long-costs-are-in-compact-original-neighborhoods) the truncated endpoint also lies within X distance \(O(A+r)=O(A)\) of y. This proves (3).

## 4. Disjoint balls at a common deletion

For any two visited sites off \(F_i\) on this prefix, use their paid positions, meaning the cumulative numbers of forward ordinary edges when reached. Their distance in \(X-S\) is at least the difference of the positions. Indeed from the earlier site a shorter connection could follow ordinary arcs in the residual graph and then continue at the later site. If an intervening P site occurs, it is free and could end the augmentation earlier. This is again impossible by the cost bound or minimality. In particular each E has distance \(\lambda_E\) in this deletion.

At the paid position of \(s_E\) place a closed real interval of radius \(\lambda_E\). Choose a disjoint subfamily by decreasing radius, discarding all intervals touching a chosen one. The intervals expanded about their centers by a factor of three cover the original list. The forward halves of the original intervals have disjoint interiors by their order on the residual path. Consequently the sum of the chosen radii is at least one sixth of the retained length. The open \(X-S\) balls about the corresponding \(s_E\) with these radii are disjoint for the same test.

These balls are disjoint across different tests as well. If two met, the ordinary connector between their centers would cost at most \(2b_0\). Follow the i prefix to its center, take this connector and then follow the j center's route to \(x_j\) in §3. Its prefix and support miss \(S_i\). All the continuation is available in the i residual graph. Stop at the first P site if necessary. Its cost is at most
\[
                         4b_0+2A+O(1)< B/10,
\]
contrary to §2. The balls are measured in the same deletion; their estimates used no disjointness assumption on the original residual paths.

There are \(O(H)\) selected balls and \(|S|=O(H)\). Apply [the single metric bill (3)](expander_shared_metric.md#3-simultaneous-payments-for-disjoint-balls-without-a-common-surviving-component) at the actual endpoints of the selected pieces. Their radii sum to \(\Omega(lB)\), while their total X distance is \(O(lA)=o(lB)\) by (3). This proves (2).

[The finite checks](radial_active_augmentation_check.py) and [receipt](radial_active_augmentation_check.txt) cover minimum residual routes with backward motion, the total forward progress on an old path, true distances in the common deletion, and the one-dimensional selection rule.
