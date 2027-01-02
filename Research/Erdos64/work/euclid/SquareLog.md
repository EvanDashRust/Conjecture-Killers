# A squared logarithm without the iterated logarithm loss

2 January 2027 UTC. **Finite lower bound.** This improves the bounded-damage specialization of [Mabel radial_branch_volume](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbebc1a1239b882ff9f75d10d693f54ba3cdeb1c/Research/Erdos64/work/mabel_ii/expansion/radial_branch_volume.md). That note has the separate advantage of linear dependence on arbitrarily many initial losses. Here the new step is [LocalBlockCount](LocalBlockCount.md). No price upper theorem for a hypothetical minimum and no unbounded stationary comparison is needed.

## 1. Statement and dependency order

Suppose X is a finite nonempty simple dyadic-free graph on \(n\le 2N\) vertices, with the one-defect order test available at all orders strictly below N, allowing infinity. Let nonempty S contain every X site of degree below three. Let L be an upper bound on all simple path lengths in \(X-S\), increased to three. For each fixed A, if \(|S|\le L^A\), then
\[
                       \boxed{\quad n\le \exp(C_A\sqrt L).\quad}     \tag{1}
\]
In particular for the ordinary minimum and for the one-defect minimum, using its own physical order n in each case, there is a simple path of length
\[
                  \boxed{\qquad \Omega(\ln^2(2+n)).\qquad}          \tag{2}
\]
The same holds after avoiding a prescribed list of at most \(\ln^A(2+n)\) vertices when the initial low count has that bound. Indeed enlarge S to include both lists and at least one point. The component count and depth-first tree argument give \(n\le |S|\exp(O(L))\), so \(L\gtrsim\ln n\) under this polylogarithmic assumption, allowing the application of (1) with a larger fixed exponent. At the minima the order guard follows by joining two copies at a sole bivalent if one exists. The comparison in (1) is numerical. It does not involve taking an asymptotic constant over all orders up to an unknown least failure.

The steps in order are as follows.

* First use the component count, paid incidence calculation and treedepth proof in [ForkVolume §2](ForkVolume.md#2-price-and-order-of-a-logical-node), the unrooted splitting facts in §5 there, and the finite three-edge switch of §3. The earlier overall order bound in that note is **not** an input.
* Use those finite parts in LocalBlockCount to control each small-circumference block inside a puncture. That proof uses the degree estimate for an internal block, an actual hitting set, the degree test with a single folded label, and the occupied-pole version of the branching argument. It does not use (1).
* Now improve the size bound of a logical graph with private expansions. Apply it to the **whole physical order** of ordinary networks with two, then three, low sites. Finally return to arbitrary physical X and a polynomial-sized cut. The finite arguments of [Mabel expander_light_volume](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbebc1a1239b882ff9f75d10d693f54ba3cdeb1c/Research/Erdos64/work/mabel_ii/expansion/expander_light_volume.md) are used only at connected open sides of an original 3-connected graph. No assumption of 3-connectivity after a deletion occurs.

## 2. Logical nodes with a polynomial parameter allowance

Use the setting of LocalBlockCount for a logical graph G inside a simple 3-connected R, with every missing R incidence at a marked anchor in Z. A nonempty set avoiding Z with at least three vertices of G in its complement has at least three distinct exterior neighbors, by its actual full R stars. Every slot is genuine, at price through B, with full private interior and total physical order at most \(2N\). Let \(l\ge3\) bound all simple paths of G in logical edges. Fix A and an overall scale \(L\ge l\) with
\[
                           |Z|+\ln(2+B)\le L^A .
\]
Allowing a fixed factor on the right only increases the permitted exponent. For the applications we need
\[
                         |G|\le\exp(O_A(\sqrt L)) .              \tag{3}
\]
We detail the iteration including what happens when the new path parameter is much smaller than the old one. Keep L fixed as an upper scale. Set \(H=C_A\ln(2L)\) sufficiently large to bound all logarithmic parameters of LocalBlockCount throughout the iteration. Indeed the cuts within any stage have at most \(|Z|+O(L^2+1)\) sites, and a new stage needs only three initial marks. The slot bound B stays unchanged. At a current stage use \(p\le L\) as the bound on the paths of that stage. When \(p\le H^8\), depth-first elimination with (1) of LocalBlockCount gives log order \(O(H^8)\). This is \(O_A(\sqrt L)\) on the original scale. For larger p take
\[
                             r=\lceil\sqrt p\,H\rceil .
\]
At **every** later cut in this stage, any block of circumference below r, including bridges, has
\[
  \ln(2+|D|)\ll \sqrt p + (H+\sqrt{rH})\ln^2(2p)
                                   =O_A(\sqrt p).
\]
Here we used LocalBlockCount at path cap p. To see the absorption uniformly, \(H\le p^{1/8}\), and \(\sqrt{rH}\ll p^{1/4}H\). The hidden constants do not grow with the number of cuts. More generally a base threshold \(C H^8\) is harmless.

### The two sorts of continuation

Pad the initial marks to three and put them in the cut. For a component off the cut with entrance x use the heavy blocks and maximal light sides of LocalBlockCount §2. A light side U off its one entrance v has exactly two logical edges into the cut, to different sites y,z. Indeed its only exterior neighbors in R are v and these cut neighbors, so there must be at least three. Each further descendant side also requires two cut edges. Hence its block tree is a single chain of at most p blocks. The physical vertices in any real slots are used for degree tests, never as extra logical contacts.

Give U the graph on \(U\cup\{v,y,z\}\) with just the incident logical edges meeting U. This inherits every R incidence at U and has just three marks. Let l' be its longest path. At a fixed heavy block D, at most polynomially many light sides attached there have \(l'>0.95p\), with the polynomial in \(L+|Z|+\ln(2+B)\). Here is [the four-side calculation](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbebc1a1239b882ff9f75d10d693f54ba3cdeb1c/Research/Erdos64/work/mabel_ii/expansion/expander_light_volume.md#3-a-small-list-of-light-sides-retaining-almost-all-the-length-budget).

If four such sides have different entrances and the same y,z, take a closest pair of their entrances in D so the connecting path misses the other two. In the first of these two sides some proper passage between two different contacts retains at least \(2l'/15\) edges. Indeed completing the contacts to a triangle gives a 3-connected auxiliary graph by full R stars. Locke retains at least \(2l'/5\) original path edges on a cycle. With two or more contacts on this cycle use the best of at most three arcs. With one contact approach a different cycle site from another contact avoiding the first, and take the better arc. With none use two disjoint approaches to different cycle sites and the better arc. Trim approaches to their last contact. No added edge is used. If the two contacts are y,z, take this passage. Otherwise continue through the two chosen entrances and the second side to the remaining one of y,z. In both cases there is now a y,z path avoiding the other two entrances. Extend at each end into a separate one of those two other sides with cost at least \((l'-2)/2\) for that side, by trimming the at most two leaf edges at y,z of a longest path, entering what remains at a first hit and taking the longer portion. The resulting path in G costs more than p, since \(0.95(1+2/15)>1\) and p is large. This contradicts the stage cap. At one entrance the component bound with that entrance deleted pays for all its attached sides. This proves the polynomial count, with the cut sites y,z counted from the current cut within G.

Use the following two continuations as in §4 of that proof.

1. In a heavy block with circumference at least r choose a cycle of that length or longer. Add it, its two first approaches from the block entrance and the access from x to this entrance to the cut. Every nonentrance site in that system within the block is reachable from the entrance by a simple path of length at least \(r/2\). Every surviving component of the block has such an entry, since its contacts on the system are not confined to the entrance. This pays also for a light side at a surviving site or a deleted nonentrance site. Maintain a saved path from the start of this stage, with all preceding vertices in the cut. There are at most \(2p/r\) successive paid extensions, each adding \(O(p)\) sites to the cut. Each costs a fixed polynomial factor on the order, by the component and heavy-block counts in LocalBlockCount.
2. In a heavy block of smaller circumference its own order is \(\exp(O_A(\sqrt p))\). Light sides with cap through \(0.95p\) each allow an independent restart using only their three marks and that reduced cap. Their multiplicity is at most the block order times a polynomial, by the component count. Larger light sides are polynomially many by the preceding argument. Treat their at most p blocks separately, paying for the small ones directly and making a paid cut at each large one as an alternative selection of item 1, in this use taking its own vertices only. Light sides at x itself have polynomial multiplicity and are treated in this same separate manner. Count the entrance x separately.

Each continuation using a paid cut is taken at the largest surviving order needed for the estimate, with the polynomial selection factor. As in Mabel's proof the factor exponential in \(\sqrt p\) occurs only for the **terminal cost of the current stage**, including a possible restart at \(0.95p\). It is never a multiplier on the continuation through a paid cut. If \(F(p)\) bounds two plus the order in this class with the initial mark allowance and cap p, we obtain
\[
           \ln F(p)\le\ln F(0.95p)+O_A\big(\sqrt p+(1+p/r)H\big)
                                  \le\ln F(0.95p)+O_A(\sqrt p).
\]
A finite initial supremum is supplied by depth-first deletion and (1) of LocalBlockCount. Integer caps may be rounded down on a restart. Summing until the base case proves (3). The four-side path is used for this one count, with no simultaneous use of the saved path in that diagnostic test.

## 3. From a logical node to a whole physical graph with at most three losses

First take a strict ordinary body Y and let \(M\ge3\) bound its maximum free path length. For an actual raw of true through maximum p in its derivation apply (3) on the opened logical graph, marking the two marker ends, taking \(L=5p\) and \(B\le\max(2,p)\). Indeed all its real links individually occur on terminal traversals. Its completed logical circumference is at most \(2p\) by real lifts, or by opening at the marker, as in ForkVolume §2. Locke gives the path cap in the logical graph. It follows that the number of children and the number of logical sites counted here are each at most \(\exp(O(\sqrt p))\). There are at most p raw terms per slot. A parallel decision satisfies the same bound.

Use [the original binary payment](ForkVolume.md#3-a-paid-fork-on-a-single-descending-line), also given independently in [Mabel radial_branch_volume §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbebc1a1239b882ff9f75d10d693f54ba3cdeb1c/Research/Erdos64/work/mabel_ii/expansion/radial_branch_volume.md#2-large-children-on-a-physical-ray). On a given line the parent prices at charged steps are strictly decreasing integers. The other child costs above half the parent price. Thus at most \(2\sqrt M\) bits are required at such steps since their sibling costs sum to at most M. Keep the depth, the depths of all half drops, and child indices for those drops. The j-th such selection starting at zero occurs at price at most \(2^{-j}M\). Summing their log index costs gives \(O(\sqrt M)\). The \(O(\ln^2(2M))\) additional depth cost is absorbed by the same bound. Hence the total number of nodes, and even the order after adding all logical site counts, is at most \(\exp(O(\sqrt M))\).

Next let H be connected of order strictly below N with full degrees except at most three actual sites and with all simple paths through M. Then
\[
                         |H|\le\exp(O(\sqrt M)).                  \tag{4}
\]
Use [Mabel's three-loss compression §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/dbebc1a1239b882ff9f75d10d693f54ba3cdeb1c/Research/Erdos64/work/mabel_ii/expansion/radial_branch_volume.md#4-three-losses-at-strict-order) with the improved bounds above. Mark the losses and pad to four sites. Maximal unmarked sets of exterior size at most two have exactly two contacts by strict comparison. Their open sets are disjoint and nonadjacent by exterior submodularity and the adjacent-union test. Keep their expansions including any direct edge on the pair. Each has its blocks on the terminal chain by the one-joint test, with all nonbridge terms ordinary by strict comparison, and there are at most M terms. The preceding estimate gives \(\exp(O(\sqrt M))\) physical sites per private expansion. At the remaining anchors the three-neighbor condition follows by restoring the private open sets incident to a proposed violation. Completing the four marks to a clique gives the simple 3-connected supergraph needed in §2, with no physical price assigned to the added edges. Simultaneous lifts bound the logical path sizes on the original links by M. Apply (3) with \(B\le M\), multiply by the per-slot bound and use simplicity for the number of links. This proves (4).

## 4. The final physical count

Return to X and S of §1. As in the single path argument of [radial_path_volume §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/65f2c3b91d4f1e1af8be24548f37d69f0025ce01/Research/Erdos64/work/mabel_ii/expansion/radial_path_volume.md#3-two-cost-thresholds-for-one-path), follow one component with an entrance and maintain the path from the first entrance. All paths used here avoid the original S. Use one threshold \(r=\max(3,\lceil\sqrt L\ln(2L)\rceil)\). In a history of paid cuts the current \(S'\supseteq S\) has size at most \(s+O(L^2)\). Blocks and sides refer to \(X-S'\). Use its heavy count from LocalBlockCount §2 with unit slots, hence a fixed polynomial in L for this initial A. Here the adjective light counts at most two **edges** into \(S'\) besides the entrance. There is no three-neighbor assumption on X.

At each step the following charges suffice.

* Any block with circumference below r and each bridge has order at most \(\exp(O_A(\sqrt L))\) by LocalBlockCount. The original L holds for every remaining component, so it need not be recalculated.
* A maximal light side of open order below \(N/2\) has at most three exterior contacts including its entrance. Restore these with only edges meeting the open side. All open sites are full and the order is strict at large N. A path there has cost at most \(3L+4\): it can visit at most the two \(S'\) contacts besides the ordinary entrance, so split at them and charge up to four extra edges. Every remaining portion is in \(X-S\). Thus (4) gives order \(\exp(O(\sqrt L))\) for the whole side. At any one site at most \(O(1+|S'|)\) such sides can attach by the component count.
* At most four maximal light sides have order at least \(N/2\). Each has at most six leaf blocks: each leaf with no \(S'\) incidence has at least \(N-1\) open sites by restoring its joint and pruning a leaf if necessary. The other leaves need separate incidences into \(S'\). There are at most \(6L\) blocks per such side by following a root-to-leaf chain. Count these blocks individually. No strict comparison on the whole side has been used.

Group a heavy block with all its small-order maximal light sides at nonentrance sites. Charge the component entrance and the small-order maximal light sides there separately. Include as further groups the individual blocks of the few large-order light sides. There are polynomially many groups. A group with block below threshold costs \(\exp(O_A(\sqrt L))\) by the first two charges. In a group with block above threshold make the paid cut of §2, keeping any assigned small-order sides together with their sites or entering them directly at removed nonentrance sites. In a large-order light side just pay for the selected block. Use the largest eligible remaining component and pay a polynomial factor for the choices. Such an extension adds at least \(r/2\) to one saved path of length through L. At most \(2L/r\) extensions occur. The log order therefore costs
\[
                   O_A\big(\sqrt L+(1+L/r)\ln(2L)\big)
                                  =O_A(\sqrt L).
\]
Here the exponential term is a terminal summand on each possible history. One may iterate the inequality \(m_i\le L^{C_A}(\exp(C_A\sqrt L)+m_{i+1})\) with zero continuation at a stop. The initial component count and \(|S|\) are polynomial in L. This proves (1).

## 5. Consequences and qualifications

The proof combines the target restriction of the degree calculation, an individual obstruction hitting set and clipped pole degrees on its complement. In particular a shortest path length, a through price and a maximum free path length cannot be substituted for one another in (1). Even a shortest root-to-root passage through a side of high degree need not exhibit a long branch. This is why (2) is stated for a free path.

At either minimum the new estimate and the separate four-round theorem permit
\[
                       c_0\ln^2(2+n)\ \le L\le n^{o(1)} .
\]
The latter uses all the hypotheses of [shared_damaged_paths](https://github.com/EvanDashRust/Conjecture-Killers/blob/65f2c3b91d4f1e1af8be24548f37d69f0025ce01/Research/Erdos64/work/mabel_ii/expansion/shared_damaged_paths.md) and its own numerical guards. We have not obtained a fixed positive lower **power of n**. Formula (1) with its \(C_A\) alone does not assert a bound linear in \(|S|\) for unrestricted cuts.

The supplied checks test the finite decompositions, paid transitions, incidence accounting and cost estimates. They do not certify the unbounded induction by computation. The relative size of the competing estimates is independent of orders between the two thresholds, which are unevaluated.
