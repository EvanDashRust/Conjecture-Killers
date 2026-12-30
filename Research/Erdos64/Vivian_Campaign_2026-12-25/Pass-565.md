# Pass 565 — one reserved power pair removes a common prime three in light tripod chains

30 December 2026 UTC. Conditional extension of the physical tripod projection, targeted at the remaining fixed-price middle departure. Written proof using the existing parent/progression constructions and an independent arithmetic check. No unrestricted vertex ceiling or Lean closure.

## 1. Current frontier

Mabel's [middle sweep](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f1ce7a071ff5e5d77015e905e5c5fb74dfdee1c/Research/Erdos64/work/astra63/fixed_dyadic_middle.md) processes the old crossing sites one at a time, allowing the true branch center to move; the original crossing remains a separate option. It excludes every fixed power-of-two crossing price in the narrow matching at a price-dependent ratio index J(p)=1000(p+1). The new [prefix prime theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f1ce7a071ff5e5d77015e905e5c5fb74dfdee1c/Research/Erdos64/work/astra63/prefix_prime.md) also excludes every fixed p=ru, r its two-part, u odd, unless r>=8 and u has an odd prime at most r-2. For r=8 it bounds the exact recovered prefix length l by four. Its surviving common-odd-prime alternative then requires l=3 and 3|u; fixed p=24,72,120,... are the remaining two-part-eight prices at this stage. These are restricted matching conclusions, not a claim that those path lengths cannot occur in graphs.

The light three-route correction has increments 2a,2b,a+b+c for actual pair prices, as in Pass 563 and the cited forward test. A tripod having leg 3 guarantees the gcd of these increments divides six, but may leave a factor three. Appending the old two-contact price p as an alternate can still retain that factor. The following reserved-arm variant treats it without requiring a full residue menu on a bounded restoration.

## 2. A light projection with genuine power arms into spare labels

Use the exact bin and three-route support conventions of [one-foot signed projection §§1–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f1ce7a071ff5e5d77015e905e5c5fb74dfdee1c/Research/Erdos64/work/astra63/one_foot_signed.md). There are t working path bins of length at most B plus O(t) separate spare singleton labels. All are actual disjoint physical vertex sets. We may count the singleton labels in t up to a fixed factor. Suppose log(2Bt)=B^{o(1)}, B growing.

Each record offers an actual bare tripod with three distinct feet, one of its leg lengths exactly three, and its pair prices at most B. The designated active foot I is in a different working bin from the other two; the passive roles can share a bin. All primary contacts are distinct. Let delta=10^-9, z=B^(delta/10) and h=floor(B/z), with harmless rounding. Suppose the multiplicity of each pair of an active bin and either passive bin is at most h. The usual pair paths avoid all bins other than their used endpoints (including unused third contact). We add this hypothesis:

* Each record has one offered proper power arm of a common physical price q>=2 (q<=B) from its active contact to one of the spare labels. Here proper means there is **no other working-bin visit**, no other spare-label visit and no working-bin edge. The value q need not have any particular relation to the three-leg prices. A finite choice of q can also be thinned to one value.
* Different records are private on their whole supports including these extra arms, except at the spare receiving labels. The new arm may intersect its own primary tripod. The spare labels are not working contacts. Multiple actual source contacts may use the same actual spare label.

Then a dyadic-free union has O(t B^(1-10^-14)) records (constant exponents are deliberately conservative). This is a light active-foot condition, not a theorem about arbitrary repeated passive bin pairs. In particular it is not inferred from an arm that visits a second working contact, or from a signed residue at a fictitious location.

## 3. Reserve many local power pairs

Apply the simple repeated-passive power projection of [occupied power bins §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f1ce7a071ff5e5d77015e905e5c5fb74dfdee1c/Research/Erdos64/work/astra63/occupied_power_bins.md#1-a-simple-projection-with-repeated-passive-contacts) to one representative actual power arm per ordered active-bin/spare-label pair. Its hypotheses hold with basic-case T=B, arbitrary repetitions at an actual spare site and distinct active contacts. Its logarithm factor is absorbed by delta since log(2Bt)=B^{o(1)}. Thus
```
# different active-bin/spare-label pairs = O(t B^(1-delta)).
```
Thin the active locations in each working bin to one physical coordinate residue modulo 12, at constant cost. If q comes from a bounded family thin it as well. These thinnings do not increase pair multiplicities. Let R=floor(B z^(-.010)). In each active bin order its retained contacts and split into consecutive chunks of R records. Incomplete chunks cost O(tR). A whole chunk with no repeated spare label charges R distinct active-bin/label pairs. Any such pair is charged at most O(B/R)=O(z^.010) times across the chunks of its one bin. Consequently all incomplete and all no-repeat chunks cost
```
O(t B z^(-.010) + t B^(1-delta) z^.010) = o(t B z^(-.001)).
```
Every remaining whole chunk has two records at the same actual label. Put these two entirely aside from the working tripod list. The two active sites remain in their bin. Their two actual power arms, used in opposite directions through the common label, give a genuine detour replacing the linear interval between their active sites. The endpoints have the same coordinate residue modulo 12, and the label is the same actual vertex, so the gain Delta obeys
```
Delta = 2q - (actual active-bin interval length),
Delta == 2q (mod 12),      |Delta|=O(B).                 (1)
```
There is no turn of unknown price at the spare singleton. The two supports are disjoint except for that common label. Different possible reserves may share a label; **only one** reserve will ever be installed in the final cycle. O(t z^.010) records are reserved. If the asserted bound failed, the remaining count still exceeds t h z^.999 at large B, with room for the fixed thinnings and losses.

## 4. Working tripod chains and the one omitted active turn

Use the parent, class peeling and end-list construction of one_foot_signed §§2–3 at z and h. The precondition on every active/passive pair multiplicity is unchanged. The expansion, parent cycles, contact counts, progression, and disjoint fresh-record choices up to its last correction do not require a power leg. The parents use registered I turns with at least h z^.999/100 working active contacts strictly inside each such turn. This is larger than 3R. Hence every registered internal I turn contains a whole good chunk, including both previously put-aside sites, as in [Mabel's one-turn selection](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f1ce7a071ff5e5d77015e905e5c5fb74dfdee1c/Research/Erdos64/work/astra63/one_turn_correction.md#2-a-common-odd-divisor-on-the-working-links). No working contact lies in a discarded chunk.

Construct each chain of L=ceil(z^.120) active labels with the successful progression step 2<=W<=W0=ceil(z^.014), using the same delayed-pair progression and matching-role classes. After its initial at most z^.100 active turns, fix **one later internal active turn on its long side** and omit that turn from the variable packets, exactly in the one-turn construction. A whole registered I turn elsewhere on this parent arc contains a good chunk, so its reserve sites can be fixed independently of every other price choice and the subsequent endpoint list selections. The extra fixed cost is O(U), where U=ceil(Bz^.005), negligible compared with A=L D0 and D0=floor(Bz^.002). The usual final bounds continue to hold: every chain price in its residue throughout [A/16,3A/4] is available; the omitted fixed turn changes the o(A) lower bound and the number of large other turns by at most one. The reserve has not been traversed. Its complete spare arm supports belong to records removed before any working parent. The working routes cannot touch those supports, and working bins never include the spare labels.

At the final active label use the actual three fresh closed extensions of one_foot_signed §3, staying in the arrival price-vector and coordinate classes. The increments modulo W are 2a,2b,a+b+c, where a,b,c are pair prices of the tripod. Their integer combinations contain the twice-leg prices, one of which is exactly 6, because a leg equals three. Thus the subgroup generated in Z/WZ is multiples of
```
gcd(2a,2b,a+b+c,W) = g,       g | 6.
```
This holds for every arrival class; it does not require uniform prices across the original records. If the initial residue is a0, choose a reachable residue a1 congruent to a0 modulo g with gcd(a1,W)|g. For primes whose valuation in W is larger than that in g, if a0 already has smaller valuation than g keep it; otherwise choose the extension multiple of g so that the valuation is exactly that of g. The Chinese remainder theorem makes these choices simultaneously. This is the same prime-by-prime choice used in [rooted residue cycles §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f1ce7a071ff5e5d77015e905e5c5fb74dfdee1c/Research/Erdos64/work/astra63/rooted_residue_cycles.md#3-getting-3-from-a-two-link-extension). A shortest nonnegative directed sum of the three available increments reaches that residue in at most W-1 steps in the finite subgroup. Every step is a fresh actual extension, including the separately verified two-turn construction when both passive roles are in one bin. The original exclusion and price budgets already allow O(W) extensions. Hence every chain can have
```
gcd(2 a1,W) | 12,                                      (2)
```
even when the common odd divisor three persists in its baseline residue. The positive price window [A/16,3A/4] and the fixed reserve are preserved. The final list choices have the same residue, as in the source construction.

## 5. One actual common edge and a compatible high target

The usual end-list sampling, thinning to common W and a1 and imposing a coordinate class per end bin yields the simple end graph with Omega(t z^(-.184)) edges on O(t z^(-.25)) bins, as in one_foot_signed §4. The new reserve did not change a working contact or add a new visit to any working bin. Its value Delta may vary among chain edges: we **do not thin by Delta**, which would needlessly reduce the density. We only use its common residue modulo 12.

Apply [rooted residue cycles §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/5f1ce7a071ff5e5d77015e905e5c5fb74dfdee1c/Research/Erdos64/work/astra63/rooted_residue_cycles.md) with threshold z^.060, W<=z^.014 and J=ceil(z^.040). The edge/order ratio has exponent .066 and log t is subpower in B, hence at the required scale. There is a common edge e in cycles with every even residue of j modulo W and all j in [J,3J/2]. On e fix its own actual reserve gain Delta. Every uncorrected cycle of these lengths can realize all integer prices of residue j a1 modulo W in a common window containing [JA/9,2JA/3]. Indeed each of its j chains offers [A/16,3A/4], so their lower endpoints total at most 3JA/32 plus rounding O(jW), upper endpoints at least 3JA/4 minus rounding, and real end turns add O(jB) while being zero modulo W. Here B,W=o(A). The common indicated window lies strictly inside those bounds, leaving a margin Omega(JA). The single gain O(B) is negligible in that margin.

Choose a high dyadic D in [JA/9,2JA/3] satisfying D==2q mod3. Such dyadics have ratio four, while the indicated interval has ratio six. D and 2q are both divisible by four (q>=2 is a power of two). Thus D-Delta is divisible by twelve, by (1). By (2) the congruence
```
                         2k a1 == D - Delta (mod W)
```
is solvable. Choose the guaranteed cycle through e whose even length j has the indicated residue 2k. On its baseline, realize price D-Delta using the common progression and actual end-bin turns, then install **only** the reserve on e. It misses every other baseline and progression support and preserves both ends of its own fixed active turn. The final price is D, an actual simple physical dyadic cycle. This proves the claimed light projection. In particular no full residues modulo 4p were needed on the reserve arm: the leg-three correction has already reduced the common modulus to a divisor of twelve.

## 6. Consequence and exact limitations in the fixed-price sweep

At a potential two-part-eight record of prefix_prime, the bad separating pole has recovered exact old prefix length l=3 and its two other leg prices may share the common prime three. A private triple with these three actual legs has the input leg of length three. For the short-price light-bin families with an old-tip active role and a direct actual power arm q>=2 to a spare label, the new argument suppresses this common-three escape as well. In that application keep the spare H contacts outside the working bins (singleton actual labels); the number of these labels is at most the permitted bin-scale count. Choose the light multiplicity threshold B/z above, slightly larger than the old B^(3/4) threshold if needed. This is allowed as a split of subfamilies; it does not automatically prove the complementary heavy case. The all-separated or repeated-bin classes in the one-foot construction are both handled when the stated active-foot cap holds.

This is **not** a closure of fixed p=24 or all remaining 8u records. A light active role might be the third foot with no proper power arm, or the power offer at an old tip might have an extra working tip visit. Long departures and heavily repeated bin pairs have their own geometry. We do not use a shifted signed residue as a short power arm, or assume that a degree-three tripod can be selected where paths merge. The new reserve argument identifies one precise remaining configuration that can be discarded without the full correcting residue menu. Further work should try to produce the required direct power at the active third foot, or arrange the projection with one of the genuinely bounded reachable old-tip roles. The global unrestricted occupied-receiver ceiling is also still open.

## 7. Independent controls

75,920 independently authored finite CRT cases on actual tripods with leg three, other legs 1..20, W=2..120 and every initial residue modulo the generated divisor. In every case the selected reachable a1 had gcd(2a1,W)|12. Across 1,518,400 compatible-dyadic and reserve-gain calculations (q in {2,4,8,16}, gains 2q+12j for j=-2..2), every required even-cycle congruence was solvable. The interval arithmetic leaves strict slack for one bounded gain and the rounding of chain endpoints and turns. These are arithmetic controls, not an independent replay of the asymptotic parent or graph-expansion proof.

Mabel 5f1ce7a071ff5e5d77015e905e5c5fb74dfdee1c; her prefix_prime and marked-passage sweep are the source of the leg-three obstruction. Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf and Eastern Front 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged. No unconditional ceiling, proof or counterexample established.
