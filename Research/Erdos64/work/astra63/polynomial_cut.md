# Polynomial payment for an arbitrary physical circumference cut

30 December 2026 UTC. This is a written argument using the physical comparisons cited below. The two ingredients are a local bound on a **common** modulus, and an entropy count that stops at the spacing of the observations. Waiting for the period of one possibly large individual change is unnecessary.

## Statement

Use N for the minimum order of a nonempty dyadic-free finite simple graph of minimum degree two or more with at most one bivalent. Allow infinity. Dyadics start at four for cycles. A power on a spoke can also be one or two.

In the setting of [physical chain pricing](physical_chain_prices.md#statement-on-actual-paths), take a dyadic-free G of order at most N. Let H be a set of h vertices containing every site of degree less than three. Every cycle of \(G-H\) has length below \(L\ge4\). In each of f different components of \(G-H\) take two distinct connected terminals with true longest path of length \(r_i\) there. Let J bound the number of possible powers among physical path lengths in G. There are absolute constants \(\eta,C>0\) and actual terminal intervals \([l_i,u_i]\) in those same components with

\[
              \sum_i(2l_i-u_i+\eta r_i)_+
                          \le C L^C(f+h J).                  \tag{1}
\]

Thus the error is **polynomial in L**, with no degree or raw-menu condition. In the [off-cut path theorem](cut_path_bound.md), also assuming G 2-connected and \(h\ge1\), any k disjoint simple paths in \(G-H\), including singletons, cover at most

\[
                              C L^C(h+k)                    \tag{2}
\]

sites. This applies to an arbitrary transversal of the long cycles after adding the original deficient sites. Exponents here have not been optimized or evaluated. The order of a branching population off those paths need not be polynomially bounded by the argument.

## 1. A whole window folded at once

In a selected component retain the block chain between its two terminals. A link is a bridge or a 2-connected block, traversed between its two chain ports. Put \(P=L^2\). A simple path inside one block has length at most P by the elementary 2-connected path bound. Chain lengths for bookkeeping are sums of **maximum** through lengths of its links. In particular a longest path has that length. At a joint or link site bivalent in the chain, except the outer terminals, use a direct incidence to H or one hanging component with all its incidences to the joint and H. Such a component must see H. Otherwise restoring the joint and pruning a leaf if needed gives a smaller one-defect comparison. We can omit a whole short chain at cost \(O(P)\) per component, so at any such test there are chain sites missing. A hanging component meets the chain just at the given joint by the block tree. These decorations at different sites are private off H.

Consider a consecutive *window* of whole links of length between W and \(2W\), with \(W\gg P\) fixed below. Retain just the decorations at its **internal** bivalents. Fold every encountered H end to the same new vertex z. Take windows in order greedily, closing each at the first link reaching W since the last cut. Charge any unfinished tail and the first window at \(O(W)\) per component. Thus all comparisons on a remaining window, including when only one label occurs, have order strictly below N. If there are no labels used, omit z. On a failure of simplicity or dyadic avoidance a true opening of power length at least two runs between distinct H sites with no internal H visit. A duplicate gives two, and a new simple dyadic must open at the identification. Distinct such windows in alternating positions and in different components have disjoint supports outside H. At one price the actual openings project to a simple dyadic-free graph on H, since a repeated pair closes twice the power and a simple dyadic lifts with that multiplier. This projection has at most \(2h\) edges by the comparison below N applied to its subgraphs. Thus failures cost \(O(hJ)\) windows.

In a successful window all degrees except possibly those of its two ends and z are full. Every chosen decoration gives a genuine power spoke to z by the one-contact comparison in [two directions](two_direction.md#two-local-comparisons). This permits one incidence at each end. Its open interior has circumference below L. If a proposed off-route spoke to z uses a prefix of length at most P inside a link before entering its decoration and has power price greater than K, \(K\ge C_0P\), the [terminal omission estimate](terminal_omission.md) gives an interval of signed cost at most \(-cK\) with an absolute \(c>0\) after the same prefix. Indeed the decoration's own longest price exceeds \(K-P\) and the loss is \(O(L\log(2L)+P)\). Take \(C_0\) sufficiently large. The new choices miss the reference route except at their own base, provided the prefix did so and the decoration is off that route as required. Two such spokes with private supports and bases at distance at most \(cK\) on one route close an interval of cycles through z with negative signed cost. Its lower end is at least three, so this is impossible.

## 2. Long congruent runs have small modulus

Take any consecutive subchain of the successful window. Suppose all its through prices are congruent modulo \(b\ge200\), including the exact case. We claim its chain length is \(O(P^2)\). This uses the [long folded path](long_folded_path.md) argument with the whole subchain viewed as a **single** two-pole network. There is no multiple-of-\(b/\gcd(b,2)\) hypothesis on the total price or on the prices of the successive links. We give the changes and order tests explicitly.

Write \(g=b/\gcd(b,2)\ge100\). Use the reduced series, parallel and rigid decomposition at the outside pole edge. Every subpiece has congruent prices by substitution. Each nonpath subpiece has at least three bare internal bivalents by [the two-spare step](fixed_two_spare_step.md) on a nonbridge block. Their private decorations restore at least three incidences at z. Therefore neither pole has bare degree more than two in the subpiece.
 Otherwise retain that piece and its internal decorations, pruning the other pole if a leaf. This contradicts the one-defect test. Parallel nodes consequently have two branches each with one incidence at either end. These are subgraphs of the successful fold, with strict order slack and no size test involving a multiple of the whole window.

Choose a route recursively. Use every series link. In parallel choose a branch of larger maximum, breaking ties arbitrarily. At a rigid node use the [ordered bands](interior_weights.md), entering and leaving at distinct sites of each band and joining them by a simple internal path. Each band has two exits with distinct ends there, so the choices can proceed in order. At least one internal band link is used per band. Such a link has true chosen price zero modulo g. If the resulting path has length t, excuse the following positions from supplying a spoke.

* Excuse the two end sites of the entire subchain. No other price is paid simply because a site is a joint between successive links.
* At each rigid node excuse all visited skeleton sites including the two poles. With j internal band links used these cost at most \(4j\), charging each such link interval.
* At a parallel node with unused branch a bare path of one or two edges, excuse both poles and charge the chosen interval. Its price has residue 1 or 2 modulo g and is at least g. Indeed if the chosen route also had that short price we would have a duplicate or a square.

In each of the three residue classes \(0,1,2\) the charged intervals are laminar, with strict containment when nested. This follows from the partition at series or rigid nodes and the absence of successive parallel nodes on the reduced decomposition. In the possible equality of a band link interval and the interval selected at a parallel opening of that link the residues differ. A leaf or a node with one child in each laminar family consumes at least g edges not in its child. Branchings are at most the number of leaves. Consequently there are at most \(2t/g\) intervals per class and at most \(2+16t/g\) excused sites.

At a remaining bare bivalent use its decoration. At any other remaining site an unused incidence must come from an unchosen parallel branch at this pole. Trace the incidence in the decomposition to the first unused part. A rigid choice was already excused. That branch has at least two internal decoration incidences at z, either from its at least two path interiors or from the nonpath test. Delete its opposite pole and merge its near pole with z with the internal decorations present. A duplicate gives a spoke of length two. Otherwise the merged degree is at least three and at most the single old neighbor of the far pole can be bivalent, so a forced dyadic opens into a power spoke. It avoids the rest of the chosen path and has a prefix of at most P edges in **one original nonbridge block** before its last decoration. In fact a parallel decision lies inside such a block. All these supports are private off z with the possible exception of a matching of pairs using the same unchosen branch at opposite ends. The inner decisions are inside the chosen part of each outer decision.

Take K a power in \([C_0P,2C_0P]\). Of the spokes costing more than K one can keep at least half with no matching conflict. By §1 their starts are separated by more than \(cK\), so all the large spokes number \(O(1+t/K)\). For the m remaining small spokes write the two images
\[
                               i+a_i,\qquad i-a_i+4K
\]
at position i and power price \(a_i\). An equal-sign collision closes at twice the larger price, and an opposite-sign collision closes at \(4K\), unless the two positions are a matching exception. Each matched pair loses at most one image, because the two lists at a position have different entries and different positions have different midpoints. Hence
\[
                 \tfrac32m\le t+4K,\qquad
                 m\ge t-1-16t/g-O(1+t/K).
\]
Enlarge the absolute \(C_0\) to conclude \(t=O(P)\). Each original link was traversed for at least one edge, even though its maximum may not have been chosen. Its maximum is at most P. This proves the \(O(P^2)\) claim.

## 3. A bounded step in each sufficiently long group of links

In a successful window partition the links into packets by the same greedy rule with threshold \(B=C_1 P^5\), taking \(C_1\) a sufficiently large integer. Each complete packet has chain length between B and \(2B\). Inside one such packet call a positive through-length difference of a link *rare* when it occurs on fewer than \(4P\) different links there. Disregard every link offering any rare difference. There are fewer than \(4P^2\) such links, since differences are at most P.

Let a be the gcd of **all** positive differences on the remaining links. There must be some, and \(1\le a<200\). Otherwise the at most \(1+4P^2\) consecutive stretches of remaining links each satisfy §2, using 200 in the exact case. Their total chain length plus the disregarded links is \(O(P^4)\), impossible.

Inside the **original** packet there is a pair of through routes differing by exactly a. To see this fix any remaining positive difference b. Modulo b, nonnegative sums of remaining differences reach the subgroup they generate, including a. A shortest walk from zero to a needs at most \(b-1\) terms. Write its sum as \(a+jb\), where \(-1\le j\le P\). This gives a signed representation of a with at most \(2P\) terms. Each required difference occurs on at least \(4P\) distinct links of the original packet. Greedily assign separate links for all terms. On each use its two actual through prices in the order prescribed by the sign, fixing all other links identically. Disregarded links may be used in this realization. No assertion about jointly available changes within a single link is needed.

Call a packet marked if it contains either a nonbridge link with an internal bivalent or two consecutive bridges. It then has an alternative reference transit with a power spoke to z of price c satisfying
\[
                          2^{\nu_2(a)}\mid 2c .              \tag{3}
\]
For \(4\nmid a\) use any indicated bivalent with its decoration, choosing a route through it. For \(4\mid a\) a remaining varying link must have an internal bivalent. Indeed a nonbridge with only its two ports allowed below degree three is an ordinary body by the comparison below N and has a [unit change](unit_passage.md). On the varying link use [the varying-slot test](nonbare_path.md#what-a-varying-slot-must-offer), including its one-apex-incidence provision. The minimum valuation of a difference there is at least \(\nu_2(a)\). The spoke can start at a link port and its prefix before reaching a private decoration stays in this one block. All comparisons occur in the successful window or on smaller tests as in [physical chain pricing](physical_chain_prices.md#at-a-block-of-a-prescribed-chain). We use **either** the two transits giving a change **or** this armed transit at a packet, never both in the same passage.

## 4. Integer selection down to the observation spacing

Here is the necessary variant of [Vivian 439 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/39845d65/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-439.md). Take integer marks \(0=F_1<\cdots<F_m=R\) at spacing at least \(B\ge1\), with \(m\ge\rho R/B\) for fixed \(0<\rho\le1\). Suppose a fixed integer \(1\le a<200\) and corrections \(|c_{ij}|\le U=C_2 B\) give all lengths
\[
                 F_j-F_i+c_{ij}+a u,\qquad 0\le u\le j-i,
                    \quad i<j .                             \tag{4}
\]
Assume all these lengths have a single common residue modulo a, attained by arbitrarily large powers of two. If they avoid all dyadics, then \(R\le (2B)^{O_{\rho,C_2}(1)}\).

Take R large compared to B and the first power \(T>R\). On \([0,T)\) use half-open dyadic partitions down to length \(B_0=2^{\lfloor\log_2 B\rfloor}\). At most one mark sits in a bottom interval. Hence the total increase of the relative entropy of the mark distribution from uniform, over all refinements, is
\[
                      \log(T/(m B_0))\le\log(4/\rho).
\]
Only this truncated partition is used.

Take an eligible dyadic D with
\[
                2^{14}(U+B)B/\rho\le D,\qquad 16D\le T .
\]
Take U integral by rounding \(C_2\) up. Let \(b=\lceil\log_2(1024 B/\rho)\rceil\). Inside each parent of length \(16D\) consider children of length \(S=D/2^b\ge B_0\). Parents with fewer than \(\rho D/B\) marks together have less than \(m/8\) marks. In another parent with p marks, suppose their distribution over children has total variation at most \(1/1024\) from uniform. Translate each source child in the first \(14D\) positions right by \(\lfloor(D-U)/S\rfloor-1\) children. Some occupied source has an occupied target. Indeed the empty children have uniform mass at most \(1/1024\), and the translation is injective with targets still in the parent.

Take any marks i,j in these two children. Their gap belongs to \((D-U-3S,D-U]\). The intervening complete children cover at least \(D/4\) sites, so \(j-i\ge15p/1024\ge15\rho D/(1024B)\). The shortfall after the correction is nonnegative and at most \(2U+3S\le5\rho D/(1024B)\). Congruence and (4) attain D, impossible.

Consequently each such D charges a positive absolute increase in entropy across \(b+4\) levels. Indeed the increase is conditional relative entropy averaged by the parent mark masses, at least twice the corresponding average squared total variation as in Vivian 439. More than \(7/8\) of the mass has discrepancy greater than \(1/1024\). A level is charged at most \(b+4\) times. Thus there are only \(O((b+4)\log(4/\rho))\) eligible exponents in the range. On the odd part of a the powers have period at most 199, and the two-part stabilizes by exponent eight. This proves the polynomial bound. Stopping at singleton **sites** instead of singleton **observations** would have left an extra logarithm in the entropy budget.

## 5. Almost all chain length is paid by ordinary links

Fix a small absolute \(\epsilon>0\). We show that in each successful window of length \(\Lambda\in[W,2W]\) the marked complete packets have total chain length at most \(\epsilon\Lambda\) once \(W=(2B)^{C_3}\) with \(C_3\) sufficiently large depending on \(\epsilon\).

If not there are at least \(\epsilon\Lambda/(2B)\) marked packets. Keep one parity of packet index to leave a whole unused packet between successive retained ones, where a gap packet may itself have carried a mark. Use the indicated armed reference routes in the retained packets and longest transits elsewhere. Spokes of price above \(C_2 B/2\) number \(O(1+\Lambda/(C_2 B))\) by §1, since the supports are separate.
Take \(C_2\) sufficiently large after \(\epsilon\), leaving \(\Omega_\epsilon(\Lambda/B)\) packets. Retain a common step a, by §3. Keep alternate survivors for endpoint records, using the intervening survivors for their independent step a. In the reference path put the lower route of the selected change in each of those intervening packets, and keep each endpoint packet on its armed transit. The original unused parity packets still carry their full longest paths.

In these **new physical coordinates** retain a common residue of start position modulo a and a common power price residue modulo a. There are fewer than \(200^2\) pairs of residues. Starts are at spacing at least B because of the untouched full packets. Between endpoint records i and j in this final list there are at least \(j-i\) independent whole changes. Each pair supplies actual cycles (4) through z, with \(c_{ij}=c_i+c_j\). In particular both exterior spokes stay disjoint from the changing material, even if one starts at a pole. The common residue is twice a power modulo a, recurrent by (3).

There are \(m=\Omega_\epsilon(\Lambda/B)\) records of span \(R\le\Lambda\), and \(R\ge(m-1)B\). Translating the first mark to zero, §4 applies with constant \(\rho\) depending only on \(\epsilon\). The claimed large \(\Lambda\) is impossible by the choice of \(C_3\). This completes the marked-packet bound.

In each unmarked complete packet, the only nonbridge links are ordinary and no two bridges are successive. With u ordinary links the bridges cost at most \(u+1\). Let A be the sum of the ordinary maxima there. For each such link of maximum p and minimum d use
\[
                         p-2d\ge1+\gamma(p+1)
\]
for an absolute \(0<\gamma\le1\), by the [charged margin](general_pole_geometry.md#physical-bodies-and-decomposition). Reserve up to P unit changes on distinct ordinary links and add all remaining ordinary spectra to the resulting interval. If any remain, its width P covers all their gaps. Endpoint losses are at most \(P^2\) at either end.
Thus the packet gives a signed cost at most \(1-\gamma A+3P^2\), with packet length at most \(2A+1\). Taking \(C_1\) sufficiently large gives cost at most \(-\gamma/4\) times its length. The marked packets and final incomplete packet together cost at most \(\epsilon\Lambda+2B\) by using original paths. Take \(\epsilon\) small compared with \(\gamma\), and W as above. Each successful window now gives signed cost at most \(-\eta\Lambda\) with \(\eta>0\) absolute. The actual through intervals use only original link paths, with no decorations or z. Concatenating across windows is therefore legitimate on all components simultaneously. The windows dropped in §1 and the tails, using singleton original routes, give (1).

## 6. From priced components to arbitrary path families

Use the [physical skeleton and payment proof](cut_path_bound.md#simultaneous-physical-payment) with its original cut H and the extra real split sites there. Set \(D_*\) to the maximum ratio of path coverage to \(h+k\), enlarged to one. The only use of J above is the count of private power openings off the enlarged cut. As in [the self-contained power budget](cut_path_bound.md#a-self-contained-power-budget) there are \(O(h'\log(2D_*))\) of these for any enlarged cut of size \(h'\), since prices above \(4D_*\) have disjoint interiors in \(G-H\) and hence number at most h. This replaces J in that count.

The retained incidence forest, the two end-block charges and the substitutions of actual trees inside branching blocks in the earlier argument are unchanged. There are \(O(h+k)\) split sites and charged middle components. Each priced middle edge is cyclic, and every simple cycle in the constructed skeleton lifts using all its indicated choices simultaneously. Averaging over binary even edge sets as there gives
\[
        D_*\le 1+O(L^C\log(2D_*)),
\]
since the unpriced end and branching-block costs are \(O((h+k)P)\). Absorbing the logarithm proves (2).

There is a uniform order consequence. In [the light descendant proof](cut_order_bound.md) put \(B=\lceil C L^C\rceil\) from (2). Its bound before the final relaxation is \(O(h B^3\log(2B)\,3^{2L})\). Thus
\[
                        |G|\le C h L^C 9^L .                 \tag{4a}
\]
This implies a cycle of length \(\Omega(\log(|G|/h))\) off any such small cut when the ratio diverges. In particular the cut may contain both named ports as in [Vivian 514](https://github.com/EvanDashRust/Conjecture-Killers/blob/d54c619d/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-514.md), or many more sites with arbitrary incidence. This consequence still has an exponential factor in the order bound.

## 7. Many long cycles even after arbitrary damage

Let G now have the 2-connectivity of (2). Let s be the order covered by k disjoint simple paths in G, and let X be any x sites, including all deficient sites. Write q for the **maximum cardinality** of a vertex-disjoint packing of cycles of length at least L in \(G-X\). Apply the long-cycle Erdős–Pósa theorem of [Mousset, Noever, Škorić and Weissenberger](https://arxiv.org/abs/1603.07588) with parameter \(q+1\) in that actual graph. There is an additional transversal of order \(O((q+1)(L+\log(2+q)))\). Include X and pad to at least one site. Deleting this enlarged set H from the original paths loses at most h sites and makes at most \(k+h\) pieces. By (2),
\[
           s\le C L^C\big(k+x+(q+1)(L+\log(2+q))\big).        \tag{5}
\]
Neither a label degree nor the order outside the paths occurs here.

In particular take any ordinary raw body Y below N with growing maximum terminal price p. For every fixed \(\epsilon>0\) there exists an absolute \(\delta=\delta(\epsilon)>0\) such that **after deleting any prescribed \(\le p^{1-\epsilon}\) vertices and both poles**, Y still has at least \(p^{1-\epsilon}\) pairwise vertex-disjoint actual cycles of length at least \(p^\delta\), for sufficiently large p. It suffices to consider \(0<\epsilon<1\). Use its longest terminal path, take \(L=\lceil p^\delta\rceil\), and choose \((C+2)\delta<\epsilon\) in (5). A smaller packing would give \(p=o(p)\).

For example, in [Vivian 512](https://github.com/EvanDashRust/Conjecture-Killers/blob/db570a34/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-512.md) a private raw term of price \(\Omega(P_*/\log P_*)\) in a restoration of scale \(P_*\) pays the same conclusion in \(P_*\), by using a smaller epsilon in the raw statement. This conclusion needs no signed loss at that term and holds separately in all disjoint bodies. It gives genuine simultaneous internal cycles at a range of growing scales. Those cycles need not admit disjoint approaches from the exterior. The statement gives neither an absolute bound on logical circumference nor a finite exclusion of a first obstruction.

[Arithmetic checks](check_polynomial_cut.py) and [receipt](check_polynomial_cut.txt) test the local difference representation, the separation of endpoint and intervening packets, interval arithmetic and the truncated entropy estimates on finite ranges. They provide no formal verification of the comparison or routing arguments.
