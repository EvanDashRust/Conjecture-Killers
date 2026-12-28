# Pass 386 — Raising the persistent distinct-linkage exponent to every alpha below 1/7

28 December 2026 UTC. Written refinement of Mabel's gap-free ladder and persistent-linkage argument, with exact rational controls. Under its stated physical and smaller-order comparison inputs, the previous sublinear budget M^(1/2000) of removable sites can be strengthened to **M^alpha for every fixed 0<alpha<1/7**. For example alpha=7/50=0.14 gives a 280-fold improvement in the exponent. The proof is still noneffective in the absence of a fixed relative gap ratio. It does not bound the actual unknown circumference M. Also sharpen the three-zone contact path cap of Pass 385 from 66B+1 to 5B and record the new first-departure screen.

## 1. Named inputs and what is changed

Use Mabel's [gap-free six-rung setup](https://github.com/EvanDashRust/Conjecture-Killers/blob/b847e0126a015d864f1191ce5f0980b6ecdf5dde/Research/Erdos64/work/astra63/gap_free_ladders.md) and [growing-label argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/b847e0126a015d864f1191ce5f0980b6ecdf5dde/Research/Erdos64/work/astra63/growing_labels_no_ratio.md). Work in an actual opened atom attaining the largest logical circumference M across the derivation of an ordinary body below N. The full smaller-body singleton comparison is available for fresh folds as in the cited proofs. The polynomial true price bound and maximum logical path length M^2 are named inputs. As in that argument, a fixed power can be carried by at most one private proper opening per pair of labels, and its projection has at most 2h edges by the full comparison (not h^2). All simple choices have prices at most a polynomial in M. Thus the cost of disjoint bad objects closed to their labels is O(Z), with

    h <= 2M^alpha+2,      Z=h log_2(2M).

We do **not** change the logical scale comparison, support construction, marked-region laws, or the disjointness of the four-window, six-rung, dispersion, unary-group and final-bin tests. In particular different failed stages need not supply mutually disjoint objects; each independent use of the fixed-power count is separate. The two changes are:

1. Reparametrize the local savings dispersion proof to obtain much smaller toggles on each surviving ladder, using the actual same parity grids already available.
2. Balance the exponent of the final independent bins against the larger permissible label budget.

No new theorem is assumed about arbitrary numerical menus, physical volumes, or uniformity of the noneffective limiting steps.

## 2. A stronger local savings dispersion estimate

In the [signed-savings dispersion argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/b847e0126a015d864f1191ce5f0980b6ecdf5dde/Research/Erdos64/work/astra63/logical_ladders.md#the-signed-savings-and-final-closure), let D be the logical rung scale and L=log_2 D. All retained long and adjusting lower costs are O(D) after the actual six-rung trim. There are at least a constant times D/L^3 rungs in a matched dense ladder. Rail widths are O(D), access prices at most 8D^(3/2), the three parity bits are fixed, and the same finite adjusting menu is present at each retained rung. Retain the exact physical weave: first and last actual x-accesses, private consecutive rung-pairs, and disjoint rail turns.

Choose fixed parameters

    0<rho<1,   0<tau<sigma,   rho(1+sigma)<1,
    integer C with C rho tau>3.

Here C is a logarithmic exponent, not the longest cycle. Let the savings-width parameter u range over

    D^(-1/2) <= u <= L^(-C),       a=u^rho.

We claim that an interval of savings of width uD cannot contain at least aD indicated rungs unless this entire ladder pays one genuine power opening (or already gives a dyadic at a repeated label). The earlier parameter choice was a=u^(1/3) and u>=D^(-1/12). Here the proof below works uniformly over the deeper range.

Suppose aD savings are concentrated. Partition the span coordinates y_i-x_i into intervals of width a^sigma D, as in the original proof. There are O(a^(-sigma)) bins, so one contains Omega(a^(1+sigma)D) indicated rungs. Consecutive spans differ by at least two, so the full consecutive cluster in that bin has at most a^sigma D+1 rungs, and each rail width in the cluster is O(a^sigma D).

Take the first and last f indicated rungs in that cluster, with

    f=floor(c a^(1+sigma)D),

c a sufficiently small fixed positive constant, separated by at least f intervening ranks. The savings tolerance is uD=a^(1/rho)D=o(f), since 1/rho>1+sigma. Therefore the earlier and later chosen adjusting prices differ by at least f and at most O(a^sigma D), exactly by subtracting the savings difference from the span difference. Pair them one-to-one.

Reserve r=a^tau D+O(1) other rungs outside this cluster, with the same parity adjustment as the original proof. This is possible: both r and the entire cluster size are o(D/L^3), uniformly since a<=L^(-C rho) and C rho tau>3, sigma>tau. The r genuine common menus give the even grid of width at least r-O(1) from the bounded baseline offset. Switch the f paired choices one at a time. Their baselines differ by O(a^sigma D)=o(r); the rail turns within the cluster have the same bounded total displacement as before. The final baseline gains at least f^2-O(a^sigma D). Crucially,

    a >= D^(-rho/2),
    f^2/D >> D^0  because 1-rho(1+sigma)>0.

In fact f^2 is at least a fixed positive constant times D^(2-rho(1+sigma)) for sufficiently large D. Hence the overlapping even grids fill width much greater than D. Add unused rungs in actual consecutive long pairs as before. Each insertion shifts the baseline by O(D), so these grids overlap. Initially the price is O(D^(3/2)+D(r+f)+D)=o(D^2/L^3). Finally it is Omega(D^2/L^3), by the number of retained long rungs. Thus the union contains a dyadic; even parity of all four kinds of grids is unchanged because the same three terminal and rung bits were retained. This is one actual simple physical opening between the two endpoint accesses. We use exactly the original pair/rail geometry and only change how many indicated rungs and reserve rungs are selected. There is no simultaneous use of alternative routes through the same support.

This proves the strengthened dispersion claim. The strict inequalities in the parameters guarantee all the estimates uniformly for u in its indicated range: a tends to zero uniformly; f and r diverge at the lower endpoint; the relative errors uD/f and a^sigma D/r tend to zero.

### Consequences for the saved small toggles

Since C rho>3, put u=L^(-C). A surviving ladder with Omega(D/L^3) savings cannot have total range <=D/L^C: that would concentrate at least aD of them. Thus its savings range is at least D/L^C.

Choose a fixed theta satisfying

    theta > 1-rho/2       (hence theta>1/2),
    theta<1.

Partition the O(D) savings range into bins of width D^theta. Some bin contains Omega(D^theta/L^3) savings, more than D^(1-rho/2) for large D. At u=D^(-1/2), the dispersion assertion implies that their spread is greater than D^(1/2). Consequently two savings in each retained ladder differ by an amount in

    [D^(1/2), D^theta].                                  (1)

The earlier proof used [D^(11/12),D^(79/80)]. The considerable improvement of the **upper** toggle size is what allows the final label budget to grow. Decreasing the lower toggle size is safe because we will still have more than D^theta adjustable blocks, and theta>1/2.

At each matched ladder, if either needed dispersion consequence fails, the proof supplies a genuine power or an immediate dyadic. Choose only one such failure witness over all possible u, then discard that whole ladder. The existing disjoint-ladder projection bound pays O(Z) ladders, with no global monochromatic thinning.

## 3. Closing many independent bins with the new log exponents

Fix alpha with 0<alpha<1/7. Choose constants beta and q satisfying

    (1+alpha)/2 < beta,
    alpha+1.5 beta <1,
    (1+theta) beta < q <1-alpha.                        (2)

The existence of these choices with the local parameters will be verified in Section 5. Write h<=2M^alpha+2 as above. The preliminary monochromatic **scale-only** test of the growing-label proof still applies without changing any actual paths. At a dyadic D a dense ladder has at least D/L^3 rungs. At least Omega(D/(h L^3)) have the same actual label at their low access price. Use their two extreme accesses and the real long logical rungs, splitting the rail only at that label if necessary. The resulting logical cycle length is Omega(D^2/(h L^3)), so

    D <= M^beta                                            (3)

eventually: otherwise it exceeds M since 2 beta-alpha>1. This test only uses a common label to bound scale. We then return to the full family and do not lose a factor h in any later count.

All of Mabel's subsequent discards still satisfy their stated bounds. In detail:
* The rail partition has O(M/D+h+1)=O(M/D) bins, cutting at labels, the opening, and the exceptional edges.
* Four-position losses O(M/sqrt D +D(h+1)+D^(3/2) Z) are o(M/L^2). The last inequality uses alpha+1.5 beta<1; the other terms use alpha+beta<1 and D->infinity.
* The O(Z) six-rung and dispersion deletions are o(M/(D L^6)).
* The unary runs retain the original groups of ceil(L^5) nodes and the original signed-span threshold D^2/L. Their count O(L^5(h+1+Z)+M L^6/D^2) is o(M/(D L^6)). This part never used the small-toggle parameters, only the real consecutive insertion of long pairs and the initial fixed-menu grid.
* Thus the original leaf-hull lower bound M/(D L^12) and all its disjointness conclusions remain.

For the final bins take Q_bin=floor M^q in chosen lower cost, cut at every break as before. Boundary losses O(M/Q_bin+h) and poor-bin losses O(M/(D L^13)) are negligible. The number of productive disjoint bins is

    Omega(M/(Q_bin L^12)) >> Z,

since q<1-alpha. Each has Omega(Q_bin/(D L^13)) endpoint candidates after spacing alternately with adjustable blocks and retaining the common parity. The adjusted coordinate range remains O(Q_bin), because the total actual increment per used block is O(D) and at most O(Q_bin/D) complete hulls can fit. The only different spacing is the new lower bound D/(2L^C), from half the savings range of each intervening adjustable block. The signed midpoint still represents a midpoint of two real positive path lengths.

### Adjusting the final dyadic subdivision

Keep the original discarded-last-candidates exponent J=16. Increase the desired endpoint accuracy exponent from 40 to K=C+40. Thus we seek adjusted difference within U/L^K of a dyadic U, with at least floor(U/(D L^16)) adjustable blocks between the selected endpoints. The dyadic range is again U>=c Q_bin 2^(-(log_2 L)^3). The count for the discard of last candidates per U/4-cell is unchanged, O((1+(log L)^3)Q_bin/(D L^16)), negligible against Q_bin/(D L^13).

In the subdivision proof, use at least 2L^K equal children per tested parent, paired by the half-parent translation. If no such difference exists, at most half of those children are occupied, at every subdivision. Take ceil(K log_2 L) rounds. The local spacings are at least D/(2L^C), and the final cell width is Q_bin * 2^(-O(K^2(log L)^2)), much larger than D by (2)–(3); every tested U lies above the required lower cutoff eventually, since K is fixed. The count of surviving candidates is then

    O(Q_bin L^C/(D L^K))=O(Q_bin/(D L^40)),

contradicting the available Omega(Q_bin/(D L^13)). This simply repeats the dyadic selection argument with its log parameters changed; it does not demand a new numerical spacing property.

Write r for the number of adjustable blocks in the selected interval. From its lower estimate and (2)–(3), for every fixed A,

    r/D^theta >> L^A,

because q-(1+theta)beta>0 absorbs all the fixed powers of L and the loss 2^(-(log_2 L)^3). This is the only needed power saving on r.

Reserve ceil(r/L^(C+2)) of these blocks for the small savings pairs of (1); use the extremes in the others. The initial even grid of width r-O(1) absorbs every reserved toggle of size <=D^theta. The cumulative width of those reserved toggles is much greater than D because each is at least D^(1/2) and theta>1/2. Hence all remaining O(D) changes are absorbed. The unrestricted range has width at least rD/L^C. The restrictions cost only O(Dr/L^(C+2)+D) near the extremes. The total endpoint approximation error, including both accesses, is bounded by

    O(Dr/L^(C+2)+D+D^(3/2)+U/L^K)
              = o(rD/L^C).

For the D^(3/2) term use r >> D^theta L^C and theta>1/2; for the final term use r>=floor(U/(D L^16)) eventually, giving L^(16+C-K)=L^-24. Thus U lies within the actual even grid. This is again one genuine power passage in each productive bin, using only that bin's rail and private supports and avoiding other labels. Equal endpoint labels give a simple dyadic cycle, otherwise the tests are proper openings. The distinct bins therefore contradict the O(Z) power-opening budget.

We have proved the per-scale sparsity result with h<=2M^alpha+2. Summing the same M/L^2 tail over divergent dyadic scales gives o(M) long supports without a factor h. No relative-gap hypothesis entered.

## 4. Transfer to persistent distinct high-degree targets

The other parts of the growing-label argument, including flagged groups, bounded-radius padding, return-core cuts and the final score-maximized rim, only require the label costs O(Z log^2(2M))=o(M) and the new long-support sparsity conclusion. They were already extended from fixed h to growing h in the original proof. Our stronger exponent alpha<1/7 still has all these costs o(M); no off-core degree bound is introduced. Thus, conditional on the same gap-free ladder, local-limit and full smaller-order comparison inputs, a maximum-circumference opening cannot have bounded degree within its return core after deleting <=2M^alpha+2 labels if M is sufficiently large.

Use Mabel's [persistent linkage](https://github.com/EvanDashRust/Conjecture-Killers/blob/b847e0126a015d864f1191ce5f0980b6ecdf5dde/Research/Erdos64/work/astra63/persistent_linkage.md) Menger step verbatim. Fix Delta>=3, m=floor M^alpha, and any S with |S|<=m. Let A_S be the surviving sites of a longest cycle and D_S its induced return core. If at most m disjoint paths link A_S to distinct vertices of degree >Delta inside D_S, vertex Menger supplies a separator Y of size <=m. Adjoin S,Y and the two incoming ends. The smaller return core lies within D_S-Y, and every one of its sites reaches a remaining A site there. It cannot retain a vertex of original D_S-degree >Delta; hence its degree is at most Delta. The strengthened growing-label contradiction now applies since H has at most 2M^alpha+2 sites.

Consequently the persistent linkage conclusion becomes

    lambda_(D_S)(A_S, {x : deg_(D_S)(x)>Delta}) > floor M^alpha,
    simultaneously for every S of size <=floor M^alpha, every fixed alpha<1/7,
    at sufficiently large M under the named hypotheses.                   (4)

This is a stronger necessary obstruction for a hypothetical growing family. In particular the required targets are genuinely distinct again after removing a growing power of M sites. It remains noneffective without fixed relative gaps. No arbitrary finite first departure or unconstrained first failed body has been excluded by (4).

## 5. Existence of all parameter choices, and an explicit example

For any fixed 0<alpha<1/7, the strict slack

    1-alpha - (3/2)*(1+alpha)/2 = (1-7alpha)/4 >0

allows theta just above 1/2 and beta just above (1+alpha)/2 satisfying (2) for a suitable q. To realize that theta as a toggle exponent, choose sigma>0 sufficiently small, rho=1-2sigma, tau=sigma/2, and theta=1/2+2sigma. Then rho(1+sigma)<1, theta>1-rho/2, and all positivity requirements hold. Take integer C>3/(rho tau). These are fixed constants, not functions of the unknown M. They can be chosen rational whenever alpha is rational; for any real alpha<1/7 choose a rational strictly between alpha and 1/7 and use the stronger rational exponent. This proves the claimed parameter regime. At this point the exponent barrier 1/7 is from balancing the scale weave with the D^(3/2)Z losses and the final small-toggle bin cost; we make no claim at equality, or of optimality of that barrier for other arguments.

For a concrete instance that keeps the constants explicit, take

    alpha=7/50=0.14, beta=57001/100000=0.57001,
    q=8599/10000=0.8599,
    rho=197/200=0.985, sigma=1/100, tau=9/1000,
    C=400, theta=127/250=0.508, K=440.

The exact margins include:

    1-rho(1+sigma) = 103/20000 >0,
    C rho tau-3 = 273/500 >0,
    theta-(1-rho/2) = 1/2000 >0,
    theta-1/2 = 1/125 >0,
    2 beta-alpha-1 = 1/50000 >0,
    1-1.5 beta-alpha = 997/200000 >0,
    1-alpha-q = 1/10000 >0,
    q-(1+theta)beta = 8123/25000000 >0.

These strict power margins dominate the fixed logarithmic factors asymptotically, even though the threshold may be very large. The [independent exact arithmetic control](Pass386Control.js) also checks explicit constructive rational choices approaching alpha=1/7 and the altered log powers. This is not a computation of the limiting threshold.

## 6. Sharpening Pass 385's contact span to 5B

The same hypotheses of [Pass 385](Pass-385.md) suffice for a simpler sharper local bound, useful in a finite contact screen. Its same-zone fixed price window was [B,4Q-B], with Q=P/2>500B^2. A run of B (rather than 6B) cheap ears with only same-zone turns already has actual price in [B,2B^2], so is prohibited when a spare reference arm is available.

In either the fixed-price or short chosen-interval bank, consider the first whole-ear prefix reaching total mass at least five. **Before the final ear** the mass is at most four, so there are at most four positive events and at most five zero runs. It has at most 5(B-1)+4=5B-1 ears; appending the final turn and ear adds just one projected edge. This remains true even though the last step can jump to mass ten in the wide bank or eight in the fixed bank. When m>=5B+2 a spare reference exists for every such prefix. The actual lower error bound is now at most 10B^2+11B and the upper error at most 11B, within the existing Q margin. The nonpower base argument and the 23-state control of Pass 385 still reject exactly the corresponding path.

If no prefix reaches mass five, a large family path has at most four positive events and five zero runs, length <=5B-1. If m<=5B+1 the arm-simple path bound is trivially <=5B. Therefore under the same Pass 385 assumptions the global contact-bank path and cycle bounds improve to

    simple path <=5B,    simple projected cycle <=5B+1.

The breadth-first trace bound can use L=5B and its actual trace degree 2(k-1). This improves a local finite-screen exponent; it is not a bound on the whole atom or on a long excursion outside the two banks.

## 7. The finite first-departure screen and its remaining obligation

Mabel's other new result is the [first-departure reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/89a264adca4404aab77edd4b5d9ed9b79767e2cf/Research/Erdos64/work/astra63/first_departure.md), updated at [68c322e](https://github.com/EvanDashRust/Conjecture-Killers/commit/68c322e23444777c78dcd398a351d2d37bc1bb2a) with all nine physical paid-join transitions checked on 251 strict synthetic substitutions. It bounds the order of a deepest first occurrence failing one of W, fixed raw gap ratio or sparse longest-cycle linkage, even without assuming those properties on the unknown surrounding host. The occurrence may be a strictly smaller **passing** ordinary body, and the proof uses two successive regional procedures with fixed inputs only after the previous descendant bound. The two empty rounds and final full screen remain unevaluated.

At an order-then-edge minimum failed singleton, a proper passing departure must resist exact-menu subset replacement, including changing the sum of its two exterior join costs. This is a concrete next way to attack the remaining finite list, not an already verified bound on the whole least singleton failure. The present strengthening of the noneffective linkage condition is complementary; it does not make either regional search automatically succeed or rule out an irreducible passing departure.

The [receipt](Pass386Control.json) records all exact margins, 1,000 constructive parameter instances approaching 1/7, six log-margin checks and 5,000 local prefix/scale checks. These are arithmetic controls, not a replay of the full gap-free ladder/local-limit dependencies and not Lean verification. No claim of an evaluated finite threshold is made.

**Unrestricted logical circumference and Erdős #64 remain open.**
