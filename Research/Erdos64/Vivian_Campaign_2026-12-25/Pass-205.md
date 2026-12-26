# Pass 205 — typed projection fibres and the order-144 cubic bipartite obstruction

December 26, 2026 UTC. Erdős #64 remains open. This pass complements the principal [incidence-fibre bounds](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ce81bb0f2e36c7a2ba4bbb369962fe488c6f1ca/Research/Erdos64/work/astra63/projection_fibres.md) and [order-35 subcubic exclusion](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ce81bb0f2e36c7a2ba4bbb369962fe488c6f1ca/Research/Erdos64/work/astra63/cap_order.md). The principal reports M3≥36 (41,644,439 nodes, closed), N≥39. We use those numerical inputs as conditional premises and have not independently replayed the full order/circumference search. The new finite arithmetic and structural deductions below do not assert unrestricted resolution.

## 1. Exact token-group structure of a fibre

Use the notation of the principal: a bipartite subgraph of a dyadic-free subcubic graph with crossing degree counts u1,u2,c=u3 and v1,v2,v3 on the respective sides, v=v1+v2+v3. Retain all c full columns and all t=u2 degree-two columns, padding each of the latter by its distinct private virtual row. Remove the u1 degree-one columns. Let A denote the resulting binary incidence map into v+t row coordinates. Each retained column has three incidences. Every real row has degree at most three; projection through a real row of even selected degree two is a physical path of length two. The virtual rows have degree one so are never used as projected edges.

Let h=dim ker A, L=2^h, Q=2^(v-c+h) the number of quotient classes of row-coordinate vectors modulo im A. Tokens are the zero vector and all real or virtual unit vectors. For any quotient class of tokens containing l tokens, choose an output y in that coset. The full fibre over y consists of l groups of L solutions (x,e), one kernel coset of x for each token e. Within one group the distinct column selections differ by a nonzero kernel word; between distinct groups their difference hits either one or two odd rows, depending on whether one token is zero. Thus every pair of inputs gives a nonempty physical projection after dropping one incidence at each odd row. If two losses hit the same column, prune its leaf; the resulting nonempty simple min-degree-two graph still has at most two bivalents. Parallel projected edges would create a physical square. Every dyadic projected cycle lifts to a dyadic cycle in the original.

For the numerical premises N≥39 and M3≥36, the following lower bounds are valid for the input distance d in selected columns and for number R of real rows used:
* same token, distinct inputs: even d≥40 (projected cubic, hence also in the one-defect class), R≥60;
* zero token versus nonzero token: odd d≥39 (one bivalent after dropping the unique odd incidence), R≥58;
* distinct nonzero tokens: even d≥36, R≥53.

Parity follows because each retained column has weight three. The projected row count is exactly (3d−s)/2 before any pruning, with s the number of odd rows (including virtual). Use those counts, not the possibly smaller number of rows after pruning.

## 2. Typed capacity, fixed bits and actual incidence overlaps

In a token class write z=0 or 1 for the zero token, a,b,d for the numbers of degree-one, degree-two, degree-three real row tokens, and e for the number of virtual tokens. Put l=z+a+b+d+e, j=lL. Define S=l*C(L,2), P=C(l,2)*L², Z=z(l−1)L². The three pair classes above imply total column distance at least 40S+36P+3Z and total used rows at least 60S+53P+5Z.

The bit of any padded degree-two column is determined by the corresponding virtual-row coordinate of Ax. Across the entire fibre this bit changes exactly when the token changes to/from that virtual unit. Consequently the total padded-column distance is e(l−1)L², **not** a free binary-coordinate maximum. Thus
[
40S+36P+3Z-e(l-1)L^2 \le c F_2(j).
]
Here F_q(k)=C(k,2)−q*C(floor(k/q),2)−(k mod q)*floor(k/q) is the maximum number of unequal pairs in k letters over q symbols. (For the two alphabets F2=floor(k²/4), F4=floor(3k²/8).)

At a real row token present in the class, the pattern parity flips only in its token group of size L; all remaining j−L inputs have the other parity. A degree-two row contributes at most F2(L)+F2(j−L) used pairs, as the opposite-parity patterns differ in weight one. For a degree-three row with parity-group sizes A0,B0, the exact unconstrained maximum is
[
D_3(A_0,B_0)=\frac{A_0^2+B_0^2-\operatorname{minsq}(|A_0-B_0|,4)}2,
]
where minsq(r,q) is the sum of squares of q balanced nonnegative integers of sum r. Proof: choose four parity patterns in each group, pair opposites by bit-complement identity. Pair counts within group are the unequal-pattern pairs; a cross group pair is used exactly when the patterns are complements. With multiplicities a_i,b_i the sum equals (A0²+B0²−Σ(a_i−b_i)²)/2. The balanced difference bound is attainable by assigning the smaller group's multiplicities first. Hence the row upper bound in the class becomes v2 F2(j)+v3 F4(j) minus b times [F2(j)−F2(L)−F2(j−L)] and d times [F4(j)−D3(L,j−L)].

There is a further independent row-capacity refinement using fixed and active padded bits. Exactly K=u1+2(t−e) real incidences are fixed bits in this class (the omitted degree-one columns and the padded columns whose virtual tokens are absent); exactly T=2e real incidences are active padded bits. Allocate these counts to real rows by a small resource DP, without requiring the actual adjacency pattern. At a row with crossing degree r, real token flag R=0 or 1, k fixed incidences, s active padded incidences, let f=r−k−s unrestricted full-column bits, O=(l−R−s)L ordinary-group inputs, X=RL row-token inputs, V=sL active virtual-token inputs. The s active virtual groups are distinct token groups. At a row with f free bits, the parity of its free pattern differs from the ordinary group for exactly the row-token group and the s virtual groups. The latter additionally toggle their respective distinct padded bits. The following exact per-row maxima, with impossible parity cases omitted, follow by counting within groups and across groups:
* f=3,s=0: F4(O) if R=0, D3(X,O) otherwise;
* f=2,s=0: F2(O)+F2(X);
* f=2,s=1: F2(O)+F2(X+V)+OV (ordinary versus virtual always used, row versus virtual used for differing free patterns);
* f=1: OV+C(s,2)L²;
* f=0: C(s,2)L², possible only if O=0 or R+s=0, since there is no free bit to flip parity.

Maximize the sum over the six row types (r,R) with exactly K and T allocated, row budgets k+s≤r, s+R≤l. This is a relaxation over allocations, so its maximum is a valid upper bound. We did not impose correlations between kernel translates, which could only improve it. 132 literal small row cases (284,026 complete pattern assignments) agree with all per-row maxima.

Another improvement uses actual shared-column row pairs. For two nonzero token rows y,y' in the same quotient class which meet a selected triple column i, with third row w, a solution of Ax=e_y+e_y' becomes a one-odd-row solution after adding the unit column i. Hence d≥38 rather than 36 and used rows≥56. The selected incidence count of the real and virtual row tokens in a class is at least I=max(0,a+2b+3d+e−u1). For c+t triple columns, convex balancing gives at least max(0,I−(c+t),2I−3(c+t)) co-column token pairs. Square exclusion implies each pair counted in only one column. Thus each such pair contributes an additional 2L² to the column lower bound and 3L² to the used-row lower bound. The virtual-row case is legitimate because after dropping its odd incidence the corresponding original column is bivalent. This refinement can be used even though the approximate numerical limits happen not to increase further over the fixed-bit screen.

Individual-pair checks also subtract v1 from the number of possible used rows and subtract one for every odd degree-two real token row, since a degree-two row of odd selected degree is unused.

## 3. Complete numerical partition relaxation and results

For each crossing-degree profile and both orientations enumerate h, using the kernel subset bound from same-token pairs. If a kernel of size L fails its singleton-group capacity, a larger kernel cannot exist either because it contains a subgroup of order L. If 2v+1<3N there is no kernel and zero token is alone (principal argument). For each h, partition the v+t+1 tokens into at most Q quotient classes with exactly one zero token. For a class profile, require the preceding bounds for it and for every subprofile obtained by deleting entire token groups. This is necessary since any such subset is still contained in the same fibre, with corresponding fixed bits. All ignored correlations are relaxations.

Exact DP: given z,a,b,e (the scarce token types), compute the largest number d of degree-three row tokens admissible in one class by monotonicity under deleting tokens. Then recursively allocate all scarce tokens to up to Q interchangeable classes, maximizing the capacity for degree-three tokens. A class with no scarce tokens can accommodate its pure capacity; each step picks the first remaining scarce type and considers every feasible class containing such a token. Partitions using fewer than Q classes may use the remaining slots as empty or pure classes. This is exhaustive in the relaxed integer model. It is not a graph existence test. All earlier principal tests, including the equality obstruction and all choices of t, remain in place.

Using M3≥36 and N≥39, the exact earlier numerical table is independently reproduced before these changes. New lower bounds (unrestricted degree only within the specified subcubic class):
| exact b off maximum cut | two bivalents, prior → now | cubic, prior → now |
|---:|---:|---:|
| 0 | 144 →144 | 144 →144 |
| 1 | 140 →142 | impossible |
| 2 | 136 →136 | 140 →142 |
| 3 | 116 →118 | 138 →140 |
| 4 | 108 →108 | 116 →118 |
| 5 | not tested | 114 →116 |

These are exclusions of integer profiles through the preceding even order using the principal four-deletion lower starting bound 104; not constructions at the displayed order. Six bounds strengthen by two. The fixed-bit screen is necessary for the cubic b=5 improvement; group/row refinements already give the other five. The exact profile witnesses, counts and source are included.

## 4. Additional structural restriction at cubic bipartite order 144

Let G be a cubic bipartite dyadic-free graph on 144 vertices, each side size m=72. Let A be its square binary biadjacency map. We prove that if it exists, **dim ker A=3 and both the left and right kernels have full coordinate support**. This is stronger than the numerical row-profile statement, but does not exclude the remaining dimension-three case. It depends on N≥39 and M3≥36 and the principal subcubic near-bipartite bounds.

### Invertible case impossible

Assume A invertible and X=A^{-1} over F2, with binary entries considered as integers when taking weights. Let w_i be column weights of X and r_i row weights. All w_i,r_i are odd and ≥39, by the one-odd-row projection in both orientations. Set W=sum w_i=sum r_i=39m+δ, δ nonnegative even. The binary vectors 0 and the m columns have all distances between nonzero vectors at least 36. Their total unordered distance D=sum_i r_i(73−r_i)≤72*1326−7δ=95472−7δ: each excess integer r_i−39 is even, so its cost is 5(r_i−39)+(r_i−39)^2≥7(r_i−39).

For each original column j, let i,k,l be its three neighboring row tokens. Their inverse columns xor to e_j, so the pairwise distance of two of those three equals the weight of the third inverse column plus 1 or minus 1 depending on the entry in coordinate j. Put s_j=Σ_{i adjacent j}X_{ji}, equal to 1 or 3 by XA=I, and a=#j with s_j=1. There are exactly 3m distinct unordered same-column pairs (square exclusion). Summing those pair distances gives 3W+3m−2Σs_j=3W−3m+4a. The remaining C(m,2)−3m pairs have distance≥36, and pairs with zero total W. Hence D≥4W+36(C(m,2)−3m)−3m+4a=95256+4δ+4a. Therefore 11δ+4a≤216 and δ≤18.

Call j good if its three neighboring inverse columns have weight exactly 39 and s_j=3. There are at least 72−3δ/2−a good j. By the inequality, this is at least 18+5δ/4. At such a j let T_j be the other coordinates where all three neighboring inverse columns are zero. From parity XA=I they select zero or two at each other coordinate; their total weight is 117 and select three at j, so |T_j|=71−(117−3)/2=14.

Turn the inverse columns into sign vectors v_i=1−2X_i, and v_0=1. The sum v_0+v_i+v_k+v_l is 4 on T_j, −2 on coordinate j, and zero elsewhere. Any remaining token vector v_q has inner product ≤−6 with v_0 and ≤0 with the other three by the physical distance bounds (m=72). Its dot with the displayed sum is ≤−6. If its binary support met T_j at at most seven coordinates, the dot would be ≥−2, contradiction. Thus each of the 69 remaining tokens selects at least eight coordinates of T_j. Summing weights across T_j gives Σ_{i∈T_j}r_i≥552, so Σ_{i∈T_j}(r_i−39)≥6.

For every coordinate i with r_i>39 one has r_i≥41. Its number of memberships in T_j over all columns j is exactly 71−(3r_i−s_i)/2≤11, by summing the selected counts of the row i over the original column triples. Sum the last excess inequality over the good j:
6(18+5δ/4)≤11δ. This requires δ≥216/7>30, contradicting δ≤18. Thus A cannot be invertible.

### Singular kernels must be full support; dimension one and two impossible

Let h>0, K=ker A. A nonzero kernel word projects to a cubic graph so has even weight≥40. If a is the number of coordinates active on K, every active coordinate is one in exactly half the L words, giving a≥80(1−1/L). Since a≤72, h≤3. Write x=72−a and y=72−a' for the inactive coordinate counts of the right and left kernels. Then x,y≤32.

The zero-label rows are exactly the y row coordinates annihilating the left kernel, so their unit vectors lie in im A. Choose one lift per such token, plus the zero word. Puncture to the x inactive coordinates of K. The punctured vectors are fixed under choosing another lift by adding any kernel vector. For any pair of distinct nonzero zero-label tokens, the average distance of their lifts as the kernel word varies is a/2 plus their punctured distance; each full distance is at least 36. Thus punctured distance≥x/2. From zero to each nonzero unit lift, full distance≥39, so punctured weight≥x/2+3. In sign coordinates of length x the y nonzero token vectors have pairwise inner products≤0 and inner products≤−6 with the zero-token sign vector. By Cauchy–Schwarz applied to their sum, 36y²≤x²y, hence y≤x²/36 (also valid when y=0; if x=0 and y>0 the strict weight bound is immediately impossible). Transpose to get x≤y²/36. Since both are ≤32<36, any positive x,y contradict these inequalities; if one is zero the other is forced zero. Thus x=y=0, i.e. full support on both sides.

For h=1, full support makes the sole nonzero kernel word all-ones, impossible since A sends all-ones to all-ones. For h=2, the two-dimensional column labels of the right kernel are all nonzero. Each original row sees three such labels summing to zero, hence exactly the three distinct nonzero labels. A nonzero linear functional selects two of the colors, giving a physical cubic projection whose edges always connect one of each selected color. This is a nonempty **bipartite cubic** dyadic-free graph of order ≤72, contradicted by the already established principal bipartite lower bound (indeed even the weaker near-bipartite bound 104 suffices). Therefore h=3 is the sole remaining case at order 144. In this case the seven nonzero label multiplicities at either side are between 8 and 12: the seven nonzero codeword weights sum to 4*72=288, each even ≥40, so their total excess over 40 is eight. Walsh inversion gives each nonzero label multiplicity 10 plus one quarter of a signed sum of those excesses. Every row sees a Fano line of nonzero labels. This gives a concentrated target for the next study; it does not by itself rule it out.

## 5. Status

The principal's larger subcubic M3≥36 and arbitrary-degree near-bipartite order≥116 for one deleted edge are important conditional inputs. The new arithmetic improves six maximum-cut entries and reduces the extremal cubic bipartite order-144 case to full-support three-dimensional kernels with Fano incidence. The general auxiliary M≥28 (conditional terminal input) and independent M≥24 remain. No new order-28 search run or Lean replay this pass; prior frontier retained. The unrestricted conjecture remains OPEN.
