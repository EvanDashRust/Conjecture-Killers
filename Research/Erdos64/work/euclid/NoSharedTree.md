# Eliminating the shared-contact alternative at the squared-logarithm scale

2 January 2027 UTC. **Conditional contradiction.** We exclude the entire second type of [NarrowForks](NarrowForks.md), including both alternatives in [SharedCrossings §1](SharedCrossings.md#1-two-remaining-alternatives), under the uniform inputs in §1 below. The argument needs no density or interval premise on any of the passages that avoid the merged vertex. The first type, an ordinary raw tree, is a separate obstruction.

## 1. Scope and order of constants

Consider a sequence of subdivisions as in SharedCrossings §1, with \(q\to\infty\), fixed \(\delta>0\), \(0<\epsilon<1/10\), and every measured through maximum in \([q,(1+\epsilon)q]\). Use the genuine physical expansion of one successful strict comparison, with the **same** final v. In particular every off-pole site including v is full, and every occurrence in the marked subdivision has at least three v incidences. The hypothesis \(q\asymp\sqrt L\) can be weakened to a uniform \(O(q^2)\) cap on the length of any single **tail** from v stopping at the first measured site of each needed rival. The cap follows from [SharedCrossings §2](SharedCrossings.md#2-access-from-either-terminal-to-v) in the application. No upper bound of order q is assumed on an arbitrary path inside a measured network.

Additional hypotheses are the following written inputs with **all** their comparison, hereditary, stationary and limiting dependencies at the indicated strict graphs.

* [Mabel label_detour §1 (2)](https://github.com/EvanDashRust/Conjecture-Killers/blob/6361e0ed2798a09ce183a41ce8253220bcdab257/Research/Erdos64/work/mabel_ii/expansion/label_detour.md#1-statement-and-price-input) on the connected strict two-terminal slots at v. Only its signed estimate is used. We do not need the stronger conclusion on a proper family with many labels.
* [Astra cheap_consecutive_prices §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/cheap_consecutive_prices.md#1-statements) for ordinary strict serial slots at their own maximum. Equivalently, on the tails at v we require any fixed run at cost at most the minimum plus little-oh of the maximum as it grows. For slots in the measured part an unlocated fixed run suffices.
* [Astra marked_slot_loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/marked_slot_loss.md) for **bounded** slots on the four-mark compression of a rival. This is used only with a fixed cutoff J chosen after the required run width. The slot interval premise above J is then vacuous. No finite-to-asymptotic transfer through a first failure is presumed.

These implications are conditional even when the local graph's strict order is established. The marked loss input has a long proof tree. The conclusion is that no such marked sequence exists. Fix \(\delta\) first, then the integer constants of §5, then the single fixed run width, and only then the cutoff in the four-mark test and order thresholds. The finite crossing argument does not depend on any of the unevaluated thresholds.

## 2. Every actual tail has small minimum

For an unused direction still supporting a further marked fork, denote its measured network by M, its poles by a,b, and the whole test by H. The attachments in H have a useful exact form. For each internal site t of M with extra incidences, group everything attached there out to v in a single graph \(T_t\), including a direct tv edge if present. Omit measured edges. Every open vertex of this graph is full. Its components off t,v meet both contacts, since otherwise a strict one-joint comparison, pruning a possible leaf, fails. This follows as well directly from the construction in LocalBlockCount §4. Off-block material has just its one joint before the exterior slots to v are added. Distinct \(T_t\) are private off v and their respective t. All H edges are in M or these graphs. Every simple a,b path avoiding v stays in M. There are at least two different t by taking the two open sets at the further fork as in SharedCrossings §2.

Each \(T_t\) is a bare edge or a real ordinary serial slot, by the strict block-chain argument of [Mabel radial_branch_volume §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/6361e0ed2798a09ce183a41ce8253220bcdab257/Research/Erdos64/work/mabel_ii/expansion/radial_branch_volume.md#4-three-losses-at-strict-order). All its proper prices are tail prices, at most \(Cq^2\). There is a simple path inside M of length at most \(2.2q\) from t to any other such site s, by joining portions of actual measured traversals to a common pole and erasing repetitions. Use one of these paths of cost r. At **all** prices of the two tail slots we obtain true cycle prices by adding r. For true minima \(d_t,d_s\) and maxima \(P_t,P_s\), the signed input gives
\[
             \gamma(d_t+d_s)<r+\eta(P_t+P_s)+6C_\eta .
\]
Indeed each slot has at most two low sites. If the sum of the two supplied interval excesses were at least r, the full cycle interval would reach twice its start and contain a dyadic. Its starting length is at least three. Let q grow before letting \(\eta\) decrease. Uniformly,
\[
                            d_t=o(q^2).                         \tag{1}
\]
The statement holds at **each** t, rather than just some cheap attachment of the rival. Thus for either pole we can choose a v access missing the opposite pole of cost \(o(q^2)\). Append the appropriate part of a fixed measured traversal through t.

## 3. One interval in the right place

Fix any positive integer W. For an unused direction as above we have the following alternative for large q.

1. Its measured price set contains an integer interval of width W.
2. From v to either prescribed pole it has an interval of width W at costs \(o(q^2)\), missing the opposite pole. One can prescribe a single attachment t and the same final measured segment throughout the interval for that pole.

For the second conclusion it suffices that \(\max_t P_t\to\infty\). Select a maximizing t and apply the serial cheap-run theorem with \(W+1\) prices. Equation (1) and the uniform maximum bound give the claimed upper cost, including the final measured segment. To prove the alternative, work on a subsequence where the first conclusion fails. We show \(\max_t P_t\to\infty\) there.

Suppose instead all \(P_t\le J_0\) on a further subsequence. Compress H at the marks a,b,v and one additional site by the maximal-set construction of radial_branch_volume §4. Thus inclusion-maximal nonempty sets off the marks with at most two neighbors outside them have exactly two. They are disjoint and nonadjacent by exterior submodularity and the adjacent union test. Restore their actual private slots including any edge joining their two contacts. The remaining simple logical graph has at least three exterior neighbors at every nonempty unmarked set by restoring all the slots incident to the set. All unmarked stars are full in H. Consider one compressed slot.

* If an open site belongs to M, take a measured traversal through that site. Its endpoints a,b are marked. The traversal enters and leaves the slot at distinct contacts, using both, so v is **not** a contact. No measured possibility outside the slot is needed twice. Replacing the part between these contacts by any slot passage keeps a simple a,b path avoiding v, hence a measured path. The slot has bounded maximum in terms of W by the ordinary run input. Otherwise it would give the first conclusion by translation.
* If no open site belongs to M, all its open components are inside individual \(T_t\). Every such component must use both slot contacts. A simple transit through it lies inside that \(T_t\), since every nonmeasured site other than the marked v has all its incidences in its own attachment. In \(T_t\) **every simple path** has bounded length in terms of \(J_0\). To see this, its block chain has at most \(J_0\) terms. In a nonbridge term each cycle costs at most \(2J_0\) by disjoint approaches from the two chain contacts. Join the endpoints of any simple path in that term by a shortest route of length at most \(2J_0\), using a common cycle. At the successive visits to this route each intervening segment is one edge or closes a simple cycle with a subroute, hence costs at most \(2J_0\). There are at most \(2J_0\) such segments. A simple path in the chain visits each block in at most one piece. This gives the bound, including when a compressed slot contact lies strictly inside an attachment. A direct contact edge costs one.

Consequently all compressed slot maxima are bounded by some fixed J. The four-mark graph satisfies the hypotheses of marked_slot_loss, so its order is bounded. A measured a,b traversal projects to a simple path on it with whole-slot prices through J, contradicting measured maximum at least q. This proves the alternative. In particular a long slot hidden in the final attachment is useful here, even though it may give no price change whatsoever on a measured traversal.

## 4. A line with separated crossing costs

Start at the first fork of the given subdivision. At each branching node take the immediate child of **smaller measured maximum** among the two required directions. Resolve a tie either way. Follow the prescribed portion to the next fork. Use the first \(h=\lfloor\delta q/2\rfloor\) forks. Write \(P_i\) for the current parent's measured maximum and \(s_i\) for its unused immediate competitor's measured maximum. Then
\[
                         P_i\ge s_i\ge P_{i+1}.
\]
Indeed both costs fit the current maximum and all subsequent through maxima fit that of the chosen child. Each integer parent maximum occurs at most twice, since only a bundle can have zero drop and two bundles cannot be adjacent. Hence \(s_i\) is nonincreasing and **each value occurs at most three times**, by the intermediate parent values. This choice of line is independent of the cardinality selection in MixedTwins. Its conclusions are not imposed on this line.

Use the two strictly advancing physical paths of [SharedCrossings §3](SharedCrossings.md#3-the-two-paths-past-the-forks-advance-strictly-on-both-sides). At the **second** unused competitor apply §3 of this note. If it supplies the measured interval, use the first and last as cheap v accesses on the first path. Cross at the second and third competitors with that measured interval at the second and any fixed measured choice at the third. If instead the second supplies the interval to v, use it as the first access, the last as the other access, and make no crossing at the third. These two cases give a starting interval of cycle lengths \([b,b+W]\) with \(b=o(q^2)\). All other segments use the first path. The two access paths occupy different open competitors, hitting v only at the common end.

Make adjacent disjoint pairs from indices 4 through \(h-1\), with at most one discarded. There are \(m\ge\delta q/8\) such pairs for large q. At each pair \(i,i+1\) we can independently add the integer
\[
          b_j=s_i+s_{i+1}+e_j,\qquad
          e_j=\text{second path gap}-\text{first path gap}.
\]
Use both maxima and switch back as in SharedCrossings §4. Thus **every subset sum** of these increments plus the initial interval gives actual cycles in the same comparison graph. We have
\[
        1.9q\le b_j\le2.3q,\qquad \sum_j |e_j|\le\epsilon q.      \tag{2}
\]
The latter uses only the combined length of both reference paths. The uncorrected pair sums are nonincreasing with multiplicity at most three, since equality at two indices forces equality in each coordinate.

## 5. A fixed initial interval suffices

Set \(H=\lceil 32/\delta\rceil\). At least \(m/2\) of the corrections have absolute value through H by (2). Each corrected integer there occurs at most \(3(2H+1)\) times. Thus we can keep n different increments with
\[
           n\ge\beta q,\qquad
           \beta=\frac{\delta}{48(2H+1)} .
\]
The following integer constants depend only on \(\delta\).
\[
             D=\lceil 1000/\beta\rceil,\qquad
             W=\lceil 100D/\beta\rceil .
\]
This is the W used in §3. No claim of uniformity in W is required.

Sort the n retained values. In successive full groups of \(2D\) pair each of the lower D entries with the entry D positions higher. Their differences are at least D by distinctness. Their total is at most \(D(2.3q-1.9q)\), since each gap in the sorted list is covered at most D times. Discard differences greater than W. At least \(n/2-D-0.4Dq/W\ge n/3\) pairs survive for large q. Select \(r=\lfloor n/20\rfloor\) of these pairs. Each consists of two disjoint *increments*, each already realized using two crossings.

Use exactly one increment per selected pair. Start with the smaller one each time. Each switch to the larger increases the price by at least D and at most W, so the interval of width W grows without holes. The resulting width exceeds \(3q\) since \(rD>3q\) eventually. Its bottom B satisfies
\[
                             B\le b+2.3qr .
\]
At least \(n-2r\) retained increments have not been used at all. Add these one by one. Each increment is smaller than the current width. The intervals overlap and reach beyond \(2B\), since \(1.9q(n-2r)> b+2.3qr\) for large q by \(b=o(q^2)\) and \(n\ge\beta q\). A power of two at least four is an actual cycle length. This is impossible in the successful test and proves the conditional contradiction.

## 6. Consequences and limits

At fixed \(\lambda>0\), the lower-bound regime \(\ln(n/|S|)\ge\lambda\sqrt L\) in [RelativeSquareLog](RelativeSquareLog.md) now forces an **ordinary raw tree** under §1, by NarrowForks §§1 and 7. Under the additional ordinary inputs the restrictions of [TwinMenus](TwinMenus.md) apply to that tree. There is no v there providing the two short returns. The crossing construction must not be closed by identifying arbitrary extremes in an ordinary body.

This does not exclude all receivers, nor does it assert that the logarithmic regime holds in a putative counterexample. It is an elimination within a precisely specified near-equality case. The same argument excludes a marked subdivision at the specified scale whenever the single-tail cap holds, regardless of how the subdivision was extracted.
