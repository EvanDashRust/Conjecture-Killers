# Bounded logical degree at fixed circuit cost

**Written result with the cited geometric dependencies.** Let G be a simple 3-connected skeleton of maximum degree at most a fixed \(\Delta\), with the incoming marker opened. Allow arbitrary additional omissions, keeping all skeleton sites and any subgraph X of real slots. Mark every skeleton site that loses any incidence of G, including ends of the marker. One can also use a subset of sites by including just those sites and marking every loss there. Each retained slot has its actual expansion as in [the general pole construction](general_pole_geometry.md), with arbitrary series lengths, identifications and physical degrees inside. The full physical two-port body is dyadic-free and has order below N.

Suppose for fixed \(\eta>0,\ K\ge0\) every simple circuit C in X satisfies
\[
                  \sum_{f\in C}(\eta M_f+z_f)\le |C|+K,            \tag{1}
\]
where \(M_f\) is the sum of the charged child maxima on f. If n counts the sites of X and d its marked sites, then
\[
                             n\le C_{\Delta,\eta,K}(1+d).         \tag{2}
\]
In particular for a [lowest route violation](lowest_route.md) with bounded logical degree, the order of the skeleton is bounded at fixed A. Its physical order is then bounded since every slot in the opened skeleton lies on a circuit, and bounded maximum price bounds order. This latter assertion is for the full opened skeleton. In general a surviving bridge of X need not have bounded price.

## Packing projecting cycles

Suppose to the contrary \(n\to\infty,\ d=o(n)\). Pad the marks to at least three sites. For any fixed l there are linearly many disjoint physical cycles of length at least l projecting to logical circuits. Indeed the [weighted patch lemma](weighted_patch.md) gives linearly many disjoint bounded 2-connected **logical** blocks of any required lower order with their complete slots. At bounded logical degree take this lower order sufficiently large that a pair of sites is at distance at least l in each block. A common simple cycle exists, and each logical edge on it costs at least one.

Choose \(L\to\infty\) sufficiently slowly and a packing of disjoint physical cycles of length at least L projecting to logical simple cycles, maximizing total length m. We may require \(d=o(m)\) by the preceding fixed-l statement. The number q of cycles is at most \(m/L\). The packing has no parity restriction. Each used slot is taken at maximum, since its interior is private. Write A for the used logical sites. We have
\[
                         |A|=\Theta(m)
\]
by (1) on each of the cycles, since a slot costs \(1+M_f-z_f\). Choose a least-cost slot on each cycle. It has uniformly bounded price. We will open these cycles at the chosen slots for the line law.

## Few remote returns in the logical graph

Let \(p_r\) count a maximum packing of disjoint paths between distinct A sites with interiors off A and a visit to a site of **logical** X-distance at least r from A. Then
\[
                    \lim_{r\to\infty}\limsup p_r/m=0 .             \tag{3}
\]
Otherwise along some subsequence and \(r\to\infty\) we have linearly many such paths. Choose \(b\to\infty\) with \(\Delta^b=o(r)\). Use [the simultaneous fan argument](patch_fans.md) in X for these A sites with [the several-component convention](linear_loss.md#escape-relative-to-the-union).

* The vertex-capacitated separator calculation is entirely logical. Every undamaged nonempty set off A has at least three exits in X by 3-connectivity and padding. Use logical 2-connected candidates outside the b-neighborhood of A and off all losses, with physical unit changes on every logical pair. Bound also the order of their complete expansions.
* For each fixed order bound, a linear family with three starts each jointly linked to A is impossible. Trim the links to first A hits and last patch hits and thin for conflicts by [the indegree count](patch_fans.md#private-links-and-parity). Lift each logical approach through its slots. A used packing slot has both ends in A, so these lifts avoid every packed cycle internally. Distinct supports are private including tips. Each pair of tips has a unit adjustment. The smaller prices are at least \(2b\), and the largest is at most the sum of the other two plus a bounded patch size.
* To check this last count use [the fan packing proof](fan_packing.md) with arbitrary parity. For a fan on one rim open that rim at its least-cost slot, omitting that slot entirely, and delete the other rims. The resulting path is longest between its ends. Otherwise a longer path closes with the omitted slot into a longer projecting cycle. It cannot remain inside that one slot since it has been omitted. The [single-path calculation](fan_scales.md) uses only the lower prices for the order switches, and the light projection permits unit differences. It sums to \(o(m)\) on all the rims. Inter-rim pairs of price below L again cost \(o(m)\), since two on the same pair of small bins give a single longer cycle. At prices at least L use all the edges on the multigraph of rims, delete at most q to get even degrees and pair consecutive tips by the better alternate arcs at each incident rim. As in the cited proof this costs \(O(q+m/L)\) edges in total. No bit filtering is needed. All new cycles used in these two inter-rim comparisons project, since they contain a complete lifted ear with many distinct logical sites. A simple cycle meeting at least three such sites has a simple logical projection by privacy of the interiors. This verifies maximality in the restricted packing.
* Now let the patch bound diverge sufficiently slowly that its product with the maximum number jointly linked is \(o(m)\). Apply [the finite separator calculation](patch_fans.md#the-finite-separator-calculation) and [the augmentation test](patch_fans.md#what-a-maximal-packing-covers). Removing the excess-two union costs \(o(m)\) outside neighbors, so all but \(o(m)\) original remote paths survive. Retain all components reaching A. They have total order \(\Omega(mr)\) with \(o(m)\) damaged logical sites. All previously selected candidates, the neighbors of the union and the b-neighborhood of A together have \(o(mr)\) sites by bounded degree. The weighted patch lemma gives linearly many bounded candidates on the surviving order scale. They inherit (1), and a candidate missing all the exclusions contradicts the augmentation test.

This proves (3). The logical graph X need not itself be dyadic-free. All uses of cycle exclusion were on the actual expansions.

## Localizing logical vertices

Fix small \(\alpha>0\). By (3) choose a fixed r with \(p_r\le\alpha m\) eventually. By [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3), a set of at most \(2p_r\) logical sites hits all these paths. Here the designated terminal set is A and the set to be visited is the set at distance at least r. They are disjoint. Restore the deleted A sites with only the cycle edges of the original logical packing. No surviving A-ear visits that distant set. Including the initial damage, this costs \(O_\Delta(\alpha m)+o(m)\) sites with lost logical incidences. Discard components missing A.

Keep the return core on A, including all A sites and all sites on paths joining distinct A sites. Every adjacent component outside this core has a unique joint by [the return-core lemma](r2.md#the-return-core-and-a-separator-lemma). Each such component contains a lost site since otherwise it is a side behind just one vertex also in the original 3-connected skeleton. Therefore passing to the core adds at most the previous loss count in new joints. Every retained site is at distance less than r in X from A, by its occurrence on an ear or in A. The resulting logical graph F contains the logical packing, has order \(O_{\Delta,r}(m)\) and only \(O_\Delta(\alpha m)+o(m)\) sites with losses, with coefficient independent of r.

## Localizing physical paths without a hidden volume assumption

A slot of huge order on a designated cycle must not force the physical sample to have huge order. Here the order of discards matters.

On the projecting cycles write \(p_f=1+M_f-z_f\) for the length used at f. We have
\[
               \sum p_f=O(m),\qquad M_f\le2p_f .
\]
Take a subsequence on which the frequencies divided by m of the individual integral values converge. The limiting measure has finite first moment. Choose a cutoff \(T_i\to\infty\) sufficiently slowly that the values retained through \(T_i\) are uniformly integrable on scale m. For instance require the sum of the absolute frequency errors weighted by their values through \(T_i\) to tend to zero. Omit the chosen opening slot on each cycle, deleting its edges and interior. Also omit the **whole slot** at each traversed f with \(p_f>T_i\), keeping its skeleton ends. This changes stars at \(o(m)\) sites. Retain all of the surviving intervals of the opened cycles as the designated paths, including isolated original sites. Their total order is between \(|A|=\Omega(m)\) and \(O(m)\). Only \(o(m)\) endpoints or breaks were made. No longer local substitution avoiding the rest of these paths is possible. It would restore to an improvement of the corresponding opened cycle since the removed interiors are absent and the ends that remain are among the designated sites. Restoring the opening slot would give a longer projecting cycle, disjoint from all the others.

These cutoffs and the designated paths are fixed **before** taking the simultaneous small tolerances. For each \(\alpha\) use F from above. First omit slots dropped in opening and at \(T_i\), marking all retained ends. By [the small region estimate](return_charge.md#an-entire-small-region), omitting its logical bridges and all slots of charge above a sufficiently large **fixed** bound gives a physical portion of order \(O_{\alpha,\Delta,\eta,K}(m)\), with \(O_\Delta(\alpha m)+o(m)\) more lost sites. One qualification is needed for bridges on the designated path. Keep every such path bridge up to the same cost cutoff, restoring its full slot. There are \(O_\Delta(\alpha m)+o(m)\) bridges and each restored one has bounded physical order. Since the only missing incidences from this portion are at the specified skeleton sites, the total outside vertex boundary in the retained physical graph is bounded by a fixed multiple of the lost-site count. Indeed each logical site has bounded degree and each slot at most two contacts at a given end. There are no other contacts off those sites.

Choose the fixed bound large enough that at most \(\alpha m+o(m)\) designated sites are missed. This follows from uniform integrability on the **retained** traversed slots and \(M_f\le2p_f\). Thus the localization hypothesis of [line tightness](line_tight.md#hypotheses) holds at all tolerances on a common sequence. There is no claim that the sum of original slot orders was bounded by a constant times the sum of their price maxima.

## The line cannot contain an anchor

Root uniformly on the designated sites, retaining the Boolean tag for an original skeleton vertex. All but \(o(m)\) physical sites have full stars and degree at least three. All fixed one-defect comparisons are available along this contrary sequence since the original orders grow below N. Use [line tightness](line_tight.md) with the [one-defect fragmentation and transfer](fragment_n.md), including all the lost sites in the common deleted set. The resulting line law is locally finite, unmarked with full physical stars at every fixed radius, and has at most two ends. It has local longestness on each designated line by the substitution observation. It has no finite nonempty side behind at most one vertex by the one-defect comparison, pruning a leaf contact if needed.

These are the hypotheses used in [the chain argument through the end of its second section](chain_density.md#the-limit-must-be-a-chain). For precision, the whole-order linear bound in the original application supplied localization. We supplied it separately here. Ordinary optimality between fixed ends suffices for every local change avoiding the remaining lines. We need neither an estimate on the path lengths in the omitted parts nor the later packing comparison for alternative cycles. In one end the cited proof uses the unmarked line and substitution arguments, including the multiplicative detour margin at speed one half. For two ends without a cutvertex it uses the two-ended line theorem. The remaining case is a doubly infinite chain of finite nonbridge blocks and possible single intervening bridges. It follows that every vertex in this limit lies in some finite nonempty set behind at most two vertices, by taking a sufficiently long finite portion of the chain.

But a positive fraction of the designated sites are original. No finite set behind at most two sites can contain an original vertex in this limit. To check it, restore every omitted slot and the marker for **connectivity only** in the original skeleton. From the alleged original vertex take three disjoint paths to distinct original sites outside the finite set by 3-connectivity. Lift using the private slots and stop at first exits. A missing slot or the virtual marker would have to start at a site of the set with a lost incidence, impossible by transfer of the stars and the lost-site flags. The same applies to a deletion for tightness, since the law is unmarked. Distinct first exits contradict the asserted boundary. This transfer uses a finite witness with all stars on the set and at least three exterior original sites available in the growing logical graph. It proves the contradiction.

This proves (2) by contradiction. The argument requires the bounded degree of the **underlying skeleton**, not a bound on the maximum degree in any private expansion.

## Many uncontrolled branches

Fix the logical degree bound and the constant A in the [route criterion](maximizing_routes.md). Fix also any desired physical order cutoff S. On the opened rigid skeleton at any node of a physical body below N, mark every slot having **at least one child of order above S which fails control**. Failure of control means that somewhere in that child's decomposition is a node at which no maximizing choice satisfies (2) of the route criterion. The failing node need not be the top of that child.

Delete the marked slots and mark their logical ends. The remaining slots satisfy (1) uniformly in the original skeleton size. Indeed, for every controlled child of large enough price the [independent interval estimate](lowest_route.md#independent-prices-on-the-interior) applies. Every uncontrolled child still present has bounded order, so it belongs to the bounded price part of that calculation. This gives (1) with constants depending on A,S. Apply (2). If t is the number of deleted slots we have
\[
                        |G|\le C_{\Delta,A,S}(3+2t).
\]
In particular, along any sequence of growing simple skeletons with logical degree bounded, for **each fixed A,S** linearly many different slots must lead to such failures. One can retain linearly many disjoint on the skeleton endpoints by the degree bound, hence also disjoint on their physical supports. No bound on the numbers of active children per slot, or on levels of the hierarchy, was assumed.

This result does not give a uniform fraction for increasing A or S. Nor does it give a bound in terms of the diameter of a slot. The selection of a lowest violation for each A does not imply those lowest violations grow at any one fixed A. Both the possible increase in degree and the dependence on the chosen control threshold remain live obstacles.
