# Two consecutive powers pay for both circular midpoints

1 January 2027 UTC. We use a dyadic-group bound and [arithmetic removal](https://arxiv.org/abs/1106.4243) in the setting of [the binary midpoint argument](../astra63/binary_midpoints.md). The input can have unrelated sets of nonunit caps and unary positions. In particular we do not assume that the whole unary list has a common parity, or that translating the input set of prices almost preserves it.

## 1. A finite doubling fact

Let G be a finite abelian group of order a power of two, of size n, and \(A\subseteq G\). Write
\[
              \mathcal M(A)=\{z\in G:\ \exists a,b\in A,\quad
                                              2z=a+b\}.
\]
All solutions and repetitions count. Then
\[
                         |\mathcal M(A)|\ge \min(n,2|A|).         \tag{1}
\]

If \(|A|>n/2\) every reflection of A meets A. Otherwise partition by the cosets of \(2G\). This subgroup is proper unless G has order one, the trivial case. If A occupies more than half of a single coset then its pair sums fill \(2G\), so again every z works. Otherwise apply induction within each coset, translating to \(2G\) for the test and translating back for the witnesses. This doubles the count in each coset and the cosets are disjoint. The empty set causes no issue. The bound is sharp already in cyclic groups at every size, by taking consecutive sites. For \(k\le n/2\) their sums occupy the consecutive range \(0,\ldots,2k-2\), with k even representatives, each having two halves when \(n\ge2\).

Iterating also gives at least \(\min(n,2^r|A|)\) sites with \(2^r z\) a sum of \(2^r\) members, allowing repetition. The proof only needs the recursively paired choices, so this is also the bound for recursively taking all midpoints. It is sharp for consecutive sites on a dyadic circle.

**Missing pairs.** If
\[
          \#\{(a,b,z)\in A^2\times(G-W): a+b=2z\}=o(n^2),
\]
then
\[
                          |W|\ge\min(n,2|A|)-o(n).               \tag{2}
\]
Apply [Král', Serra and Vena, removal for linear systems over abelian groups](https://arxiv.org/abs/1106.4243) to this single equation, whose coefficient gcd is one. Delete \(o(n)\) positions in the three sets to remove all violations. Intersect the two surviving copies of A and enlarge W by the deleted third positions before applying (1). On a dyadic circle one may instead apply [the three-set removal lemma](https://arxiv.org/abs/0804.4847) to \(A,A,-2(G-W)\), since each deleted image costs at most two preimages. No effective removal rate is needed below.

## 2. A line-to-circle transfer

Use integer positions \(0,\ldots,h-1\). Let U be a set of possible blocked positions, and A a set of distinct integer price coordinates in \([0,h+J]\). Give each \(a\in A\) a source \(i(a)\in[0,h-1]\) with \(0\le a-i(a)\le J\). Suppose \(D\to\infty\) is a power of two with \(J=o(D),\ D=o(h)\). Require:

* Every interval of \(D/2\) consecutive positions has at most \((1-\epsilon)D/2\) members of U for a fixed \(\epsilon>0\).
* Apart from \(o(hD)\) triples \((a,b,j)\), whenever \(0\le j<\min(i(a),i(b))\) and
\[
                     a+b-2j\in\{D,2D\},
\]
we have \(j\in U\). In counting exceptions allow all ordered pairs.

Then
\[
                                  2|A|\le |U|+o(h).              \tag{3}
\]

For each multiple l of \(D/2\) with \(l\ge D/2,\ l+D\le h\), use the **source** window \([l,l+D)\) and the **target** window \([l-D/2,l)\). In the first take price coordinates of A, trimming \(J+2\) sites from either end for the test of strict precedence. Identify its sites modulo D. In the second take the members of U and both lifts of their residues modulo \(D/2\) to \(\mathbb Z/D\mathbb Z\), giving W.

For each pair in the trimmed first window with an integer midpoint \(z=(a+b)/2\), precisely one of
\[
                             z-D,\qquad z-D/2
\]
belongs to the target window. The chosen j is earlier than both sources by the trim, since \(|a-b|<D-2J-2\). The **two** solutions of \(2z'=a+b\bmod D\) are exactly the two lifts of that j modulo \(D/2\). Odd sums have neither. Thus a single permitted line test accounts for both cyclic solutions. The price coordinates in this calculation are their integer representatives, not a sum of cycle lengths.

The total of all violations on the circles is \(o(hD)\), since one ordered pair occurs in at most two source windows. All but \(o(h/D)\) windows have \(o(D^2)\) violations, by taking a threshold tending to zero sufficiently slowly. In these good windows use (2), uniformly by contradiction on a subsequence of offending windows. The saturated case is excluded by the first hypothesis. Hence
\[
                |U\cap[l-D/2,l)|\ \ge\
                            |A\cap[l,l+D)|-o(D).
\]
The trim was \(o(D)\). The target windows are disjoint. The source windows count every interior price coordinate twice, losing only \(O(D+J)\) sites near the ends. Summing proves (3).

## 3. A bound for arbitrary opposing even choices

Consider the plain hierarchy extracted in [the grid argument](power_grid.md#2-the-tree-search-at-a-decreasing-relative-scale), or any such hierarchy of height h, terminal prices bounded by p with \(\log(2p)=o(h)\). A binary site has two continuing choices, a unary site has one continuing choice and a cap offering a unit or a power of two at most \(J_0=o(h)\). Every continuing step translates by two. Any two choices from opposite branches of a binary site make a true simple cycle. Assume also the [two-rail closure](../astra63/plain_terminal_shadow.md#3-extracting-a-full-tree) at different unary sites on one ray.

Choose a ray by the [forced-choice estimate](../astra63/costly_row_reflection.md#1-whole-menus-in-a-common-frame). There is a ray on which each global price x has at most \(O(\log(2p))\) earlier binary sites at which the taken child still carries x, with the opposite child unable to carry it. In fact every ray except a proportion \(O(1/p)\) under fair choices works by the geometric tail and a union bound. Use this ray and put U equal to its unary sites.

Take any \(J_1=o(h)\). Collect **all distinct** integers
\[
               a=i+c/2
\]
where at level i on this ray the node has an actual even price c in \([2,J_1]\). Include prices on either branch and allow repeated occurrences to choose any one source. Then
\[
                                  2\#\{a\}\le |U|+o(h).          \tag{4}
\]
Indeed choose a dyadic \(D=o(h)\) dominating \(J_0+J_1+\log(2p)\) by a diverging factor. On every subinterval of \(D/2\) sites the [aligned inequality](../astra63/mixed_aligned.md#counting-lemma) applied to the actual unary caps leaves a fixed positive fraction of binary sites. For the other test in §2 take two global prices \(2a,2b\) carried through the chosen child at an earlier binary j. If \(a+b-2j\) equals D or \(2D\), using \(2a\) in the other child would give a genuine cycle of length \(2D\) or \(4D\). Thus j is charged for \(2a\). For fixed \(a,j\) at most two b are possible. The total number of exceptions is \(O(h\log(2p))=o(hD)\). This proves (4). The two prices read on the same branch were never required together on it.

For \(J_1\ge J_0\) keep one such power at each nonunit unary site and also any binary sites whose **opposing** branch supplies an even power at most \(J_1\). These images are distinct. For \(i<j\), equality \(i+c_i/2=j+c_j/2\) gives \(c_i+c_j+2(j-i)=2c_i\), forbidden on those two opposing pieces via the true intervening leads. With u unit unary sites, e nonunit unary sites and b these additional binary sites, we conclude
\[
                            e+2b\le u+o(h).                       \tag{5}
\]
A cap with a unit is counted as a unit here. In particular positive density of nonunit caps on this ray requires at least as many unit caps asymptotically. No statement that a general tree avoids all unit caps follows. In the absence of nonunit caps (4) still controls the smaller even prices arising from deeper levels, but a ray with many units is a separate obstruction.

[The Lean proof](MidpointMass.lean) with [two toolchain checks](check_midpoint_lean.txt) verifies cyclic doubling and the exact two-shift inequality on integer windows. [Finite controls](check_midpoint_growth.py) and [receipt](check_midpoint_growth.txt) include iterated doubling, products, boundary offsets and a counterexample at a modulus with odd part. The removal theorem and missing-pair estimates are separate written arguments. For a quantitative version without arithmetic removal use [sparse midpoints](sparse_midpoints.md).
