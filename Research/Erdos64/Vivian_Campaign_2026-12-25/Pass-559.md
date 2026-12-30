# Pass 559 — period-free closure of dense exact folds, and true turn moduli before coordinate thinning

30 December 2026 UTC. **Written conditional reductions of the remaining odd-period branch.** No unrestricted order ceiling, complete counterexample, or new Lean closure.

Latest reviewed Mabel [107fd0d5](https://github.com/EvanDashRust/Conjecture-Killers/commit/107fd0d54c68035d3fa16079138345ea77eacd29). [Station price gcd](https://github.com/EvanDashRust/Conjecture-Killers/blob/107fd0d5/Research/Erdos64/work/astra63/station_price_gcd.md) independently extends Pass 558's menu correction and allows unequal arm prices on either side, choosing an actual compatible sum modulo the crossing gcd. [Folded residues](https://github.com/EvanDashRust/Conjecture-Killers/blob/107fd0d5/Research/Erdos64/work/astra63/folded_residues.md) shows that every fully restored successful two-tip fold gives at least one compatible pair. Its horizontal test still needs a sufficiently short multiplicative period. At the top [close origins](https://github.com/EvanDashRust/Conjecture-Killers/blob/107fd0d5/Research/Erdos64/work/astra63/close_origin_projection.md) and [active turn gains](https://github.com/EvanDashRust/Conjecture-Killers/blob/107fd0d5/Research/Erdos64/work/astra63/active_turn_gains.md) give a general companion bound, now forcing deficit greater than (2-o(1)) times the individual arm score for almost every compulsory high occupied arm, without constructing the bypass. The present pass targets the independent odd-period obstruction in the narrow comparison. Clarence 83e99751 and Eastern 55ced8de unchanged.

## 1. Dense actual end menus from exact service

Work first in the full private successful folds of [folded residues §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/107fd0d5/Research/Erdos64/work/astra63/folded_residues.md#1-a-finite-folded-lemma), with two contacts x,t, a real open part U and the temporary H apex z. The through core F excluding z is **exact** of length p. In this case its crossing-menu gcd is g=2p. Suppose its genuine exact-service construction (restorations and required genuine unused-side spare arms) can be made with power costs at most C. There is one power arm at every internal position of a chosen through path; apply the positive one-sign choice of the folded-residue argument. This is an exact-length result which needs neither a low two-part of p nor a period assertion.

For precision recall the positive one-sign rule. Distinct private arms have different positive images i+c_i; otherwise the intervening actual path with the two true powers closes a dyadic in the successful fold. The only possible conflict of the exact-service construction is between the poles of one unused alternative. For a common through length l, a colliding positive pair would prescribe an ordered difference of powers exactly l. Such a representation by two distinct powers is unique (its lower exponent is the two-adic valuation of l). If both alternative choices produced this collision, the two equal power paths at one pole, avoiding the other pole and disjoint outside the apex, would close a genuine dyadic. These are nontrivial spare arms. Choose the unused alternative avoiding the collision and recurse inside the selected alternative, preserving exact lengths. This is precisely Mabel's existing sign rule, not a new comparison treating several alternative arms as simultaneous.

The p-1 different integers
```
i+c_i,   1<=i<=p-1
```
are all actual **x-to-label** prices, by following that chosen through path from x to i and the corresponding true arm to its actual last label. These paths miss the opposite tip t, since i is interior and the arm avoids the chosen passage. Distinct prices can use different real labels; the whole support is private between different records. Thus for every such record its X menu contains a set S of p-1 distinct integers in the interval

```
I = [2,p-1+C].
```

The density matters more than finding one compatible pair in a single S+S. Two different records with the same p and the same upper cap C, which need **not** have equal S or equal actual labels, give the following common guarantee:
```
[2C+2,2p] intersect Z   is contained in S_i+S_j.       (1)
```
Indeed each subset misses at most C-1 points of I. For an integer T between 2C+2 and 2p, there are at least 2C-1 ordered representations of T as a sum of two points of I: the count is the minimum of T-3 and 2p+2C-1-T and the full size of I. At most 2(C-1) of these representations can meet holes from the two records. At least one remains. This requires a nonempty indicated interval; below C is at most p/2. All choices in (1) are actual single paths on **different** records. In particular no simultaneous use of the two positive images on a single conflicting pair is involved.

Thus even when there is no common individual station price, there is a common interval of **numeric endpoint sums** available on every pair of distinct records. The individual station prices and real receiving labels can be chosen after the horizontal target has been determined. This is the useful difference from a single compatible pair requiring an arbitrarily long recurrence period.

## 2. High powers revisit the middle residues quickly

Put q=2^nu_2(g), u=g/q odd (g=2p in the present exact case). For exponents at least nu_2(g), a power of two has residue q times the corresponding doubling orbit element modulo u. If u=1 its residue is zero. Otherwise no orbit element is zero. For every nonzero r modulo odd u, one of its next ceil(log2 u)+1 iterates under doubling modulo u lies in [u/4,3u/4]. Indeed if r<u/4, double it until first entering that interval; no wrap occurs before doing so. If r>3u/4, do the same with distance u-r from u; the original residue remains on the other side until the first such entrance. This gives an exponent-gap bound O(log(2u)) rather than ord_u(2). It uses no claim on the multiplicative order.

There are two useful forms of the dense-sum hypothesis.

* **Low two-part form.** If 1<=C<=q/4, then 2C+2<=q (q>=4 is automatic). Every nonzero representative q r with 1<=r<u belongs to (1), as does the representative 2p for zero. Thus *every* sufficiently high power has an actual representative in the common pair-sum interval; there is no restriction on its exponent at all.
* **Small relative cap form.** If C<=p/8 and p>=8, then (1) includes the entire middle of the mod-g residue circle, [g/4,3g/4]=[p/2,3p/2]. It also includes 2p for the zero case. Even if C greatly exceeds q/4, every block of O(log(2p)) consecutive sufficiently high exponents contains a target whose residue has a common actual representative in the pair-sum interval. More generally 2C+2<=p/2 suffices for this version. The modest p>=8 condition can be dispensed with for a fixed small p by the existing period rule.

At the station scales p<=F/2 and log F=(log B)^.01. Hence O(log(2p)) is negligible compared with both the available common light-chain log window .001 log z and the angular subdivision depth of order log B in the heavy proof. This is independent of how long the *period* of the powers modulo p happens to be.

## 3. Station projection with deferred endpoint prices

Here is a period-free use of §§1–2. Work in the same far-span, private-support, rail damage and small-label conditions as [station projection](https://github.com/EvanDashRust/Conjecture-Killers/blob/107fd0d5/Research/Erdos64/work/astra63/station_projection.md#1-statement), with all crossing prices bounded by F and all individual station choices bounded by O(F). The proof permits an absolute constant rescaling of the price cap in these uses. Suppose every record has an exact crossing price p and a successful fully restored fold supplying S as above. In the low two-part or small relative cap case, thin to one common p and C (at most F² choices), but **do not thin to fixed station prices**. Use the common residue condition and one dyadic R representative s in interval (1). The argument works for arbitrary orders and includes both the light and heavy pair cases. In particular it proves the same contradiction to a bank of size at least m/F, up to the initial failed-fold charge O((1+|H|)log m). Here we are thinning a bank whose records already have these exact-service caps, not presuming them for every cheap region.

### Light case

Use the representative p on every crossing and the original contact-residue thinning modulo 2p. Build the alternating parents, sectors, variable-step progression W and final-label extensions just as in station_projection §3. Reserve the two endpoint records (both I-side) and their unused opposite bins as before. Each record offers its entire X price set from the fixed tip; reserving its whole support in advance is sufficient, since an actual choice can be made at the end. No used crossing belongs to either terminal record.

Choose a dyadic target R in the common horizontal-chain window
```
[K D0/z^.001, K D0/2],
```
with its residue admitting the fixed numeric representative s in (1). By §2 the exponent gap is O(log(2p)), much smaller than the log width of this common window. Choose s once, before deciding the number of residue extensions. The baseline of each chain variant is its horizontal cost plus the **same numeric terminal sum s**. Although the two individual terminal prices may vary when the end is moved to a fresh record, every distinct pair of end records realizes s by (1). The original alternating horizontal costs are zero modulo 2p. Thus the target correction by extra two-link extensions, each adding 2p modulo W, works unmodified: R and the baseline agree modulo gcd(W,2p). The first endpoint price itself need not be picked until the particular variant and last record have been fixed. All possible first-arm choices use the same reserved record and no used label. The changes of individual terminal charges do not affect the earlier turns because their sum is kept exactly s. Its size is at most 2p, within the original O(F) terminal bill.

Consequently R is a true path length or cycle length on the chosen variant. Equal H labels give a dyadic, distinct labels give a power opening internally avoiding H. Deleting the used and reserved bins, repeating and applying fixed-power projection is the original count. This argument avoids a subtle error: choosing different endpoint pairs with unrelated *sums* after each residue extension would change the congruence one intended to correct. The common actual-sum interval is used to keep that sum fixed.

### Heavy case

Use the same matching of heavy bin pairs and the original red/blue pieces of length sqrt U, retaining disjoint active bins and private partners. The local detour menus and signs with gcd 2p are unchanged. For any two marker records the new common starting term is the marker distance plus an available s in (1). All intermediate signed gains are multiples of 2p. Pick the angular parent at a permitted dyadic R with residue in (1); by §2 the gaps between eligible levels are O(log(2p)), not the multiplicative period. In the density-entropy proof select parent levels at least the original subdivision depth apart and advance at most O(log(2p)) further to the next eligible level. There are still Omega(log W/log B) disjoint tested subdivisions, enough for the entropy bound O(log B). No thinning by selected s or by particular individual end prices is needed before the regular-parent search. The initial distribution of markers is therefore unchanged.

Choose the two actual marker positions from the translated occupied children as in station_projection §4. **Now** choose a common numeric s of the target residue and realize it by the two end records' actual prices. The correction remains in the signed progression: all prices are congruent correctly, s<=2p=O(F), while the cell rounding distance e is of order R/B^10, much larger than F and B^4. So the sign and the correction capacity are unaffected by the endpoint choice. All turns and end arms are actual private paths, even if their actual H endpoints differ with the selected prices. Thus obtain one opening per good piece, and fixed-power projection contradicts their count, as before.

The power-exponent restriction has been removed in this **dense exact-fold** case only. An application in the cheap exterior matching of two_power_prefixes uses the whole private restored two-contact region, every contact-to-contact passage bounded by F/2 as before, and separate folds at H. There are two concrete sufficient ways to get the new cap:

1. In the high-two-part branch of the finite folded-residue proof with **no** projected power satisfying q|2c (on a through passage, including permissible spare offers), the original clean lemma makes the region exact, q>=16, and the coherent exact service can use powers at most q/4. This is the low two-part form of §2. In fact the density already used in the folded proof gives (1), not just a single compatible residue. Thus this branch cannot evade the projection merely by a long period.
2. For a full restored region with arbitrary original menu gcd G>=32, if its genuine required restoration/spare powers satisfy the low cap G/16, then [Pass 557](Pass-557.md) with largest dyadic at most G makes the through core exact (the genuine case of that theorem). Now G=2p and the service cap is p/8, giving the small relative cap form. The same conclusion holds directly for an exact region with a coherent service below that relative cap. This is a sufficient condition with all the original comparisons justified, not a bound on the true menu inferred just from its order.

In the current narrow scales d=V64, B=V65, F=V67, the cheap proper prices below 2V68 and label count O(m/V62) fit these estimates. Hence a full private, cheap, two-contact residual bank cannot be explained entirely by this dense-exact case, even if its odd doubling periods are enormous. Large eligible power offers, failure to find a small-cap full service, incomplete middle stars and occupied expensive endpoints still require separate treatment.

## 4. Heavy turn offsets can reduce the modulus before residue thinning

This is another period-shortening route, independent of the dense menus. Use the heavy-pair branch of [station price gcd §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/107fd0d54c68035d3fa16079138345ea77eacd29#3-heavy-pairs) **before** imposing the original contact residue classes. After fixing representative p, crossing gcd G and appropriate true terminal charge data, take one physical bin pair with at least five rungs (in a heavy pair there are far more than 2F). Let x_i,y_i be its active/passive coordinates, all contacts distinct on each rail. The actual one-detour gains over the active passage have gcd

```
g_turn = gcd(G, { |y_j-y_i|-|x_j-x_i| : i<j }).
```

To prove this write a gain as p_i+p_j+delta_ij, with one actual price from each of the two different records. The gcd of the entire gain menu with zero divides every crossing-menu difference: vary just one price on a used detour. From any monotone triple of five rungs the two neighboring gains minus the extreme at representative p gives 2p. Thus the gain gcd divides G. Subtract 2p from each baseline gain to obtain its actual delta; conversely every gain is divisible by the displayed gcd. The proof works with different actual menus of common p and G, and never uses incompatible detours at the same time. One may keep a small witness list of offsets, but taking the full menu of the bin pair for its single permitted local replacement is also legal.

**Heavy reduction.** Suppose the disjoint heavy bin-pair supply with g_turn of small odd doubling period has size m/B^(1+o(1)) after fixing the crossing data (for example a fraction F^(-O(1)) of the original matched heavy pairs suffices). Take heavy multiplicities in the fixed-data bank before any coordinate-residue thinning. Thin the disjoint pairs by that divisor (<=2F) and by the same-side or opposite-side charge rule as in station_price_gcd. The thinning loss is subpower in B. Retain the complete detour menu on each selected intermediate pair: its gcd is now g_turn, not the larger crossing gcd. If an endpoint charge A was compatible modulo G, it is compatible modulo this divisor; it suffices more generally to have compatibility at the divisor itself. Cut into red and blue pieces with disjoint partners, avoiding H and all breaks. Thin the marker coordinates in each red piece merely modulo g_turn. The signed progression uses the detour gains divided by g_turn and the same density estimates; all menus have O(B) raw diameter.

For the **same-side finish**, take the actual c1,c2 prices on the corresponding two endpoint records and use the original two-marker interval. For the **opposite-side finish**, we can ensure the extra terminal turn is a multiple of g_turn without imposing residue thinning on the intermediate menu. A heavy pair has more than 2F rungs, at most g_turn<=2F active residues. Choose two distinct rungs with the same active residue modulo g_turn, mark the earlier active one, and reserve the later one for the alternative endpoint role. The corresponding passive distance is divisible by g_turn by its defining delta equations. At the right endpoint cross along the marked rung at representative p, turn to the later rung's passive contact, then use that other record's true c2 arm. Its possible extra active visit is strictly after the right marker and hence off the traversed red interval. This is the genuine opposite-end finish of station_price_gcd, except the extra turn is zero modulo g_turn rather than necessarily modulo 2p. Its cost is at most B. The intermediate choices use different bin pairs; the left end's own blue bin is reserved. The terminal charge is c1+c2+p plus this bounded turn, congruent to A modulo g_turn. Two-endpoint prices on the same record are never demanded together.

Now perform the angular parent selection at exponent spacing for the small odd period of **g_turn**, and round the translated cells with the bounded terminal cost in the actual correction, as before. This supplies a genuine opening per good red piece and the usual fixed-power contradiction. There is no assumption that many heavy pairs in the original bank have such a reduced period. It is an alternative to running the old gcd-thinned calculation when that period is already short, and it does not solve the low-multiplicity branch.

### Local structural consequence if odd factors persist

There is a stronger diagnosis of little or no modulus reduction. For each odd prime power l^k dividing g_turn, the distance equations say
```
|y_j-y_i| = |x_j-x_i|  (mod l^k) for every i,j.
```
If some active gap is a unit modulo l, square these equations and subtract the two equations involving two fixed anchors. Since 2 times the anchor gap is a unit, one obtains y_i=epsilon x_i+b modulo l^k for every contact, with one common sign epsilon in {+1,-1}.

In fact the assumption of a unit active gap can be removed. Let s be the minimum l-adic valuation of the active differences, clipped at k. The passive differences have the same minimum (the signed difference equality implied by the above congruence). If s=k both coordinate sets are constant modulo l^k, so the claimed affine relation is trivial. Otherwise translate both sets by one anchor and divide by l^s. These are integer coordinates and their absolute-distance equations hold modulo l^(k-s). Now there is a unit anchor gap, so the preceding squared-distance subtraction gives one sign modulo l^(k-s). Multiplying back by l^s yields the affine relation modulo the **full** l^k, not just modulo the prime. Explicitly for normalized variables with anchor separation a, choose the sign so the matching passive anchor gap is a; subtracting
```
Y²=X²,   (Y-a)²=(X-a)² (mod l^(k-s))
```
gives 2a(Y-X)=0, hence Y=X at that modulus. This uses actual distance equality up to sign before division, not merely an equality of squares at the original lower precision.

Chinese remaindering gives y_i=sigma x_i+b modulo the odd part of g_turn, with sigma²=1; sigma need not have the same sign at each prime. Thus retaining a large odd factor requires true affine alignment of the entire heavy bin pair's contact coordinates at that factor, even if they initially concentrate to one residue modulo its prime. This sharpening does not prove a density of misaligned pairs. It identifies what must be broken by actual extra contacts or turns. Local bin alignment need not extend to another pair.

## 5. Controls and remaining objective

Independent bounded checks:
* 20,000 sampled pairs of different sets of the form in §1, p between 3 and 127 and C<=floor(p/2). Checked 1,918,970 integer sums in the common interval; zero missing.
* Every nonzero residue of every odd modulus 3 through 1001 (250,500 starting residues) reached the middle band within ceil(log2 u) doublings, zero failures.
* Exhausted ordered four-contact coordinate vectors modulo 9 after setting both initial coordinates to zero. Among 1,457 cases satisfying all pairwise signed-up-to-reflection difference congruences, all obeyed one global affine sign. This includes the concentrated cases.
* 30,000 deterministic sampled five-rung price menus with unthinned contact coordinates and passive permutations validated the exact turn gcd, zero failures.

These are arithmetic controls, not validation of the expanding-parent or entropy inputs. No repository code executed. Main unrestricted upper ceiling remains open: expensive occupied receivers with near-double bypass loss, incomplete middle stars, and variable cheap full regions or low-period corrections beyond the proved dense-exact case remain.
