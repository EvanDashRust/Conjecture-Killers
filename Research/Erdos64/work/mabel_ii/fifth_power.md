# Weighted openings with inverse expansion to the fifth power

1 January 2027 UTC. Here we use [two moving contacts](third_power.md), [the optional label switch](fresh_labels.md) and the [price-to-slot calculation](receiver_return.md#7-where-the-high-prices-are-paid). This gives the conclusions of [receiver return](receiver_return.md) under a weaker expansion hypothesis. It also puts the selected arms on a **matching of central links**. No terminal qualification or moving half-density test is imposed.

## 1. Weighted reduction to the bare case

Let X be as in [receiver return §1](receiver_return.md#1-data-and-quantitative-conclusion). Use the expansion \(1/t\), logical order n, \(L=\ln(2n)\) and \(P_*\le n^{O(1)}\). Replace the growth requirement there by
\[
                                t^5 L^4=o(n).                     \tag{1}
\]
For the reduction alone, all that we need on the true slot prices is independent realization on any one simple cycle, dyadic avoidance, bare prices one, and the fixed linear margin, count and difference gcd one of [weighted short returns §4](weighted_short.md#4-an-all-price-consequence-for-ordinary-openings). Write d for the number of original logical sites with physical degree below three. The reduction does not require a bound on d.

There is an induced graph G of expansion \(\Omega(1/t)\) and order \(n-O(t^4 L^4)\), whose large 2-connected block is bare. Its omissions split into explicit and implicit sites, the explicit ones **and** the surviving exterior of the implicit ones numbering \(O(t^3 L^4)\) in all.

To prove this take all dyadic ranges \([s,2s)\) with maxima present and \(s\ge C_1 tL\), in decreasing order. There are \(O(L)\) phases. Use cumulative pruning of X at the fixed floor \(1/(4t)\), as in [the exterior count](third_power.md#2-fixing-the-modulus-with-cumulative-pruning). Each phase can afford \(O(t^2L^2)\) explicit site deletions, with constants allowed to depend on a fixed integer k below. Total loss is then \(O(t^3L^3)\) and the surviving neighbors of the implicit losses cost \(O(t^2L^3)\). The large blocks are nested since all other blocks of an earlier graph have order \(O(t)\) and the next large block has order \(\Omega(n/t)\).

In the phase-start graph \(X_0\) choose \(2k\) buffers of size \(\lceil t^2 L^2\rceil\) with their [access distributions](third_power.md#3-choosing-a-few-trees-while-keeping-earlier-paths-accessible). The proof works for this fixed number, with constants depending on k. Explicitly remove all the buffers and prune. If some edge of the current large block has maximum at least s, take its true slot on a passage of its current central link. Suppress the open part of that link and any direct edge of it. Attach its two anchors to the next two unused buffers by [the short rank-two construction](third_power.md#4-short-flows-to-the-selected-trees). A single suppression and any further loss leave the surviving anchors connected. Already used supports of this phase cost \(O_k(tL)\) off the buffers, so the short tails can miss all of them, all other buffers and the current closed link. The current pruned graph still misses only \(o(n)\) sites of \(X_0\). Thus the two attachments have \(O(tL)\) steps altogether. Explicitly remove their sites off the buffers and all of the closed link and prune, retaining the passage with its two separate accesses for testing.

At k choices use the remaining buffer access distributions to join the contacts cyclically in \(X_0\). Use a fresh quarter-rate pruning there off all buffers, supports and earlier joins and take paths via it as in [the last join](third_power.md#5-updating-both-contacts-after-one-real-choice). Their total cost off the buffers remains \(O_k(tL)\). One true simple cycle results and lies entirely in the large block of \(X_0\) since it shares an edge with that block. All maxima on the cycle are below \(2s\), counting connectors also. The sum V of its nonbare maxima is at least ks, and its number of bare edges is at most \(C_k tL\). The sum of maxima less twice the sum of minima is at least \(\gamma V-C_k tL\), for the fixed margin \(\gamma>0\). By [uneven interpolation](../astra63/uneven_sumsets.md#an-uneven-sumset-test), trimming \(\lceil24s/\eta\rceil\) at each end suffices for the whole interval, with \(\eta>0\) the count constant. Choose k large enough that \(k\gamma>100(1+1/\eta)\), then \(C_1\) large enough to absorb \(C_k tL\). This forces a dyadic. Thus each phase removes its range before k choices.

At the end the large-block maxima are below \(2 C_1 tL\). Apply [the return theorem](third_power.md#1-statement) with cap \(B=\lceil2C_1tL\rceil\), replacing prices off the large block by units if needed. Its requirements are \(O(t^4L^4+t^5L^4)=o(n)\). All resulting central paths and cycle tests stay in the previous large block. A dyadic is excluded there, so the modulus has an odd divisor above one and all prices on each new central link have the same residue. Every edge of the new large block occurs on a through path, so a nonbare edge would have every price difference divisible by that odd factor. This proves bareness. The new graph J of that theorem is our G. The omission and exterior counts follow by its (3) and the preceding phase count, summing across the two reductions. A surviving neighbor of an earlier implicit removal was already counted at that earlier step.

## 2. Private high prices on a matching

Now impose the full physical and strict order data of [receiver return](receiver_return.md#1-data-and-quantitative-conclusion), and \(d\le c_0 n/t\) with \(c_0\) sufficiently small. Apply [fresh labels](fresh_labels.md) in the unweighted G of §1. In the resulting trial K there is an integer \(3\le H\le Ct\) with an odd factor above one and a central T. We prove that a matching of \(\Omega(n/t)\) T links can each supply \(\Omega(H)\) distinct stations on its chosen bare through passage, with actual private power arms of price
\[
                            a>A=c_2 n/(Ht).                      \tag{2}
\]
Here \(c_2>0\) is sufficiently small. Use the initial J of the stable return construction as K for bounded H instead. The two possible outputs have the same H.

As in [the individual folds](third_escape.md#2-the-individual-folds), take Q to contain **all** explicit omissions from X down to K, and put all implicit omissions into U. Then
\[
    |U|=O(t^4 L^4),\qquad q=|Q|,\qquad q+|N_X(U)\cap V(K)|=O(t^3 L^4).
\]
In particular \(q L=o(n/t)\) by (1). To see the logarithmic comparison, use \(t\ge L\) in \(t^4 L^5\le t^5 L^4\) or bound \(t^4 L^5\le L^9\) otherwise. Delete as exceptional anchors the endpoints of links with a damaged interior site or one seeing U, costing \(2d+O(t^3 L^4)\). Hence every remaining open part can restore its entire physical stars by using just Q. Among any matching of failed individual folds there are \(O(qL)\) members, since every opened power path costs at most \(CtP_*\) by projection onto the logical slots. This is precisely [the price and order check](receiver_return.md#3-folding-and-recording-true-offers). Add both ends of a maximal such matching to the exceptional anchors.

At bounded H, say \(H\le1000\), on every remaining link apply [bounded spokes](../astra63/bounded_spoke.md). As in [receiver return §4](receiver_return.md#4-one-count-for-all-small-powers), two offers at most A with the same label, corrected coordinate and price modulo H contradict the opposite-direction return test. It uses [the longer interval](third_power.md#1-statement) and suppression of both links and their actual common label. Choose \(c_2\) small enough for the bounded period. Add the ends of at most \(qH^2=o(n/t)\) such links. Every remaining link has its required large offer.

At large H use the maximum through passage in each remaining link and [large-gcd service](../astra63/large_gcd_service.md#data-and-conclusion). Each passage of length p has at least \(p-1-100p/H\ge0.89p\) offered stations. At cutoff (2), outside the fewer than H labels Y in [the blocked trial](fresh_labels.md#1-stable-graph-and-hypotheses), small offers with equal signature cannot occur on different links. As in [the signature count](third_escape.md#3-large-modulus) at most \(O(qL)\) links have at least \(p/10\) such stations. Delete both endpoints of these links as exceptional. Charge a remaining link if it has at least \(p/20\) offers above A. On any simple path of r uncharged links in this remaining skeleton the total length m on the chosen passages has at least \(0.74m\) stations with small offers to Y. Use the [physical image bound](receiver_return.md#6-a-collision-count-without-a-logarithmic-loss), with these actual prices through A. It gives
\[
                     1.11m\le m+O(AH),\qquad
                     Hr/2\le m=O(c_2 n/t).
\]
The constants here are independent of \(c_2\). The threshold in (2) can be smaller than the one used for the blocked trial.

Use a maximal matching on the charged links, taking every remaining link as charged for bounded H. After its endpoints are removed, the depth-first separator in K has additional size at most \(O(t+c_2 n/t)\) by [the forest construction](stable_escape.md#6-a-matching-charged-to-the-original-graph). The previously exceptional anchors cost at most \(2c_0 n/t+o(n/t)\). Choose \(c_0,c_2\) small compared with the fixed expansion of K in units of \(1/t\). This forces a matching of size \(\Omega(n/t)\) as claimed.

On each of its links take one offer per station above the cutoff, resolving conflicts by discarding at most one of each pair. Keep exactly \(\max(1,\lfloor H/100\rfloor)\) if \(H>1000\), and one if \(H\le1000\). This fits since \(p\ge H/2\). The resulting \(\Omega(Hn/t)\) arms have disjoint open physical supports, distinct stations, and meet the chosen passages only at the indicated stations. Two different arms in one link will never be required on one cycle.

For each arm take its full menu V on its fixed projection and write \(b=\max V\). As in [receiver return §7](receiver_return.md#7-where-the-high-prices-are-paid), discard \(E(V)>C_3tL\). At most \(O(H)\) records per label have that property since any two on different matched links give the forbidden cycle by a short join. This costs \(O(qH)=o(Hn/t)\) records. On each retained arm the single-slot argument there gives one real slot e with
\[
           p_e\gtrsim b>A,\qquad
           E(A_e)^+/p_e=o(1),\qquad \min A_e/p_e=o(1).             \tag{3}
\]
If desired discard every matching link losing over half its records in this last operation, still leaving \(\Omega(n/t)\) links. These are **distinct** slots on all the arms. Thus the price and physical order lower bounds \(\Omega(n^2/t^2)\) hold under (1). The count without an upper price premise and the adverse count for rigid openings in [receiver return §8](receiver_return.md#8-no-upper-price-premise-for-a-large-edge-count) hold under (1) by precisely the same deletion proof applied to (3).

## 3. Three exits to pay for two distinct links

This step forces **few actual destination labels**. Keep the matching and the arm menus of §2 and let
\[
                   W=1+\max(0,\log_2(C_4 P_* H t^2/n)).
\]
There are \(O(W)\) dyadic ranges of b since \(A<b\le C tP_*\). Assume also
\[
                            t^5 L^4 W=o(Hn).                      \tag{4}
\]
This follows for all H under \(t^5 L^5=o(n)\), or from (1) alone if \(H\ge L\). At least \(\Omega(Hn/t)\) arms as in (3) can be kept with \(O(W)\) actual labels in total. In particular some one label and one range of b receive \(\Omega(Hn/(tW))\) arms, forcing that many different incidences at the label. As before the large slot can occur earlier on the path.

Fix one range \([s,2s)\) of b. With the notation of (2), the number of records per link is \(O(H)\). We claim that after deleting at most \(k-1\) labels from consideration in this range, there are at most
\[
                           C_k(Ht^3 L^2+qt)                       \tag{5}
\]
records left. Here k is a sufficiently large **fixed** integer. Suppose every deletion of this kind leaves more. We will take k different labels, each visited once via two different matched links on one simple physical cycle.

Start in K and make \(3k\) access buffers as in §1. At the current step prune K afresh off all buffers and all earlier closed links and connectors inside K. These exclusions total \(O_k(t^2 L^2)\), since every step below uses two closed links of size \(O(t)\) and paths of total length \(O(tL)\). The resulting expander I misses \(O_k(t^3 L^2)\) sites of K. At most this many members of the matching have their closed links touched, so the first term in (5) pays those losses. Delete the labels already selected. By the second term in (5) and the bound of \(O(H)\) per link, some actual label v has records on more than \(C_5t/H\) different intact closed links, with \(C_5\) as large a fixed constant as needed.

Use an initial list of these links stopping when the sum of their closed sizes first exceeds \(C_6t\), with \(C_6\) large. It exists because each link contains at least \(H/2\) sites, and the sum at stopping is \(O(t)\). Mark one record per link on this list. Use all vertices of the listed links as possible starts, keeping the full ordinary graph I. Use three unused buffers as sinks. Draw [the short tails](third_power.md#4-short-flows-to-the-selected-trees) from their distributions in K, missing all currently listed links, other buffers and earlier supports. The latter supports off buffers have only \(O_k(tL)\) sites, and all access probabilities are bounded as there. With any two ordinary deletions the giant of I misses \(O(t)\) sites. Thus some starting site reaches it by the choice of \(C_6\). For a loss among the tail sites or sinks the same argument still gives a connection. This proves vertex rank three with the tails and allows [the short flow bound](short_rank.md#1-the-rank-bound) at cost \(O(tL)\).

Trim each of the three disjoint paths at its **last** visit to any listed link, including its poles. From a closed link only its two poles can lead outside it in K, and the added tails miss the links. Each trimmed start is therefore a pole. No one link can supply all three starts. Keep two starts belonging to **different** links, with their paths to two different buffers. At each chosen pole follow the corresponding through passage up to its recorded station, then its actual arm to v. The two approaches are disjoint and meet only through the common label, which lies outside K. Neither direction of approach had to be prescribed. Store the two supports and release everything else, keeping all buffers reserved. This argument handles cut vertices in I without treating its whole graph as still 3-connected.

After k such choices join the used buffer contacts cyclically as in §1, avoiding all previous supports. Every path in K between the chosen poles is bare since they are anchors. Thus the physical cycle offers the \(2k\) independent arm menus and has remaining actual price \(O_k(tL)\). The maxima of the arm menus dominate this cost since \(s>A/2\). Their uniform margin, excess cardinality and unit step follow by the calculation in [receiver return §7](receiver_return.md#7-where-the-high-prices-are-paid). Uneven interpolation loses \(O(s)\) at each end with constant independent of k, whereas the summed maxima less twice the summed minima have margin \(\Omega(ks)\). This gives the forbidden dyadic, proving (5).

Sum (5) over the ranges. The losses are \(O(W(Ht^3 L^2+t^4 L^4))=o(Hn/t)\) by (1) and (4), using \(W=O(L)\). This proves the concentration and incidence claims.

The argument uses three starts to get two different physical arms at each repeated destination. It does not attempt to take three edges through the same destination. In a single growing maximizing opening, the necessary price demand and incidences remain compatible with a sufficiently large high-degree star. At insufficient expansion these estimates need not apply at all.

[Entrance checks](check_two_visits.py) and [receipt](check_two_visits.txt) compute the two-deletion giant test and full vertex flow separately, trim at the final link visits, and close actual paths from the selected two links through one label with all four arm choices. Some of the tested working graphs have cut vertices. The synthetic tests do not verify order minimality.
