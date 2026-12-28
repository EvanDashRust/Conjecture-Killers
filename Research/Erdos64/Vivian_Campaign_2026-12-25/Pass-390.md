# Pass 390 — Signed local shift compression and arbitrary-width ancestor obstruction

28 December 2026 UTC. Written integer reduction with exact controls on actual independent menu choices. Pass 389 required bounded full-menu diameters to reduce thin exterior witnesses to finite extremal signatures. This pass removes that requirement for **local adjustments around the actual prices used by a witness**. All bounded net changes can be compressed to a polynomial-size bank, and sufficiently frequent local increments either supply the required changes or force a one-sided/common-modulus obstruction. In certain modular holes (notably even-distance holes with local moves of size one or two), a blocked replacement requires all but a bounded number of enclosing advances to be locally isolated at their chosen prices. The full menus may remain arbitrarily large. Also sharpen the earlier bounded gcd-one reserve from an exponential type count to a harmonic count. No unrestricted vertex ceiling is claimed.

## 1. Local shifts on one genuine thin exterior support

Use the exact replacement context of [Pass 388](Pass-388.md). A new candidate price b in a genuine hole between consecutive old prices a_-<b<a_+ can be blocked only by an actual exterior return price or a disjoint terminal flank sum z for which

    d_- = b-a_- >0,   d_+ = a_+-b >0,
    z+d_- and z-d_+ both unavailable.                     (1)

Here availability is in the same relevant true exterior menu; the assertion follows by lifting with the adjacent old prices. The old body, new candidate, exterior contact, joins and minimum-order comparison are exactly those of that pass.

Fix one real exterior path or pair of disjoint flanks realizing z. Its actual independent transit menus are A_i, selected prices p_i in A_i, and all other unit/frozen costs are fixed. No bound on the full size, diameter, extrema, or relative gaps of A_i is presumed. For integer H>=1 define the finite local shift menu

    Q_i = { a-p_i : a in A_i, |a-p_i|<=H } subset [-H,H].

It always contains zero. Any ordinary sum of choices from these Q_i is an actual change of z by traversing the same supports at the indicated real prices. The path remains simple, because piece interiors are private and the chosen outer route is unchanged. We can also group any subset of these pieces into a real independent block: its full sum menu after subtracting the chosen block price, truncated to [-H,H], is another valid Q_i. Disjoint groups remain independent. This allows a small local **net** change produced by two large opposite internal changes. It does not claim that arbitrary numerical cancellation is physical.

Fix a target radius J>=max(d_-,d_+). The thin witness must in particular omit +d_- and -d_+ in sum_i Q_i, since either would contradict (1).

## 2. Every bounded signed target has a short exact representation

Let K=max(H,J). If delta in [-J,J] is attainable in an ordinary sum of any number of independent Q_i subset [-H,H] containing zero, then it has a representation changing at most 2K of the positions.

Choose a representation with the smallest number of nonzero choices. It has no nonempty zero-sum submultiset of selected increments, for then those terms could all be reset to zero. Reorder the selected nonzero integers for this numerical argument (their actual path order is not changed). Whenever the current partial sum is positive, choose a remaining negative increment if possible; when it is nonpositive, choose a positive one if possible. Such an opposite-sign step stays within [-K,K]. If the desired sign is exhausted, the remaining sums are monotone to the final delta in [-J,J], so also remain in [-K,K]. Thus all partial sums, including the initial zero and the final sum, lie among 2K+1 integers. Two equal partial sums would identify a nonempty zero-sum submultiset. There can therefore be at most 2K nonzero choices.

This argument is elementary, applies to signed changes rather than just near-extremal nonnegative deviations, and requires neither a gcd conclusion nor any density of the individual menus. It yields an exact bound for bounded changes even when the original number of positions is very large.

### Polynomial-size compression by positions, not whole menu types

For each nonzero integer h in [-H,H], select arbitrarily min(2K,number of positions offering h) distinct positions that actually offer it. Retain their union and allow all local choices on those retained positions. All others are fixed at zero. The union contains at most

    2H * 2K = 4H max(H,J) positions.                       (2)

It preserves exactly the set of all reachable changes in [-J,J] using the restricted local menus Q_i.

Indeed take a short representation above. Any increment h offered at fewer than 2K positions can use its original position, because all possible positions offering that rare increment have been retained. Reserve those original positions first. For every other requested increment h, there are 2K retained positions that offer h, so choose it by a greedy assignment avoiding all previously reserved/assigned positions; fewer than 2K of them have yet been used. These retained choices have the same sum. Conversely every sum on the retained positions is a sum on the original support with all removed positions fixed at their original prices. The proof uses distinct physical positions, not a repeated copy of one slot.

This gives a direct finite exact test for +/-d on a long real path: extract its local actual options, retain (2), and compute the bounded signed sumset on this small bank. In addition to exact prices one can keep these chosen slot identities and reconstructed shifts for a real witness. The older exact normalized multiplicity signature of [Pass 389](Pass-389.md) is subsumed for local shifts when a full menu has diameter <=H. Here no near-extremum assumption is needed. For unbounded menus this is exact only for the **restricted** local changes; additional larger positive and negative changes may cancel, so absence in the signature is only a necessary condition for the actual thin witness, not a proof of thinness.

There is no comparable uniform bound using only J if arbitrary large individual shifts are allowed: take (N+1)/2 positions with changes {0,2} and one with {0,-N}, for N odd. The change one requires the negative choice and (N+1)/2 positive choices. This numerical example has no bounded-size support as N grows. It explains the local truncation, not the existence of such menus in a least body.

## 3. Frequent individual increments and rare residue corrections

The same compression yields a stronger structural alternative than counting all 2^(2H) menu types. Define

    K0 = 2 max(H, J+H(H-1)),
    L = K0+H-1.

An individual nonzero change x in [-H,H] is called frequent if at least L different positions offer it. Let U be the set of frequent changes. Frequencies are counts of actual positions in this one independent route/flank bank, no matter how different their full menus are. A requested list of at most K0 frequent increments can be assigned to distinct positions even after reserving up to H-1 other positions: every frequent increment still has at least K0 available, so greedily choose.

If U is empty, at most 2H(L-1) positions offer any nonzero local change at all. This follows by counting positions for each nonzero increment, even if the lists of positions overlap. In all cases the number of positions which offer an increment not in U is at most 2H(L-1).

Suppose now U is nonempty and write g=gcd{|x|:x in U}. Thus 1<=g<=H. Let R be the ordinary sum of all local option sets **modulo g**, including the zero choices. Since all frequent increments are zero modulo g, only positions having nonmultiples of g can affect R; there are at most 2H(L-1) such positions. Its computation is finite without a price bound on the original menus.

For any residue r in R, choose a representation with the fewest nonzero-residue terms. It uses at most g-1 positions: otherwise two of the successive partial residue sums (including initial zero) coincide, and the intervening terms can be reset to zero. Its actual signed integer sum w therefore has |w|<=H(g-1). The chosen positions may also offer frequent increments; we reserve them and do not reuse them in what follows.

### Mixed frequent signs: an exact local residue theorem

If U has both a positive and a negative element, the additive monoid generated by U is the whole group gZ. Indeed for any positive generator p and negative generator -q, a representation of -p is (q-1)p + p copies of -q; likewise q (the negative generator's inverse) is q copies of p and (p-1) copies of -q. Thus the generators have their inverses in the monoid, so it equals the integer span. Every multiple of g is a sum of nonnegative numbers of the frequent generators.

Now if |delta|<=J and its residue belongs to R, take the reserved rare residue representation w just described. The difference delta-w is a multiple of g, of magnitude at most J+H(g-1)<=J+H(H-1). Express it using frequent increments of both signs. The short representation argument of Section 2 (applied to the chosen multiset, removing zero-sum parts) reduces that expression to at most K0 terms. Greedy assignment after excluding the at most g-1 reserved positions is valid. This constructs delta on the actual support.

Necessity of residue membership is immediate for any real sum of local shifts. We have proved the exact restricted local theorem

    U has both signs:
    delta in sum_i Q_i, |delta|<=J, iff delta mod g in R.       (3)

It includes the effect of rare increments even when some occur at positions that can also supply frequent ones. The reserve and greedy assignment prevent reusing those positions. The result does not rely on a full-menu gcd computed from unreachable actual changes.

As a consequence, a thin witness with mixed frequent signs has g>=2 and R must miss both d_- mod g and -d_+ mod g. If g=1 then R is the whole group and every target change is possible. Even for g>1 a single available rare residue may destroy the obstruction. In particular neither target is divisible by g because zero is always present in R.

There is a sharper exceptional-position count. If a local menu Q_i generates the whole cyclic group modulo g (for example it includes two consecutive actual differences), adding its residues to a nonempty proper residue sumset must strictly increase cardinality. Otherwise, since it contains zero, each translation by one of its elements preserves the sumset, and invariance under their generated group makes it the whole group, a contradiction. Thus at most g-2 positions in a mixed-sign thin witness can individually generate the whole group modulo g. Indeed g-1 would make R all residues and violate (3). This applies at the **actual selected price**: if a pair of consecutive available actual prices lies within H of it, the local type has two consecutive differences. No assumption that every chosen price is such is made.

### One-sided frequent signs

Suppose all frequent shifts are positive; the negative case follows by reflection. Let h=floor(H/g). The scaled frequent increments are positive integers at most h with gcd one. Their additive monoid contains all integers at least h(h-1). To verify this, let a be the smallest generator. The directed residue graph modulo a generated by the positive generators is strongly connected: in a finite cyclic group the subgroup generated by them equals the nonnegative monoid of residues, and their gcd is one. A shortest simple residue path uses at most a-1 additions, with sum <=h(a-1). Every larger integer in that residue can be reached by adding the generator a. Thus all integers >=h(h-1) are included, allowing the a=1 case.

Write F_g=g h(h-1). If a positive target delta<=J lies in R modulo g and

    delta >= F_g + H(g-1),

choose the reserved residue correction w as above. Then delta-w is a nonnegative multiple of g at least F_g. It is a sum of frequent positive increments, using at most K0 after compression (indeed every positive addition is at least one). The same assignment proves attainability. In the negative-sign case the analogous conclusion holds for the negative target of that magnitude. This is a sufficient directional test, not an assertion that residue membership alone is enough for small targets in the one-sided case.

Consequently a long-context thin witness, ignoring at most 2H(L-1) rare-increment positions, has either locally one-sided available changes or a common modulus at least two with both target residues excluded even after the bounded rare correction. If the route has many locally movable two-sided prices with nearby consecutive alternatives, the mixed case is impossible. If local options are entirely isolated, this theorem has no leverage; that is a narrower remaining obstruction involving the actual selected prices.

## 4. Modularly deep holes cannot be protected by a long locally adjustable bank

For a simpler directional corollary we need no rare correction. Use the smaller frequent threshold K=2max(H,J). If the local hole distances obey

    d_-, d_+ >= max(1,H(H-1)),
    d_-, d_+ are multiples of lcm(1,2,...,H),               (4)

then **there is no nonempty frequent set U** under this threshold in a thin witness.

For any nonempty U its gcd g divides both distances in (4). If U has mixed signs, either required change is a multiple of g and can be represented as above, using at most K positions. If U has positive signs only, the upward target d_- is at least the unscaled conductor g floor(H/g)(floor(H/g)-1)<=H(H-1), and is a multiple of g, so is attainable with at most K positions. In the negative case use -d_+ instead. In all cases assignments of the compressed shifts to the frequent positions are valid without a rare reserve. These changes contradict (1).

Hence a modularly deep new price in the old hole can be blocked only if the particular actual outside path/flank realization has at most

    2H*(2 max(H,J)-1)                                     (5)

positions offering any nonzero change of magnitude at most H. This is independent of the widths of the full menus. The condition is on actual local options at the selected price; if every other selected price is isolated in that window, many long paths remain possible. It is much weaker than requiring all advance menus to have bounded full diameter as in Pass 389.

The lcm in (4) is sufficient rather than necessary. If the only possible local nonzero increments are known to lie in a more restrictive set, its possible gcds can replace that lcm. A deep hole with incompatible remainder may survive indefinitely as a local residue obstruction; no rounding of the target to a near power is licensed.

### Explicit size-one and size-two windows

For H=1, the number of positions offering +1 is at most d_--1, and those offering -1 at most d_+-1, since one may choose those independent units directly. Thus at most g_i-2 positions allow any nonzero unit shift (g_i=d_-+d_+). This recovers the directional interval obstruction without invoking frequency machinery.

For H=2 and both d_-,d_+ even, count the four possible nonzero changes separately. The numbers of positions offering +1,-1,+2,-2 are at most

    d_--1,  d_+-1,  d_-/2-1,  d_+/2-1

respectively. Their union, even if the position sets overlap, therefore has size at most 3g_i/2-4. A new price at positive even distances from its two neighboring old prices cannot be blocked by more such locally movable positions than this, regardless full menu widths.

There is also a strong parity conclusion for H=2 without (4). If a nonempty frequent set U exists under the large threshold of Section 3, it cannot contain +1 or -1: repeatedly using that unit gives the required change in its direction. Hence U is contained in {-2,+2}. If a positive 2 is frequent, the positive target must be odd (even is already available). **Any single unit shift anywhere** also destroys this odd obstruction: use that +1 or -1 and then the appropriate nonnegative number of +2 choices from other distinct frequent positions. A negative 2 works symmetrically. Thus in every thin witness with nonempty frequent size-two shifts, no actual selected position offers any unit change at all. For mixed frequent signs both distances must be odd. One-sided frequent signs require odd distance on that side; the opposite target may be inaccessible for a sign reason. These are exact local consequences, including a single rare odd change.

Even without reaching that frequency threshold, if some position has a unit shift and H=2, either of its signs can be used to correct an odd target on either side by the needed +/-2 changes from distinct other positions. The counts of +2 and -2 are therefore at most ceil(d_-/2) and ceil(d_+/2) respectively (for even targets the direct bounds above are stronger). Combining with the unit counts gives the thin-witness upper bound

    g_i-2+ceil(d_-/2)+ceil(d_+/2)

on the number of locally movable positions when at least one unit shift is present. If the only local changes are even and the gap distances are not suitable, parity remains a genuine unresolved obstruction.

## 5. Actual groups with cancelling changes

The compression and frequent/residue arguments also apply to disjoint groups of independent traversed pieces. For each chosen group keep its **actual** selected sum price and use all changes of magnitude <=H available by changing choices just within that group. The groups still have independent supports, hence form a bank of the same kind.

This matters when an individual menu has no other price near its chosen price. For example the numerical shifts {0,N} and {0,-(N-1)} both have only zero in their individual windows H=2, but their two-term group offers a change +1. A sequence of such independent cancelling pairs supplies genuine local unit changes. The example is an arithmetic control, not a physically constructed spectrum.

Thus a thin witness in a modularly deep hole cannot contain more than (5) mutually disjoint groups each allowing some small nonzero net change, however wide the full individual menus. A maximal disjoint bank of small cancelling groups is another way to challenge the isolated-price obstruction. The proof still requires actual group shifts; it does not infer a small net change from arbitrary large increments with incompatible supports.

## 6. Ancestor-context implication without a full diameter bound

Recall the real recursive formula of Passes 388–389. Along a chain of actual private occurrences from root to Y, write S_i for its successive actual independent terminal-flank advance menus and R_j for the return closing within ancestor j. Then at depth d,

    T_d = sum_i S_i,
    C_d = union_j (R_j+S_(j+1)+...+S_d).

For a proposed real strict hull-contained replacement B, suppose its new prices lie in modularly deep holes as in (4), with some fixed H and J containing their distances. For any blocked crossing return through ancestor j, fix its actual chosen price in R_j and the actual selected prices of all its traversed advances. Equations (1) and (5) imply that at most 2H(2max(H,J)-1) of the intervening advance choices are locally movable within radius H. This is a constraint on their chosen values, not on the true maxima of the advances. A terminal blocker is subject to the same constraint along the whole chain. The sharper H=2 even-distance bound 3g_i/2-4 applies when the hole distances are even.

In particular define a real advance-menu condition: **every actual price in the menu has a different actual price within H**, so every selected value of such an advance is locally movable. The menu may have arbitrary diameter; this condition can be tested on its full ordered price list. Under this condition on enough advances, a crossing blocker must close within the bounded number of qualifying steps in (5), or the sharper size-two bound. If the entire chain to the root has more than that many qualifying steps, a new terminal-price blocker is impossible. If every step satisfies the condition, only that many nearest closing contexts require checking, as in Pass 389; no bound on the maximal prices of those ancestors is assumed. More generally one can group disjoint actual consecutive advances into blocks and test the same all-selected-price mobility condition on their genuine sum menus.

This is a different conditional **finite ancestor horizon**: no full-menu diameter cap, no fixed gap ratio, and exact control of the isolated/local parity choices that remain. It does not show all actual advance menus satisfy the stated mobility, even if each has some adjacent or two-apart pair elsewhere. Large-gap actual prices may be locally isolated. The relation with the first-departure strategy is that a strict real replacement filling only modularly deep holes can be blocked only by a very special path of almost entirely isolated actual choices (or by a recent closing ancestor). It is not proved that every proper passing departure admits such a replacement. For other holes the signed frequent/residue alternatives of Section 3, or the size-two rare-unit argument, specify the corresponding obstruction.

## 7. Improve Pass 389's bounded gcd-one directional count

There is a further independent sharpening even in the earlier bounded-width extremal setting. Retain all hypotheses of [Pass 389 §5](Pass-389.md) with H the bounded menu diameter, original local gap g_i, and E1=H(H+1) the endpoint-loss bound. A thin witness with sufficiently many bounded terms is within E1 of one common extremum, so all but E1 actual selected terms are at that extreme. Normalize these unchanged menus there. They have zero, positive increments <=H, and gcd one. Use the original reserve proof (width from differences of one or two) to obtain the near-extremum direction; the argument below needs only the gcd-one property of the unchanged menus.

Let Harm_H=sum_(a=1)^H 1/a. If the number of unchanged menus is at least

    H-1 + ceil((g_i-1) Harm_H),

reserve H-1 entire menus. From each other menu choose one positive increment a; write n_a for how many were assigned to a. Since

    sum_a n_a <= max_a(a n_a) * Harm_H,

some increment has a n_a>=g_i-1. Keep those menus disjoint from the reserve. Starting with the residue 0 modulo this a, successively add one reserved menu. Each generates the full cyclic group, so the achievable residue sumset grows by at least one while proper, by the same translation-invariance argument as in Section 3. After at most a-1 menus every residue is represented by an actual sum r of at most H(a-1)<=H(H-1), using distinct reserve positions. The case a=1 uses no reserve.

For any delta in [max(1,H(H-1)), g_i-1], choose a reserve price r congruent to delta modulo a. Use (delta-r)/a nonreserve menus at their selected increment a, leaving all other menus at zero. The count is nonnegative and within n_a, since a n_a>=g_i-1>=delta. This gives that exact directional change on the real support with no repetition of a menu position. Apply at the low extremum upwards and the high extremum downwards.

Therefore the sufficient count N_*(H,g_i) in Pass 389 can be replaced by the much smaller explicit

    max(H+1, g_i, E1+H-1+ceil((g_i-1) Harm_H)).            (6)

The old exponential 2^H(g_i-1) term came from requiring many identical whole normalized menus; (6) uses heterogeneous menus via actual residue choices. It preserves the same conductor H(H-1) and the same bounded-advance ancestor conclusion. It is not a new host-coverage theorem. This is independent of the arbitrary-width signed compression above.

## 8. Independent controls and status

The [JS module](Pass390Control.js) and [receipt](Pass390Control.json) provide reproducible exact integer controls:
* 1,424 signed ordinary-sum window comparisons of original against compressed position banks (1,247 strict reductions in retained count), and 1,424 independent whole-type capped signatures; 1,200 constructive zero-sum deletion checks with 10,255 removable zero-sum segments.
* 373 mixed frequent-sign cases, 6,615 exact residue-window comparisons; 328 one-sided frequent cases with 903 directional sufficiency tests; 723 empty frequent cases and 263 residue-growth checks. Tests include both nontrivial moduli and single rare unit corrections.
* 132 size-two even-gap count conditions, four single odd corrections, and three large-cancellation group/negative controls (individual window restriction need not capture arbitrary large cancellations).
* 500 harmonic reserve banks with 9,420 exact directional target checks.

These are independent arithmetic and real-choice combinatorial controls, not a global graph enumeration, successful first-departure cutoff or new Lean verification. Mabel's latest branch at this check remains the gap-free [return-core cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/bank_return_cut.md); the full bank-coverage hypothesis and universal local departure exclusion are unresolved. The signed local classification gives a finite way to recognize the remaining isolated and modular price cases without assuming bounded full-menu widths.

**Unrestricted logical circumference, vertex ceiling and Erdős #64 remain open.**
