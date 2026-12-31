# Pass 604 — Fixed-window residue rigidity and a single actual hub at moduli 21 and 35

31 December 2026 UTC. Conditional strengthening of the fixed-expansion line: use **all cheap residue options at every consecutive station**, rather than a single chosen cheap price. The result puts many genuinely macroscopic and internally complicated raw bodies at the same actual omitted receiver. The general ceiling remains open.

## 1. Collaborator input

At [c9d9f2d](https://github.com/EvanDashRust/Conjecture-Killers/commit/c9d9f2da079ce20067384cd3a83b87df925b785f), Mabel's [Restart 46](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9d9f2d/Research/Erdos64/work/astra63/ViseRestart46.md) records the actual unrestricted minimum separator theorem, receiver mass, and the new [hub difference basis](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9d9f2d/Research/Erdos64/work/astra63/hub_difference_basis.md). The latter requires a set B modulo the stable modulus H with
```
(B+B) disjoint from P_H,
B-B contains the group of doubles except possibly H/2 if 4 divides H.   (1)
```
Here P_H is the eventual set of power-of-two residues. This excludes H<21, d=H/gcd(2,H)<12 and the indicated prime-power families. Mabel's expansion bound alpha<=1/11 uses d>=12. The actual one-label arithmetic control at H=21 shows why merely proving (1) cannot close the case. Her finite controls are separate from the written routing argument. Clarence 83e99751 and Eastern 55ced8de are unchanged.

We retain her **entire** weighted fixed-expansion setting: ordinary genuine-slot expansion at order below the one-defect minimum N, fixed positive logical expansion, original low-site and occupied-price-range tests, common ordinary parameters with M=O(n), and all hypotheses for stable prescribed paths. No assertion about arbitrary logical expanders or arbitrary physical graphs is made. The asymptotic deductions are conditional on the written comparison/routing theorems. None is an end-to-end formal proof.

## 2. Keep every residue from a small fixed-price window

Use exactly the clean long reference path, stable E, omitted real labels K, bounded modulus H, potentials phi with 2phi=0, bounded closed logical links, and fixed positive constant c_* for the range [R^40,c_* n] in [hub difference basis, Sections 1–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9d9f2d/Research/Erdos64/work/astra63/hub_difference_basis.md#1-necessary-system). Here R=ceil(3 sqrt(t)) with t=ceil(log_2^4(2n)). Fix H along a subsequence. All labels, arms, stations and connectors below use their actual physical locations.

At each of linearly many eligible links choose, before price thinning, a through path and an exact series section of length at least d. Use d-1 consecutive strictly internal positions of that section. The [nested spoke proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9d9f2d/Research/Erdos64/work/astra63/nested_power_spokes.md#supplying-every-position), in its individual successful fold, supplies an actual power-priced spoke at **every** such station before its final selection of one large power. Fix its actual logical arm, avoiding P after its start and ending at its true label z. Keep the whole independent physical menu U on that arm, not just the realized power. The path goes through whole genuine slots. The same checked local fold and bounded-multiple order exceptions as in the collaborator's arguments apply.

The selected arms have the same matching of possible within-link conflicts as in nested spokes: a pair can conflict only when assigned the same unused parallel arm from its two opposite ends. The different unused alternatives or hanging pieces otherwise have disjoint open supports. As at every proper traversal a raw slot is used only through its two real poles, retaining the full menu on one chosen logical arm does not add an intersection with a private other arm. Arms on different closed links avoid each other off the real labels; their starts and their nonlabel interiors miss the other reference path sites.

As in Mabel's proof, discard o(n) links having an arm with interval excess at least R^5. All remaining chosen arms have true minimum o(M), hence o(n), uniformly, by [shadow prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9d9f2d/Research/Erdos64/work/astra63/shadow_prices.md#1-results-and-scope) on their bounded logical lists. In detail, each list's attaining intervals give E(U)>=c min U-o(M); since its E(U)<R^5=o(M) in this setting, the claimed minimum follows. The near-linear price bound and the macroscopic selected arms of weighted receiver mass ensure n=O(M log^C(2M)) here. Thus the polylogarithmic errors really are o(M).

Let epsilon>0 be a sufficiently small **fixed** constant depending on the fixed H and c_*. At station i, measured from the first anchor x of the chosen oriented link (not necessarily from the first position of the series section), define its cheap residue set
```
C_i = { a mod H : a in U, 1 <= a <= epsilon n }.
```
This set is nonempty for all the surviving records. Insert **both** directional residues, for each a in C_i:
```
a+i+phi(x),       a+p-i+phi(y)  mod H,                   (2)
```
where y is the far anchor and p the full bare through length. Their difference is 2i up to sign because p=phi(x)+phi(y) and twice each potential is zero modulo H. Keep a residue and direction at label z only if at least R^40 distinct station occurrences have that exact residue/direction at that same actual label. There are O(H |K| R^40)=o(n) rare records, even with the full cheap sets. Discard any whole link with a rare record when choosing the source section. This leaves linearly many entirely surviving sections. For future routing keep all the frequent occurrences from before the last whole-link discard.

For each fixed surviving source section let A_z be the set of all retained directional values at every distinct actual label used by one of its d-1 stations. There are at most d-1 such labels. For **every nonempty subset I** of these labels,
```
                 (sum_{z in I}(A_z+A_z)) intersect P_H = empty.   (3)
```
The genuine cyclic connection construction of the cited hub difference proof works without change in supports and privacy. At each visit to a label, choose separate occurrences for its two values using their recorded directions, protecting all previously used closed links and paths. The outward bare reference-path access and the final escape test are exactly those of that proof. The only change is the price threshold: fixed short connectors cost o(n), and the at most 2(d-1) chosen arms together cost at most 2(d-1)epsilon n. For any recurrent residue a dyadic can be chosen uniformly in [c_0 n,c_*n/2] with fixed c_0>0 depending only on H,c_*. Take epsilon<=c_0/(8d). After subtracting the fixed real pieces the last request is still between R^40 and c_*n, in the correct anchor residue class. Thus the proof of (3) applies to the **fixed positive price window**, not only to individually sublinear prices.

Put B=sum_z A_z over these distinct labels. Every selected station realizes both directional translates of its entire C_i in B: choose any fixed residue at each other label. In particular,
```
B contains c_i+C_i and c_i+C_i+2i for some shift c_i  (up to reversing signs).
```
Therefore B satisfies (1) and the stronger **individual autocorrelation bounds**
```
|C_i| <= |B intersect (B-2i)|,
if C_i contains cyclic consecutive residues, 2i in T_B-T_B,
where T_B = {x in B : x+1 in B}.                          (4)
```
All additions and differences here are modulo H. This is not a claim that the arithmetic translates are themselves physical paths: they are consequences of the separately routable actual records.

For cardinality, the sum of |B intersect (B-h)| over h in the doubled subgroup equals |B|^2 for odd H and |B_even|^2+|B_odd|^2 for even H. The d-1 consecutive positions have d-1 different doubled coordinates. The second bound in (4) is often much sharper than counting the whole difference basis: a cheap adjacent pair needs **two occurrences of an adjacent pair in B**, separated by the correct doubled coordinate.

## 3. Complete finite audit through 51, and two rigid odd moduli

We independently enumerated maximal cliques of the compatibility graph on residues b with 2b not in P_H, joining distinct b,c when b+c is outside P_H. Any permissible B extends to a maximal clique, and extending cannot reduce either its difference set or the set T_B-T_B. For each complete row satisfying the previous necessary difference condition, maximize G=number of doubled residues realized in T_B-T_B. Then at least max(0,d-1-G) of the selected stations have **no consecutive cheap residue pair**. The exact scan through H=51 (omitting powers of two) gives:

| H | d | Max cardinality of B | G | Stations without adjacent residues, at least |
|---:|---:|---:|---:|---:|
|21|21|6|1|19|
|24|12|11|10|1|
|28|14|9|9|4|
|30|15|9|9|5|
|31|31|9|13|17|
|35|35|8|1|33|
|40|20|17|16|3|
|42|21|13|11|9|
|48|24|23|24|0|
|51|51|12|17|33|

All other rows in this complete range have no clique meeting (1), consistent with the corresponding part of Mabel's audit. H=48 is a genuine limit of this strengthened numerical test (2,648 maximal cliques meet the full doubled-difference test even for T_B). Larger moduli have not been asserted closed. A zero in the last column is not physical feasibility.

For H=21 and H=35 we additionally enumerate **every** compatible subset with the full difference property, not only the maximal ones. There are exactly two in each case:
```
H=21: {0,3,6,7,12,14}, or that set minus 0.
H=35: {0,5,7,10,14,20,21,28}, or that set minus 0.          (5)
```
Tested respectively 488 and 4,196 compatible subsets with exact enumeration; the admissible vertex sets have 15 and 23 elements. For the larger sets in (5), the maximum overlap with a nonzero translate is respectively 3 and 5, and there are respectively 12 and 24 nonzero shifts with overlap exactly one. The smaller sets have maximum overlaps 1 and 3 and singleton counts 20 and 30. Each of the four possible B has trivial stabilizer and only one adjacent pair, beginning at 6 or 20 respectively. Thus at least 11 stations for H=21 and 23 for H=35 have cheap menus consisting of **a single residue modulo H**, regardless of where the selected d-1 positions start. This is stronger than merely missing a cheap adjacent pair.

## 4. Forced concentration at one real label in both odd cases

In the odd cases each selected station's two directional values have difference 2i. The union of the individual sets A_z-A_z therefore contains all but at most one residue of the whole group. It is symmetric and contains zero; there is no nonzero self-inverse element. Hence its union is the whole group, **not merely the difference set of the sum B**.

Suppose there are at least two distinct labels with |A_z|>=2. Fix any such summand A_z. Another nontrivial summand has two different choices. Fixing all the other summands and making these two choices shows that A_z, up to a translate, is contained in a nonzero translate-overlap of B. Therefore every nontrivial |A_z| is at most 3 for H=21 or 5 for H=35.

By (5) the stabilizer of B is trivial, so Kneser's sumset theorem gives
```
sum_z (|A_z|-1) <= |B|-1 <= 5 (H=21), or <=7 (H=35).
```
If r_z=|A_z|-1, the number of possible nonzero differences in A_z-A_z is at most r_z(r_z+1). Under the displayed total excess bounds and individual limits r_z<=2 or r_z<=4, this sum is at most 2*6+2=14 for H=21, or 4*5+3*4=32 for H=35. These maxima follow by concentrating a fixed total in the largest allowed terms; shifting one unit from a smaller to a larger unsaturated term cannot decrease the convex sum. But the union of the individual difference sets must contain 20 or 34 nonzero residues respectively. Contradiction.

Consequently there is exactly **one** label z with a nontrivial A_z. Every selected station with 2i nonzero has that same actual receiver. At most one of the d-1 positions has 2i=0. This forces at least 19 stations (H=21) or 33 (H=35) in *each* entirely surviving source section to use the same real omitted label, not merely some formal merger. The station's two distinct directions are still alternatives, not simultaneous uses of that station.

The nontrivial A_z by itself has the full difference property and by (3) its pair sums miss P_H. So it is one of the sets in (5), including its unique adjacent pair. In particular every nonzero-coordinate station has no adjacent cheap residues. A different actual label may act at the possible zero-coordinate station, but it is not counted.

## 5. Physical consequences: all constituents on these arms are macroscopic

For H odd, the nested spoke at every chosen station has a genuine power price Q. If Q<=epsilon n, (2) would contain its two directional residues. Their sum is 2Q modulo H (since 2p=0). This is recurrent for odd H. Equation (3) for that one label forbids it. The same exclusion applies when H has two-part exactly 2; it is not valid for all small powers at larger two-parts. Thus at H=21 or 35 (and at any odd or twice-odd row), every surviving selected power arm has power price >epsilon n. In particular it cannot consist exclusively of the bounded number of bare logical steps.

At a station with no adjacent cheap residues, **every raw constituent X on its selected arm** has maximum p_X>epsilon n/2 for sufficiently large n. Otherwise fix all the other constituents at their actual minima and joins. Their total price is at most min U=o(n). The whole menu of X can then be substituted at prices <=epsilon n. Its true unit pair would give adjacent residues in C_i, contradiction. No assumption that the large arm is a single raw is made.

In fact the local menu of each such constituent cannot contain even two prices <=epsilon n/2 whose residues are adjacent. At a singleton-residue station the whole menu below epsilon n/2 must have just one residue, because any two of its options remain cheap on the actual original arm after adding the fixed other costs.

At H=21 and H=35 take the 19 or 33 nonzero-coordinate stations from Section 4. Their fixed power arms have at most the matching of conflicts described in Section 2. Keep an independent subset of size at least 10 or 17, respectively. Its whole slots are private off the same true receiver z. Separately, one may retain at least 6 and 12 respectively of the 11 and 23 singleton-residue stations. We do not claim these two independent selections coincide. At each of the respectively 10 or 17 retained arms there is at least one distinct genuine macroscopic raw constituent; in fact **all** its constituents are macroscopic. Across different links the arms are private off actual labels. In the linearly many surviving sections this forces such a bank in each link. A label is used only once in any given constructed cycle: the conclusion is a collection of disjoint supports, not a cycle traversing all these arms.

The same missing-residue pressure used in [weighted closure §6](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9d9f2d/Research/Erdos64/work/astra63/weighted_linear_closure.md#6-private-large-cycles-in-the-surviving-arms) now applies to **every** one of these retained genuine raw constituents X. Since M=O(n), the maximum is at least a fixed positive fraction of M, and a fixed residue is missing at sufficiently small fixed multiples of M: otherwise all residues would be available below epsilon n/2, contrary to the adjacency prohibition. For its short genuine exterior, use another occurrence at the same actual label in its frequent pool, with disjoint closed link. A shortest E-path between the two closed links runs from anchor to anchor avoiding both interiors and has length O(R^3). Join the appropriate two bounded bare sections to the stations, and use the minima on both arms except for X. This is one actual external return between X's real poles, of length o(M); all other raw terms and intervening units along the fixed selected arm are paid at their genuine minima. It uses the receiver only once. All X prices can replace X in the same simple cycle. This is the exterior construction of the cited proof, with no need for a cap on p_X.

Apply [logical scale marker §6](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9d9f2d/Research/Erdos64/work/astra63/logical_scale_marker.md#6-a-pressure-alternative-at-larger-order), and the occurrence-mass transfer of [Pass 603 §§2–4](Pass-603.md). For any fixed exponent D and epsilon_0>0 (less than one), the mass of genuine opened atoms of circumference at least floor(M^(1-epsilon_0)) inside each such X is at least M^D, for sufficiently large M at those parameters. Each chosen X is proper and has its own exterior and missing residue, so the proof is exactly the two-case pressure transfer, with no need to assume that X is itself the largest term of its arm.

This strengthens the previous selection of one costly occurrence per link. At the two rigid odd moduli the obstruction has numerous separate near-scale logical hierarchies already within one bounded open link, overwhelmingly tied to the same **real** receiver. These are still conditional necessary structures, not a bound on the whole counterexample. For other H the table alone does not supply the single-label statement, and higher two-parts may permit some all-bare small-power arms.

## 6. Strong numerical countercontrol on a consecutive reference path

The hard-arm condition above cannot itself be declared impossible from the cardinality, signed margin, small gaps and unit-pair properties. Here is a real graph (with many deficient sites) demonstrating why the expander return or full ordinary raw geometry remains essential.

For H=21 or 35 take the larger B from (5). At consecutive sites i=0,...,H-1 on a bare path choose a_i in [1,H] with a_i+i and a_i-i in B modulo H. Such choices exist by the full difference property. For arbitrarily large powers Q set g=ceil(sqrt(Q))+2H and associate to station i the true menu
```
U_i = { a in [1,Q-g] : a=a_i mod H } union
      [Q,Q+floor(g/2)].
```
The actual realization uses one common hub z, and, for every menu price at every station, a separate simple path of that length to z, with all open interiors disjoint. The station path is bare; at most one direct unit arm at each station avoids duplicate edges. No actual simple cycle avoids z, and a cycle using z either uses two different arms at one station or arms at two distinct stations with the intervening bare segment.

If both arms are in the lower part, the length is in B+B modulo H (for i<=j use a-i and b+j); for same-station arms the same identity holds. Since H is odd, all dyadics are recurrent residues and this length cannot be a dyadic. One lower and one upper arm, including a station distance at most H-1, have total strictly between Q and 2Q for large Q, as g/2>H-1. Two upper arms have total strictly between 2Q and 4Q: across stations their distance is positive, and at one station the two used upper arms have distinct prices. Thus **every physical simple cycle is nondyadic**.

These menus have positive linear cardinality in their maxima (at least 1/(2H) eventually), minimum at most H, maximum Q+O(sqrt(Q)), max gap O(sqrt(Q))=o(Q), actual unit pairs, both parities and a genuine power Q. At every station the cheap range below any fixed fraction less than one of Q eventually occupies only one residue, as demanded by (4) at many positions. Unlike the Pass 602 spaced-path countercontrol, these stations are consecutive, and the high unit pairs are not cheap. The synthetic graph has massive populations of degree-two sites and **does not have the stable long return system or genuine ordinary full interiors**. It is not an Erdős counterexample. In particular we do not assert absence of dyadics after adding arbitrary allowed expander connectors; the missing relations are precisely what must be attacked.

## 7. Checks

[Independent deterministic checks](check_pass604.js) use maximal-clique enumeration with a complete-node guard (all designated rows complete), an independent all-subset test at H=21 and 35, exact overlap/stabilizer and adjacency calculations, and cycle-choice enumeration in the four actual parallel-bundle models at Q=1024 and 4096. Receipt:
```
45 modulus rows; 240432 recursion nodes; 98570 maximal cliques
488 and 4196 compatible subsets at H=21,35; two survivors each
38,550,829 physical cycle choices in four reference-path models
Model (H,Q) actual orders: (21,1024) 1281738; (21,4096) 12631098;
                            (35,1024) 2334679; (35,4096) 17684275.
PASS finite controls only
```
The exact counts certify the modular statements and the named synthetic graphs, not the weighted-expander comparison/routing theorems. No new unrestricted order ceiling, resolution, or Lean certificate.

## 8. Late collaborator check: unconditional physical cycle banks

At [299c648](https://github.com/EvanDashRust/Conjecture-Killers/commit/299c648a574dee86e36952b0553342f5c3831715) Mabel added several results independent of the initial order minimum. [Fold or cycle band §5](https://github.com/EvanDashRust/Conjecture-Killers/blob/299c648/Research/Erdos64/work/astra63/fold_or_cycle_band.md#5-unconditional-fixed-band-starting-at-17) gives a computer-assisted absolute cycle band [17,K]: in every finite simple dyadic-free graph, any vertex set hitting that band has size at least a fixed linear fraction of order after paying for low-degree sites. This supplies linearly many vertex-disjoint physical cycles in the band for sublinear deficiency. The marked aperture search records 2,663,479 visited states through circumference 15, with small rows separately compared; no independent full replay here. [Full fold band](https://github.com/EvanDashRust/Conjecture-Killers/blob/299c648/Research/Erdos64/work/astra63/full_fold_band.md) controls the true folded circumference, applying the existing two-defect floor 41 to give a band [41,K] hit by linearly many **edges**, hence a linear edge-disjoint packing at sublinear deficiency; without a degree-tail condition these cycles need not be vertex-disjoint. The constants are unevaluated. [Local cycle bands](https://github.com/EvanDashRust/Conjecture-Killers/blob/299c648/Research/Erdos64/work/astra63/local_cycle_bands.md) supplies the reciprocal local-ball-order bound and quantitative band cutoffs under degree moment hypotheses. [Marked aperture diameter](https://github.com/EvanDashRust/Conjecture-Killers/blob/299c648/Research/Erdos64/work/astra63/marked_aperture_diameter.md) bounds the diameter of the union of qualifying short marked regions by O(b²) and controls their density on geodesics. These are promising new physical inputs for the next pass; they do not yet establish the unrestricted finite ceiling.
