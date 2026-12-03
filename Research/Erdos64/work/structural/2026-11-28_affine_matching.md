# Cubic bipartite Hamiltonian graphs with an affine third matching

Let n≥3, let k be a unit modulo n, and suppose the functions x↦x, x↦x+1, x↦kx+c take three distinct values at every x∈ℤ/nℤ. The bipartite graph joining the left vertex x to these three right vertices contains a simple cycle of length 4, 8 or 16. The conclusion is sharp: at n=40,k=21,c=5, the graph has 80 vertices and has a 16-cycle but no 4- or 8-cycle. This family is Hamiltonian since the first two matchings form a spanning cycle. The parameter n is the size of one color class.

Put d=gcd(k−1,n), r=n/d. As x varies, (k−1)x+c takes every one of the r residues t≡c mod d. Simplicity means c is congruent to neither 0 nor 1 modulo d, so d≥3. Call t the effective offset at starting point x. Put u=k⁻¹ mod n. For an auxiliary two-layer grid label a point by (p,q,j,ε), j∈{0,1}, with ε its color. A layer-zero point has actual vertex coordinate x+p+qu, while a layer-one point has coordinate x+t+kp+q. Layerwise generator edges change p on layer zero and q on layer one, by ±1 according to color. An affine edge takes a left-vertex point on layer zero to the same integer pair on layer one. The identity matching preserves p,q,j and flips the color. These are all graph edges regardless of identifications among the auxiliary points.

The length-16 rectangular word has labels

    0 1 0 1 2 0 1 2 1 0 1 0 2 1 0 2,

where 0,1,2 denote the identity, translation and affine matchings. It returns to its start. The only obstructions among its same-color, same-layer points are vanishing integer combinations pa+qb for (p,q), up to sign, drawn from (1,0),(0,1),(2,0),(1,1),(1,−1),(2,1),(2,−1), at a=1,b=u; multiplication by unit k handles layer one. This is `ConjugateWords.rectangle_checks`. As n≥3 and u is a unit, same-layer failure forces u∈{1,−1,2,−2}. The case u=1 is an abelian three-shift graph, proved to have C4, C8, or C16 by the hexagonal-lattice argument. Both u=−1 and u=2 are impossible since u≡1 modulo d≥3. If u=−2, then d=3, and the 8-word 0,1,0,1,2,1,0,2 closes with distinct points on each layer. Its possible cross-layer collisions have effective offset in {−1,0,1}+2k. At most one of these residues is c modulo three. Since u≠1, r≥2, so an offset avoiding that collision exists.

For other u, only cross-layer collisions of the 16-word are possible. A lower point (p,q) and an upper point (a,b) of the same color collide only if t=(p−b)+qu−ak. Computing these coefficients along the displayed walk gives the twelve possibilities

    t=P+Qu+Rk,    P∈{−2,−1,0}, Q∈{0,1}, R∈{0,2}.

As k,u≡1 mod d, this sum is congruent to P+Q+R modulo d. The six integer values −2,…,3 have respective multiplicities 1,2,3,3,2,1. The classes 0,1 are excluded. Therefore at most four forbidden values occur for a fixed admissible c mod d, and at most two when d≥5. The rectangle projects to a simple 16-cycle if r≥5, or if r≥3 and d≥5.

When r=2 and d≥7, every admissible t-class has at most one obstruction unless c≡−1 or 2 mod d. In these two residues the quotient modulo d is the ordinary abelian graph with shifts {0,1,c}. It contains a square because its three shifts form an arithmetic progression, with distinct members. Reduction modulo d is a two-sheeted graph cover: each edge type gives a bijection between the two-vertex fibers and the three edge types remain distinct. A square lifts to a simple square or an 8-cycle. If r=1, k=1 and the abelian result already applies.

The remaining possibilities are r=2 with 3≤d≤6 and r∈{3,4} with 3≤d≤4. Then n=rd≤16. Conjugating all coordinates by translation changes c by a multiple of d and supplies every such residue, so reduce c to 2,…,d−1. There are 14 parameter triples with k invertible and gcd(k−1,n)=d. Every resulting graph has a square, checked by finding two distinct left vertices having at least two common right neighbors. `2026-11-28_AffineMatch.lean` proves this computation on pinned Lean 4.33.1 with no axioms, along with the obstruction table and counts. The symbolic cyclic action and graph covering steps are given here. The independent verifier `2026-11-28_affine.py` includes direct simple-cycle searches.
