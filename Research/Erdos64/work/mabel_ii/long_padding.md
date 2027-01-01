# Keeping the short switching core while extending to long returns

1 January 2027 UTC. This combines [short routing](short_routing.md), the variable-modulus setup of [weighted short returns](weighted_short.md), and the extension problem of [linear prescribed prices](../astra63/linear_prescribed_anchors.md). We move **both** contacts at each step and allow an earlier forbidden set. The length prescription here is for unit logical costs. We will apply it **only on routes that are genuinely bare**.

## 1. The form needed

Let G be finite simple of order n, vertex expansion at least \(1/t\), \(t\ge1\). Put \(L=\ln(2n)\) and assume \(t^7L^{10}=o(n)\). Then there are nested induced graphs
\[
                         J\subset E\subseteq G
\]
of expansion \(\Omega(1/t)\), with \(O(t^5L^9)\) sites omitted in total. They have the same central modulus \(H=O(t)\), with every J anchor an E anchor and the same potentials \(\phi\) on them. All paths in E between distinct anchors have their prescribed residue as in [the stable price rule](short_routing.md#2-central-pieces-and-a-short-test-for-the-divisor).

One may forbid \(Z\subset J\) of size at most \(t^3 L^2\). First prune J off Z to a graph \(J_1\) retaining half its expansion, losing \(O(t|Z|)\) sites in all. One may also forbid \(W\subset J_1\) of size at most \(tL\) and one vertex v of \(G-J\). Take distinct original J anchors x,y in \(J_1-W\). Assume that even after any one additional vertex deletion, or none, at least one surviving x or y reaches the giant in \(J_1\) off W and the deletion. For an absolute \(c>0\), all sufficiently large n give a simple x,y path in E missing \(Z,W,v\) of **every** length m satisfying
\[
          \lceil t^3L^5\rceil\le m\le cn/t,\qquad
                         m\equiv\phi(x)+\phi(y)\pmod H .          \tag{1}
\]
The pruning of \(J_1\) may use the stated rule before selecting x,y,W. We do not require these endpoints to be anchors of the new pruned graph. One path per test is supplied.

## 2. The short part and the exceptions

Use [weighted stabilization §2](weighted_short.md#2-stabilizing-without-a-fixed-cap-on-the-modulus) at cap 1 with just one change. Continue at odd factors too until no trial increases H. The initial number of possible increases is still at most \(3\lceil\log_2(2n)\rceil\), since \(H=O(t)\) independently of parity. Keep the stopping graph E and obtain J after reserving three permanent buffers as in §3 there. Then \(D=\lceil tL^2\rceil\) bounds the available changes, and the permanent and temporary sizes are
\[
              b_0=\lceil\lceil t^3L^5\rceil tL\rceil,\qquad
              b_1=\lceil t^3L^3\rceil .
\]
In particular both graphs have the same integer. Their omitted order, expansion losses and price tests have the bounds there. Use two permanent buffers not containing v.

For the first two stems use \(J_1\) in the [terminal attachment proof](short_routing.md#5-attaching-the-two-requested-ends). Here is the change for a general W. After a further fresh pruning of \(J_1-W\) take its central anchors as possible targets for two tails. There are \(\Omega(n/t)\) of them, and every surviving one is in the indicated giant after any one deletion. Indeed at most one link or anchor is lost in that smaller central graph, leaving the other anchors connected and too numerous for any small component of \(J_1\) after \(O(tL)\) deletions. The two individual permanent certificates can be pruned off Z,W,v,x,y and the preceding tail as needed. They miss \(o(n/t)\) sites, still reach their buffers, and give two disjoint tails of cost \(O(tL)\) to different such targets. One surviving source can reach an intact tail after a single deletion. Apply the [short flow lemma](short_routing.md#3-short-flows-with-a-fixed-number-of-terminals) **in** \(J_1\) with W, terminal and tail exceptions. Both independent stems together cost \(O(t^2 L)\). Z was already absent from \(J_1\).

Now select the switch list, with the two stems fixed, by [the advancing procedure](short_routing.md#6-a-switch-at-each-fresh-step). The prunings of the switching graphs are from E, respecting the stability test as in [weighted short returns §3](weighted_short.md#3-prices-and-site-counts-during-routing). Include Z,W and v among the initial exclusions in E. This adds at most \(O(t^3L^2)\) sites, within every cumulative loss bound there. All but the first use of any temporary tip start with the earlier exclusions already paid in its certificate. The interval of increases through \(5D\) at multiples of H is still available by [the online lemma](linear_switches.md#2-obtaining-the-exact-required-step-online).

The reserved support outside the current tip A and final permanent buffer B, counting the earlier exclusions as well and **including all alternative arcs**, has order \(O(t^3 L^4)\). Denote it by F. The two remaining contacts in A,B are their only visits. Each has an internal path to a large certified expander, avoiding the other buffer and F. For B one can still forbid a further \(O(t^2 L^3)\) sites off A and B in making a family of disjoint open approaches. Indeed \(|F|+b_1+O(t^2 L^3)=o(b_0/t)\). The A certificate already excludes B and everything except the latest batch of cost \(O(t^2 L)\), which is \(o(b_1/t)\). In both cases the reachable graphs miss \(O(t^5 L^9)\) sites of G. All the small switches are now fixed as a **list** with its baseline and alternatives. The subsequent long extension needs no further stable trial.

## 3. A larger pruning range

For expansion \(\beta\le1\) on a graph of order N, deletion of at most \(\beta N/100\) sites permits further pruning of at most four times the deletion size divided by \(\beta\), retaining expansion at least \(\beta/4\). Here N denotes only the graph order. To check this, for f initial deletions and the union U of successive sets failing the quarter-rate test, the old boundary has size at most \(f+\beta|U|/4\). Until half order we have \(|U|\le 4f/(3\beta)\). At a first crossing its order is at most \(N/2+4f/(3\beta)\), since the last removal has size at most half the current graph. But the original exterior size b at that crossing satisfies
\[
             b\ge\beta(N-|U|-b),\qquad b\le f+\beta |U|/4 .
\]
The first inequality uses expansion of the remaining nonneighbors. Since \(|U|\le0.52N\), the first gives \(b\ge0.24\beta N\), the second \(b\le0.14\beta N\). This proves the pruning estimate.

## 4. Transferring both contacts at once

We give a separate routing lemma for the long part. It is convenient to state its weaker size requirement here. Fix \(\beta>0\), and suppose the ambient E has \(n-o(n)\) sites, expansion \(\beta/t\) or better, and \(t^5L^4=o(n)\). The extensions need no stabilized modulus. They stay in E.

Keep two disjoint connected buffers A,B, with internal diameter \(O(tL)\), that meet the reserved material just at one specified contact each. The two contacts will be used once as the starts of separate new paths. The forbidden set F, disjoint from the buffers, includes all earlier material off these buffers and all exclusions. It has size at most \(\epsilon n/t\), where \(\epsilon>0\) is sufficiently small in terms of \(\beta\). Assume
\[
                |A|+|B|=o(n/t),\qquad b=\lceil t^3 L^3\rceil .
\]
For each buffer assume a certificate in E of expansion \(\Omega(1/t)\) on at least \(0.9n\) sites, missing the other buffer. It reaches the given buffer in a large expander even after excluding F and \(O(t^2L^2)\) further sites off that buffer. More precisely one needs a subgraph of the certificate avoiding these exclusions, with at least \(0.8n\) sites and expansion at least a fixed multiple of \(1/t\), intersecting the buffer. All unspecified constants in diameter bounds here depend just on the fixed expansion guarantees. We specify below how to renew these guarantees without any successive rate loss.

The initial buffers from §2 have this property. For B additionally exclude the **whole** A of size \(b_1=b\) when pruning its certificate, affordable there. The certificate for A already avoids B. In either case pay just the missing part of F in that certificate. After pruning off that part and the extra sites, less than half the relevant buffer is lost. A may also be a permanent initial contact if no temporary choices were needed, with the same protection using the permanent certificates.

**Step.** Prune E off \(F,A,B\) by §3 to make a working graph I. Take \(\epsilon\) so that I still has at least \(0.98n\) sites. It has expansion at least \(\beta/(4t)\). Make
\[
                               r=\lceil C_0 t L\rceil
\]
disjoint candidate trees \(U_i\) of size b in I, each of diameter \(O(tL)\), by successive breadth-first prefixes after quarter-rate pruning I afresh off all previous candidates. This is legal since \(trb=O(t^5 L^4)=o(n)\). Here \(C_0\) is a sufficiently large fixed constant. For each j, prune I off \(U_j\) by §3, using a fixed choice, to obtain \(I_j\). It misses \(O(tb)\) vertices of I. At most \(O(t)\) other candidates have at most half their sites in \(I_j\).

For every i draw a path \(P_i\) from the contact of A to \(U_i\). It avoids B and F, using the internal A tree, its large certificate after the required exclusions, and I. The two large graphs intersect. Erase repetitions, stop at first contact with the indicated tree and, if needed, use the internal tree of A up to the last departure. Do **not** yet avoid the other candidates. These paths have length at most \(K t L\) for a fixed K independent of \(C_0\).

For every j similarly draw \(R_j\) from the contact of B to \(U_j\), avoiding A and F. Make these paths disjoint **outside B** from one another. At choice j additionally forbid all earlier \(R\) paths off B. This costs \(O_{C_0}(t^2L^2)\) sites in the certificate of B. Prune I afresh off the same list, losing \(O_{C_0}(t^3L^2)=o(b)\) sites, so there remains a target in \(U_j\). Again the large graphs intersect. Stop upon first contact with \(U_j\). These paths also have length at most \(K t L\), increasing K if needed. The expansion rates used for K are fixed before choosing \(C_0\). The lists are drawn separately. They are choices, not simultaneous reservations.

Choose i,j uniformly and independently among the r candidates. Bound the probabilities of the following failures.

* The indices agree, or either selected tree misses the half test in the pruning off the other tree. This costs \(O(t/r)\).
* \(P_i\) hits \(U_j\), or \(R_j\) hits \(U_i\). This costs at most \(2(KtL+1)/r\) by disjointness of candidates.
* \(P_i\) intersects \(R_j\). Since \(P_i\) avoids B and the \(R_j\) are disjoint off B, this costs at most \((KtL+1)/r\).

The sum is below one with \(C_0\) sufficiently large. Take a pair avoiding all failures. These two paths extend the two held ends with no mutual intersection and only one visit to each selected tree. Both extensions have positive length. Commit just these two paths. Retire the old buffers, reserving only the sites used on the paths, and add all newly used material except the two new contacts to the forbidden set. The previous contacts themselves are included in this update.

For \(U_i\) keep \(I_j\) as its certificate, and conversely. Each avoids the opposite buffer, omits all old exclusions and both old buffers, has at least \(0.9n\) sites and expansion at least \(\beta/(16t)\). Only \(O(tL)\) new forbidden sites can be present there. Thus on excluding those sites and any additional \(O_{C_0}(t^2L^2)\) sites off the buffer, quarter-rate pruning loses \(o(b)\) sites and supplies the required intersection at rate \(\beta/(64t)\) or better. Each pair comes from **fresh pruning of E**. This proves the invariant with constants independent of the number of steps.

**Last join.** To join the current contacts, use both large certificates avoiding F. They intersect. Internal buffer paths and paths in the two expanders, with repetitions erased, give a simple join avoiding F of length \(O(tL)\). The same is true at the initial contacts. Neither a small prescribed cut nor an earlier support is restored in these steps.

## 5. Extending and correcting

First take the baseline choices of §2. Apply §4 until the combined length first reaches \(m-4D\). The initial cost is \(O(t^3 L^4)=o(\lceil t^3L^5\rceil)\). The two simultaneous extensions together increase length by a positive amount less than D. At every step the excluded material costs at most \(m+O(t^3L^4)\) sites, including the unchosen short alternatives, since a path of positive integer length adds at most that many new vertices. This is within \(\epsilon n/t\) at a sufficiently small choice of c in (1). The buffers themselves are \(o(n/t)\).

Take the last join of §4, costing less than D. The total is below m, with shortfall at most \(4D\). The result is one simple path from x to y in E off the requested exclusions, so its shortfall is a multiple of H. Correct by the private choices through \(5D\) on the original short list. No subsequent transfer met any of those alternatives. This proves (1).

In particular dyadic avoidance **in the large block alone** forces H to have an odd factor bigger than one. Use a link and the return off it as in [short routing §7](short_routing.md#7-one-actual-path). All used paths between original central anchors remain inside the original large block. There is no assumption on weights hidden inside external attachments in this last observation.

For the scale of the upper endpoint consider a complete bipartite graph with classes of sizes \(k,n-k\), \(k\le n/3\). Its vertex expansion is at least \(k/n\), since a set in just one class sees the entire other one and a mixed set sees its complement. No simple path has length greater than \(2k\). Thus the dependence on \(n/t\) is necessary up to constants for general graphs with the indicated expansion.

[Transfer checks](check_paired_tips.py) and [receipt](check_paired_tips.txt) compare every ordered choice in sampled transfers with conflicting through paths, forbidden opposite contacts and failed certificate tests. Each chain ends in a simple circuit replayed with every subset of the original five changes. The checks assume the individual paths as input and do not prove the expander supply.
