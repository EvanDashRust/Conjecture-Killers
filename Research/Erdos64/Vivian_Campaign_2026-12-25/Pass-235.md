# Pass 235 — Exact binary moment algebra and a finite vanishing test for branched supports

**Status: OPEN.** This pass follows the principal's [trace-cycle construction](https://github.com/EvanDashRust/Conjecture-Killers/blob/04c82d67bc4e940665e43df31f801a34bb24c1d8/Research/Erdos64/work/astra63/trace_cycles.md). We give an alternative exact binary arithmetic for the coefficients, an efficient field-independent series/parallel elimination, and a new strict **binary-weight / incidence-rank necessary condition** for any nonzero coefficient. In the two-branch case the condition and a short finite check give sharp local lower orders even with no direct edges between the high sites. These are statements about the trace polynomial; a branched nonzero coefficient does not certify a simple dyadic cycle.

## 1. An exact moment algebra (not a closed-walk count)

Take K=F_q, q=2^s, s>=2, trace T:K->F_2 and H_beta={x!=0:T(x)=beta}. Write h=q-1, and restrict to positive integer edge weights a with total A<h, as in the principal's recurrence. The reciprocal moment identity proved there, together with the two distinct fiber cardinalities at exponent zero, gives

    sum_{x in H_beta} x^(-r) = chi_beta(r mod h),
    chi_beta(r) = 1 if r is a positive power of two below h,
                  or if r=0 and beta=0; otherwise 0.              (1)

In particular the r=0 value is zero on the trace-one fiber, one on the nonzero trace-zero fiber. All moments in (1) are binary.

Let K[K^+] be the group algebra of the additive group of K, with formal basis [x] and product [x][y]=[x+y]. Introduce the commutative square-zero-variable algebra

    B_s=K[u_0,...,u_(s-1)]/(u_0^2,...,u_(s-1)^2).

There is an explicit algebra isomorphism

    Phi([x]) = product_(j=0..s-1) (1+x^(2^j) u_j).                (2)

Indeed the square-zero relations and Frobenius additivity prove multiplicativity. The coefficient of u_{bits(k)} in this polynomial is x^k, for 0<=k<=h (with k=0 interpreted as one including at x=0). The q-by-q evaluation matrix is invertible because polynomials of degree below q are uniquely determined by their values on K. Thus (2) is an isomorphism. For any formal function P=sum_x P(x)[x], the coefficient of u_{bits(k)} is precisely its kth ordinary moment. In particular

    P(0) = constant(Phi(P)) + coefficient of u_0 ... u_(s-1).   (3)

This uses the indicator of zero 1+x^h; no non-simple walk is counted as a cycle.

For a physical path of weight a, with all internal degree-two equations processed, let

    F_(a,beta) = sum_{x in H_beta} x^(-a) [x].

By (1) its exact image is a very sparse binary polynomial:

    Phi(F_(a,beta)) =
      sum_{i=0..s-1} u_{bits((a-2^i) mod h)}
      + [a is a power of two] u_{bits(h)}
      + [beta=0] u_{bits(a)}.                                    (4)

Here residues are taken in [0,h-1], u_empty=1, and the additional full-bit term accounts for the two representatives k=0 and k=h of residue zero. For any parallel bundle of paths, multiply these square-zero polynomials and use (3) to get the exact full-support coefficient (or inspect all moments to recover the response for nonzero terminal flow). No field arithmetic is needed for this step. For an even number of trace-one paths this computes precisely the even branched-support coefficient discussed by the principal.

### A general graph version of the moment arithmetic

Choose one root per connected component of a weighted support, and impose every other vertex equation by

    [sum x_e=0] = 1+(sum x_e)^h
                = 1+product_(j=0..s-1) sum_(e incident v) x_e^(2^j).

A loop cancels twice from its endpoint equation. Expand, choosing independently at each nonroot vertex either the first term (nothing assigned) or the second term (assign each of the s binary powers to one incident edge). For each edge e let k_e be the sum of powers assigned by its endpoints, reduced modulo h. Then the coefficient of the original weighted trace support is precisely the parity of all assignments satisfying

    chi_(beta_e)(a_e-k_e mod h)=1  on every edge.                (5)

The roots can be omitted because the componentwise sum of all equations is zero. Formula (5) is exact for mixed traces, parallel edges and loops, and works without any recursion over cycles. It may have exponential cost; there is no complexity claim. It reduces the field summation to a purely discrete parity problem distinct from the principal's partial-fraction recurrence.

## 2. Exact series/parallel response elimination

There is also a convenient field-independent polynomial-size description of a two-terminal response, rather than only its value at zero. Use delta=[0] as the convolution unit. Use the same symbol F_(a,beta) for its coefficient function on K. Pointwise products implement series gluing (the common terminal flow must agree); convolution implements parallel gluing (the terminal flows add). Series rules are

    F_(a,beta) . F_(b,gamma) =
       F_(a+b,beta) if beta=gamma, zero otherwise,
    delta . F = 0,  delta . delta = delta.

For parallel gluing put tau=beta+gamma in F_2. The exact formula, with all coefficients in F_2, is

    F_(a,beta) * F_(b,gamma) =
      [beta=gamma and a+b is a power] delta
      + sum_(p power, p<=a) C(a+b-p-1,b-1) F_(a+b-p,tau)
      + sum_(p power, p<=b) C(a+b-p-1,a-1) F_(a+b-p,tau)
      + ([gamma=0] C(a+b-1,b)
         +[beta=0] C(a+b-1,a)) F_(a+b,tau).                      (6)

C denotes a binomial coefficient reduced mod 2, computable by the bit-subset rule. Delta is the convolution identity. The two regular terms in the last line are important if either trace is zero.

For proof at nonzero output z of trace tau, take partial fractions of x^(-a)(x+z)^(-b). At 0 the coefficient of x^(-p) is C(a+b-p-1,b-1) z^(-(a+b-p)); at z it is the swapped expression. Summing over the trace-beta affine hyperplane, excluding the appropriate poles, retains the positive power indices by (1). If gamma=0, then z is in that hyperplane, and the pole-zero principal parts had included the evaluations at x=z. Their sum is C(a+b-1,b) z^(-(a+b)) by the hockey-stick identity; remove it (the same as adding in characteristic two). If beta=0, the other pole yields the swapped correction. At z=0 only equal traces are possible and the ordinary reciprocal moment of a+b gives the delta term. Both sides vanish at nonconforming trace. This proves (6). In the trace-one/trace-one case it reduces to the principal's two-pole formula.

Every response during actual series/parallel composition is a binary sum of delta and at most two types per positive exponent, with exponents no greater than the number or total weight of original edges of that fragment. Thus the symbolic response is independent of the field size above the original cutoff. This gives a direct alternative to enumerating all field-valued flows, especially when multiple parallel routes can be treated as one physical two-terminal piece. It preserves trace and all regular terms. It does not turn any nonzero branch response into a simple cycle.

## 3. A strict binary-weight bound on nonzero supports

Write w(a)=popcount(a), and let V=ker(T) be the additive trace-zero group. It has binary dimension s-1. Pick any trace-one element e0; translate F_(a,1) to Q_a=[e0]F_(a,1), now in K[V]. These translations are units and do not affect vanishing. In the augmentation filtration (the ideal generated by [z]+1), we claim

    ord(Q_a)=w(a)-1.                                            (7)

The isomorphism (2) identifies the augmentation filtration of K[K^+] with the filtration by degree in square-zero variables. Likewise the inclusion K[V] preserves that filtration: extend any binary basis of V to one of K, identifying each group algebra with a truncated square-zero-variable algebra on its basis generators. In (4) the minimum degree of a term for beta=1 is w(a)-1. Indeed a residue k with a congruent to k+2^i mod h has w(a)<=w(k)+1. To see this, carry repeated powers cyclically (2^s is congruent to 1), reducing the number of summands until distinct indices remain. A nonzero residue has its unique binary representation below h. Equality requires no carry and disjoint powers. Thus the minimum-degree terms are exactly the subsets obtained by removing one bit from the bitset S(a) of a; the extra full-bit term does not affect the minimum. Multiplying by the translation unit with constant term one preserves the leading symbol, proving (7).

In associated graded degree one, the inclusion of V into the full additive group algebra maps z to the Frobenius vector (z,z^2,...,z^(q/2)). Its K-linear span is the hyperplane of coordinate sum zero in K^s: the first s-1 Frobenius functions are independent on V by the degree bound 2^(s-2)<|V|. The associated graded is the exterior algebra of this vector space (commutative in characteristic two). The leading symbol of Q_a is therefore

    sum_(i in S(a)) wedge_(j in S(a) minus {i}) E_j,

where E_j are the bit-coordinate unit vectors. Equivalently this is the wedge of E_j+E_i0 for j in S(a) minus one fixed i0. It lies in the exterior algebra of the subspace of vectors supported on S(a) and of sum zero. For a power of two the expression is the empty wedge, equal to one.

Now consider any nonempty even physical support with all trace bits one, and suppress its maximal degree-two paths to weighted edges between branch vertices. Handle pure cycle components separately by their single reciprocal moments. A loop at a branch vertex is a simple physical cycle with an unconstrained common flow; if the support is dyadic-free its reciprocal moment vanishes, so a nonzero coefficient cannot contain such a loop. For the rest let the compressed multigraph have incidence vectors v_e in binary vertex space, with one row omitted per connected component.

For any nonempty selection U of nonloop compressed edges put d=rank_F2({v_e:e in U})>=1, and L=sum_(e in U)(w(a_e)-1). View the coefficient as the identity coefficient in the product of the group algebra elements F_(a_e,1) sent into the vertex space by x -> v_e x. Translating each element by e0 moves the factors to the trace-zero subgroup; for the full even support net translation is zero, and for a subset it is a unit. For U the factors lie in a subgroup of binary dimension d(s-1), whose augmentation ideal vanishes above degree d(s-1).

If L>d(s-1), the product on U is already zero. If L=d(s-1), only the wedge of the leading symbols could survive. But the union of all bitsets S(a_e) for e in U omits at least one bit: otherwise the sum of their positive weights would be at least h, contrary to A<h. Thus all leading symbols lie in the exterior algebra of the **strictly smaller** tensor subspace spanned by the incidence vectors and the bit-coordinate contrast space on that union, of K-dimension at most d(s-2). Their total exterior degree d(s-1) is too large. The leading product is zero, and all higher terms vanish by the augmentation cutoff. In either case the partial product is identically zero, irrespective of the rest of the graph.

We have proved the following necessary condition for a nonzero trace-one support coefficient, for *every* selected set U of nonloop compressed edges:

    sum_(e in U)(w(a_e)-1) <= (s-1) rank_incidence(U) - 1.       (8)

The strictness uses the physical total-weight cutoff, not just nilpotence. The statement tests arbitrary edge selections, not just a bound on the total support rank. Since the principal proved field-size independence of the moment coefficient above the cutoff, choose the least s with 2^s-1>A for the strongest bound. This is a new obstruction to **nonzero coefficients**, not a forbidden-subgraph theorem for every dyadic-free graph.

As a control showing that the subset-rank test is not merely separate tests on parallel bundles, over q=64 take three incidence directions of binary rank two, with length lists (15), (15), and (7,25). Their total weight is 62<h=63; their binary costs sum to 3+3+4=10=(s-1)*2. Each separate direction has a nonzero group-algebra product, yet the joint product in K[K^2] is identically zero. The direct two-coordinate convolution in the replay confirms this, along with four further saturation cases. This control concerns products on a selected set of directions, not a whole even physical support.

## 4. Parallel bundles and a concrete local lower bound

In a bundle joining two branch vertices the incidence rank is one, so (8) requires sum(w(a)-1)<=s-2. If all p path lengths are nonpowers, then p<=s-2. Choosing the least s for that bundle when its response at zero is under consideration gives

    total bundle weight >= 2^(p+1)-1.                            (9)

Additionally, if two path lengths a are equal then F_(a,1)^2 as a convolution equals (augmentation(F_(a,1)))^2 delta: cross terms cancel in characteristic two and [x]^2=[0]. A repeated nonpower makes the entire response zero. A repeated power makes an actual simple dyadic from the two private paths. Consequently in a dyadic-free nonzero bundle all path lengths are distinct. These arguments apply to any number of paths, not just four.

Here is a finite local consequence relevant to actual minima, where the high sites are independent by [Pass 226](Pass-226.md). In a dyadic-free even support with exactly two branch vertices and no direct edge between them, any nonzero coefficient comes from an even number p>=4 of parallel paths of lengths at least two (loop and pure-cycle factors cannot survive). So each length is distinct. If p>=6, then already the p distinct lengths at least two have at least p(p+1)/2>=21 interior sites. For p=4, enumerate the sorted positive lengths >=2 of total at most 66 that have no dyadic pair sum. Formula (4), square-zero multiplication and (3) give the following exact least sums:

| Four-path case | least weight sum | example |
|---|---:|---|
| unrestricted parities, no length one | 20 | (2,4,5,9) |
| all even | 24 | (2,4,8,10) |
| all odd | 66 | (3,9,17,37) |
| all nonpowers | 36 | (3,6,9,18) |

All examples have nonzero full coefficient equal to one and no dyadic pair sum; each is checked again by literal field enumeration and the independent bit-allocation test. In the all-even case p>=6 would need at least 36 interior sites (2,4,...,2p); in the all-odd case p>=6 consists entirely of nonpowers, so (9) gives at least 2^(p+1)-1-p>=121 interior sites. Thus a nonzero two-branch support with independent branch vertices needs at least **18 sites**, and if bipartite with same-color branch vertices at least **22 sites**, or with opposite-color branch vertices at least **64 sites**. All these bounds are sharp for degree-relaxed supports, not claims about minimum-degree-three graphs. The example with odd lengths shows that even the bipartite opposite-color case cannot ignore the simple-support filter.

More generally if, after suppressing the paths, the underlying simple branch graph of a connected nonzero support is a tree on b branch vertices, then each link's aggregate flow must be zero (cut across that tree). Each link is an independent parallel-bundle moment and must have an even number of physical routes, at least four: a two-route bundle would contribute only the moment of their sum, zero in a dyadic-free support. With independent branch vertices the preceding lower bounds give at least b+16(b-1) sites; in a bipartite support the sharper bound is b+20 times the same-color link count plus 62 times the opposite-color link count. We do not assume the compressed branch graph is a tree in general.

## 5. Verification and scope

The native JavaScript replay checks the exact moment formula for both fibers in field orders 4,8,16,32,64,128; the binary convolution formula including the regular corrections against direct field sums; random series/parallel networks; saturation vanishing in random all-trace-one bundles; and (5) on small weighted multigraphs with mixed traces and loops, independently of (6). The bounded four-path enumeration examines **all sorted distinct lengths at least two of total at most 66**, not merely a fixed per-path length cap. The reported minima are therefore valid at the displayed sums. Their independent literal field checks use the smallest field with q-1 larger than that sum.

This provides exact finite tools beyond the principal's all-ones degree test and four-path countercontrol. No unrestricted nonvanishing theorem or conversion of branched coefficients into simple dyadic cycles follows. For a true finite closing route one still needs to force a simple-cycle coefficient, exclude every surviving branched obstruction under actual witness comparisons, or use a different finite rank descent. Pass 234's effective low-rank-exterior ceilings are separate results.
