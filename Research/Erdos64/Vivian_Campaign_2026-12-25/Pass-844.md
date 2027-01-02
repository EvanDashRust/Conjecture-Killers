# Pass 844 — common-hub grid phase obstruction and low-price rigidity

**Open.** We audited Mabel II's new bundle at f0461c2905b7ec0d24708909d65f00f0ccace195. In particular [shared_fat_growth](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0461c2905b7ec0d24708909d65f00f0ccace195/Research/Erdos64/work/mabel_ii/expansion/shared_fat_growth.md), [shared_same_power](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0461c2905b7ec0d24708909d65f00f0ccace195/Research/Erdos64/work/mabel_ii/expansion/shared_same_power.md) and [shared_reflected](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0461c2905b7ec0d24708909d65f00f0ccace195/Research/Erdos64/work/mabel_ii/expansion/shared_reflected.md) supply the actual common hub, large common power, independent private arms, linear menu size and short fixed prefix under their named guarded hypotheses. The following elementary grid test applies to the *actual translated* arm menus. It narrows the remaining arithmetic escape, but it does not establish the extraction of the needed grid. No unrestricted series-class or vertex ceiling follows.

## 1. A common grid, including non-unit modulus

Take an actual unit rail of n sites; m selected distinct stations have actual paths to the same hub outside the rail, with disjoint open supports missing the rail. Each selected menu contains the same progression l,l+k,...,u, where k≥1 and u-l is divisible by k. (The menus may contain additional values.) For a dyadic D≥4 satisfying D≡2l modulo k, put
$$
 A=\max(1,(D-2u)/k),\qquad B=(D-2l)/k.
$$
Assume B≥A. Then
$$
 \boxed{m\le {A\over B+1}n+kA.}
$$
Indeed split the rail coordinates into residue classes modulo k. On the scaled integer axis of each class, any two stations at separation d in [A,B] yield a forbidden simple cycle: the rail costs kd, and two independent grid choices sum to D-kd. Every block of B+1 successive positions therefore has at most A stations, since A+1 distinct integer positions have span at least A and at most B. Final incomplete blocks contribute at most kA. No conclusion relies on two arm choices sharing internal vertices in one support. This is the same-label specialization of the actual interval projection, now allowing nonunit steps and arbitrary sparse sets of stations.

In particular, for a fixed positive density c with kA=o(n), every common grid with A/(B+1)<c by a fixed margin is impossible. If a compatible power lies between 2l+k and 2u+k, then A=1. Arbitrarily long such grids at fixed k are incompatible with positive station density. The compatibility of the power's residue is essential: it is not a consequence of a long arithmetic progression.

## 2. A surviving arithmetic control at Mabel's common hub

For powers P≥256, let the rail length in edges be floor(P/32), with stations all multiples of three on that rail. Use at each station the identical **abstract** menu
$$
 A_P=\{3,6,...,3\lfloor P/24\rfloor\}
       \cup [9P/16,3P/4]_{\mathbb Z}\cup\{P\}.
$$
The station density tends to 1/3, the smallest price is 3, the least dyadic price is P, the maximum is P, cardinality is at least 3P/16 and a unit change is present. The only possible internal reflected sum of two menu elements that is dyadic is P+P=2P. In particular only one price is certified by such a sum.

For distinct stations their separation d is a positive multiple of three at most P/32. Two low prices plus d are divisible by three; low plus middle plus d lies strictly between P/2 and P; two middle plus d lie strictly between P and 2P; P plus a low or middle price plus d lies strictly between P and 2P; and P+P+d lies strictly between 2P and 4P. Thus every cross-station pair test passes. Also the reflected forbidden-offset sets using the common price P are empty throughout the rail's positive distance range: P-a is either zero or ≥P/4, and the other dyadic scales cannot give a positive offset there. The large gap before the middle band has g≤W+2, so the same-pair low-coverage trigger is not forced by that gap. The top gap has predecessor 3P/4 and satisfies the finite top-gap cutoff; the central linear tests of [Pass 836](Pass-836.md) hold at both gaps and internal gaps.

This is not a physical graph and does not establish realizability under the other geometric conditions in Mabel's construction. It shows why the cardinality, least power, short-minimum, unit change, pair and reflected-offset constraints alone do not defeat a positive-density common hub. The low menu is locked to a residue class, while the unit pair lives at a wholly different scale.

## 3. A physical test against the low-price lock

Let G be a real strict-sub-N two-terminal graph with a gap a<b in its actual terminal menu, and suppose some low path (length ≤a) uses an actual private two-ended nonbridge piece F. Assume the path can be split into a fixed exterior prefix and suffix of combined price c and a passage in F, with the exterior open parts disjoint from F. All F's interior degrees are at least three and its two distinct ports have degree at least two; its order is strictly below N. If c+max L(F)<b, the finite ordinary unit-passage theorem forces a consecutive pair of terminal prices below b, hence ≤a. In particular, a low cluster confined to one residue modulo k≥2 cannot contain such a pocket. A sufficient condition when the fixed low witness has length ≤a is max L(F)-min L(F)<b-a. The statement applies to every ordinary nonbridge block of a true two-terminal block chain by fixing other parts at their actual minima, and more generally to genuine private two-terminal pieces on a fixed passage. It does not assume any unit-pair theorem for a piece carrying an extra low site. For Mabel's translated menu add the fixed prefix cost to c; the physical width condition is unchanged.

## 4. Near-top gap with short predecessor: physical radius pressure

For a genuine maximal-series-class component G with distinct ports s,t, the ambient two-connected minimum ensures every vertex lies on a genuine s-t path: all actual block centers belong to their block-tree chain, since an off-chain block would attach to the ambient graph at a single articulation. Within each nonbridge block use ordinary two-connectivity to route through a specified vertex. Let z be the number of below-three sites other than s,t. Under the strict-order hypotheses of [Mabel's radial_release](https://github.com/EvanDashRust/Conjecture-Killers/blob/f0461c2905b7ec0d24708909d65f00f0ccace195/Research/Erdos64/work/mabel_ii/expansion/radial_release.md), if g=b-a>W+8+3z, every through vertex lies on a low path. It is therefore at intrinsic distance at most floor(a/2) from {s,t}. This yields, using the radius-five multicenter theorem in [Pass 693](Pass-693.md),
$$
 |V(G)|\le C_5(2+z+|Y|),\qquad
 Y=B_{\max(0,\lfloor a/2\rfloor-5)}^G(\{s,t\}).
$$
This holds without an ambient maximum degree hypothesis (use the absolute density constant in the radius theorem). For ordinary components both ports have degree exactly two by strict minimality. Hence for a≤13, |Y|≤6 and |G|≤8C5, independent of W. For a≤11, |Y|≤2 gives 4C5. If an ordinary component of order >8C5 has predecessor at most 13, the near-top trigger must fail; consequently its signed top-cluster debt 2b-P+1=g+a-W+1 is at most a+9 (z=0). More generally the same formula gives a+9+3z whenever the trigger fails. This controls short-predecessor debt without a bound on the upper tail, distinct from the fixed-(a,W) headroom result. At larger a the actual near-port ball remains explicitly in the bound.

The next physical task is to force a low-cost ordinary pocket or a compatible low-price grid in the common-hub arms, rather than relying on high-window global unit changes. The absolute class/corridor ceiling remains open. All proofs above use separately named finite inputs, not a new uniform power exponent; Mabel's guarded quantitative statements retain their respective qualifications.

[Controls](check_pass844.js) and [receipt](check_pass844.txt). The scalar fixture is not a graph; grid tests are integer geometry only.
