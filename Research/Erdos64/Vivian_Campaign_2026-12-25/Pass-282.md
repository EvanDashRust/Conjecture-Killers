# Pass 282 — Balanced sublinear separators at actual minima, and a quantitative adjustable deficit gap

27 December 2026 UTC. **Unrestricted Erdős #64 remains open.** No lower-order enumeration. The principal advance is a constraint on the whole hypothetical minimum, not on only one bounded core. The second part supplies an explicit parameter dependence for strict core coverage, using Mabel's newly published stable-budget audit. All cited structural inputs remain written mathematics, not a newly kernel-verified proof.

## 1. Every sufficiently large actual order minimum has a balanced polynomially sublinear separator

Use the stated [expander path deletion theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/0e0841249b59dc5277ce7dfda47edf6c00c0eaf3/Research/Erdos64/work/astra63/expander_path_deletion.md): if a dyadic-free simple J has order u>=R^2000, log_2(2u)<=R, vertex expansion >=R^-2, and d sites of degree below three, then under the one-defect comparison through 2000R^2 one can delete at most d+R^600 sites so that all simple paths have fewer than R^5 edges. This is a written theorem with sufficiently-large-R qualification. We use its entire-graph version, not its stronger weighted frame statement.

**Consequence.** At a sufficiently large actual unrestricted minimum m or one-defect minimum N, let G have order n. There exist a nonempty U and its actual distinct outside neighbor set Y with

    n/10 <= |U| <= 11n/20,
    |Y| <= (11/20)n/R^2,
    |V(G) - (U union Y)| >= 2n/5,
    R = floor((n/2)^(1/2000)).

In particular the separator has order O(n^(1-1/1000)) while both shores are linear in n. No degree bound, cyclic connectivity, qualifying-core minimality or assumption of a small number of high sites is needed. Above the threshold this eliminates, for example, all hypothetical order minima with vertex expansion >= 4 (n/2)^(-1/1000).

### Physical peeling and the DFS comparison

For immediate clarity, start at G and set U empty. Write E for the remaining induced graph and alpha=R^-2. As long as |U|<n/10 and E fails alpha-expansion, delete a nonempty S of order <=|E|/2 with fewer than alpha |S| actual outside neighbors in E. Add S to U, not its boundary. At all times

    |N_G(U) outside U| <= alpha |U|.

Indeed any edge from a removed component to the current remainder was counted by the distinct outside-neighbor set at its own removal. Overlap between these sets can only improve this inequality. No bound on the degree of a deleted high site is used.

If U first reaches n/10, the last-step bound gives |U|<= n/2+|U_old|/2 <=11n/20. Then Y is the stated separator; the other shore has size at least 9n/20-11n/(20R^2)>=2n/5 for R>=4.

Otherwise peeling ends with E expanding at rate alpha and |E|>9n/10. Sites of degree below three in E are either original defects (at most one) or actual neighbors Y of the removed union. Thus d<=1+alpha n/10, *even at arbitrary degree*. For the selected R and sufficiently large n, E has order >=R^2000, the logarithmic budget holds, and 4000R^2<n. The latter guarantees every one-defect comparison through 2000R^2 by either minimality N, or the two-copy wedge at m. Invoke expander path deletion on E, with deletion Z_* of order <=d+R^600.

In E-Z_* run depth-first search, allowing a forest for disconnected components. Stop when exactly floor(|E|/2) vertices have finished. There are enough surviving vertices, since d+R^600=o(n). The unfinished DFS stack is a simple path and has at most R^5 sites. No edge joins a finished vertex to an unvisited vertex. Hence the exterior E-neighborhood of the finished set has size at most d+R^600+R^5. But expansion demands at least floor(|E|/2)/R^2. The lower bound is >(9n/20-1)/R^2; the upper bound is <=n/(10R^2)+1+R^600+R^5, strictly smaller since n>=2R^2000. Contradiction.

The argument yields a useful more general finite criterion for an induced region of order u containing d initial low sites. With u>=2R^2000, log_2(2u)<=R and the same comparison license, if d<=u/(10R^2), the same peeling gives a balanced separator (the expanding-remainder damage bound becomes u/(5R^2)). No new graph-classification assumption is introduced.

**What this does not do:** the separator itself can grow with n. Its size is sublinear but not bounded independently of n. Without control of the structure or exact returns across the resulting shores, this is not the requested hard numerical order ceiling. It *does* force every sufficiently large actual minimum into a nonexpanding whole-host branch, so upper work can target balanced cuts rather than assume a large graph is an expander.

## 2. An explicit family of arbitrarily strict core gaps

The new principal [explicit cutoff](https://github.com/EvanDashRust/Conjecture-Killers/blob/0e0841249b59dc5277ce7dfda47edf6c00c0eaf3/Research/Erdos64/work/astra63/explicit_core_cutoff.md) gives K=2^(2^64) and epsilon=2^-72 at the original lambda=100, using comparison order 2811. It also gives a written budget for the stable expansion and prescribed-anchor inputs at R>=2^71. I use that budget conditionally and extend it to a variable strictness parameter. I do not claim an independent verification of the large routing construction.

Let lambda>=100 be an integer. Define

    f(s) = s/(lambda log_2(2s)),
    h = ceil(log_2(16lambda)),
    B = 16 lambda h,
    H0 = ceil(log_2(2^40 lambda)),
    L0 = max(ceil(2^71/(20lambda)), 2^40 lambda H0^2),
    K_lambda = 2^L0,
    a_lambda = 1/(2 lambda (L0+1)).

There is the following alternative, conditional on the written routing and bounded-spoke theorems:
* a one-defect dyadic-free witness of order at most B+3, hence an unrestricted witness through 2B+5; or
* every nonempty finite dyadic-free X with b_X(V(X)) <= a_lambda |X|+f(|X|)/2 has an inclusion-minimal nonempty f-qualifying set of order at most K_lambda.

This improves the arbitrary-lambda result of Pass 279 in two respects: its comparison order now grows as O(lambda log lambda) instead of lambda squared, and it supplies a concrete rational gap, asymptotically Omega(1/(lambda^2 log^2 lambda)) with absolute constants. K_lambda is still far too large for enumeration. At lambda=100 this *alternative* uses the much larger comparison B+3=17603 instead of Mabel's 2811; retain Mabel's smaller comparison when the original strictness is sufficient.

### Explicit scales and the tilted threshold

Exclude the small alternative. Set C=B floor(log_2(B+1))+1 and t0=1/(4000 C). For 0<=t<=t0 put g_t(s)=max(f(s),f(s)/2+t s). We show every inclusion-minimal g_t qualifying set in a dyadic-free graph has order n<=K_lambda, uniformly in t.

Suppose n>K_lambda, L=ceil(log_2(2n)), R=20lambda L, ell=ceil(log_2 R). Then R>=2^71 and

    L >= 2^35 lambda ell^2,    n > 2^(L-2) >= R^1000.

To verify the first inequality, at L=L0 the log ceiling ell is at most 4H0: if the first branch of L0 attains the maximum then R<=2^72; otherwise use log_2 R <= 5+40+2log_2(lambda)+2log_2(H0). For larger L the function (log_2(20lambda L)+1)^2/L decreases. The bound follows from L0>=2^40 lambda H0^2 (even 2^36 works). The second follows by L-2>=1000ell. These estimates imply all the slack below; the large constants are deliberate. Using g_t finite differences less than one, deleting a leaf or isolate contradicts proper minimality. So the physical graph J induced by the minimal set has minimum degree at least two.

For S of size x<=n/2 with y exterior neighbors, when y<=x/2 the strict tests on S with its neighbors and its complement give

    6y > g_t(x+y)+g_t(n-x)-g_t(n)
       >= x log_2(4/3)/(2lambda L^2).

Use the branch attaining g_t(n) in both positive terms, and the logarithmic denominator comparison as in trunc_review. The linear tilt contributes nonnegatively. With R=20lambda L this implies vertex expansion >=R^-2 (the larger-y case is immediate).

Invoke the stable graph E, excluded vertices Q (q<=R^325), skeleton T with A anchors and modulus H. The physical cycle interval forces a nontrivial odd factor in H. No link is bare; every off-anchor piece (including hanging branches) has order <=20R^2 and at most two anchor contacts in E. Use the same paid-union test as the principal tilted transfer: for selected pieces of total order v, with d_i inherited bivalents and size s_i, include all Q neighbors and the anchors seeing at least two incidences from the selection. Then the resulting physical induced subset has order between v and v+q+2 times the number of pieces, and deficit <= sum(d_i+2)+3q. If three pieces have identical sets of Q labels, the Q charge is zero.

### A cutoff linear in lambda times the logarithmic budget

Discard all pieces with a multiple Q-contact at one site (square exclusion bounds their order by 20R^2 binom(q,2)), and Q itself. Set

    A0 = 8000 lambda ell,     kappa = 4000 lambda ell.

Unlike the earlier sqrt(L) cutoff, A0 grows only linearly in lambda and log R. It satisfies B<A0<=R. Write x_i=d_i-t s_i.

* In B<s_i<A0, set aside pieces with d_i+2<=g_t(3s_i)/3. There are at most two of each size and Q-label set, since three would give a proper qualifying paid union of order >=3s_i. Their volume is at most 2 A0^2 (1+q)^A0.
* In s_i>=A0, set aside those with x_i+2<=s_i/(2000lambda ell). If there are R^400 such pieces, select that many. Their total volume v is >=R^400 A0, their paid union has order <=R^404<n, and 3q<=v/(2000lambda ell). Hence its deficit is <=t v+v/(1000lambda ell), strictly less than t|U|+f(|U|)/2, since log_2(2|U|)<=405ell. This contradicts proper minimality. Thus their discarded volume is <=20R^402.

The total exceptional order e (including Q) is at most 2^(L/1000+1). Indeed the binary logarithm of the first exceptional bound is at most 1+2ell+A0(1+325ell) <= L/1000; all the polynomial terms together are <=R^654, also below 2^(L/1000).

A remaining piece is good if s_i<=B and d_i=0. Every other remaining piece is bad. For all bad pieces

    x_i >= 1/2,   x_i >= s_i/kappa.

For s_i<=B, use d_i>=1, t0 B<=1/4000 and B<=kappa/2. For B<s_i<A0, nonlightness gives x_i>s_i/(2lambda log_2(6s_i))-2. Since 6h<=2^h, log_2(6B)<=2h and B/(2lambda log_2(6B))>=4; the quotient is increasing. Hence the lower bound is at least s_i/(4lambda log_2(6s_i))>=s_i/(8lambda ell) and is >1/2. For s_i>=A0 use x_i>s_i/(2000lambda ell)-2, whose unshifted quotient is >=4.

### Quantitative global supply *inside this minimal core*

Let G0 be good volume and U0=A+G0+e. There are j bad pieces. Since b(J)-tn<=f(n), the sum of x_i over bad pieces is <=f(n)+tU0. Thus

    n <= U0+kappa(f(n)+tU0),
    j <= 2f(n)+2tU0.

Since kappa f(n)<=4000ell n/(L-1)<=n/4, we have U0>=n/D with D=2(1+kappa t0). A useful identity is D C=2(C+lambda ell)<=36lambda ell^2.

Fold the exterior contacts of each good piece, with one-defect comparison order <=B+1 (or a direct length-two opening). Each supplies a private power opening between distinct actual labels in A union Q. Both cannot be anchors. At each fixed price, the projection is simple and square-free; its edges inside Q number <=binom(q,2), and the anchor-to-Q edges number <=A+binom(q,2) by the square-free pair counting. Consequently G0<=B floor(log_2(B+1))(A+q^2). Because e+Cq^2<=n/(2000DC),

    U0 <= 2 C A,   A >= n/(2DC),  e/A <= 1/1000,
    j/A <= 4DC/(lambda(L-1))+4t0 C <= 2/1000.

In particular fewer than A/100 links have bad or exceptional interiors. The stable skeleton expansion is >=1/(4R^2); taking a maximal matching of the good links gives at least A/(24R^2) edges by the unmatched-neighbor argument (if it covers <A/4 anchors, choose floor(A/2) unmatched anchors with no nongood incident link). Use the sharper expansion bound 1/(2R^2+1) if preferred; it follows by enlarging an anchor set to its hanging parts and incident interiors, or testing the complement after deleting the boundary anchors.

For each matched slot fold Q alone retaining the poles. Failed folds count at most (B+3) q^2, by the same-private-price argument. The good through price bounds H<=2(B+1). Apply the written bounded-spoke lemma with comparison through B+3; retained slots give real-label spokes of dyadic price a with 2a>=2^v_2(H). If Q is empty a spoke is already a contradiction. Otherwise record label, the two potentials, passage length, position and spoke cost (at most 4q(B+2)^3 records). The matching lower bound n/(48DC R^2)>R^990 is larger than the failed-fold and repeated-record budgets: DC<=R^2, B+3<=R, q<=R^325 and n>R^1000. More than R^10 copies of a record remain. The two-link lemma selects two slots whose removal from T preserves 2-connectivity. Their jointly used prefix, spokes to the same actual Q label, and suffix give a real simple path of price s<=3(B+2). Forbid both private interiors (<=2B<=R^10); surviving anchors stay connected after one further site loss, and their number >2R^2(2B+1) puts them in the majority component. The stable prescribed return supplies a dyadic exactly as in trunc_review. The recurrence gap of the usable dyadic residue modulo H is at most 2(B+2) binary exponents, and

    (R^40+3(B+2)) 2^(2(B+2)) < n/R^14

follows from 1+54ell+2(B+2)<L-2. The represented path is simple and the label is used exactly once. Contradiction.

This proves the uniform cutoff for all t<=t0. Set t=a_lambda<=t0. For s<=K_lambda the logarithmic branch is dominant (log_2(2s)<=L0+1), so g_t(s)=f(s). A minimal g_t set in a host satisfying the stated tilted premise therefore gives an actual minimal ordinary strict core. The proof has used no limiting slope sequence and no unknown lambda-dependent constants, only the new written R-budget and the B+3 local comparison.

## 3. Growing strictness and an effective version of the new boundary theorem

Since L0=O(lambda log^2(lambda)) as lambda grows (the additional fixed R-budget term is O(1/lambda)), an actual minimum of very large order n can now use a growing choice lambda of order log_2(n)/(log_2 log_2(n))^2 with a sufficiently small absolute coefficient. Then K_lambda<=sqrt(n), the one-defect comparison through B+3 is below the true minimum, and the compressed ports of Pass 279 have order O(n log log n/log n) (use minimum core order >=2lambda log_2(2lambda) at N, so the log in the denominator of its port budget is retained). The hub count must still be added. The explicit relative gap is at least a constant times (log log n)^2/(log n)^2, so the distance tail is quantitatively controlled (for example, polylogarithmic radii suffice). This is a variable-parameter upper restriction, not a fixed-radius conclusion. No claim that the radius constant from Pass 281 grows slowly enough to absorb it.

The principal's new [off-boundary expansion theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/0e0841249b59dc5277ce7dfda47edf6c00c0eaf3/Research/Erdos64/work/astra63/physical_gap_boundary.md) yields n<=C_rho |Z| for fixed rho under its finite comparison license and expansion only off the closed neighborhood of Z. It leads to genuine linear vertex-disjoint core packing even for high degree and to [matched full two-terminal shores](https://github.com/EvanDashRust/Conjecture-Killers/blob/0e0841249b59dc5277ce7dfda47edf6c00c0eaf3/Research/Erdos64/work/astra63/matched_shores.md) at N. These are stronger than the earlier edge-packing statements; they do not force a dense enough cycle of the new matched edges.

For bounded ordinary degree, the Pass 281 rational-ball method makes C_rho computable, conditional on these new written inputs. Add the local predicate "every unmarked finite set whose entire neighborhood fits in the ball has exterior boundary >rho times its order" and all distance-tail inequalities at rational rho. Use the same private equal-price packing and exact transport rows. To verify termination, a diagonal limit of good-only feasible programs would be a unimodular marked law satisfying finite comparison tests and tail (1+rho)^(-j). The tail ensures a mark almost surely; the local expansion predicate holds on all finite unmarked subsets. The marked classification and all-gcd hyperfinite exhaustion used in Pass 281 apply. For a finite component C in an exhaustion set include its actual exterior neighbors and the apex joined to its marks, and take these as boundary. Any set whose closed neighborhood is off that boundary has unchanged physical neighborhood and is unmarked. Thus the new finite boundary theorem applies with the *same* rho and yields |C|<=C_rho (|external neighbors|+1). The mass-transport average of edge-boundary/|C| tends to zero, just as in Pass281, contradicting this inequality. This proves finite infeasibility at some radius, without assuming an arbitrary unimodular graph is sofic. Relaxing goodness and minimizing the bad weight again gives a positive rational delta and a finite coefficient. This is an effective framework, not an evaluated C_rho or a joint rate comparison with a_lambda.

## Verification and status

[Independent exact arithmetic controls](Pass282Control.js), [receipt](Pass282Control.log): 45 variable-lambda/log-scale ledgers including very large integers; five DFS separator arithmetic checks. These checks do not replay the graph-theoretic theorems; no new Lean kernel replay. The stable explicit budget and off-boundary theorem from principal [0e08412](https://github.com/EvanDashRust/Conjecture-Killers/commit/0e0841249b59dc5277ce7dfda47edf6c00c0eaf3) were read and incorporated; Clarence remains [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf). No collaborator scripts executed. The remaining decisive gap is a uniform way to close the actual exterior across the now-forced sparse balanced cuts, or a quantitative mechanism forcing sufficient matched-slot density on a real cycle. No unrestricted numerical ceiling is established.
