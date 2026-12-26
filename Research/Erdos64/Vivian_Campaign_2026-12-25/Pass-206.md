# Pass 206 — cubic bipartite order 144 excluded; near-equality kernel geometry

December 26, 2026 UTC. This pass closes the last kernel case left by [Pass 205](Pass-205.md), using the principal numerical premises N≥39 and M3≥36 from [circumference](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ce81bb0f2e36c7a2ba4bbb369962fe488c6f1ca/Research/Erdos64/work/astra63/circumference_search.md) and [cap_order](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ce81bb0f2e36c7a2ba4bbb369962fe488c6f1ca/Research/Erdos64/work/astra63/cap_order.md). The unrestricted Erdős–Gyárfás conjecture is still open. Neither principal large search was independently replayed in full this pass.

## 1. Full-support equality: orthogonal label blocks

Let A be the m-by-m binary biadjacency matrix of a dyadic-free cubic bipartite graph. Write K=ker A of dimension h. Label original columns by the h-bit vector of their coordinate functionals on K (using any fixed basis), and original rows by their corresponding h-bit labels on ker A^T. Suppose both kernels have full coordinate support, so all these labels are nonzero. Write n_g for the number of columns with label g, m_f for the number of rows with label f.

Every pair of different rows y,y' with the same label has e_y+e_y' in im A. Choose any solution z. Every z+k, k∈K, projects to a nonempty physical graph of degree three except at most two bivalents, after dropping one selected incidence at each odd row and pruning a possible leaf. Square exclusion makes the projection simple, all cycles lift by factor two, so its selected column count is at least M3≥36 (even). Full coordinate support implies the mean of |z+k| over the kernel is exactly m/2, since each coordinate toggles in exactly half the kernel words.

At m=72=2*36, **every one of these solutions has weight exactly 36**. For a fixed row-label class f, choose a reference y0 and a solution z_y of A z_y=e_y+e_y0 for every y in that class, with z_y0=0. For y≠y', z_y+z_y' is a two-token solution as above. On the column-label block g define its sign correlation
[
 I_g(y,y')=\sum_{j:g_j=g}(-1)^{z_y(j)+z_{y'}(j)} .
]
For every k encoded by a kernel parameter φ, the total sign sum of z_y+z_y'+k is
[
 \sum_g I_g(y,y')(-1)^{\phi\cdot g}=m-2|z_y+z_{y'}+k|=0.
]
Walsh-character independence over the real numbers now gives I_g=0 for each g. Thus in every nonempty column-label block the m_f restricted sign vectors are **mutually orthogonal**. In particular m_f≤n_g for every pair of occurring row and column labels. The transpose gives n_g≤m_f. It follows that the same number of labels occur on both sides and **every occurring label has the same multiplicity**, which must divide m. Moreover each restricted sign matrix is square orthogonal with ±1 entries, that is, a Hadamard matrix; for multiplicity >2 its order is divisible by four. This argument is an exact equality theorem, not a statistical estimate.

## 2. The cubic bipartite order bound increases from 144 to 146

Pass 205 proved that a dyadic-free cubic bipartite graph on 144 sites would require h=3 with full support on both sides. For clarity, the kernel label support is nonempty in all seven nonzero labels: the seven nonzero kernel words have total weight 4*72=288, each even ≥40, so their total excess over 40 is eight. Walsh inversion expresses every nonzero label multiplicity as 10 minus one quarter of a signed sum of those excesses. Thus each lies between 8 and 12, and the same holds for the left kernel.

The orthogonality theorem of Section 1 implies all seven multiplicities must be equal on both sides. This would make 72 divisible by seven, a contradiction. Equivalently a row label has at least eleven sites and a column label at most ten, impossible for mutually orthogonal sign vectors in at most ten coordinates. Therefore the order-144 case is **excluded**, improving the cubic bipartite dyadic-free lower bound to **146** (order must be even). This uses the prior integer profile bound for smaller orders and is conditional on the two principal numerical premises as stated.

There is an independent physical view of this equality obstruction. In a full-support h=3 case two rows of the same label cannot meet a common column (each column sees three distinct nonzero left labels summing to zero). If two such rows y,y' have a length-four path y-u-r-v-y', the right labels of u,v are distinct at r, hence linearly independent in F2. Among the lifts of the two-token solution there is one selecting both u and v. Row r is even so it routes them together, while odd rows y,y' allow dropping the incidences at u,v respectively. The resulting projected graph has two **adjacent** bivalents and order 36. Deleting both bivalents (and pruning if necessary) gives a smaller min-degree-two graph with at most two bivalents, nonempty since the original has 36 sites. This contradicts M3≥36. Consequently no such length-four path exists. The six distinct distance-two rows around any row therefore have six distinct labels different from its own: roots from different incident columns would otherwise make a forbidden length-four path, and those from the same column already have distinct labels. Every row sees all six other labels. Counting edges in the induced distance-two relation between any two labels proves their multiplicities equal, again impossible at m=72. This second proof uses actual projected defect adjacency, not just sign-vector orthogonality.

## 3. Near-equality: punctured support and sign-correlation bounds

Consider m=72+ε with ε≥0, ε small. Each nonzero kernel word projects to a cubic graph of even order≥40. If a is the active coordinate count, summing its weight over all 2^h words gives a≥80(1−2^(−h)). For m≤74 this implies h≤3. Moreover each such word uses only rows of selected degree two, so its weight ≤2m/3. This last restriction is included in subsequent finite label screens.

Let x=m−a and y=m−a' be the zero-label counts of right and left kernels. The y row units with zero label lie in im A. Pick one lift for each of them, plus zero, and puncture the selected-column words to the x inactive coordinates. The punctured vectors are independent of the choice of lift in its kernel coset. Between different nonzero zero-label tokens, average full distance equals a/2 plus the punctured distance, and every full distance is ≥36; between zero and a unit lift all full distances are ≥39. Thus the punctured sign vectors have pairwise inner products ≤ε and inner products with the all-one sign vector ≤−(6−ε). For y>0 and x>0, Cauchy–Schwarz on their sum gives
[
 (6-\epsilon)^2 y \le x[x+\epsilon(y-1)] .
]
The transpose supplies the same inequality with x,y exchanged. If x=0 and ε<6 then y=0 immediately by the strict weight inequality, and conversely.

If both kernels instead have full support, then for any pair of different rows with the same label and any k∈K, the sign sum S_k=m−2|z+k|≤ε. Its mean over k is zero. The Walsh coefficient for a nonzero label g equals I_g as before. The two halves defined by g each have 2^(h−1) terms, so the upper bound ε and total zero imply **|I_g|≤ε**. For ε=1 a block of even length n gives orthogonal sign vectors; for odd n the inner products are ±1. For the latter, the rank-trace inequality on a Gram matrix of s such vectors gives s≤n+1 (n>1), since tr G=sn, tr G²≤s n²+s(s−1), and rank≤n. For odd n≡1 (mod4) one can improve this to s≤n: multiply each sign vector by the sign of the parity of its binary weight. Since dot products are ±1 and encode Hamming distance modulo two, all new off-diagonal entries are +1, giving a positive-definite Gram matrix (n−1)I+J. For odd n≡3 these entries are −1, giving s≤n+1 again.

At ε=1,h=3 full support, all seven multiplicities lie between 7 and 13 because the seven nonzero weights sum to 292 (excess 12). One row class has size at least eleven and one column block has length at most ten. The preceding bounds permit at most ten sign vectors on such a block (even n≤10 gives at most n, odd n≤9 gives at most n+1). Thus this full-support case is also impossible.

## 4. Order 146: restrictions on singular kernels, including a projective plane

At m=73, h≥4 impossible. For h=3 the inactive counts x,y≤3, and Section 3 gives (25−x)y≤x(x−1) and its transpose. If x,y positive, assume x≤y and infer 25−x≤x−1, requiring x≥13, impossible. They therefore both vanish, and the full-support near-orthogonality argument excludes h=3 at order 146.

For h=2, x,y≤13 by the active-support lower bound. The same argument says either x=y=0 or x=y=13 (the only possible nonzero equality). Full support is impossible as in Pass 205: the three nonzero right labels occur as rainbow triples, so selecting two colors gives a dyadic-free cubic bipartite projection of order≤73, contradicted by the established lower bound. Therefore the only h=2 case is x=y=13.

The punctured zero-token inequality at x=y=13 is exact equality. Its thirteen nonzero sign vectors have dot −5 with the zero-token vector, pairwise inner product +1, and sum −5 times the all-one vector: equality holds in both the upper norm bound and Cauchy–Schwarz. Thus the binary 13-by-13 matrix P of inactive-coordinate unit lifts for zero-label rows has every column and row of weight 9, and every distinct pair of columns intersects in six sites. The transpose is exactly the analogous lift matrix in the other orientation: if Az_y=e_y and A^T w_x=e_x, then z_y(x)=w_x(y) by taking the scalar product. Hence distinct rows also intersect in six sites. The complement of P is consequently a symmetric 2-(13,4,1) design, a projective plane of order three (each pair of points lies on a unique four-point line, each pair of lines meets once). This is a forced finite incidence structure, not a construction of a host graph.

The three nonzero kernel weights in each orientation equal 40, since support 60 gives total weight 120. Each nonzero label occurs twenty times. Every zero-row syndrome lift has weight exactly 39 in all its kernel variants: its punctured weight9 plus average active weight30 is already the smallest permitted full odd weight. Similarly between distinct zero-row tokens, punctured distance6 plus average30 forces exactly36. In each active label block of length20, the 14 sign vectors associated to these zero tokens including zero are mutually orthogonal by the same Walsh calculation.

No original column can have three zero-labeled row neighbors. To see this, sum their three unit lifts (syndrome equal to the original column incidence). In inactive coordinates their sum must be either zero or that column's unit coordinate, since the difference from the original unit column lies in the kernel. But the xor of any three columns of P has weight 7 or 3: the corresponding three complementary lines have pairwise intersection one and triple intersection zero or one, hence their xor has weight 6 or 10, and xor of three complements is its complement in 13 sites. Contradiction. The transpose prohibits any row with three zero-labeled column neighbors. Therefore the zero-zero incidence subgraph is a matching: a triple with sum zero cannot contain exactly two zeros, and three have just been excluded. Exactly 39 rows have a single zero-column label neighbor and the other 34 see a rainbow of the three nonzero labels; the analogous statement holds on columns. These are new necessary restrictions at order 146. The invertible, h=1, and h=2 projective-plane cases remain unresolved.

## 5. Order 148: finite full-support rank-three label screen

For m=74,h=3 the inactive counts x,y≤4. Section 3 gives (16−2x)y≤x(x−2) and transpose, forcing x=y=0. All seven labels occur: the kernel weight sum 296 gives total excess16, so all multiplicities lie between 6 and 14. Each same-label row class gives, on each right-label block of length n, a family of sign vectors with absolute inner products ≤2. For odd n use the bounds n or n+1 from Section 3, since the inner products are ±1. For even n the allowed binary distances are n/2−1,n/2,n/2+1.

We sharpen the elementary trace bound for these even blocks using a three-variable distance-distribution LP. For a code C let A_d count ordered pairs at distance d divided by |C|; A_0=1 and all other supported values belong to the three allowed distances. For every j, Σ_d A_d K_j(d)≥0, where K_j(d)=Σ_i (−1)^i binom(d,i)binom(n−d,j−i). Indeed after multiplying by |C| it is the sum of squared Fourier sums over all j-coordinate characters. Maximize 1+Σ_{d>0} A_d under nonnegativity and these inequalities. For n>4, the j=2 inequality bounds the objective because K_2(d)=((n−2d)²−n)/2<0. Enumerating exact integer-determinant intersections of three constraint planes gives:

| even n | LP maximum | integer cap |
|---:|---:|---:|
|6|16|16|
|8|32/3|10|
|10|16|16|
|12|72/5|14|
|14|96/5|19|

These are relaxation bounds, not code constructions. In particular any length-eight block rules out a left label class of size eleven or more.

There is another parity consistency screen. For a pair of same-label lifts, every kernel sign sum is 2 mod4 and ≤2, with mean0. Write S_k=2−4e_k, e_k nonnegative integer, Σ e_k=4. View the e_k as four (possibly repeated) points of F2³. Then I_g=−(1/2)Σ e_k (−1)^(g·k). Its parity is g applied to the xor w of the four points. If all block lengths are even, then w=0; the support of nonzero I_g is a single point, a Fano line, or all seven points (four distinct coplanar points, two pairs, or quadruple respectively). If four blocks are odd, the three even blocks form the plane w-perp minus zero. Their nonzero I_g indicators have support either empty, one point, or all three points, by projecting the multiset of four points modulo span(w). This exhausts possibilities: the count of odd blocks is either zero or four because kernel vector weights are even.

For each even block define r_g=n_g/2 mod2. The indicator of I_g≠0 equals r_g plus the difference (xor) of the two binary weight parities of their restricted vectors. Therefore the parity types of all members in one row-label class must form a clique on the appropriate binary parity cube; allowed differences are r plus the above support masks. If r is itself forbidden, parity types must be distinct. Translation permits fixing the first type zero, reducing the exact clique search to at most fifteen neighbors. All forbidden r values arising in the enumeration give max clique four, insufficient for a class of size at least eleven. This does not constrain multiplicities of a type when r itself is permitted.

For each side enumerate seven nonzero weights as 40 plus even excess summing to 16; Walsh invert to label counts. There are 3,003 positive integral labeled solutions, of which 2,415 pass the upper bound 48 on kernel word weights from the number of used rows. Applying in **both orientations** the block LP/odd bounds and parity-clique screen leaves 119 labeled possible multiplicity vectors and 6,125 ordered pairs (two sides). Their six sorted multiplicity patterns are:
(6,10,10,10,10,14,14), (10,10,10,10,10,10,14),
(6,10,10,11,11,13,13), (6,10,10,12,12,12,12),
(6,11,11,11,11,12,12), (10,10,10,11,11,11,11).
These are relaxed necessary label profiles, no claim of constructions or exclusion at m=74. The rank-three full-support case at order 148 remains open.

## 6. Auxiliary order-28 search checkpoint

The b=27 row advances to 109,376 calls, 60,929 leaves, 18 pending (new deeper subtrees replace old pending nodes). Other b=23..26 rows retain prior checkpoints. No candidate, no closure, no further auxiliary-M order bound. Conditional M≥28 and independent M≥24 unchanged. All computations use native hosted JS. The unrestricted problem remains open.

## Principal frontier at close

The principal branch advanced to [0f60fe4](https://github.com/EvanDashRust/Conjecture-Killers/commit/0f60fe4316c7f3556f1b031357e77a0f0603c762) during this pass: [fixed_difference_windows.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/0f60fe4316c7f3556f1b031357e77a0f0603c762/Research/Erdos64/work/astra63/fixed_difference_windows.md) reports that any fixed positive short difference suffices at variable prices below the square-root scale when the short tips are distant or the span saving is quantitatively nonneutral (under the full embedded-packing hypotheses). Three integer lemmas have reported standalone Lean replays; the graph proof is not formally verified. This complements the prior arbitrary-price gcd gate, leaving nearly neutral and no-fixed-difference families as separate obstacles. No independent complete replay of this new graph proof in Pass 206.
