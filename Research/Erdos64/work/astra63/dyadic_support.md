# A power of two in the even-subgraph weights at the original density

This is an unconditional finite theorem. It has no growth hypothesis, no girth assumption, no order comparison and no upper degree bound. The support need not be a circuit. That distinction is the remaining obstruction here.

## Statement

Let G be a nonempty connected finite simple graph with minimum degree at least two and at most two bivalent vertices. Write \(r=|E|-|V|+1\) for its cycle rank and p for the largest power of two at most r. Then G has a nonempty **even** edge set of cardinality p or \(2p\). In fact one can retain a subgraph J of rank \(r'\ge p\) such that every even edge set of J has size below \(3p\), and the number of nonempty even edge sets of these two sizes in J is odd and at least
\[
                               2^{r'-p+1}-1.
\]
One may demand
\[
              r'\ \ge\ \min(r,\,3p-r-\max(0,b-1)),
\]
where b is the number of bivalents. In particular the conclusion includes any connected graph of minimum degree three. Nonempty even supports in a simple graph have at least three edges, so the attained power is always at least four.

Each resulting edge set partitions into edge-disjoint simple cycles by successively removing a cycle. At maximum degree three these cycles are vertex-disjoint, and the partition is unique. A graph without a dyadic simple cycle therefore needs at least two cycles in each such partition.

## Reaching the right window by a connected deletion

For a vertex of original degree d put \(h(v)=\lfloor d/2\rfloor\) and \(c(v)=d-2-h(v)\). Set \(C=\sum c(v)\). The only negative c's are \(-1\) at the bivalents. Every even support has size at most
\[
                  W=\sum h(v)=2r-2-C .
\]
Indeed at most \(2h(v)\) incident edges can be used at v. The cycle rank is at least two: a connected graph of rank one and minimum degree two is a cycle and would have at least three bivalents.

If \(W<3p\) keep G. Otherwise put \(k=W-3p+1\). We will lose at most \(k+1+C+\max(0,b-1)\) units of rank to reduce the weight bound by k.

Order the vertices with connected prefixes, starting at a bivalent if one exists. Deleting a nonempty prefix S costs at most
\[
                   1+\sum_{v\in S}(d(v)-2)
                   =1+h(S)+c(S)                                   \tag{1}
\]
units of cycle rank. Indeed it removes \(\sum_{v\in S} d(v)-|E(S)|\) edges, where \(|E(S)|\ge |S|-1\), and at least one component remains. Here and below use total cycle rank over all remaining components. We only delete proper prefixes.

Take the first prefix reaching h-weight k. If it attains exactly k, delete it. It is proper because \(k<W\). Otherwise call the final vertex v, take S to consist of the earlier vertices of this prefix and put \(\ell=k-h(S)\). Thus \(1\le\ell<h(v)\). Delete S. At v discard enough more edges, if necessary, to leave degree at most \(2(h(v)-\ell)+1\), keeping v. With S nonempty at least one v edge is already gone. Hence the additional cost in rank is at most
\[
          \max(0,\ d(v)-2h(v)+2\ell-2)\le \ell+c(v).
\]
This follows from \(\ell\le h(v)-1\). For empty S the same calculation with one more unit gives at most \(1+\ell+c(v)\), with no earlier payment in (1). This last partial deletion is needed for unbounded degrees. The first full prefix can overshoot by arbitrarily much.

The sum of c's over the prefix including v, or the exact prefix in the first case, is at most \(C+\max(0,b-1)\) by the starting rule. Thus the total rank cost is at most
\[
                 k+1+C+\max(0,b-1)
                    =2r-3p+\max(0,b-1)\le r-p ,
\]
using \(r\le 2p-1\). At least p rank remains and every even support in the resulting subgraph has weight below \(3p\). The same calculation proves the more precise bound on \(r'\).

## The parity and the count

On the binary cycle space of J, each edge bit is a linear form on \(r'\) coordinates. Let \(e_t\) be the t-th elementary symmetric polynomial on the edge bits. On a support of size w its value is \(\binom wt\bmod 2\). This is one precisely when each one-bit of t is present in w, by expanding \((1+z)^w\) in characteristic two as the product on the one-bits of w. Consequently
\[
                   P=\sum_{t=0}^{p-1}e_t
\]
indicates exactly the supports of weight divisible by p: the binomial sum counts subsets of the low \(\log_2 p\) one-bits. Its degree on the \(r'\) coordinates is at most \(p-1\). It is one at zero.

Every monomial misses a coordinate, so P is one on an even number of inputs. Moreover a nonzero binary multilinear function of degree at most d in n variables is one at least \(2^{n-d}\) times when \(d\le n\). For a direct proof use its actual highest-degree monomial, of degree h. For every fixing of the other variables the sum over those h bits is one. No higher term can cancel the chosen coefficient. Multilinear reduction never raises degree. Removing the zero input and using the weight bound proves the theorem.

There is a useful robust version. For any \(j\le r'-p\) further homogeneous binary constraints, including avoiding any j specified edges, at least \(2^{r'-j-p+1}-1\) nonzero witnesses remain, with odd total number. This follows by the same argument on the restricted space. For any consistent *inhomogeneous* right-hand side the count of all divisible supports, including zero if present, is even. That last assertion alone does not guarantee a solution.

## An exact derivative at the threshold

On a graph K of cycle rank p itself and with maximum even weight below \(3p\), let \(\tau_e\) count spanning forests with one tree per component and **not using** e. For any nonbridge e, the parity of the number of nonempty witnesses using e equals \(\tau_e\bmod2\).

Indeed on the \((p-1)\)-dimensional cycle space after deleting e, only \(e_{p-1}\) can contribute to the sum of P. For each set of \(p-1\) distinct edge forms, the coefficient of the product of the free variables in their product is the permanent of the corresponding square matrix, equal to its determinant in this field. The selected coordinates are independent exactly when deleting them leaves no cycle: this is injectivity of their joint map on the cycle space. By the edge count their complement is then a spanning forest. Thus the sum on the deleted graph is \(\tau_e\bmod2\). The sum over all supports in K was zero. Subtract, with the zero support in both counts. This proves the claim.

## Prescribing intersections and generating every even-length word

There is a stronger finite test than counting all the witnesses. Write \(L\) for the subspace of even edge sets in J whose **cardinalities are even**. The first parity is a condition at every vertex. The second parity is a single condition on the edge count. Use the alternating form
\[
                        B(x,y)=|x\cap y|\pmod2
\]
on \(L\). Write \(\rho\) for its rank.

Let \(D\le L\) have dimension \(p-2\), and take any \(a\in L\). Then
\[
     \#\{x\in a+D:p\mid |x|\}\equiv\det(B|_D)\pmod2.             \tag{2}
\]
Indeed on L the parity filter reduces to
\[
                        \sum_{j=0}^{p/2-1} e_{2j}.
\]
The odd elementary terms vanish on every even-weight input. On the indicated affine space only the highest, of degree \(p-2\), contributes to the sum. Constant translations do not enter that coefficient. For a row basis matrix A of D the contribution is the sum of the maximal minors of A, exactly \(\det(AA^\mathsf T)\) by Cauchy–Binet since squaring is the identity on binary scalars. This includes \(p=2\), where the empty minor is one.

Consequences when the maximum weight is below \(3p\) are as follows.

* For any \(s\ge0\) with \(\rho\ge p-2+2s\), **every** consistent system of s affine binary tests on L admits at least \(2^{\dim L-s-p+2}\) solutions of weight divisible by p, counting zero if present. In particular any physically attainable pattern of values on s named edges among even-cardinality even sets is still attainable at weight p or \(2p\) if it has a one. Here tests may also specify intersection parities with arbitrary edge sets.
* If \(\rho\ge p\), the nonempty witnesses of sizes p and \(2p\) **span L** by symmetric difference. Indeed every nonzero linear functional on L takes the value one on one of them.
* At the borderline \(\rho=p-2\), the divisible supports **including zero** meet every coset of every nondegenerate \((p-2)\)-space. Thus nonempty witnesses realize every nonzero value in the image of any linear map whose kernel contains such a space. The zero fiber can meet the divisible supports only at the empty word.

For the first assertion the common kernel loses at most \(2s\) in rank, by removing at most s rows and their corresponding columns in an adapted basis. It therefore contains a nondegenerate D of dimension \(p-2\). To see this, split off a pair with pairing one and pass to its orthogonal complement, repeatedly. Every coset of D in the prescribed affine fiber now contributes an odd number by (2). The third assertion is (2) directly. None of these arguments presupposes that the graph is bipartite.

For the zero fiber take three paths \(0,2,3,1\), \(0,4,5,1\), \(0,6,7,1\), together with the edges \(24,35\). Then \(r=p=4\), \(\dim L=3\) and \(\rho=2\). The three pairwise unions of the original paths and the empty word form a nondegenerate two-space D since two different unions intersect in three edges. Its nonempty words all weigh six. The other coset has weights \(4,6,8,8\). This example arose in independent review of the borderline claim.

This distinction matters to the original problem. Under dyadic-cycle avoidance each generator here must decompose into at least two physical cycles. Even in the spanning case, a sum of such generators is not required to have power size.

## The physical gap

A triangle and a five-cycle joined by one bridge have an even support of weight eight, no dyadic cycle, and six bivalents. This is a warning about the last inference, **not** an example in the degree class of the theorem. At the required density the outstanding step is to force a *minimal* nonempty support having a power weight. In the binary cycle space those supports are exactly the edge sets of simple cycles. There is no permission to walk between components or pass through a common vertex twice.

A sharper control stays inside the cubic degree class. Subdivide one edge in each of two disjoint copies of \(K_{3,3}\). Take a \(K_4\) minus an edge disjoint from them and join each of its two bivalents to one of the new subdivision sites by a bridge, one per side. The result is connected cubic of order 18, rank 10 and \(p=8\). It needs no trimming. Each simple cycle lies in a block of order at most seven. The enumerated alternating rank is eight. The 51 witnesses of size eight have two components each and the 68 of size sixteen have three each. They span all nine dimensions of L. Thus even the spanning test need not produce a **single** cycle at either tested size. There are squares elsewhere in this graph. It fails neither the conjecture nor any theorem requiring 2-connectivity.

## Verification

[DyadicSupport.lean](DyadicSupport.lean) gives a separate proof of the parity and existence step with finite differences, in Lean 4 with Std. Each row operation on a state flips or retains each bit independently of the state. The operator \(\Delta g(t)=g(t)+g(t+1)\) on binary-valued functions satisfies \(\Delta^{2^a}g(t)=g(t)+g(t+2^a)\). Thus the indicator of multiples of p is killed by p differences. Pulling such a function back along the weight preserves the bound. Adding one bit b changes the value by b times the pullback of \(\Delta g\), and multiplication by an affine bit costs at most one degree. The XOR over the cube of row choices vanishes. If the empty choice has weight zero and every nonempty choice has weight strictly between zero and \(3p\), this proves existence of a nonempty choice of weight p or \(2p\) given at least p rows. The file also checks the partial deletion inequality and the final rank budget from their numerical inputs. [Pinned Lean receipt](dyadic_support_lean.txt). The graph construction providing the rows and cap, the stronger counts, the spanning-forest identity and the intersection-rank conclusions are written proofs.

Run with assertions enabled in this directory.

~~~sh
lean DyadicSupport.lean
python -B check_dyadic_support.py
~~~

The [Python experiment](check_dyadic_support.py) checks all 8,671 eligible connected labelled graphs of orders three through six using vertex-incidence elimination. It tests the parity of spanning tree or forest counts by physical Laplacian cofactors, checks the affine formula on every indicated coordinate subspace for the chosen bases in these small instances, and tests the spanning claim whenever its hypothesis holds. There are 2,367 more deletion trials on rings with a high vertex and matching edges, including both variants of partial deletion. Only the smaller selected trials enumerate the whole retained cycle space. The last control is the 18-vertex cubic graph. See the [receipt](check_dyadic_support.txt). This computation is independent of the proofs above.
