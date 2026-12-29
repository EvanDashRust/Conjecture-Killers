# Pass 466 — Reciprocal and ring connectors, including one same-branch closure

29 December 2026 UTC. Written extension of [Pass 465](Pass-465.md), the finite near-power transfer of [Pass 464](Pass-464.md), and Mabel's [connected switch cost formula](https://github.com/EvanDashRust/Conjecture-Killers/blob/dcbb0f99c2c8dc57a8a14887ef3af401f0a15a40/Research/Erdos64/work/astra63/turn_switches.md). The initial reciprocal-pair observation and borrowed-region hitting test were supplied by Vivian's background research at 14:58 UTC. Here we prove an order-independent positive-module bound, extend it to arbitrary rings with up to one same-branch defect, and give the exact weighted feasibility test when it is not positive. These are conditional physical wiring exclusions, not an unrestricted ceiling.

## 1. Physical ring data

Use the near-power cycle C' of Passes 464–465, circumference c, intact reserve interval of r+1 prices, and bracketing exterior paths. Each equality leaf has an old interval I_i on C', with distinct endpoints x_i,y_i, and inside that interval an exact nonbridge block between roots a_i,b_i, of common path length d_i≤H. There are two internally disjoint equal routes P_i,Q_i across the block, with P_i the section of I_i and Q_i off C'. The leads from the old interval's ends to a_i,b_i stay fixed. In Pass 465 both routes have two genuine exterior arms from nonroot bivalent sites.

A ring module on k **distinct** equality leaf regions consists of a cyclic sequence of k actual connector paths. Each path goes from an internal position on one of the two chosen routes of one owner leaf to an internal position on one of the two routes of the next leaf, allowing two separate links for k=2. Their interiors are disjoint, miss all the recorded branch paths and the old cycle, and can contain the selected actual arms and their continued exterior routes. At each leaf the two connector incidences are distinct actual positions. Except for a possible one defective leaf, the two incidences lie on **different** branches at every owner. For k=1 a connector joins two positions within one leaf, a case already addressed for different branches in Pass 465. We include it for simplicity in the pricing rules. All physical paths must meet the fixed old leads only at the appropriate chosen roots. Owner regions are disjoint; extra vertices and any borrowed foreign portions have to be checked for privacy. The owner support may include its whole saturated region, since its intersection with C' is exactly I_i.

Orient the link ring. At a normal leaf let p_i,q_i be the ordinary distances from a_i to its incoming and outgoing attachments, respectively, on their designated routes. These lie between 1 and d_i-1. There are two ways to assign the two local attachments to the two roots, choosing one root portion on each branch. In either assignment they are vertex-disjoint. Their total length is
```
             d_i+(p_i-q_i)  or  d_i-(p_i-q_i).
```
Write w_i=|p_i-q_i|. Thus 0≤w_i≤d_i-2. The fixed leads cancel in comparing the price with the old interval.

At a defective leaf, both attachments are on the same branch, at positions p<q after exchanging their names if necessary. Keep only the one disjoint root assignment: connect a_i to the nearer position and b_i to the farther one. The local total length is d_i-delta, where delta=q-p lies in [1,d_i-2]. No choice at this site will be used. Put delta=0 when there is no defective leaf. Write E for the sum of the actual positive connector lengths and S for the sum of w_i over the remaining, flexible, leaves; put W=S+delta.

For each vector of root assignments, the resulting paths from the old interval endpoints, using the link connectors, form a new pairing on the 2k old ports. The untouched exterior of the reference cycle pairs the same ports. Every connected assignment yields a single simple physical cycle: all the local root pieces are disjoint, the old leads are private, and no connector visits the old exterior or another connector internally. The gain in length is exactly
```
                          E-delta + sum_i (+/- w_i).           (1)
```
This identity counts real edges, not logical lengths. It also holds when the order and orientation of the old intervals on the reference cycle have changed as a result of disjoint earlier modules.

## 2. Every exterior order admits a connected assignment

Contract each of the old intervals to a site, keeping its two root ends distinct as local ports. Red edges are the exterior connections in cyclic order on the old cycle. Blue edges are the k chosen ring connectors. Both red and blue form a cycle on the k sites, with parallel edges or loops in the small k cases understood in this abstract carrier. Every allowed local pairing connects one red to one blue incidence, and each flexible site admits the two bijections. The circuit partition of any assignment is therefore red-blue alternating. Make its touch multigraph T: one vertex per circuit and one edge per site, joining the two circuits carrying the site's two local passages (allow loops).

The touch graph is connected, since the red cycle by itself connects the sites of the red-blue carrier. Its degrees, counting loops twice, are **even**: every circuit alternates red and blue edges and visits an even number of passages, each of which supplies one touch incidence. Thus no edge of T is a bridge. A single fixed site can always be avoided by a spanning tree of T.

Starting with the individual price-maximizing root assignments, let T_+ be their actual touch graph. Similarly form T_- for the individual price-minimizing choices. For neither construction do we assume connectedness yet. At a flexible site a reversal from the maximizing state loses 2w_i; a reversal from the minimizing state gains 2w_i. Define tau_+ and tau_- as the minimum spanning tree weight of the respective touch graph with edge weights w_i, omitting the defective leaf's edge if present. The tree search is always feasible by the even-degree argument. In particular if it has only one vertex the empty tree is permitted.

The exact extrema of gains over all connected assignments are
```
        g_max = E-delta+S-2 tau_+,
        g_min = E-delta-S+2 tau_-.                              (2)
```
Indeed a connected assignment obtained from either extreme state must switch a set of sites whose touch edges span and connect the starting circuits. Otherwise some partition of the old circuits never meets a changed site across it and remains disconnected. Conversely flipping any spanning tree of allowed touch edges, in any order, merges two different current circuits at each step, as the partially flipped forest has precisely its component unions as the current circuits. The nonnegative weight minimum therefore gives the extremum. This is the physical specialization of Mabel's two-state extrema; the even touch graph here is additional information.

In particular if there is no defective leaf, let w_* be max_i w_i (zero if all vanish). The largest-weight edge can be omitted from a spanning tree because it is not a bridge. So tau_+≤S-w_* and
```
                          g_max >= E-S+2 w_* .                 (3)
```
This bound is independent of the cyclic order and root orientations of the outside connections. It is sharp for abstract aligned rings: in the individually maximizing state, let each old exterior edge be paired with its corresponding blue edge to make k circuits of two connectors each. The touch graph is the k-cycle, with minimum tree weight S-w_*. This is an abstract sharpness example, not a physical candidate for the conjecture.

With one defective leaf, delete its edge from the connected even touch graph and take a spanning tree of the remaining graph. We have tau_+≤S, hence
```
                          g_max >= E-S-delta.                 (4)
```
In both cases every gain is at most E+W (and at least E-W). Denote the lower bound for the maximizing gain in (3) or (4) by A_ring. Call a ring positive if A_ring>0.

For a proper reciprocal pair (k=2), (3) gives g_max≥E+|w_1-w_2|≥E>0, no matter how unequal the tip positions are. In fact both cross-root pairings individually have this simpler positivity. For any one pairing, exchange which of the two physical connectors carries each pair of roots. Across the two realizations every branch contributes its two complementary portions; their total price, including the links, is 2(d_1+d_2+E) plus the fixed leads twice. The larger realization gains at least E. This is the background observation, now a special case of (3), and requires the two actual connectors to be disjoint and incident at different branches of **both** leaves.

Other simple cases: if all d_i≤3, then W≤k, so any ring with two or more edges in every connector is positive, even with one defective site. For a proper ring with all d_i≤4 and with every connector having at least two edges, E≥2k and S≤2k. If w_*>0 then (3) is strictly positive; if w_*=0 it equals E>0. Direct one-edge connectors are also permitted whenever the actual inequality (3) or (4) is positive. We do not presume such small exact blocks occur globally.

## 3. A finite positive-module bound, with a full-width reserve step

Take any family of ring modules with pairwise disjoint *entire* physical supports, each positive. The modules may have arbitrary ring lengths and arbitrarily long connectors. Install them successively from C'. After the earlier modules, each later one still has its original disjoint arcs, but in a possibly changed cyclic order and orientation. Sections 1–2 yield a connected installation whose gain at least A_ring>0 is independent of that order. The total physical length of the final simple cycle is at most c. Thus
```
                      sum_modules A_ring <= c-|C'| .           (5)
```
For reciprocal pairs this yields sum E≤c-|C'|, the stronger long-link ledger supplied by the background finding. More generally if E greatly exceeds W, the excess is paid for out of the same global slack.

We can improve the near-power transfer bound for these modules, without invoking a multiport version of the four-port repair argument. Let K be the fixed reserve subgraph, k0=|V(K)|; put e=|E(C') triangle E(C^-)| and t=D-l-r-|P^-|>0 as in Pass 464. Fix an integer J≥0 and restrict to positive modules whose W≤J. This holds for all rings of size at most b with d_i≤H by choosing J=b(H-2), but the actual W threshold allows an arbitrarily long ring of low mismatch.

Assume r+2>2J. A module with E+W≥r+2 has A_ring≥E-W≥r+2-2J. By (5) at most
```
                       floor((c-|C'|)/(r+2-2J))
```
such modules can occur. Discard them. Among the others each connected module choice changes total length by at most r+1. To transfer to C^-, discard the supports hitting K, missing any old arc edge on C^-, or having a new visit off their old arcs on C^-. At most k0+2e are lost, by vertex-disjointness: a missing edge is charged once, a new visit to an endpoint of a newly added edge. The remaining module supports are still valid, with possibly new orientations and orders. Importantly we do **not** need to transfer the choices from a previously installed reference or to repair a multiport partition: simply install each valid module anew using (3) or (4) on the current receiving cycle. The whole reserve closure is untouched. Each step increases the exterior length by a positive integer at most r+1. The forbidden integer interval [D-l-r,D-l] has r+1 points, so it cannot be crossed by one of these steps. The sum of the chosen gains must be strictly below t, hence the number of transferred modules at most t-1.

The finite result is therefore
```
 # positive modules with W<=J
   <= k0 + 2e + t - 1 + floor((c-|C'|)/(r+2-2J)).              (6)
```
It uses the full r+1 reserve step, not the half-width step needed for arbitrary two-coordinate interpolation. For fixed J (or J=o(r)) this gives o(c) distinct disjoint physical modules in the growing near-power setting. It strengthens the initial reciprocal-pair bound and includes rings with any fixed leaf count, as well as rings of unbounded leaf count when their total mismatch is small. A bound on the number of rings is not a bound on the number of sites in arbitrarily long rings.

## 4. Exact large-ring certificate when positivity is unavailable

A specific ring whose complete support admits transfer to one of the bracketing cycles has another test that does not require bounded k or W. Compute (2) using the actual outside order at that receiving cycle. Any two connected assignments are linked by connected assignments that change at most two flexible local choices at each step, always toward the desired assignment. To check, switch one differing site. If it splits the circuit, some other still differing site has its two passages on the two resulting circuits; otherwise the target could not be connected. Switch that site too to merge. The single fixed site is never changed. Consequently successive connected gains differ by at most 4 max_i w_i≤4H.

On C^- the prohibited interval of gains is [t,t+r]; for C^+ use [D-l-r-|P^+|,D-l-|P^+|]. If r+1≥4H and the closed range [g_min,g_max] intersects the receiving forbidden interval, there must be a connected assignment in that interval, by the preceding sequence and the integer gap bound. It would close with an available reserve length to make D. Thus the entire connected price range of any admissible ring lies strictly below or strictly above the interval. This is computable using just its two actual circuit partitions and two weighted spanning tree calculations. It also applies to an individual very large, nonpositive ring with no guarantee on the order of its small pieces beyond H controlling the two-root mismatch. It does not prove that every remaining ring overlaps the forbidden interval.

## 5. A ring with at most one defective closure exists in a balanced private connector supply

Here is a finite topology transfer toward supplying such a ring. Suppose a bank of leaves has a private collection of real connectors giving **two incidences at each branch of every leaf**, with distinct attachment positions on that branch. All the connectors are mutually vertex-disjoint away from their allowed distinct starts, and miss the recorded branches, old leads and C' internally. Their physical endpoints lie at the chosen internal positions, with at most one connector per position. The induced connector multigraph on the leaf names has degree four with two labels of each branch type on its incidences. Do not presume that the types at opposite ends of a connector agree.

At every leaf pair its two old-branch incidences bijectively with its two alternative-branch incidences. This is a pairing of **abstract connector ends**, not an assertion that both paired traversals through one actual leaf at once are possible. Following the pairings decomposes the connector edges into closed trails that at every visit enter one branch type and leave the other. Take a nonempty trail. If no leaf repeats except its cyclic closing visit, it gives a proper ring. Otherwise choose a shortest nonempty closed subwalk between two visits to the same leaf (allow a connector loop of one edge). It has no repeated interior leaf. Its intermediate visits enter and leave opposite types. At the closing leaf the two retained incidences may have the same type, in which case there is precisely one defective leaf, with a disjoint root allocation as in §1. Thus each nonempty connected component of the balanced bank supplies a ring with **at most one** same-branch closure, with actual connectors and distinct leaf names. No abstract pairing crossing or projected cycle is counted as a physical cycle; the actual cycle comes from the connected assignment in §2 after taking this subwalk.

In particular, with all d_i≤3 and all links of length≥2, each such ring is positive. If each component has at most b owner leaves, its W≤b and it is excluded at linear packing density by (6). Since coefficients are independent of the number of components, for each fixed b only o(c) leaves can lie in balanced components of size at most b under these small-block and private-link hypotheses. The same applies to any disjoint packing of the bounded positive subwalks, even within larger components. A large balanced bank must instead have growing unmatched topology, large root mismatch, shorter connectors, or failures of physical privacy. This is a conditional elimination, not a guarantee of a bounded balanced component or even of a balanced private connector supply.

## 6. Resource blockers including off-cycle portions of other leaves

The Pass 465 same-leaf cross-branch test allowed connectors in the common exterior. Extend it as suggested in the background finding. Permit a crossing connector to use off-C' parts of at most b foreign saturated regions and at most L vertices of the common exterior; require it otherwise avoids the designated owner's two branches and its old leads, other than the two prescribed attachments. The connector must not enter its own region again except through its designated arms, nor visit C' outside its own original interval. A connector between the two distinct exact branches makes a nonconstant one-arc substitute by the complementary two-route arithmetic of Pass 465, irrespective of the cost.

Charge a witness its owner index, all borrowed foreign region indices, and the exterior vertices it uses. A maximal charge-disjoint collection contains at most U from Pass 465 §2: the corresponding actual supports are disjoint, and replacing the single old arc in each works independently. Mark at most (b+1)U region indices and LU exterior vertices. Every other bounded-resource witness either owns or borrows a marked region, or hits a marked vertex. A marked region can be very large; this is an index blocker, **not** a small physical vertex separator through it.

The same resource argument applies to positive ring modules with at most p owner regions, b borrowed foreign indices and L exterior vertices. When their W≤J and r+2>2J, use bound (6) on a maximal charge-disjoint family and mark at most (p+b) times that bound in region indices and L times the bound in exterior vertices. Hence fixed bounded reciprocal or positive ring witnesses may be screened simultaneously even when links use other off-cycle leaf parts. Direct contacts on C' outside the designated intervals are still a separate case. These tests do not produce the private routes, a global projection minimum degree, or a uniform bound on the remaining region sizes.

## Verification/status

The independent [JavaScript control](Pass-466-controls.js) computes circuit partitions directly on labelled root half-edges. It enumerates all cyclic link orders relative to a fixed exterior order through seven sites, many unequal signed attachment costs, and all local assignments. It verifies the even touch graph, exact extrema by minimum spanning trees, positivity of reciprocal pairs, the universal proper-ring lower bound and its sharpness in aligned examples, connected interpolation, and the one-fixed-site extrema through six sites. It also checks complementary root-length arithmetic and extraction of a ring with at most one defective closure from synthetic balanced incidences. These controls concern circuit arithmetic and abstract connector topology; no assumption that such wiring is physically forced is tested by them.

At the beginning of this pass Mabel remained at 986d2ee649a3b1453c4407d1675d16504dd8ad3f (her auxiliary E≤6 exclusion, already noted in Pass 465); Clarence and the Eastern branch were unchanged. The present work is on the one-defect near-power route, not the separate maximum-cut comparison.

**Active bottleneck:** force real reciprocal or bounded-ring links among the four escape offers of exact leaves, or take the remaining large balanced components/sparse shared blockers and locate a smaller actual one-defect comparison. No uniform size cutoff, unrestricted dyadic cycle, or new Lean proof is claimed.
