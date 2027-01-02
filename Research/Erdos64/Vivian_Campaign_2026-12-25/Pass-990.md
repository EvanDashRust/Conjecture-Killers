# Pass 990 — Leviathan: the extreme spoke supply is hereditary through the restored-star descent

This combines Euclid's [RestoredStar](https://github.com/EvanDashRust/Conjecture-Killers/blob/60153e92b6f2bb054752b6353618baa5fe021cbe/Research/Erdos64/work/euclid/RestoredStar.md), [StarArmCount](https://github.com/EvanDashRust/Conjecture-Killers/blob/60153e92b6f2bb054752b6353618baa5fe021cbe/Research/Erdos64/work/euclid/StarArmCount.md) and [RigidSpokes](https://github.com/EvanDashRust/Conjecture-Killers/blob/60153e92b6f2bb054752b6353618baa5fe021cbe/Research/Erdos64/work/euclid/RigidSpokes.md) with Pass 979's actual original-incidence tracking. The improvement is a **fixed relative signed-surplus test at every physical descendant**, with no upper bound on the current core maximum divided by the original access deficit. In a qualifying descended rigid opening at least two actual good slots remain genuinely extreme, uniformly over the depth of the descent. We separate this from the still missing theorem that the next *two-pole* receiver itself must reopen into such a star.

## 1. The hereditary core/spoke theorem

In a common simple dyadic-free host take a connected strict-order core F with two distinct poles s,t and every site on a true s,t path. Write d_F,p_F for its actual through extrema, z for its number of degree-below-three sites, and assume

    p_F-d_F <= K D,       D tends to infinity,

where K is fixed. No cap on p_F/D is imposed. Take disjoint genuine full-star private spokes from one outside physical site x to h distinct actual marks w_i of F, each with its entire open support off F, and with actual minimum d_i >= lambda D at fixed lambda>0. Let E_i be its best signed interval excess u-2l, computed only from its own true prices. Fix a positive threshold eta independently of D. Call a spoke paid if

    E_i >= eta d_i.                                         (1)

Then for a constant C depending only on K,lambda,eta and the named inputs,

    #{paid spokes} <= 1 + C z/D.                           (2)

The theorem requires the strict finite site-deficit input of Astra, Euclid's AmplifiedSlabs (strict linear form), ReturnedSpread and RigidSpokes with their explicitly named geometric, local and uniform hypotheses. It does not use the disputed Pass 804 all-scale power exponent. All tests refer to the same actual F and original exterior routes. In particular the arms need not have bounded minima relative to D before the following separation argument.

## 2. Paid marks with arbitrary minima

For any two paid spokes with different marks, close their independent actual signed intervals with any true path between the marks in F. The closed interval must have strictly negative excess. Thus

    dist_F(w_i,w_j) > E_i+E_j >= eta(d_i+d_j) >= 2eta lambda D.   (3)

A pair also has a genuine external return of true price d_i+d_j through x, entirely off F. We cannot assume these latter prices bounded in terms of D.

Split the paid list at d_i=H D for a fixed sufficiently large H. Let L_*=ceil(10^40(KD+1)), a working metric scale. If d_F is at least 10^10 L_*, apply [AmplifiedSlabs §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/60153e92b6f2bb054752b6353618baa5fe021cbe/Research/Erdos64/work/euclid/AmplifiedSlabs.md#1-statement) in its strict linear version: the through spread is at most KD and every vertex belongs to an actual path through the full maximum p_F. There are no prices higher than p_F, so the missing-width guard can be set arbitrarily large. With H chosen so 2eta H D exceeds 100 L_* at large D, this bounds the paid marks with d_i>=H D by O_K(1+z/D). If d_F<10^10 L_* instead, p_F<=10^10 L_*+KD=O_K(D). Each pair of marks has distance at most 2p_F, by their separate true through paths to a common pole and loop erasure. Choose H large enough also that two such paid large-minimum marks would contradict (3). There is then at most one.

For the remaining marks d_i<H D, their real exterior returns via x have cost at most 2H D. Their pairwise separation from (3) is at least 2eta lambda D. Apply [ReturnedSpread](https://github.com/EvanDashRust/Conjecture-Killers/blob/60153e92b6f2bb054752b6353618baa5fe021cbe/Research/Erdos64/work/euclid/ReturnedSpread.md) to this same F with the fixed constants K'=max(K,2H,1) and lambda'=2eta lambda. Every site is on a true through path. That theorem expressly does not require d_F/D bounded. Hence this list is also O(1+z/D).

Combined these bounds yield C'(1+z/D) with constant independent of the current p_F, number of marked sites, actual order N, descent stage and any chosen ratio cutoff. If z>D, the constant term can be absorbed in C z/D.

## 3. The one-spoke refinement at small damage

For z<=D an independent finite argument bounds the actual core maximum. All its internal sites have degree at least two by through coverage; its two endpoints have positive degrees. Astra's [site-deficit inequality](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/site_deficit.md) at its actual strict order uses a truncated total deficit k<=z+2 and gives

    p_F >= 2d_F+1-floor(3k/2).

Thus p_F<=2KD+floor(3(z+2)/2)-1=O_K(D) on this branch. If at least two paid spokes occur, (3) and the pair connector of cost <=2p_F imply d_i=O_{K,eta}(D) for **each** paid spoke. Indeed compare it to any other one; nothing is inferred in the singleton case.

Now apply the general §1 of Euclid RigidSpokes, with its actual maximum cap now justified by the finite inequality, the actual short returns just shown and each signed excess at least eta lambda D. Its positive-return part gives (m_paid-1)D <= C''z. With zero or one paid spoke the same upper bound (2) holds directly. Together with §2 when z>D this proves (2) uniformly, including when h is fixed or a very large core contains many marks.

This is not merely an O(1+z/D) estimate with an uncontrolled leading constant: the coefficient of the additive singleton is exactly one, which matters at the smallest high rigid openings.

## 4. One list of extreme receivers at every descent stage

Use the original fixed constants gamma of Mabel's connected signed bound and c_* of the separate guarded connected [fixed-power signed scale](https://github.com/EvanDashRust/Conjecture-Killers/blob/183f2213e1f34dd7067d42e2abe523aa5914585d/Research/Erdos64/work/mabel_ii/expansion/path_signed_scale.md#1-statement). Choose

    0 < eta < min(gamma,c_*)/4

once and keep the unpaid family E_i<eta d_i. For any fixed R>=1, if a q-free ordinary spoke satisfies P_i<=R d_i, the connected signed estimate taken at tolerance gamma/(4R) gives E_i>=3gamma d_i/4-O_R(1), since its only possible low sites are its two ports. At sufficiently large D this contradicts its being unpaid. Therefore, uniformly over the entire unpaid list and **every** candidate descendant, its actual detour ratios exceed any prescribed fixed R eventually. The list itself was selected without using R.

The additional fixed-power signed-scale input gives for such an unpaid arm of actual order v_i and any fixed epsilon>0

    (c_*-eta)d_i <= C_epsilon(3+v_i^epsilon).

It follows that for every fixed A the same arm list has v_i>d_i^A at sufficiently large D, choosing epsilon<1/A and then taking D large. This is the independent unweighted-route version of the connected signed-scale theorem; no moving exponent is used. That size conclusion is not needed to prove (2) or detour divergence.

Also the private cycles in the unpaid list can be taken to avoid both true ports. Delete its two ports of inward degrees at most two, keep the connected component containing the ordinary interior of an actual maximizing path, and use the two true inward sites on that path as terminals. Its maximum is exactly P_i-2 by the two real outer edges, and at most four retained sites are low. Apply Euclid [LongPathSurplus](https://github.com/EvanDashRust/Conjecture-Killers/blob/60153e92b6f2bb054752b6353618baa5fe021cbe/Research/Erdos64/work/euclid/LongPathSurplus.md#1-claim), then add the two fixed leads (signed-excess loss two). With c_i the actual internal circumference,

    E_i >= a(P_i-2)-C(1+c_i+4)-2.

Since E_i<eta d_i=o(P_i) uniformly, c_i is at least a fixed positive fraction of P_i. These are actual vertex-disjoint cycles in distinct unpaid open supports.

## 5. Apply to Pass 979 at every genuine rigid descendant

In any actual full-star descendant of 979 retain its physical q-free ordinary rigid opening of Pass 975. Use its actual x-avoiding core (delete x and all its incident slot interiors, no formal marker priced). The marker-completed graph is 2-connected, through coverage holds, and every actual core path has the fixed original flanks, so its spread is at most the original B. By 979's original-arm tracking, at most four actual x-slots are contaminated by at most two original arms meeting the two current ports; this bound does not grow with depth. Each good physical slot has true minimum >D/3. Euclid's RigidSpokes §2 gives z<=h+6 for h good slots. Set lambda=1/3. It now suffices that B<=KD, even if B/sqrt(D) or the physical core maximum divided by D is unbounded. The original Pass 979 branch is of course a special case.

The result is

    number of unpaid good slots >= h-1-C(h+6)/D.           (3')

At retained degree x>=13 there are h>=3 distinct good slots, and (3') is at least two (integers) for sufficiently large D, uniformly over h>=3 and **over every descended physical module satisfying these guards**. For example choose D>=16C before the argument. Even if a prior chosen extreme slot is lost at a boundary, the next genuine full-star rigid module with the same fixed access-scale floor contains at least two actual extreme slots of its own. Their same-list ratios diverge, their guarded sizes exceed every fixed power of their own minima, and they contain private long internal cycles. This strengthens survival within the actual full-star class and Euclid's fixed-ratio RigidSpokes conclusion.

The same reasoning applies before the rigid opening to a restored through core with distinct original intact marks, z<=h+O(1), and every arm minimum at least lambda D. In particular Euclid RestoredStar and StarArmCount in the complete-star range supply many such original arms without an old m/D bound. Our proof of (2) does not need a fresh access tree at descendant labels: it only needs these explicit real core and star guards.

## 6. The remaining two-pole transition, not an infinite-descent claim

In 979 the finite descent was used to exclude the uniformly bounded-ratio branch. We now have a stronger local supply theorem *at every retained descendant*, independent of the former maximum cap. This still does not assert that following one of these extreme slots to its true ordinary block of 980 automatically creates another full-star owner. A new two-terminal ordinary body can have an inherited bank of width W but very large additive shift, may fail to cross the next forbidden window, or its outside owner could have a disjoint-expensive-pairs support rather than a complete star. It can also fail to retain the required high hub or full-star decomposition. The q-bearing alternative is not silently converted to the q-free rigid hypothesis. The upward scale issue and the actual extraction step are distinct.

The laminar theorem of 986 ensures that if an extreme ordinary branch does reproduce a high-hub private extreme descendant inside its own ordinary support, the new one is a strict physical subset, not an abstract return to an earlier receiver. A proof of hereditary reopening with the scale guard above would then give well-founded descent. The present result eliminates only the escape by losing the extreme **supply** during a legitimate full-star descent. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass990.js) and [receipt](check_pass990.txt) check finite core-cap and loss accounting, uniform survivor rounding and exact signed closure. The geometric and analytic premises remain the explicitly guarded inputs; no numerical estimate is promoted to their proof.
