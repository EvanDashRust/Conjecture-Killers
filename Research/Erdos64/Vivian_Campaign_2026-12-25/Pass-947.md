# Pass 947 — Leviathan: complete two-class physical descent, including negative signed debt and cumulative damage

Pass946 extended the linear fan obstruction to arbitrary two true terminal classes. Pass944 had proved the actual uncovered-station descent only for one source. Here we complete the two-class descent and its restoration, then retain an exact ledger under successive applications. The fan bound actually works even when the signed exterior surplus becomes negative; no iteration may silently demand it remain positive. The new cut minimum grows geometrically, the ordinary rank decreases strictly, and all exterior shifts and modest damage remain controlled at the new scale.

## 1. Two-class uncovered station and actual smaller region

Use the actual parent U and true cut A0,B0 of Pass946, with a shortest proper physical transverse path J from a0 to b0 of price t, full translated exterior intervals [l+e_ab,u+e_ab], and both formal endpoints in the cheap-bypass cover calculation. Suppose for a cutoff h>=2 an actual internal extended-rail station j (possibly one of a0,b0) cannot be straddled by a bypass of price <h. Suppose two vertex-disjoint proper A0-B0 paths exist, as in that fan test. Hence a real formal path survives after deleting j.

Delete every ordinary vertex of J from the open ordinary set, keeping its actual labels. Define the new near list A as all actual J vertices before j together with all old A0 labels not on J; define B from actual J vertices after j and all old B0 labels not on J. Do not include either formal endpoint. Omit j itself at first, even when it is an old label.

Take a genuine surviving proper A0-B0 path avoiding j (one of the two disjoint paths does). It starts on the new near side and ends far. Split at actual visits to J and parent labels. Some consecutive pair is on opposite sides, with its open segment missing J and all old labels. Every such segment yields an extended-J bypass straddling j: prepend the formal source if its near endpoint is an old A0 label off J, and append the formal sink if its far endpoint is an old B0 label off J. Its price therefore is >=h. In the physical unit-edge graph it has nonempty ordinary interior. Choose the actual connected component Z of the remaining U containing that segment, retain all its actual incidences to A union B, and discard unused labels and label-label edges.

Every transverse proper path in Z across the new cut is by the same reasoning an extended-J bypass straddling j. Thus the new minimum is >=h. Every ordinary site of Z keeps its entire old test-star except possible incidences to j; excluding other ordinary components loses no edge, and old labels were all retained on their licensed side. The new ordinary rank decreases strictly since J originally had at least one open site. The closed order remains within the original strict comparison guard. New low sites are only the actual sites newly deficient upon omitting j.

## 2. All-pair translation ledger

There are four endpoint types for a new cross pair a,b. When both are old labels off J, keep their old bank. When a lies on the real prefix of J, attach its reversed prefix from a to a0 and use the original bank for a0 and the indicated original far label. When b lies on the real suffix, append the J suffix from b0 to b to the appropriate old bank. If both are rail positions, use the original a0,b0 bank with both attachments. These two physical rail subpaths never intersect because they are on opposite sides of j. The original exterior paths avoid U and their own endpoints are the appropriate a0/b0 or genuine old labels; an unused old exterior label on the fixed exterior route does not spoil the simple closure of a proper new transverse route, which has no such internal label.

In all four cases the interval is an actual translation of the SAME [l,u], with new shift equal to some old shift plus a nonnegative fixed real rail cost of at most t. If old shifts were in [L,Umax], new shifts are in
```
                          [L,Umax+t].
```
Width W=u-l is unchanged. In particular this applies to both endpoint changes at once; one does not add an unlicensed second entire rail cost.

Pass945's neutral-station restoration works identically on this new actual cut: for every ordinary neighbor v of j in Z measure its proper shortest access to A and B within Z, both finite. Their sum at least h. Choose r=floor(h/4) (for h large enough that r>=1 and 2r+1<h). Restore j as ONE actual label in either side, keeping incidences whose feet have access <=r to that side. Every new cross proper route then costs >=h-r+1, by concatenating its chosen initial foot's cheap opposite extension and loop erasure in Z. The two access hulls are disjoint and nonadjacent. For an ordinary rail station j both restoration orientations have these same exterior families: use the actual rail prefix or suffix for j itself. If j is the old label a0, restore it only to A; if it is b0, restore it only to B. Reversing an old endpoint to the opposite color would require the original exterior family for another pair to miss j internally, which is not part of the hypotheses. This endpoint qualification also corrects the unqualified sentence about r0 in Pass945. In the permitted orientations the new shifts are again within [L,Umax+t]. The neutral site is not split into artificial vertices. A high-damage old-endpoint station may only offer one licensed orientation, so the two-orientation rescue dichotomy is used only when both are licensed. The exact new degree-damage count is the old truly low count plus the number of its formerly full ordinary neighbors not retained in the chosen cohort. If neither restoration has modest loss, the remote-feet or separated-two-cheap-hulls alternative of Pass945 applies verbatim.

Consequently one covered-fan contradiction gives an actual new transverse receiver of strictly smaller ordinary rank with new minimum t' >= h-r+1 >= 3h/4, same full bank width, a precisely bounded shift increase, and only the omitted neutral station's actual newly low neighbor bill. P' may be arbitrarily large.

## 3. The signed surplus need not stay positive

The linear fan bound of Pass946 did not logically need the sign E>=0. Write E_ref = u_ref-2 l_ref for the actual interval associated with the chosen current shortest pair. Original dyadic avoidance of [t+l_ref,t+u_ref] gives g=T-(t+u_ref)>0 and g<t-E_ref at any sign of E_ref. Thus M=2t-E_ref+sigma is still positive and >t (since E_ref<t). The individual bypass cap c<M, the covered optimum parity disjointness when h>=2M, all end-choice intervals and the resulting F<5t-2E_ref+2sigma remain valid for this possibly negative value of E_ref. The width guard remains h+2sigma<=W+1 and must be checked at each state. No alteration of the proof of Pass946 is needed except removing the unnecessary nonnegative-sign convention. In particular a decreasing signed reserve is a real debt, not a license to reuse the original E as if all translations were zero.

## 4. Exact descent inequalities over successive applications

Normalize the initial reference interval to [l0,u0], E0=u0-2l0 and initial old shifts within [-sigma0,sigma0]. Keep this base interval throughout the iteration, as in Pass916. At state k let t_k be the actual shortest proper transverse price, e_k its reference shift and sigma_k the maximum absolute difference of any current pair shift from e_k. Let z_k be the actual ordinary low count. If the current width guard holds choose h_k=2M_k=4t_k-2(E0-e_k)+2sigma_k (integer with all real lengths). Suppose actual two-path packing exists and its minimum F_k violates the linear bound. Some station is uncovered at that cutoff. Use §§1–2 and restore with r_k=floor(h_k/4), provided modest damage is available.

Since E0-e_k<t_k, h_k>2t_k (sigma_k>=0). Thus
```
                 t_(k+1) >= 3h_k/4 > (3/2)t_k.
```
If restoration is not needed the increase is even larger. At every step the actual ordinary rank drops; no infinite iteration in one finite parent is possible. The cumulative shift ledgers give
```
  -sigma0 <= e_k <= sigma0 + sum_{i<k} t_i <= sigma0 + 2t_k,
  sigma_k <= 2sigma0 + sum_{i<k} t_i <= 2sigma0 + 2t_k .
```
These bounds allow negative current signed excess E0-e_k. If chosen restoration creates at most eta*h_k new actual low sites each step, h_k <= (4/3)t_(k+1) and the geometric growth give
```
                   z_k <= z_0 + 4 eta t_k .
```
The added low bill is linear in the new scale, not in the total number of descents or in the old high degrees.

The admissible width requirement h_k+2sigma_k<=W+1 has the explicit bound
```
    h_k+2sigma_k = 4t_k-2E0+2e_k+4sigma_k
                        <= 16t_k - 2E0 + 10sigma0 .
```
Thus the width condition cannot fail while 16t_k-2E0+10sigma0<=W+1. If it does fail, necessarily
```
                       t_k > (W+1+2E0-10sigma0)/16 .
```
For an initially well-aligned bank with positive initial reserve this means the wide-bank expensive-fan regime drives the transverse minimum to a fixed fraction of the inherited width, unless earlier the actual two-fan becomes cheap, the packing fails, or a genuinely damaged restoration is forced. The same ledger applies to any number of consecutive qualifying steps and does not rely on a uniform finite-test constant.

## 5. Remaining escape

This closes the formal loop between the linear two-class fan test and actual cut descent: endpoints can change repeatedly, the child is again a real two-class test, the exterior interval is not lost, and its cumulative price and degree debt are explicit. It does not prove that expensive two-fans persist, or that their absence constrains a huge maximum terminal price, or that the high-damage restoring alternatives cannot recur. In particular reaching t comparable to W is a legitimate end of THIS wide-bank argument, not a contradiction by itself. The bounded-ratio short-exterior results and actual high-owner geometry must tackle the complementary regimes. No graph-independent series-class ceiling follows yet.

[Controls](check_pass947.js) and [receipt](check_pass947.txt) test the actual mixed-label component extraction and exterior shift cases, the geometric cumulative ledgers, and the width inequality including negative signed excess.
