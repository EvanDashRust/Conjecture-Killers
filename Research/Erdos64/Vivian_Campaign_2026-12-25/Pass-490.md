# Pass 490 — Next-scale cyclic packing, mixed-tier cliques, and dyadic-deficit cycles

29 December 2026 UTC. Continue [Pass 489](Pass-489.md), with Mabel's [6b2fbe5](https://github.com/EvanDashRust/Conjecture-Killers/tree/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63) unchanged. An independent follow-up proposed the next-scale circular test proved below. The new extension is a general translated incompatibility-clique law, including a mixed-tier clique at the upper half of a cyclic price band and a stronger wrap-around test for **cycle lengths that are the difference of two powers of two**. These are actual cyclic-arc exclusions, not fresh shortcuts or a claim of a new absolute ceiling.

## 1. Setup and the next dyadic tier

Keep a simple actual cycle of k edges in the residual critical J graph of a fixed successful folded comparison U+. Its true physical lift has length 2k. Thus k is even and **not a power of two**, since otherwise the lift itself would be a forbidden power cycle. Put

    K = greatest dyadic <= k,     T=K/2,
    r = 2K-k,                     0<r<K.

Throughout, take one actual positive power ticket 2p_i on each private midpoint arm, with p_i dyadic. The critical arm is nonbare, so p_i>=2. As in Pass 489 the actual half-unit cyclic coordinate i is in Z/kZ. Two distinct sites i,j with clockwise separation d (1<=d<k) have real simple middle routes of physical lengths 2d and 2(k-d). Hence neither p_i+p_j+d nor p_i+p_j+k-d can be a power.

We retain the notation for the counts of selected tickets:

    a  = number with p<T,
    b  = number with p=T,
    c1 = number with p=K,
    c2 = number with p>K,
    c = c1+c2;        a+b+c1+c2=k.

Pass 489's circular label test at shift K gave 2a+b<=k, i.e. a<=c. There is a second circular packing inequality at shift **2K**. Retain all tickets in the range

    r/2 = K-k/2 < p <= K.

The label maps L(i,p)=i-p and R(i,p)=i+p modulo k are injective on these retained tickets: a same-label collision at different sites would make one true arc length |p-q| in half-units, and then close 2max(p,q) in half-units. Differences of two such prices have magnitude below k because K<k.

If R(j,q)=L(i,p)+2K modulo k, the actual clockwise separation is represented by

    d=2K-p-q,           0<=d<k.

The strict cutoff p,q>r/2 is what makes the upper inequality true. If d is positive, the real clockwise arc closes the power 2K in half-units. Zero can occur only at p=q=K and the very same site. Thus the union of the two circular label sets has size twice the retained ticket count, less exactly its p=K self-overlaps. The k-label universe yields

    2 M_{(r/2,K)} + M_{=K} <= k.                        (1)

This remains valid counting all actual power tickets in that cutoff per arm if desired, not only one chosen ticket; all retained maps are injective and the self-overlap corresponds to the same top-price ticket. For the following count consequences we choose one ticket per arm to avoid counting the same physical vertices twice.

In particular the entire middle tier p=T is retained since k>K. Hence

    2b+c1 <= k,   or b<=a+c2.

Together with a<=c we obtain

    3c+c2 >= k,  c>=ceil(k/4),  c+c2>=k/3.             (2)

Thus at least a quarter of all arms already lie above the old middle price T; these high-tier arms alone require at least 2kK/3 real physical vertices outside the shared apex, since they contribute at least 2K c1+4K c2. In the absence of the still-higher tier c2, at least a third of the arms lie at p=K. Taking the least positive tickets makes these statements lower bounds on the least available genuine power in each selected arm.

There is also a general additive improvement over the old kK physical mass. With p>=2 on every arm, write Pmass=sum_i 2p_i. Put t=c-a>=0. Then

    Pmass >= 4a+Kb+2Kc1+4Kc2
          = kK+4a+K(t+2c2).

Equation (2) gives k<=3a+t+c2. If a>=ceil(k/3), the additional term is at least 4ceil(k/3). Otherwise t+2c2>=k-3a and K>=4; writing a=ceil(k/3)-j with j>=1 gives the same lower bound, since 3ceil(k/3)-k<=2. Therefore

    Pmass >= kK+4 ceil(k/3).                              (3)

This is a small universal strengthening, distinct from the larger scale-specific gains below.

### Explicit deficit cutoff

Let ell be the number of selected arms with p<=r/2. The full retained count of (1) gives

    2(a+b-ell)+c1<=k,    a+b<=c2+2ell.

It follows, even ignoring all lower-price contributions, that

    Pmass >= 2K(c1+2c2) >= 2K(k-2ell).                 (4)

When all the actual least positive powers exceed r in physical lengths (equivalently every p>r/2), ell=0 and the cycle requires at least 2kK physical vertices outside v, **more than k squared**. This is a true conditional high-mass result for cycles close to the next power of two; it does not presume that all arms have large least powers in general.

## 2. Translated incompatibility cliques: an actual-arc law

A useful general form makes the remaining tier restrictions transparent. A token (p,x), with p a dyadic half-price and x in Z/kZ, denotes that a chosen ticket of tier p occurs at translated site u+x for some anchor u. Two different tokens (p,x),(q,y) are incompatible if either:

* x=y and p differs from q (one chosen ticket at a site);
* x differs from y, and with d=y-x mod k in {1,...,k-1}, either p+q+d or p+q+k-d is a power.

The second condition is precisely the original physical cycle exclusion, using actual opposite arcs and the private arm paths. It introduces no fresh comparisons.

For a finite set of pairwise incompatible tokens, let m_p count its tokens of tier p. At each translation u at most one token condition can be satisfied. Sum over all k translations. If n_p is the actual number of sites assigned tier p, we obtain the exact bound

    sum_p m_p n_p <= k.                                  (5)

This includes many circular label-packing inequalities as special token patterns. It also gives a finite symbolic procedure to check candidate tier restrictions: calculate the modular separation of each token pair and test the two actual power sums; no conjectural arc existence is used. A clique of tokens in a single tier can be translated separately inside each residue component if all its offsets are multiples of a fixed divisor of k.

### A mixed-tier clique in the upper half of the price band

Use the following tokens, all on the actual circle:

    (K,0), (T,T), (T,-T),
    (s,K-s)   for every dyadic s<T with k>=3T-s.

The first three are pairwise incompatible: the distance between the two T sites along one arc is K=2T, and the distance from the K site to either T site is T. All three relevant true sums close 2K. (At k>K the T sites themselves are distinct.)

For an eligible low tier s<T, the token at K-s is incompatible with the K token (distance K-s, sum 2K) and with the T token at T (distance T-s, sum K). Its distance along the suitable arc to the T token at -T is 3T-s, which closes 2K when 3T-s<k. In the equality case these two tokens occupy the same position with different tiers, which is also incompatible. Finally two eligible low-tier tokens at K-s and K-t for s≠t are incompatible: their true arc length |s-t| gives half-sum 2max(s,t). Every low tier can therefore be included **simultaneously**, not as separate inequalities with duplicated budget.

Let a_good count arms whose p=s<T satisfies k>=3T-s, and a_bad=a-a_good. Equation (5) gives the stronger mixed-tier inequality

    a_good+2b+c1 <= k,       b<=c2+a_bad.               (6)

In particular in the upper half k>=3T=(3/2)K, every low tier is eligible. Then b<=c2, and from a<=c it follows that

    2c+c2>=k,     c>=ceil(k/3),
    2Kc1+4Kc2 >= kK.                                   (7)

In this upper half the higher-price arms alone already pay the entire old kK physical mass budget, before counting all other arms. If no actual least ticket exceeds K, the entire p=T tier must be absent and at least half the arms have p=K.

For completeness, the full physical mass in this case satisfies

    Pmass >= kK+2k.                                     (8)

Indeed using t=c-a>=0 as before, the additional term in the general mass estimate is at least 4a+K(t+2c2). Now k=2a+t+b<=2a+t+c2. If a>=k/2 the 4a term suffices, and otherwise 4a+K(k-2a)>=2k because K>=4. The principal new consequence is the expensive-tier isolation (7), not the small additive correction alone.

## 3. Cycles with an exact dyadic deficit: wrap-around is also forbidden

Suppose now the positive deficit r=2K-k is itself a power of two. Since k is even and is not a power, this is exactly the family of even cycle lengths expressible as a difference of two distinct dyadics (with the powers separated enough that K<k<2K). In particular r<=K/2. Such a cycle has two actual relevant power targets separated by its circumference:

    2K-k = r.

Consider the shifted circular label test at 2K again, but now retain **all** genuine tickets p<=K, without discarding the small ones. Their individual L/R maps are still injective, since differences of retained half-powers are below k. A cross-label equality implies the actual clockwise separation is the residue of 2K-p-q modulo k.

* If r<p+q<2K, this separation is strictly between zero and k and closes the power 2K, as earlier.
* If p+q<r, the apparent long shift wraps once, and its residue is r-p-q in (0,k). This is a genuine other-scale cyclic arc which closes the smaller power r. Here wrap-around is a real pressure, not an invalid oversized path.
* At p+q=2K or p+q=r the residue is zero, possible only for the same site and its ticket p=q=K or p=q=r/2, respectively.

In particular the two self-overlap classes are exactly the K tier and the r/2 tier. Hence the complete circular union count is

    2 M_{<=K} - M_{=K} - M_{=r/2} <= k.                (9)

Even for multiple actual tickets per site the dyadic sum at either zero-residue level forces the two tickets to be equal, so the same self-overlap accounting holds.

Select one actual ticket per arm and let alpha count p=r/2, a_other=a-alpha. The new inequality reads

    c1+2c2+alpha >= k,    or c2>=a_other+b.             (10)

Thus except for the special residual tier r/2, every small or middle ticket has to be paid by a still-higher actual ticket above K in the numerical count, not necessarily by an immediately neighboring arm.

### The exceptional r/2 tier has a translated triangle restriction

For this same actual cycle, three positions

    0,  K-r,  2(K-r)=k-r

are pairwise incompatible if all three carry p=r/2. The first two arc distances K-r, and the second pair of the same distance, give the power K. The arc between the first and third positions has other length r, giving the power 2r. All sites are distinct.

Translate this single-tier clique around the cycle, which gives alpha<=floor(k/3). There is a stronger residue form: r divides K and k, the forbidden triangle uses only offsets divisible by r, and translation within each residue class modulo r gives

    alpha <= r floor((k/r)/3) <= k/3.                  (11)

The quotient length k/r=2K/r-1 is odd. The three positions remain distinct there. This triangle packing is stronger than merely forbidding distance r (which would give approximately half the sites of each odd residue cycle). No clique search or assumption concerning stochastic spacing of the marks is needed.

## 4. Increased physical mass on the dyadic-deficit family

With (10), the high-ticket contribution alone satisfies

    2Kc1+4Kc2 >= 2K(k-alpha) >= (4/3)kK.

In particular at least k/3 arms have p>=K. These require distinct large physical paths and, via the wrapper theorem, distinct large inner logical atoms.

The entire bank has stronger mass. From the individual tier sizes, and using c2>=a_other+b,

    Pmass >= r alpha + K b + 2K c1 + 4K c2
          = 2Kk - (2K-r)alpha - 2K a_other - Kb + 2Kc2
          >= 2Kk - k alpha + Kb.

Hence by (11) the exact physical lower bound is

    U-1 >= Pmass
        >= 2Kk - k r floor((k/r)/3) + Kb
        >= (2/3) k^2 + r k.                           (12)

The last inequality uses 2K=k+r and alpha<=k/3; one can keep the Kb term as well. This genuinely improves the old generic kK mass estimate for the special cyclic length family, rather than simply identifying a high-price subset of an unchanged total budget. In particular:

* At k=3K/2 (r=K/2), the bound gives at least k^2, since the residue quotient is three and the last formula evaluates exactly to k^2.
* At k=2K-2 (r=2), the exceptional half-ticket p=r/2=1 cannot occur on a nonbare critical arm (that would have physical price two). Thus alpha=0 and already

      U-1 >= 2Kk = k(k+2) > k^2.                     (13)

* Other dyadic deficits use the explicit integer bound in (12), with no approximation to the actual arc lengths.

As throughout Pass 489, this order accounting chooses only one actual positive power per arm; it never sums mutually alternative paths within one support. Choosing the least powers ensures the expensive tier is genuine and cannot be removed by selecting cheaper power tickets.

The resulting relative circumference bound for these particular lengths is strictly stronger than the generic k<sqrt(2N). For any dyadic deficit length it gives U-1>=2k²/3+rk, and for the two-below-power family an actual k(k+2) requirement. This is still a relation to U (and hence to N), not an absolute numerical ceiling on the possible order of the hypothetical graph.

## 5. Consequence for private inner logical scales

For each critical arm use its adjacent-pole ordinary wrapper from Pass 484 and Mabel's written [nearly-linear price theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/nearly_linear_prices.md), with its existing comparison/finite-check dependencies. If M_e is its maximum opened logical circumference, then

    1+max A_e <= C M_e (ceil(log_2(2M_e)))^C.

All selected e of tier p>=K must therefore have actual private inner logical scales large enough to support a true path of at least 2K. The next-scale layer forces at least k/4 of all arms to have this higher requirement; in the upper half of the band and in the dyadic-deficit family at least k/3. On the latter family their private high-tier physical mass alone is at least (4/3)kK. Thus we can distinguish a distinct larger-raw tier, not just the previous statement about at least half of all arms exceeding the lower K threshold.

The independent mixed-sign translation observation is also algebraically valid: a negative-two ticket 2q-2 with q<=T excludes selected p=T sites at both cyclic offsets +/- (T-q+1) because those actual arcs would close 2K in physical length. A fixed q class is thus bounded by k-b. However a nearly all-p=T cycle is **not a live case** in this actual J setting: k is nonpower and already (1) implies b<=k/2. We therefore do not assert a conditional mass improvement for a nearly uniform top tier that cannot occur. This check avoids expanding a vacuous special case into a claimed advance. It may be useful in a different actual rail setting where the circular next-scale test does not apply.

## Status and finite controls

[Controls](Pass-490-controls.js) independently check the first and next circular ticket injections on feasible numerical banks, the mixed-tier translated cliques, the exact dyadic-deficit wrap and translated triangles, and the corresponding count and mass inequalities. The controls explicitly check that every distinct-site prohibited position pair supplies a genuine arc of a listed power-sum length; no graph realization of a surviving abstract price bank is claimed. The general clique law (5) also describes a finite arithmetic procedure for examining other tier/offset patterns with no new physical comparison. It can test an arbitrary finite palette and ignore larger price tiers rather than assuming they are absent. [Receipt](Pass-490-controls.txt).

The new relative mass costs are actual cyclic geometry, not fresh shortcut geometry. They isolate an expensive tier at the next power scale and strengthen the required physical order for an entire nontrivial family of cycle lengths. A size-independent contradiction for the unrestricted critical component, global vertex ceiling and Erdős #64 remain open. No new Lean claim is made.
