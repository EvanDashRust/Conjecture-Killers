# Pass 538 — A linear logical-path theorem and bounded heavy-price exceptions

30 December 2026 UTC. Written deductions in the ordinary physical derivation below the one-defect minimum N. This is not an unconditional vertex ceiling for Erdős #64. The essential new input is Mabel's [linear ordinary terminal count](https://github.com/EvanDashRust/Conjecture-Killers/blob/e33a0d5a881497cf5c0b3e39544fd753dd841160/Research/Erdos64/work/astra63/linear_terminal_unbounded.md), together with her [linear minimum-price theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/e33a0d5a881497cf5c0b3e39544fd753dd841160/Research/Erdos64/work/astra63/cardinality_prices.md). All named Mabel source files below refer to that immutable revision. Pass 537 removed the logarithm for *longest physical cycles*, where the true maxima of the tiles are their original arc lengths. Here the tiles may have enormous true prices compared with their original *logical* arcs; a separate argument bounds the number of such expensive tiles.

## 1. Results

Use the usual physical definition of a slot, including identification joins and private interiors. Let M be the largest number of logical steps in an actual marker-free simple circuit, D the largest bare count of such a circuit, K its largest sum of true minima and R its largest sum of true maxima, taking each maximum separately over the entire derivation and raising each to at least three. In particular by the new result D<=M<=K=O(D). We prove:

* In a **proper opening every simple logical path has length O(M)**. This strengthens the earlier O(M log^2(2M)). No bounded-degree or raw interval hypothesis is imposed.
* The logical tile obstruction at a longest logical circuit (more generally any circuit of length r>=cK, for fixed c>0) loses only O(B), not O(B log^2(2M)), where B is the maximum logical tile arc length. Thus on a longest such circuit, linearly many rim starts have returns of macroscopic logical span; the edge-disjoint and bounded-degree private-ear consequences hold at that scale.
* On any logical circuit, and on any simple logical path in a proper opening, one can omit **only an absolute bounded number of nonbare slots**, after which the sum of the true maxima of all remaining slots is O(M). This is for all prices, not merely high ratios. Neither the omitted slots' maxima nor R itself are bounded linearly here.

These are absolute unevaluated coefficients from the written comparison inputs. Local computations in the receipt check the new arithmetic and switching argument, not the entire mathematical campaign.

## 2. Supported path menus are connected at the minimum-price scale

Every raw/slot menu has consecutive gaps at most K by true-minimum switching (cardinality_prices.md §2, [v_minimum_prices.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/e33a0d5a881497cf5c0b3e39544fd753dd841160/Research/Erdos64/work/astra63/v_minimum_prices.md)). We need the same conclusion for a tile expanded from a connected logical subgraph, with two specified distinct terminal sites, and no marker. All simple through paths are taken, not just paths on one preselected logical route.

For any one logical through route the whole menu is the independent sum of its slot menus. This set is connected by steps of absolute difference at most K: between two choices, change price in one constituent at a time through adjacent prices in that constituent. Now connect the true-minimum sums on different routes. Let Q be a target simple route and P the current simple route, both oriented from the same start. Keep their common initial portion. From its end follow Q until its next hit on P; the hit is after the common initial portion on P, since Q is simple. Replace that segment of P by the just-traversed Q portion. This gives another simple route and increases the common initial portion. The two exchanged pieces have disjoint interiors and form an actual logical circuit, so the change in their sums of true minima has absolute value at most K. Iterate until Q is reached. The argument also works for a parallel choice, using the actual two-edge circuit. The expanded physical paths preserve private interiors at every move. Thus the set of **all** actual tile prices is connected by steps at most K, which implies the desired gap bound. No route is ever required to traverse the original marker.

## 3. A uniform heavy-tile lemma

We isolate an arithmetic claim. Fix an absolute F>=1 and gamma>0. Suppose a family of independently replaceable terms on a simple physical cycle comprises:

* good terms with menu A, minimum d, maximum p, a true consecutive pair, gaps <=K, p/(|A|-1)<=F, and p-2d>=gamma p;
* other raw terms, which have the same gap bound and p-2d>=2 (in fact a stronger margin holds); and
* u fixed actual units.

Let a count the other raw terms. Let Q0>=max(K,3) be a scale with u-2a<=3Q0. Every simultaneous total is an actual cycle length >=3, none dyadic. Fix 0<tau<=1/16. There is an absolute J=J(F,gamma,tau) such that at most J good terms have p>T=floor(tau Q0), assuming Q0 sufficiently large in terms of tau,F. This is independent of the number of doubling ranges in the whole price list.

Proof. Take Q0 large so T>=tau Q0/2 and T>=8F. Put l=ceil(128 F Q0/T), q=2l. If at least q good terms exceed T, reserve the q smallest such terms and write H for their largest maximum. Pair them in any way. In the first term of a pair partition its price range [1,p] into intervals of T integer positions. There are at most 2p/T intervals, so a window contains at least T/(2F) actual prices. In the second term take any actual consecutive pair. Sum just these two subsets, and translate the minimum to zero. This new menu has width at most T, gcd one and cardinality minus one at least T/(2F) (by integer addition, with the second menu having two prices). The l such pair menus have sum of cardinalities minus l at least 64Q0. Write W for their summed widths, L for the summed cardinalities minus l, so W>=L. The [uneven sumset theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/e33a0d5a881497cf5c0b3e39544fd753dd841160/Research/Erdos64/work/astra63/uneven_sumsets.md) gives a real central interval of width at least W(1-24T/L)>=L-24T. After integer rounding this is at least K. Translate back to actual prices. Its lower endpoint is at most qH, irrespective of where the windows occurred. Now absorb the *entire* menu hull of every unreserved term, including the raw exterior, since all their gaps are at most K. This is a valid interval on one real cycle family.

Write j for the unreserved good terms of maximum >T; all have maximum >=H. The upper endpoint minus twice the lower endpoint of the resulting physical interval is at least

    gamma j H - (u-2a) - qH
                  >= gamma j H - 3Q0 - qH.

The reserve's own signed contribution is at least minus its lower endpoint. The margins of unreserved good light terms and exterior raw terms are nonnegative after the stated charge. A dyadic-free integer interval of lengths >=3 has strictly negative such excess. Thus

    j < (q+3Q0/H)/gamma <= (q+6/tau)/gamma.

Since q <= 2 ceil(256 F/tau), this proves the uniform bound J. If fewer than q heavy terms existed initially the result already holds. This is Mabel's dense-window idea for raw and turn prices, now applied to **genuinely damaged tile supports** using §2; it is not a claim that an arbitrary translated window starts near the minimum.

## 4. The log-free weak tile inequality

We use the exact logical tiles of [unrestricted_tiles.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/e33a0d5a881497cf5c0b3e39544fd753dd841160/Research/Erdos64/work/astra63/unrestricted_tiles.md) §§1–3. On a logical circuit C of length r, let the disjoint proper arcs have t_i<=B and leave v logical steps uncovered; charge z_i as there. The same setup may be used on a logical terminal route of length r in a proper opening, as in [unrestricted_paths.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/e33a0d5a881497cf5c0b3e39544fd753dd841160/Research/Erdos64/work/astra63/unrestricted_paths.md#1-terminal-traversals). Put P=M+1 for a terminal route and P=0 for a circuit; this P is solely an exterior logical-charge allowance, not a bound on prices.

Split every tile into its logical two-terminal block chain, discarding dangling pieces, as the cited result does. The nonbridge blocks have total charged sites O(sum z_i), their individual arcs have length <=B, and uncovered logical steps increase by at most O(sum z_i). Restore every slot in each such block fully. Its expanded graph is connected, 2-connected in the nonbridge case, strictly below N and full except at the charged sites. Denote its actual menu maximum/minimum by p,d. Drop bad blocks with p<=J0 z for J0 a sufficiently large absolute constant. Since the original arc price is at least its logical edge count, these dropped arcs cost O(sum z_i) logical steps.

Fix the bounded ordinary donor of [donor_trim.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/e33a0d5a881497cf5c0b3e39544fd753dd841160/Research/Erdos64/work/astra63/donor_trim.md), order a_d and order/minimum ratio rho>2; both have absolute upper bounds by the bare leaf argument. The remaining good blocks have p-rho d>=p/2 and a consecutive pair by unrestricted_tiles.md §3, and therefore p-2d>=p/2. Mabel's new ordinary count gives |A|-1>=p/(2C) for J0 sufficiently large, as in Pass 537. The gap result of §2 applies. Thus §3 has fixed gamma=1/2 and fixed F.

Initially keep all these good blocks, and restore original slots outside them, retaining whole raw menus there. On a terminal route add an actual return around the proper body's immediate parent circuit, as in unrestricted_paths.md. All good block menus and other raw/exterior menus are independent, with no overlapping interiors beyond named joins. If a is the number of exterior raw terms and u the number of fixed unit steps, the usual join charge gives

    u-a <= V+P,     u-2a <= V+P <= r+M+1,

where V is the number of outside logical steps on the original arc collection; on a terminal route P=M+1 includes the actual two flanks, even if identified. In particular u-2a<=3Q0 for Q0=max(K,r,3), since K>=M. On a circuit P=0.

Apply §3, with tau fixed later. Drop all good blocks with p>T=floor(tau Q0), restoring their original arc slots at full menu. There were at most J such blocks, so the new uncovered logical step count V satisfies

    V <= v + C1 sum z_i + J B.                               (1)

For the remaining good block family let S=sum p_i, d_sum=sum d_i, W=sum(p_i-d_i). Every block has maximum <=T, unit pair, uniform cardinality and margin. Exactly as Pass 537 §1, with E=ceil(12FT), either W<2E and S<4E, or the independent sum fills the full integer interval [d_sum+E,S-E]. In the latter case the original physical support has at least

    sum_exterior_raw(|Y|-1)+u+S

sites, by simultaneously taking all the good maxima and keeping the full exterior raw bodies. All interval prices are genuinely realized together with any exterior prices. Hence the **boundary-free donor inequality** (donor_trim.md, eq. (4)) on these very supports gives

    S-rho d_sum <= (rho-1)(V+P)+(rho+1)E+3a_d.

We used the same order lower bound as unrestricted_tiles.md §4, which is stronger than needed after trimming the right endpoint by E. There is no raw assumption on the good blocks, and the exterior bodies are precisely the actual raw bodies. The left side >=S/2. The small-spread case gives the same type of bound because S<4E. Empty selection causes no difficulty. Since r<=V+S, we obtain constants C2,C3 absolute and **independent of tau** such that

    r <= C2(v+sum z_i+J B+P+1) + C3 tau Q0 .                 (2)

One may increase C2 to absorb C1 and the integer rounding. When Q0 is too small for §3, r is bounded in terms of tau and F and can be charged to B>=1 by increasing the eventual B coefficient. In particular for every fixed eta>0 we can fix sufficiently small tau and get

    r <= C_eta(v+sum z_i+B+P) + eta max(K,r).                 (3)

Here the additive 1 was absorbed in B. This conclusion holds for any valid tiling, with no physical price cap P_* or logarithm of it. The dependence of the large coefficient on eta comes only after choosing eta; its absorption is not illicitly circular.

For a circuit r<=M<=K and r>=cK, choose eta=c/2 in (3), yielding

    r <= C_c(v+sum z_i+B).                                   (4)

The longest actual logical circuit r=M (when M>3 or the maximum is attained) meets that proportionality by K=O(M). The small bounded cases are trivial. This is the log-free logical tile obstruction **on the circumference scale**, not on every very short logical circuit when K is large. In particular the edge-hitting, distinct-start and bounded-degree vertex-hitting consequences of [circuit_tile_cut.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/e33a0d5a881497cf5c0b3e39544fd753dd841160/Research/Erdos64/work/astra63/circuit_tile_cut.md#forced-long-spans-at-many-distinct-sites) now operate for B a sufficiently small fixed fraction of r, as in the physical version of Pass 537. There are a bounded number of rim classes. Omega(r) distinct starts have ears of span Omega(r), and separately Omega(r) edge-disjoint crossings are supported on one pair of classes. At bounded logical degree there are Omega(r) simultaneous vertex-disjoint ears between one pair of separated class interiors of span Omega(r). With high-degree mergers, the two unrestricted assertions still cannot be conflated.

## 5. Linear proper open paths

Take a terminal route of length r in a proper rigid opening. If r<K then already r=O(M). Otherwise Q0=r. Use (3) with eta=1/2 and rearrange, setting C4=2C_eta:

    r <= C4(v+sum z_i+B+M+1).

Every chord and every off-route component has extreme contact span at most M in logical steps: close a passage between its extreme contacts along the original route to form an actual marker-free simple circuit. This is the usual unrestricted_paths.md tiling construction. Partition the route into consecutive arcs, each of at most B=ceil(delta r) edges, assign every chord and off-route component confined to one tile there, with a component meeting only a shared end assigned just once. All retained interior off-route sites keep full stars. Losses at route sites can occur only within M steps of a break, besides the original marker endpoints. Thus v=0 and sum z_i <= 2(M+1) ceil(r/B)+O(1) = O_delta(M). The whole route is allowed as a tile in the terminal-path version; take delta<1/2 here. If C4 delta<=1/4, then

    r <= C'_delta M + r/4 + C4,

hence r=O(M). The small or dipole cases satisfy the bound immediately. Finally use the ten-cycle path covering in unrestricted_paths.md §2 on the rigid completion of a proper opening. Each edge of any specified simple path is covered at least four times. A covering circuit either omits the marker and has length <=M, or on deleting the marker is a terminal route just bounded by O(M). We count no physical price on that marker. Therefore **every** logical simple path in a proper opening has length O(M). It follows also that the maximum bare terminal-path count is O(D), since M=O(D). This improves Pass 537's interpolation bound for that particular count, though that earlier proof controls it directly in terms of R,D,K without assuming the current path lemma.

## 6. All true prices except boundedly many slots

Let an actual logical circuit be given, or a terminal route in a proper opening, closing it by the actual return in its immediate parent. Unpack all slots on the chosen family into raw terms and fixed unit connectors. The number of logical steps on the physical comparison route and exterior return is O(M), by §5 and the definition of M. Hence with a_all raw terms,

    u-2a_all <= u-a_all <= C5 M.

Use the stronger raw margin p-2d>=2+gamma' p and the new uniform density p/(|A|-1)<=F' from cardinality_prices.md. Regard all raw terms as the "good" terms of §3 and reserve a bounded number of smallest terms exceeding T=floor(tau Q0) with Q0=max(K,C5 M,3)=O(M). There is a minor change in its charge: if q raw terms are reserved, the negative fixed-unit bill after using the two-unit margins of the unreserved raw terms is

    u-2(a_all-q) <= C5 M+2q,

not just C5 M. The added 2q is absorbed in the bound because H>=T>=1, giving j<=O(q+Q0/T) as before. This shows at most an absolute J' raw terms have p>T. Bounded Q0 presents no issue because each raw term has minimum >=1 and the logical cycle enclosing it is of bounded length; more directly R is bounded by the previous nearly-linear theorem when M itself is bounded. For a terminal path we use its real parent return, and the same comparison gives the bound.

For all other (light) raw terms set S=sum p. The independent sum has W>=S/2, uniform F' and cutoff T so it fills a central interval with loss E=ceil(12F'T) as in §4. If S<4E+2K then already S=O(M). Otherwise W-2E>=K; absorb **every** remaining heavy raw menu at gaps <=K. Signed excess, with every term included at full extrema except the trimming of the light sum, is at least

    gamma' S - (u-2a_all) - 3E.

It must be negative. This again gives S=O(M). The units u<=a_all+C5M=O(M), since the number of light raw terms is <=S and the number of heavy terms is bounded. Omit the slots containing a heavy raw term (at most J'). All other slots together have summed full maxima <=u+S=O(M). Their contributions on the terminal route alone are nonnegative and bounded by the same estimate; exterior slots are not included when reporting its omitted slots.

Now for an arbitrary simple path in a proper rigid opening use the ten-cycle cover of §5. For each of the ten routes or circuits omit its bounded exceptional slots. Omit their union on the given path, of size at most 10J'. Every other path slot belongs to at least one of the ten covered lists and has true maximum bounded in sum by the ten O(M) price bills. A dipole is immediate. Therefore every such path has only boundedly many potentially superlinear slots. This does not mean all the omitted supports can occur on some newly chosen alternate path at once.

A useful consequence is that if R/M is unbounded then on a maximizing logical circuit the true maximum mass is concentrated on a bounded number of *raw terms* (not merely high-ratio slots), at least one of maximum Omega(R). The same holds for any maximizing terminal route of maximum superlinear in M. It suggests refining the maximum-price descent using genuinely bounded heavy choices. It does not yet limit the height of an actual chain with one heavy continuation, and does not prove R=O(D).

## 7. Status and still-open part

Mabel's newer e33a0d5a also provides the [five-socket adjacent-pair orientation](https://github.com/EvanDashRust/Conjecture-Killers/blob/e33a0d5a881497cf5c0b3e39544fd753dd841160/Research/Erdos64/work/astra63/five_socket_orientation.md), [subcubic pentagon-core descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/e33a0d5a881497cf5c0b3e39544fd753dd841160/Research/Erdos64/work/astra63/subcubic_pentagon_core.md) and [shared triangle-contact matching criterion](https://github.com/EvanDashRust/Conjecture-Killers/blob/e33a0d5a881497cf5c0b3e39544fd753dd841160/Research/Erdos64/work/astra63/shared_triangle_core.md) under their stated hypotheses. Those are strict finite comparisons for prescribed pentagon/triangle assemblies, not an assumption that every unrestricted minimum has that decomposition. Clarence (83e99751) and Eastern (55ced8de) are unchanged from the preceding review.

The new logical path and bounded-exception results directly attack the global price bottleneck. A final R=O(M) result still needs a uniform charge on long unbranched heavy chains or a contradiction from the exceptional high slots; neither M nor n_min has an unconditional finite/effective upper bound as a consequence of this pass. All graph results above are deductions using the cited written and computer-assisted comparisons, not new Lean certification. The [self-authored finite controls](Pass-538-controls.js) and [receipt](Pass-538-controls.txt) check precise finite arithmetic, reserve-window absorption with large menu gaps, the connected switching of small logical paths and the parameter ordering.
