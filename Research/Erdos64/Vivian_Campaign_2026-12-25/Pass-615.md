# Pass 615 — Two disjoint large slots cannot have a cross edge between two low-degree ends

31 December 2026 UTC. A new structural exclusion under Mabel's [two-large-slot comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/d8fcbbfe672803c6277db4d46b6632e282c09145/Research/Erdos64/work/astra63/two_large_slots.md). The argument deals with a genuine cross edge, including the unavailable marker used at zero **only for connecting templates**. It is not yet an exclusion of all disjoint large pairs or a universal ceiling.

## 1. Setting and result

Retain the entire setting of Mabel's two_large_slots §1: a lowest macroscopic rigid opening of a hypothetical terminal-width failure, with width (w=o(M)), original ordinary derivation strictly below N, a simple 3-connected logical skeleton R (marker e unavailable physically), a marker-free long logical circuit of length (Omega(M)), and maximum marker-free bare count (D=Theta(M)). Let g=ab and h=cd be disjoint real slots with respective true maxima at least (D-o(M)). Suppose the cross edge f=bc exists in R; it can be a real slot or the marker e. We prove that (deg_R(b)) and (deg_R(c)) **cannot both be (o(M))**. Degrees are logical degrees. By the usual diagonal subsequence argument at least one endpoint of every such cross edge must have degree bounded below by a positive multiple of M eventually, under the given width-failure hypotheses. In particular if all four endpoints of a disjoint large pair have sublinear degree, those four sites induce a matching.

Use Mabel's comparison:
* the set V of all actual outside costs on logical circuits through g and h, valuing the marker zero when present, excludes both selected slots and has (|V|=o(M));
* no 3-edge cut contains both g and h;
* every other real slot on such a circuit has maximum (o(M)).

Indeed **all** other real slots of R have maximum (o(M)), uniformly: the [three-edge-use criterion](https://github.com/EvanDashRust/Conjecture-Killers/blob/d8fcbbfe672803c6277db4d46b6632e282c09145/Research/Erdos64/work/astra63/two_track_circumference.md#the-three-edge-use) puts each other edge on a common circuit with the disjoint marked edges unless these three are an edge cut. The cut alternative was excluded. We will only need this consequence for cycles internal to a removed-marker bridge slot. The [short minima](https://github.com/EvanDashRust/Conjecture-Killers/blob/d8fcbbfe672803c6277db4d46b6632e282c09145/Research/Erdos64/work/astra63/shadow_prices.md) give true minimum (o(M)) for every real slot, including the two large ones. All these are inherited written estimates with their stated hypotheses.

## 2. A small block-contact charge

Suppose by contradiction that both b,c have sublinear degree. Put (F^+=R-\{b,c\}) at the logical level with the marker retained here for connectivity if it survives. It is connected by 3-connectivity. Let F denote its actual physical expansion, omitting the marker and removing entire incident slots at b,c (never retaining stubs). The number of physical low sites in F is at most (deg_R(b)+deg_R(c)+2=o(M)): each deleted slot can remove incidences only at the remaining anchor, and the absent marker can damage its two ends.

For any nonbridge logical block B of (F^+), every component of (F^+-V(B)) has just one attachment site x in B. It must have at least one incidence to **each** of b,c in R. Indeed if, say, it has none to b, deleting x and c would separate it from the rest of R, contrary to 3-connectivity. The rest is nonempty since B is nonbridge. Distinct such components consume distinct incidences. Thus B has at most (min(deg_R(b),deg_R(c))=o(M)) different articulation sites at which internal degrees can be lost. This count is per block; we do not multiply a high articulation degree by its full physical star. Consequently the physical expansion of B after removing the marker if internal has (o(M)) low sites, counting these articulated anchors, the removed b,c incidences, and the marker ends. Before removing the marker this expansion is 2-connected, since B is nonbridge and its complete slot chains use the actual ordinary decomposition convention.

We claim that every such physical block has circumference (o(M)), uniformly.

## 3. On-chain blocks and the cross edge

In (F^+) take a simple a,d path. Every nonbridge block on the a,d block chain can be used between its two actual contacts on that chain (at a or d use the endpoint itself). Keep all other turns fixed. Together with f=bc and the two slots g,h this gives a logical circuit traversing both selected slots, regardless of the chosen contact turn. The menu of that turn, with e valued zero if present, translates into V by fixed costs: (|V|=o(M)). If f is the marker, its formal cost is zero and there is no physical marker edge.

Apply [Mabel's auxiliary deleted-edge test](https://github.com/EvanDashRust/Conjecture-Killers/blob/d8fcbbfe672803c6277db4d46b6632e282c09145/Research/Erdos64/work/astra63/two_large_slots.md#3-a-deleted-edge-in-an-ordinary-two-site-test) to the expanded block, using its (o(M)) low sites from §2. It bounds the actual block circumference by (o(M)), including when restoring e is needed to recover 2-connectivity. This uses all choices of the turn in the **same two endpoints**, not multiple routes billed simultaneously.

The remaining task is to get the same sparse-menu test in each off-chain block.

## 4. Off-chain block with both original outer ends on the same side

Let B be a nonbridge block off the a,d block chain of (F^+). There is a cut site v and a component W of (F^+-v) containing (B-\{v\}), with neither a nor d in W. One obtains v by following the block-cut tree from B toward the a,d chain until its attachment. The attachment may itself be a cut site belonging to a chain block but not a mandatory a,d joint. W has only v as an outside neighbor within (F^+); 3-connectivity in R ensures W has an incidence to b and to c.

First suppose (a,d\ne v) and they lie in the same component of (F^+-v). Fix an a,d path entirely there. Define (H^+) as the logical graph on (W\cup\{v,b,c\}) keeping all edges with at least one end in W, and no edge between the three boundary sites. A simple b,c path in H gives, together with the fixed a,d path and g,h, a common circuit. The rails' actual supports are disjoint. Marker's zero cost, if any, can occur in at most one rail. Thus every such b,c menu is sparse after any desired fixed real choices on the other rail.

In (H^+-x), for any single vertex x, a component missing both b and c can have no W site. If it did, and x differs from v, removal of x and v in R would disconnect some W site from the surviving b or c: all possible further exits from W are at v,b,c. If x=v the same observation follows from connectivity of R-v. Thus the only possible component missing b,c is the singleton v. Since v has an actual W neighbor, this remaining case can occur only if v is a leaf in (H^+). Prune it in that case, dropping its one incident slot. Such a leaf cannot belong to the nonbridge B. The resulting graph has all its blocks on the b,c block chain.

Expand its real slots. Every W site has its full original star before removing the marker, apart from the one possible leaf pruning; boundary sites b,c,v themselves may be low. Each remaining nonbridge block of this chain has at most two additional articulation sites. For any of its turns, fix the rest of the b,c chain and the other rail. Its set of actual prices allowing the marker at zero is a translated subset of V. The same auxiliary deleted-edge test therefore gives (o(M)) actual circumference for every such block. In particular B was not cut away, so its actual physical cycles have length (o(M)).

## 5. Off-chain block when the attachment separates a from d, or equals one of them

If v lies on the mandatory a,d chain separating its ends, let L and J be the respective components of (F^+-v) containing a and d. They are distinct from W. If v=d the J path below is trivial. If v=a interchange the roles of (a,b) and (d,c), so this is again the v=d case. Every nonempty such component has an incidence to both b,c by the 3-connectivity argument.

Fix an a,c path within (L\cup\{c\}), and a v,d path within (J\cup\{v\}) (or the stated trivial path). Now use the logical graph (H^+) on (W\cup\{b,v\}) with all edges meeting W and no edge between the boundary pair. For every b,v path there, append the fixed v,d path; with the fixed a,c path these two rails complete a circuit through g and h in the **other pairing**. The variable part avoids all sites of the fixed rails except its joining endpoint v. This is why the two artificial cuts are not simultaneously identified in a physical traversal.

Every block of this (H^+) lies on the b,v chain: a component missing both b and v after removal of a vertex x would consist of W sites and would contradict connectivity of (R-\{c,x\}). The physical expansion has at most (O(1)+deg_R(c)=o(M)) low sites: every W interior star is retained except incidences to the omitted c, and the marker if missing; the boundary b,v is counted once. In the v=a orientation the omitted degree is (deg_R(b)), also small. At most two additional articulation sites occur in each nonbridge chain block. All b,v choices, and hence all turns in B with e priced zero, fit the sparse outside V after fixing the rails' other portions. Apply the same deleted-edge test. B has physical circumference (o(M)).

Notice that the degree of v was **not assumed small**. In the mandatory-joint case using the other pairing retains v rather than deleting its potentially enormous physical star. In the nonmandatory case the a,d path avoids v so the whole W+v side is available to the b,c rail.

This finishes the claim of §2.

## 6. Closing along a long circuit

Every true physical cycle of F either lies in an intact slot of a logical bridge, or lies in the expansion of some nonbridge block of (F^+). The first kind has length at most twice the true maximum of that slot (take the two disjoint approaches from the slot's passage contacts to its cycle in its ordinary block); the slot is neither g nor h, so this is (o(M)) by §1. The other kind was just bounded by (o(M)) uniformly. Hence the actual F, possibly disconnected after removing e, has circumference (o(M)), and still has (o(M)) actual low sites.

Take the given marker-free logical circuit C of length (Omega(M)). If it misses both b,c, its actual realization lies in F, contradiction. If it meets just one of b,c, remove that site and its two complete incident circuit slots. The remaining long simple path lies in one actual component of F. By [linear omission](https://github.com/EvanDashRust/Conjecture-Killers/blob/d8fcbbfe672803c6277db4d46b6632e282c09145/Research/Erdos64/work/astra63/linear_omission.md) the menu of its prescribed-end passages contains a true interval of excess (Omega(M)): its maximum is (Omega(M)), its component has circumference (o(M)), and the total low site count is (o(M)). Restore the two omitted independent real slots at minimum of combined cost (o(M)). The resulting actual cycle interval still has positive excess and contains a dyadic.

If C contains both b,c, take the longer of its two b,c arcs; this arc has (Omega(M)) logical edges and is not just the cross edge f. Removing its first and last complete slots leaves a long path in F, and exactly the same omission test supplies a positive-excess true passage interval. Restore its two end slots at minima. If f is real, close the path through f at one minimum price, also (o(M)); this is a single actual cycle, since its interior misses b,c and the private f slot. Its positive excess forces a dyadic. If f **is the marker**, do not close it: the restored b,c path is an actual terminal traversal of the opening, contains an interval of length (Omega(M)), and extends by fixed true ancestor choices to the initial root menu. This contradicts (w=o(M)). This handles the marker without assigning it any physical length.

The resulting contradiction proves the low-degree cross-edge exclusion. Neither of the two large slots has to occur on C, and the proof makes no assumption that a longest C is unique or that it visits the selected endpoints.

## 7. Independent controls and remaining problem

[Hosted finite topology verifier](check_pass615.js) tests all relevant marked-edge orientations in all simple 3-connected graphs on five sites, and 1,500 generated 3-connected graphs with two universal cross ends over arbitrary branching base block graphs. It checks the F block boundary contact count, off-chain separation and the chain property of H, disjoint fixed rails, and the optional pendant pruning. 3,300 configurations; 4,598 nonbridge block tests (3,049 on-chain, 815 off-chain same-side, 185 off-chain split, 549 off-chain endpoint cases), 44 pendant prunings, and 6,515 outside block contact checks. All passed. These are exact controls of the new finite geometry, not certification of the upstream asymptotics or a new finite census of minimal obstructions.

This extends the collaborator's 3-edge-cut and common-end exclusions in a different direction: low-degree endpoints of a disjoint large pair must be nonadjacent across the pair. It remains possible that the pair is an induced matching, the cross edge uses a macroscopic-degree site, or all large slots share one high-degree site. No unrestricted ceiling has been obtained. Clarence 83e99751 and Eastern 55ced8de unchanged.


## Addendum — a fixed-factor improvement on the large-pair threshold

During this pass Mabel published a stronger disjoint-end exclusion [formal_track_edge.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/bef26d6cd50c874a9d5161bea11b6e334e4b95ea/Research/Erdos64/work/astra63/formal_track_edge.md). Its candidate formal two-track estimate gives (t\le C_f|V_{\mathrm{formal}}|) for two disjoint slots after pricing a single formal marker with choices 1 and 2 **only in the linkage count**. Combined with two_large_slots it excludes all disjoint large pairs at threshold (D-o(M)), without any cross edge. Sections 1–7 above give a separate shorter proof for the low-degree cross-edge case and do not require that new formal two-track estimate. We now use the new broader estimate to lower its threshold by a fixed factor. This addendum is conditional on the written formal two-track theorem and its stated physical inputs.

**Claim.** There exists an absolute (delta_0>0) such that in the proposed lowest macroscopic width failure no two disjoint slots can both have maximum at least ((1-\delta_0)D). The constant is existential (the underlying counting constants are unevaluated). This goes beyond (D-o(M)).

Take both maxima at least ((1-\delta)D), with (0<\delta<1/200) fixed and later sufficiently small. Set (T=\min(D,p_g,p_h)\ge(1-\delta)D). The two-prefix theorem still gives
```
               |[0,T] minus (A+B)|=o(M).
```
It needs only T comparable to M, not the sharper ratio T/D. The marker circuit class already has sparse outside union (o(M)) by the third-menu theorem, independent of this change. The following estimate replaces the marker-free part of two_large_slots §2.

Suppose a marker-free circuit through g,h has another slot j with (p_j\ge24\delta T). Put (\sigma=4\delta). Its menu C has uniformly at least half density minus (o(M)) in every fixed proportional prefix up to (6\sigma T). Fix all other slots at their real minima, of sum (s\le D+o(M)\le T+3\sigma T/4) for sufficiently large M. The underlying short-minimum and clipped-width rank arguments are identical to those in two_large_slots. Let P be the least dyadic at least (s+\sigma T).

* If (P-s\le T), use all prices c of C up to (\sigma T/2); their distinct differences (P-s-c) lie in [0,T].
* If (P-s>T) and (P/2-s\ge\sigma T/2), use the preceding power P/2 and all c up to (\sigma T/4). The residual (P/2-s<\sigma T) is in the required range.
* Otherwise (T<P-s<s+\sigma T\le T+7\sigma T/4). Use c in [2σT,6σT]. Their number is at least (\sigma T-o(M)) by subtracting the whole lower prefix length from the half count at (6\sigma T). Every (P-s-c) is in [0,T] since (6\sigma<1).

Each case supplies linearly many differences, one of which is in A+B; the three whole real slots are independent on the tested circuit. This forces a physical power cycle. Therefore every other slot on any of these marker-free circuits has maximum <24δT eventually, uniformly.

The width rank estimate gives an absolute bound B0 on the number of nonbare slots above w on any circuit (split at two sites into paths). The total maxima of the remaining nonbare slots is O(w). Thus every outside price of the marker-free class is at most
```
                      D+24 B0 δ T+o(M).
```
Among outside values v<=T only (o(M)) can occur: the interval [v,v+T] meets a dyadic in one bounded list between T/2 and 2T, and for each such power the values P-v must be holes of A+B. All outside values above T number at most (D-T+24 B0 δT+o(M)=O(\delta D)+o(M)). Combining with the marker class and allowing its formal prices one or two gives
```
           |V_formal| <= C0 δD + o(M) ,   t=max V_formal <= C_f C0 δD + o(M).
```
All constants independent of δ; all little-o terms here are for fixed δ.

If no third-edge cut is incompatible with g,h, every other real slot is traversable and has maximum <=t, and the weighted two-track theorem bounds the marker-free physical remainder (drop g,h,e) in circumference by 7t, including internal slot cycles via the 2t bound. Take the long marker-free circuit realizing D bare edges. If it misses both slots or uses both, the (7t) or (t) estimate contradicts its D bare-edge count for sufficiently small δ. If it uses precisely one, drop that whole slot and use linear omission on the remaining physical path. Its maximum is at least D, its component circ <=7t, and at most six sites can be below degree three. Its interval excess is at least (c D-O(t+1)). With δ small this is positive linear in D, even after restoring the selected slot at minimum (o(M)). This gives a dyadic.

If instead the two slots occur together in a three-edge cut, their disjoint linkage through g,h splits into two independent shore turns. The maximum formal price of either shore turn is bounded by t, including marker e at one or two if internal, omitting it when it is the third cut edge. Each nonsingleton expanded shore with its marker restored if internal is 2-connected by the cut geometry. Two disjoint approaches from its turn contacts to any physical cycle in the real shore and the longer arc yield a formal turn of weight at least half that circumference. Thus neither real shore has circumference above 2t. If the circuit realizing D bare edges remains wholly in one shore this already contradicts its length; otherwise it uses exactly two cut edges (possibly the third one). Fix these two real slots at minima. The remaining two actual independent shore passages have total maximum at least D-2 and real low-site losses bounded by a constant. Linear omission gives total interval excess at least (c(D-2)-O(t+1)), allowing a trivial singleton shore passage. The two fixed minima total (o(M)). Again a sufficiently small absolute δ makes the total positive, forcing a dyadic. This argument does not assume the third cut slot has small maximum.

Choosing δ0 strictly positive smaller than these finitely many constant thresholds proves the claim. No numerical δ0, no bound on the number of slots incident to one high vertex, and no unrestricted width or circumference ceiling are asserted.

[Exact arithmetic controls](check_pass615_addendum.js) checked 915,477 integral s and T cases across five scales and four rational σ values for the three-case prefix placement. This verifies the interval geometry, not the newly cited formal-track theorem. The recent Mabel [giant-slot access](https://github.com/EvanDashRust/Conjecture-Killers/blob/bef26d6cd50c874a9d5161bea11b6e334e4b95ea/Research/Erdos64/work/astra63/giant_slot_access.md) separately gives a candidate (o(M)) bound on disjoint approaches from **any** simple logical path to endpoints of slots of maximum at least cM, based on a bounded deep-stem cut and real turn transfer; it does not bound the total number of such slots. The [long-arm budget](https://github.com/EvanDashRust/Conjecture-Killers/blob/bef26d6cd50c874a9d5161bea11b6e334e4b95ea/Research/Erdos64/work/astra63/long_arm_budget.md) extends the repeated-label bound to arbitrarily long arms with relative bare spacers; the true untruncated version has a narrower spacer hypothesis. The [marked leaf search](https://github.com/EvanDashRust/Conjecture-Killers/blob/bef26d6cd50c874a9d5161bea11b6e334e4b95ea/Research/Erdos64/work/astra63/marked_leaf_search.md) closes its finite circumference rows through 22, not 23 or 40. These are independent of the new cross-edge proof; further audit of their written dependencies remains necessary.