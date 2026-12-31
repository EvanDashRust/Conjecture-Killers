# Adaptive folding through every remaining path contact

31 December 2026 UTC. This removes the exception for cycles through local contacts in [Vivian 617 §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/31b58f16/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-617.md). There is a loss in the exponent of the price cutoff. The sparse labels can be chosen in **at most four nested lists**, one list specified for each surviving component. The argument does not demand bounded multiplicity at a local contact.

## 1. A finite selection lemma

Let G be finite simple dyadic-free of order at most the one-defect minimum N. Let D be a set of vertices, with \(K_0\subset D\) a distinguished set of size s. Take connected, pairwise disjoint open interiors W outside D. Retain their edges to D and no edges inside D. Each W has at most r distinct contacts in \(D-K_0\), one of them its assigned \(x_W\). These assigned sites are all different. They may occur as other components' contacts. Fix \(H\ge2\), \(l=\lfloor\log_2 H\rfloor\).

There is a sequence \(K_0\subseteq K_1\subseteq\cdots\subseteq K_{r-1}\) in D, with
\[
                     |K_j|\le s(1+2rl)^j.
\]
Apart from at most \(s(1+2rl)^r\) components, every W has an index j for which \(x_W\notin K_j\) and the following holds.

Identify its contacts in \(K_j\) to one vertex z, retaining all other contacts separately, with all edges to W. Omit z if there is no such contact. The result is simple, and it has **no dyadic cycle of length at most H**, even through the remaining contacts.

Equivalently, there is no path of power length from 2 through H between different \(K_j\) contacts with interior in W **and its unmerged contacts**, in the graph without edges among contacts. It is essential that selecting j for one component does not oblige us to select the final index for all of them.

### Proof

At each stage j use only unresolved components. Set \(K=K_j\). Components for which the fold is safe are recorded and never used again. In every unsafe component choose one witness of the indicated sort. A duplicate gives a length-two path. A new dyadic must visit z and opens to different original labels, since the graph was dyadic-free. A path as indicated conversely gives a duplicate or a new cycle.

Take a maximal set of selected witnesses with disjoint interiors. At each price the graph projecting them between their K ends has no parallel pair and no dyadic cycle. Indeed duplication doubles a power, and a projected dyadic multiplies that power by a power of two, on actual disjoint open supports. Its order is below N when a witness exists, since its sites lie outside the nonempty W. It is 2-degenerate by the one-defect comparison on every subgraph. Thus the maximal set has size at most \(2l|K|\) over all prices.

Discard its components. Adjoin to K the local contacts used internally by its witnesses, giving the next set of size at most \((1+2rl)|K|\). Discard remaining components whose assigned site was added. This last cost is at most the number of added labels. Every other unresolved component has just lost at least one local contact, since its selected witness met that of the maximal set internally, and the open interiors W were disjoint. This also covers a selected witness using no local contact, which could not have remained unselected in the maximal disjoint set.

At stage \(r-1\) the only possible remaining local contact is the assigned one. All its witnesses now have disjoint interiors, so this last stage needs no enlargement. For the bound on total losses put \(a=1+2rl\). For \(r=1\) it is immediate. Otherwise the total is at most
\[
        s\left(2l\sum_{j=0}^{r-1}a^j+a^{r-1}-1\right)
        =s\left((a^r-1)/r+a^{r-1}-1\right)\le s a^r .
\]
This proves the lemma.

## 2. Application in both measured-path regimes

Use the actual component families in [common receiver pressure](common_receiver_pressure.md) and [short hub pressure](short_hub_pressure.md), under a sublinear width failure in the lowest large opening. It suffices that one slot has maximum at least \(D_{\rm bare}-o(M)\) and the other is macroscopic. Here \(D_{\rm bare}\) is the maximum bare circuit count. Use the real path contacts and y for D of §1. In the long measured case the path may contain the marker formally. **No path edge at all** is needed in the comparisons of §1.

Write \(k_*\) for the length count k in the long case, the sum of the local counts in the short case. Thus \(k_*=o(M)\). On a family of \(\Omega(M)\) different components W with distinct designated x, take \(K_0=S\cup\{y\}\), where S is the union of the five-foot selections in those arguments. We can enlarge it by \(O(k_*)\) contacts as follows.

* In the long case remove records with a local proper power whose tips straddle the marker, when used. At this cut all such records containing a power with a designated tip or an attached third leg cost \(O(k_*)\) by [the one-cut argument](linear_terminal_unbounded.md#3-a-cut-and-a-divisor-for-the-wide-records). The two test rails are real. In each real portion take a maximal selection of proper powers with disjoint tips from different W. These cost \(O(k_*)\) by [power matching](power_matching.md), with the rest of the measured path fixed.
* In the short case the retained records are wholly within their bins. Repeat the matching calculation in every bin, summing the counts. All comparisons lie inside that bin system, with no need to connect other bins by variable turns.

Add the tips of these selections to \(K_0\), dropping the selected records and those assigned at a label now in \(K_0\). There is no proper power between two different remaining local contacts of any surviving W. This remains true with further enlargements. The matching argument here is optional for the main application, but useful for the mixed comparison in §4.

Pass to the physical interiors, including their incident open slot portions with all exterior poles removed, as in [the incidence proof](common_receiver_pressure.md#4-the-incidence-charge). These are connected, have full degrees counting their contacts, and have no mutual intersection. Exclude components containing an end of the omitted marker. The counted path contacts are logical sites, since the open interior of a used slot has no incidence to such an outside component. These W have at most four local feet. Their number of neighbors of \(K_0\) tends uniformly to infinity in the stated family, and their maximum proper path price between P feet tends uniformly to infinity as well.

Put \(R=M/(k_*+1)\). For a sufficiently small absolute or family-dependent \(\eta>0\), use
\[
                    H=2^{\lfloor\eta R^{1/4}\rfloor}.
\]
Section 1 with \(r=4\) loses \(O((k_*+1)(1+8\lfloor\log_2 H\rfloor)^4)\) components. The coefficient of M in this bound can be made arbitrarily small. At least a linear family remains. Alternatively using \(\log_2 H=o(R^{1/4})\) growing arbitrarily slowly loses only \(o(M)\) components. The union of all four lists has size \(O((k_*+1)(1+\log_2 H)^3)=o(M)\). For each retained W write K for **its own** list and U for its remaining local feet. The assigned x still lies in U. Site z has degree at least three. Indeed each of the many distinct logical neighbors of the initial sparse set contributes an incidence, and duplicates at the new vertex have been excluded.

## 3. A long path or a dense menu to the sparse set

For each surviving component let b be the largest true price of **any** proper path between distinct contacts of W, before identification, allowing both contacts in K. There is a dichotomy on a linear subfamily.

1. Each has a proper path of price \(b>H/5\). In fact from every assigned entrance x there is a proper path to a contact of price at least \(b/2\), by first hit on a longest proper passage from inside W. In particular the disjoint open interiors have total order \(\Omega(M\,2^{\lfloor\eta R^{1/4}\rfloor})\).
2. In each component at least two of its unmerged local feet have degree one or two in the retained graph. The **union of actual proper prices from x to K through W** has cardinality \(\Omega(b)\). Its maximum is between a fixed fraction of b and b. These are distinct lengths even if several destinations give the same price. No one specified destination has been asserted to carry a positive fraction.

For the second outcome assume \(5b\le H\). Every dyadic of the folded graph would use z, and would open to a path through W with at most four intermediate local contacts. Split this path at those contacts. The at most five pieces are proper paths between distinct genuine contacts, so the total is at most \(5b\), impossible. Thus the entire fold is dyadic-free. This is also true, without any path bound, if §1 was applied up to a ceiling on all actual path lengths.

The folded graph has order strictly below N. Its internal vertices and z are full. If all but possibly one member of U were full, prune the exceptional site if a leaf, losing at most one incidence at a full site. A nonempty one-defect graph would remain, impossible. This proves the first assertion about U.

Now take W as interior, and \(U\cup\{z\}\) as at most five contacts, in the [prescribed entrance count](proper_terminal_count.md). Its maximum proper price \(b'\) satisfies
\[
                              b/2\le b'\le b .
\]
Indeed all proper passages using x and one other actual contact survive, with at most the last site renamed. This supplies the lower bound by the first-hit observation. A proper passage of the folded graph visits z only as an end and always unfolds to an actual passage, giving the upper bound. Hence at some one contact other than x there are \(\Omega(b)\) different prices from x. The constants are uniform and b tends to infinity.

If such a contact belongs to U, the resulting dense menus are proper returns to the measured path, from distinct x and with private interiors. The [bounded-divisor rail argument](one_deletion_fan.md#2-two-counting-tools) of [Vivian 617 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/31b58f16/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-617.md) charges these components to \(O(k_*)\), summing within bins in the short regime. The formal edge is allowed only in counting measured lengths. Otherwise the contact is z and every length unfolds to a true x-to-K price, as claimed. This latter conclusion retains the dense price count even if an unbounded number of K labels were originally needed and deleting them cost many internal degrees.

By [the arm access consequence](arm_access_consequences.md#1-uniformly-small-nonbare-bills), after \(o(M)\) further deletions the nonbare cost on every proper arm through the selected W is \(o(M)\). In the short regime use the real path L. In the long regime partition assigned x according to the at most two real portions of L, protecting both if there was a formal edge. Access to a large slot is obtained from the assigned foot through just its W. The argument therefore applies also to an arm between two labels on different portions. The logical steps on any such path are \(O(M)\) by [width rank](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw). In particular \(b=O(M)\), and \(R\gg\log^4(2M)\) with diverging ratio excludes outcome 1. There is no such rate assumption for the dichotomy.

## 4. A simultaneous power test when the number of local feet drops to two

In outcome 2 merge all U to a second site v, keeping z. No duplicate at v is possible, by the local power-two exclusion of §2. Both new contacts are at least bivalent, z full. The order comparison forces a dyadic. It visits v since the first fold was safe. It visits z since a dyadic missing z would either be old or give a proper power between different local feet. Thus there are two internally disjoint proper paths between K and U whose prices sum to a dyadic. Their U ends are distinct, since otherwise the dyadic was present after the first fold alone. Their K ends may agree. This conclusion holds for **all** sizes of U in outcome 2. It does not identify the two ends in the original graph.

If \(U=\{x,u\}\), both have degree at most two. Merge x with z alone, deleting u first if it is a leaf. A duplicate gives a price-two arm. Otherwise the merged site is full, and there is at most one bivalent, either u or the site losing the edge to its deleted leaf. A forced dyadic yields an actual power path from x to K through W, possibly also visiting u when u was bivalent and kept. The symmetric statement holds for u. Only when the other contact was deleted or avoided may this be called a proper arm through W. The two tests need not be simultaneous.

The [finite checks](check_adaptive_folds.py) and [receipt](check_adaptive_folds.txt) exercise the iterative selection on overlapping local contacts, the loss formula and the price of unfolding across the two sets. They do not verify the upstream path and minimality results. These reductions still leave the long-component alternative and the distribution of actual payments over the sparse set.
