# Long simple-cycle subspaces with no common divisor and all small residues

30 December 2026 UTC. This strengthens [the near-linear construction](recursive_cycle_subspaces.md). The selected words can all miss the powers by a **macroscopic interval**, while displaying every residue modulo every sufficiently small integer.

## Statement

Fix \(g\ge4\) and \(0<\varepsilon<1/10\). For every sufficiently large r there is a simple 3-connected cubic graph of girth at least g, with
\[
                 n\le r\,2^{O_{g,\varepsilon}(\sqrt{\log r})},
\]
and a rank-r binary cycle subspace W satisfying the following conditions.

* Every edge occurs. Every nonzero word is one simple physical circuit.
* The order n is \((1+o(1))2^j\) for some integer j. Every nonzero length is in
\[
             [(3/4-\varepsilon)n,(3/4+\varepsilon)n]
                         \subset (2^{j-1},2^j).
\]
* The gcd of the nonzero lengths is one. For **every** integer \(k\le\frac13\sqrt{\log_2 n}\), each residue class modulo k occurs among these lengths.

Thus even the absence of a common factor or a small modular obstruction does not suffice to force a dyadic length in a very large subspace of circuits. The [simple-cycle separator degree](separator_planarity.md) is at least r. The graph has additional cycles outside W, to which the length assertions do not apply. In particular this construction does not disprove Erdős–Gyárfás.

## 1. Two observations about labels

Use nonzero binary linear forms as wire labels as in [the four-ended gates](cycle_subspaces.md#2-a-two-wire-construction). The active edges on assignment x are those whose label is one at x. Write \(w(x)\) for their number. The following identities apply to any multiset of E labels.

* If the active fraction on each nonzero assignment is \(1/2\pm d\), the fraction of labels in any subspace of the dual of codimension s is at most \(2d+2^{-s}\). Indeed, average the active fraction on the annihilator. A label outside that subspace is one exactly half the time there, and the lower bound on the mean is \((1-2^{-s})(1/2-d)\).
* If a nonzero label f occurs \(m_f\) times, then
\[
                2^{r-1}m_f=-\sum_x(-1)^{f(x)}w(x).
\]
This follows by summing each indicator separately. Thus any common odd prime divisor of all circuit lengths divides every label multiplicity.

In the trivalent graphs below the number of active vertices equals the number of active edges, because each active vertex has degree two in the word. Therefore an active **vertex** fraction \(3/4\pm d\) gives an active **edge** fraction \(1/2\pm 2d/3\).

## 2. A module of odd cost that restores every active position

Four channels have respective labels \(u,v,w,u+w\) for three independent forms u, v, w. All are oriented locally from input to output. The module consists of two three-channel operations followed by ordinary two-channel transpositions. Each operation is applied in series to the named positions, leaving the other positions alone.

For a cyclic triple of channel names \((i,j,k)\), make three trivalent vertices \(z_i,z_j,z_k\) joined by spokes to a new trivalent center. Attach the output of each channel at its own vertex, and the input of each at the **next** vertex. The spoke label is the sum of the two incident channel labels at the outer vertex. For the triples we use, the three channel forms are independent. Every new vertex has three distinct nonzero forms summing to zero. If exactly one channel is active, it passes by two spokes to its own exit. Two active ones exchange, one going directly and the other by the center. Three active ones rotate forward without using the spokes. Thus the operation rotates the active names in cyclic order, at cost \(0,3,4,3\) occupied vertices for \(0,1,2,3\) active channels. No closed component is introduced.

Apply, in this order,
\[
             (1,2,3),\quad (1,2,4),\quad
             (1,2),\quad(1,4),\quad(2,4),\quad(2,3),\quad(1,3).
\]
Here each pair represents **one** transposition gate. It exchanges when both channels are one, with cost two whenever at least one is one. The following table gives the net routing and the added length. The costs count just the newly occupied vertices.

| \(u+2v+4w\) in integer notation | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| active channels | ∅ | 14 | 2 | 124 | 34 | 13 | 234 | 123 |
| exits, in order of active inputs | ∅ | 14 | 2 | 124 | 34 | 13 | 234 | 123 |
| added length | 0 | 15 | 12 | 17 | 14 | 15 | 18 | 17 |

This module adds eighteen vertices to the graph. The identity action permits insertion on four old edges of those forms, even if some share an endpoint. All sites of the module are fresh. Occupied paths inside are disjoint, since each elementary operation has that property. We will also use a **double gate** on two different labels, a pair of successive ordinary transpositions on them. This restores both positions and adds four vertices, all occupied exactly when at least one of the two bits is one.

## 3. Balanced input marks and balanced padding

Put \(\delta=\varepsilon/10^5,\ \eta=\delta/100\). Use the [recursive construction](recursive_cycle_subspaces.md) before the girth adjustment, with one sweep at the top. We first explain why the input list of directed marks can be made to have active fraction \(1/2\pm\eta\) on **every** nonzero assignment, with the same asymptotic size bound.

Increase the threshold for the leaves by a fixed factor so that every recursive input size s satisfies \(1/(2^s-1)<\eta/2\). This is possible by increasing the factor 8 in the definition of \(r_0\), then taking r sufficiently large. Increase the fixed C in the list length as needed depending on \(\eta\). At a leaf, an independent uniformly chosen nonzero form has mean \(2^{s-1}/(2^s-1)\) on any fixed nonzero input. A list of \(m_0\ge Cs\) deviates in fraction by more than \(\eta/2\) from this mean with probability at most \(2e^{-\eta^2 m_0/2}\). At a merge the two balanced active fractions p and q give XOR mean
\[
                     p+q-2pq=1/2\pm 2\eta^2.
\]
Use the same conditioning on a uniform fixed-size set as in [the list-matching proof](recursive_cycle_subspaces.md#4-matching-the-lists). It costs a factor at most \(m+1\) over the independent model. The probability of no simultaneous hit is at most \((1/2+\eta)^{(1/2-\eta)m}\). These bounds permit a union bound over all the at most \(2^s\) inputs. The one-empty-input cases preserve the other fraction. Nothing else in that construction changes.

For clarity, the concentration estimate used here and below is elementary. A random variable in an interval of length a, centered at its mean, has log moment generating function at most \(\lambda^2a^2/8\), since its second derivative is the variance under an exponential tilt, at most \(a^2/4\). Iterating conditionally gives the two-sided tail \(2\exp(-2z^2/\sum a_i^2)\) at deviation z for a sum of conditionally centered terms with respective conditional range lengths \(a_i\).

Write \(n_0\) for this initial order. It is divisible by four, and all selected lengths are even. Choose N with
\[
                   \widehat n=n_0+4N\ \ge\delta^{-4}(n_0+r).
\]
The exact choice within a factor three of this lower bound will be made below. Independently N times choose two marks uniformly with replacement, conditioned on distinct labels. Insert a double gate at each pair. Repeated uses of a mark take distinct consecutive positions along its wire. Since each operation acts identically on active positions, all the previous routes persist.

By §1 the chance of equal labels before conditioning is at most \(2\eta+2^{1-r}\). For a nonzero assignment of active fraction p on the marks the unconditioned probability of an occupied double gate is \(1-(1-p)^2\). Conditioning changes this by at most the chance of equal labels. Hence the new mean fraction is \(3/4\pm5\eta\). The preceding tail bound and a union bound over all assignments ensure an actual fraction \(3/4\pm6\eta\) simultaneously. The old \(n_0\) sites have negligible influence by our choice of N, giving an overall active vertex fraction \(3/4\pm7\eta\).

## 4. Residues and a primitive list of lengths

Let q be the largest power of two at most \(\sqrt{\log_2 r}\) and let \(m=\operatorname{lcm}(1,\ldots,q)\). We have \(m\le 2^{2q}\). Indeed at a doubling from d to \(2d\) each new prime factor of the ratio of the two lcm values is contributed just once by a power in \((d,2d]\), and it divides \(\binom{2d}d\). To see this, in the count of prime factors of the factorials the term at that prime power is one and the other terms are nonnegative. The product of the binomial bounds gives the assertion. In particular \(m^2=o(r)\), and m is divisible by four for large r.

The edge labels span the dual since the original map from assignments is injective. There are fewer than \(2^r-1\) edges for large r. Thus two labels have a sum f absent from the graph, since otherwise the set of labels with zero adjoined would be a linear subspace. Insert one double gate on these two labels. The new form f occurs exactly twice on its joining edges. All lengths stay even. We preserve this multiplicity through the rest of this section.

Select m triples of independent forms \((u_i,v_i,w_i)\), indexed by \(0\le i<m\), independent also across triples and together with f. Require \(u_i,v_i,w_i,u_i+w_i\) all to be current edge labels. To select one triple, start with the span of f and the earlier triples. It has codimension at least \(r/2\) for large r. By §1 and the balanced active vertex fractions, fewer than one third of the labels counting multiplicity lie in this span. Hence at some vertex **all three** labels lie outside the span, by counting incidences. These give \(u_i,w_i,u_i+w_i\) with the first two independent modulo the span. Choose any edge label \(v_i\) outside the enlarged span. This completes the selection.

For each i choose an assignment \(x_i\) giving value one to \(u_i\) and zero to f and the other members of this independent list. Insert \(k_i\in\{0,1,2,3\}\) copies of the four-channel module of §2 on the indicated four labels so that
\[
                       w(x_i)+15k_i\equiv i\pmod4 .
\]
Every other designated assignment sees these modules empty. Add between 0 and \(m/4-1\) double gates on \(u_i,v_i\), as needed to give length congruent to i modulo m. These operations use forms in the span of the i-th triple, hence never introduce f. The total number of added sites is \(O(m^2)=o(r)\). The sum of the \(k_i\) is even since the old lengths were even and exactly \(m/2\) target residues are odd. Therefore the new graph has order \(\widetilde n=\widehat n+O(m^2)\) divisible by four and even edge count \(E=3\widetilde n/2\).

The lengths now have gcd one. Odd primes are excluded by the multiplicity two of f and §1, and an odd length occurs. On every nonzero assignment the active vertex fraction is \(3/4\pm8\eta\) for large r. Thus the active edge fraction is \(1/2\pm\delta\). Every operation has preserved the single-cycle property and the nonzero trivalent labeling.

## 5. Raising girth while preserving balance and primitivity

We detail the changes to the [linear-size girth adjustment](dense_cycle_subspaces.md#4-raising-girth-with-linear-overhead). Put
\[
    K=6\sum_{j=0}^{g-1}4^j,\quad
    t=2g+2,\quad L=2t,\quad R=(2b)!\,m,
\]
where b is a fixed even integer large enough that
\[
     b>100K+1000,\qquad K(1+\log(2b))/b\le\delta .
\]
Here and in the harmonic sum below an unmarked logarithm is natural. Partition the E old edges into bundles of even sizes h between b and \(2b\). Use \(\lfloor E/b\rfloor\) bundles and put the remainder in the last. Run each bundle through two consecutive strips, each with R copies of a period of t layers. For each layer of the period choose a perfect matching of its h positions and in all copies match the corresponding wires by ordinary transposition gates. The R repetitions cancel the permutation on every active set. Every length increases by a multiple of R.

Choose two old labels p and \(p'\) whose sum \(f'\) is absent, using the same span argument as before. Color the old wires by the classes of their labels modulo the span of \(f'\). Each color accounts for at most \(5\delta E\) positions by §1 applied to the individual labels. Reserve one actual pair with labels p and \(p'\) for one matching in one strip. Require **all other pairs** to have different colors. This will ensure that \(f'\) occurs exactly R times, on the replicated joining edges of the reserved pair.

### Initial choices

Randomly permute the E old edges into the bundle positions. Conditional on this, choose uniform independent perfect matchings within each bundle at each of the L layers, before repetition. These provisional choices will be repaired. At one fixed layer the aggregate matching of E wires is a uniform perfect matching by permutation symmetry. For an assignment with a active wires the expected fraction of occupied pairs is
\[
                  1-\frac{(E-a)(E-a-1)}{E(E-1)}=3/4\pm2\delta
\]
for large E. A transposition in a uniformly shuffled list paired by consecutive slots changes this fraction by at most \(4/E\). On exposing the list one item at a time the conditional means corresponding to different choices at one step differ by at most this amount, by coupling completions by a transposition. The tail estimate of §3 thus gives failure probability at most \(2e^{-\delta^2 E/8}\) for deviation greater than \(\delta\). A union bound over L layers and \(2^r\) inputs suffices by the lower bound on \(\widehat n\). We may require occupied fraction \(3/4\pm3\delta\) at every layer for all nonzero assignments.

Also require that the fraction of all \(LE/2\) provisional pairs with equal colors be at most \(100\delta\), and that the number
\[
                T=\sum_{\text{bundle }B,\ \text{color }c}
                                     \binom{n_{B,c}}2
\]
of same-color pairs of positions in the same bundle be at most \(100\delta bE\), where \(n_{B,c}\) is the count of color c there. The expected fraction in the first condition is at most \(6\delta\), and the expectation of T is at most \(6\delta bE\), since each random pair has probability at most \(6\delta\) of equal colors. Thus these two requirements fail with probability at most \(0.12\) altogether.

### Repair of bundles

First use only the initial permutation, independently of the provisional matchings. Reduce all \(n_{B,c}\) to at most \(\lfloor0.39h\rfloor\) in a bundle of size h by swapping any overfull color c with a position elsewhere. Choose a color unsaturated in B and a bundle unsaturated in c. At most two colors are saturated in B, of total global size at most \(10\delta E\). The total size of the bundles saturated in c is at most \(5\delta E/(0.39-1/b)\). This leaves suitable positions. No swap increases another overload, so the number of swaps is at most the initial number of positions in overfull classes, bounded by \(2T/(0.39b-1)\). Finally put the two designated wires in one bundle by at most two further swaps, so all counts are still at most \(2h/5\). In all, at most \(1300\delta E\) positions have changed for large E.

### Repair of matchings

Use the contracted graph and distance test of [the girth proof](dense_cycle_subspaces.md#4-raising-girth-with-linear-overhead). Every matched pair identifies two current layer sites into one four-valent vertex. Each identification is made in all R copies of that layer in this strip. The graph initially consists of long subdivided edges. At all times the copies are mutually at distance at least g, and there are at most three contexts up to distance \(g-1\). Indeed an internal copy sees only the periodic partial strip, and of the other copies only the first and last can see a boundary. Externally connecting the two ends of a strip requires crossing another full strip because one end is an interface. Thus for any wire at most K position names of that layer can be at distance below g in any copy.

Process the designated bundle first, discarding all its provisional pairs. In one layer at least g steps from both ends of the period first insert the reserved pair. Before any identifications the two different wires there are far apart in every copy. All remaining identifications must avoid same-color pairs. For all other bundles in order, process the strips and period layers in turn. Expose the provisional pairs one at a time in each layer. Keep each with different colors whose identification preserves girth at least g. The latter test can fail only if the two positions have distance below g in some copy, since a new short cycle meets at most one copy.

Even for the adaptively accepted partial matching, the next partner of the first still unexposed position is uniform among the other still unexposed names of the provisional matching. Conditional on the permutation and bundle repair, the expected number rejected for the distance test at this layer is at most
\[
                     K\big(1+\log(2b)\big)
\]
by summing \(K/(h-2j-1)\) over \(0\le j<h/2\). Thus the expected number of these rejections globally is at most \(\delta LE\). With probability at least \(0.98\) their fraction of all provisional pairs is at most \(100\delta\). These estimates are taken **before** conditioning on the successful initial choices above, performing the same bundle repair regardless of its total cost. The union bound gives a simultaneous realization.

Complete each layer before proceeding to the next. Every missing pair can be filled at cost of dropping at most one already retained pair, without undoing the reserved pair. Here are the details. Match any two free positions of different colors that are far in all copies whenever possible. If this stalls, let u be the number free, at least two. If all free colors differ then \(u\le K+1\), so there are more than \(2K+1\) already matched pairs. Choose one other than the reserved pair whose site is far from both of two selected free positions in every copy. Its two colors differ, so there is an orientation allowing two new pairs of distinct colors. If two free positions have a common color, at most K free positions have other colors. At least
\[
                (h-u)/2-(2h/5-u+K)>2K+1
\]
matched pairs then avoid the common color. Again an unreserved far pair is available. Undo that pair and match its two ends to the two free positions. The two old ends are far apart after undoing, since a short path would previously have made a short closed trail. Distances to the free sites cannot decrease by undoing. A new short cycle using just one identification would join a far pair, and one switching at both would similarly join a far pair on at least one of its portions. This is the [two-pair argument](cycle_subspaces.md#filling-the-layers). In either case one more pair is filled. The reasoning also fills the designated bundle under its one fixed pair.

### Counts

Of the provisional pairs over all L layers, a fraction at most \(2600\delta\) was affected by the permutation changes. Thus the fraction conflicting by color after the swaps is at most \(2700\delta\), and the fraction rejected for distance is at most \(100\delta\). The whole designated bundle accounts for \(o(1)\). Filling the gaps loses at most one additional pair per gap. The fraction of occupied pairs, averaged over all L layers for any nonzero assignment, consequently differs from the starting fraction by at most
\[
                     2600\delta+2(2800\delta+o(1)).
\]
One occupied pair contributes two occupied sites in each of R copies. Hence each nonzero assignment occupies \(3/4\pm\varepsilon\) of the new sites. The same bound holds on the old sites by §4.

After expanding identified vertices into the ordinary transposition gates, contraction of the joining edges sends any cycle to a nonempty closed trail. The joining edges form a matching, so the trail has at least g edges. All labels are nonzero and span planes at each trivalent site. This gives simplicity and 3-connectivity by [the label cut argument](cycle_subspaces.md#connectivity-follows-from-the-labels). The single-cycle property persists by the action of each full strip. The R special occurrences of \(f'\) show via §1 that any common odd prime of the lengths divides R. Every length was preserved modulo R, so this contradicts the previous gcd one. Since \(m\mid R\), the designated residues also persist, including an odd one.

## 6. Order and choice of N

The final order is exactly
\[
          n=\widetilde n+L R E=(1+3tR)\widetilde n.
\]
Let \(2^j\) be the least power of two at least
\[
                     (1+3tR)\delta^{-4}(n_0+r).
\]
Choose N minimally so that \((1+3tR)\widehat n\ge2^j\). This meets the bounds in §3. The rounding error in \(\widehat n\) is below four and \(\widetilde n-\widehat n=O(m^2)=o(r)\). Therefore \(2^j\le n\le(1+o(1))2^j\), giving the strict dyadic gap in the statement. Since \(m\le2^{2\sqrt{\log_2 r}}\), the near-linear order bound holds, and \(q\ge\frac13\sqrt{\log_2 n}\) for all sufficiently large r. This proves the simultaneous residue assertion.

The [local checker](check_primitive_cycle_subspaces.py) and [receipt](check_primitive_cycle_subspaces.txt) test routing and the residue adjustment at the level of actual trivalent sites. The large-order sampling and girth arguments are written proofs.
