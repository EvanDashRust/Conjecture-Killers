# Pass 771 — Sublinear parallel-contact multiplicity and all-band large-cell expansion

1 January 2027 UTC. **Open.** This pass removes the near-bottom-band restriction of [Pass 770](Pass-770.md) for all sufficiently large common allowed bands. The proof is new and fully analytic: a set of integer coordinates avoiding the shifted dyadic cycle bands has a sub-square-root cardinality bound. Applying this one-dimensional theorem to increasing or decreasing subsequences of retained parallel ports gives a genuinely sublinear parallel multiplicity, regardless of their original permutation. Consequently the dense triangle-cell region of Pass 769 expands at a fixed rate for **every allowed common band with dyadic base \(P\ge2^{88}\)**, with arbitrary port distances, arbitrary parallel reconnections and no bound on exterior degree. The numerical threshold is extremely conservative but finite and independent of the unknown graph order.

## 1. A one-dimensional theorem for shifted forbidden bands

Call an integer set T admissible if for any two distinct coordinates t,t', the number \(|t-t'|+2\) avoids every real interval \([2D/3,D]\) for D a power of two. This is the exact short-short two-cell cycle length when such a difference is a sum of port separations.

**Theorem.** For any nonempty finite admissible integer set T of diameter R,
\[
              \boxed{|T|\le8(R+2)^{17/40}.}                 \tag{1}
\]
The exponent is strictly less than one half. The additive two in this theorem is retained throughout, not discarded in a scaling limit.

### 1a. Small ranges

The only allowed positive coordinate gaps below 15 are 3,7,8 (check the first few forbidden bands). No sum of two of these that is less than 15 is allowed: the possibilities are 6,10,11,14. Thus any two consecutive gaps of the sorted set have sum at least 15. Pairing disjoint consecutive gaps yields \(|T|\le2R/15+2\).

For \(W=R+2\le1024\), divide this by \(W^{17/40}\). If \(W\ge64\), the result is at most
\[
 (2/15)\,1024^{23/40}+2/64^{17/40}< (2/15)54+1/2<8.
\]
For smaller W≥2 the bound is even easier, since \(64^{23/40}<16\) and the second term is at most two. This proves (1) in the base range, including a singleton.

### 1b. Three actual coordinate clusters

Translate the extremes to 0,R. Suppose \(W=R+2>1024\). Since W itself is allowed, some dyadic \(P\ge1024\) satisfies
\[
                         P<R+2<4P/3 .
\]
Partition the points as follows:
* left cluster L: \(R-x+2>P\);
* right cluster Z: \(x+2>P\);
* middle cluster M: neither inequality holds.

The left and right clusters are disjoint since \(R<4P/3-2\), and both are nonempty (the extremes). The middle cluster may be empty. Set \(r_L,r_M,r_Z\) to their actual diameters, where defined.

For any left x and right y, the gap \(y-x+2\) exceeds \(2P/3\) (use \(x<R-P+2,\ y>P-2,\ R<4P/3-2\)). Being allowed and at most R+2, it must exceed P. Comparing the minimum such gap across the extremes of the two clusters gives
\[
                        r_L+r_Z<P/3.                       \tag{2}
\]
For a middle point y, both \(y+2\) and \(R-y+2\) must be below \(2P/3\); they cannot have either value at or below \(P/3\), since their sum is \(R+4>P+2\). Avoiding the smaller forbidden band \([P/3,P/2]\) now implies that both exceed \(P/2\).

For any left x and middle y, we have \(y>R-2P/3+2\), \(x<R-P+2\). Therefore \(P/3<y-x+2<2P/3\), so the allowed value must belong to the actual interval \((P/2,2P/3)\). Similarly for a middle-right pair. Each such interval has width P/6. Taking the maximum and minimum cross gaps yields
\[
                     r_L+r_M<P/6,\qquad r_Z+r_M<P/6.        \tag{3}
\]
The two actual gaps *between* successive clusters exceed \(P/2-2\). Hence, if all three clusters exist,
\[
                        R+2>P-2+r_L+r_M+r_Z.               \tag{4}
\]

### 1c. A strict concave contraction at exponent 17/40

Put \(\alpha=17/40\) and child weights \(W_i=r_i+2\). The goal is to sum their induction costs without paying the parent cost more than once. All weights are positive.

If M is empty, (2) and concavity yield
\[
 \sum W_i^\alpha \le 2^{1-\alpha}(P/3+4)^\alpha <P^\alpha<W^\alpha .
\]
The strict inequality is uniform at \(P\ge1024\): raising the worst ratio at P=1024 to power 40 gives \(2^{23}(1036/3072)^{17}<1\).

If all three clusters are present, write \(T_0=\sum W_i\), and \(B_0=P/6+4\). By (3), both \(W_L+W_M\) and \(W_Z+W_M\) are at most \(B_0\). Cauchy-Schwarz yields
\[
              \sqrt{W_L}+\sqrt{W_M}+\sqrt{W_Z}
              \le2\sqrt{B_0-W_M}+\sqrt{W_M}\le\sqrt{5B_0}.
\]
Two concavity bounds therefore apply:
\[
                  \sum W_i^\alpha
 \le \min\{3^{1-\alpha}T_0^\alpha,\ 3^{1-2\alpha}(5B_0)^\alpha\}.
\]
By (4), \(W>P+T_0-8\). The first ratio obtained by dividing by \((P+T_0-8)^\alpha\) increases with \(T_0\); the second decreases. Their intersection is \(T_*=5B_0/3\), so the largest possible ratio is at most
\[
 3^{1-\alpha}\left(\frac{T_*}{P+T_*-8}\right)^\alpha
   =3^{23/40}\left(\frac{5P+120}{23P-24}\right)^{17/40}<1 .
\]
The last ratio decreases with P; its fortieth power at P=1024 is
\(3^{23}(5240/23528)^{17}<1\), a literal integer inequality.

Thus in either case the sum of child induction costs \(8W_i^\alpha\) is at most \(8W^\alpha\). Both extreme clusters are nonempty, separated, and strictly smaller in diameter than the parent. Induction on the integer diameter using §1a proves (1). □

This fractal-looking count is an exact finite analytic inequality; it does not assert that admissible sets attain the exponent or that the extremal cluster patterns repeat.

## 2. Monotone subsequences turn the line theorem into a parallel bill

Now use the actual triangle-inflation cell model of [Pass 769](Pass-769.md). H is a true order minimum, U an induced physical triangle region with induced maximum degree at most three, Q its simple subcubic triangle contact graph. Q avoids all the integer cycle-length bands \([2D/3,D]\). Its induced cyclic cells tile U with
\[
                       P<L_i<4P/3,\quad P\ge2^{88}\text{ dyadic}.
\]
No upper bound on P, the individual L or the number of parallel contacts. At each cell choose the same uniformly translated compatible interval of \(D_L+1=\lceil3L/7\rceil\) ports independently as before. Every contact survives with probability at least 9/49. In the retained interval, shorter port distances equal actual absolute coordinate differences because the interval has length less than half the cycle.

Consider m retained parallel contacts between two particular cells L and M. They are distinct port pairs \((x_j,y_j)\); all x-coordinates are distinct and all y-coordinates are distinct, by subcubic Q. Order by x. For an increasing subsequence in y put \(z_j=x_j+y_j\); for a decreasing subsequence use \(z_j=x_j-y_j\). In either case for two ordered members
\[
               z_j-z_i=|x_j-x_i|+|y_j-y_i| .
\]
The short-short path around the two actual cells, joined by those two parallel contacts, is a simple physical Q cycle of length \(2+z_j-z_i\). It follows that the z-coordinate set is admissible in the sense of §1. Its diameter is at most \(D_L+D_M<8P/7\); hence diameter plus two is at most \(2P\). By (1) every increasing or decreasing subsequence has at most \(8(2P)^{17/40}\) members.

The elementary increasing/decreasing subsequence inequality says that the product of the longest increasing and longest decreasing subsequence lengths of a sequence of distinct numbers is at least the number of its terms. For completeness, assign each term the lengths of maximal increasing and decreasing subsequences ending there. Two terms in their given order cannot have the same pair: one of the two lengths must increase, according as the second term is greater or smaller. Thus all m pairs are distinct, proving the inequality.

Consequently
\[
                    m\le64(2P)^{17/20}\le128P^{17/20}.       \tag{5}
\]
This is the promised genuinely sublinear parallel multiplicity. It uses all lower dyadic forbidden scales via the actual short-short cycle paths; no upper bound on the original contact multiplicity or a monotone ordering of all contacts is assumed. Since \(P\ge2^{88}\), \(P^{3/20}\ge2^{13.2}>8192\), so
\[
                               m\le P/64 .                   \tag{6}
\]
The numerical scale is deliberately conservative, but finite and uniform across all higher allowed bands.

## 3. Fixed radial expansion for the entire large same-band palette

Let there be k induced cells, actual number of intercell contacts e (all multiplicities), and exterior label set S of size b. In each sampled compatible multigraph select one retained representative per label pair. Pass 769's general same-band spectral theorem shows the representative simple graph has no cycles of length four or more, so its edge count is at most \(3(k-1)/2\). By (6) the retained multigraph has at most \((P/64)3(k-1)/2\) contacts. Taking expectations, since *every* original contact had probability at least 9/49, gives
\[
                 \sum_i p_i=2e\le\frac{49P}{192}(k-1).
\]
There are \(L_i\) canonical free ports per cell. Choosing an actual exterior incidence at every unused port other than the possible one defect gives \(h_i\ge L_i-p_i-d_i\), \(\sum d_i\le1\). As in Pass 769, in the cyclic port set the distance-two graph has independence number at most \(L_i/2\). Selecting mutually disjoint three-triangle arcs around distance-two pairs of chosen free ports yields at least \((h_i-L_i/2)_+/5\) real private power-8 paths (each selected arc intersects at most five possible arcs including itself). The paths have distinct actual exterior endpoints or would already form a dyadic. They project at a common price with private physical interiors to S, and the smaller-order comparison gives at most \(2b\) projection edges.

Thus
\[
 \begin{aligned}
 10b&\ge \sum_i(h_i-L_i/2)_+\\
 &\ge \tfrac12\sum_i L_i-\frac{49P}{192}(k-1)-1\\
 &\ge \frac{47}{192}\sum_i L_i,
 \end{aligned}
\]
where \(\sum L_i>Pk\) and the positive discarded term \(49P/192-1\) covers the possible defect. Since \(u=3\sum L_i\), we conclude
\[
 \boxed{|N_H[U]|\ge\left(1+\frac{47}{5760}\right)|U|
                         \ \ge (1+1/125)|U|.}
\]
This holds **through the entire common allowed band**, with no restriction to near-bottom cell lengths, no restriction on actual port distances or parallel multiplicities, and no bound on exterior degree. As before, it extends to nearly tiled regions by charging the untiled sites as part of the tiled subset's actual boundary.

The price of the theorem is its conservative threshold on the cell scale (\(P\ge2^{88}\)). It covers all larger bands uniformly, not just a finite palette. Lower bands between the previously proved ranges and this threshold, mixed arbitrary scales and the transfer to arbitrary dense balls remain separate tasks. The power laws in (1) and (5) are explicit structural costs for an attempted unbounded parallel-contact compression, not a graph-order enumeration.

## 4. Controls and scope

[Control source](check_pass_771.js), [receipt](check_pass_771.txt): exact rational inequalities for the two induction contractions, 5,000 deterministic admissible line-set controls (including 1,678 actual three-cluster decompositions), and final boundary arithmetic checks. The proof of the sub-square-root line bound, increasing/decreasing sequence inequality and projection estimates is in prose, independent of the finite control range. No radius-six theorem, universal expansion or global solution is asserted. Native Dot only.
