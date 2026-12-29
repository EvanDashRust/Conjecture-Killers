# Pass 415 — vanishing eligible contact density across all scales, and a stronger exterior cut ledger

29 December 2026 UTC. Written extension of [Mabel's residue-tail theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/f2802b1939dd6b02a8b2c23c6d307c5883ac2c17/Research/Erdos64/work/astra63/parent_residue_tail.md) and [all-scale decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/f2802b1939dd6b02a8b2c23c6d307c5883ac2c17/Research/Erdos64/work/astra63/AllPackingScales.md). Its key new point is that eligible connectors at **different parent scales** can be counted with vanishing density even if the path turns on the larger parent have unbounded physical prices. The second new point is a short eligible-pair bank in the entire clipped exterior forest with at most twice the deficit lost in the final count.

## 1. Mixed-length density theorem with path pieces

Use the actual private slots, each bare of price one or admitting a genuine full integer through interval \([l,2l+1]\). Take disjoint active parent cycles of logical lengths in \([D,2D)\), total length L_D, and P mutually vertex-disjoint logical path pieces disjoint from the active parents. Every path piece has at most \(\lfloor aD\rfloor\) sites, where a fixed positive a is to be chosen sufficiently small. A connector has two different piece labels, at least one an active parent, with distinct actual contacts and private support off every piece. There are at most m connectors per pair of labels, for a fixed m. Each connector is eligible, meaning either it admits a length in a fixed finite set of powers of two (one allowed), or it supplies a full interval \([x,y]\) with \(y>x\ge1\) and \(2x-y\le D/16\).

**Claim.** For every fixed \(\epsilon>0\) and fixed eligible power set and m, one may choose a constant a>0 and C such that for all sufficiently large D, dyadic avoidance gives
\[
                         E\le\epsilon L_D+C\lceil D^{9/10}\rceil P .       \tag{1}
\]
No bound on any true slot maximum or even on the chosen prices along a path piece is needed. We use the following detailed modifications of Mabel's adaptive residue construction rather than assuming that path-piece turns can be treated as turns on a cycle.

### 1a. Threshold and selection

Partition the connectors into finitely many banks as in the residue-tail proof: heavy incidence (each connector touches an active parent with chosen low circumference A_i>2r_i), variable prices with all active endpoints light, and one bank for each fixed chosen power p with all active endpoints light. A connector with a permitted fixed power may choose that realization; a heavy-incidence connector may be treated by its signed-cost bound, with no required width. We prove \(E<\eta L_D+4TP\) for each bank, where \(\eta>0\) is smaller than epsilon divided by the number of banks, \(T=\lceil D^{9/10}\rceil\). Only the nonempty bank with an excess would need to be tested.

Keep Mabel's integer constants with eta in place of epsilon: \(b=\lceil128/\eta\rceil\), \(W=2\operatorname{lcm}(1,\ldots,b)=2^\nu u\) with u odd, \(\Lambda=2\) for the heavy and variable cases and \(\Lambda=2^{\operatorname{ord}_u(2)}\) for a fixed-power bank (take the order as 1 for u=1); \(Q=8(\Lambda+1)\). Choose a common \(a\le1/(64\Lambda)\) across all banks. Give every site its actual cumulative chosen-low coordinate on its own cycle or path. Use Q sectors of width A_i/Q for each active parent and split every sector into incidence classes modulo W. For a path piece use just one vertex and its coordinate classes modulo W. No artificial contact is added.

Peel sectors at degree \(\eta r_i/(8Q)\) and their classes below \(\eta r_i/(8QW)\), exactly as in the residue-tail proof. For path vertices use threshold T, and their classes threshold T/W. Potential is edge count less the thresholds of retained vertices and classes; peeling cannot decrease potential. The total threshold of active labels is at most \(\eta L_D/4\), that of path labels at most 2TP. Thus a failure of the claimed per-bank bound gives positive potential exceeding \(3\eta L_D/4+2TP\). Every edge consumes at least one distinct active contact, so \(E\le L_D\); in particular the number n' of all labels satisfies
\[
                     n'\le L_D/D+P=O(L_D/T).
\]

Sample each label independently with probability \(\pi=D^{-1/4}\) as a possible end. Each retained incidence class has at least \(T/(Wm)\) distinct neighboring labels for large D (active thresholds are larger), so it sees at least \(t=\lfloor\pi T/(2Wm)\rfloor\) sampled neighbors except with probability \(O(1/(\pi T))\). There are only a constant times n' classes. The same Chebyshev/normalized-count selection as Mabel gives at most \(3\pi n'\) end labels and \(O(n'/(\pi T))\) deficient classes. Record t choices of actual distinct sampled neighbor labels for every good class. Set aside sampled labels and remove deficient classes for interiors. Each label has at most 2D contacts by distinctness, even if physical prices are enormous. This costs
\[
                O(Dn'(\pi+1/(\pi T)))=o(L_D)
\]
potential. Keep only interior labels and peel again as needed. End incidences are real connectors recorded before deletion.

### 1b. Adaptive active turns with intervening path turns

Use exactly the integer difference fact and clipped progression construction of residue-tail §2 on **active light turns only**, with R=2D in its constants \(N_0,F,L_0,B_0\). Its hypothesis is a set of at least \(\eta r_i/(32Q)\) exits on one side of the incoming contact in its sector of physical width at most 2r_i/Q. The remaining aggregate sector degree permits this after excluding the incoming edge and all previously used labels of a chain of length K+W; a label pair costs at most m such exits. The difference fact supplies representations of Wf by bounded signed switches, and the adaptive logarithmic potential completes a genuine progression of step W and span W(N_0−1) within B_0 light turns. The intervening path labels make no switch contribution to this construction. They do not interfere with its proof: the next active vertex and its contact can be adaptive, and the entropy increase at each active turn depends only on currently attainable sums and that turn's available exits. Each chosen exit is a real choice, and each active parent is used once.

Take
\[
           K=\left\lceil 400\Lambda (B_0+2W+20)R/D\right\rceil=O(\log D)
\]
for fixed data. Grow an interior chain of K distinct original labels whenever positive potential remains. There are no edges between path labels, so at least (K−1)/2 are active parents. Excluding all earlier label identities costs at most m(K+W)=o(T). At a path label leave in the same coordinate class as the arriving contact; its class threshold T/W leaves a choice. At an active turn stay in the incoming sector, using the adaptive choice as long as required, then any exit within the sector. In a heavy-incidence bank at least (K−1)/2 of the labels are heavy active parents, because every edge touches one. No progression construction is needed in that case. The first and last turns will be chosen later from their recorded end lists in the same class as their interior contact.

In a fixed-p bank, group all remaining ordinary active switches into groups of at most W whose increments sum to zero modulo W, as in residue-tail §3; fewer than W leftovers can be fixed low. The maximum group increment is 2WR, below the span already constructed. At path turns the low is the absolute difference of coordinates, a multiple of W, even if that difference is huge. The same is true for the as-yet-unnamed endpoint turns, both on active labels and path labels. For the contemplated step-W progression using those path lows, its starting residue rho modulo u is well-defined before naming either sampled end. Extend by j further labels, \(0\le j<u\), with \(\rho+jp\equiv p\pmod u\). Each extension leaves its arriving label via the same sector/class (or the same path class), introducing a turn of low zero modulo W and one extra connector of price p. The correction is possible since p is a power of two, and every extension has sufficient exits after excluding earlier labels. End choices are available in the final class. Extension is not necessary for the variable or heavy cases.

Deleting all labels used in the chain costs at most R(K+W) in potential. We obtain \(\Omega_\eta(L_D/(DK))\) chains with pairwise disjoint interior labels. Choose each end's neighbor uniformly from its recorded t sampled labels. Every sampled label occurs in at most R lists' occurrences in total because each occurrence consumes a different actual contact at that label. As in residue-tail §3, loops and repetitions cost at most \((1/t+2R/t^2)\) times the number of chains in expectation, tending to zero since \(t=\Theta(D^{13/20})\). No interior connector can be used twice, and no actual end connector can belong to two different lists as its unsampled endpoint belongs to only one chain. Keep at least half the chains as simple projected edges. They have distinct genuine supports except at their separate sampled end labels. The projection has at most \(3\pi n'\) vertices and density
\[
                     \Omega_\eta(T/(\pi DK))\longrightarrow\infty.        \tag{2}
\]

### 1c. Paying actual path-piece prices

This is the extra issue not handled by Mabel's all-active residue-tail proof. For a turn through a path piece, let d be its actual chosen low, w the width of the full interval supplied by its subpath, and r the number of logical edges of that turn. Then
\[
                      w\ge d-r,\qquad r\le aD.                         \tag{3}
\]
This follows by adding the genuine weak intervals and bare units. Therefore if \(w<W-1\), then \(d\le aD+W-2\): a turn with a narrow interval cannot be extremely expensive. If \(w\ge W-1\), adding its full interval to a progression of step W fills every intervening integer (adjacent translates meet or touch). In such a case pay against factor two, not against the larger residue multiplier Lambda. This dichotomy is sufficient to avoid assuming a bound on the low coordinate range of a path piece.

For a light active turn that is not exceptional, the two arc lows d', A_i−d' satisfy \(d'\le A_i/Q\), so their slack against Lambda is at least \(7D/8\). The adaptive construction, at most W−1 ungrouped switches, the at most W extra extension labels, and two terminal turns cost at most \(2\Lambda R(B_0+2W+2)\) against Lambda in total active-turn slack, because every active parent here is light and its low circumference is at most 2R. Treat all path pieces separately; their number is at most the total number of labels.

* **Fixed power, all path turns narrow.** Keep every path turn at its low, paying at most \((\Lambda-1)(aD+W)\le D/16\) per turn for sufficiently large D. Each contributes zero modulo W. All fixed p connectors similarly cost at most D/16 per piece against Lambda. Use the grouped active progression. It starts at residue p modulo u and has constant step W. With at least (K−1)/2 active parents before extension, the slack is at least
\[
\tfrac{7D}{8}((K-1)/2-B_0-2W-2)
-2\Lambda R(B_0+2W+2)-(2K+2W+1)D/16
\ge 4\Lambda R
\]
by our deliberately doubled chain constant. Thus no large fixed multiplier is being charged on a huge path price.
* **Fixed power, some path turn wide.** Add all full path intervals to the same active progression. The wide interval bridges step W and the sum is now contiguous. Evaluate slack against factor two: every path interval's upper minus twice lower is at least −aD by (3), every fixed connector costs at most D/16, and each grouped active contribution against two is at least its contribution against Lambda. The same displayed lower bound is valid (or larger). No residue restriction on the resulting chain is necessary.
* **Variable prices.** The chosen full connector intervals have combined width at least K+1, exceeding W, so they bridge the grouped active progression. Full path intervals cost at most aD each against doubling. With Lambda=2 the same slack ledger works.
* **Heavy incidence.** Exactly the interval absorption argument of residue-tail §4 uses the largest active low (and if necessary the second largest) if it is at least 8R; otherwise use \(\lceil32R/D\rceil\) heavy active parents. Their long arc intervals have total width exceeding the largest remaining active switch. Each reserved long arc contributes slack at least −R. All other active turns extend the interval by their short and long arc lows, earning at least 7D/8 per ordinary active turn. There are at least (K−1)/2 heavy active parents, so the reserved family is available. **After** absorption of active choices add all path-piece intervals and connectors, each of signed cost at most aD and D/16 respectively. The same K easily pays the constant reserved-turn loss, two free endpoints and all connector costs. This yields a contiguous interval with slack at least 8R. No assumption that a path-piece price is below the largest active price is needed.

In all cases the final step-one chain interval has upper at least twice its lower plus 8R (in the fixed wide case the displayed slack is at least 4Lambda R≥8R). Each remaining fixed-power step-W chain has upper at least Lambda times lower plus 4Lambda R, and its initial residue modulo u is p. Every chain has fixed actual end contacts, and every claimed price is made from the actual independent supports.

### 1d. End closure and all-scale consequence of (1)

If a positive fraction of the dense projected edges have step-one intervals, their projected graph still has density tending to infinity and contains a simple cycle. At each sampled label of that cycle take the actual linear-coordinate turn interval. Whether the label is an active parent or a path piece, its doubling slack is at least −R. Chain slack pays all of these, giving a genuine simple circuit with a contiguous integer interval covering a doubling range and hence a dyadic.

Otherwise a positive fraction of edges are the fixed-power step-W type in the same bank. Independently choose one residue mod W at each sampled label, retaining a chain only when both its contacts have the chosen residues. Keep at least 1/W² by expectation, then keep a common chain-start residue modulo \(2^\nu\). Density still tends to infinity. A bipartite subgraph retains at least half the edges. By [Verstraëte's primary cycle-length theorem](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/on-arithmetic-progressions-of-cycle-lengths-in-graphs/4822D9B25EB7BB162D875C107D080973), at average degree at least 4W, girth at least four it has at least W consecutive even cycle lengths (W is fixed). Choose a simple cycle of length \(k\equiv 2^\nu\pmod W\).

At each sampled active parent the linear-coordinate turn low is at most 2R (all active parents in this bank are light) and divisible by W. At each sampled path piece the turn low is divisible by W; if its width is narrow it is at most aD+W−2 by (3). If **any** sampled path turn is wide, use full intervals at every sampled piece, bridge the step-W progression, and evaluate just against doubling: the chain slack is sufficient and the full end turns have signed cost at most R. Otherwise keep all sampled turn lows. Their negative slack against Lambda is at most 2Lambda R per label, paid by the chains. The resulting progression has step W, covers a multiplicative factor Lambda, and starts at residue \(2^\nu p\pmod W\): modulo \(2^\nu\) this follows from k being a multiple of that power and the common starts; modulo u it follows from each corrected chain start p and k congruent to \(2^\nu\). Successive powers \(2^{\nu+j+io}\), where \(p=2^j\) and \(o=\operatorname{ord}_u 2\) (o=1 for u=1), have that residue and ratio Lambda. The actual lower price grows with K, so it reaches this power sequence. Thus some permissible price is dyadic.

No projected circuit repeats a piece label. Path pieces which may have been cut out of a single larger parent have disjoint actual vertices and slots, including their contacts; the unused cut edges are never used. All interior chain labels are distinct across chains. All end turns occur on sampled labels distinct from the interiors. Hence the circuit is a genuine simple physical cycle. This proves the mixed bank inequality and, after summing the finitely many connector types, (1).

## 2. Sum the eligible edges across all packing scales

Take any disjoint packing of q logical parent cycles of total length L. A private bank of inter-parent connectors with distinct contacts and fixed pair multiplicity m is *short eligible* if each can use a fixed permitted power or an integer interval of positive width with signed cost at most a fixed number c. We will use fixed lengths 1,2,4 or signed cost at most four. For sufficiently large D every connector satisfies the hypothesis of §1.

For each dyadic D starting at a large dyadic D_0, activate the original parents with lengths in [D,2D), of total L_D. Divide every longer parent into consecutive vertex-disjoint paths with at most \(\lfloor aD\rfloor\) sites, discarding the edges between pieces for this test. There are at most \(P_D\le4L/(aD)\) pieces. Assign each connector with both endpoints on parents of length at least D_0 to the dyadic scale of its smaller parent (tie within the same scale). It meets at least one active parent and at most one path piece. Pair multiplicity is still at most m, and contacts and supports are genuinely disjoint within each test. No assumption about simultaneous use across scales is made.

At most D_0 q connectors touch smaller parents, by distinctness of contacts. Sum (1), noting \(\lceil D^{9/10}\rceil\le2D^{9/10}\). This bounds the number E_good of all short eligible connectors by
\[
 E_{\rm good}\le D_0q+\epsilon L+\frac{8C}{a(1-2^{-1/10})}D_0^{-1/10}L.
\]
Given any \(\xi>0\), first choose epsilon small enough and then D_0 large enough (all constants fixed before seeing the packing). We obtain the **all-scale vanishing eligible density**
\[
                             E_{\rm good}\le\xi L+C_\xi q .               \tag{4}
\]
In particular direct edges between different parents obey (4), with no scale concentration or upper price assumption. The obstruction for singleton lengths with fixed odd factors noted by Mabel is not waived.

## 3. Short power-eligible routes in the true exterior forest

Now use a maximum packing in an actual opened atom with independent high anchors, total logical length L, q parents, high excess S, marker deficit d. Clip exactly the excess at each high anchor while preserving its packing incidences. As in Mabel's [complementary forest proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/f2802b1939dd6b02a8b2c23c6d307c5883ac2c17/Research/Erdos64/work/astra63/ComplementaryTreeTransfer.md), the resulting graph is subcubic with exact degree deficit d+S. The whole complementary graph F is a forest. Let d_U,d_F be deficits on packed sites and F. Let e be the number of nonrim edges with both ends packed, including chords of single parents, and let t count boundary edges from F to parents. Then
\[
                         L-d_U=2e+t .
\]

At a vertex v of F let t_v count its boundary edges (tokens), so \(\deg_F(v)+t_v=3-d_v\). Make a maximal bank of mutually vertex-disjoint **singleton** sites with at least two tokens and **two-edge** forest paths with a token at each end. Select two distinct contacts on each such item; the physical logical route length is respectively two or four (including the two boundary edges). Let p_0,p_2 count these items, and X be the union of their sites. Every resulting route is either bare of length two/four, or admits a full positive-width interval of signed cost at most its logical length (at most four). Same for nonrim direct edges (bare one or active interval). At most one nonrim edge at any packed site remains after clipping, so all contacts of this combined bank are distinct.

Here is a stronger **exact residual token estimate** than just a bound on the number of small tree components. On F-X, no vertex carries at least two tokens and no vertex has two token-bearing neighbors, since those would give an additional singleton or two-edge path. Thus the remaining total token count t_R is the number of marked vertices. Let d'_R include the original deficit on those vertices and their incidences to X. By counting incidences into marked neighbors,
\[
  2t_R-d'_R\le\sum_{v\text{ marked}}\deg_{F-X}(v)\le |F-X|.
\]
The residual forest degree identity is \(t_R=|F-X|+2c_R-d'_R\), so \(t_R\le2d'_R-2c_R\). Put t_X=\(\sum_{v\in X}t_v\), d_X the original deficit there, e_X internal edges, and k_X edges to F-X. Then
\[
 t=t_X+t_R\le 2d_F+t_X-2d_X+2k_X-2c_R,
 \qquad t_X+k_X+2e_X=3|X|-d_X .
\]
Each selected item uses at least two tokens, \(|X|=p_0+3p_2\), \(e_X\ge2p_2\). Consequently
\[
 t\le2d_F+6|X|-4e_X-t_X-4d_X-2c_R
   \le 2d_F+4p_0+8p_2 .                                      \tag{5}
\]
This holds with no degree bound on the original unclipped graph and no assumption on the sizes or prices of the exterior components. It uses maximality of the bank just constructed, not an arbitrary short-path pairing.

Combine the direct edges with these short routes. Every same-parent route is a genuine return off the whole packing, with distinct contacts. There are at most 3q of them by [Alice's theorem](Pass-410-Addendum.md), applied to this one private bank. Drop them. The remaining E_good inter-parent routes have pair multiplicity at most eight by [Pass 411](Pass-411.md), are all short eligible, and are genuinely private. By (4) and (5),
\[
\begin{aligned}
 L &= d_U+2e+t\
   &\le 2(S+d)+8(e+p_0+p_2)\
   &\le 2(S+d)+8E_{\rm good}+24q\
   &\le 2(S+d)+8\xi L+(8C_\xi+24)q .
\end{aligned}
\]
Since xi is arbitrary, for every epsilon>0 there is an absolute finite constant with
\[
                   \boxed{(1/2-\epsilon)L\le S+d+C_\epsilon q.}           \tag{6}
\]
Finally the full clipped exterior identity gives \(|F|\le L+d_F\le L+S+d\). Hence \(n\le2L+S+d\), which improves Mabel's [all-scale coefficient 7](https://github.com/EvanDashRust/Conjecture-Killers/blob/f2802b1939dd6b02a8b2c23c6d307c5883ac2c17/Research/Erdos64/work/astra63/AllPackingScales.md) to
\[
                   \boxed{n\le(5+\eta)(S+d)+C'_\eta q}
\]
for every fixed eta>0. This is a sharper surplus-versus-packing inequality, not stronger in order of growth than the earlier independent q-only bound. It gives a new all-scale contact obstruction and a more stringent high-excess requirement in low-packing-ratio regimes. For example, if q and d are sublinear then at least (1/5−o(1))n high excess is required rather than (1/7−o(1))n. The possibility of arbitrarily many short parents remains and q-linear supply is not an absolute ceiling.

## 4. Verification limits

The proof uses the existing adaptive integer construction as a dependency, explicitly adapted for nonconsecutive light active turns, class-restricted path turns and unbounded path prices; the external even-length theorem above is a primary published input. Constants are not evaluated. The finite [independent controls](Pass415Control.js) exercise 18,000 clipped forest-token cases, 5,000 path-price bridge cases, and elementary scaling; [receipt](Pass415Control.json). They do not verify the full limiting chain argument in Lean or certify any specific graph threshold. No assertion of an unrestricted proof or absolute vertex ceiling is made.
