# Pass 670 — First-over physical gaps and two-ended high-degree exposure

31 December 2026 UTC. **A physical first-over price estimate, with a distinct obstruction at both ends of any very large early gap.** This does not bound all consecutive gaps by a universal constant, nor establish an absolute vertex ceiling. It complements Mabel's logical first-over test (38aac6b7, first_over.md), but works on actual unit-edge paths and actual induced regions with no rigid decomposition. It charges the physical contacts of short end strips rather than assuming a maximum degree. Mabel began at 586c91a (all_nested_depth.md), proving a polynomial saving for all original strict two-cut nesting (and the sharper O(sqrt(N log N)) full class size). Latest head 5391f1d gives a new polynomial high-incidence test, used conditionally in §6. Clarence and Eastern initially unchanged (83e99751,55ced8de).

## 1. The signed physical order estimate with variable low-site count

Use the signed escape theorem from Mabel's signed_escape_without_width.md in a connected finite simple dyadic-free actual graph X of order w strictly below the one-defect minimum N. Let z be its number of vertices of degree below three, with no upper degree restriction. At distinct terminals a,b write A for the menu of simple physical path lengths, d=min A, and

    E(A)=max_{[x,y] integer interval in A}(y−2x).

For absolute positive constants c,C,

    E(A) >= c d − C ( z + sqrt(w log(2+w)) ).                    (1)

This extends the formulation with at most four low sites in Mabel's recent all_nested_depth.md to arbitrary z. It follows directly from the same written signed escape theorem, as follows. Let w_0 be the largest width of an interval in A and R=1+ceil(log_2(1+w_0/d)). Since actual paths have length at most w−1, R=O(log(2+w)). Choose c not exceeding the absolute signed threshold in that theorem. If E(A)>c d, (1) is automatic. Otherwise if the theorem's small-defect condition z+R<=c d fails, then d=O(z+log(2+w)). We always have E(A)>=−d by the shortest singleton, so this implies (1) after enlarging C. If both signed and small-defect conditions hold, the theorem's disjoint escape paths imply w≫d^2/R, hence d=O(sqrt(w log(2+w))), and again the singleton bound gives (1). Constants are unevaluated because the underlying signed escape theorem is written, with its prior dependencies. No hypothesis on width or terminal maximum is silently imported.

## 2. Physical first-over gap theorem

Let G be a connected actual simple dyadic-free graph on w<N sites, with z vertices below degree three, distinct terminals s,t, and their actual simple path menu A. Fix an integer k>=1 for which some path has length at least k. Let m be the *first attainable length over the cutoff*, meaning the smallest member of A that is >=k, and choose any path P=(v_0=s,...,v_m=t) of length m.

For each p=0,...,k−1 write q=k−1−p and delete the two end strips

    R_p = {v_0,...,v_(p−1)} union {v_(m−q+1),...,v_m}.

An empty strip deletes no sites. There are exactly k−1 deleted sites. The retained central endpoints are x=v_p and y=v_(m−q), distinct since m>=k. Let X_p be the actual connected component of G−R_p containing the central subpath. Let

    B_p = N_G(R_p) intersection V(X_p)

be the set of **different physical sites** of that component incident with the deleted strips, not the number of incidences or labels in a quotient.

The central path is an actual geodesic in X_p of length d_p=m−k+1. Indeed every actual simple x,y path in that component can be concatenated with the original fixed prefix and suffix to give a simple s,t path: their interior sites have been deleted, and the two retained endpoints are distinct. Its length is the chosen central length plus k−1. Since x,y are distinct, even the shortest such path gives a total of at least k. Any shorter central path would contradict the defining minimum m. Moreover the **whole menu** A_p of X_p satisfies

    (k−1)+A_p subseteq A,
    E(A_p) <= E(A)+k−1.                                         (2)

This signed translation is exact even if a new interval starts far above the central minimum. It only uses actual unit edges in the fixed end strips. In particular it is not the conclusion of a logical length estimate for weighted slots.

The low-site count in the induced component X_p is at most z+|B_p|: vertices which newly drop below degree three must have lost an incident edge to the deleted strips; no edge joins different components of G−R_p. Apply (1) in X_p and then (2), with order <=w. For every split p we get

    E(A)+k−1 >= c(m−k+1) − C ( z+|B_p|+sqrt(w log(2+w)) ).        (3)

Consequently for an absolute K, writing E_+=max(0,E(A)),

    m <= K [ k+E_++z+sqrt(w log(2+w))+ min_p |B_p| ].             (4)

Unlike a statement about the first *logical* route over a cutoff, (4) is about the actual missing physical integer lengths below m. It is valid for every chosen first-over physical path, even if G has arbitrary high-degree sites.

If G has maximum degree Δ, then |B_p|<=Δ(k−1). More sharply write

    q_p = Σ_{v in R_p} (deg_G(v)−3)_+.

Counting the at least k−1−j internal path edges of the deleted strips, where j<=2 is the number of nonempty strips, gives

    |B_p| <= k−1+2j+q_p <= k+3+q_p.

Thus in particular

    m <= K' [ k+E_++z+sqrt(w log(2+w))+ min_p q_p ].              (5)

For a subcubic G the excess term is zero, so this gives a cutoff-linear bound with a square-root order error, independent of the maximum attainable length. For a bounded degree G use max(0,Δ−3)(k−1) in (5). If k=1 no deletion is needed; it is the signed physical shortest-path estimate itself. If m=k the result is immediate, and the central path of length one in the above proof still exists.

This bound does not assert that the largest gap in the entire menu A is O(sqrt(w log w)). A large cutoff k already incurs a proportional cost. In particular high-price gaps and gaps of size small compared with their lower endpoint are not eliminated by (4).

## 3. A very large early gap exposes both ends, not just one receiver

Fix an actual first-over path P as above. Rewrite (3) to see that if

    m >= K_0 [ k+E_++z+sqrt(w log(2+w)) ]                       (6)

for a sufficiently large absolute K_0, then for **every** split p,

    |B_p| >= c_0 m,                                             (7)

for an absolute c_0>0. This is an actual contact-boundary count in the retained central component, not just a statement about ambient high-degree sums. In particular take p=k−1 and p=0. The first k−1 sites and last k−1 sites of P then separately have at least c_0 m distinct exterior neighbors in their respective retained central components. These two banks are vertex-disjoint by (6), and each satisfies the same-degree-excess lower bound from (5), after allowing the O(k) strip boundary contribution. If one could arrange a cheap degree budget at just one end, the alleged jump would be eliminated. A very large first-over jump therefore cannot be explained by one high-degree region alone unless the beginning and end contact banks have a large shared neighborhood.

Square exclusion gives a precise restriction on that overlap. In a simple square-free graph, a pair of distinct vertices has at most one common neighbor: two distinct common neighbors make a physical square. If R_L,R_R are disjoint sets of at most k−1 vertices, each outside site neighboring both supplies a pair in R_L x R_R, and no pair can be supplied twice. Thus

    | (N(R_L) intersection N(R_R)) minus (R_L union R_R) |
                       <= (k−1)^2.                              (8)

The contact sets in (7) may meet the opposite deleted strip; drop at most k−1 sites to put them outside the union. For k<=c_1 sqrt(m) with c_1 sufficiently small in terms of c_0, their overlap is a small fraction of either bank's contacts, by (8); each has Omega(m) distinct contacts even after removing all the shared ones.

In the true edge-minimal H, high-degree vertices form an independent set and their neighbors are cubic: an edge between two high sites could be deleted preserving the one-defect class, and the possible defect's neighbors must be cubic. Use any G which is an actual subgraph of H, so its degree>3 implies degree>3 in H. The low ambient-degree members (degree<=3) of either bank expose at most 3(k−1) exterior sites. Therefore in the large-jump regime (6), after enlarging K_0, the high ambient-degree sites in **each** of the two endpoint banks expose Omega(m) distinct actual cubic neighbors. Some one vertex in each bank has degree Omega(m/k). When k<=c_1 sqrt(m) the two high-site banks also have separate linear-size neighborhoods up to the bounded overlap above. This is a two-ended high-degree obligation, stronger than merely discovering one large hub in some arbitrary part of the graph. We do not assert those neighboring sets have no edges between them, or that the neighborhoods alone violate dyadic exclusion.

A useful variant with an arbitrary high cutoff M>=2 is obtained by removing all bank vertices with degree at most 2M from consideration; they can expose at most 2M(k−1) sites. Thus whenever 2M(k−1)<=c_0m/2, each bank still requires Omega(m) distinct neighbors of vertices of degree>2M. We use this for the new finite high-incidence test in §6.

## 4. Actual two-cut poles have bounded signed excess from their complementary shore

Apply the true one-defect setting of Pass 667. Let P be an actual proper physical two-edge shore avoiding the designated root, with distinct inward ports and actual terminal menu A_P. Its complement C is connected by bridgelessness, with two exterior tips, at most three sites of internal degree below three (two cut tips and the possible bivalent root). Tip coincidence implies C is a singleton by 2-connectivity; then its complementary passage is trivial, price set {0}. Otherwise use its actual terminal menu A_C. The two real cut edges link independent passages in the two vertex-disjoint original shores into a simple cycle. Consequently

    E(A_P)+E(A_C)<2,                                            (9)

where in the singleton case E(A_C)=0. Indeed add their chosen complete signed intervals and translate by the two actual edges; if the resulting interval had upper endpoint at least twice its lower endpoint it would contain a dyadic. The lower cycle length is at least three (true minimum is simple and each passage is actual).

By (1),

    E(A_P) < 2 + C(3+sqrt(|C| log(2+|C|))) − c d_C,              (10)

for distinct complementary ports, with d_C their actual physical distance. In particular E_+(A_P)=O(1+sqrt(|C| log(2+|C|))) with no maximum-degree restriction. This is a bound on signed excess, not directly on width or gaps; the negative d_C term can be kept when available.

If P is cubic in H (every site other than root full cubic), then in P there are exactly two low sites, the inward ports, and the high-degree term in (5) vanishes. The same estimates hold in a subcubic ordinary pole with z=2. Thus for every actual physical terminal cutoff k which is reached,

    first attainable terminal length >=k
                       = O(k + sqrt(N log(2+N))).                (11)

Indeed combine w=|P|, (10), and (4)–(5). The two square-root terms on the partition of N sum to at most sqrt(2N log(2+N)). In an arbitrary-degree minimum, either the same first-over bound holds for a particular jump or §3 forces the corresponding two high-contact banks, provided m is sufficiently bigger than k and sqrt(N log N). This is genuinely physical access without a logical slot-size or width assumption. It applies to both directions of the actual terminal pair. It also applies to the starting pole H−q when q is bivalent, where the closing price is exactly two and E(A_P)<2.

To phrase the consequence directly for adjacent terminal lengths a<b: put k=a+1, so first length m=b. In a cubic true body

    b-a = O(a+1 + sqrt(N log(2+N))).

Thus gaps whose lower endpoint is at most N^{1−epsilon} have a polynomial saving relative to N, for any fixed epsilon>0; at the bottom through scale sqrt(N log N) we obtain the same square-root price scale. At arbitrary degree, a violation in the early range requires the explicit two-ended physical high-degree structure of §3. This does not bound high-scale gaps by a uniform sublinear term when a is comparable to N, and none of these estimates is an absolute constant independent of N. The existing relative mesh results (for logical and physical menus under other hypotheses) must not be read as such an absolute ceiling.

## 5. First qualifying physical cycle through a prescribed path

For completeness this gives a strengthening of the new short-cycle-through-an-edge result in Mabel's all_nested_depth.md at 586c91a. Her argument applies (1) after deleting a low-degree endpoint of a specified edge with a second prescribed incidence, giving a cycle through that angle of length O(sqrt(N log N)). She also applies (1) independently to both caps and all genuine corridors of maximal unchanged-class runs, then sums their physical footprints with multiplicity at most two; combined with polynomial_nested_depth.md this gives a polynomial saving on **all** strict nested cuts, and every series class has size O(sqrt(N log N)). These improve the relative depth bounds of Pass 669. The cycle/angle estimate is conditional on the same signed escape input, and we do not claim an absolute order bound from it.

Now in a cubic minimum H fix a real simple path R of length t>=2, and suppose some actual simple cycle containing all edges of R has length >=L. Delete the t−1 internal vertices of R, and take the connected component G of its surviving endpoints a,b which contains the complementary passage of that witness cycle. This graph is strictly below N. Every simple a,b path of G closes with the original fixed R to a real simple cycle (its interior misses all of R). Thus E(A_G)<t. The number of low sites inside G is at most t+2: each deleted internal vertex had degree at most three, the deleted strip has at least t−2 internal edges, so its exterior incidence count is at most t+1; the possible original root can add at most one. In fact there is no high-degree assumption needed for this last counting if one instead pays the actual original degree-excess sum of the deleted sites.

Take k=max(1,L−t). The witness cycle shows that the terminal menu meets this cutoff. Apply (4) to G (subcubic means (5) charges no positive excess) and close the selected actual path. We obtain an actual cycle containing the entire prescribed path R with length in

    [ L, O(L+t+sqrt(N log(2+N))) ].                              (12)

For one prescribed edge, extend it by one adjacent edge on the witness cycle so that the deletion is of strictly smaller order; never apply the ordinary comparison at order N. More generally in arbitrary-degree H the same statement is valid with the deleted strip charge and the chosen first-over endpoint bank charge from (5). The two-bank conclusion for a very large first-over complement price holds whenever t and this initial deletion charge are small in the corresponding inequality. This is an actual physical first-qualifying-cycle accessibility bound through prescribed paths, not a claim that every angle realizes every nearby length.

A related marked-path estimate inside a proper G: take the shortest s,t path that uses a prescribed edge f, if one exists. Orient from whichever end reaches f first on this path, and let a be the length of that shorter prefix including f. Fix the prefix ending at the far endpoint of f, delete its other vertices (a sites), retain the suffix component. Its terminal suffix is a geodesic, since any shorter replacement would still use the fixed edge. Its signed excess is at most E(A_G)+a. Apply (1) again. If G is subcubic, the marked path length is O(a+E_++z+sqrt(w log(2+w))); for unbounded degree use the actual contact boundary of the deleted prefix. In particular if all marked paths are very long, their marked edge cannot occur in a very cheap physical prefix in a low-excess, bounded-defect region. This is weaker than a full marked access theorem but uses no logical decomposition.

## 6. Link with Mabel's finite high-incidence pressure test

Latest Mabel head 5391f1d contributes direct_high_pressure.md and polynomial_payment.md, written finite high-incidence extraction (not independently fully audited here). In an edge-trimmed dyadic-free graph X with low count d and all high vertices having only cubic neighbors, for parameters integers R>=M>=R_0, if no actual connected subgraph of order <=R^A has minimum degree at least two and either at most two bivalents or internal concentrated excess

    (49/100) Σ_v (deg_B(v)-M/100)_+ >= b_B,

then the incidence sum Q of all ambient vertices of degree >2M obeys Q<=C(d+n/R). The order N of a true edge-minimal one-defect H and its d<=1 fit this ambient premise (the absence of the small targets is an **extra hypothesis**, not implied by N). Her polynomial extraction likewise retains a possible small low-bivalent-fraction outcome.

In the two-ended first-over jump regime for an actual G in H, if k is small enough that 2M(k−1)<=c_0 m/2, §3 forces Q>=c_0 m/2 just from either bank (or two separate neighborhoods at low enough k). Consequently under the stated absence of all the small targets,

    m <= C'(1+N/R).                                               (13)

Equivalently if a very large early gap satisfies (6), the small-cutoff condition above and m>C'(1+N/R), one of those actual small bounded-order targets must exist in H. For example one may set R=M=floor(N^epsilon) with small fixed epsilon>0 and consider a jump with m much greater than N^{1−epsilon}, k much smaller than m/N^epsilon, and all other terms of (6) sufficiently smaller than m; then the required target has size <=N^{epsilon A}. This choice is meaningful when epsilon A<1 and epsilon<1/2. A nearly linear first-over jump at a very low cutoff would force a bounded target for suitable fixed R,M. These are genuine finite structural alternatives, not automatically contradictions: a true smallest one-defect graph may contain two-defect pieces and concentrated internal high-degree targets. The coupling is useful because it takes a gap escaping the near-bottom square-root estimate and links it to a definite physical finite pressure test, instead of treating it as an unspecified huge weighted slot.

## 7. Scope and finite controls

The new physical loss estimate uses only actual unit edges, signed escape on proper induced components, exact path extension and square-free contact geometry. It neither verifies the newly improved high-degree pressure theorem nor supplies an absolute maximum physical gap. The remaining high-scale gap problem is real: when k is comparable to the first-over length, end-strip deletion costs may already be that large. The new result removes the possibility of an arbitrarily large *early jump* unless there is a large physical order cost or substantial high-contact structure at **both** ends, and gives precise cubic and conditional degree-pressure consequences. We should keep the different gaps in distinction (logical, actual path menu, and through-advance E from Pass 667).

Independent self-authored hosted JS control: 75 small simple graph fixtures, 236 root menus (including deliberately wide-gap theta controls), 1,636 first qualifying cutoffs and 6,226 actual end-strip choices. Every central geodesic check, full translated menu inclusion, signed translation, exact low-site boundary charge, and excess-incidence bound passes. There are 177 square-free bank overlap checks including subdivision-incidence graphs achieving the k^2 overlap cap; 75 actual prescribed-path closure menus and 445 first qualifying cycle checks, 300 shortest marked-edge suffix checks, and 9,998 elementary logarithm-vs-order arithmetic checks. Eleven synthetic theta examples explicitly have a large initial gap, but also violate the low-defect/small-order regime of the desired conclusion. The arbitrary fixtures may contain dyadics; the controls check the graph operations and algebra, not the signed escape or high-incidence black boxes. No repository code executed, and no new Lean proof claimed.
