# Pass 638 — logarithmic concentration of the minimum-frontier work

31 December 2026 UTC. **Unrestricted Erdős 64 remains open.** This develops the surviving small-prefix branch after [Pass 637](Pass-637.md) and Mabel's [fixed-fraction theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1cf3397/Research/Erdos64/work/astra63/fixed_fraction_parity.md). We use more of the global cap premise than just sparse odd prices at a small cutoff. In particular, **the entire cap has a strict deficit from half-density at every prefix**, by [half_prefix_exclusion](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1cf3397/Research/Erdos64/work/astra63/half_prefix_exclusion.md) after a sufficiently small fixed allowed loss. This premise eliminates the possibility of many comparable-scale unary movements that was left separately in Pass 637 §4; a single such movement can still be difficult.

## 1. NEW common scale ledger without a maximizing-descent assumption

Consider one genuine cap with actual menu A, minimum d and maximum p. Assume
\[
                     |A\cap[1,y]|<(1/2-\rho)y\quad (y\ge J)
\]
for fixed \(\rho>0,J<\infty\). In a genuine template of minimum d take any family of **independently variable** menus \(U_i\) with true minima \(a_i\), maxima \(b_i\), and the following properties with an absolute c>0:
\[
           |U_i|-1\ge c b_i,\qquad \gcd(U_i-U_i)\in\{1,2\}.
\]
Here the template uses the menus at their actual minima, and their replacements leave all other chosen costs at the original minimum. Ordinary raw terms satisfy this by linear ordinary counting and their consecutive pair. Genuine nonplain movement menus do by [ordinary_two_tracks §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1cf3397/Research/Erdos64/work/astra63/ordinary_two_tracks.md#5-conclusion-and-ordinary-movement-menus) and the explicit arbitrary-child version in [logical_mark_pass](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1cf3397/Research/Erdos64/work/astra63/logical_mark_pass.md#a-bounded-number-of-compatible-expensive-encounters-on-any-short-descent). In particular the actual change of one or two persists; the maximizing-drop equality is not needed. We do not assume arbitrary menus inside one rigid opening are independent.

For **every** T, take all items of this family with \(b_i\le T\). Write \(B=\sum b_i,\ W=\sum(b_i-a_i)\) for that sublist. Then
\[
                         \boxed{B\le C_\rho(1+d+T).}              \tag{1}
\]
The same estimate holds on any sublist.

Proof: the parity interpolation from [relative_movement §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1cf3397/Research/Erdos64/work/astra63/relative_movement.md#1-intervals-for-a-list-of-movements) is entirely integer addition once the two hypotheses above hold. To check its use on a minimum template, subtract \(a_i\), divide by its difference gcd g=1 or 2, and apply uneven interpolation separately in the two classes. Each normalized width is at most T and the sum of excess cardinalities is at least c times the sum of widths. Each class loses at most \(O(T)\) at each end, using its maximum singleton when the resulting interval is empty. Restore scaling and take its maximum parity in the gcd-one interval if needed. The two resulting step-two intervals add with total endpoint loss \(C_0 T+O(1)\). Thus **actual** cap prices include a step-two progression from at most \(d+C_0T+O(1)\) through at least \(d+W-C_0T-O(1)\) whenever nonempty. The parity need not be the sparse prescribed parity. The largest lifted price is \(y=d+W\), not B plus d: the chosen minimum already contains each a_i.

If \(y<J\) the bound is immediate. Otherwise its prefix count is at least \(W/2-C_0T-O(1)\) (a negative lower bound is harmless). Comparing with the strict half deficit gives
\[
        \rho W\le (1/2-\rho)d+C_0T+O(1).
\]
Since \(\sum a_i\le d\), (1) follows. There is no dependence on the number of summands, and no separate error at each occupied scale. This proof uses the full cap's strict deficit, not the claim that every movement has plentiful cheap odd prices.

In particular at any doubling band \([D,2D)\) with \(D\ge d\), the number of independent nonplain menus or ordinary raw terms is \(O_\rho(1)\), by testing T=2D. More generally (1) bounds their cumulative maximum cost up to any selected cutoff, even if the family has terms at every smaller scale.

## 2. NEW minimum-frontier dichotomy with a logarithmic count

Retain the actual outer opposing caps from [large_proportional_failures](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1cf3397/Research/Erdos64/work/astra63/large_proportional_failures.md), choosing the fixed losses in the half-prefix result smaller than their available positive density. Denote their min/max by d,p and uninterrupted run size by h, put \(H=h/32\). Thus \(dh\gtrsim R,\ p=O(K)=o(R),\ d=o(H),\ dH/p\to\infty\), and the prescribed odd count up to every y≤h/3 has the uniform scarcity in that theorem. Pass 637 gives \(p/H\to\infty\) on the selected cap family, since each contains a selected genuine raw with q/H→∞. 

Use the minimum expansion tree of [minimum_frontier_pressure §§3–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1cf3397/Research/Erdos64/work/astra63/minimum_frontier_pressure.md#3-open-downward-until-the-remaining-maxima-are-small), expanding raws of maximum above H. (One may also use the more slowly diverging threshold from Pass 637.) At each branching node hold the selected minimum traversal, at each unary node allow the full movement outside its single continuing expanded child, and at each expanded leaf allow its whole raw menu. These choices are independent:
* leaves are incomparable actual occurrences on that one minimum template;
* every unary movement preserves its particular child. A changed route outside that child can use another slot in its own opening but cannot enter an independently changing descendant except through the continued child;
* at a branching parent the fixed traversal uses its selected children on separate disjoint slots or distinct serial blocks. No extra choices at that parent are claimed.

Thus all expanded leaf menus and all unary nonplain movements form a single independent list in the sense of §1. In particular the finite budget (1) can be applied to their *union*, or separately.

Every expanded leaf has q>H. Every unary nonplain movement with maximum Δ>H is also in a band above d. The total number of these two types together is
\[
                          O_\rho(\log(2+p/H)),                  \tag{2}
\]
by (1) on doubling bands from H up to p. This replaces the earlier \(O(1+p/H)\) count. Branching nodes, their total numbers of children, and maximal unary chains are bounded by a constant times one plus the leaf count. Since \(p/H=o(d)\), all these counts are o(d).

The other charges in minimum_frontier_pressure remain valid. Stopped raw maxima sum o(d); unit joins outside unary nodes total o(d); small nonplain movements with a unit change have summed maxima o(d) apart from one largest (still just one node), by using one of them for a reserved unit change through the tested odd prefix. Bounded thin steps have total cost o(d) by the clock on each true unary chain, restricting other moves to their minimum singletons and using the fact that the number of chains is o(d). At a large unary movement the chosen other raw terms are stopped terms, so their joins cannot support a positive fraction of the min cost. Small opposite branches at plain nodes are paid using the outermost independent choices from §2 of that proof. If many plain nodes remain, Pass 637's strengthened first alternative applies.

Otherwise \(\Omega(d)\) **bare logical min-path edges** lie in rigid openings belonging to the branching/leaf set, the unary set with Δ>H, or the one exceptional smaller nonplain movement. The choices are from the expanded minimum, so no bare edge is counted at a parent inside a child and again in the child's own opening. By (2) they occur in only \(O_\rho(\log(2+p/H))\) actual openings. In particular, uniformly on the second alternative,
\[
                \boxed{\text{mean bare minimum load}
                   \ \gtrsim_\rho\frac{d}{\log(2+p/H)}
                   =\omega(dH/p).}                             \tag{3}
\]
Using \(dH/p\gtrsim R/K\), this is also \(\omega(R/K)\). We may discard every opening with bare contribution below a sufficiently small constant times \(d/\log(2+p/H)\) and still retain a positive fraction of d. This is a real improvement over the earlier \(O(p/H)\) number of openings: it eliminates the possibility that the full minimum is paid by a broad collection of comparable-scale movements. It does **not** eliminate a few rigid movements, including a single comparable-scale one.

A further product refinement: for each retained opening use a local compatible movement menu, conditional on its selected expanded children. At a leaf this is its whole terminal menu; at a unary node use exactly the movement counted above; at a branching node we may simply use the fixed chosen template with all continued child passages omitted in defining its outside price. More variation preserving all the children is allowed, but not needed here. Let \(b_i\) be the maximum of this local outside menu and \(\ell_i\) the number of bare minimum edges supplied by that opening, so \(\ell_i\le b_i\). Choices on these distinct nodes compose on the actual expanded minimum, and \(\sum b_i\le p\). Dropping all openings with
\[
                         \ell_i H/b_i < \alpha dH/p
\]
costs less than \(\alpha d\), by multiplying by \(b_i/H\) and summing. Choose a sufficiently small absolute \(\alpha>0\) and combine it with the small-load discard in (3). A positive fraction of bare minimum cost can therefore be localized where **both** \(\ell_i\gtrsim d/\log(2+p/H)\) and \(\ell_i H/b_i\gtrsim dH/p\to\infty\). The \(b_i\) at branching nodes is only a compatible outside bill, not a bound on all paths in the skeleton. At unary nodes it is the full prescribed-child movement maximum, which is the parameter of the two-track circumference theorem. These extra qualifiers are essential for any next localization argument.

## 3. An additional numerical obstruction: even all artificial ring shifts are insufficient

The arithmetic model in Pass 637 showed that positive density of each parity through every fixed fraction of the maximum, vanishing relative gaps, cheap prefix sparsity, and the outer two-cap avoidance test are mutually consistent numerically. It did not impose all possible smaller artificial reassemblies of ordinary raw pieces. Here is a stronger control that imposes this additional constraint as well.

The genuine order comparison licenses a ring of k≥2 disjoint ordinary raw pieces of total order plus one strictly below N (the extra site is unnecessary for most joins). At each interface identify the two ports or join by one edge; one interface may instead use two edges through a new bivalent. Every resulting graph has all degrees at least three except possibly that single new bivalent. Its through-ring cycle prices are precisely the sum of the k true terminal menus plus an integral join cost \(r\in[0,k+1]\). For k=2 and zero joins, suppress a possible common direct edge at the identified ports, as in [serial_reassembly](https://github.com/EvanDashRust/Conjecture-Killers/blob/b1cf3397/Research/Erdos64/work/astra63/serial_reassembly.md#all-smaller-shifts); a forced dyadic still crosses the pieces. For other joins the graph remains simple. Internal cycles were dyadic-free, so the comparison forces a dyadic in each of these shifted sums. This is a necessary condition on a bank that has enough actual disjoint interiors and order slack, not itself sufficient for their realization as raw bodies.

Take \(T_0=2^k\) with k growing, \(H=T_0^3,\ m=T_0^2,\ J=H/m\), and \(J'=\lfloor T_0^4/(km)\rfloor\). Put \(L=\lceil m/6\rceil,\ U=\lfloor5m/12\rfloor\). Define the *raw numerical* menu
\[
    A=\{T_0-2,T_0-1,T_0\}
        \ \cup\ \bigcup_{j=J}^{J'}[jm+L,jm+U]_{\mathbb Z},
     \qquad q=J'm+U.
\]
The corresponding opposing cap menu is \(A+2\), adding its two real nominal leads as numerical costs. Its minimum is \(d=T_0\). Take distinct stations \(x_i=2i,\ 0\le i<T_0/4\).

* Sparse-prefix product: each cap has one odd entry through H, both parities have a fixed positive density through every fixed positive fraction of q, all fixed runs have linearly many starts at the full maximum scale, and all relative gaps vanish. The initial gap of order H is negligible relative to q. Each contiguous interval fails the proportional test, since its width is at most \(U-L=O(m)=o(H)\), or two in the small interval. Its count through every sufficiently large prefix is bounded below half-density by an absolute margin (the high-price density tends to 1/4 and the low prices total three). Also \(d=o(H),q/H\to\infty,dH/q\asymp k\to\infty\). The schematic \(R=dH,\ K=q\) respects the known almost-logarithmic ratio bound.
* Actual station-pair avoidance: two low cap prices with positive station separation have sum strictly between \(2T_0\) and \(4T_0\). If at least one is high, the total exceeds m. Its residue modulo m lies strictly between zero and m, since two high residues sum to at most \(5m/6\) plus the two lead costs and the station separation \(<T_0/2\); a high-low test is smaller still. Every relevant dyadic above m is divisible by m, so no such pair closes.
* **All abstract ring shifts are satisfied.** For an arbitrary integer number s of copies, if s=1 or 2, every \(r\in[0,s+1]\) can be paid by choosing low prices whose total is \(sT_0-r\), making the shifted sum power \(sT_0\). For s≥3 the high-price residue sum interval is \([sL+r,sU+r]\). For s=3,4 it contains m with room for all those r. For s≥5 its width is at least m (for sufficiently large \(T_0\)), hence it contains a multiple w of m for **any** r. Each sum of s block indices realizes all integers in \([sJ,sJ']\); each residue sum in its interval is also realized. With the chosen w, the menu sum plus r therefore includes every multiple of m in \([sJm+w,sJ'm+w]\). The upper endpoint is more than twice the lower, uniformly in s, since \(J'/J\to\infty\) and \(w=O(sm+s)\) for the allowed r. A dyadic lies in that interval and is itself a multiple of m. Thus the abstract ring condition for all list sizes and join offsets is met.

There is no claim that these complete numerical menus are physical spectra. They show that even arbitrary ring shifts of a common ordinary menu, together with the comparable-prefix theorem's qualitative conclusion and the genuine two-cap avoidance at the **actual** offsets, do not by themselves force a contradiction. A proof must use further graph geometry (for example expensive compatible movements, true cheap unit reserves, or actual placement of large internal circuits) rather than treating the artificial ring's forced sums as realizable along the old station pair. The small lead distinction (raw A versus cap A+2) is essential.

## 4. Direction and verification

Mabel's comparable-scale branch stays closed in the written proof. The new ledger (1) and the logarithmic concentration (2)–(3) tighten the smaller-cutoff frontier: even one large rigid movement can still hide its low-price structure, but the minimum can no longer be spread over a large collection of them. First-frontier oppositions retain the superquadratic bare-circuit burden of Pass 637. Continue by extracting a genuine cheaper comparison inside an individual high-load opening, particularly a two-track movement with short minimum rails, or by finding an actual physical return allowing a cheaper unit reserve. Do not infer an unrestricted vertex ceiling from a summed volume bound or replace the small cutoff by the much larger movement maximum in a sparse-prefix test.

[Minimum638.js](Minimum638.js), [receipt](Minimum638-results.txt) validate 50,000 cumulative ledgers, 10,000 weighted bad-opening charges, 187,272 sampled actual-offset pair tests and 33,480 sampled abstract ring shifts on 24 numerical scales. Exact ring coverage for all sizes is the argument in §3. These are arithmetic controls, not a graph example or a Lean certificate.

Heads checked: Mabel b1cf339708e13d4ae33dcae546b46ef84317468e; Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf; Eastern 55ced8de339b97fe1ba9069918c8357455269cb4.
