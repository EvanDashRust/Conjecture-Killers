# Fragmenting and lifting only the finite-price components of a logical line law

30 December 2026 UTC. Written transfer with the cited dependencies. The conditioning event can have arbitrarily small fixed positive probability. No estimate proportional to physical decoration volume is needed.

## 1. Statement

Use finite simple logical graphs of degree at most a fixed \(\Delta\) with one oriented simple rim \(C_i\) of \(m_i\to\infty\) sites. Assume every nonempty set missing a marked set of size \(o(m_i)\) has at least three outside neighbors, padding the marks if necessary to account for very small complements. Use actual private physical slots with the hypotheses below.

* Each slot is a bare unit edge or a genuine finite through graph between the two ends, with all its interior vertices full. Every vertex belongs to some terminal path. There is a unit step between two true terminal prices on each nonbare slot. At bounded true maximum the order of a slot is bounded, as in [the order test](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness).
* The full physical expansion is simple, has no dyadic cycle, and has order at most the [one-defect minimum](terminal_comparison.md) N. All slots have disjoint interiors off the logical sites. In particular all independent prices on each logical circuit are licensed.
* For each fixed \(\eta>0\), at some fixed \(R\ge2\), eventually there are at most \(\eta m_i\) vertex-disjoint logical paths between distinct rim sites with open interior off the rim and reaching distance R from the rim in the logical graph. Equivalently for this argument one can directly supply the finite regions and marks of [the rim flag construction](rim_flags.md#a-finite-piece-on-the-scale-m).

Take a local limit rooted at a uniform rim site. The connected rooted component carries a system of disjoint oriented lines from the rim edges. Record true slot maxima in compactified integers, and the whole two-terminal structure and a chosen maximizing path at every finite maximum. These extra decorations can be obtained on a further subsequence, using bounded order for each fixed maximum. A slot of divergent price can be given a single infinity mark. Record any further compact decorations needed by the application, for example colors on the lines.

On an invariant event E of positive probability assume **every** visible slot has finite maximum. Assume the maximum of the outgoing line edge at the root has finite mean conditional on E. One sufficient condition is that after dropping a bounded number of rim edges the summed maxima are \(O(m_i)\). Indeed truncate all prices by a fixed H, pass to the limit and then let H grow.

Then almost surely on E there is **exactly one** visible line. In particular the event of two lines of different colors on this finite-price part is null. The proof does not exclude an infinite-price slot elsewhere in the unconditioned limit, nor does it infer E merely from finite prices on the line itself.

## 2. Fragmentation at a fixed true cap

Use the setting of [price fragmentation](price_fragmentation.md), but allow arbitrary bare and nonbare edges of the type just specified with all true maxima at most a fixed integer J. Its conclusion holds with the **same coefficient** \(C_\Delta\) on the number z of marked sites. Only the component size bound may also depend on J. In that proof, absence of dyadics on the physical expansion gives the bare loss input on bare subgraphs. Here is the change to its expansion argument.

Call all nonbare edges selected. Give each such edge two consecutive prices from its menu, and keep the unit price on bare edges. For a depth-r projection with active crossings witnessed within s steps and intersection budget A, use the preparation of [polynomial activation](polynomial_active.md#a-large-balanced-system-with-changes-on-every-branch). It uses only graph structure and the selected flags. Each retained witness is disjoint from the others and misses all used red branch sets except the two at its ends. The modified sampling from [price fragmentation](price_fragmentation.md#make-witnesses-with-bounded-congestion) costs \(8A(s+2)^2\) in density.

Write \(M=4r+1+s\). For a prescribed number q of main branch sites the balanced subdivision on \(q+3\binom q2\) sites costs \(O(q^4)\) in density by [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/pdf/2204.12012#page=2). Each link has a common number \(p\ge4\) of projected steps between its two end trees, using three private intermediate sites and a balanced subdivision. Replace crossings between internal visits as in [the projection lemma](activation_minor.md#the-projection-lemma). These replacements on disjoint pairs of internal visits put at least \(p/4\) selected edges on each link, costing at most \(Mp\) logical edges overall per link. They do not require any interval assumption on other selected edges. The link paths have separate interiors, and turns in the end trees have at most \(2r\) edges. In each lift of a single simple cycle the link prices, including their selected unit changes, can be used independently.

Put
\[
 T=8JMp,\qquad k_0=161JM,\qquad q=200JM k_0 .
\]
With lower choices each link and each turn costs at most \(JMp<T\). For cycles through the first k main sites in any fixed cyclic order, let \(L_k\) be their lower total prices. Then for \(k_0\le k\le q\),
\[
 kp/4\le L_k<2kT,\qquad L_{k+1}-L_k\le5T\quad(k<q).
\]
Indeed there are two added links and at most three new turns in one insertion. The attainable interval at each k has width at least \(kp/4>5T\), and \(L_q>2L_{k_0}\). At the first crossing of the next power above \(L_{k_0}\), the preceding cycle realizes that dyadic. This argument omits the costly-pair stage of polynomial activation entirely.

Thus the projection density bound is \(O(A(s+2)^2(JM)^8)\), more than sufficient with the exponent 48 there. At fixed J all the robust-block, witness congestion and separator estimates in [price fragmentation](price_fragmentation.md) now apply. In particular the [Plotkin–Rao–Smith separator](https://arxiv.org/pdf/1504.04821#page=2) contradicts expansion for sufficiently large order depending also on J. The only linear charge on z comes from the final block accounting with the bare loss constant A′. It is still \(6A'+1\), independent of J, the expansion threshold and the target fragmentation error.

## 3. Localizing on the invariant event

Fix a desired flag density b on the original rim scale m, suppressing the graph index. Choose \(\eta\) small in terms of \(b,\Delta,C_\Delta\). Obtain a set X meeting all the remote paths of §1 with \(|X|\le2\eta m\), by [the rim flag argument](rim_flags.md#a-finite-piece-on-the-scale-m) using [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3). Delete X and restore lost rim sites with just the rim edges. Keep the block F containing the rim. Mark all sites of F missing original incidences and all old marks that are retained. When dropping a branch off the block, a mark in the branch pays for its new marked attachment, since otherwise the branch violates the three-neighbor condition. Consequently
\[
 |F|\le D_R m,\qquad z_F\le 2(\Delta+1)\eta m+o(m)
\]
for a finite \(D_R\). Every site of F lies within R of the original rim in the **original** graph. For a non-rim site, two disjoint approaches in the kept block put it on an ear missing X, so this follows from the cut. The three-neighbor condition holds off the new marks in F.

Take a sequence of cylinders B on finite decorated balls approximating E in probability. Use cylinder continuity sets in the original limiting distribution, for example clopen tests with finite truncations in the compact integer coordinates. In F assign each vertex v any one original rim site \(a(v)\) within R, taking the site itself on the rim. Keep a vertex if and only if B holds at \(a(v)\). Call this accepted set U. In this classification one tests the **whole original logical graph**, before any deletions. No consistency of nearest-site tie breaks is needed.

For clarity, as the approximation error tends to zero one has
\[
       \#\{uv\in E(F):|\{u,v\}\cap U|=1\}=o(m) .              \tag{1}
\]
Indeed an edge counted there has assigned roots at distance at most \(2R+1\) which disagree on B. At fixed B the probability of seeing a disagreement in that radius converges under uniform rim rooting. In the limit E agrees everywhere on the component. By transport between line sites the chance of seeing an error within \(2R+1\) is at most the degree-bound ball size times \(\mathbb P(B\triangle E)\). This transport follows from double counting at finite rim sites for local tests and extension to measurable tests. Each rim site accounts for a bounded number of edges of F at fixed R. These bounds give (1) by taking B along a slow diagonal.

With R now fixed choose J so large that incident edges of true price greater than J at sites in U number at most \(\eta m\) eventually. More precisely, a charged site has an accepted assigned root seeing such a price within \(R+1\). In the limiting law the probability of this event is at most
\[
 \mathbb P(B\triangle E)
 +\mathbb P(E,\ \text{a price above J in the ball of radius }R+1).
\]
The second summand tends to zero, since all prices in the ball are finite on E. Multiply by the fixed bound on incidences per assigned root and take the second summand sufficiently small first. The same slow diagonal establishes the estimate in the finite graphs. No bound is imposed on prices in a neighborhood of an arbitrary rejected site.

In \(F[U]\) delete all remaining edges of maximum above J, marking their endpoints. Mark also all old marks in U and all endpoints in U of the edges in (1). This gives a graph of the type in §2 with at most
\[
                     (2\Delta+4)\eta m+o(m)
\]
marks, and order at most \(D_Rm\). Apply §2 with \(\epsilon D_R<b/3\). Flag in the original graph all those marked sites and the fragmentation deletions, setting no extra flags on the unaccepted region. The total is at most \(bm\) for large indices by the initial choice of \(\eta\). Any clear component meeting an accepted unflagged rim site is of bounded order, since every missing incidence there would meet a flag before it could leave the retained fragment.

Take these constructions at countably many b tending to zero. One common slow diagonal and joint subsequence suffice. Include at each level the acceptance marks at rim sites and all flags in the limit. Almost surely the rim-root acceptance mark agrees with E at every level. To see this without a continuity assumption on E, compare the moving classifier with **any fixed earlier** approximating cylinder. Along the diagonal the disagreement probability differs by \(o(1)\) from the limiting-law disagreement of these same two cylinders. Its upper limit is at most the error probability of the fixed cylinder. Pass to the joint limit and then let the fixed cylinder error tend to zero. This also explains why conditioning on E did not require any finite invariant partition before constructing F.

## 4. Ends, clear components and lifting

Now condition on E. Transport between line sites remains valid since E is invariant. At each level b every unflagged line site has a clear component of size at most some fixed \(K_b\), by §3 and visibility. Visibility follows by transporting to a nearest member of any invariant nonempty family of line sites. The conditional probability of a flag in a fixed r-ball about the root is at most \(C_{\Delta,r} b/\mathbb P(E)\). For two levels \(\theta,\alpha\), with \(\mathcal P\) the set of line sites, \(Z_\alpha\) the finer or coarser flags as indicated by the subscript, and \(C_\theta(o)\) the clear component, we have
\[
 \mathbb E\left[
 {\bf1}_{o\notin Z_\theta}
 \frac{|C_\theta(o)\cap Z_\alpha|}{|C_\theta(o)\cap\mathcal P|}
 \ \middle|\ E\right]\le \alpha/\mathbb P(E).
\]
Use zero at a flagged root. In taking the finite limit use zero also when the component has more than \(K_\theta\) vertices. Then this is a bounded local test on **all** approximants and every \(\alpha\)-flag is counted at most once before division by m. Under the conditioning the extra truncation is immaterial.

The [two-level proof](fragment_m.md#the-two-level-use-at-a-line-root) gives at most two ends on E. Its positive lower bound on selected centers is conditional, and the upper bound just obtained can still be made arbitrarily small after fixing the separating radius and its positive event. Almost surely every nonempty finite set in the logical limit has at least three outside neighbors by local transfer, since the original marks are missed in every fixed radius.

Suppose now there are at least two visible lines with positive conditional probability, and condition further on that invariant event. In the one-ended case no cutvertex is possible by the finite-set condition. In the two-ended case use the [guard direction argument](visible_line_transfer.md#preliminaries) to see that all lines are longitudinal. A cutvertex would separate the two ends and be used by every line, contradicting disjointness. Thus we work with a 2-connected logical component in either case.

Replace **every** logical edge by its whole retained finite physical slot, using the chosen maximizing path on the line edges as the new lines. This produces a locally finite, 2-connected simple graph. Indeed, deleting an interior site of a slot leaves every surviving interior portion connected to at least one pole, and the rest of the graph still connects the two poles by 2-connectivity. Deleting a logical site leaves every incident slot attached to its other pole. The full physical stars give minimum degree at least three. A prohibited finite cycle would be visible within a fixed finite decorated logical neighborhood in some finite approximant. The two-site comparison for finite parts is automatic on this growing denial, since \(N=\infty\). Equivalently each required fixed finite order is below the comparison order eventually. Finite replacements preserve the number of ends, by enlarging any finite separator first to include the poles of all slots it meets, and comparing the infinite components after removal of the resulting finite logical set.

Let \(P(x)\) be the chosen half-open maximizing line path from a logical line site x, including x and excluding the next logical line site. Its cardinality is the outgoing maximum, of finite conditional mean. Reroot with bias \(|P(x)|\) and then choose a uniform vertex of \(P(x)\). Transport on the new line sites holds by applying the old transport to
\[
                  \sum_{v\in P(x),\,w\in P(y)} f(v,w)
\]
and dividing by that mean. Independent labels can be used to coordinate isomorphic slot copies if needed. This step does not require a moment of the number of vertices in the expanded slots.

At level b cut every physical edge incident with a flagged logical site. A physical component meeting a line and containing an unflagged logical site is contained in a finite union of finite slots. Indeed its logical vertices are in one clear logical component meeting a line, unless the line was met only in a slot interior. In that case any access from the interior to the rest is through a logical line end of that slot and such an end must be unflagged. Components containing only interior sites are finite within a slot. If finite components **everywhere** are required, additionally cut all edges in components missing the physical lines. This has vanishing visibility at line sites: every path from a line to an extra cut already traverses one of the original cuts. Under the rerooted law, a cut endpoint within fixed physical distance r requires a logical flag within \(r+2\) steps of the original line root, allowing for its outgoing slot. The conditional probability tends to zero by the logical flag estimate and integrability of \(|P(x)|\), using truncation for the bias.

Apply [one end at line roots](line_root_one_end.md) or [two ends at line roots](line_root_two_ends.md). Both require a unique visible line, contradicting the further conditioning. This proves §1. The argument does not move an exceptional infinite price into a finite physical expansion. Every use of the physical graph was on the fully finite event.

This is a written consequence of the linked arguments. It uses no new computational or formal certification.
