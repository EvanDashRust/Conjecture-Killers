# Vanishing density for direct contacts on long parents

29 December 2026 UTC. Written proof. This extends [logical parent density](LogicalParentDensity.md) in two ways. At positive density the switches need not have a power-of-two step. A second removal rule for residue classes and a variable-length tail solve that problem for direct edges. The length range can be polynomial rather than polylogarithmic. The supply of such a bank is still a real hypothesis.

## Theorem

Fix an integer \(m\ge1\), a finite set of connector lengths each of which is a power of two (one or two allowed), and \(\epsilon>0\). In a finite simple physical graph take disjoint parent cycles given by private logical slots, with logical lengths
\[
                    D\le r_i\le R=\lceil D^{21/20}\rceil.
\]
Every slot supplies a bare unit or a full interval \([l,2l+1]\) of simple through prices. Use a fixed such interval on each slot. A connector joins two different parents. All its possible realizations avoid all parents and their slot interiors except at its specified contacts on the logical parents. Connector supports are private off their contacts. All contacts are distinct, and each parent pair has at most \(m\) connectors. Require that each connector either

1. can be used at a length in the fixed set, or
2. supplies a full interval \([x,y]\), \(x\ge1,\ y>x,\ 2x-y\le D/16\).

As usual a choice on each traversed slot and connector can be made independently along a simple circuit on distinct parents. In a dyadic-free physical graph the number of connectors is **less than** \(\epsilon\sum_i r_i\) for all sufficiently large \(D\), provided the family of parents is nonempty. In particular this holds for direct edges of a maximum packing in the logical atom, with \(m=8\) by [Pass 411](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-411.md). A nonbare direct edge can use case 2. The theorem also applies to private two-edge and four-edge paths, even with nonbare slots.

**Stronger conclusion for expensive endpoints.** Write \(A_i\) for the sum of the chosen lower prices around parent \(i\) and call it heavy if \(A_i>2r_i\). On connectors incident with at least one heavy parent, case 2 may admit \(y=x\). The bound on signed cost remains.

This result concerns connection **density**, with both endpoints at this scale. It does not require long parents to be a large proportion of any maximum packing. It gives no length bound on a parent with sparse eligible contacts.

## 1. Preparing sectors and residue classes

By partitioning into finitely many types and reducing \(\epsilon\) it suffices to disprove a sequence with \(D\to\infty\), \(E\ge\epsilon\sum r_i,\ 0<\epsilon\le1\), for one of the following banks. All asymptotic constants may depend on the fixed data. Use a fixed orientation and origin on each parent and give its sites coordinates in \([0,A_i)\) equal to the cumulative chosen lows.

* **Heavy incidence.** Every edge has a heavy endpoint. Here use only the signed-cost bound and allow singletons. A fixed permitted power has this bound eventually.
* **Variable prices.** All endpoints are light and all connectors are of type 2.
* **Fixed power.** All endpoints are light and each connector uses the same \(p=2^j,\ j\ge0\).

Fix
\[
 b=\lceil128/\epsilon\rceil,\quad W=2\,\operatorname{lcm}(1,\ldots,b),
 \quad W=2^\nu u,\quad u\text{ odd}.
\]
Put \(o=1\) if \(u=1\), and otherwise let \(o\) be the multiplicative order of two modulo \(u\). Write \(\Lambda=2^o\) in the fixed-power case and \(\Lambda=2\) otherwise. Set \(Q=8(\Lambda+1)\). These are fixed constants independent of \(D\).

Split each parent into \(Q\) half-open sectors in the chosen coordinates, each of width \(A_i/Q\). For counting, use one vertex per sector with its incident connectors. Subdivide its incidences into classes by the contact coordinate modulo \(W\), retaining the original parent identity of every contact. Price comparisons still use actual parent arcs.

Use the following two deletion rules until neither applies.

* Drop a sector with degree less than \(\tau_i=\epsilon r_i/(8Q)\).
* Drop all remaining edges of an incidence class of size less than \(\tau_i/W\), removing that class but leaving the other classes in the same sector.

The potential is the number of remaining edges minus the thresholds of all retained sectors and classes. Initially it is at least \(3\epsilon\sum r_i/4\), and the rules do not decrease it. Empty classes and sectors can be removed. At later stages the rules can be repeated. In particular the degree used for the main choice is still the **aggregate sector degree**. The extra condition on each individual class is needed for the two end turns and for correcting the residue. Using only a single residue everywhere from the outset could destroy the density needed to justify \(b\).

## 2. Getting a full progression in light turns

Use a path of distinct light parents. At each arrival at least \(\tau_i-o(D)\) exits are available in the arriving sector. The exact exclusion later is \(O_m(D^{1/10}\log D)\) with fixed density. Choose the larger side of the arriving contact in the linear order. For the set \(Y\) of absolute differences in coordinates from the incoming contact on that side we have
\[
       |Y|\ge\epsilon r_i/(32Q),\qquad
       \max Y\le A_i/Q\le 2r_i/Q .
\]
The two usable prices at a choice \(y\) are \(y,A_i-y\), with switch \(h_y=A_i-2y>0\).

**Integer calculation.** Put \(F=\lfloor D/Q\rfloor\), \(C_0=16b(W+1)\). For \(1\le f\le F\), \(W f\) is a sum of at most \(C_0\) signed terms from the \(h_y\), with repetition allowed only in this calculation. Indeed set \(C=Y-\min Y,\ H=\max C\). Then \(H\ge |Y|-1\ge\epsilon r_i/(64Q)\) for large \(D\), and the gcd \(d\) of \(C\) is at most \(H/(|Y|-1)\le b\). Thus \(W f/2\) is a multiple of \(d\).

Work modulo \(H\) with steps from \(C-C\). The subgroup reached consists of the multiples of \(d\), since \(H\in C\). Along a shortest path in this subgroup the translates of \(C\) modulo \(H\) at even-indexed positions are disjoint. An intersection would give a shortcut of one step or less. Each translate has size \(|Y|-1\ge H/b\), so there are at most \(2b\) steps to any target. Lifting such a sum of differences to \(Wf/2\) requires at most \(2b+W D/(2Q H)\le 2b+32W/\epsilon\) further differences of size \(H\), with signs. Double this integer identity and use \(2(y'-y)=h_y-h_{y'}\). The stated \(C_0\) covers the total number of terms.

**Adaptive construction.** Set
\[
 N_0=16(C_0+1)R,\quad I=\{0,\ldots,WN_0-1\},\quad
 L_0=\lceil(N_0-1)/F\rceil,\quad
 B_0=2W(16 W C_0 L_0+1)\lceil\log_2(N_0+1)\rceil+1 .
\]
Use \(S=\{0\}\) initially. At each turn choose one actual exit and one sign and update
\[
                   S\gets S\cup ((S\pm h_y)\cap I).
\]
These are real totals relative to a common baseline, appending the short arc to the baseline for a plus sign and the long arc for a minus sign. Every member uses one arc on each actual parent. Let \(s_j\) be the counts of the residue classes of \(S\) modulo \(W\). Stop when some \(s_j=N_0\). Before then \(T=\max_j\min(s_j,N_0-s_j)>0\). Write \(V(h)\) for the number of unordered pairs in \(I\) at distance \(h>0\) with just one member of \(S\). Looking in a residue class attaining \(T\), we have
\[
            \sum_{k=1}^{N_0-1} V(Wk)\ge T(N_0-T).
\]
Some \(k\) therefore gives \(V(Wk)\ge T/2\). Split \(k\) into at most \(L_0\) positive parts each at most \(F\). Telescoping the indicator along the intervening positions gives \(V(W f)\ge T/(2L_0)\) for some such part.

Use the integer identity for \(W f\) above. For starts in the lower half of \(I\) take all positive moves first, then negative ones. For starts in the upper half reverse the order of the two groups. The total absolute motion is at most \(2RC_0<|I|/2\), so no intermediate site leaves \(I\) when both endpoints belong to it. Each intermediate translation is injective within each half. Telescoping gives
\[
               V(W f)\le2 C_0\max_y V(h_y).
\]
Choose a maximizing exit. The gains from the two signs add to \(V(h_y)\), so one sign adds at least \(T/(8C_0 L_0)\) elements. Some class gains at least \(T/(8 W C_0 L_0)\). The potential
\[
          \sum_{j=0}^{W-1}\log((s_j+1)/(N_0-s_j+1))
\]
using natural logarithms increases by at least \(1/(16 W C_0 L_0+1)\). For a gaining class below or at half and nonempty use \(T\ge s_j\) in the numerator. Above half use \(T\ge N_0-s_j\) in the denominator, and for an empty class the integer gain is at least one. The potential has range at most \(2W\log(N_0+1)\). Thus within \(B_0\) turns there is an actual progression of step \(W\) and span \(W(N_0-1)\). The next parent may depend on the exit just selected.

## 3. Many chains with adjustable endpoint choices

Let \(n\) count the parents and use
\[
 K=\left\lceil100\Lambda (B_0+2W+10)R/D\right\rceil,\qquad
 \pi=D^{-1/4},\quad
 t=\lfloor\pi\epsilon D/(16Q W m)\rfloor .
\]
Here \(K=O(D^{1/10}\log D)\) for the fixed data. Sample each parent independently with probability \(\pi\) as a possible end parent. Each retained incidence class from Section 1 has at least \(\epsilon D/(8Q Wm)\) distinct neighboring parent identities. The probability it sees fewer than \(t\) sampled neighbors is \(O(1/(\pi D))\) by the variance bound for a binomial. By Markov's inequality for the two counts, there is a choice with at most \(3\pi n\) sampled parents and \(O(n/(\pi D))\) deficient classes. Record lists of \(t\) distinct sampled neighbors with an actual connector to each at every nondeficient class.

For chain interiors discard all sampled parents and deficient classes. This loses at most \(O(Rn(\pi+1/(\pi D)))=o(Dn)\) edges and that much potential. Keep the recorded external links, which are not available as interior links. While potential remains positive, peel again as in Section 1, then grow a path through \(K\) distinct original parents. Start with any retained edge. Exclude earlier parents at every step, losing at most \(m(K+W)=o(D)\) choices even if the path is extended by up to \(W\) extra parents. All turns stay in the arriving sector. Use the adaptive rule of Section 2 on internal turns of a light chain until it succeeds, then take arbitrary exits in the sector. For heavy incidence take arbitrary sector exits throughout. The first and last turns into the recorded external links will be chosen later, in the same residue class as the selected interior contact at the respective end of the path.

**Residue adjustment in the fixed-power case.** On the internal turns use the completed progression. Group the remaining internal switches into sets of at most \(W\) whose total increments are divisible by \(W\), leaving fewer than \(W\) unused. Indeed among any \(W\) increments some nonempty consecutive list sums to zero modulo \(W\) by the \(W+1\) partial sums. Each group, used either entirely short or entirely long, extends the progression without a hole since its increment is at most \(2WR<W(N_0-1)\). Fix leftover turns short. Count the \(K+1\) connector prices \(p\), including those to the two sampled ends. The two reserved end turns can use the arcs of absolute coordinate difference, of low divisible by \(W\). The current progression therefore has a known starting residue \(\rho\) modulo \(u\) before naming the ends.

Extend the interior path by \(j\) more parents, \(0\le j<u\), so
\[
                            \rho+j p\equiv p\pmod u .
\]
This is possible since \(p\) is a power of two. At each step leave by an edge in the **same sector and same residue class** as the arriving contact. Its short linear arc contributes zero modulo \(W\), and the extra connector contributes \(p\). The final turn can still be made in the same class into any of its recorded neighbors. A list of \(t\) end choices is therefore available at both ends, regardless of the adjustment. No claim is needed that \(\rho\) is even. For \(u=1\) simply take \(j=0\).

Delete all sectors of the parents used by the path and repeat. Loss per path is at most \((K+W)R\). Thus there are \(\Omega(Dn/(KR))\) chains, with pairwise disjoint sets of interior parents. Choose one neighbor per recorded end list independently and uniformly. A loop has probability at most \(1/t\). An end parent occurs at most \(R\) times among all the lists because each occurrence costs a different contact on it. For one chain, the expected number of earlier ones selecting the same unordered pair is at most \(2R/t^2\). For one orientation use the sum of intersections with its first list, at most \(Rt\), times \(1/t^2\) for equality there and at most \(1/t\) for equality in the second lists. Thus loops and duplicates can be removed while retaining at least half the chains, since \(R/t^2=o(1)\).

This gives a simple graph of chains on the sampled parents, still with \(\Omega(Dn/(KR))\) edges. Its edge-to-order ratio tends to infinity since \(D/(\pi KR)\to\infty\). The necessary support disjointness is between interiors of chains. All turns through an end parent will be made only after choosing one simple circuit in this graph.

## 4. Physical ranges

Sum the prices along a chain including the two connectors to its sampled ends, but excluding the turns on those sampled parents. We claim the chain supplies endpoints \(a_*,b_*\) with
\[
                       b_*-\Lambda a_*\ge 4\Lambda R              \tag{1}
\]
and every price between them, with step \(W\) in the fixed-power case and step one otherwise.

**Light.** Use Section 2 and the grouping of Section 3 in both light cases. Every ordinary grouped turn has low \(y\le A_i/Q\) and high \(A_i-y\), so its contribution to (1) is at least \(A_i(1-(\Lambda+1)/Q)\ge7D/8\). At most \(B_0+2W+2\) turns are otherwise treated, including construction, leftovers, the two end turns and the possible extension. Their aggregate cost against (1) is at most \(2\Lambda R(B_0+2W+2)\), using the bound \(2R\) on each chosen parent arc low even when long. A progression from Section 2 contains true sums despite being measured relative to a baseline. For type 2 add all connector intervals, obtaining unit step since the total width is at least \(K+1\ge W\). These intervals contribute at least \(-(K+W+1)D/16\) to (1). For fixed powers the same estimate holds for large \(D\) since \((\Lambda-1)p\le D/16\). The definition of \(K\) now gives (1).

**Heavy incidence.** Here \(\Lambda=2\). Use the interval absorption in [logical parent density](LogicalParentDensity.md). Every turn can use either arc. An arc of low \(d'\) has interval width at least \(d'-r_i\), by summing actual slots. At least \(\lfloor K/2\rfloor\) parents are heavy, because two light parents cannot be successive. Order the chain parent lows as \(A_1\ge A_2\ge\cdots\).

If \(A_1\ge8R\), use its long-arc interval of width at least \(3A_1/4-R\). If \(A_2\ge4R\), add its long-arc interval too, of width at least \(A_2/2\). In either case the available interval width exceeds every remaining arc difference. If \(A_1<8R\), use long-arc intervals on \(\lceil32R/D\rceil\) heavy parents, which exist by the choice of \(K\). Each width is at least \(3A_i/4-r_i\ge D/2\). The width again suffices. Each reserved interval has upper minus twice lower at least \(-R\). Every other turn can now add its two arc lows, contributing at least \(7D/8\) as in the light case. The translates of the growing interval overlap, so no intermediate price is lost. Including the connector contribution at least \(-(K+1)D/16\), we get (1).

## 5. Closing at the right residue

At each sampled parent independently choose one residue modulo \(W\) and retain a chain only if its two end contacts have the respective selected residues. Expectation retains \(1/W^2\) of the edges, so some such graph still has edge-to-order ratio tending to infinity. In the two unit-step cases take any simple cycle of this graph. On each sampled parent take the arc of absolute coordinate difference with its full available interval. Its upper minus twice lower is at least \(-R\) even for a heavy parent. Thus (1) gives an independent integer interval at least up to twice its lower on that whole circuit. It hits a dyadic.

In the fixed-power case first keep only the most frequent starting residue of the chains modulo \(2^\nu\), losing a fixed factor. Now take a simple cycle of length \(k\equiv 2^\nu\pmod W\). It exists by [Verstraëte's theorem on consecutive even lengths](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/on-arithmetic-progressions-of-cycle-lengths-in-graphs/4822D9B25EB7BB162D875C107D080973). Indeed a bipartite subgraph still has at least half the edges by an averaging cut. For fixed \(W\ge4\) its average degree eventually exceeds \(4W\), and its girth is at least four, giving at least \(W\) consecutive even lengths. At each sampled parent take the arc of absolute coordinate difference at its low. This adds a multiple of \(W\) no greater than \(2R\).

The resulting real progression has step \(W\), lower \(a\) and upper at least \(\Lambda a\) by (1). Its residue is zero modulo \(2^\nu\) since all chain starts now agree modulo that power and \(2^\nu\mid k\). Its residue modulo \(u\) is \(kp\equiv 2^\nu p\pmod u\) by the variable tail. Thus its residue modulo \(W\) is \(2^\nu p\). Powers \(2^{\nu+j+io}\) with \(i\ge0\) have exactly this residue, and successive powers in this list differ by factor \(\Lambda\). Since \(a\ge K\) grows past \(2^\nu p\), the progression hits one of them.

Each actual cycle in this proof visits each used parent once. Paths through the same chain have the same fixed end contacts. No connector interior is used by two different choices on that cycle. This is a simultaneous physical price test. The powers required in an abstract projection were never called actual cycle lengths without the lift.

## Failure of a longer fixed connector generalization

A fixed cost with an odd factor need not work. Take two disjoint cycles of length \(3k\), put contacts on every third site, and join them in order by private paths of length three. This is a subdivision multiplying every length by three, so all simple cycles miss powers of two. For the **bounded multiplicity** version take any simple \(k\)-regular graph as projection, use one such parent at each vertex and one such path per edge, assigning different contacts to the incidences. The same divisibility applies at contact density \(1/3\). These examples have bivalents and are not claimed to be maximum packings or actual weak singleton failures. They explain why no corresponding assertion for all singleton prices of signed cost at most \(D/16\) was used.

This theorem excludes positive fractions of direct or qualifying contacts at large scales. It does not bound \(q\), eliminate sparse contacts or turn disjoint short cycles into the required long parents.

## Checks

The [finite replay](check_parent_residue_tail.py) computes integer reachability on 16,382 difference sets, propagates actual binary choices alongside the clipped sums for steps with odd factors, tests 37,464 residue corrections and checks the potential on 840 small incidence examples. [Output](check_parent_residue_tail.txt). A separate reader examined the sector and class thresholds, choice of the terminal turns, integer correction constant and use of the actual supports. These checks do not certify the full proof in Lean.
