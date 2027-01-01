# Short returns with true positive prices

1 January 2027 UTC. This is a weighted transfer of [short routing](short_routing.md) using [the circuit lattice](short_lattice.md) and [the adaptive lemma](linear_switches.md). A single chosen price per edge is allowed. At the end we give a separate application using the entire actual menu on every surviving link. No expansion is presumed after simply deleting higher-price edges.

## 1. Weighted statement

Use an n-vertex finite simple graph G of vertex expansion at least \(1/t\) up to half its order, \(t\ge1\). An edge has a nonempty finite menu of integer prices in \([1,B]\). On any one simple logical cycle all choices on its edges must be simultaneously realizable with the indicated length, or one may simply formulate the conclusion for integer cycle sums. Write \(L=\ln(2n)\). Assume
\[
                              B^2t^7L^{10}=o(n).                  \tag{1}
\]
For all sufficiently large n in this regime, one of the following holds.

* There is a simple cycle in the original large 2-connected block with price a power of two.
* There is an induced graph J of expansion at least \(1/(2t)\), missing \(O(B^2t^5 L^9)\) sites, with its [central skeleton](short_routing.md#2-central-pieces-and-a-short-test-for-the-divisor), and **one odd prime dividing every price of every simple path in J between distinct anchors**.

The first alternative above can be required whenever the second fails. In that case write \(M=\lceil B^2 t^3L^5\rceil\). The proof actually permits each dyadic in \([2M,4M]\), in separate constructions. The conclusion when G avoids dyadic sums uses only the prices on paths within its original large block. One may put arbitrary bounded positive prices on branches attached by just one joint at that block.

In particular suppose every edge is a true unit or a nonbare slot offering two prices whose difference is one or two within the cap. In a denial, every through edge of the large block of J is then **a unit**. All prices on its central links count logical edges. Direct links between its anchors are impossible. The proof is to vary the tested edge while holding every other price fixed. Each edge of this block occurs on a passage of a central link, by the [two-round decomposition](../astra63/trunc_skeleton.md#two-rounds-of-maximal-small-sets). If working instead with one price per edge that is a power of two including one, we still exclude every direct link, without asserting anything about the remaining through edges.

## 2. Stabilizing without a fixed cap on the modulus

Apply the integer of [short routing §2](short_routing.md#2-central-pieces-and-a-short-test-for-the-divisor) to the central skeleton in each induced expander. Give a skeleton link the complete set of prices of its genuine through paths with the specified edge menus. The geometric statements count **logical sites**. At rate at least \(1/(2t)\) the slots have order \(O(t)\), so every link price is \(O(Bt)\) and the integer H is \(O(Bt)\). All paths between anchors in the expander have the endpoint price rule modulo H. The integer is nondecreasing by divisibility under further qualifying restriction, since every new anchor is an old one. The proofs use only the additive prices on the actual traversals. Multiple choices with equal price cause no change.

Put \(l=\lceil\log_2(2n)\rceil\). Starting at G, allow a modulus trial deleting at most
\[
                              B^2t^5 L^8                         \tag{2}
\]
sites and retaining at least \(1-1/(10l)\) times the working expansion guarantee. Perform such a trial if it strictly increases H, updating the working rate accordingly. Stop immediately on an odd prime factor. Otherwise each change at least doubles H, and within \(3l\) changes we stop. Indeed \(Bt\le n\) eventually, and even after \(3l\) trials the guaranteed rate is at least \(0.7/t\), so the bound on H still applies. The total loss is \(O(B^2t^5 L^9)=o(n/t)\). The odd outcome gives exactly the second alternative by \(H\mid 2w\) for each price w, or by the order-two endpoint potentials.

It remains to deal with a stopping graph E with a power-of-two H, possibly one, where no eligible trial increases H. We will make all further trials **afresh** from E, always retaining its value H. Two consecutive prunings, each with relative loss \(1/(32l)\) in expansion, suffice per trial. On f initial deletions the additional loss in one such pruning is \(O(tLf)\), and the prevention of a jump over half requires \(O(t^2L^2 f)=o(n)\), by [relative pruning](../astra63/stable_expander.md#pruning). We check these bounds next.

## 3. Prices and site counts during routing

Use the construction of [short routing §§3–7](short_routing.md#3-short-flows-with-a-fixed-number-of-terminals) with the following parameters:
\[
   D=\lceil BtL^2\rceil,\quad
   b_0=\lceil MtL\rceil,\quad b_1=\lceil t^3L^3\rceil .
\]
Here D bounds **prices of the short cycle tests**, and \(b_0,b_1\) are counts of logical sites in a permanent or temporary buffer. The tentative target is any of the specified dyadics. The required number of switches will be at most \(71D\).

**The short tests.** In the skeleton of a current expander, after suppressing at most two whole links every pair of anchors still has a linking path of \(O(tL)\) edges by the strengthened diameter estimate in short routing §2. Use the coarser geometric tests of [short routing §2](short_routing.md#2-central-pieces-and-a-short-test-for-the-divisor), with paths chosen by minimum **logical** length. This avoids any need for a bound on the number of steps of a minimum-price path. For every tested e use any logical alternative of \(O(tL)\) steps, and for every f in it use such an alternative avoiding both. The argument of [short routing §2](short_routing.md#2-central-pieces-and-a-short-test-for-the-divisor) uses only upper bounds on these lengths, including combinations of at most two ears and the original path. It does not need the sharper cutoff (1) of the lattice proof. Use a tree of shortest **logical** anchor distances for the fundamental tests. Each representative link still has an arbitrary assigned price, and any one substituted link costs \(O(Bt)\). Thus all the short logical tests fit the price bound regardless of which representative inflicts the largest cost. Their collective gcd is H, by the doubled-price identities, single variations and tree test. No assertion about the number of steps on a shortest path in weighted distance is needed.

**The buffers.** Reserve three permanent buffers in E. In each switch trial take three temporary ones. Candidate counts \(\lceil t L\rceil\) with the original half-rate auxiliary pruning give the same sampling argument since \(t^3 L b_0=O(B^2t^7L^7)=o(n)\) and \(b_1\le b_0\). These auxiliary certificates require no modulus stability. A permanent buffer accommodates \(O(M)=o(b_0/t)\) additional exclusions. A temporary buffer accommodates \(O(t^2L^2)=o(b_1/t)\).

For the output graph after forbidding the permanent buffers use relative pruning. During switches and padding remove from E the permanent buffers, the moving tip, the initial test exclusions and the earlier reserved material. Prune at the relative rate to get the current graph in which the temporary buffers are selected. Then exclude them and prune at the relative rate again. The total loss per trial, counting both prunings afresh, is
\[
                          O(tL(b_0+b_1+M))=O(B^2t^5 L^7),
\]
within (2). For the second pruning the original loss at the first stage is not a new deletion in the already pruned graph. In particular \(t^2 L^2 b_0=O(B^2t^6L^8)=o(n)\), verifying the pruning checks.

**Entering and switching.** In the output after the three permanent buffers are removed choose a central link with poles x,y and choose one passage of price p. Forbid that link's open interior with hanging groups. The vertex test holds after losing it and any one other site by 3-connectivity. Attach x,y to two distinct permanent buffers by [short routing §5](short_routing.md#5-attaching-the-two-requested-ends). At each switch do the three-exit test of [§6](short_routing.md#6-a-switch-at-each-fresh-step) on one of the short logical test cycles in the current central skeleton. The short flows each have only \(O(tL)\) exceptional sites, from tails and the tested circuit or initial link. They cost \(O(t^2L)\) sites by the fixed-rank flow argument there. In particular all tail prunings still reach a suitable anchor since \(O(tb_0+t^2L)=o(n/t)\). Assign fixed genuine prices on the approaches. On a chosen test cycle with actual price c use the three arc costs \(a_1,a_2,a_3\) between the stem ends. Their sum is c. The nonzero differences \(|c-2a_i|\) over all tests at the current stage have gcd dividing H by the signed sum identity. Each is a real difference between the same two outside contacts, choosing one of the two arcs. The third stem is not used in that choice.

We have \(H\le D\) eventually. The [online theorem](linear_switches.md#2-obtaining-the-exact-required-step-online), also [checked in Lean](LinearSwitches.lean), now supplies all required increments through \(5D\) at multiples of H. Interleave its choices with the same first-contact joins as in [§7](short_routing.md#7-one-actual-path). The total site cost including alternatives and the total price before padding are at most \(O(Dt^2 L)\) and \(O(DBt^2 L)\) respectively, both \(o(M)\). Until the next step a temporary certificate need pay only the last batch. All estimates on actual prices of these supports include every traversal of a slot, never a capped surrogate for a missing true price.

**Closing.** For the target P pad toward \(P-p\) as in that proof. Each extension or final join costs \(O(BtL)<D\), and the site budget outside the buffers is \(O(M)\) since each price is positive. The held x,y path in E and the selected link form one genuine simple logical circuit. Both endpoints are anchors of E by inheritance. The budget shortfall is at most \(4D\) and is zero modulo H by the endpoint rule in E and \(H\mid P\). Make the exact correction on the private switches. The entire final logical cycle lies in the original large block. Indeed that block contains the new central block by nesting, and a simple cycle sharing an edge with it cannot leave it. All prices therefore come from the original tested domain.

This proves §1. As in the unweighted proof, choosing an orientation after connection is legitimate since every menu belongs to an undirected link. It would not suffice to have separate price realizations that cannot be used on the same logical route.

## 4. An all-price consequence for ordinary openings

Let X now be a simple logical graph of order n and expansion at least \(1/t\). Each edge is a bare unit or carries a nonempty positive integer menu with minimum d and maximum p. Require independent choices on each simple cycle with no dyadic sum. For fixed \(\gamma,\eta>0\) at each nonbare slot assume
\[
              |A|-1\ge\eta p,\qquad p-2d\ge\gamma p,
              \qquad \gcd\{x-d:x\in A\}=1 .                       \tag{4}
\]
Write l for the number of occupied dyadic ranges of maxima at or above the first dyadic at least \(t^2 L^2\), \(L=\ln(2n)\). Assume
\[
              t^{11}L^{14}=o(n),\qquad
                         (1+l)t^5L^2=o(n).                       \tag{5}
\]
There is an induced \(J\subset X\), with expansion at least \(1/(4t)\) and missing at most
\[
                    O_{\eta,\gamma}\big(lt^4 L^2+t^9 L^{13}\big)   \tag{6}
\]
sites, whose central 2-connected block is entirely **bare**. One odd prime divides every through length of every link of its central skeleton. This uses no half-density threshold or bound on the physical volume of an individual slot.

Here is the faster price reduction. Use the nested large blocks and cumulative removal rule of [weighted core cut](../astra63/weighted_core_cut.md). In particular after every permanent exclusion prune with the **same** expansion floor \(1/(2t)\) from the current induced region. For a total f permanent exclusions, all further losses together cost at most \(2tf\) as long as the latter removals occupy at most half the original order. Indeed the union of the further removals has original exterior contained in the f exclusions and the small exterior lists recorded at removal. At a first jump past half, the expansion of the added part in the original graph would bound its order by \(2t(f+2tf)=o(n)\), impossible by (5) and the budget below. The large blocks are nested. In a previous expander, all its other blocks have order \(O(t)\) by the one-contact decomposition. The next large block has order \(\Omega(n/t)\).

Handle the occupied ranges \([s,2s)\) in descending order. Fix \(k\ge3\) with \(k\gamma>100(1+1/\eta)\). In the phase-start expander \(X_0\) reserve \(2k\) buffers of size \(\lceil t^3 L^2\rceil\) by [§3](#3-prices-and-site-counts-during-routing), taking \(\lceil t L\rceil\) candidates. Make all the chosen buffers permanent exclusions from the working graph. If a maximum of at least s remains on an edge of the current large block, it lies on a simple passage of one current central link. Reserve its two anchors and all that slot. Attach the anchors by disjoint paths to two unused buffers, avoiding the open slot, earlier reservations and all other buffers. To check the costs, draw two disjoint tails of length \(O(tL)\) as in [short routing §5](short_routing.md#5-attaching-the-two-requested-ends) to anchors of the current expander off the tested slot and its ends. Here only one link is disabled and any one additional vertex deletion leaves the remaining anchors connected. A surviving tail works after a single loss. The [two augmentations](short_routing.md#3-short-flows-with-a-fixed-number-of-terminals) take \(O(t^2 L)\) sites. Each buffer certificate in \(X_0\) has enough room for the \(O_k(t^2L)\) additional exclusions off the buffers. In this phase these include the earlier supports of that phase, the chosen slot and any earlier tails in the individual test. The fresh certificate misses only \(O_k(t^4L^2)\) sites of \(X_0\), and all losses to date leave \(\Omega(n/t)\) anchors of the current working graph, so the distinct contacts can be selected. A tail and the two paths need not stay in the current expander, but they stay in \(X_0\).

Exclude the new supports permanently and repeat. At k choices join the buffer contacts cyclically in \(X_0\), avoiding all supports, all unneeded buffers and all previously used connectors, exactly as in the original [single-band test](../astra63/weighted_core_cut.md#3-removing-one-price-range). Every logical edge of the resulting simple cycle belongs to the large block of \(X_0\), since the cycle contains a selected edge in that block. Thus **all** nonbare maxima on the cycle are below \(2s\), including on the joins. Let W be their sum and b the count of bare terms. Then \(W\ge ks,\ b=O_k(t^2L)=o(s)\), and maximum minus twice minimum is at least \(\gamma W-b\). The [uneven sumset test](../astra63/uneven_sumsets.md#an-uneven-sumset-test) fills the summed range apart from at most \(\lceil24s/\eta\rceil\) at each end. The filled interval reaches twice its lower endpoint by the choice of k, giving a forbidden physical dyadic.

Therefore before k choices the band has gone from the large block. Throughout, permanent exclusions cost \(O_{\eta,\gamma}(lt^3L^2)\), giving the first loss in (6) even with cumulative pruning. At the end each remaining large-block maximum is below \(2t^2L^2\). Apply §1 at rate \(1/(2t)\) and cap \(\lceil2t^2L^2\rceil\) on that block. The arbitrary prices on the discarded small branches are immaterial as in §1. The required smallness is exactly the first condition of (5). This gives the other loss of (6). A nonbare slot on any surviving link would have its entire difference list divisible by the odd prime, contrary to (4). This proves the claim.

## 5. The original anchor bill

For the rigid completion condition allow a marked set Z such that every nonempty region off Z with at least three complementary sites has at least three different outside neighbors in X. Write \(D=X-J\) for the sites omitted in §4. Let \(r\) count anchors of J. By deleting the anchors, only parts of order \(O(t)\) remain. As in [the central count](short_routing.md#2-central-pieces-and-a-short-test-for-the-divisor), \(r\ge c n/t\) for some absolute c. There are at least \(3r/2\) distinct central links. Each has a nonempty private open part because the common odd prime prohibits a direct unit link. In J this part has just its two poles as exterior neighbors. If it misses Z it must therefore have a genuine incidence to D in X. This gives
\[
        c' n/t \ \le\ |Z|+\sum_{v\in D} d_X(v)
                  \ \le\ |Z|+ O_{\eta,\gamma}\big(
                    \Delta(X)(lt^4 L^2+t^9 L^{13})\big).           \tag{7}
\]
The middle bound charges the actual degrees on the omitted sites, not the maximum degree of any other subgraph. The same reasoning works in the one-price power case of §1 with \(O(B^2 t^5 L^9)\) omissions.

In an ordinary rigid opening strictly below N the hypotheses (4) are the [ordinary slot data](../astra63/rigid_width_exit.md#2-a-bounded-number-of-real-splits) and Z can consist of the two marker ends. These full-menu estimates use the prior ordinary comparison and margin proofs. If \(n\ge c_0 M\) with M the maximum logical circumference in the derivation, the maximum price is at most \(O(M\log^C(2M))\) by [the maximum comparison](upper_forks.md), so \(l=O(L)\). In particular if expansion is at least \(n^{-1/12}\), (7) forces
\[
                       \Delta(X)\gtrsim n^{1/6}/\ln^{13}(2n).
\]
For bounded degrees every growing such sequence must have expansion below \(n^{-\beta}\) eventually for **every fixed** \(\beta<1/11\). For exponent \(1/12\) we used \(t=n^{1/12}\), and for the last conclusion use \(t=n^\beta\), \(0<\beta<1/11\). No expansion lower bound follows just from a cycle of order comparable to M. The remaining sparse-separator and concentrated-degree cases prevent reading (7) as an absolute circumference bound.

For a true slot, a power option exists by identifying the poles in its private through graph below N. A duplicate gives two, a direct edge gives one, and otherwise the merged vertex has degree at least two while all other vertices are full. A forced dyadic must open between the two poles. The one-price test allows just those actual choices, provided their cap is justified. Their existence alone does not bound their cost.
