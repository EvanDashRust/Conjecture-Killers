# Pass 241 — Higher forest moments, Gram parity and a low-rank degree drop

**Status: OPEN unrestricted.** This pass extends the principal's new [dyadic-support theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/03c818e91abaca21429e9baef41d6ed2f2ea074f/Research/Erdos64/work/astra63/dyadic_support.md). That theorem is an unconditional existence result at the required degree density for a nonempty **even edge support** of power cardinality, not necessarily a simple cycle. We give exact higher-order marked parity identities for its witnesses, a low-rank improvement to the alternative degree bound, and a characterization of the XOR of all witnesses at the rank threshold. These apply without growth assumptions, but they do not force the support to be a circuit.

## 1. General higher-coordinate parity

Let C be a binary linear code on m coordinates, dimension r, with full-row-rank generator matrix A and columns a_e in F_2^r. Write x_e=z^T a_e using free binary coordinates z. Put

    P_p(x) = sum_(j=0..p-1) e_j(x),    p a power of two.

The principal proved this equals the indicator of p dividing |x|; the binary binomial expansion gives it directly. As a function on z its degree is at most d=p-1. We will also use the **restriction to an even-weight code** (such as the even-cardinality subspace of a graph cycle space): for p>=2 the odd indexed elementary terms vanish, so d=p-2 is a degree bound, and the top indexed term is e_d in either version. Assume d<=r.

For a set S of k distinct code coordinates define the marked parity

    M(S) = sum_(x in C) P_p(x) product_(e in S) x_e.

All sums in this paper's identities are in F_2. If k<r-d, this is zero since the evaluated polynomial in r binary free variables has degree less than r. At the exact threshold k=r-d,

    M(S) = number of bases of the generator-column matroid
           containing S, reduced modulo two.                     (1)

Indeed only the top indexed elementary term e_d can contribute: choose d more distinct coordinates T. A repetition with S lowers the Boolean degree, and vanishes under summation. For r distinct columns, the parity of the product of their linear forms summed over z is one exactly when the columns are independent. This follows either by the determinant coefficient or directly by counting the solutions of the r linear equations prescribing all their values to be one: deficient rank gives zero or an even count. Thus (1) counts precisely the basis extensions.

In the binary cycle code of a graph, the complements of such bases are spanning forests with one tree in each original connected component. To see this, the selected coordinates give an injective map on the cycle space exactly when no cycle remains after deleting them; the edge budget then makes the complement a spanning forest. Consequently at the threshold,

    M(S) = parity of spanning forests not using ANY edge of S.   (2)

This includes all subsets, even dependent ones for which both sides vanish. With r=p the threshold is one, giving the principal's one-edge derivative. At larger r it gives the entire first potentially nonzero order of marked parity, simultaneously for arbitrary edge subsets. If a graph's maximum even weight is below 3p, these marked counts are exactly the power-support witness counts (plus the empty support in the unmarked case). The formula does not assert that a witness satisfying several marked edges is connected.

## 2. Affine tests and the dual Gram determinant

Let

    U=[u_1 ... u_k],   u_i in F_2^r,
    alpha in F_2^k,

and consider the parity of the number of low-residue witnesses with U^T z=alpha. Its indicator factor is product_i (1+u_i^T z+alpha_i). For k<r-d the same degree argument gives parity zero. At k=r-d all constants and lower terms vanish in the sum. Therefore the parity is independent of alpha, and equals

    sum_(T size d) det([U | A_T]).                                (3)

Repeated and dependent test columns need no special treatment. This is the same direct linear-system count as in (1); the test columns need not themselves be edge columns.

Let G=A A^T be the Gram matrix on the free cycle coordinates. Cauchy-Binet, using determinant-square equal to determinant over F_2, identifies (3) with the coefficient of y_1...y_k in

    det(G + U diag(y_1,...,y_k) U^T).                             (4)

Each selected test column is used exactly once in this coefficient. Thus when G is nonsingular this threshold parity has the closed expression

    det(U^T G^(-1) U).                                           (5)

The matrix determinant lemma or block determinant identity proves (5), since det(G)=1. With singular G, (4) remains exact. Alternatively if the test columns are independent, take a basis adapted to their equations, so a congruence transforms U to the first k coordinate vectors; the coefficient is then the determinant of the restriction of G to their common kernel. If the test columns are dependent, the threshold parity is zero.

In particular when the dual-Gram restriction in (5) is nonsingular, every right-hand side gives an odd number of residue-zero witnesses, and every nonzero prescribed right-hand side is attained by a nonempty witness. This is exact affine information; it does not conflate even-support weight with circuit length. Applying (3) or (4) to the even-cardinality subspace with d=p-2 gives the principal's alternating-space formula directly, and also the marked forest interpretation (2) on the full graph cycle code.

## 3. A rank-deficient degree drop and improved avoidance

The top homogeneous part of e_j on the free binary coordinates has coefficient on any square-free monomial indexed by R of size j equal to

    sum_(T size j) det(A_{R,T}) = det(G_{R,R}).                   (6)

Indeed in a product of j linear forms, the top-degree terms after Boolean multilinear reduction are exactly the choices of j distinct free coordinates; their coefficient is the permanent of the j-by-j matrix, equal to its determinant in characteristic two. Choices with repeated free coordinates reduce to lower degree. Cauchy-Binet gives the equality. As a result, if rank(G)<d then **the degree of P_p is at most d-1**, not just d. Translations do not change the top-degree terms, and the same argument holds in any restricted affine fiber, with the restricted Gram matrix.

In particular in the even-cardinality subspace L (write l=dim L and rho for the rank of its alternating intersection form) and p>=4, if rho<p-2 then P_p has degree at most p-3 there. Since P_p(0)=1, its support has cardinality at least

    2^(l-p+3)                                                    (7)

when l>=p-3, by the nonzero multilinear degree support bound used in the principal's proof. More generally take any homogeneous constraints with solution subspace D inside L of dimension n_D>=p-2 and rank(B|D)<p-2. There are at least 2^(n_D-p+3) residue-zero words **including zero**. If the even-support weight cap is below 3p, at least 2^(n_D-p+3)-1 of these are nonempty power supports. In particular when n_D=p-2, there is a nonzero witness even at this borderline dimension. The principal's nondegenerate borderline affine formula instead has odd parity and may allow the empty word alone in the zero fiber. Thus degeneracy is helpful for homogeneous avoidance, rather than simply a failure of the nondegenerate test.

For example if the whole alternating rank rho<p-2, then any collection of at most l-p+2 homogeneous coordinate or intersection constraints still allows a nonempty power support. For l=p-1 this allows avoiding any one specified edge as a special case. This is a one-degree improvement, obtained without assuming away support branching. If the dimension of the restricted space is smaller, or its rank is not below the threshold, this particular argument makes no such guarantee.

## 4. Canonical XOR at exactly the rank threshold

For a graph cycle code of rank exactly p, with p power and weight cap below 3p, let Wstar denote the symmetric difference of **all** nonempty power supports. The principal's parity gives an odd number of such supports. The full set of one-edge parities from (3)/(4) gives a precise formula for Wstar.

Write p_e for the columns of A as above, now a p-row cycle generator matrix. The coefficient on edge e of Wstar is

    (Wstar)_e = p_e^T adj(G) p_e,      G=A A^T.                  (8)

This follows from (4) at k=1; equivalently it is the spanning-forest count avoiding e when e is nonbridge. For a bridge p_e=0, giving zero. There are three alternatives.

* If rank(G)=p, write dvec=diag(G). Then

        Wstar=A^T G^(-1) dvec.

  In fact diag(G^(-1))=G^(-1)dvec in this binary field: for any u, u^T G^(-1)u=(G^(-1)u)^T G(G^(-1)u)=dvec^T G^(-1)u. Consequently for every x in C,

        <x,Wstar>=|x| mod 2.

  The symmetric difference of Wstar and the full edge set is therefore in C-perp, the **cut space**. In a graph this means the complement of Wstar is an actual cut of a vertex bipartition. Wstar is the canonical cycle word representing the cardinality-parity functional. In the bipartite case it is zero.
* If rank(G)=p-1, the adjugate is nonzero of rank one and equals v v^T for a nonzero null vector v (symmetry and the absence of nontrivial nonzero binary scalars). Formula (8) becomes Wstar=A^T v, nonzero by full row rank of A. It lies in C and C-perp, hence is a nonempty bicycle word, an even support that is itself a cut.
* If rank(G)<=p-2, the adjugate is zero and Wstar=0. The odd nonempty witness count must then be at least three, since a single nonempty word cannot sum to zero.

This is also a necessary test for mandatory edges of the power-support family. If every nonempty witness uses e, then its coordinate in Wstar is one, since their total count is odd. Thus no edge is mandatory in the third alternative (or in the nonsingular bipartite alternative); in the nonsingular nonbipartite alternative all mandatory edges lie in the canonical cycle word.

## 5. Physical implications and the remaining gap

The XOR itself need not have power cardinality or be simple. It becomes an actual witness if there is exactly one nonempty power support. In that case:

* In the corank-one case the sole witness is an actual even cut. It decomposes into even simple cycles; if there is no dyadic simple cycle, every such cycle has length at least six. Hence a unique witness of weight below 12 cannot be nonsimple in this case. At weight 16 in a dyadic-cycle-free graph it would have precisely two constituent cycles, of lengths 6 and 10. This is an arithmetic necessary condition, not a claim that such a configuration exists in the degree class.
* In the nonsingular case the sole witness is complementary to a cut. There is a caution for cubic graphs: if a cubic graph has a power-sized unique witness at this rank threshold, that witness **cannot be a single simple cycle**. To see this, partition the vertices according to the cut complement. Let D_A,D_B count the vertices of the even support on the two sides and n_A,n_B the side orders. A vertex in the support has monochromatic degree two and cross degree one; a vertex outside it has cross degree three. Equality of cross-edge degree sums gives

        3(n_A-n_B) = 2(D_A-D_B).

  A power D_A+D_B is not divisible by three. If all the witness vertices were in just one side, the difference would not be divisible by three, a contradiction. Thus both sides contain witness cycles. This illustrates the danger of trying to force uniqueness instead of simplicity in the polynomial approach.
* In the subcubic two-defect case the same identity becomes

        3(n_A-n_B) - (b_A-b_B) = 2(D_A-D_B),

  where b_A,b_B count the original bivalent sites in the two sides. If the sole witness were simple and entirely on A, this congruence forces both original terminals to be on B when the power is 1 modulo 3 and both on A when the power is 2 modulo 3. It is only a necessary placement condition.

These identities put additional structure on the actual power witnesses even at the original rank threshold, including a low-rank avoidance guarantee complementary to the nondegenerate affine result. However they also give concrete reasons not to equate an odd count or uniqueness with a single dyadic cycle. A further finite comparison or a new connected-support forcing argument remains necessary.

## 6. Verification

The accompanying native control uses random full-rank binary generator matrices of ranks through eight. It checks the threshold affine-test parity by direct cycle-coordinate enumeration, explicit basis-extension determinants and the dual Gram determinant when invertible. It also checks lower moments, the even-cardinality restriction, and all three XOR rank alternatives. An independent physical graph control generates connected simple graphs and explicitly enumerates spanning trees to test (2). It checks the canonical cut/radical cut conclusions by vertex bipartition propagation and the degree drop by taking the full Boolean Möbius transform on small even subspaces. These are finite controls of the algebraic identities, not a proof of unrestricted Erdős #64 or Lean certification.
