# Pass 855 — Operation Leviathan: disjoint long detour prefixes on the actual shortest receiver path

**New physical strengthening of Pass 854.** A positive density of exposed geodesic contacts is replaced by a family of distinct starts with genuinely private first K open vertices. We retain the complementary ordinary-bank signed calculation to exclude the serial-block escape, even though the reference path is now a geodesic rather than a cycle. The later completions need not be private; this is exactly the remaining owner/congestion obstruction. No unconditional chain ceiling yet.

We use the unconditional effective cheap-body deletion theorem and the selection idea of [Mabel radial_return §§3–5](https://github.com/EvanDashRust/Conjecture-Killers/blob/820fdf11688ec27d9d0fb56cb27a16dc176f68cf/Research/Erdos64/work/mabel_ii/expansion/radial_return.md), the finite-input weak path bound of Pass 806, and the actual bank margin of Pass 852. The quantitative variant is explicitly conditional on the guarded power and signed estimates in Pass 854.

## 1. Greedy physical construction

Use the true series receiver arc G of Pass 854 with actual shortest terminal path Q0 of length d, and the private complementary real bank interval [l,u], width W=u-l, signed surplus E=u-2l≥0. All open stars of G are full in H except at most original q. Fix integer K≥2.

Start with \(B=V(Q_0)\). Start candidates are all internal physical Q0 sites, initially unused. Whenever possible choose an unused start x and a proper simple passage of length >K in one component of \(G-B\) from x to another actual current B contact. Record its first K ordinary sites as a path from x, add those K sites to B, and mark x used. All these first portions are mutually vertex-disjoint, including their distinct starts, because each new open path avoids the entire previous B. They lie in the original G and involve actual distinct vertices.

The offered path might end on a previously installed prefix, not on Q0. In that case follow that earlier prefix backwards to its original Q0 start: the newly chosen open path avoids the old B, so this gives a simple proper completion back to a different original Q0 site, with no other Q0 vertices in its open interior. The first K ordinary sites remain unchanged. Such later completions may share old prefixes, so only initial portions are certified disjoint. Let k be the final number of records.

At termination let X consist of all components of \(G-B\) touching any unused internal Q0 site. Each has at least two actual B contacts by ambient 2-connectivity and the receiver's endpoint-only exterior. Isolating one unused contact gives a bipartition whose crossing proper maximum is ≤K by termination. By the effective deletion bound of Mabel radial_return these are cheap components at the **current** exterior site set B. Take Y induced on \(B\cup X\). Every site of X and every unused internal Q0 start retains its entire H star in Y, since any incident residual component touching that start has been included. Components of X are also actual components of H−B because the receiver's exterior uses only the two original labels already in B. Consequently
$$
 |Y|\le L_K(d+1+Kk),\qquad L_K=4^{K-1}.
$$
Mark all added sites, used starts, original q if in Y, and s,t. Their number z is at most \((K+1)k+3\); every unmarked site has its full H star in Y.

We cannot assert the block tree of Y is a single chain: the added prefixes may introduce hanging branches. We next charge these branches rather than ignoring them.

## 2. The real s–t block chain, with actual damage charges

The connected Y has a genuine block/site tree. Consider its chain from s to t; the original Q0 traverses it in order, using shortest passages in those blocks (otherwise it could be shortened in G). All chain ports lie on Q0. A nonbridge chain block is called clean if it has no marked internal site (away from its two chain ports), and no off-chain branch at an internal site.

Any off-chain branch containing vertices away from its joint has a marked site away from the joint; otherwise every vertex in that branch has its full original H star, so removing the joint disconnects H. Thus each dirty nonbridge block can be charged either an internal marked site or a marked site in an off-chain branch attached to an internal vertex. These charges are distinct across dirty blocks. Their number t is ≤z. A clean block's internal vertices keep full H stars within that block; its two ports have degree at least two in the block. By strict minimum order they are both bivalent there, and its real ordinary signed margin applies.

A clean block contains no added prefix vertex internally, and its ports are on Q0. Each cheap residual component whose open interior meets it lies wholly in the block: crossing a chain articulation is impossible for an open component avoiding B, and crossing an internal off-chain articulation would make the block dirty. All its actual B contacts belong to that same block's physical Q0 segment. Therefore as in Pass 854 the effective bound applies with the segment as the exterior set, giving
$$
                   |J|\le L_K(d_J+1)
$$
for a clean nonbridge block's shortest Q0 price d_J. Pass 854's weak-path argument with \(\gamma_0=1/(2L_K)\) gives a fixed cap \(d_J\le C_K\), actual max ≤\(K'_K=\lceil L_K(C_K+1)\rceil\), and under guarded power input \(C_K=O(L_K^\beta),K'_K=O(L_K^{1/\delta})\). The same constant is obtained on a clean block here because every internal site is full.

Let g be the count of clean nonbridge blocks, \(D_g=\sum_{\rm clean}d_J\), \(D_b=\sum_{\rm dirty}d_J\), and j the real bridge edges along the chain. A real bridge run uses at most one more edge than the number of adjacent bridge-pairs. Each such pair meets at an internal chain site that is either marked, has missing stars, or has an off-chain branch with a distinct marked site. These charges at different chain sites use disjoint branches. Allowing two charges per mark is more than enough. Hence \(j\le g+t+1+2z\le g+3z+1\). Let c=D_b+j be the fixed price of all dirty and bridge parts.

## 3. Finite-input consequence

If Kk>d+1 then k≥(d+1)/K already. Otherwise \(|Y|\le2L_K(d+1)\). Use the weak block-path theorem on Y with a family of t disjoint Q0 fragments in dirty blocks, omitting the last site of each physical block segment, so the family has exactly D_b sites. Each fragment is contained in its own actual nonbridge block. The low count in Y is at most z and t≤z; the order/N term ≤1. Thus for every fixed \(\gamma_1>0\)
$$
                  D_b\le2\gamma_1 L_K(d+1)+C_{\gamma_1}(2+2z).
$$
First fix C_K from the clean-block test; only then choose \(\gamma_1=1/[20L_K(C_K+1)]\), independent of order. With \(\alpha=1/[10(C_K+1)]\) and suitable finite \(C_1(K)\), the fixed price obeys
$$
                c\le g+\alpha(d+1)+C_1(K)(z+1).
$$
For W≥K'_K the real bank interval absorbs all independent clean block menus along the actual Q0 chain (dirty parts fixed). Signed avoidance using \(p_J\ge2d_J+3\) yields
$$
 E+2g<\alpha(d+1)+C_1(K)(z+1).
$$
Also \(d=D_g+c\le(C_K+1)g+\alpha(d+1)+C_1(K)(z+1)\). Substitute the first inequality into the second, dropping E≥0. The coefficient \(\alpha((C_K+1)/2+1)\) is less than 1/4, so rearranging yields a finite constant \(c_K>0\) with
$$
                 \boxed{(K+1)k+4\ \ge c_K d.}
$$
This proves a positive-density-in-d prefix supply for each fixed K and growing bank width, with no maximum degree or distinct owner assumption. It does not use the disputed uniform power estimates. Its lower fraction remains a poor function of the cutoff, as expected.

## 4. Conditional evaluated exponent

Use the separately guarded disjoint block-path estimate at exponent \(0<\delta\le1/4\), giving
$$
 D_b\le C[2L_K(d+1)]^{1-\delta}(1+2z)^\delta.
$$
Also use the separately guarded ordinary proportional-plus-bridge margin \(p_J-2d_J\ge2+\xi d_J\) from Pass 854 §2. The actual interval comparison improves to
$$
 E+g+\xi D_g<D_b+3z+1,\qquad
 d\le D_g+D_b+g+3z+1 .
$$
Thus \(d\le C_\xi(D_b+z+1)\). If z+1>d the desired weaker estimate below follows trivially. Otherwise substitute the power bound and use \(z+1\le (d+1)^{1-\delta}(z+1)^\delta\) to give
$$
 \boxed{(K+1)k+4\ \gtrsim_{\delta,\xi}\
                  d\,4^{-(K-1)(1-\delta)/\delta}.} 
$$
When Kk>d+1 the same statement is immediate. Both the uniform power exponent and positive relative margin are explicit additional hypotheses; we do not absorb the unknown N into them. If bank width permits the price cutoff \(K'_K=O(4^{(K-1)/\delta})\), this gives polynomially many disjoint actual initial portions at logarithmically growing K with sufficient strict slack. It is a stronger physical result than just counting high-price owners on the geodesic, and works even when one single actual component supplies them all.

## 5. What the prefixes buy and what they do not

Each completed original-path ear has price p and touches Q0 at the distinct endpoints i,j. Geodesicity gives \(p\ge |i-j|\). Its increment \(p-|i-j|\) can still be zero or large; length>K alone does not imply increment>K. If the complete ears of a selected subfamily have disjoint closed Q0 intervals and mutually disjoint open interiors, exactly the absorption law of Pass 854 applies. But shared completions may reuse the same physical hub, and the initial portions alone do not authorize choosing all those complete detours together. It would be erroneous to sum their endpoint prices and claim a dyadic cycle.

A next concrete step is to examine the first shared sites of the long proper completions using Menger and the actual geodesic metric: a hub at actual distance at most t from a set of geodesic starts can see at most 2t+1 distinct positions of this one Q0. Thus any common hub serving widely separated starts must be genuinely far in the receiver or must require long detour travel. This is a geometric obstruction unavailable on an arbitrary longest path, and it remains true even when the whole receiver is remote from the original radial ball. We have not bounded the cost of such distant routing or proved that the completed detours are jointly absorbable.

BC-WEAK **open**, BC-STRONG **open**. Strongest conditional class ceiling remains Pass 850 (bounded total ratios on each of two large arcs, in particular bounded individual ratios). Removed assumption: expensive contacts need not give distinct owners or disjoint complete returns to supply genuine private detour prefixes. Remaining family: arbitrarily remote unbounded-ratio receivers with later-path congestion, huge detour increments or noncompatible geodesic spans. Full-star comparisons, original defect charges and numerical order guards are retained.

[Controls](check_pass855.js) and [receipt](check_pass855.txt) verify the fragment/count and finite/guarded algebra. They do not prove the guarded path inputs.
