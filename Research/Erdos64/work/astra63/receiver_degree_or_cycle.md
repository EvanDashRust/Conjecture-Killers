# A single dominant receiver requires linear degree or a large private slot cycle

31 December 2026 UTC. Use [the forced occupied receiver](forced_occupied_receiver.md) in the sparse linkage bin system. The estimate localizes deletion damage to its actual places on a long entrance path. It compares logical degree into a given component, not the number of physical edges inside all its branches.

## 1. Statement

Take a linear list of different W, with distinct assigned sites x on one flank and **one common actual receiver y** in H. Write \(b=b_W\to\infty\) uniformly. Require \(p(x,y)\ge\alpha b\) for fixed \(\alpha>0\), where \(p(u,v)\) is the maximum price of a proper passage through W. The [distant receiver theorem](distant_price_receiver.md) supplies this even with a full price count at that scale.

Set
\[
           a=\max_{v\ne x,y}p(x,v),\qquad
           r=|N_R(y)\cap W|.
\]
At a possible last slot \(f=vy\) of a proper x,y passage, let \(p_f,d_f\) be its actual maximum and minimum, and \(g_f\) its open interior circumference (zero if acyclic). Let \(l_v\) be the maximum price from x to v using the open part and the x incidences only, without any other contact. Thus \(\max_{f=vy}(l_v+p_f)=p(x,y)\).

Outside \(o(M)\) records, uniformly for every such last slot,
\[
                       l_v+p_f \le C(1+a+r+g_f)+o(b) .             \tag{1}
\]
The first constant is absolute. In particular either \(a+r\gtrsim_\alpha b\), or there is a cycle of length \(\gtrsim_\alpha b\) **strictly inside** an actual slot incident to y.

More specifically on any linear sublist with \(a+r=o(b)\), after negligible losses
\[
                 \max_{f=vy} d_f=o(b),\qquad
                 \max_{f=vy} l_v=o(b).                            \tag{2}
\]
Thus every arm of price above a fixed fraction of b must spend all but \(o(b)\) in its last slot. That slot must contain a private cycle of order \(\Omega(b)\).

In the macroscopic case \(b\ge\delta M\) all these y slots have maximum \(o(M)\) outside \(o(M)\) records. Consequently \(a+r\gtrsim_{\alpha,\delta} M\) there. If \(a=o(M)\) on a linear such list, the logical degree of y is \(\Omega(M^2)\). The assertion of [the second price test](second_price_service.md#3-any-large-price-sits-on-one-last-slot) also gives \(a\gtrsim_\delta\sqrt M\) in this last case. These conclusions do not exclude a quadratic degree.

## 2. The actual exterior cycle test

Let \(E(A)=\max\{u-2l:[l,u]_{\mathbb Z}\subseteq A\}\). For every fixed \(\eta>0\), only \(o(M)\) records can have \(E(A_{xy})\ge\eta b\). In fact, on a linear contrary list retain one ordering side of y if it lies on the source flank, so that every between-start segment misses y. Use the other flank unchanged if y is there. The held source flank costs \(O(M)\) at actual minima, so two consecutive starts on this list have bounded intervening cost. The two intervals joined by their two arms to y and that segment give a genuine cycle interval. If the gap costs c, its excess is at least \(\eta(b_1+b_2)-c>0\). The interval therefore meets a dyadic. The two distinct components are private off their ends, and each individual price comes from a proper passage. This contradiction gives
\[
                           E(A_{xy})\le o(b)                     \tag{3}
\]
as a one-sided bound outside \(o(M)\) records by a slow diagonal choice.

## 3. Short reaches to the bases and a circumference bound

On W and x restore all internal slots and slots to x, omitting the other contacts and their slots. Call this physical graph F. Use the same auxiliary logical graph with q as in [second price service §3](second_price_service.md#3-any-large-price-sits-on-one-last-slot), now with the contacts other than x,y as the low contacts. It is 2-connected. Every x,q path except the temporary edge opens to a real passage of price at most a under every slot choice. Thus every logical site of W has an approach from x in F of price at most a. The maximum of every slot in F is at most a.

Every physical cycle in F has length at most \(2a\). Indeed a cycle within a slot has this bound by the two disjoint approaches from its block contacts and the longer arc. Any remaining cycle uses whole slots. In the auxiliary graph join x and q by disjoint approaches to distinct sites of the logical cycle, stopping at the first hits. The temporary edge xq cannot be used by the disjoint approaches, and q is not on the cycle. Go round the more expensive arc with its actual choices, restoring the contact at the last incidence. This is a proper passage of price at least half the cycle's cost.

## 4. Counting physical damage

For fixed \(f=vy\), take a maximizing x,v passage R in F. A logical site of W with an omitted incidence to a low contact will be called affected. Delete every component of \(F-V(R)\) containing an affected site, keeping R and the remaining components with all incidences to R. Any internal R vertex losing degree through this deletion admits an approach off R to an affected site and then by its missing slot to a low contact. The same holds with just the slot for an affected site of R itself. Thus every such loss occurs within the first a steps of R: follow the R prefix up to the loss and then this approach, obtaining a proper x-to-low passage. A physical approach through slots cannot acquire an intermediate exterior visit, since these contacts were all absent from F. There are no edges from kept off-R components to deleted ones.

The omitted y slots can damage at most r sites, anywhere in this kept graph. The two prescribed terminals cost at most two more. Thus by [linear omission](linear_omission.md#1-statement) its x,v menu admits an interval of excess at least
\[
                             c l_v-C'(1+a+r).
\]
Here we used the physical circumference bound \(2a\) of §3 and the retention of R. Independently the true slot f admits an interval of excess at least \(c p_f-C'(1+g_f)\) by the full-arm form there, decreasing c and increasing \(C'\) if necessary. The first interval joined to the second gives actual proper x,y passages. Adding their excesses and using (3) proves (1).

In particular, when \(b\ge\delta M\), use [the individual component bound](arm_access_consequences.md#1-uniformly-small-nonbare-bills) on these different assigned W. All their slot maxima are \(o(M)\) uniformly outside negligible losses. The same holds for \(g_f\) since every slot cycle is bounded by twice its maximum. This gives the macroscopic conclusion and the incidence count by disjointness.

## 5. What remains at small degree

Suppose \(a+r=o(b)\). For every y slot keep a fixed x,v approach of price at most a from §3 and apply [the connected signed estimate](general_signed_distance.md) inside the slot, where only its two contacts can be deficient. If \(d_f\ge\eta b\) for some fixed \(\eta>0\), the bound \(p_f\le b\) gives an interval of slot excess \(\Omega_\eta(b)\), choosing the error fraction sufficiently small. After the short approach this contradicts (3). This proves the first estimate in (2). Join the x,v interval of §4 to the **minimum** \(d_f\). This time the resulting excess is at least \(c l_v-C'(1+a+r)-d_f\). By (3) this proves the other estimate in (2), uniformly over all the bases. There is no simultaneous use of two choices at the same base.
