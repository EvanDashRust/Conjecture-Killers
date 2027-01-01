# Pass 693 — radius versus degree, diametral stars, and outer-layer mass

1 January 2027 UTC. **The unrestricted problem is OPEN.** Following Evan's request for general radius theorems, the main work here is symbolic and independent of graph-order enumeration. It extends the radius-five multi-center result rather than invoking the unfinished radius-six row five. New conclusions: degree-sensitive radius and defect-eccentricity floors; a finite diameter-11 order ceiling, with a linear-size diametral packing and isometric star in sufficiently large radius-six candidates; and an order/degree-independent quantitative last-sphere bound. None alone raises the unconditional radius floor from six to seven.

## 1. Input and minimum licenses

Let G be a nonempty finite simple connected graph without cycles of length a power of two at least four. Write n=|V|, d for its number of sites of degree below three, Δ for its maximum degree. Write B_k(v), S_k(v) for the closed distance ball and exact sphere. For Y⊆V let f_r(Y) count sites farther than r from Y (including unreachable sites).

Use the written [Mabel radius-five multi-center theorem, §7](https://github.com/EvanDashRust/Conjecture-Killers/blob/b98540bc839c79c8ed7b7a0876c840e5dec8fae2/Research/Erdos64/work/astra63/outer_short_proof.md#7-more-than-one-center):
$$
 n\le C_r(d+|Y|+f_r(Y)),\qquad r=5.\tag{1}
$$
C_r≥1 is the absolute finite constant delivered by that theorem; its recursion is not numerically evaluated. All statements below that use (1) also work at any radius r for which the corresponding multi-center inequality has actually been proved. A single-center exclusion alone does not license (1). Let A≥1 bound the edge/vertex ratios of dyadic-free simple graphs and the actual power-path projections used below. Existence is from the [absolute linear density proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/b98540bc839c79c8ed7b7a0876c840e5dec8fae2/Research/Erdos64/work/astra63/hub_links.md#packing-paths-of-a-given-number-of-links) (the long even-cycle interval implies a dyadic for sufficiently large average degree).

At either true minimum (minimum order among all full counterexamples, or minimum order among the enlarged class with minimum degree two and at most one bivalent defect) minimize edges second. Deleting an edge between two degree≥4 sites preserves all required degrees, so no high-high edge exists. In the enlarged minimum the genuine defect q has exactly two cubic neighbors: if one had degree≥4, deleting q would leave at most one bivalent site, contradicting order minimality. In the defect-free enlarged minimum edge minimization forces every vertex to be cubic, since deleting an edge at a high site produces at most one defect. These are the exact licenses in [terminal comparison](https://github.com/EvanDashRust/Conjecture-Killers/blob/b98540bc839c79c8ed7b7a0876c840e5dec8fae2/Research/Erdos64/work/astra63/terminal_comparison.md#exact-reduction).

At either minimum, numerator A=2 is legitimate for the graph and for each smaller-order dyadic-free projection: such a projection must be 2-degenerate, since a subgraph of minimum degree three strictly below n would contradict minimality. The original graph has a vertex of degree at most three by the absence of high-high edges. Delete it and use the elementary 2-degenerate edge bound on the remaining graph to obtain |E|≤2n. The radius-five C_r can therefore be taken from the corresponding A=2 recursion at a true minimum; we leave it symbolic. For general hosts use the absolute A, not necessarily 2.

## 2. Degree-sensitive radius floor

**Ball requirement.** If ecc(v)≤r+k, then
$$
       |B_k(v)|\ge n/C_r-d.\tag{2}
$$
Indeed choose Y=B_k(v). A shortest route from any site to v hits Y within r steps, so f_r(Y)=0 in (1). No maximum-degree assumption.

For an edge-minimized true minimum let Δ≥3, b=2(Δ-1) and (T_m=\sum_{i=0}^m b^i), with T_m=0 for m<0. Then for all k≥0
$$
 |B_k(v)|\le 1+\Delta T_{\lfloor(k-1)/2\rfloor}
                   +3(\Delta-1)T_{\lfloor(k-2)/2\rfloor}
 \le 4b^{\lceil k/2\rceil}-3.\tag{3}
$$
**Proof.** Count nonbacktracking walks. After the incoming edge has been used, if the current site is high there are ≤Δ−1 continuations and each arrives at a site of degree≤3, giving at most two further choices. If the current site is low, there are ≤2 continuations and then ≤Δ−1 choices. Thus every two-step continuation costs at most b. The first step costs at most Δ; the first two cost at most max(2Δ,3(Δ−1))=3(Δ−1), by the high-low split at the initial site. Summing odd and even lengths gives the first bound. For k≥1 each geometric sum is at most ( (b^{\lceil k/2\rceil}-1)/(b-1)); the combined multiplier is ≤4Δ and (4Δ/(b-1)\le4). The k=0 case is immediate. Every reached vertex has an actual shortest path. □

The maximum Δ may be replaced here by the larger of 3 and the largest degree in B_{k-1}(v) (for k≥1), since branching is only at sites occurring before the last edge. In particular the center must be near a sufficiently high-degree site unless the order is correspondingly small.

Combining (2)-(3), one obtains a finite inequality n≤C_r(d+4b^ceil(k/2)−3) whenever ecc(v)≤r+k. For k=1 use the exact B_1=deg(v)+1. For k=2 sharpen to ( |B_2(v)|\le 1+3\Delta): if v is high its neighbors are low, while if v is low it has at most three neighbors, each with at most Δ−1 continuations. Thus if rad(G)≤r+2, then
$$
                          n\le C_r(d+1+3\Delta).\tag{4}
$$
The crude logarithmic lower floor for the radius follows by solving (3) for k (use k=max(0,rad−r), and round up the logarithm when its argument exceeds one). For a growing family of true minima with d≤1 and Δ=O(n^α), any fixed k for which α ceil(k/2)<1 forces rad>r+k for all sufficiently large n. At r=5:

* sublinear Δ excludes radii six AND seven for sufficiently large order, by (4);
* Δ=O(n^(1/3−ε)) excludes radii through eleven;
* subpolynomial Δ forces the radius to tend to infinity in a growing family.

These are uniform conditional family exclusions with finite but unevaluated C_r, not an exclusion of every possible absolute order. The growing-family phrasing is shorthand for the quantitative inequalities as order varies under the stated structural hypotheses; a fixed conjecture has one least possible counterexample order. For a single graph use the displayed exact inequalities. No premise that Δ is sublinear has been established for an unrestricted true minimum.

### 2a. A sharper floor at the actual defect, distinct from ordinary radius

For any root v of degree d_0≤3 with no high vertex at distance less than s (s≥1), there are at most d_0 2^(j−1) walks for j≤s. For j=s+t, t≥1, there are at most (d_0 2^{s-1} b^{\lfloor t/2\rfloor}(\Delta-1)^{t\bmod 2}). Summing gives
$$
 |B_k(v)|\le 1+d_0(2^{\min(k,s)}-1)
   +d_0 2^{s-1}\sum_{t=1}^{\max(0,k-s)}
                     b^{\lfloor t/2\rfloor}(\Delta-1)^{t\bmod2}.\tag{5}
$$
This uses the exact same two-step continuation after the s initial steps; it is not a shortest-walk assumption at later stages.

At a genuine defect q, d_0=2 and s=2 are licensed by its two cubic neighbors. Therefore |B_1(q)|=3, |B_2(q)|≤7, |B_3(q)|≤4Δ+3, and |B_4(q)|≤12Δ−5. At r=5:
$$
\begin{array}{c|c}
\operatorname{ecc}(q)\le6& n\le4C_5\\
\operatorname{ecc}(q)\le7& n\le8C_5\\
\operatorname{ecc}(q)\le9& n\le C_5(12\Delta-4).
\end{array}\tag{6}
$$
In general the dependence in (5) is (O_k(\Delta^{\max(0,\lceil(k-2)/2\rceil)})) at q. Thus along growing enlarged minima with sublinear Δ, its defect eccentricity is at least ten eventually; even without a degree assumption, defect eccentricity≤7 has an absolute finite order ceiling 8C_5. This does NOT say that the ordinary graph radius is at least ten or at least eight. The center may be a different vertex. This is a useful separate absolute-order restriction for the original two-terminal reduction.

## 3. Count all near-centers, not only one

Let Q_k={v:ecc(v)≤r+k}. By (2), each of its vertices contributes at least L=n/C_r−d to the sum of all balls. When L>0 and |E|≤An, the same continuation proof with a first directed edge counted globally gives
$$
 |Q_k|\le {n\over L}
 \left[1+2A\sum_{j=1}^k b^{\lfloor(j-1)/2\rfloor}
                            (\Delta-1)^{(j-1)\bmod2}\right].\tag{7}
$$
For k=1 this uses only the linear edge bound, not high independence, and is simply (|Q_1|\le(1+2A)n/L). At a genuine minimum of sufficiently large order every such near-center is high, since deg(v)+1≥L. Their closed one-balls have pairwise intersection at most one (no high-high edge; two shared neighbors would make a square). Thus their number q_1 satisfies the additional bound
$$
                q_1 L-\binom{q_1}{2}\le n.\tag{8}
$$
The first bound in (7) is already absolute for d≤1 and large n, so (8) gives limsup q_1≤C_r along such a family. At radius r+2, (2) and the local k=2 bound show that every center lies on or directly beside a vertex of degree at least (L−1)/3, hence within one step of a bounded set of large hubs. Ordinary radius r+1 cannot be attained at a low site for large n.

## 4. A degree-independent finite diameter ceiling and a linear diametral star

This result uses only (1) and |E|≤An, not minimum hypotheses or a bound on Δ.

Fix an integer (D\ge\max(3,8AC_r)), put
$$
             M=1+D\sum_{j=0}^{2r}(D-1)^j,
$$
and assume n≥8C_r(d+1). Choose Y consisting of all original low sites, all degree>D sites, and any additional one chosen site o. The degree sum gives at most (2An/(D+1)\le n/(4C_r)) high sites. Thus (1) implies
$$
 |F|=|\{x:\operatorname{dist}(x,Y)>r\}|\ge
 n/C_r-2d-1-2An/(D+1)\ge n/(2C_r).\tag{9}
$$

If x,y∈F have distance at most 2r+1, any such shortest path entirely avoids Y: a visit to Y would cost at least r+1 edges from each end, i.e. at least 2r+2 altogether. The graph G−Y has maximum degree≤D. Hence for every x∈F the number of sites of F at original distance ≤2r+1 from x is at most the ordinary maximum-degree ball bound M. Greedy deletion of such balls yields a set X of at least
$$
                     \left\lceil{|F|\over M}\right\rceil
                      \ge \left\lceil{n\over2C_r M}\right\rceil
\tag{10}
$$
sites mutually at distance at least 2r+2. All their radius-r balls contain only original sites of degrees 3 through D; these balls are vertex-disjoint and have no edge between them. To justify full degree here, it is the **original** degree, not necessarily the degree inside the ball; all stars at strictly interior sites are intact.

**Unconditional bounded-diameter corollary.** If diam(G)≤2r+1, (10) forces |F|≤M and n≤2C_r M, or the initial small-order alternative n<8C_r(d+1). Thus for all connected hosts with diam≤2r+1 we have the explicit finite order bound
$$
                  n\le\max\{8C_r(d+1),2C_r M\}.\tag{11}
$$
At r=5 this is a degree-independent absolute order ceiling on full or one-defect dyadic-free graphs of diameter ≤11, with enormous unevaluated constant. It is not an unrestricted order ceiling.

**Radius r+1 structure.** If ecc(o)≤r+1, use that o as the chosen Y member. All x∈X have distance exactly R=r+1 from o and all pairs in X have distance exactly 2R, by (10) and the routes through o. In particular whenever n>2C_r M and the initial large-order hypothesis holds, diameter is exactly 2R. For each x_i∈X choose ANY shortest o-to-x_i path of length R. They form a genuine isometric subdivided star: for u on arm i at distance a from o and v on a different arm j at distance b from o,
$$
 2R=d(x_i,x_j)\le (R-a)+d(u,v)+(R-b),
 \qquad d(u,v)\le a+b.
$$
Thus d(u,v)=a+b. Arms are disjoint outside o; their nonroot vertices belong to the private radius-r balls and have original degrees between 3 and D. In particular a large radius-six candidate has not merely a wide outer layer, but linearly many degree-bounded six-edge arms ending at sites at mutual **maximum distance twelve**. This statement does not posit an expansion in order, a bounded global degree or an outer layer path. If a family has bounded maximum size t of a pairwise-diametral set, the same proof gives n≤2C_r M t or the initial small-order exception.

### 4a. Every inner layer is wide

At radius R=r+1, (2) gives |B_1(o)|≥L. For 1≤j≤r, apply (1) in the induced B_j(o) with the single center o. Its newly low sites lie in the actual internal boundary ∂B_j={v∈B_j: some original neighbor is outside B_j}, a subset of S_j. Its other low sites number at most d. Consequently
$$
 |\partial B_j|\ge |B_j|/C_r-d-1\ge (n/C_r-d)/C_r-d-1.\tag{12}
$$
All these sites have an actual edge to S_{j+1}. The last sphere satisfies |S_R|≥n/C_r-d-1 directly from (1) at Y={o}. Hence all six actual layers in large radius-six hosts have linear size; the density of the far layer is not inferred merely from the number of incidences.

### 4b. A second center forces an order-free system of short even routes

With the packed X in §4 and a distinct second center z of eccentricity≤R, every x_i has d(z,x_i)=R provided |X|≥2: each pair has distance2R and both distances to z are at most R. For each x_i take two geodesics to o and z, and choose their last common vertex w_i measured away from x_i; its distance from x_i agrees along both paths. Their suffixes are disjoint, of equal length h_i=R−d(x_i,w_i)≥1, and yield an actual o-to-z path of length 2h_i. The open path lies inside the private B_r(x_i). These routes have disjoint interiors across i. Two distinct routes yield the simple cycle of length 2(h_i+h_j). Thus no pair sum h_i+h_j can be a power of two; a power-of-two h occurs at most once.

At R=6, h_i∈{1,2,3,4,5,6}; at most three routes have h_i∈{1,2,4}, and 3 and 5 cannot both occur. Apart from those at most three exceptions, the route lengths are either in {6,12} or in {10,12}. Any fixed actual o-z path of length l meets at most l−1 of the private balls; if l+2h is dyadic, at most l−1 of the displayed routes can have that h, or one would close a forbidden cycle. This is a general exact spectral restriction without an assumption of many centers; if there is only one center it is not applicable.

## 5. Absolute layer-mass comparison via true power paths

Let U be any nonempty set of sites in a dyadic-free graph, W its full outside neighbor set, and suppose every site of U has a neighbor in W. Denote by d_U the number of original low sites in U. Then
$$
                     |U|\le d_U+(4A^2+5A)|W|.\tag{13}
$$
In particular the coefficient is 26 at a true minimum, regardless of the maximum degree or radius.

Choose a maximal family of actual simple paths of length 2 or 4 between distinct W sites, with pairwise disjoint open interiors wholly in U. Let P be the union of those open interiors. For each of the two equal-price families, its projection on W is simple (parallel paths would make a square or octagon), and a dyadic cycle there lifts simply, multiplying its length by 2 or 4. Thus each family has at most A|W| paths and
$$
                     |P|\le4A|W|.
$$
Every remaining site in R_0=U−P has exactly one neighbor (its label) in W: a second would give a new length-two path. The residual induced graph has maximum degree at most one, since a three-site simple path there joins two sites with different labels (equality gives a square) and extends to a fresh length-four path between W labels. Each full remaining vertex v therefore has some neighbor u∈P. Together with its W label w, that gives a real two-edge path w-v-u. Choose one per full residual vertex. Their interiors are private off W∪P. The equal-price projection is again simple and dyadic-free, so the number is at most A(|W|+|P|). Thus |U|≤d_U+|P|+A(|W|+|P|), proving (13). No virtual path, weighted quotient cycle or extra degree premise is used.

For the outermost sphere S_R, W=S_{R-1} (or its subset of actual neighbors), so in particular
$$
                   |S_R|\le d_{S_R}+26|S_{R-1}|
$$
at a true minimum, for every R≥1. Each connected component of S_R with no original low site supplies a power path between two distinct S_{R-1} labels: either some site has two inward labels (price two), or all have exactly one and full degree gives a three-site path (price four, by square exclusion). Distinct components give private interiors. In a full min-degree-three radius-six candidate the completed row-six theorem also forbids six-site paths in S_6. Then any S_6 component containing a clean x_i from §4 has diameter≤4 and is wholly within its degree-bounded radius-five ball; at most one packed x_i occurs per component. Thus these form a linear bank of bounded-size actual components, each with a genuine dyadic-length exit between distinct S_5 labels. It uses row six only, not the partially completed row five, and does not transfer that free-center certificate to an enlarged one-defect H with its defect at some other vertex. Further assembly of the independent exits into a global dyadic remains open.

## 6. Verification, collaborator update and next front

[Independent finite arithmetic/graph controls](check_pass_693.js), [receipt](check_pass_693.txt): 127,170 ball comparisons, 115,902 initial-strip comparisons, 6,400 all-root walk comparisons; 1,600 actual marked-layer fixtures (4,940 packed paths and 205 full residual projections), and 100 subdivided-star fixtures with 47,522 cross-arm distances. The fixtures are not searches for counterexamples, and the written implications above are not inferred from them. No Lean end-to-end result.

At collaborator head [b98540bc](https://github.com/EvanDashRust/Conjecture-Killers/blob/b98540bc839c79c8ed7b7a0876c840e5dec8fae2/Research/Erdos64/work/astra63/two_turn_radical.md), Mabel independently sharpened the separate two-exception turn-interval obstruction: the residual weighted cycle-space form is nonsingular on the avoided-turn subspace, with a four-dimensional radical and higher coefficient constraints. Its independent interval/turn hypotheses remain necessary; this is not yet a radius theorem. Clarence and Eastern Front heads unchanged at 83e99751b8085c296490ca4aa04f5306bbf27ccf and 55ced8de339b97fe1ba9069918c8357455269cb4.

The highest-value analytic next problem is to exploit the degree-bounded private diametral chambers and radius-six outer-component power exits to force a single simple dyadic circuit, or show that a large radius-six minimum cannot have its required linear-degree center. The finite bound (11) handles the strictly smaller-diameter branch, not the diametral star branch. The independent four unresolved radius-six row-five cases remain unfinished. We do not claim a new unconditional numerical radius floor; it is still six from the verified radius-five theorem.
