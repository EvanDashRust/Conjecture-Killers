# Activated short approaches at a turn must leave the entire return core

2 January 2027 UTC. This argument treats a component with arbitrarily many contacts and **no upper bound** on its true prices. At a low-cost adjustable approach to y, if the adjustment itself is usable on any ordinary P return, an actual further site deletion creates a large distance to **all** of P. These different obstructions admit a common metric charge even though they all delete the same y.

## 1. Result

Use the [single-turn setting](radial_angular_square.md#1-statement), with the [four-price test (2)](radial_angular_square.md#2-a-gap-for-four-prices-over-nearly-the-full-turn-scale) there on I at scale \(B=D^{1-o(1)}\), where P is a D-edge geodesic in \(X-y\), \(D\ge n^{a_0}\) at fixed \(a_0>0\). Use the [shared repair estimate](expander_shared_metric.md#3-simultaneous-payments-for-disjoint-balls-without-a-common-surviving-component) with its exponent q. Use subpower s,r for the short-rank and protected interval tests. The existing angular connectors give \(d_X(p,y)\le R\) for every P site p, after increasing \(R=D^{o(1)}\) to include these, the reserve and all fixed local bounds.

Consider starts x on I beyond the B-collars of all four-price exceptions and both ends of I. This excludes \(o(D)\) sites. Let C be the **return core** in \(X-y\): all sites of P and all vertices on simple paths between two different P sites. It is connected.

An approach at x is a simple path from x to y, internally off P and of cost at most A. It uses a bounded true two-contact network with a unit change. Its connected nonempty open part U is off P and y, meets the rest of X only at its two contacts, and the complete proper traversal on the approach can be replaced by either of the two choices. Their costs on the whole approach and its original cost are at most A. Fix the supporting order bound on U. Assume
\[
                       A\ge R,\qquad A^2=o(B).
\]
Count distinct starts \(x\) admitting **some** such approach for which \(U\cap C\ne\varnothing\). Their number f satisfies
\[
                 \boxed{\displaystyle
                    f\ll n A^{q+1}B^{-q} .}       \tag{1}
\]
No restriction is placed on other approaches, links or contact multiplicities at counted sites.

For example at \(A=D^{o(1)}\), a positive fraction would cost \(n\ge D^{1+q-o(1)}\). At \(n\le D^{1+q-\epsilon}\) one can even take \(A=D^\gamma\) for any fixed \(0<\gamma<\min(1/2,\epsilon/(q+1))\) and obtain \(f=o(D)\). The conclusion for all other approaches is a true full two-contact location in §4.

## 2. A single additional separation at each counted start

Take a maximal list of counted starts at P distances greater than \(4A\) from one another. There are at least \(f/(8A+3)\) of them. Choose one witness per start, with U and the two contact sites denoted \(U_i,a_i,c_i\) in start-to-y order. All these closed supports, including the bounded U sites, are pairwise disjoint off y. Indeed after removing y every support lies within \(A+O(1)\) of its own start in the deletion by connectedness of its bounded open part and the actual approaches. We take R large enough compared with the fixed size.

Since \(U_i\) meets C, both contacts are different from y. In fact a simple P-to-P path through an open site must traverse the network between its two different contacts, and cannot meet y. Thus in
\[
                              H_i=X-(U_i\cup\{y\})
\]
there are disjoint paths from \(a_i,c_i\) to distinct sites on P. Take the old prefix \(F_i\) from \(x_i\) to \(a_i\), of cost at most A, possibly trivial. Set \(L=\lfloor B/(100(A+1))\rfloor\). We claim that for some \(b_i\in V(F_i)\),
\[
             L < d_{H_i-b_i}(\{a_i,c_i\}-\{b_i\}, P-\{b_i\})
                  <\infty .                                     \tag{2}
\]
It is important to allow either surviving contact as the source. Existence of the two disjoint paths ensures finiteness, even though a prescribed one might become disconnected.

Suppose otherwise. For each b of the prefix take one such connection through L avoiding b. In their union with \(F_i\), no one-site cut, even a cut including endpoints, meets all paths from \(\{a_i,c_i\}\) to P. Indeed it would have to meet \(F_i\), and the connection chosen for that very hit misses it. By vertex Menger take two disjoint such paths in the union, stopping each at its first P site. They start at the two different contacts and end at different P sites. Their summed length is at most \(A+(A+1)L\). Each P site so used lies within displacement \(2A+L\) of \(x_i\) on P, by the original path to its starting contact, the short connections and geodesicity in \(X-y\).

Connect the two paths through the actual network. They miss its open part throughout, so each of its two price choices gives a genuine simple P ear. Its endpoints lie in one clean window of length B, and all corresponding replacements of that window cost at most \(B+2A+(A+1)L\le2B\). A unit price change contradicts the four-price test. This proves (2).

## 3. All distances paid by a common deletion

Choose a realizing contact \(v_i\) and a shortest path \(G_i\) to P for (2). Put \(Y_i=U_i\cup\{y,b_i\}\), so \(G_i\) is geodesic in \(X-Y_i\). Use the closed ball of radius \(E=\lfloor L/5\rfloor\) about \(v_i\) in this deletion. Each element of the other private sets \(Y_j-\{y\}\), and each other center \(v_j\), reaches \(x_j\) off \(Y_i\) at cost at most \(2A\), by the genuine support disjointness. Thus the i ball misses every \(Y_j\). Two balls cannot meet: their two paths to a meeting point and the second center's route to its start would reach P in \(X-Y_i\) at cost at most \(2E+2A<L\). This is also valid when one of the \(b_i\) lies on P.

The set \(Y_i\) together with both ends of \(G_i\) has X diameter \(O(A)\), since all approach sites lie within that distance of y and every P site is within R of y in X. Apply [the compact-label gap observation](radial_private_bypass.md#4-all-the-long-costs-are-in-compact-original-neighborhoods) to this set. The open part of \(G_i\) misses it and the path is shortest under that rule. Thus every site on that path has X distance \(O(A+r)=O(A)\) from \(v_i\), after increasing R to cover r.

The first E steps of \(G_i\) survive simultaneously in \(X-\bigcup_jY_j\), and have distance E there. Their original X distances are \(O(A)=o(E)\) by the scale condition. The open E-balls in the common deletion are pairwise disjoint. For l chosen tests the union of the deleted sets has order \(O(l)\), since the open networks are bounded at the fixed input. Thus [the common metric cost (3)](expander_shared_metric.md#3-simultaneous-payments-for-disjoint-balls-without-a-common-surviving-component) gives
\[
                           lE\ll1+n^{1-\beta}l^\beta .
\]
Solving with \(q=1/(1-\beta)\) gives \(l\ll n(A/B)^q\). Since \(f\le(8A+3)l\), this proves (1).

## 4. Where the other activations are located

Consider an approach at an uncounted start. Its open network U lies in one component V outside C in \(X-y\). Each such component has exactly one joint q with C by the [return-core lemma](radial_near_arms.md#2-marking-one-switch-interiors-and-taking-the-cut), since \(X-y\) is connected. The approach passes q before entering V, and afterwards must stay in V until y. Otherwise it would repeat q. Thus the entire activated part is in a real two-contact piece with contacts q,y and open vertices V, including the possibility that q is on P.

For starts separated by more than \(4A\), these q sites are distinct and the corresponding components are disjoint, by the same prefix separation. Drop at most one component containing an original loss and the bounded number with \(|V|+2\ge N\). Every remaining component has all open stars full and strict order. There is a true exterior bypass given by the initial prefix in reverse, followed by P to one of its original ends and then to y. The prefix is internally off P and cannot visit V before q.

For the full menu of such a piece there is no interval of width \(10R+10\) through cost \(D/100\). Indeed the fixed approach from x to q of cost \(a\le A\) gives the [angular placement](radial_apex_arms.md#5-no-early-long-interval-on-any-of-the-same-pieces). At proposed starting price p choose a short closing connection from P to y near
\[
                              x-\Pi+a+p+4R
\]
with error at most R and cost at most R, where \(\Pi\) is a power in \([D/16,D/8)\). Its starting coordinate is well inside P and at least \(D/25\) from x. It misses the prefix off P by geodesicity in the deletion. It also misses q for the same reason, and therefore misses V before its endpoint y since q is the only other entrance. As in the cited calculation the shortfall is in \([2R,5R]\), giving one genuine dyadic cycle.

The membership statement holds without a lower bound on the price of the hanging part. The activated passage to y may have spent nearly all its length on the way to q.

## 5. Consequences at a polynomial turn

First suppose \(n\le D^{1+q-\epsilon}\) at a fixed \(\epsilon>0\). Call W large here if it sees a P contact and its order exceeds the fixed saturation cutoff of [the fresh component argument](radial_apex_fresh.md#4-eventual-alternatives-inside-w). At all but \(o(D)\) sites of I, each adjacent large W gives a short connection to y from a P station within R of the original site, with a bounded private unit network on the connection. Use the same wave as in [the four-price test](radial_angular_square.md#2-a-gap-for-four-prices-over-nearly-the-full-turn-scale) at the original site. At large order it gives a private unit network off P and y with a proper witness to two distinct labels, both within the wave. Its witness cannot be between two P sites, by (2) of that test. Thus one label is y. The other is within R of the original station since the whole open test is reached through W in the deletion. All costs here fit R including the fixed network, increasing R by fixed factors as needed.

For precision, the extra y label is allowed throughout this wave. All used P contacts lie in the clean B-window by the path invariant. The tripod calculation bounds their number by \(2+2v/l_0\) at v ordinary sites, for the fixed \(l_0\) there. Mark the labels including y, missing stars, and the one possible original low site. At small saturation the entire W would have bounded order. Otherwise the same edge growth gives the private network. This argument uses no price bound on W outside the test wave.

Take \(A=D^\gamma\) as in §1. Because (1) has a fixed power saving over D, even the R-collars of the f sites cost \(o(D)\), as do the extra R-collars at the original interval boundaries. The witnesses above therefore have their adjustable open parts in actual hanging components of §4. In particular if \(\Omega(D)\) starts see large W, selecting positions at mutual separations above \(10R\) gives \(D^{1-o(1)}\) different true full decorations, including when the original W is the same at every start. The disjointness argument here uses the actual wave cost R in the separation, keeping the larger A only for the exclusion in §1. We still have no lower bound on their true maxima relative to D.

## 6. A constraint on the core itself

Use in addition [activation across a true label cut](shared_anchor_cut.md#5-connected-choices-on-the-label-set) with its mesh and order dependencies at a fixed single unit, enlarging the fixed size bound in §1. Take \(A=D^\gamma\) as in §5 and fix \(0<\lambda<\gamma\). Remove from C every P site and every joint of a component of \((X-y)-C\). Consider a remaining component K with some exterior P label x among the clean starts of §1 outside the f counted sites. Let \(M_K\) be the largest price between different exterior labels with nonempty open part inside K and \(\nu_K\) the largest matching size between K and its exterior. Then uniformly
\[
                 M_K\ge D^\lambda\quad\Longrightarrow\quad
                        \nu_K\gtrsim_\lambda\min(M_K,A).        \tag{3}
\]

Indeed the exterior labels are among P, y and the removed joints. They are all connected outside K by P, its original y edge and the paths from each joint through its hanging part to y. The latter paths can be taken of price at most s by the incidence test. Each hanging part has both contacts since X is 2-connected and its only other contact is its joint. No internal site of K has an edge directly into an omitted hanging part.

Suppose instead along a sequence that \(\nu_K=o(\min(M_K,A))\). At target \(v=\min(M_K,A)/4\) the connected choices in the cited theorem give a proper activated path inside K from x to a different exterior label, at price at most v including both unit options. Its open adjustable network lies in K with genuine X stars. The cut is between x and all other labels. The target is polynomial and the matching guard is satisfied. If the other label lies on P this is already forbidden by the four-price condition at x, using geodesicity off y. If the label is a removed joint off P, append the s-short path through its hanging part to y. This misses K, P and the active choices. If the label is y itself nothing needs to be appended. In both latter cases there is an approach through A whose open adjustable network is in C, contrary to x being uncounted. This proves (3). The estimate concerns actual exterior matching, not the total number of missing incidences.

[The synthetic geometry checks](radial_active_return_check.py) and [receipt](radial_active_return_check.txt) cover repairs from either source, two disjoint surviving contacts and the common-deletion balls at one shared y.
