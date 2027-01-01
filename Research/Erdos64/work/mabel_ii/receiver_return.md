# Many distinct long slots and few actual destinations

1 January 2027 UTC. We improve the price, incidence and expansion bounds of [weighted receiver mass](../astra63/weighted_receiver_mass.md) using [the all-price reduction](weighted_short.md), [long returns](long_padding.md), [two links](two_links.md) and a single subset-sum test across **all** small powers. The physical local results are from the earlier work cited below. No half-density test, maximum-degree bound or opening-order comparison is needed.

## 1. Data and quantitative conclusion

Use the [ordinary weighted setting](../astra63/weighted_modulus_three.md#1-setting) with the following parameters. The logical graph X is finite simple of order n with vertex expansion at least \(1/t\) on sets of size at most half, \(t\ge1\). The private slots have [genuine ordinary placements](../astra63/general_pole_geometry.md#physical-bodies-and-decomposition), with full physical internal degrees, actual positive price sets \(A_e\) and true maxima \(p_e\). The resulting physical graph is simple, dyadic-free and of order strictly below the one-defect minimum N. At most \(c_0 n/t\) of the n original logical sites have physical degree below three, for an absolute sufficiently small \(c_0>0\). Put
\[
 L=\ln(2n),\qquad t^{16}L^{18}=o(n),\qquad
 P_*=\max_e p_e\le n^{O(1)} .
\]
Use growing n. Write \(E(A)=\max_{[l,u]\subseteq A}(u-2l)\) over nonempty integer intervals, allowing a singleton.

There is an integer \(3\le H\le Ct\) with an odd factor above one, obtained in §2. There is a family of at least \(c H n/t\) **distinct logical edges** e with
\[
              p_e\ \ge\ c\,n/(H t),\qquad
              E(A_e)^+/p_e=o(1),\qquad \min A_e/p_e=o(1).          \tag{1}
\]
The small errors are uniform on the family. In particular
\[
           \sum p_e\gtrsim n^2/t^2,\qquad
         \text{physical order}\ \gtrsim n^2/t^2 .                 \tag{2}
\]
Define \(W=1+\max(0,\log_2(C P_* H t^2/n))\) with a sufficiently large absolute C. The selected edges belong one each to actual arms whose interiors are private and whose initial stations are distinct. The other ends of **all** the arms are in a set of \(O(W)\) logical sites. In one dyadic range of arm maxima one actual site receives \(\Omega(H n/(tW))\) arms. Thus
\[
                         \Delta(X)\gtrsim H n/(t W).             \tag{3}
\]
The edge in (1) can be anywhere in its arm. It need not be incident with the common destination. The same order of magnitude of the incidence bound holds for the physical degree at that destination. The constants do not need to depend on the polynomial exponent in the price bound, though the onset can.

In a genuine rigid opening containing a marker-free simple cycle of length at least a fixed fraction of the overall maximum M, \(P_*\le O(M\ln^C(2M))\) by [the price comparison](upper_forks.md). Each real slot is on a marker-free cycle since deleting one edge from the completed 3-connected host leaves a 2-connected graph. Consequently
\[
 W=O(1+\log t+\log\log(3n)).
\]
For example at rate \(n^{-1/17}\) such an opening needs physical order \(\Omega(n^{32/17})\) and some original degree \(\Omega(n^{16/17}/\ln(2n))\). Section 8 gives a lower count even without any a priori price cap.

## 2. A bare skeleton with long returns

Use [weighted short returns §4](weighted_short.md#4-an-all-price-consequence-for-ordinary-openings) at \(l=O(L)\). The ordinary margin, linear count and unit step there hold for all the real slots by the cited work. We obtain an induced \(J_0\) of expansion at least \(1/(4t)\) whose large block is bare, missing \(O(t^9L^{13})\) sites. Apply [long padding](long_padding.md#1-the-form-needed) to the **unweighted** \(J_0\). Write \(J\subset E\subseteq J_0\) for the two new graphs, both of expansion \(\Omega(1/t)\). Write T for the central simple 3-connected skeleton of J, and put
\[
               Q=V(X)-V(J),\qquad q=|Q|=O(t^9 L^{13}).
\]
Every simple path in E between distinct J anchors lies in the large block of \(J_0\), by the [nesting of large blocks](weighted_short.md#4-an-all-price-consequence-for-ordinary-openings). Hence its logical length is its actual bare price. In particular the stable residue rule with potentials \(\phi\) of order dividing two applies and \(H\le Ct\) has an odd factor greater than one. Otherwise a link closed by the long return would be a physical dyadic. For a fixed sufficiently large C and small \(c_1>0\) the entire interval
\[
       [C t^3 L^5,U],\qquad U=c_1 n/t                            \tag{4}
\]
is available in the required residue with the deletions and endpoint test there. Each link price is divisible by \(H/\gcd(H,2)\), hence at least \(H/2\). No link has a direct edge.

A closed T link here includes its two anchors, its logical interior and all one-joint groups hanging at internal sites of the through graph, with **no** groups at its anchors. Its logical size is \(O(t)\). Each of its open sites has no neighbors in J outside the closed link. The sets at the anchors themselves also have aggregate size \(O(t)\) per anchor. All these statements are the [central geometry](short_routing.md#2-central-pieces-and-a-short-test-for-the-divisor). Call a link clean if no originally deficient logical site lies in its open part. Delete from T both anchor ends of each unclean link, using at most \(2c_0 n/t\) sites.

In the remaining T there is a simple path of \(r\gtrsim n/t\) links. To see this take a depth-first forest of that remaining skeleton. Below the deeper surviving endpoint of each link, hang its whole open part on a private chain. Its surviving ends are comparable in the forest. If no endpoint survives give the chain a separate tree. Do the same at each anchor group. This represents all remaining J edges by ancestor pairs and adds only \(O(t)\) to the height. As in [stable escape §6](stable_escape.md#6-a-matching-charged-to-the-original-graph), deleting down the unique branch of subtrees above half gives a balanced separator of size at most the height plus the initial deletions. Any such separator in J costs \(\Omega(n/t)\) by applying expansion to a union of components of order between a quarter and half, unless the separator already costs a quarter. Choose \(c_0\) small enough. Some original forest branch in T has the promised length.

For \(H\ge1000\) take a maximum passage in each visited link. They form one simple bare path P of length
\[
                             m\ge Hr/2\gtrsim Hn/t.                \tag{5}
\]
For \(H<1000\) take alternate links, a matching of size \(\Omega(n/t)=\Omega(Hn/t)\). The through paths in this case will be chosen locally.

## 3. Folding and recording true offers

We give the details of the [individual fold](../astra63/weighted_receiver_mass.md#2-power-routes-to-actual-labels) to specify its order and the simultaneous choices. At one of the clean links restore all true slots inside the closed support belonging to that link and all slots from its interior sites to Q. Identify the Q ends in this test only. Do not restore incidences from the two poles to Q. No edge entirely inside Q is included. All internal stars are full, including the interiors of the restored slots.

If a duplicate or dyadic results, opening it gives a power path of price at least two between different actual Q sites, internal to this support off Q. A duplicate uses two different original labels by simplicity. A cycle using the same actual label twice as its two end contacts would already have been a forbidden cycle in the original graph. Each opened path uses whole slots, so has price at most \(CtP_*\) as it visits \(O(t)\) logical sites. For matching links the supports are disjoint off Q. At one fixed power the projection onto Q is simple, since a repeated pair would give a dyadic by doubling. It is dyadic-free by lifting a single circuit at a time. It has fewer than N sites, hence is 2-degenerate by the one-defect comparison, so has at most \(2q\) edges. With alternate links of the path treated separately the total failed folds are \(O(qL)\). They lose \(O(qtL)=o(n/t)\) positions.

In each successful fold the through graph between poles is bare, 2-connected on adding their edge, and has one length residue modulo H. The other internal parts off the through graph are attached only at their respective single joints before restoring Q incidences. A bare bivalent on the through graph has a direct decoration to the merger or a full private one, possibly through a one-joint part. Indeed an attached part missing Q contradicts N after retaining its joint and pruning a possible leaf joint. One may take one complete such part with its incidences to Q, or one full slot to a Q site. The fold comparisons through open order plus three are strict. Even if all the physical slot interiors on this support are very large, the comparison uses at most the old order with all but \(O(t)\) of the n logical sites omitted and one new pole.

* In the bounded H matching apply [the bounded spoke theorem](../astra63/bounded_spoke.md) to get a through path with a strictly internal station and a spoke of power price a, allowing one and two, such that \(2^{v_2(H)}\mid2a\).
* On P use [large-gcd service](../astra63/large_gcd_service.md#data-and-conclusion) on the chosen maximum passages. On a successful link of length p the supply is at least \(p-1-100p/H\). By (5) and the loss at failed folds, at least \(0.85m\) distinct internal stations on P have power offers.

Restore the actual last label for each offer. Its arm leaves the chosen through path at its station, has no further visit to that passage, and is disjoint from the other chosen passages. It stays off the poles until reaching Q. In the large-H case there can be conflicting pairs of arms, forming a matching **within individual links**. Outside these pairs the open arms are disjoint and can only meet at the actual labels. This is the privacy in the two local results just invoked. Each arm projects to a fixed simple logical route of at most \(Ct\) edges, using its whole slots. Thus all its choices are available with either approach from its own two poles. When joining two visits below we use separate links.

Put
\[
           A=c_2\,n/(Ht),\qquad F=\lceil t^6 L^3\rceil .          \tag{6}
\]
Here \(c_2>0\) is an absolute sufficiently small constant, in particular much smaller than \(2^{-1010}c_1\). We call an offer small if \(a\le A\).

## 4. One count for all small powers

**Bounded H.** In the matching there are at most \(qH^2\) small offers. Direct each link from a pole x and record the actual label v, \(a\bmod H\), and \(z=\phi(x)+i\bmod H\) at position i of its chosen through path. In a repetition, [the opposite-sign choice](two_links.md#2-application-to-real-central-links) gives the cycle residue \(2a\) at v. Indeed delete the two open parts in J, of total size \(O(t)\), and allow one more loss. A remaining small component has \(O(t^2)\) sites by expansion. The skeleton has \(\Omega(n/t)\) anchors and §1 of that argument guarantees a usable pair. Forbid v separately in (4) if it belongs to E. Since \(2^{v_2(H)}\mid2a\), this residue recurs among dyadics with exponent period at most H, by invertibility of two modulo the odd part. Take such a D between \(2^{-1003}U\) and \(U/2\). Subtracting the actual two offers and approaches leaves a length in (4), giving the forbidden simple cycle. Here \(qH^2=o(n/t)\) in the bounded case.

**Large H.** Give the stations on P coordinates i starting at zero at its first anchor, of potential \(\psi\). A label v is frequent if for **one** small power \(a_v\) and one coordinate residue modulo H it has at least F offers. The choices may differ at every label. All small offers at other labels number at most
\[
           O(q H L F)=O(H t^{15}L^{17})=o(m).                    \tag{7}
\]
We claim there are fewer than H frequent labels **in total**.

For a station of coordinate i, the distances to its left and right link anchors, each corrected by adding the potential at that anchor, are respectively
\[
                           i-\psi,\qquad \psi-i\pmod H.           \tag{8}
\]
This follows by applying the residue rule to the anchor prefixes of P and using twice each potential equal to zero. At two occurrences of a frequent label with the designated power and residue, use a left approach at one and a right approach at the other. The corrected total through the common label is \(2a_v\). In particular v is outside E. Otherwise use occurrences on two disjoint closed links, available since each has \(O(t)\) positions. The path joining the two exit anchors through v would be a simple logical path in the induced graph E, so bare with corrected total zero. This contradicts the odd divisor of H.

Fix any dyadic \(D\in[U/4,U/2]\). In the cyclic group modulo H, each \(2a_v\) generates a subgroup containing D. Indeed its gcd with H is a power of two at most \(H\ll D\), while \(D\ne0\bmod H\). If there were H frequent labels, take H of them. Starting from the singleton zero, update the subset sums by adjoining the translate by each next \(2a_v\). Before D has appeared each such update strictly increases the set. Otherwise the old set, containing zero, would be invariant under the translation and contain D. Thus there is a nonempty list of \(j\le H\) **distinct** labels with
\[
                             2\sum_v a_v=D\bmod H.                \tag{9}
\]
No label has been assigned a multiplicity in a circuit.

## 5. Realizing the selected labels in one circuit

Use the labels of (9) cyclically. At each take one arrival using the left approach and one departure using the right approach. For each connection choose its departure and arrival records **at that step**, paying for all earlier connections including earlier choices at either label. Use short connections except for the last. For \(j=1\) there is just the last connection. This construction uses the idea of [directional segments](../astra63/weighted_receiver_mass.md#realizing-each-of-the-short-connections) with smaller forbidden sets and a separate first pruning.

Let Z contain all previously chosen closed logical links, with their attached groups, and sites of earlier connecting paths in J. The labels are outside E. Throughout
\[
                 |Z|=O(H(t^2+tL))=O(t^3L)
\]
by the short bound below. Prune J off Z as in [long padding §1](long_padding.md#1-the-form-needed), obtaining \(J_1\) with \(O(t^4L)\) sites missing from J. Require both new closed links to survive in full. Also require the next \(\lceil t^2L\rceil\) edges of P **outward** from each specified exit anchor to survive. Take the two stations far enough apart that the two segments are disjoint and each avoids the other's closed link. These segments in P make no further visit to their own closed link.

Here one lost site spoils at most two closed links along P, each of \(O(t)\) stations. It also spoils at most \(O(t^2L)\) coordinates through the outward segments, since the station is within \(O(t)\) of its exit. The two end losses and the positions too near the first selected station cost \(O(t^2L)\) further coordinates. Thus at most \(O(t^6 L^2)=o(F)\) positions are excluded even for the second choice. This works also when both records come from one designated class. The links have no common anchor.

Remove the two newly chosen closed links apart from the two prescribed exit anchors, calling this set \(W'\), of size \(O(t)\). For a short join prune \(J_1-W'\) afresh, losing \(O(t^2)\) sites from \(J_1\). Each outward segment reaches the result in \(O(t^2)\) steps. Use the initial parts to first contact, join internally by a path of length \(O(tL)\), and erase any repetitions. The connection is bare as it runs between distinct J anchors. Its only visits to the two links are the desired ends.

For the last join use \(Z,W'\) in (4). Even after one further deletion at least one entire outward segment survives from its anchor. It reaches the giant since any other component has order \(O(t^2)\) by expansion of \(J_1\). This proves the required endpoint test. All specified exclusions are within the two budgets of long padding. In particular there is no need to forbid j additional exterior vertices there, since all the labels are outside E.

The material already fixed, including the last two approaches and arms, is a simple physical path between the last exit anchors x,y, of length w satisfying
\[
             w\le 2H A+O(t^3L)<D/2,\qquad
             w+\phi(x)+\phi(y)\equiv 2\sum_v a_v\equiv D\pmod H .
\]
The congruence uses (8) at each label and the actual short path residues between labels. Each label has two incidences and is visited only once, each station and connecting path is private to its use. The final bare connection of length \(D-w\) given by (4) misses all these materials except x,y and closes a genuine simple dyadic. This proves the claim of §4.

## 6. A collision count without a logarithmic loss

For the small offers on P at frequent labels take the least power R strictly above \(2A\), so \(R\le4A\). At station i of price \(a_i\) use the two entries
\[
                             i+a_i,\qquad i-a_i+R .
\]
This is the [two-image test of Vivian 598](https://github.com/EvanDashRust/Conjecture-Killers/blob/59b32f18/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-598.md#2-a-paid-multi-label-image-lemma). They are distinct at a station. A conflicting pair can share at most one entry since the sums of the two entries at different stations differ. Drop one copy for each such coincidence. Then for u stations at least \(3u/2\) entries remain. Pair entries in each bucket of equal values, using each entry at most once. The total excess over one entry per occupied bucket is at most twice the number of pairs.

At a pair of stations \(i<j\) the rail distance plus the two offers has price p a power at most R. For like signs this is twice the larger price. For unlike signs the only possible equality is \(j+a_j=i-a_i+R\), giving R. The two arms are compatible. A common label therefore gives a forbidden simple dyadic. Otherwise we obtain an actual path of price p between distinct frequent labels, internal to the private arms and the rail off Q.

At each fixed p select greedily a family with mutually disjoint closed rail intervals and no conflicting arms. Each interval has length at most p and each station occurs at most twice. Every interval meeting the selected one starts within p of its start. Thus a choice removes only \(O(p)\) pairs, including the at most four further pairs lost through arm conflicts. The selected paths have disjoint open interiors off the labels. The simple dyadic-free projection of §3 gives at most \(2H\) selections. Sum at the **actual** p, using \(\sum_{p\le R}p<2R\) over powers, to obtain
\[
              3u/2\le m+R+1+O(HR)=m+O(HA).
\]
By (5) and a sufficiently small \(c_2\) this is at most \(1.05m\). Equations (5), (7) and the supply \(0.85m\) now leave \(\Omega(Hn/t)\) offers above A.

Together with the bounded case we have this many large offers for every H. Retain at least half by choosing one per remaining conflicting pair and keeping the singletons. Their open arms are disjoint off actual labels. The projection of an arm never uses a station of another arm or visits Q early. Hence the entire fixed route can still be expanded by arbitrary true slot choices without introducing any new intersection.

## 7. Where the high prices are paid

For each remaining record use the whole physical menu V on its one arm projection and let \(b=\max V\). We have
\[
 b>A,\qquad b-2\min V\ge\gamma' b,\qquad |V|-1\ge\eta' b,\qquad
                          1\in V-V
\]
for absolute positive \(\gamma',\eta'\). Indeed there are only \(O(t)=o(A)\) bare terms, and the ordinary data of [weighted short returns §4](weighted_short.md#4-an-all-price-consequence-for-ordinary-openings) add independently. For the unit difference use [ordinary slot counting](../astra63/rigid_width_exit.md#2-a-bounded-number-of-real-splits). Also \(b\le Ct P_*\).

First discard records with \(E(V)>C_3tL\) for sufficiently large absolute \(C_3\). At each label there are only \(O(t)\) such records. Otherwise take two on disjoint closed links, using the matching or the path. Join any chosen exit anchors in J with both links suppressed by [the two-link diameter bound](short_routing.md#2-central-pieces-and-a-short-test-for-the-divisor). Its length with the two approaches is \(O(tL)\), and it is bare. The two independent intervals, paying this fixed cost, have sum of excesses above the cost, forcing a dyadic on this one simple cycle through the label. These losses total \(O(qt)=o(n/t)\).

On one arm let p be the greatest nonbare maximum. [Uneven interpolation](../astra63/uneven_sumsets.md#an-uneven-sumset-test) within the arm gives every price between its extremes after trimming \(O(p)\) at each end, since the total cardinality excess is \(\Omega(b)\). Thus \(p\gtrsim b\) or the interval would have excess \(\Omega(b)\) against \(E(V)\le C_3 tL\). Select a slot e attaining p. By [the individual signed estimate](../astra63/short_route_agreement.md#1-the-cost-of-a-circuit-union), for every fixed \(\epsilon>0\) each actual slot f on this route has
\[
                  E(A_f)\ge \rho\min A_f-\epsilon p_f-C_\epsilon
\]
with absolute \(\rho>0\). This individual conclusion uses the ordinary raw comparison, with no short-route requirement. Adding best intervals on the other terms yields
\[
                    E(A_e)\le C_3tL+\epsilon b+O_\epsilon(t).
\]
This gives both small errors in (1) since \(\epsilon\) is arbitrary. The selected edges are distinct by route privacy. Each has at least \(p-1\) physical open sites, which proves (2). Moreover [private descent](../astra63/private_rigid.md#1-menus-and-conclusion) gives a real rigid descendant of opening circumference at least \(c p/\ln^a(2p)\) inside **each** such edge for a fixed absolute exponent a.

Finally divide b into dyadic ranges \([s,2s)\). There are \(O(W)\) ranges. At one range there are fewer than \(k_0\) actual labels with at least F arms in that range, for a sufficiently large absolute \(k_0\). If there are \(k_0\), use them in cyclic order, with two new records per join as before. Here there is no directional restriction. After excluding earlier closed links and paths of total size \(O_{k_0}(tL)\), prune J off those exclusions to lose \(O_{k_0}(t^2 L)\) sites. At most \(O_{k_0}(t^3 L)\) records are spoiled since a site belongs to at most two closed links in our list and each has \(O(t)\) stations. Choose two intact disjoint closed links of the desired labels. A shortest path between their two sets in the pruned graph has length \(O(tL)\) and meets the closed links just at anchors. Take the two indicated through approaches, with their true arms to the labels. Since these connections stay in J, their interiors avoid every Q site. This produces one simple circuit with \(2k_0\) independent arm menus and total remaining length \(O_{k_0}(tL)\).

Uneven interpolation now costs \(O(s)\) at either end, with a constant independent of \(k_0\). The total excess of maxima over twice minima, paying also the connectors, is at least \(2\gamma'k_0s-O_{k_0}(tL)\). Choosing \(k_0\) sufficiently large first forces a dyadic. Hence discard the infrequent labels at each scale, losing at most
\[
                   O(qWF)=O(t^{15} L^{17})=o(n/t)
\]
records. This leaves the required number and the claimed label set. Pigeonholing gives (3), since the last logical edges and physical incidences are different at that label.

## 8. No upper price premise for a large-edge count

Retain all the data of §1 **except** the polynomial bound on \(P_*\), decreasing \(c_0\) if necessary. Then there are still at least \(c_4 n/t\) distinct logical edges with
\[
                            p_e\ge c_5 n/t^2 .                    \tag{10}
\]
Suppose fewer. Remove just those f edges, including their private interiors. Prune with the expansion floor \(1/(4t)\) on the remaining graph. The [quarter-rate proof](long_padding.md#3-a-larger-pruning-range) applies with f deleted edges in place of f sites. For any union of removed sets the lost edges contribute at most f to its old vertex boundary. Thus the same first-crossing argument gives at most \(4tf/3\) further logical deletions. In the pruned graph, of order \(n'\ge0.9n\) for \(c_4\) small, the new low sites number at most the old ones plus \(2f+(4tf/3)/(4t)\). Indeed the new low sites due to pruning lie in the recorded outside neighbor lists. Only whole slots were dropped, so all other physical internal degrees remain full. Choose \(c_0,c_4\) small enough for §1 at \(n',4t\). Its prices are at most n. Conclusion (1) with \(H\le4Ct\) contradicts the cap if \(c_5\) is sufficiently small. This proves (10) and the corresponding order lower bound (2).

For an ordinary rigid opening one also obtains at least \(c_6 n/t\) **adverse** edges of price at least \(c_7 n/t^3\), where adverse means \(E(A_e)<\delta p_e\) for any fixed \(\delta>0\). Indeed remove those adverse edges at this lower threshold, say h of them. The [marked bridge and sign calculation](fold_recurrence.md#2-the-high-price-detour-cannot-mostly-consist-of-arbitrarily-expensive-positive-edges) leaves \(O(1+h)\) bridges and total price at most \(2n(c_7 n/t^3)/\delta\) among remaining nonbridge edges with \(E\ge\delta p\). This uses only the 3-connected completion before deletion, 2-degeneracy in strict physical comparison, and the uniform even-set average over **separate** simple circuits. The count of the latter edges at (10) is at most \(2c_7 n/(\delta c_5t)\). Choosing \(c_7\) small proves the assertion.

The theorem forces both high prices and concentration at growing expansion. It does not prove that any maximizing opening has the indicated expansion, or exclude many arms returning to one high-degree site. All claims use the stated order comparisons. They do not bound a possible finite first failure.

[Finite controls](check_receivers.py) and [receipt](check_receivers.txt) independently test subset sums as integer bitsets, assemble actual simple cycles through the selected distinct labels, enumerate the two-image coincidences, check greedy pricing with arbitrary conflicting pairs, and check the pruning arithmetic. These are finite test networks. They have no assumed extremality and do not certify the asymptotic or physical comparison inputs.
