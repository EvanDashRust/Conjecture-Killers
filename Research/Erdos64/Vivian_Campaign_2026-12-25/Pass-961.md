# Pass 961 — Leviathan: exact age-rank payment for the private hub arm family

Pass960 extracts a physical high-degree hub with a large list of private arms whenever a repair-tree group cannot remain small. This pass converts that actual geometry into an **activation-rank constraint over every price threshold**, not only a statement that the hub needs large volume. It applies even with no bound on the lengths of the other arms.

## 1. A connected graph of affordable pairs charges exact new rank

Use the original two-pole hull F_a at a true bank boundary and the actual outside owner Z from Pass953. Let v be an actual ordinary site in Z. Suppose there are J actual simple paths A_i from v to distinct contacts x_i in F_a, open inside Z and disjoint except for their common start v. They can be precisely the physical tree paths extracted in Pass960. Let l_i be their actual lengths. Write tau_ij for least disjoint joint access from x_i,x_j through F_a to opposite original poles.

For each i!=j the two arms supply one genuine proper excursion of length l_i+l_j. With the actual optimal low flanks this yields an old simple s,t path of exact price

    p_ij = l_i+l_j+tau_ij.

All these prices are >=m, the first outside-visiting old price, and l_i+l_j>=D0=m-a. No two different chosen pair-paths are assumed to have simultaneously disjoint flanks.

For any threshold b>=a form a simple **numerical pair graph** J_b on the J arms, joining i,j exactly when p_ij<=b. Let c_b count its components including isolated indices, and R_b=beta_b-beta_a for the true edge-age hull filtration of Pass957.

    R_b >= J - c_b.                                            (1)

Indeed project cycle_space(E_b)/cycle_space(E_a) to actual edge coordinates incident to sites outside F_a. For each affordable pair, take the difference of its actual constructed path and a fixed low s,t path. Its projected vector is exactly A_i+A_j in GF(2), the union of the two distinct physical arm edge sets (their common vertex is irrelevant). The edge sets of the J arms are mutually disjoint, and each is nonempty, so they are independent coordinate vectors in this projection. Along the edges of a spanning forest of the pair graph J_b the two-arm vectors have rank J-c_b, by deleting a leaf in any nonempty dependence. All lie in the image of the same true cycle-space quotient, proving (1). This is an actual local activation-rank payment, not a projection count on an unknown ambient cycle basis or a statement that all paths coexist.

## 2. The arm profile forces genuine rank growth

As tau_ij<=a, the arms of length at most (b-a)/2 form a clique in the affordable graph. Consequently

    #{i : 2*l_i<=b-a} <= R_b+1.

A stronger asymmetric threshold comes from the shortest chosen arm l_*=min_i l_i. For every other arm with l_i<=b-a-l_* the pair joining it to an index attaining l_* is affordable. This is an actual star in J_b, so

    #{i != i_* : l_i+l_*<=b-a} <= R_b.                         (2)

Both statements hold for every threshold, including the entire narrow first window of Pass957. For example with b=m+Delta (Delta<D0), at most R_b+1 of these physically independent arms can have length <=(D0+Delta)/2. If a concentrated repair tree has many arms near half the minimum bank-gap scale, it necessarily activates large new cycle rank rather than escaping as one shared hub. Conversely small activation rank forces all but a bounded list of these particular arms to have actual prices above the corresponding threshold. This quantifies the arm-scale distribution without a global degree bound or a claim that arms short relative to the unknown receiver maximum are affordable at the bank scale.

## 3. Stronger exact charges on a common lock string

If these contacts lie on the same ordinary lock string of common age r, with ordered physical coordinates x_i, the exact access theorem of Pass955 gives

    p_ij = r + l_i+l_j - |x_i-x_j|.

In addition the two private arms and the intervening actual string segment form a simple internal cycle of length l_i+l_j+|x_i-x_j|. Thus for x_i<x_j the two complementary phase tests are

    internal cycle = (l_i-x_i) + (l_j+x_j) not dyadic,
    old crossing price = r + (l_i+x_i) + (l_j-x_j)
       (its full bank interval avoids all dyadics).

These tests hold simultaneously as necessary constraints on every **pair of this real private arm family**. They do not require flanks of multiple pairs be installed together. Use the exact second expression to form J_b; (1) holds with that smaller true threshold. The pair-cutoff bounds of §2 then work with r instead of a. Small allowed overlap windows may be studied using these two opposite affine sums, rather than assigning unconstrained prices to the endpoints.

This leaves a genuine remaining possibility: the selected hub has many very long arms or its pair offers rise through many different activation scales. No absolute ceiling on those scales has yet been proved. Sections 1–3 are finite physical deductions and use no new guarded analytic estimate. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass961.js) and [receipt](check_pass961.txt) test the projected pair-forest ranks against the exact actual path ranks and the symmetric/asymmetric arm length cutoff in explicit physical private-hub graphs. The graphs are not asserted to be original minima.
