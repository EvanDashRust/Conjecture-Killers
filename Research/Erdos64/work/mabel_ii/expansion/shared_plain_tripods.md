# A short first leg and two outside donor contacts suffice

2 January 2027 UTC. This extends [the one-price donor test](shared_plain_donors.md) to unbounded subpower prices when there is a second independent exit from the same short initial leg. Each actual connector is used at most once. We preserve both endpoint choices for one panel, without assuming an individual tripod supplies a unit difference. The small divisor comes from [the signed donor test](radial_ap_donors.md) on the **whole** menu of that panel.

## 1. Statement

Use the physical and arithmetic hypotheses of [the bounded-price donor theorem](shared_plain_donors.md#1-statement), and also [the signed crossing argument](radial_ap_donors.md#1-finite-statement). For fixed \(0<a,c\le1\), \(0<\sigma\le a/10\), and integer d at least one, some fixed \(\delta>0\) excludes the following as \(n\to\infty\).

* A simple cycle of length \(m\ge n^a\) has at least cm different sites x, each with a real tripod. The x leg to its branching vertex costs through d. The two further legs, disjoint after the branching vertex, cost through \(n^{o(1)}\) apiece and end at **different** actual sites on external donors.
* The donors are at most \(m n^{-\sigma}\) disjoint paths, possibly singletons, of total order at most \(m n^\delta\), missing the entire cycle. Each actual landing receives at most \(m n^{-\sigma}\) records.
* The tripods otherwise miss both the donors and the cycle. They are mutually disjoint except at possible common landing sites.

No price comparison between the ends of two different donor paths is used.

## 2. Through the first stop

Use the [first-stop calculation](shared_plain_donors.md#3-middle-positions-with-fixed-price-arms) with density \(c_0=c\), \(\zeta=c/100\), \(\rho=\zeta/10^6\), and \(g\ge\max(2000,2d,\lceil1000/\rho\rceil)\). Use its p, M, D, \(G_j\), block and multiplicity budgets throughout. Every record has one or two block labels, one per landing. Clear it at **either** hit block or at any hit in its full interior or its start by the added sites and by the protected reserve, as there. This costs at most the given per-block bound per hit and the ordinary single-start charges.

Suppose at least \(\zeta M\) intact starts survive the first stop. At each middle-position test call a position middle if at least one of its two labels occurs in both an earlier and a later subpanel within that panel. At such a position specify one witnessing label before the exclusion calculation. For each occurrence of a label use only the path from that start to that particular landing. A record with a second unused landing at a prohibited label can still use its path to an allowed one. These paths have price \(p^{o(1)}\).

Thus the same [two-turn test](shared_plain_donors.md#3-middle-positions-with-fixed-price-arms) applies at \(\rho M\) or more middle positions. The turning prices x,y in its identity may depend on the two individual legs chosen and the actual block distances. They cancel. Deleting \(p^{300000}\) labels removes only \(o(W_t)\) designated middle positions from a good panel. Each retained one still has the required two outside occurrences for its own allowed label. A reversal uses four different starts with two different block labels. Its arithmetic again gives the small positive divisor after taking two nearby qualifying inner tips in the same subpanel. Apply the [stabilized label argument](shared_plain_donors.md#2-a-bounded-divisor-in-the-labeled-integer-argument) and the same reserved residue correction.

After excluding fewer than \(\rho M\) middle positions per level, each label is present in at most \(p^{1001}\) final panels. This holds for both labels of each surviving tripod, since all records with **either** label in a middle subpanel were dropped. The remaining count is at least \(\zeta M/2\).

## 3. Two simultaneous label assignments per record

Use the two continuations with differences of opposite signs, now at the finer cap \(G_{20000}\). Each continuation still takes out \(O(M/p^{50})\) edges in total and adds \(O(p^{60001})\) edges by the same [tunable estimate](edit_target.md#1-a-tunable-edit), using exponent below \(\xi/2\) when \(p=M^\xi\). Retain the final panels that survive whole on **both** cycles, avoiding the reserved network and its contacts, also dropping records hit openly or at a donor block in either continuation. The losses total \(o(M)\) by the block cap and \(p^{60001}W_{100000}=o(M)\). The entire current panel is available for substitution, not just an ordered subsequence of its tips.

Assign each remaining label to one of its occupied final panels uniformly and independently. Keep a record only if both its labels are assigned to its own panel. The probability is at least \(p^{-2002}\), even better when there is only one label. Some choice therefore retains at least \(M/p^{2003}\) records. Within each assigned donor block cut further into subpaths of at most \(\lceil p^{5000}\rceil\) sites. Their total number over the panels is \(O(M/p^{4999})\).

In each panel use the **entire** graph consisting of the physical panel, its remaining tripods and the assigned shorter donor pieces actually touched by them. Let S be all prices between the ends of that panel in this graph, including the old price. Every simple path used in this test gives a legal replacement on either stop. It misses the complementary sites of those cycles and all other panels' open supports. Each panel's union has order \(O(W_{100000}p^{5000})\), since an individual start uses at most two pieces and tripod order \(p^{o(1)}\). The sum of these orders over the panels is at most \(M p^2\) eventually. Indeed the donor pieces are disjoint and the original count of starts is at most M.

If the difference gcd in S is zero or exceeds g, then \(2(S-S)\) avoids \([1,g]\). Apply [the donor count](radial_ap_donors.md#1-finite-statement) with one bin on this whole panel and all its assigned donor pieces. The test here already includes **all** prices in the specified graph, so the price cap there is harmless. The bin parameter there can be taken to be the entire order n. This gives at most \(10^4\) times one plus the number of donor pieces, with an absolute coefficient. All such bad panels together cost
\[
                 O(p^{101001}+M/p^{4999})=o(M/p^{2003})
\]
records. The use of the physical support at both tips in the **same** panel was needed just for this divisor test.

## 4. Enough different prices from one chosen leg per record

In the remaining good panels select either of the two landings in each tripod, using the initial leg followed by the corresponding continuation. Write \(a_i\le p^{o(1)}\) for its actual price. Use the larger of the classes above and through p arrivals at its **chosen physical site**. We claim summed excess cardinality of at least \(M/p^{8000}\) in the good panel menus.

If the first class is larger, keep starts separately on each panel spaced by more than four times the short arm bound, losing at most a factor \(p^{o(1)}\). Each physical destination is in just one panel. The number of destinations was at most the initial size of this class divided by p, hence negligible after the spacing. The signed maps \(i\mapsto i\pm a_i\) are injective there. Use [the signed star estimate](../../astra63/signed_star_count.md#1-statement) in each panel on just the chosen arms, without donor edges. The total excess then gives the claim.

Otherwise keep one per actual destination at a loss of at most p. In donor order group into fives within each assigned short piece. Omitting at most four per short piece leaves at least \(M/p^{2005}\) groups. Among a group ordered by start, choose a subsequence of three monotone in the landing order. For i,j,k the three single-turn changes satisfy
\[
  \Delta_{ij}+\Delta_{jk}-\Delta_{ik}=2a_j>0,\qquad
      \Delta_{ij}=a_i+a_j+|s_i-s_j|-(j-i),
\]
with \(s_i\) the landing coordinate. Thus one actual turn changes the price. Its full price is at most \(2p^{5000}\) eventually. Choose one per group. They are private, including distinct tips and disjoint donor segments. The [short-change theorem](../../astra63/short_path_changes.md#1-bounded-changes-at-distinct-positions) gives total excess at least \(M/p^{8000}\) even on this subgraph. The possibly unbounded \(a_j\) was used only to force a nonzero change, not to supply the constant divisor.

Retain one common difference divisor \(d_0\le g\) carrying aggregate excess \(K\ge M/(g p^{8000})\). Write W for summed width. Then \(K\le W\le M p^2\), and the endpoint losses for multiples of \(d_0\) satisfy
\[
          O_g(W_{100000}p^{5000}W/K)
                    =O_g(Mp^{-87998})=o(G_{20000}).
\]
Also \(G_{20000}=o(K)\). Thus the [two-direction sum and reserve](shared_plain_donors.md#4-two-final-stops-and-five-contacts) again give the forbidden dyadic on one of these individual cycles. This proves the first-stop claim. Apply [the density transfer](shared_plain_donors.md#5-returning-to-the-initial-density) with the same parameters. Clearing either hit block of a retained record costs at most the old bound per hit, and on the new cycle each assigned tripod has both landings still on unhit donor pieces. All larger insertions of this section belonged only to the two auxiliary continuations. This proves §1.

## 5. Long spans on a compact cycle

Suppose a genuine cycle C has \(m\ge n^a\) edges and its sites have ambient X-diameter \(n^{o(1)}\). Take different starts x and tripods as above, but with the two other contacts **on C**. All open parts are private and miss C. Other contacts can repeat, with at most \(m n^{-\sigma}\) arrivals at any one C site. For each fixed c there is a fixed \(\gamma>0\) such that fewer than cm starts have **both** later tips at circular distance at least \(m n^{-\gamma}\) from their own start. No price choice on a later leg is necessary.

Indeed take the cycle theorem at \(a/2,c/10,\sigma/4\), and then \(\gamma<\min(\delta,\sigma,a)/10\). Otherwise divide C into arcs of comparable lengths between \(m n^{-\gamma}/4\) and \(m n^{-\gamma}/2\). Some arc P has at least \(c|P|/2\) such starts strictly inside, using edge count for \(|P|\). Both later contacts for them lie off P on one external donor, the complementary open C arc.

Join the ends of P by a shortest X path of subpower price. Remove from the donor all sites on this path and discard every tripod with an interior or a landing hit. The loss in starts is at most \(n^{o(1)}(1+m n^{-\sigma})=o(|P|)\). Split P at all its visits to this return. The subpower many end sites lost cost \(o(|P|)\). Ignoring gaps below \(|P|n^{-\gamma}\) in length also costs \(o(|P|)\). One remaining gap of length l has at least \(cl/4\) surviving internal starts. It closes by the portion of the short X path between its two endpoints, with no intervening gap site on that path. This is one genuine simple cycle of length \(l+n^{o(1)}\). The external donor now has subpower many disjoint pieces of summed order at most m, and
\[
                 l\ge m n^{-2\gamma}/4,\qquad
                   m\le l n^\delta,\qquad
                      m n^{-\sigma}\le l n^{-\sigma/4}.
\]
The retained supports avoid this new cycle and the donors as required in §1, a contradiction. This proof does not extend the simultaneous privacy of the chosen initial legs to arbitrary intersections of their two continuations.

[Controls](shared_plain_tripods_check.py) and [receipt](shared_plain_tripods_check.txt) concern the two-label assignment, variable five-contact price identity and exponent comparisons.
