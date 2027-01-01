# Pass 718 — linear exterior expansion from disjoint power-length routes

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 717](Pass-717.md) synchronized a receiver price gap with an induced physical exchange cycle and obtained a square-root lower bound on distinct off-cycle neighbors. We strengthen that bound to **linear**, by projecting disjoint real four-edge routes and applying minimality to the resulting strictly smaller dyadic-free graph. More generally, we prove a genuine **absolute one-step multiplicative expansion theorem for every proper induced region of sufficiently low internal density**, without a maximum ambient degree assumption. In particular every induced maximum-degree-two region has fixed expansion. For arbitrary ordinary radial balls this gives a structural obstruction: any sustained failure of expansion requires a substantial internal edge density and many genuine internal high-degree sites. We are not asserting that arbitrary balls meet the sufficient density condition.

## 1. A general real projection bound for equal power-length routes

Let H be a true order minimum in either the unrestricted or the one-defect class of dyadic-free graphs, with the associated degree requirements. In particular no strictly smaller graph of minimum degree three can be dyadic-free. The original one-defect minimum may have one bivalent vertex; otherwise every site has degree at least three. In either case H is connected by minimality. For the local expansion results below we use its true 2-connectivity only where the earlier receiver-cycle construction requires it; connectedness suffices for the following projection lemma.

Take a nonempty actual set U and a collection of physical routes of common length \(2^j\), \(j\ge1\), with labels at their ends outside U, and all their open interiors in U, pairwise vertex-disjoint. Require routes to be simple except that for j≥2 a same-label route would itself be a simple cycle; for j=1 choose two distinct actual neighbors of the internal site. A same-label route of length at least four is forbidden by dyadic avoidance. Two routes with the same unordered distinct labels would combine into an actual simple cycle of length \(2^{j+1}\), since their open interiors are disjoint; this too is forbidden. Thus their endpoint pairs define a **simple graph** on the actual chosen exterior labels. Every simple cycle of length D≥4 which is a power of two in that graph lifts to an actual simple cycle of length \(2^jD\) in H, because its labels are distinct and the constituent real open routes are private and avoid all labels. The projected graph is therefore dyadic-free.

It has fewer vertices than H (its label set avoids U). It must be 2-degenerate: any nonempty subgraph of minimum degree three would be a strictly smaller full counterexample, also admissible in the enlarged one-defect class. Thus, writing q for the number of routes and \(b=|\partial U|=|N_H(U)\setminus U|\) when the labels are actual neighbors of U,
$$
                 \boxed{q\le2\,|\{\text{chosen exterior labels}\}|
                                      \le2b.}                  \tag{1}
$$
For the final inequality require that the route ends are attached directly to U, as they will be below. In a general choice of exterior label set X, the same proof simply yields q≤2|X|. This is the power-path projection mechanism; we use only equal power lengths within each projected bank, actual disjoint interiors, and simplicity of the lifted cycles. Mixed route lengths are not admitted by this argument. We permit different choices of routes in different tests; they need not be simultaneously realizable between tests.

It is useful also to formulate a **service-path** version. Suppose some sites of a set A have chosen physical length-\(2^j\) service paths to labels X outside A, with pairwise disjoint open interiors avoiding A and X. Take vertex-disjoint actual paths inside A of common length \(2^k-2^{j+1}\ge1\), with endpoints at the served sites and with k>j+1. The two service paths at the ends and the chosen interior path give a real length-\(2^k\) route between labels or a forbidden cycle if its labels coincide. The interiors of all such composite routes are private. Thus there are at most \(2|X|\) such paths. This observation is useful when a newly created attachment costs two edges rather than one: e.g. length-two services can be joined through actual four-edge paths to get length eight, not through arbitrary two-edge paths (which would give six). It is an exact power-length recipe, not a justification for weighted quotient cycle lifting.

## 2. Linear off-cycle volume, including the remote gap cycle

Let C be any actual induced (chordless) cycle of length L in H. Each ordinary vertex of C has at least one real neighbor outside C, because exactly two of its incident edges remain in the induced cycle graph. Choose \(\lfloor L/3\rfloor\) vertex-disjoint forward two-edge arcs, dropping at most one triple to avoid the original defect at an endpoint. For each arc choose one outside neighbor at each end. With the two incident edges this is a length-four physical route with its three internal vertices in C. By (1), with \(U=V(C)\),
$$
       \boxed{|N_H(C)\setminus V(C)|\ge
                       \tfrac12(\lfloor L/3\rfloor-1)
                                    \ge L/6-1 .}               \tag{2}
$$
This is stronger than the square-root label count of Pass 717; it uses all dyadic exclusions through the smaller projected graph, not just the absence of squares and octagons. Reusing the same endpoint label pair would already create an actual octagon, and a repeated label within one route would give an actual square. The projected graph need not have minimum degree three itself; the conclusion is the stronger 2-degenerate edge count, applied to every subgraph. No bounded degree assumption on outside neighbors is involved. In particular a completed induced cycle acquires a constant fraction of distinct new adjacent vertices (at least \(L/12\) for L≥12). A longest cycle need not be chordless, so this conclusion cannot be applied to every arbitrary cycle without examining its chords or exterior incidence.

Apply this to the same induced gap-exchange cycle \(C_*\) from Pass 717. In that pass, for the actual near-full collar j, both j and j+1 were chosen with low actual cut counts, and \(|V(C_*)\setminus B_{j+1}|\ge c\ell_*\) where \(\ell_*=|C_*|\ge c R^{1-\epsilon}\). The number of runs of the cycle outside \(B_{j+1}\) is at most the actual cut-edge count there (or one cyclic run if entirely outside), which is \(O(m/R^\theta)=o(\ell_*)\) for the chosen \(\theta\). Within these runs take disjoint triples; the total count is at least one third their vertex total minus twice their run count and the one possible lost defect triple. All their endpoints have actual depth at least j+2 from the original root. Their selected off-cycle neighbors therefore have depth ≥j+1 and are **outside \(B_j\)**. Equation (1) applies to this private four-edge bank. We obtain
$$
       \boxed{|(N_H(C_*)\setminus V(C_*))\setminus B_j|
                    \ge c'\ell_*\ge c'' R^{1-\epsilon}.}       \tag{3}
$$
These sites are distinct, outside the actual induced exchange cycle and outside the near-full radial ball. They are a **linear new outer vertex obligation** in addition to the remote cycle portion itself. The \(B_R-B_j\) margin may still contain some or all of them; we do not count that margin as already outside B_R. Also nothing says these new vertices themselves form an induced cycle or a sparse region with comparable boundary; applying (2) again to an arbitrary union would not be valid. The challenge of renewed expansion remains.

## 3. A fixed-factor law for every proper induced maximum-degree-two region

Let U be any nonempty proper actual vertex set, \(u=|U|\), \(b=|\partial U|\), whose induced graph has maximum degree at most two. Its components are genuine paths, cycles, and isolated sites. Split them into those of order ≥3 and the small components of order one or two, with total orders \(u_{\rm long},u_{\rm small}\).

In every long component choose disjoint successive triples along its path or cycle. For a component of order L≥3, \(\lfloor L/3\rfloor\ge L/5\). Each ordinary triple end has at least one true neighbor outside U by its internal degree≤2; all internal triple sites are distinct across components. Skip at most one triple for the original defect. As in §2, project the 4-edge routes to labels in \(\partial U\). Then (1) gives \(u_{\rm long}/5-1\le2b\), i.e.
$$
                              u_{\rm long}\le10b+5.
$$
Every ordinary vertex in a small component has internal degree at most one, hence at least two different true neighbors outside U. Independently apply (1) with **length two** routes through these vertices (one vertex per route), except the possible defect. Thus \(u_{\rm small}\le2b+1\). The two projection tests are separate, not a graph mixing length-two and length-four routes. Add to get \(u\le12b+6\). For \(u\ge12\) this implies \(b\ge u/24\); for \(1\le u<12\), connectedness of H and properness imply \(b\ge1\ge u/24\). Hence
$$
 \boxed{\displaystyle |N_H[U]|\ge (1+1/24)|U|
           \quad\text{whenever }\Delta(H[U])\le2,\ 0<|U|<n.}   \tag{4}
$$
Here \(N_H[U]\) is the real closed one-step neighborhood. This is one of the desired **fixed-layer factors** but with an explicitly restricted hypothesis. It applies to an arbitrary union of induced paths/cycles and small components with no omitted internal edges; it cannot be invoked for a root ball whose induced graph already has higher internal degree. In the particular cycle case the separate constant from (2) is better.

## 4. A stronger density-versus-boundary law, without a bound on internal maximum degree

We can substantially weaken the condition in (4). Again let U be arbitrary nonempty and proper, \(u=|U|,\ b=|\partial U|\). Partition its actual induced vertices according to internal degree:
$$
       L=\{x\in U:d_U(x)\le1\},\quad T=\{x:d_U(x)=2\},\quad
                        Y=\{x:d_U(x)\ge3\}.
$$
Use l,t,y for their cardinalities. Write
$$
     X=\sum_{x\in Y}(d_U(x)-2),\qquad
                   D=\sum_{x\in L}(2-d_U(x)).
$$
Then \(y\le X,\ D\le2l\), and \(e_H(U)=u+(X-D)/2\).

### Step one: low sites and long components of T

Every ordinary L site has at least two outside-U neighbors; applying (1) with length-two routes through different L sites gives
$$
                               l\le2b+1.                        \tag{5}
$$
The actual graph \(H[T]\) has maximum degree at most two. Divide its components into those with at least three vertices (total \(t_\ell\)) and those with one or two (\(t_s\)). For the long ones, choose disjoint length-two triples and outside-U neighbors at their ends, using \(d_U(x)=2\) and the full original degree except for the defect. The projection with power four yields
$$
                              t_\ell\le10b+5.                   \tag{6}
$$
The selected outside labels are in \(\partial U\), not merely outside T.

### Step two: a second projection for the small T components

Every ordinary vertex a of a one- or two-vertex component of \(H[T]\) has at least one neighbor in \(L\cup Y\), because its actual internal degree in U is two but at most one is in T. It also has a neighbor in \(B=\partial U\), because its original degree is at least three. Choose one of each, say x in B and y_a in \(L\cup Y\), and take the real length-two path \(x,a,y_a\). For all the nondefect small-component T sites these paths have pairwise private interiors, and their label sets are disjoint from T. Their unordered endpoint pairs cannot repeat (otherwise a square). They form a simple **bipartite** projected graph J on \(B\) and \(L\cup Y\), with at least \(t_s-1\) edges. As above J is itself dyadic-free and 2-degenerate.

Let \(Y'\subseteq L\cup Y\) consist of the right-side projected vertices of degree at least two in J. At each of them choose two distinct neighbors in B and concatenate those two length-two real paths via that right-side vertex. This is a physical length-four route between the distinct B labels, with three internal sites (two T interiors and the chosen right-side vertex). For different right-side vertices all these internal sites are distinct, since each original T site produced exactly one J edge whose right endpoint is unique. All avoid B. Applying (1) directly to this second bank gives
$$
                              |Y'|\le2b.                        \tag{7}
$$
The actual induced subgraph of the **first** projected graph on \(B\cup Y'\) is still 2-degenerate, so its number of edges is at most \(2(b+|Y'|)\). Every remaining right-side label contributes at most one projected edge. Consequently
$$
 \begin{split}
 t_s-1
     &\le e(J)\le (l+y-|Y'|)+2(b+|Y'|)\\
     &\le l+y+4b.
 \end{split}                                                   \tag{8}
$$
This is a real two-stage projection, both with power-length lifts. The second stage uses pairs of true length-two paths with private interiors, **not** edges of J as if they were one physical edge. A single high-degree right-side vertex can receive many original T paths, but (7) and the first-projection edge count together prevent hiding a large supply of T sites in a small number of such labels.

### Step three: density price for suppressing the outside vertex count

Now
$$
 \begin{split}
       u&=l+y+t_\ell+t_s\\
        &\le 2l+2y+14b+6\\
        &\le 2X+18b+8,
 \end{split}
$$
using (5), (6), (8), and \(y\le X\). Thus \(X\ge u/2-9b-4\), and \(D\le2l\le4b+2\). Substituting into the actual edge identity yields
$$
                 e_H(U)
                \ge {5\over4}u-{13\over2}b-3
                \ge {5\over4}u-7b-3 .                         \tag{9}
$$
This is a **general actual density–boundary inequality**, valid for any proper induced vertex set in the true minimum, regardless of unbounded internal or exterior degree. It is stronger than the elementary one-stage estimate one would get by bounding small T components merely by the degrees of internal high vertices. It is also not a claim that every induced ball has density near 5/4.

For any fixed \(\alpha>0\), suppose
$$
                        e_H(U)\le(5/4-\alpha)u .
$$
Then (9) gives \(7b\ge\alpha u-3\). If \(\alpha u\ge6\), \(b\ge\alpha u/14\); if \(\alpha u<6\), connectedness and properness give \(b\ge1>\alpha u/6\). Hence in every such case,
$$
 \boxed{\displaystyle |N_H[U]|\ge(1+\alpha/14)|U|
                       \quad\text{if }e_H(U)/|U|\le5/4-\alpha.}   \tag{10}
$$
The constants here are elementary; the conclusion needs no unevaluated signed-price constants, only the minimum comparison and projection. In particular it is an absolute expansion factor for any family of induced regions having a fixed internal edge-density gap below 5/4. It includes forests and many low-density graphs not covered by maximum internal degree two. We have not established that all balls, or all hypothetical minimal counterexamples, satisfy that density gap.

## 5. Consequence for true radial growth and its obstruction

For \(U=B_r(v)\) before eccentricity, \(\partial U=S_{r+1}(v)\) is exactly the next ordinary layer, no virtual geometry. If its induced density repeatedly stays below \(5/4-\alpha\) on k successive completed balls, iteration of (10) gives
$$
                        |B_{r+k}(v)|
                     \ge(1+\alpha/14)^k |B_r(v)|.
$$
This is an actual conditional geometric rate and uses a count of fresh physical vertices on each step. Conversely, whenever a true ball grows by at most a fraction \(\rho\) into its next sphere, (9) forces
$$
                 e_H(B_r)/|B_r|\ge
                           5/4-7\rho-3/|B_r|.                 \tag{11}
$$
Also (5)–(8) identify where the slow-expansion obstruction resides: the sites with internal degree≤1 and long components of internal-degree-two sites have only \(O(b)\) volume; small components of internal-degree-two sites can mostly be charged to **distinct** remaining internal high-degree sites, while sites with two such service incidences are at most \(2b\). This is a stronger structural statement than "few boundary edges" and survived unbounded physical degrees. A slow ball must support a substantial degree≥3 internal core; minimum order still makes every proper induced subset 2-degenerate, so this is not itself a full higher-minimum-degree subgraph. In particular a dense but 2-degenerate ball is not excluded by the present proof.

This suggests an iterative use of the physical length-two services from the small T components to the internal high sites. When a high site has only one such service to the exterior, and adjacent similarly served sites form longer clean internal paths, one can join equal-power services with the appropriate actual path length as in §1 to create a new power-four or power-eight projection. Such an iteration would need to preserve private service interiors across all selected core paths and bound the unserved internal high sites. No assumption that all internal high sites have such services, or that the induced degree becomes at most two after the first projection, has been made here.

## 6. Verification and current frontier

[Deterministic controls](check_pass_718.js), [receipt](check_pass_718.txt) verify physical projection lifts for route lengths \(2,4,8,16\), equal-label and repeated-pair cycle witnesses, disjoint triple counting and the degree/density algebra. The geometry fixtures are generic and may contain dyadic cycles; in particular they are not candidate minima and their projection edge counts are not assumed to hold. The bound (1) is a proof from the true smaller-order comparison, not a statistical observation. The arithmetic controls for the density law test the conditional inequalities; a separate direct proof of them is given above. No end-to-end Lean verification has been supplied.

The induced exchange cycle now owes a **linear** number of actual off-cycle outer neighbors, and there is a genuine fixed one-layer expansion theorem for sparse induced regions, with a quantitative density obstruction when a ball fails to expand. It does not yet establish an absolute k,ε for every ball of the hypothetical minimum. The numerical radius floor remains at least six, the five p5 arrangements remain open, and neither an unrestricted vertex/circumference ceiling nor a solution has been obtained.
