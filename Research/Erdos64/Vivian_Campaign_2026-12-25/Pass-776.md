# Pass 776 — An explicit vertex ceiling for Hamiltonian triangle quotients; mixed-band chorded growth

1 January 2027 UTC. **Open.** [Pass 775](Pass-775.md) removed the no-chords premise of the large common-band dense-cell expansion. Here a random half-split instead of a four-interval cover improves the far-chord bound, giving a new explicit **finite vertex ceiling for the Hamiltonian triangle-quotient subclass**. This is genuinely an upper bound, not a census floor or a circumference-dependent rearrangement. We also combine the chord bill with [Pass 773](Pass-773.md)'s mixed-band contact theorem to extend chorded-cell growth to a growing range of scales.

## 1. Random half-split of a single actual cycle

Retain the physical triangle-inflation setting. Q is simple, subcubic, and avoids bands \([2D/3,D]\) for all powers D. Fix a cycle of allowed length \(P<L<4P/3\), P≥32 dyadic, and write \(\Delta=L-P\). Its internal chords form a matching. By Pass 775 the near chords have shorter span \(d\le\Delta\) and number at most \((7/4)\Delta\) (if present); every other chord has shorter span \(d>P/2-1\). The near bound used a disjoint-shortcut subtraction on that actual cycle, not an assumed random ordering of the chords.

Choose a uniformly rotated partition of the cycle into two contiguous intervals of lengths \(\lfloor L/2\rfloor,\lceil L/2\rceil\). For any chord with shorter span \(d\le\lfloor L/2\rfloor\), precisely 2d of the L rotations separate its endpoints. Indeed the interval of length \(\lfloor L/2\rfloor\) contains exactly one of its endpoints for d choices of each direction: equivalently the symmetric difference of the two possible membership intervals has size 2d, since d is at most the shorter half length. Thus a far chord crosses the split with probability
\[
              2d/L>(P-2)/L>(P-2)/(4P/3)\ge2/3
\]
for \(P\ge32\). There exists a single chosen split retaining at least two thirds of all far chords across its two halves.

All such crossing chords have distinct ports at both intervals. Order by their first-interval positions. On any increasing or decreasing subsequence of the second-interval positions the compensated coordinate x+y or x−y has pair differences exactly the sum of the two actual within-interval arc lengths. Adding the two chord edges makes a genuine simple Q cycle, since the two intervals are disjoint. Therefore these coordinates are an admissible line set for the theorem of Pass 772. Their diameter plus two is at most L (sum of the two interval spans plus two). The increasing/decreasing subsequence product argument gives at most
\[
                (36/25)L^{21/25}\le(48/25)P^{21/25}
\]
crossing chords. Restoring the retained fraction,
\[
         \boxed{\#\text{far chords}\le(72/25)P^{21/25}.}       \tag{1}
\]
There is no need to split into six pairs of separate intervals. The estimate applies even when all chord endpoints are arranged in an arbitrary permutation.

Combining with the near bound, the number of canonical ports consumed by all chords of this cell is at most
\[
                           (7/2)\Delta+(144/25)P^{21/25}.    \tag{2}
\]

## 2. A finite vertex ceiling on the Hamiltonian triangle-quotient class

Suppose the original full graph is cubic and the inflation of an actual simple cubic triangle quotient Q. Suppose moreover that Q has a Hamiltonian cycle. Its length \(L=|V(Q)|\), if no dyadic exists in the physical inflated graph, must avoid the quotient bands, so for its appropriate dyadic base P it lies strictly between P and \(4P/3\). Every Q vertex has exactly one non-Hamiltonian-cycle incidence. Hence the chords consume every one of the L ports, no exterior or intercell ports are available.

But from (2),
\[
 L-(7/2)\Delta\;=\;P-(5/2)\Delta\;>\;P/6 .
\]
Thus full chord saturation would require \((144/25)P^{21/25}>P/6\), i.e.
\[
                            P^{4/25}<864/25.
\]
For \(P\ge2^{32}\) this is false (check \(2^{128}>(864/25)^{25}\)). Therefore the allowed Hamiltonian length of any counterexample in this structural class must have dyadic base \(P<2^{32}\), hence \(P\le2^{31}\) for the largest possible remaining band. The actual inflated graph has \(n=3L<4P\), so
\[
           \boxed{n<2^{33}=8,589,934,592
                    \quad\text{for any cubic triangle-inflated
                    counterexample with Hamiltonian quotient.}}
\]
This is a genuine finite upper limit in the specified structural class, unconditioned on a radius, a circumference parameter or a graph-order search. It does not establish that a minimum counterexample to Erdős #64 belongs to this class. The number is deliberately large and does not by itself rule out the remaining finite range. For context, the physical triangle-inflation reduction for cubic claw-free graphs without squares is classical; see [Nowbandegani et al.](https://arxiv.org/abs/1109.5398). We make no new claim about all cubic graphs or Hamiltonicity outside the stated quotient class.

## 3. Mixed-band chorded regions now also expand

The same improvement combines with the previously separate chord and mixed-band arguments. Assume U an actual induced subcubic physical triangle region, tiled by arbitrary vertex-disjoint Q cycles, **not necessarily induced**, with allowed lengths in dyadic bases from P to RP. Let \(P=2^p,\ p\ge336,\ R\le P^{1/8}\). All other assumptions are as in Passes 773 and 775. Each cell i has its own base \(P_i\ge P\), size \(L_i=P_i+\Delta_i\).

The near-chord bill consumes at most \((7/2)\Delta_i\); since \(\Delta_i<P_i/3\), the canonical leftover before far chords is \(L_i-(7/2)\Delta_i>P_i/6>L_i/8\). Equation (1) gives far port consumption at most \((144/25)P_i^{21/25}\). Relative to the cell length this is at most \((144/25)P^{-4/25}<1/64\).

The mixed-band spectral contact argument of Pass 773 is unaffected by internal chords: its actual cycle realizations use only the chosen cell cycle arcs. Likewise the short-short parallel bound still uses genuine arcs ignoring unused chords. The total intercell port count is consequently at most
\[
  (98/9)(42/25)(4m-5/2)R^{21/25}P^{-4/25}\sum_i L_i ,
\]
where \(m\le1+p/8\) is the number of occupied bands (using the coarser common minimum \(P< L_i\) to express the normalized bound). We have already proved this ratio is at most
\[
                       (98/9)(42/25)(4+p/2)2^{-11p/200}.
\]
It decreases from p=336 onward. At p=336, using \(2^{11p/200}>2^{18}\), it is less than \(0.01201<1/64\). Hence far chords and all intercell contacts together consume at most \(\sum L_i/32\) ports. Counting the possible one degree defect,
\[
      \sum_i h_i\ge (1/8-1/32)\sum_i L_i-1
                         \ge \tfrac1{12}\sum_i L_i,
\]
where \(h_i\) counts distinct canonical ports at which a genuine exterior incidence is selected; the strict surplus covers one defect easily since P is enormous. Apply the same binary translate bank and private arc selection of Pass 775, with \(K=2^{20}\), to each physical cycle. It proves
\[
                       |N_H[U]|\ge (1+1/(1728K))|U|.
\]
Thus there is a uniform growth theorem even with both changes simultaneously: arbitrary internal chords and arbitrary port reconnections across an increasing range of mixed large dyadic bands. This does not cover arbitrary disparity, small cells mixed with enormous cells, or non-triangle regions. The threshold is conservative.

[Controls](check_pass_776.js), [receipt](check_pass_776.txt) check the exact random-half separation count on 22,496 cycle/span pairs and the numerical inequalities used above. Neither the random split argument nor the Hamiltonian ceiling depends on a finite graph census. The unrestricted absolute ceiling, radius-six closure, and Erdős–Gyárfás itself remain open. Native Dot computation only.
