# At least half a long route must still see a second position

2 January 2027 UTC. Use the terminal occurrence in [the bounded moderate-link test](ap_terminal.md) with a fixed \(g\ge 10^7\), and the [signed incidence lemma](radial_signed_labels.md). In particular the starting denial is of short-step sequences separately at each last label. A mere bound on consecutive intervals is not the input here.

## 1. Result

Take the exposed logical terminal route Q of [the single-rail selection](ap_terminal.md#5-a-single-near-full-rail-without-a-logical-order-assumption), and any of its consecutive **bare** intervals P of \(m=D^{1-o(1)}\) edges, internal to Q. Let B be any set of T sites **off Q** with \(|B|\le D^{1-\epsilon}\), \(\epsilon>0\) fixed. At each internal position x of P consider the two following tests.

* It has an edge of T to B.
* A component of \(T-(V(Q)\cup B)\) has x as its **only** Q contact.

Then the number of positions passing at least one test is at most
\[
                       \boxed{(1/2+3000/g+o(1))m.}              \tag{1}
\]
The constant g may be prescribed arbitrarily large before the descent. The assertion is uniform over the allowed B for that test. In particular the surviving fraction has a real third incidence that leads to another site on Q off B, possibly a chord. Such a new contact need not be on P, and different routes need not avoid one another.

## 2. Obtaining true power arms through the specified prices

Choose one of the two options at every tested position, preferring a direct logical edge. In the second test the component sees at least two different B sites by 3-connectivity of T. Restore the physical link interiors of the component and of its incident slots to x and B. The resulting open piece has full stars. It misses the marker poles since Q contains both. Its only boundary sites are x and the indicated B contacts. These choices at different positions have disjoint interiors and distinct joints and miss Q everywhere else, also on any fixed lift of Q. Work in the genuine ordinary block of the terminal descent.

Fold the B ends of each such piece to a single vertex in that individual test. A failure gives a path of power length, including two, between different B sites through this piece and possibly x. The ordinary [fixed-power projection](angle_restart.md#5-where-the-activated-material-is-and-the-true-endpoint-tests) bounds the total losses by \(O(|B|\ln(2n))=o(m)\). More explicitly each fixed power gives a simple graph on B after selecting one failed witness per affected position. A repeated pair closes to a power of two and a projected dyadic cycle lifts to a genuine dyadic by privacy. This projection has strict order so at most \(2|B|\) edges. The successful folds also have strict order because all pieces are taken within one strict physical opening. Both poles have degree at most two there, by the ordinary one-joint comparison with a possible leaf pruned. Thus there are exactly two real last labels, each with one real incidence. The joint x has two outside neighbors along P.

By [visibility and the terminal maximum](ap_terminal.md#3-a-power-saving-for-the-whole-price-of-almost-every-such-part) at, for example, \(\rho=1/2\), all proper joint-to-label prices in these parts are at most \(D^{1-\nu}\) apart from \(O(D^{1/2})\) exceptions. The same bound applies to the slots used in the first test, with the same exception count after decreasing \(\nu\) if necessary. The remaining selections each offer a genuine power price to one real B label, including powers one and two. Use one at a direct physical edge and two at a common neighbor. In all other cases identify the two nonadjacent poles of the successful individual fold or the direct slot. The merger has degree at least two, all other sites are full, and no duplicate occurs. A forced dyadic opens to the required path. At a folded label the actual final incidence specifies its true end. We use just this one power per position, with no upper bound via the number of open vertices.

## 3. Only subpower many labels have to be paid at full price

Take \(0<\theta<\min(\epsilon,\nu)/4\) and split P into disjoint bins of \(\lfloor D^{1-\theta}\rfloor\) vertices with a shorter remainder. Drop the remainder. Fix any actual minimum prices on Q outside P. Its entire cost with the bare P is \(o(D)\) by the chosen exposure, or at most \(D/8\) after the fixed slack. Its final color is fixed.

Start a label list Z empty. At each bin use that bin and the power arms there to \(B-Z\), at just the selected realizations. If at most \(3000(N/g+1+|B|)\) remain, with N the bin order, do nothing. Otherwise by [the signed rail lemma](radial_signed_labels.md#1-result) there are at most four genuine replacements between the bin ends with price list A satisfying
\[
                              2(A-A)\cap[1,g]\ne\varnothing .
\]
These can be taken through \(2N+O_g((1+D^{1-\nu})\ln^{12}(2n))\) and using a total of \(O_g(\ln^{12}(2n))\) labels, by its explicit counter-witness construction as in [the interval argument](radial_ap_label.md#2-proof). Include the old bin as an option. Charge the labels visited to Z before testing any later bin. The open arms were disjoint from the outset. All visits to B between different selected bins now use different sites. Thus the selected options, one per such bin, concatenate independently along Q with fixed flanks, at the same true last incidence.

There are fewer than \(k\lceil40\log_2(2+8D)\rceil\) such failures for large D. Indeed keep just that number if available. Its total replacement cost is \(D^{1-\theta+o(1)}=o(D)\). Apply [the signed accumulation bound](radial_turn_gcd.md#2-a-signed-consequence-on-a-free-terminal-route) with two differences and individual diameter through D. This contradicts the actual increasing-sequence guard. It follows that \(|Z|=n^{o(1)}\). With the final Z, the uncounted bins have at most the displayed allowance each outside Z, and all counted bins cost only \(o(m)\) sites. Consequently all but
\[
                      (3000/g)m+o(m)
\]
of our power arms end in Z, because the number of bins is \(O(m/D^{1-\theta})\) and \(|B|=o(D^{1-\theta})\). All comparisons in this step use real B names outside Q. We did not apply the signed lemma in a graph from which the tested contacts had been removed.

## 4. The two images

For the retained power arms use coordinates i on P, chosen powers \(p_i\le D^{1-\nu}\), and the least dyadic U strictly above \(2D^{1-\nu}\). Put two entries
\[
                              i+p_i,\qquad i-p_i+U
\]
at each position. There are at most \(m+U+1\) possible integer buckets and the entries at the same site differ. Pair equal entries within each bucket. A same-sign coincidence gives a passage of cost twice the larger power by taking the two arms and the intervening interval. An opposite-sign coincidence gives a passage of cost U. Both use genuine simple paths with just the two actual labels. Equal labels would close a forbidden cycle.

At each price take a maximal family with disjoint closed rail spans. The projected graph argument of §2 now gives at most \(2|Z|\) choices. Every span has length at most U, each station supports only two entries and every lost span meets a chosen one at its price. Hence the number of pairs is \(O(U|Z|\ln(2n))=o(m)\). The total number of entries is at most \(m+o(m)\), because a bucket with t entries contributes \(\lfloor t/2\rfloor\) pairs. This proves (1).

Thus even if all the third incidences are eligible for individual successful folds, one cannot treat a power-smaller exterior off Q as an unconstrained supply of such contacts. The missing case includes genuinely multiple contacts back to Q. The [controls](ap_half_exits_check.py) and [receipt](ap_half_exits_check.txt) test image signs, conflicts and the different label costs.

## 5. Some of the labels can be on Q

Here is a stronger geometric consequence with a weaker constant. Use all the above inputs, including the ones for [the terminal test](ap_terminal.md), embedded loss, [short changes](../../astra63/short_path_changes.md) and [mixed images](ap_mixed_images.md). Let B now be **any** set of T vertices with \(|B|\le D^{1-\epsilon}\). Count positions \(x\in P-B\), with both rail edges present and neither neighbor in B, that have either of these options.

* A logical edge outside Q goes to B.
* A component of \(T-(V(Q)\cup B)\) sees x and has **every other** exterior neighbor in B.

For sufficiently large fixed g there are at most \(0.76m\) such positions. Thus for every such B at least \(0.23m\) positions have an off-route incidence extending to a proper Q ear avoiding B. The latter may cost at most \(D^{1-\eta'}\) at true minima for some fixed \(\eta'>0\), by §7. These are different first positions, not a count of path choices at one contact.

Use §§1–2, treating the actual B contacts individually. They may now be on Q, but all **open** parts are still disjoint off the terminal names and avoid the whole Q. The fold failures, the placement tests and the price caps in those sections do not use B being off Q.

Choose one actual power \(p_i\) at each surviving position. We claim that for some absolute K all but \(o(m)\) positions with \(p_i>K\) pay to a list of \(n^{o(1)}\) labels. The argument replaces §3 for this purpose.

For a direct slot at such a position the link is marked and has a subpower minimum. For a successful three-contact part with chosen label y, omit its other label z. Every logical link of W or from W to x or y is on a proper x,y path there. Indeed \(T-z\) is 2-connected, and adjoining an x,y edge gives a cycle through that edge and any stated link. A path entering W has only x,y left as possible contacts. This works if xy already exists. If all these links are bare, W with x,y and the inward end of the omitted z link marked is bounded in order by [embedded loss](../../astra63/effective_embedded_loss.md#verification-of-the-returned-bound), since every unmarked site of W retains its T star. Use K exceeding this absolute order bound. Thus at a larger price, a marked link occurs on some x,y route. We may insist on such a route of cost at most \(D^{1-\eta}\) in T at minima for some fixed \(\eta>0\).

For an internal marked edge join its ends to x,y disjointly in T with z and the marker removed. Such paths exist by the stated traversal and stay in W to their terminal hits, since both possible exits are needed as different targets. The [rank-two estimate](expander_ap_losses.md) gives the required upper cost. Join through the marked link. At a marked link incident to x or to y, take a rank-one connection in W between the inner ends of appropriate incidences, using deletion of x,y,z and the marker. We only use this route to **count labels**. It need not carry the chosen power.

For targets on Q keep one of these marked routes per label. They are vertex-disjoint since the starts avoid B. Thus there are \(O(k^3)\) such labels by [the short-ear proof](puncture_rigid.md#4-every-short-marked-return) on Q. Use only its interval and monotone packing argument together with the [bound of six k marks](radial_ap_rigid.md#2-first-force-the-diameter), ignoring the two marker ends as possible targets. At labels off Q use [the repeated-label selection](puncture_prices.md#5-repetition-on-individual-rails) on P alone. It leaves at most \(6k(|B|+1)=o(m)\) starts outside at most \(6k\) labels. Each hypothetical replacement uses only \(O(D^{1-\eta})\) logical steps in addition to the remaining rail, so the price caps apply. This proves the label claim.
## 6. Landing in the same interval

Choose \(0<\alpha<\min(\nu,\epsilon)/3\), \(\theta=\alpha/10\). Use the intervals of [the two-population lemma](ap_mixed_images.md) on the \(m+1\) sites, with order \(L=\lfloor(m+1)^{1-\theta}\rfloor\), dropping the last short one. The intervals containing a high label cost \(n^{o(1)}L=o(m)\) sites, so drop them too. For the remaining arms of price through K landing in their own interval, discard first the \(O(K|B|)=o(m)\) positions within K rail steps of a label. Thus each such ear is shorter than its span.

If there are more than \(L/250\) of these remaining positions in an interval, retain an orientation giving distinct left ends on at least half of them. Reversal of the interval is allowed. The [short-change theorem](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) gives at least \(L/(500\cdot 10^{18} K)\) in excess cardinality of actual end-to-end prices. In this test use only the interval and the indicated ears. On a simple path the rail portion costs at most L and there are at most L ears, so every price is through \((1+K)L\). Consequently two prices differ by a positive integer through g, taking
\[
                            g\ge 10^{24}(K+1)^2 .
\]
K is an absolute embedded-loss constant independent of g and the terminal selection. It is legitimate to prescribe g this large **before** descent.

There are fewer than k such intervals. Otherwise vary just k of them on Q. The supports are disjoint because the last contacts are within the individual interval, the arm interiors are private, and every other Q site is avoided. The aggregate replacement cost is at most \(k(1+K)L=o(D)\). Start at the lesser price in each interval and make one increase at a time, giving a prohibited sequence at an unchanged last incidence. This argument counts actual path lengths and needs no simultaneous passages through one repeated label on an individual interval.

The losses for all landings in their own interval are therefore at most \(m/250+o(m)\). The two populations that remain satisfy the hypotheses of [the mixed image count](ap_mixed_images.md). Indeed \(|B|\) and every price retained are through \((m+1)^{1-\alpha}\), the high label count is \((m+1)^{o(1)}\), and there are no served sites in B. The surviving count is at most \(3m/4+o(m)\), proving the stated \(0.76m\) bound. With [two shifts at each scale](expander_ap_images.md) the same count gives \((2/3+1/250+o(1))m\), so one may use \(0.32m\) as a lower bound for the residual starts. The \(1/250\) can be replaced by any prescribed positive constant at the expense of the initial choice of g.
## 7. Short access and a separately proved disjoint packing

At all the uncounted internal sites x outside B and its two adjacent positions per on-rail loss, take any third link. Such a link exists by 3-connectivity. An immediate chord gives a proper Q ear. Otherwise reach an off-Q neighbor w. The component from w in \(T-(V(Q)\cup B)\) has another Q contact outside B, since the second test failed. From w reach any surviving Q site other than x in \(T-(B\cup\{x\})\) with e suppressed. There is such a path, so the [rank-one estimate](expander_ap_losses.md#1-result-and-earlier-inputs) bounds the least cost by \(D^{1-\eta'}\) after reducing the positive exponent to cover also the first link. Stop at first Q hit. This proves the short-path assertion for the claimed number of starting sites **individually**.

There also exists a family of
\[
                        D^{1-o(1)}
\]
vertex-disjoint proper Q ears, each having a tip internal to P. Here costs are unrestricted. Indeed by §5 every vertex transversal of all such ears in \(T-e\) has size at least \(D^{1-o(1)}\). The following elementary factor-five argument suffices, and avoids a dependence on the group-labelled theorem for this step.

Delete all Q edges and e, and put S equal to the internal vertices of P, \(A=V(Q)-S\). If the largest packing of the specified ears has size b, then at most b disjoint S,A paths exist in this graph. Trim to the consecutive Q visits bracketing a change of set. By Menger at most b sites, including ends if necessary, hit all S,A paths. For the other type omit A altogether. Take a subcubic forest with no isolated vertices, all leaves in S, no internal vertices in S, and as many edges as possible.

* Each tree with t leaves has \(\lfloor t/2\rfloor\) disjoint leaf pairs connected by disjoint paths. Root at a leaf and propagate one unpaired leaf upward from a subtree of odd leaf count. When two arrive pair them by the two branches, passing none up. The root pairs itself with the last arriving leaf if present.
* The leaves and vertices of degree three hit every S,S path with distinct ends. A path missing the whole forest could be added after trimming at S. If it hits an internal degree-two site first, its first approach from outside the forest can be attached there, again trimming at the last S site. Either addition increases the edge count.
* The number charged per tree is \(2t-2\le4\lfloor t/2\rfloor\). The disjoint leaf paths are genuine ears in the graph with A omitted. Thus this second transversal costs at most \(4b\).

Together the two sets give the required conversion. The ears of the resulting packing lift simultaneously by the private expansions. No deletion of all Q edges is used to claim a metric estimate. Nor does the transversal argument give the same order of packing at the individual short price cap.

For every fixed \(\delta>0\), only \(O(k^3)\) members of any such packing can have a nonbare link and minimum price through \(D^{1-\delta}\), by the interval and monotone packing proof in §5. Hence the packing gives at least \(D^{1-o(1)}\) **bare** returns or that many long ones, after the bounded loss and subdivision into the two classes. In the latter case the expanded physical order is at least \(D^{2-\delta-o(1)}\). This uses pairwise disjoint actual paths and does not assert one cycle through their union.
