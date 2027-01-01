# Pass 702 — simultaneous real two-fans, remote patch separators, and a density-increment alternative

1 January 2027 UTC. **Erdős #64 remains OPEN.** This pass strengthens the local off-path supply of [Pass 701](Pass-701.md) by removing the need to prescribe that patches be close to the geodesic. It proves a finite alternative: a large simultaneous family of genuine independent optional detours on the geodesic, or an actual narrow separator enclosing almost all unused unit patches away from it. Iterating the alternative gives a new growth-versus-detour theorem for patch-rich, low-boundary regions. The iterative success path is a geodesic of its actual induced region; it need not be an ambient shortest path, so the final unconditional physical-radius step remains open.

## 1. Setting: real unit patches, not auxiliary shortest routes

Let H be a finite simple 2-connected graph with maximum degree at most $\Delta$. For this pass the linkage and owner estimates do not need H to be dyadic-free or minimal; the candidate supply in our application does. Let U be an actual connected induced region with $m=|U|$, $s=|\partial_H U|$ its inner boundary (sites with missing ambient incidences), and $G=H[U]$. Let P be an actual positive-length geodesic of G, with vertex set A (at least two vertices). An actual H-geodesic in U is also eligible. In particular every path below stays inside the actual induced G unless explicitly stated. Let there be t disjoint patches of size between three and a fixed K in G, each with the all-socket unit property of [Pass 700, §2](Pass-700.md#2-a-local-short-support-supply-without-a-global-degree-bound): each two distinct real external contacts admit two consecutive physical passage lengths within the patch, and each contact has at most one external incidence. High-free complete mixed-cycle supports in a cubic H qualify.

We first restrict to patches disjoint from A. If many of the original patches meet P, [Pass 701, §2](Pass-701.md#2-an-all-socket-bounded-patch-supplies-such-detours) already gives disjoint bounded optional detours on P, losing at most the two patches containing its ends; no linkage theorem is necessary for them.

Let p be the maximum count of off-P patches from which two distinct vertices per patch admit $d=2p$ jointly vertex-disjoint paths to distinct vertices of A. Choose such a family and retain its actual starts X and links. Links may initially meet other patches; this is dealt with below. The key alternative (proved in §§2–4) is, with constants depending only on $\Delta,K$:

* **Linkage branch.** If p is large, there are at least $c_K p^2/(m+p)$ mutually independent optional unit detours along P, with increments bounded by $C_K(1+m/p)$ (when $p>0$).
* **Remote branch.** There is an actual induced vertex set $R\subseteq U-A$ with true inner boundary at most $C_\Delta(p+s)$, containing at least $t-C_\Delta(p+s)$ complete patches, where t is now the off-P bank size. Its volume is at most $m-|A|$. The number of its connected components is at most $C_\Delta(p+s)$.

These are simultaneous conclusions about p and R. The dichotomy refers to how large p is relative to the patch supply; it is not a guessed choice of which side holds.

## 2. A finite two-start separator calculation

Adapt the finite part of [Mabel's simultaneous three-fan theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/patch_fans.md#the-finite-separator-calculation) to **two** starts in a 2-connected host. There is no need for its asymptotic patch-existence or 3-connectivity input, because we already have the complete physical unit patches. We spell out the finite adaptation.

For B disjoint from A put
$$
 f_X(B)=|N_G[B]\cup X|-|B|=|\partial_G^{\rm out}B|+|X-N_G[B]|.
$$
Here the boundary is the actual outside-neighbor set in G; no labeling or contraction is involved. By vertex Menger with both terminal sets allowed in a separator,
$$
               \lambda_G(X,A)=\min_{B\cap A=\varnothing} f_X(B). \tag{1}
$$
Indeed deleting the two indicated disjoint sets separates X from A. Conversely for a separator C take the union of components of $G-C$ meeting $X-C$; the two displayed sets are subsets of C. Since X was jointly linkable, the minimum is d. The function is submodular because closed neighborhoods preserve unions and satisfy $N[B\cap B']\subseteq N[B]\cap N[B']$, and cardinality of B is modular.

Let $R_0$ be the union of all sets B disjoint from A with $f_X(B)=d$. Let $R_1$ be the union of all sets of cost at most $d+1$. By submodularity and the minimum d, $f_X(R_0)=d$, so $|\partial_G^{\rm out} R_0|\le d$. The key bound is
$$
                         f_X(R_1)\le C_\Delta(d+s).              \tag{2}
$$
When d+s=0 the only admissible low-cost set is empty (since A is nonempty with at least two vertices and G has full ambient stars, so 2-connectivity applies). The argument below also handles that case.

For any admissible B, split B into distance-two components: two sites of B can be linked in this auxiliary component relation by a step of G-distance at most two, with intermediate sites unrestricted. Their closed G-neighborhoods are pairwise disjoint. Thus
$$
 f_X(B)-d=\sum_D \bigl(|\partial_G^{\rm out}D|-|X\cap N_G[D]|\bigr)
          =\sum_D(f_X(D)-d).
$$
Every summand is nonnegative by (1). If D contains no boundary (missing-star) site of U and its closed neighborhood misses X, then $|\partial_G^{\rm out}D|\ge2$. Indeed if there were at most one outside neighbor, removing it from the ambient H would separate a nonempty component within D from a surviving member of A. The open sites of D retain all ambient incidences and D misses A; the survival of an A site follows from $|A|\ge2$. This violates ambient 2-connectivity. Therefore every distance-two component of an admissible B of cost at most $d+1$ meets a boundary mark or lies within one step of X.

Let E be the sites outside $R_0\cup A$ within distance two in G of $R_0\cup X\cup\partial_H U$. Then $|E|\le C'_\Delta(d+s)$: the portion outside R0 but within distance two of it is controlled by its at most d actual outside neighbors, and the remaining two specified sets have size at most d+s. Any eligible B reaching outside R0 contains a site of E. Follow a distance-two component reaching outside R0: if it meets R0 take the first step outside; otherwise it must meet a mark or be adjacent to X by the last paragraph.

For each $e\in E$ which occurs in some eligible B, the union $B_e$ of all such B containing e has cost at most $d+1$. Every intersection containing e lies outside R0, so has cost at least $d+1$ by the definition of R0 and integrality. Submodularity proves the assertion inductively. Now $R_1=R_0\cup\bigcup_{e\in E}B_e$. Adding each $B_e$ increases the cost by at most one, since its cost is at most $d+1$ and the intersection with the existing union has cost at least d. This proves (2). In particular $|\partial_G^{\rm out}R_1|=O_\Delta(d+s)$. All sets were disjoint from A; R1 cannot contain any vertex of the original geodesic.

## 3. Most unserved patches lie behind the same remote separator

For every unselected patch W we have $\lambda_G(X\cup W,A)\le d+1$. Otherwise two new starts from W could be added while retaining all of X, contradicting maximality of p. To justify retention, use the usual integral vertex-split path flow with source arcs from X already saturated and additional arcs at W. A simple augmenting path cannot reenter the supersource, so cannot undo a used source arc at X. Two augmentations would retain all d old starts and add two distinct vertices of W. This is also the independence augmentation property of a finite linkability matroid.

Apply (1) to $X\cup W$. Some $B\cap A=\varnothing$ has
$$
        f_X(B)+|W-(N_G[B]\cup X)|\le d+1.
$$
Consequently $B\subseteq R_1$ and at most one vertex of W is outside $N_G[R_1]\cup X$. W is disjoint from X because all patches are disjoint. Since $|W|\ge3$, W must meet $N_G[R_1]$. If W misses the actual outside boundary of R1, its connectedness forces W entirely inside R1 (it has a vertex in R1, and any path from it to an exterior site would hit that boundary). Thus every unselected patch either is contained in R1 or hits its actual outside boundary. At most $|\partial_G^{\rm out}R_1|$ disjoint patches do the latter. Setting R=R1 proves the retained patch count claimed in §1.

The true inner ambient boundary of R is at most $\Delta|\partial_G^{\rm out}R|+s$. Similarly the true outside ambient boundary is at most $|\partial_G^{\rm out}R|+\Delta s$, since every edge leaving U starts at one of the s ambient boundary sites. Each connected component of R meets this outside ambient boundary, since H is connected and $R\subset U-A$ is proper. Their count is at most $\Delta|\partial_H^{\rm out}R|$; summing their actual inner boundary counts simply counts R's actual boundary (components have no mutual edges). All constants are absolute once $\Delta$ is fixed.

If $p+s=o(m)$ and the off-P patch count is linear in m, we have therefore found a set of linear volume, containing almost all those patches, with sublinear true boundary. It misses the entire actual P. It is not merely a union of separate separators paid over and over per patch.

There is also a **remoteness payment**. Let $Y=\partial_H^{\rm out}R$ and consider the retained patches inside R. Because they are disjoint and H has maximum degree $\Delta$, at most $|Y|F_\Delta(h)$ of them meet the ambient distance-h neighborhood of Y, where $F_\Delta(h)=1+\Delta\sum_{j=0}^{h-1}(\Delta-1)^j$. Every other retained patch is at actual distance more than h from A: an ambient path from inside R to A must meet Y. When the retained count is much larger than $|Y|$, h can be chosen of order $\log_{\Delta-1}(\#\text{retained}/(1+|Y|))$ for $\Delta\ge3$, losing at most half the count. This is new evidence of actual remote unit supply rather than missing arithmetic variation on P. It does not give a dyadic or an unrestricted lower bound on diameter.

## 4. Turn simultaneous links into independent optional detours

Trim each of the original $2p$ disjoint links at its first hit of A, and then at its last visit to its own patch before that hit. It begins at a real patch contact and hits neither the open patch again nor A internally. Trimming preserves distinct starts and A tips and complete vertex-disjointness.

The other-patch interference is bounded. Draw an arrow i→j when some link from selected patch i visits a different selected patch j. The indegree of j is at most $K-2$: the two distinct start sites for j are already occupied by its own links and all links are vertex-disjoint. The underlying simple graph has average degree at most $2(K-2)$ in every induced subgraph, so is $(2K-4)$-degenerate. Choose an independent subfamily of at least $p'=p/(2K-3)$ patches (round up). Their kept links touch no other retained patch and the complete physical two-link supports are mutually private. It does not matter if discarded patches are visited by these links, since they supply no independent choices.

The sum of actual lengths of all kept links is at most m, by vertex-disjointness. Write q for the integer size of the independent subfamily, so $q\ge p/(2K-3)$. For each patch join its two disjoint real connectors via the actual two consecutive prices between its true distinct starting contacts. This is a legitimate pair of P-ears, interior outside P, with consecutive costs, and no overlap with another retained ear support. If $L=\lceil2m/q\rceil$, at least q/2 such patches have combined connector cost at most L. Each pair of alternate costs is then at most
$$
                      B=L+K.
$$
Because P is a G-geodesic the shorter alternate cost p_i is at least the P-span d_i between its distinct tips, and the larger cost is at most B, so the corresponding optional increment menu is $\{0,p_i-d_i,p_i-d_i+1\}$ as in Pass 701. Each baseline span has length at most B. All tips are distinct across these ears; choosing the interval of smallest first index and discarding overlapping spans (including their endpoints) loses at most B+1 intervals per choice, since the first indices are distinct. Hence we retain at least
$$
                j\ \ge\ {q\over 2(B+1)}
                  \ \ge\ c_K {p^2\over m+p},\qquad
                B\le C_K(1+m/p) .                              \tag{3}
$$
Every alternate support and baseline span of these j optional detours is disjoint. No length penalty proportional to all selected patches is forced: the intervals are optional, with zero available in each increment menu. A genuine common path supplies every integer increment from $12B^2$ to $W-12B^2$, where $W\ge j$ is the total width, by Pass 701. The sharper one-sided interval below is available when $j\ge B-1$.

### 4a. Sharpen the average link price by the all-scale path theorem

In the true-minimum application, the two links of each patch after interference thinning lie within one actual nonbridge block of G: concatenate either patch turn with those links and the P segment between their tips, forming a real simple cycle. The links are pairwise vertex-disjoint. Thus [Mabel's all-scale disjoint path theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/all_scale_paths.md) bounds their total length by
$$
 M_* \le C m\left(\frac{1+s+2q}{m}+\frac1N\right)^\delta .
$$
There are at most s+1 low sites in G because ambient H has at most one. Decrease $0<\delta<1$ if necessary. This is a local bound, not an ambient-order substitution. We may use the smaller of m and this estimate in the preceding averaging. Since $q\asymp_K p$, if $s\le p$ and $m\le n\le2N$, we may choose
$$
            B\le C_K(1+(m/p)^{1-\delta}),\qquad
            j\ge c_K\,p^{2-\delta}/m^{1-\delta}.                  \tag{4}
$$
The constants also depend on the all-scale input. All linkage paths used for this bound are the trimmed, interference-free ones; we do not assume untrimmed links in arbitrary G lie in a block.

### 4b. Sharper arithmetic special to optional consecutive pairs

The general uneven-sumset loss of Pass 701 can be sharpened when each menu has form $\{0,a_i,a_i+1\}$. Let $B=\max_i(a_i+1)$, W the sum of the menu widths, and suppose the number j of menus is at least B−1. Choose the B−1 menus with smallest $a_i$ and use their consecutive pair choices. Their sum is the whole interval $[A,A+B-1]$, where A is the sum of those B−1 smallest lower values. For each remaining menu add just its zero or maximum: the translated intervals are overlapping or adjacent in integer coordinates because the initial width is B−1 and every translation is at most B. Inducting gives the **entire one-sided interval**
$$
                   [A,W],\qquad
               A\le {B-1\over j}(W-j)\le (B-1)^2.              \tag{5}
$$
The case B=1 starts at the singleton zero. Thus if $j\ge2B$ the attained interval has width at least W/2, **and the exact upper possible value W is retained**. Unlike general gcd-one interpolation, it is enough to have linearly many menus in B, not quadratically many, to retain a positive fraction of the actual reserve. No claim of an interval starting at zero is made. For example $B-2$ identical menus $\{0,B-1,B\}$ can retain holes; the saturation count is a sufficient criterion.

For $p\ge\beta m$ equation (3) already gives linearly many independent consecutive adjustments on the same actual geodesic, with bounded B depending on $\beta,K$. It does not require that any of the bounded mixed patches was close to P in advance. The improved arithmetic alone drops the intermediate-linkage sufficient exponent from 3/4 to 2/3: $p\gg m^{2/3}$ makes j/B large in (3). Combining it with the local all-scale estimate (4) gives the stronger threshold
$$
       \boxed{\gamma_0={2(1-\delta)\over3-2\delta}<2/3.}         \tag{6}
$$
If $s\le p$ and $p\ge m^{\gamma_0+\epsilon}$ for fixed $\epsilon>0$ and sufficiently large m, then $j/B\to\infty$. By (5) an actual independent optional-detour interval of width at least $j/2\gg m^{(2-\delta)(\gamma_0+\epsilon)-(1-\delta)}$ occurs on P. This is a polynomial fresh reserve even in the absence of linear linkage. The exponent is sufficient only; no conclusion that smaller banks give none.

For the actual BFS resonance bands of [Pass 701](Pass-701.md), this special interpolation also removes the trailing loss and reduces the absolute leading loss from $12B^2$ to $B(B-1)$. With both protected banks of total width at least $2g$, take instead
$$
 r_-=D/2-g+a,\qquad
 r_+=\left\lfloor(D-B(B-1)-1)/2\right\rfloor .
$$
Require the band nonempty, $0<g\le D/2$, and $2g\ge B(B-1)$ so the union of the two banks has at least B−1 menus. For an edge between distinct groups the fundamental cycle price L obeys $D-2g+3\le L$ and $L+B(B-1)\le D$. Its independent optional menus give every increment from A≤B(B−1) to W≥2g by (5), hence the actual D-cycle. This is the same physical tree argument with a wider forbidden band, not a weighted-distance comparison.

For contrast, if $p=o(m)$ and $s=o(m)$, §3 retains a linear bank behind a sparse common separator whenever the off-P supply was linear. These are now explicit complementary geometric possibilities.

## 5. A density-increment theorem: either a high-volume actual ball or a long patch-rich geodesic

The remote side in §3 permits a further, finite-depth iteration rather than simply reporting a separator and stopping. The following is useful as an asymptotic growth-versus-obstruction statement (no asymptotic family is claimed to exist).

Consider a sequence of 2-connected ambient graphs of fixed maximum degree $\Delta$, with actual connected induced regions U of order $m\to\infty$, $s=o(m)$, and disjoint bounded unit patches in them of density at least $\alpha>0$ (same fixed K). Fix any $0<\kappa<1/2$. Along a subsequence at least one of the following holds:

1. There are actual ambient balls $B_r(v)$ of radii $r\to\infty$ with $|B_r(v)|\ge (r+1)/(2\kappa)$.
2. There are actual connected induced subregions F of growing order, with true boundary $o(|F|)$, and geodesics P of **F** of length at least $\kappa|F|$, carrying a linear number of independent bounded optional detours as in §4, with constants depending on $\Delta,K,\alpha,\kappa$. In particular they carry an actual consecutive length interval of width a positive fraction of their geodesic length after a bounded end loss.

Proof: in the current connected region of order m and patch density $\alpha_j$, choose a diametral region-geodesic. If the intrinsic diameter is less than $\kappa m$, an ambient ball about any of its sites of radius that diameter contains the entire region. The radius tends to infinity because the maximum degree is bounded and volume tends to infinity. For large m, $m/(r+1)\ge1/(2\kappa)$, giving outcome 1. Otherwise its length is at least $\kappa m$. If a positive fraction of m patches meet it, Pass 701's direct optional detours give outcome 2. If not, pass to a subsequence on which only o(m) do. For the remaining off-path bank, if $p/m$ has positive limsup, §4 gives outcome 2. Otherwise, after restriction, $p=o(m)$.

In this last case take R from §3. It has patch count at least $(\alpha_j-o(1))m$, ambient boundary $o(m)$ and at most $(1-\kappa)m$ vertices, since the whole diametral geodesic is excluded. Hence its patch density is at least
$$
                          {\alpha_j\over 1-\kappa}-o(1).         \tag{7}
$$
The sum of its components' true boundaries is $o(m)$ and their number is $o(m)$, by §3. We may pass to **one connected component of growing order with relative boundary tending to zero** and patch density at least $\alpha_{j+1}=\alpha_j/(1-\kappa/2)$. Details: (7) is separated from $\alpha_{j+1}$ by a fixed positive gap unless this already exceeds the maximum possible density one, in which case we have a contradiction. Since patch density per component is at most one, components with density at least $\alpha_{j+1}$ must contain a positive fraction of m sites. Components of bounded order have total order $o(m)$ because their number is $o(m)$. Components with relative boundary bounded below by any positive constant also have total order $o(m)$ by summing their boundaries. Diagonal selection therefore gives a component with both growing order and relative boundary tending to zero in the desired high-density group. Every retained patch is connected and lies wholly inside one such component. This selection may reduce the ambient fraction drastically, so we do not assume the new order is comparable to the initial order.

Repeat. In the absence of outcomes 1 and 2, after a fixed number of iterations (depending only on the original positive $\alpha$ and $\kappa$), the patch density $\alpha/(1-\kappa/2)^j$ exceeds one. This is impossible. The proof avoids an invalid claim that a single component of R must contain a fixed fraction of the initial volume.

For the cubic case of the conjecture, Pass 699 and Pass 700 give the required linear complete unit patches in the appropriate low-boundary, low-cutvertex regions, so the result applies to those initial regions. No uniform expansion assumption is used at the deeper iterations: the argument retains the patch bank and low boundary directly. One may specify an arbitrarily large fixed constant in outcome 1 by choosing $\kappa$ small; this still isn't an unconditional superlinear growth rate at every radius. Outcome 2, moreover, concerns an actual induced-region geodesic, not necessarily ambient H-distance. If its endpoints have a shorter ambient route, that route must leave F at real ambient boundary vertices. This is an additional physical shortcut obstruction, not a license to insert the induced path in an ambient BFS tree. It remains to control those possible cheaper exterior excursions or exploit them as cycle-closing routes.

A useful corollary is that if all ambient balls in such a family obey a uniform linear upper bound $|B_r(v)|\le K_0'(r+1)$, choose $\kappa<1/(2K_0')$. The ball alternative is then impossible, so the long induced-geodesic optional reserve must exist. Conversely a denial of such reserves for every fixed positive proportion and every fixed increment cap forces actual balls with arbitrarily large volume-to-radius ratios along a diagonal family. This is a superlinear *existence* alternative at some roots and scales, not a universal radial envelope. It also does not imply a superlinear total order in the full graph's radius: the discovered ball could be much smaller than the entire host.

For a stronger, truly radial use of the finite theorem, take P to be an actual root-to-x BFS suffix after a fixed tree cut, and take all of U to lie in its one actual descendant group and in $B_{d_H(v,x)}(v)$. Every retained optional bank from (3) then automatically satisfies all protection conditions in Pass 701, §4, even for initially remote patches. Thus on a genuine physical radial branch we need no separate near-P premise once we have a linear two-link packing. If that packing is small, (2)–(3) instead isolate almost all those branch patches behind a single actual sparse boundary disjoint from the suffix; they cannot simply be counted as already available units on its tree path.

## 6. The return price is now paid by an interval, not by a single unit

In the linkage success case the real geodesic P (ambient or induced) of length $\ell$ has an independent optional-increment interval $[H_0,W-H_0]$ as above. Any genuine exterior path Q returning between the two ends, avoiding all of P's open vertices and all retained alternate supports there, has a price r. Every integer in
$$
                     [\ell+r+H_0,\ \ell+r+W-H_0]                \tag{8}
$$
is a true simple cycle length. Accordingly every possible such physical return price must avoid, for every dyadic D, the whole integer interval
$$
                       [D-\ell-W+H_0,\ D-\ell-H_0].             \tag{9}
$$
When W is linear this is a linear forbidden return interval for each relevant scale. We did not prove a compatible return with one of these prices exists. In particular a return that visits an alternate support cannot silently be used with that support's unit choice. The next step is to retain enough private reserve while closing actual exterior excursions, or transfer the successful induced-region geodesic to an actual BFS branch without losing its optional-detour banks. If, instead, the remote separator is reached, exploit its actual sparse boundary using the preceding radial volume and cutvertex theorems. This keeps separate the two central obstructions.

## 7. Reproducibility and status

[Finite geometry and linkage controls](check_pass_702.js), [receipt](check_pass_702.txt) check the finite min-separator identity, the near-minimum union and remote containment, actual two-link flows, patch interference and independent detour realizations. The graphs used may have forbidden cycles. These controls check finite linkage/accounting geometry and the one-sided optional-menu interval, not the analytic unit supply input, minimum-order comparisons or an exhaustive proof. The density-increment argument is written, not Lean certified.

Mabel's latest checked head is [4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/commit/4f1a319211d98f46e67c367a7af6d2ab3ade29e9), five joint radius-six patterns remain open. Clarence and Eastern unchanged. No unrestricted fixed-k growth, radius-seven exclusion, hard order ceiling or solution.
