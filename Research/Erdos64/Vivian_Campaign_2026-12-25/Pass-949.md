# Pass 949 — Leviathan: all compulsory ordinary separators form a real independent passage chain

Pass948 localized a high price behind one separating vertex in the no-two-packing branch. Cutting at a single separator can lose a factor of two in the maximum at each step. The full chain of compulsory ordinary separators instead has an exact product of genuine physical passage menus. With a true wide exterior bank, its entire low cluster is jointly absorbable (including pair-dependent endpoint shifts). A sufficiently high original maximum then forces one specific slot with a large actual gap, without repeated halving of maximum prices.

## 1. Physical slots in the connected ordinary test

Use a connected open test U with true used labels A,B each of size at least two, all proper transverse paths nonempty. Assume there is a proper crossing but no two vertex-disjoint proper crossings with distinct end labels. Pass946 gives an ordinary vertex through which every proper crossing passes. Let S be the complete set of all ordinary vertices compulsory for every proper crossing, in their order along a genuine shortest transverse path J. This set is nonempty.

Every compulsory separator j has the following property: each connected component of U-j meets labels of at most one color, since otherwise there is a proper crossing missing j. Every proper crossing visits all the compulsory sites, in their order along J. Indeed for two such sites j before k on J, the component of U-j containing k sees B by the J suffix from k to its real B label; it cannot see A. A crossing therefore cannot visit k before j. This holds for every pair of compulsory sites.

Include the actual end classes A and B as the ends of the ordered list of separators. Between each consecutive pair define a slot: all actual proper passages between those two separators, or from an A label to the first separator, or from the last separator to a B label, with ordinary interiors avoiding all compulsory sites and old labels. Keep only connected ordinary components capable of such a passage; include a real direct edge as a trivial price-one option where applicable. The slots have pairwise disjoint ordinary supports. To verify, for any actual compulsory site j, all path segments strictly before j lie in components of U-j seeing A, using the path prefix of an actual transverse extension; all after j lie in components seeing B. These components are different. Conversely any proper passage between consecutive separators avoiding the other ones extends to a proper crossing with the fixed J flanks: the component lies on the far side of all earlier compulsory sites and the near side of all later ones (by connectivity and the respective J pieces). It therefore misses the fixed prefix and suffix. The same check works at the end slots with an arbitrary true A or B label. If a component capable of a middle-slot passage saw an old label, the corresponding prefix or suffix extension would bypass a compulsory site; this is impossible. Also it cannot touch a nonconsecutive compulsory site, by the same extension. Thus every such component keeps its full true ordinary incidences, except previously counted actual parent losses, in its own two-ended slot test. Distinct slots may meet only at consecutive separators.

All choices through successive slots consequently concatenate to one actual simple cross path. For each slot let d_i and P_i be its minimum and maximum over its physical passage menus (the first/last slots use all actual end labels). Then exactly
```
                        t=sum d_i,    P=sum P_i .
```
In particular J uses a minimizing choice in each slot. Write its actual end labels a0,b0. This establishes a true serial product, not a claim that independently chosen paths inside different parallel components of a single slot can be used simultaneously.

## 2. Jointly absorb the low clusters

Use the translated exterior banks of Pass946/947, common width W, reference pair a0,b0 interval [l,u], relative shifts |e_ab|<=sigma, and E=u-2l of either sign. Let g=T-(t+u)>0, with g<t-E. Assume W>=2sigma.

For an internal slot, let b_i be the top of its initial cluster: begin at d_i and continue through successive actual prices whose adjacent gaps are <=W+1. For an end slot use the narrower gap cutoff W-2sigma+1 instead; its menu is the union of actual end-dependent passage prices. These are actual integer prices sorted without multiplicity.

For all internal slots together hold the original two endpoint choices fixed and add all choices up to b_i in each slot. Their successive gaps <=W+1 fill the complete actual cycle interval from t+l up to t+u+sum_internal(b_i-d_i), by the independent slot product. Thus
```
                      sum_internal (b_i-d_i) < g .
```
For each end slot separately freeze every other slot at its J minimum and choose its actual end label according to the specific price. The true exterior cycle interval at each successive price c has lower endpoint t+l+(c-d_i)+e, where |e|<=sigma. Since adjacent prices in the initial cluster differ by at most W-2sigma+1, the resulting intervals overlap or touch even with independently changing endpoint labels and signs of their shifts. Start with the original actual minimum route (shift zero). At the top b_i its upper endpoint is at least t+u+(b_i-d_i)-sigma. Dyadic avoidance therefore implies
```
                b_i-d_i < g+sigma    (each end slot).
```
There really are two end slots since at least one ordinary separator exists. We do NOT sum endpoint-dependent shifted menus as if the shift were additive across both labels. The two end inequalities are individual true tests, and the middle inequality uses fixed endpoints. Their combination is a bound on the sum of actual cluster tops:
```
                sum b_i < t+3g+2sigma .
```
If the original maximum P is at least t+3g+2sigma, some slot has actual prices beyond its initial cluster. The next such price c_i has c_i-b_i>W+1 in a middle slot or >W-2sigma+1 in an end slot. Also its lower predecessor b_i<d_i+g+sigma<=t+g+sigma. This is a true large price gap in one slot; no alignment of different dyadic exponents was needed.

## 3. Extract one true smaller connected child without damage

Take a physical component of the relevant slot that realizes a price above b_i (necessarily nontrivial if the gap is positive). If it also has lower prices, it inherits the actual forbidden slot gap; if not, its true minimum is above the gap. Its ordinary full-star data are preserved by the slot separation in §1. The new two classes are the actual adjacent compulsory sites for a middle slot, or one separating site and the true old labels of the appropriate color for an end slot. For every actual pair in this child, fix the shortest physical passages through all other slots as on J. Their total price is t-d_i. Concatenate these with the old exterior family for the resulting actual parent endpoints. They are genuine disjoint exterior paths avoiding the child open component and shift the same original interval by t-d_i plus the appropriate old pair-dependent shift. Old labels are not merged. Thus the actual child ordinary rank drops, with no additional low-site damage from removing the other slots. The signed shift increase is exactly t-d_i before the old endpoint shift, not the largest parent path price.

This is a stronger no-packing obstruction than selecting a maximum of one of two sides and losing up to a factor two repeatedly. If P is large versus t and sigma in an actual wide bank, it localizes a large price gap to a specific physical subslot or yields a high minimum directly. When c_i>3b_i+2 and lower routes exist in the child, the earlier true gap low-hull descent of Pass915 (opposite-color approach cost) can be used, carrying the banks for the new transverse cut; if one needs to change cuts arbitrarily and inherit all pairs, the stronger all-pair hypothesis of Pass913 must be verified separately. The outcome is still a strict physical descent and an explicit residual ratio/damage question, not an absolute universal series-class ceiling.

[Controls](check_pass949.js) and [receipt](check_pass949.txt) exhaust small serial product banks, including distinct endpoint-dependent translations, verify individual and middle absorption inequalities and the true-gap extraction threshold. The physical slot disjointness is proved from the actual compulsory separators above.
