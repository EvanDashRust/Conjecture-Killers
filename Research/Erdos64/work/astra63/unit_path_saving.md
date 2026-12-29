# A polynomial saving for unit edges between paths

29 December 2026 UTC. Written proof. After the [small unit-bin core](unit_bin_core.md), make long parents from the paths, keep the short unused paths as separate vertices and let the step of the adaptive progression vary. This avoids requiring any adjustment on the initial crossing.

## Statement

Let \(t\) vertex-disjoint paths, each on at most \(B\) physical sites, be joined by a matching of actual unit edges between different paths. Suppose the union contains no simple cycle of length \(4,8,\ldots\). Let \(J\) be the **simple** graph of occupied path pairs. Then
\[
                              |E(J)|=O(t B^{999/1000}).                 \tag{1}
\]
There is no bound here on the multiplicity at one pair. The exponent leaves slack at several steps. The point is a strict power saving with no dependence on \(t\). The constants in the small-core input are unevaluated.

Discard all but one edge per occupied pair. Write \(b=B\) and suppose, for a contradiction, along \(b\to\infty\) that \(|E(J)|\ge t b^{.999}\), \(t>0\). All decimal exponents below are exact rationals. Round thresholds down unless otherwise specified.

## 1. Turn the paths into long parents

By [the unit core theorem](unit_bin_core.md), applied with \(k=b^{.999}/2\), an induced graph on \(n\le b^{3000}\) paths has minimum degree at least \(b^{.999}/2\). Work just on those paths, called bins. Each has degree at most \(b\) since the added edges are a matching.

Put \(T=\lceil(\log_2 b)^5\rceil\). Grow bin-disjoint circuits until they use at least \(n b^{-.001}/16\) bins. Before this happens deleting their bins costs at most \(n b^{.999}/16\) edges. The remaining graph has at least \(n b^{.999}/8\) edges. It contains an induced subgraph \(H\) of minimum degree at least \(b^{.999}/16\) and vertex expansion at least \(c/(\log_2 b)^2\), for an absolute \(c>0\). Indeed minimize the order \(s\ge2\) subject to
\[
          e(H)\ge(b^{.999}/16)(2s-s/\log_2(2s)).
\]
The one-vertex deletion test gives the degree bound for large \(b\). If a side of order \(x\le s/2\) has exterior neighborhood of order \(y<x/2\), apply minimality to the side with its neighbors and to the complement of the side. Both are large by the minimum degree. With \(f(s)=s/\log_2(2s)\), we get \(2y\ge f(x+y)+f(s-x)-f(s)\ge x/\log_2^2(2s)\). Here \(s\le b^{3000}\).

After discarding up to \(T+1\) arbitrary vertices of \(H\), its diameter remains \(O(\log^3 b)\). Indeed for sets of size at least \(2(T+1)\log_2^2 b/c\) and at most half the remaining order, at most half the expansion is lost. Smaller nonempty sets have more than that many neighbors by the degree bound. Grow balls until larger than half the remaining order.

Grow a path of \(T\) edges in \(H\), always going to a new bin. At each internal bin choose an exit so that between the arriving and departing contacts along the actual bin there are at least \(b^{.999}/100\) other \(H\)-contacts. The incident contacts have a linear order, so at least a fixed fraction satisfy this demand and at most \(T\) neighbors have already been used. Close by a shortest path between the two ends in \(H\) with the interior bins of the constructed path deleted. This uses \(O(\log^3 b)\) steps. The resulting simple projected cycle uses between \(T\) and \(2T\) bins. Use the real subpath between the required contacts in each visited bin. The physical result is a simple cycle. Call it a parent. Record the intervening contacts of the internal bins above. All these contacts are free on the parent, since the matching assigns them only their own edges. Discount records pointing to any bin used on this same parent. At most \(2T\) per bin are discounted by simplicity of \(J\).

Repeating gives at least \(\Omega(n b^{.998})\) directed records. Assign each constructed parent independently to be active with probability \(1/2\). Retain a record if its parent is active and its other bin is not on any active parent. Its survival probability is at least \(1/4\). Use a choice retaining at least the expectation. Each retained link consists of one actual edge from an active cycle to a **passive** bin, meaning a whole original path not in any active parent. It is counted only once. The active cycles and passive paths are pairwise vertex-disjoint.

Set
\[
                 D=\lfloor b^{.998}\rfloor,\qquad U=\lceil b^{1.001}\rceil .
\]
Every active parent now has length \(r\in[D,U]\) for large \(b\), by the required contact spans and the upper bound \(2Tb\). Split each passive bin into consecutive disjoint pieces of at most \(\lfloor D/128\rfloor\) vertices, discarding the edges between pieces. A label in the next construction means a whole active parent or one such passive path. Pair multiplicity between labels is at most \(2T\), since the active parent uses at most that many bins.

## 2. Protect every small modulus before taking any turns

Orient each parent, cut its order once and partition its sites into sectors of at most \(\lfloor D/128\rfloor\) consecutive sites. Each passive path is a single sector. Coordinates are physical distances along the order. There are \(O(n b^{.003})\) sectors in total by the original order \(nb\). Each label has at most \(U\) contacts.

Use thresholds
\[
           W_0=\lceil b^{.010}\rceil,\qquad \tau=\lfloor b^{.990}\rfloor .
\]
Give every sector threshold \(\tau\). In each sector **for each modulus** \(2\le W\le W_0\), give each residue class of contact coordinates threshold \(\tau/W_0^2\). The sum of all thresholds is \(O(n b^{.993})\), whereas the number of links is at least \(n b^{.997}\) for large \(b\). Count links minus all live thresholds as potential. Peel any deficient sector or class, deleting its incident links. This cannot decrease the potential, even though the class systems overlap.

For end labels sample passive paths independently with probability \(\pi=b^{-1/4}\). Each surviving active class touches at least \(\tau/(2T W_0^2)\ge b^{.968}\) distinct passive paths. Put \(t_0=\lfloor b^{.71}\rfloor\). An active class with fewer than \(t_0\) sampled neighbors is deficient for sampling. This has probability \(O(b^{-.718})\) by the binomial variance bound. By Markov's inequality for both counts some choice has
\[
    O(nb^{-.247})\ \text{sampled paths},\qquad
    O(nb^{.003+.020-.718})\ \text{deficient classes}.
\]
Record a list of \(t_0\) distinct sampled neighbors, with an actual link to each, for every nondeficient active class.

For the interiors of chains remove all sampled paths and all active sectors containing a deficient class. This costs \(o(n b^{.997})\) in potential, by multiplying the preceding counts by \(U\). Reapply peeling whenever necessary. The stored links from remaining active classes to sampled paths are reserved as possible end links and are never used inside chains.

## 3. A variable-step construction on one chain

Use \(K=\lceil b^{.100}\rceil\). In the remaining graph, as long as there is positive potential after peeling, start a path of labels alternately active and passive, beginning at an active label and ending at the \(K\)-th active label. Reserve the first and last active turns for the end lists. There is room to add up to \(W_0\) more active labels later. At each visit take an exit in the same sector as the arrival, with the following adaptive choices. All labels are distinct. Excluding earlier labels costs at most \(4T(K+W_0)=o(\tau/W_0^2)\) choices, so even a prescribed surviving class containing the arrival still has a fresh exit. At passive paths use the true linear turn.

At each internal active turn take the more populous side in the sector relative to the arrival. Let \(Y\) be the possible absolute coordinate differences to exits on that side. Then
\[
                       |Y|\ge \tau/3,\quad 1\le y\le D/128 .
\]
The short and long arc prices at \(y\) are \(y,r-y\) on this parent. Put \(h_y=r-2y\). Let \(C=Y-\min Y,\ H=\max C,\ d=\gcd C\), and assign this turn to the process numbered \(W=2d\). Thus \(W\le2H/(|Y|-1)\le W_0\) for large \(b\). Keep a separate process for each possible modulus. Subsequent assignments can depend on all earlier exits.

For \(1\le f\le F=\lfloor b^{.990}\rfloor\), the move \(Wf\) is the sum of at most \(C_0=\lceil b^{.010}\rceil\) signed increments \(h_y\), allowing repetition in this integer identity only. To check this, work modulo \(H\) with steps \(C-C\). The generated subgroup contains \(df\). On a shortest walk to this residue, the translates of \(C\) at even positions are disjoint, so there are at most \(2H/(|Y|-1)\) steps. Lift the sum to the integer \(df\) using at most another \(2H/(|Y|-1)+df/H\) steps of size \(H\) with signs. The first bound here is \(O(b^{.008})\), the last term is \(O(1)\), and doubling each difference uses two signed increments. The stated constant follows for large \(b\).

Use the [adaptive construction](parent_residue_tail.md#2-getting-a-full-progression-in-light-turns) independently in each process, with
\[
                     N_0=\lceil b^{1.020}\rceil,\qquad
                     L_0=\lceil(N_0-1)/F\rceil .
\]
Here is the full progress check. The attainable relative sums \(S\), initially \(\{0\}\), are clipped to \([0,WN_0-1]\). One turn changes them to the union with a translate by \(h_y\) or \(-h_y\), clipped again. Use the short or long choice in the baseline, respectively. These sums are supported by the distinct actual parents of this particular process. Each process ignores the costs of other processes while making its choices.

For residue counts \(s_i\) set \(T'=\max_i\min(s_i,N_0-s_i)\), positive until some class is full. Let \(V(j)\) count pairs of positions at distance \(j\) with exactly one position in \(S\). Within a class attaining \(T'\) there are \(T'(N_0-T')\) such pairs. Thus \(V(Wk)\ge T'/2\) for some \(1\le k<N_0\). Split \(k\) into at most \(L_0\) positive terms at most \(F\). Telescoping along these positive moves gives \(V(Wf)\ge T'/(2L_0)\) for some such term. Apply the signed-move identity with positive moves first for starts in the lower half, negative first in the upper half. All intermediate sites stay in range since \(C_0 U<WN_0/2\) and both endpoints are present in the range. Each intermediate translation is injective on either half, giving
\[
                          V(Wf)\le2C_0\max_y V(h_y).
\]
Use one maximizing exit and the better sign. This adds at least \(T'/(8C_0L_0)\) elements since the gains by the two signs sum to \(V(h_y)\). Some residue class gains at least \(T'/(8 W C_0 L_0)\). The sum of the natural logarithms of \((s_i+1)/(N_0-s_i+1)\) increases by at least \(1/(16W C_0 L_0+1)\), by the same numerator or denominator comparison as in the cited proof. Thus at most
\[
            2W(16W C_0 L_0+1)\lceil\log_2(N_0+1)\rceil+1
                        =O(b^{.060}\log b)
\]
turns in that process suffice. One of the at most \(W_0\) processes therefore succeeds within \(b^{.080}\) internal active turns. Its real choices give a step-\(W\) progression of span \(W(N_0-1)\). Fill the remaining internal positions arbitrarily with fresh labels. Only the actual exit chosen at each turn has been used.

## 4. A common price window

Keep the successful process and group switches at **all other internal active turns**, including those assigned to other processes, into packets of at most \(W\) having total increment zero modulo \(W\). Leave fewer than \(W\) ungrouped. This is possible since among \(W\) increments some nonempty consecutive subsum is zero modulo \(W\). A packet used all short or all long extends the successful progression without a hole, because its increment is at most \(WU<W(N_0-1)\). Use the short choice on leftovers.

At the first and last active labels, allow an external link to any member of the stored list for the class modulo \(W\) of the neighboring interior contact. The linear turn has low zero modulo \(W\). Include these two links in the current chain, provisionally. The residue \(\rho\) of the resulting progression is known regardless of the two list choices, counting all passive interior turns and all \(2K\) unit links. Write \(W=2^\nu u\) with \(u\) odd. Extend the path at the last end by \(j\) further pairs of passive and active labels, where
\[
                       0\le j<u,\qquad \rho+2j\equiv1\pmod u .
\]
At every extension take the exit in the arrival class modulo \(W\), on passive as well as active labels, using the short linear turn. Thus all new turns contribute zero modulo \(W\) and the provisional final list is replaced by the class list at the new last parent. The change in residue is exactly \(2j\). There are still \(t_0\) options at each end.

For any chosen pair of external links, excluding the turns at the sampled paths, the resulting progression starts below \(KD/16\) and ends above \(3KD/4\). In fact the exceptional process uses at most \(b^{.080}\) turns and costs at most \(b^{.080} U=o(KD)\) at any of its options. The other short turns cost at most \(2(K+W_0)D/128\), and there are at most \(2(K+W_0)\) unit links. At the top at least \(K-2-b^{.080}-W_0\) grouped active turns each contribute at least \(127D/128\).

## 5. End cycles with prescribed length residues

After constructing each chain remove its used labels (excluding the sampled paths) and repeat while the potential remains positive, peeling each time. Each removal costs \(O(KU)\). We obtain \(\Omega(n b^{-.104})\) chains with mutually disjoint interiors. Each sampled path occurs in at most \(U\) lists across them by contact distinctness.

Choose one endpoint label per list uniformly and independently. The probability of equal ends is at most \(1/t_0\). For a fixed chain the expected number of earlier chains making the same unordered pair is at most \(2U/t_0^2\). For either orientation the total intersections of its first list with earlier first lists is at most \(Ut_0\), each agreement costing \(1/t_0^2\) per common name, and agreement in the second list has probability at most \(1/t_0\). This loss is \(o(1)\), so some selection retains at least half the chains after deleting loops and duplicates.

Keep a most frequent pair of step \(W\) and initial residue modulo \(W\), losing at most \(W_0^2\). Call the latter residue \(a\), so \(a\equiv1\pmod u\). At each sampled path choose an independent uniform residue modulo \(W\). Retain a chain if its contacts on both sampled paths have the indicated residues. Some choice retains at least \(1/W^2\) of them. Thus a simple graph on \(O(nb^{-.247})\) sampled paths remains, with at least \(\Omega(nb^{-.144})\) edges. The edge-to-order ratio is much larger than \(W\).

By taking a bipartite subgraph with at least half the edges, [Verstraëte's consecutive even length theorem](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/on-arithmetic-progressions-of-cycle-lengths-in-graphs/4822D9B25EB7BB162D875C107D080973) applies with parameter \(2W\), since the average degree exceeds \(8W\). Take the last \(W\) of \(2W\) consecutive even cycle lengths, from \(k_1\) through \(k_2\). Then \(k_1\ge 2W\), \(k_2<2k_1\). These lengths cover all even residues modulo \(W\).

On a circuit of any of these lengths \(k\), each sampled turn is its linear subpath of length divisible by \(W\) and at most \(D/128\). By Section 4 the physical sum therefore includes every integer of residue \(ak\bmod W\) in
\[
                            [k KD/8,\ k KD/2].
\]
All these windows have the common subinterval \([k_2 KD/8,k_1 KD/2]\), which spans a factor of at least two. Choose a power \(P\) there. It is divisible by \(2^\nu\) since the lower endpoint exceeds \(W\). Choose the projected length \(k\) congruent to \(P\) modulo \(W\). Then \(ak\equiv P\pmod W\), by reducing separately modulo \(u\) and \(2^\nu\). Hence \(P\) is realized. This use of multiple possible cycle lengths avoids paying for the multiplicative order of two modulo a growing odd part.

The selected graph circuit uses each sampled path once. Each interior parent and each passive piece used by a chain occurs only in that chain, and different pieces of one bin have disjoint vertices. Each turn is a single actual subpath or a parent arc. The sum is realized on one simple physical cycle, proving (1).

## Scope

On disjoint logical paths realized at chosen prices with at most \(B\) physical sites each, (1) bounds distinct occupied pairs from private **bare** links. For links containing an active edge and of logical length bounded by \(B\), the earlier [adjustable projection](weak_bins.md) already gives \(O(t B^{7/9}\log^{14/3}(2B))\). Distinct bin pairs may be assigned one representative each, and the two counts added. This does not bound the number of links repeating one pair, or arbitrary singleton prices larger than one, or routes sharing an interior hub.

## Checks

[Independent audit](UnitPathAudit.md) of both the variable-step argument and the small-core input. The [control](check_unit_path_saving.py) checks all permutations of four to eight contacts in the two-rail traversal, verifies progressions against actual sums in 120 trials with multiple processes, and exercises 8,175 common-window residue choices. [Receipt](check_unit_path_saving.txt). This does not verify the earlier residual flow proof by computer.

[Concentration](unit_pair_concentration.md) handles multiplicity, [fixed ends](dense_rung_traversal.md) gives an order-free positive-density application, and [the signed extension](SignedTripodSaving.md) gives the corresponding result on its indicated tripod supports.
