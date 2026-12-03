# One-cap comparison on a homogeneous three-edge seam

Assume both caps are in the independent, no-cross-neighbor residual case of `SeamPairDescent.md`. At port a, its two distinct neighbor sites are uₐ,wₐ with labels v and v+rₐ. Decoder Kₐ uses the other two boundary columns and a regular mask xₐ, leaving a unit at wₐ. It omits the sole selected regular incidence at wₐ. Its three marked vertices are distinct, of degree two, with one private length-two tail to physical port a and no tails at the other two ports. The opposite-side decoder is denoted Tₐ. All other degrees are three. A disconnected component without a deficit would already give a smaller cubic counterexample, and any decomposition of three deficits over multiple noncubic components gives a one-defect component small enough to double. Thus the three-pole catalog applies in the surviving case.

Fix the physical interface pair P={i,j}, with complementary index b. Let Xₐ be the set of lengths of all simple paths between the marked vertices for P in Kₐ. The third marked vertex may be internal to such a path. In units of two physical edges the union of available left paths for P contains

    U = X_b ∪ (X_i+1) ∪ (X_j+1).

* If Xᵢ⊆U, join Kᵢ and Tⱼ by three ordinary edges. Any internally contained dyadic doubles. An inter-cap simple cycle uses exactly two joins and a simple path in each graph. If its crossing pair differs from P, exactly one of the two long ports occurs, giving the required physical factor two. For P itself the right cap contributes y+1 half-length and the two physical seams contribute one further half-unit. To double the abstract cycle x+y+2 it suffices to realize left half-length x, precisely the inclusion assumed. The same applies with i,j exchanged.
* If X_b+1⊆U, join K_b,T_b by ordinary joins i,j and a two-edge join b through a fresh middle. For a pair containing b the reference length is x+y+3; the two long tails and the two physical seams give exactly three half-units. For P itself the reference length is x+y+2 and the right half-length is y. The left must supply x+1, as assumed. The fresh middle is the only defect. Wedge two copies there or join their middle sites by one bridge to obtain a smaller minimum-degree-three graph. Each pole has at most h−1 sites for its original cap class size h, so even the bridged construction has at most 2(h_L+h_R−1) sites.

Private tails cannot meet an internally visited third terminal except at the tail's own endpoint, and that tail is needed only when its endpoint is a chosen end. Each physical path is drawn in one cap independently, so replacing the left decoder does not require a simultaneous physical embedding of both left decoder choices. The argument covers cycles contained wholly in a reference pole, multicomponent candidates before the least-order tests, and cuts internal to either pole.

The first criterion includes ordinary containment Xᵢ⊆X_b, and the second includes X_b⊆Xᵢ∪Xⱼ. If X_b is a full integer interval, its reverse criterion holds exactly when its maximum lies in Xᵢ∪Xⱼ. Every other x uses x+1 in X_b. For a full interval Xᵢ the forward criterion only has to test its minimum.

## Consequences for size without a new census

Use the archived exact three-pole census through order 25 and two-pole census through order 28. The only small three-pole menu families are the triangle [1,2]; the two seven-site poles [2,6] or [3,6]; and the fifteen-site pole [3,14] or [5,14]. Any two poles from the same order have nested menus on every common pair under any port labelings. A seven-site and a fifteen-site pole also suffice together: take b to index the seven-site pole. The maximum 6 of its interval belongs to both possible fifteen-site menus. Hence a surviving side without a triangle has at least two poles of order at least 27.

Let M be the regular-column matrix of this cap, with h−3 columns. The regular masks satisfy

    M(xᵢ+xⱼ) = e_{uᵢ}+e_{uⱼ}.

Indeed Mxᵢ=cⱼ+c_b+e_{wᵢ} and cᵢ=e_{uᵢ}+e_{wᵢ}. Equal u sites imply equal masks by full column rank. Distinct u sites give a two-unit syndrome, hence a uniformly doubled two-deficient descendant on |xᵢ△xⱼ| sites. A concentrated double loss peels a leaf to a smaller singly deficient graph, and a component with at most one loss is already excluded by leastness and the strict size bound. The nontrivial connected case is an ordinary even-order two-pole, so the Hamming distance is at least 30. Also |Kₐ|=2+|xₐ|.

If K_b is a triangle, its short marked vertices i,j are adjacent in it. Their physical intermediary must be uᵢ=uⱼ since wᵢ,wⱼ have different labels. The other two masks and therefore pole orders agree. Two equal small orders have already been excluded. Thus every surviving side has at least two poles of order at least 27, including when it has a triangle.

If all three u sites differ then the three mask distances sum to at least 90. Each regular coordinate contributes at most two, giving h≥48. All three u sites cannot be equal by the short-hub argument of `ThreeSeamAudit.md`. If exactly uᵢ=uⱼ then Kᵢ,Kⱼ have equal order at least 27. K_b contains the physical midpoint edge ij: both i,j are selected, the common u is not the exceptional w_b, and hence its selected degree is two. The only catalogued order-≤25 three-pole with adjacent ports is the triangle. If K_b is not a triangle then all three masks have at least 25 sites and

    2(h−3) ≥ |xᵢ|+|x_b|+|xᵢ△x_b| ≥ 80,

so h≥43. If K_b is triangular then h≥33 by the one distance of at least 30, and the two equal decoders have order at least 31 because their masks are at distance at least 30 from the singleton x_b.

A triangular decoder supplies a physical four-edge path for every interface pair: use two abstract edges between short terminals or one edge and one long tail otherwise. The opposite cap can therefore have no shared u sites; a two-edge path there would close a C8 across the real seams. The opposite class size is at least 48. Thus a surviving pair of independent caps has at least 81 sites per class (162 crossing vertices), and at least 86 per class if neither side has a triangle.
