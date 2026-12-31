# A simultaneous fold on all short intervals across the private components

31 December 2026 UTC. A transfer for the multi-label alternative of [receiver price rank](receiver_price_rank.md). It applies to **all allowed arm prices**, without choosing a representative price at a label. There is no logarithmic cost per arm or per component in a group of arms. The cost on a source rail is paid by its own coordinates. We work under the same submacroscopic upper bound used in [the stopped linkage](macro_receiver_stopping.md).

## 1. An elementary gluing statement

In a simple dyadic-free physical graph of order strictly below N let P be a simple path of at most \(C M\) edges. Fix a bounded set T of actual sites, some possibly on P. At distinct positions \(x_i\in P-T\) take rooted systems \(G_i\) including \(x_i\) and some labels of T. These systems have no edges of P or edges joining two T sites, meet P only at their root and possibly at labels, and meet one another only at labels. A root cannot occur in another system. There is no degree condition. Assume

* every simple path in \(G_i\) from \(x_i\) to a label with no other T visit has price at most B,
* every simple path in \(G_i\) joining two **different** labels without intermediate T visits, possibly through \(x_i\), has price at most \(2B\).

Here \(B=o(M)\), possibly bounded, and a missing bound on an empty class is vacuous. Use unit lengths. Let \(L=o(M)\) be **any** positive upper bound on the source intervals to be tested. After deleting
\[
                    O_{|T|}(B+L+1)                               \tag{1}
\]
systems, every interval J of P of length at most L containing a surviving root avoids T. Moreover taking J with all surviving rooted systems at sites of J, and identifying just their T ends to **one** vertex, gives a simple dyadic-free comparison. This holds simultaneously for all such intervals. Arbitrary subgraphs retaining the indicated placement and incidences may be tested too. No assertion is made about a joint fold over the entire P when its length is of order M.


## 2. Internal and external openings

First omit every root within distance L of a label on P, costing \(O_{|T|}(L+1)\) positions. A loop at the merger is impossible by the assumption on edges between T sites. In a single rooted system, a duplicate after identification would give a path of price two between different original labels. A new dyadic must use the merged site and opens to a real path between different labels, with no other visits to T. These paths may pass through \(x_i\). For a fixed power and a fixed unordered pair of labels, there cannot be two such witnesses from different systems: their open parts are disjoint, so together they give a cycle at twice the power, at least four. Thus
\[
                       O\bigl(|T|^2\log(2+B)\bigr)
\]
whole systems can fail internally. Discard them.

For the remaining cross-system tests work on P with the labels removed. Take any two different positions at distance at most L on a common piece, their rail segment and any two paths to T in the designated rooted systems without other T visits. If the total cost is a power S then \(S\le2B+L\) and \(S\ge4\). Their actual labels must be different, else the physical cycle already contradicts the hypothesis. This is now a real price-S path between different labels with the entire open path off T. At any one S take a maximal disjoint family of the **closed rail intervals** of these tests from all pieces. Each unordered pair of labels occurs at most once by doubling, since the whole open witnesses are private on disjoint closed intervals. Consequently there are at most \(\binom{|T|}{2}\) such intervals.

Remove every root in or within S of one of these intervals, costing \(O_{|T|}(S)\) positions at that power. Maximality eliminates every test at this S, since its interval has length at most S. The sum of the dyadic powers through \(2B+L\) is at most \(4B+2L\). Take the union of deletions at all powers. This proves the cost (1).


Conversely in a proposed interval J, opening any new dyadic at the merged site, or undoing a duplicate, gives one of the tests just charged. Indeed a path between label ends with no internal label is either in one system or uses two systems and their intervening P interval. It cannot visit a third system internally since that would require revisiting its unique root. All actual internal cycles were absent. The identified graph has no more vertices than the corresponding real subgraph, so is still strictly below the one-defect comparison order. Fresh use of any stronger order hypothesis, if required elsewhere, is **not** inferred from this construction.

## 3. Application to whole private W's, not just the tested arms

Use the original source flank of the stopping linkage. Use the fixed physical coordinates from retained bins and the actual choices from [distant price receivers §5](distant_price_receiver.md#5-from-mass-to-a-single-common-label). Thus its total length is \(O(M)\). In a list as in [the incidence alternatives](receiver_price_rank.md#1-a-strengthened-alternative), W's are different with assigned fresh starts \(x_i\) on this flank. The bounded set T is disjoint from the starts. Every \(b_{W_i}\), the largest proper price between any two actual original contacts, satisfies \(b_{W_i}=o(M)\) uniformly. Use \(B=\max_i b_{W_i}\).

For \(G_i\) take the original physical W including its internal slots and all actual incidences to just \(x_i\) and members of T. **Omit** all other original contacts with their incident slots. These graphs are private off their designated ends. A simple \(x_i\)-to-T passage with no other T contact is proper in W. A T-to-T passage can visit \(x_i\) at most once, so has at most two proper pieces. This checks both bounds, with no comparison of the different W scales and no issue at highly repeated labels. Thus §1 applies.

In particular take an actual proper \(x_i,u_i\) passage in W with \(u_i\notin T\) and its chosen three-contact pieces as in alternative 3. Drop the final site \(u_i\) and the final edge from this rail (or the entire last slot when retaining just the part through its last logical contact). This leaves an initial physical segment starting at \(x_i\), with all indicated internal sites available. It has no repeated label and, with all the chosen pieces at once, is a subgraph of \(G_i\). For the whole-slot version every indicated joint is a logical site, so dropping the last slot retains its inner pole. Exactly the same statement holds for selected direct nonbare slots in alternative 2.


## 4. The real prices at a folded station

For a three-contact piece at a joint v and two T labels, keep only that piece, its three actual ends and its incident edges. After identifying its two label ends, the terminal price set from v to the new site is precisely the **union** of the two original proper menus from v. A terminal path stops at its first new-site hit, so opens to just one actual destination. Conversely each original proper passage gives that terminal price. The full internal-star and successful-fold hypotheses give a genuine serial chain, with at most one more ordinary join than its number of raw terms, after allowing a leaf lead at v. Indeed the merged vertex has degree exactly two, v has one or two incidences, a component hanging at an internal joint would violate the strict one-defect comparison after pruning a possible leaf, and the [ordinary chain argument](general_pole_geometry.md#physical-bodies-and-decomposition) applies. If p is the whole proper maximum of the three-contact piece, this arm has maximum at least \(p/2\), by reaching a longest passage from v at a first internal hit when required. All physical vertices except the poles are still distinct **within** the individual folded chain. On testing disjoint chains these interiors are private.

Consequently [the internal-scale estimate](fan_internal_scale.md#1-statement) applies in a single surviving W with n in that estimate taken to be \(d_T(x_i)\). Its rail length is at most this parameter, and all arms in question have maximum at least a fixed fraction of it. The assertion includes a linear sublist of these branches **in every such W**, by the same statement applied to an arbitrary sequence of single W's. In this usage the folded raw derivations are those of the individual chains, not of a supposed original slot at the contracted label. In particular their large bare circuit witnesses charge distinct original physical interiors, up to dropping v and the merged terminal. One obtains a lower physical order bound \(\Omega(\sum_i d_T(x_i)^2)\) on a linear collection in this alternative. In choosing the collection one can discard the \(o(M)\) systems charged in (1). The single-W estimate needs only the internal failures of §2 to be discarded.


## 5. Regeneration of genuine width failures in the different-label case

Apply the preceding sections in [the three-contact alternative](receiver_price_rank.md#1-a-strengthened-alternative). Use notation \(d_i=d_T(x_i)\), taking a linear list with \(d_i\to\infty\) uniformly; each internal rail after its last contact removal has length at most \(d_i\). There are at least \(\eta d_i\) actual joint sites before that removal. The terminal scale of the corresponding folded arm is \(F=w+D\) in the notation of [fan width regeneration](fan_width_regeneration.md#1-a-scale-sensitive-serial-bound), where w is now its own interval width. We prove that on a linear list of these W, at a fixed positive fraction of the \(d_i\) joints,
\[
                       D\ge\delta d_i,\qquad F=o(M),\qquad
                                w=o(D)                            \tag{2}
\]
uniformly for some fixed \(\delta>0\). These imply an aggregate lower bound \(\omega(\sum_i d_i^2)\) for the open physical volume on this list. The new width failures can lie in genuinely **folded** bodies rather than in the original derivation.

Here are the scale checks for using the cross-path spacing part of that result. In §3 take \(L=\lceil\sqrt{M(B+1)}\rceil\), so that \(B=o(L)\) and \(L=o(M)\). Each arm in §4 has maximum at most B by using the whole initial segment from \(x_i\) to its joint and then the terminal passage. It is an actual proper choice to **one** of the two labels and the prefix and this passage are private off the joint. Every constituent raw has terminal maximum at most B by fixing the other terms; every internal logical circumference of the raw is at most twice its maximum by two disjoint approaches to a cycle in a whole ordinary body. Thus
\[
                                F\le3B.
\]
Use the cap of §4 first, keeping at least \(\eta d_i/2\) joints on each surviving rail with \(D\ge\delta d_i\).


For any fixed \(\epsilon>0\) consider arms with \(w\ge\epsilon F\) among those retained. At a dyadic scale \(S\le F<2S\), stations on a common private rail are separated by at least \(c_\epsilon S\), by [the two-arm inequality](fan_width_regeneration.md#1-a-scale-sensitive-serial-bound) in the single-system fold. There are \(O_{\epsilon,\delta}(1)\) such stations on that rail, since its length is at most \(d_i\le 2S/\delta\). For each i the scales with \(S\le 4d_i/c_\epsilon\) cost just a bounded total, since \(S\ge\delta d_i/2\). This gives \(O_{\epsilon,\delta}(M)\) over the list.

For larger scales on a given rail there is at most one such station per scale and the prefix to it has length below \(c_\epsilon S/4\). Partition the vertices of the common source rail into \(O(1+M/L)\) consecutive intervals of diameter at most L. Whenever one contains two such bases at the same scale, the folded comparison of §1 on that interval permits both arms simultaneously. Use as connecting path their two private prefixes and the intervening original rail gap. By the same two-arm inequality, the gap must exceed \(c_\epsilon S/2\). This holds even if the two tested prices open at different actual T vertices. All these occurrences cost
\[
             O_\epsilon(1+M/L+M/S)=O_\epsilon(M/S)
\]
at the scale, as \(S\le 3B=o(L)\). Summing over dyadic S gives \(O_\epsilon(M)\). For each fixed \(\epsilon\) only \(o(M)\) private rails can lose \(\eta d_i/4\) such arms, since the minimum \(d_i\) diverges. A sufficiently slow diagonal choice \(\epsilon\to0\) proves (2).


Choose an actual constituent raw attaining D in each such chain. Its own maximum logical circumference \(M'\) over its derivation satisfies \(D\le M'=O(D)\) by [cardinality pricing](cardinality_prices.md), and its terminal interval width is at most w by fixing all other terms. By [the superlinear degree theorem](repeated_receiver_degree.md) this raw contains an opening of maximum logical degree \(\omega(M')\). This is uniform by applying the theorem to any contrary sequence of selected raw bodies, each below N. Every logical site in such an opening corresponds to an actual distinct vertex inside that arm. Exclude the two arm ends from any charge back to the original physical graph. On summing over the \(\Omega(d_i)\) arms at i the resulting lower bound on their total open order is \(\omega(\sum_i d_i^2)\).

The conclusion applies to both alternatives 2 and 3 without needing a common actual label at their far ends, since the argument of §4 is automatic for an ordinary direct slot. It is a regeneration at sublinear diverging scales. It does not prove indefinite descent within a fixed graph or an upper bound on the physical order.

[Control](check_folded_receiver_clusters.py) and [receipt](check_folded_receiver_clusters.txt) check the local gluing logic and the spacing count on small finite inputs. They do not certify the asymptotic estimates.
