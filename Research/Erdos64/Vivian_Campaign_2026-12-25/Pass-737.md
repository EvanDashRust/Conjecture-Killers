# Pass 737 — general one-layer expansion or short-cycle support

1 January 2027 UTC. **Erdős #64 remains OPEN.** This pass leaves the particular cell-tiling setting entirely. We obtain a self-contained theorem for **every nonempty proper vertex region of a true order- and edge-minimum counterexample**, in either the ordinary or one-defect formulation. In particular it applies to all proper radial balls, at arbitrary roots and degrees, and to radial slabs.

The principal unconditional result is a quantitative alternative: either the next layer adds at least 1/32 of the region's volume, or more than 1/16 of the region consists of distinct low-degree support vertices from an induced short-cycle packing in its one-step enlargement. The support is larger still in the presence of ambient high-degree surplus. There is no cell-tiling or average-degree hypothesis. We do not conflate the second alternative with a proof of expansion.

We also transfer an external large-girth preprint to the local setting. **Conditional on the stated theorem of Ma**, one obtains a stronger restriction on the *lengths* of the compulsory cycles (doubly logarithmic or bounded), and a stretched-exponential radius-to-volume lower bound in regions with little short-cycle support. The elementary logarithmic-cutoff result does not depend on that preprint.

## 1. An actual one-step region, with no degree cap

Let H be an order- and secondarily edge-minimum dyadic-free graph subject to minimum degree three, or to minimum degree three except for one possible bivalent defect. Denote the number of permitted genuine defects by d_0≤1. The graph is connected by minimality. Every edge has at least one endpoint of ambient degree at most three; otherwise deleting a high-high edge preserves the minimum degree requirements and all forbidden-cycle exclusions, contradicting edge minimization.

Take an arbitrary proper, nonempty vertex set U of H; put
$$
 u=|U|,\quad W=N_H[U],\quad B=W\setminus U,\quad b=|B|\ge1,\quad
 m=|W|=u+b.
$$
All graph regions here are induced unless deletion of specified edges is explicitly stated. Every U site retains its entire ambient neighborhood in H[W], even if the exterior labels have arbitrarily large degrees. Thus for truncated degree deficit
$$
 Z(K)=\sum_{v\in V(K)}(3-d_K(v))_+,
 \qquad Z(H[W])\le3b+d_0\le4b.                               \tag{1}
$$
This is the reason for using the completed one-step enlargement rather than trying to turn a large boundary-edge count into distinct boundary vertices. The degree surplus in the interior is measured directly by
$$
             X=\sum_{v\in U}(d_H(v)-3)_+.
$$
In particular 2e(H[W])≥3u+X-d_0.

## 2. Short-cycle deletion using disjoint genuine low supports

Fix an integer g≥4. A low site means a vertex of **ambient degree at most three in H**, so it includes the one possible genuine defect, not an artificially damaged vertex of an induced region. Choose a maximal family of actual induced cycles of length less than g in H[W], subject to their sets of low sites being pairwise disjoint. The word maximal means no additional such cycle can be added; maximum cardinality is unnecessary. These cycles can share high vertices, so they need not be pairwise vertex-disjoint. Let S be the union of their low supports, s=|S|, and s_in=|S∩U|. In particular s≤s_in+b.

Each selected cycle contains at least as many low sites as high sites, since the ambient high sites are independent. Delete all edges of the selected cycles, leaving the full vertex set W; call the result J. The selected cycles are edge-disjoint because every edge has a low endpoint and low supports are disjoint. At most 2s edges are deleted. Every selected low site loses two incident edges and has remaining degree at most one, so no cycle in J can meet S.

**Deletion lemma.** The graph J has girth at least g (forests have infinite girth).

Indeed if J has a cycle of length less than g, take a shortest cycle. Its vertices avoid S. Any chord of that cycle in H[W] would have both endpoints outside S and hence would remain in J: every deleted edge has an endpoint in S. Such a chord would contradict shortestness. Thus this cycle is induced in H[W] and its low support is disjoint from all the selected low supports. This contradicts maximality.

We have obtained, with no bound on high degree and no deletion of shared high labels,
$$
 \begin{split}
        \operatorname{girth}(J)&\ge g,\\
        Z(J)&\le3b+d_0+4s\le4(b+s),\\
        2e(J)&\ge3u+X-d_0-4s.                                  \tag{2}
 \end{split}
$$
The second inequality uses the fact that deleting one edge increases the truncated deficit by at most two. Notice that removing the entire stars of common high vertices would not have this bound. Here every deleted edge is paid for by an actual distinct low site, and any high sites shared by cycles remain available in J. The selected family contains at least s/(g-1) induced cycles; high sites are not counted as private supports.

## 3. Self-contained irregular Moore estimate

For completeness we prove the elementary average-degree version needed here. For a finite simple graph of order at most m and girth greater than 2r, r≥1, its average degree d obeys
$$
                             d\le1+m^{1/r}.                    \tag{3}
$$
If d≤2 this is automatic. Otherwise iteratively remove vertices of degree at most one. A nonempty subgraph K of minimum degree at least two remains, with average degree d_K≥d, because deleting a vertex of degree at most one cannot decrease an average degree above two.

Choose a starting oriented edge uniformly from the directed edges of K. Take r additional nonbacktracking random steps, at each vertex choosing uniformly among the neighbors other than the immediate previous vertex. The oriented-edge process is stationary uniform: for a fixed target directed edge, each of the possible preceding directed edges at its tail transitions with probability exactly the reciprocal of their number.

The entropy of the r-step continuation conditional on its starting edge, averaged over starting edges, is therefore
$$
 \frac{r}{2|E(K)|}\sum_{v\in V(K)}d_K(v)\log(d_K(v)-1).
$$
This follows directly by summing the logarithm of the reciprocal of the product of the transition probabilities, under the stationary distribution. The function x log(x-1) is convex for x≥2 (second derivative (x-2)/(x-1)^2≥0), hence Jensen's inequality bounds this entropy below by r log(d_K-1)≥r log(d-1).

Some starting edge has conditional entropy at least that number. A distribution on at most N possible continuations has entropy at most log N, by the concavity of the logarithm applied to the reciprocal probabilities. The r-edge continuations from this fixed starting edge are simple, and distinct ones cannot end at the same vertex: two different simple paths from the starting head to a common end would contain a cycle of length at most 2r. There are therefore at most |V(K)|≤m continuations. Combining gives m≥(d-1)^r, proving (3).

This is the irregular Moore type bound in a self-contained form; we are not claiming the underlying bound is novel. The proof works with unbounded maximum degree.

## 4. General unconditional growth-versus-support theorem, and a high-degree bill

Choose g=2r+1 in the actual deletion lemma. Applying (3) to J and comparing its average degree with the deficit upper bound in (2) gives
$$
                   \boxed{b+s\ge \frac{m}{4}(2-m^{1/r}).}     \tag{4}
$$
More strongly, use its actual original degree mass from (2):
$$
 \boxed{4s+(1+m^{1/r})b+d_0\ge(2-m^{1/r})u+X.}              \tag{5}
$$
These two formulas are a tunable short-cycle-length versus boundary-and-support tradeoff. For a small r the right-hand side may be negative, which simply makes the associated bound uninformative. No result relies on such a negative bound.

For a concrete absolute alternative choose
$$
        r=\left\lceil\frac{\log(m+1)}{\log(3/2)}\right\rceil.
$$
Then m^(1/r)<3/2 and the deleted cycles have lengths at most 2r, which is O(log m). From (4), b+s>m/8. From (5),
$$
                   4s+\tfrac52 b+d_0>u/2+X.
$$
Since s≤s_in+b and d_0≤b, these inequalities give the purely interior support bill
$$
                  \boxed{4s_{\rm in}+\tfrac{15}{2}b>u/2+X.}  \tag{6}
$$

It follows that **every nonempty proper actual region** in a true minimum satisfies at least one of the following:

* **Growth:** its closed neighborhood contains more than (1+1/32)u vertices.
* **Short-cycle obstruction:** if b≤u/32, then
$$
                \boxed{s_{\rm in}>\frac{17}{256}u+\frac{X}{4}
                                     >u/16.}                 \tag{7}
$$

Thus a region failing a genuine fixed one-step enlargement must pay for its compression by a linear number of actual interior low-support vertices, on induced cycles of logarithmic length in its one-step enlargement. Furthermore every unit of interior high-degree surplus costs one quarter of another low-support vertex in (7). This explicitly quantifies the additional pressure of high-degree hubs rather than assuming they have bounded degree. The packing is an actual family with disjoint low supports. Its cycles may traverse the exterior shell B and overlap one another at high sites; only the stated low sites necessarily lie inside U.

The result applies also to small m, when the cutoff might exceed m and J is simply a forest. The constants here are not optimized. The new feature is the absence of any triangle tiling, ring packing, sparsity or uniform maximum-degree premise. The growth alternative is not yet established unconditionally: the short-cycle obstruction is real and still needs to be eliminated.

### Fresh support on thin disjoint slabs

For a root v, take U to be the union of layers S_p through S_q, not necessarily a ball. Its boundary is contained in S_{p-1}∪S_{q+1} (omit nonexistent layers). Low layer sizes at both ends, relative to the slab's volume, therefore force the same interior support (7). For pairwise disjoint such slabs, the **interior support vertices** counted by (7) are disjoint, even if their enlargements or some high labels overlap. So a sequence of disjoint thin slabs failing the growth alternative requires a sequence of fresh low-site short-cycle payments. This is stronger than charging the same small boundary or cyclic region afresh for each slab. We do not claim freshness when considering nested rather than disjoint balls.

### Unconditional radial consequence

Let B_R(v) be an actual ball before or at the eccentricity of v. Consider the complete one-step increases from B_i to B_{i+1}, for 0≤i<R, and use in each case the logarithmic cutoff from this section. Whenever the interior low-support count in a maximal family is at most |B_i|/16, (7) excludes slow growth, yielding |B_{i+1}|>(1+1/32)|B_i|. If K complete steps have such sparse support, all other steps being nondecreasing, then
$$
                         |B_R(v)|\ge(1+1/32)^K.               \tag{8}
$$
So if, for example, a sequence of balls has volume bounded by R^p, the number of sparse-support steps is at most p log R/log(1+1/32). Nearly every other step must have substantial low-degree support on short induced cycles, not merely multiple-parent collisions or a few high sites. This statement does not require any external conjecture or computational graph search.

## 5. Conditional sharpening to substantially shorter cycles

The following section is a deduction from [Fuhong Ma, *The Erdős–Gyárfás conjecture for graphs of large girth*, arXiv:2612.42014v1, December 25, 2026, Theorem 1.4](https://arxiv.org/html/2612.42014v1#S1.SS2). We have checked its statement, but have **not** independently verified the full preprint proof. The elementary Sections 1–4 are independent of this result.

Put h(m)=1+log log(em)=1+log(1+log m). Ma's theorem asserts an even-cycle-length interval containing a power of two for a graph of order m under either of these conditions (enlarge absolute g_0,n_0 if necessary):
1. its girth is at least g_0 and Z≤m/(100h(m));
2. m≥n_0, its girth is at least 5000 log log m, and Z≤m/200.

Ma uses global edge-disjoint short cycles in a counterexample. Our transfer uses the **actual one-step neighborhood of an arbitrary region**, and the support-efficient deletion lemma, producing a local rather than merely global obstruction.

With g=g_0, J is still dyadic-free and has the requisite girth, so by the contrapositive of the first alternative and (2),
$$
                    b+s>\frac{m}{400h(m)},\qquad
                    2b+s_{\rm in}>\frac{m}{400h(m)}.          \tag{9}
$$
If b≤u/(1600h(m)), then s_in>u/(800h(m)), on induced cycles of fixed bounded length less than g_0 in W.

For m≥n_0 take the integer cutoff g(m)=max{4,ceil(5000 log log m)}. The second alternative gives
$$
                   \boxed{b+s>m/800,\qquad
                          2b+s_{\rm in}>m/800.}               \tag{10}
$$
Thus under this research input either b>u/3200, or s_in>u/1600 on induced cycles in W of length O(log log m). This is a fixed multiplicative growth-versus-linear-support alternative at the doubly-logarithmic cycle scale, not just the logarithmic scale of the self-contained section. It allows unbounded ambient high degrees and uses the same actual low supports.

These deductions give three complementary regimes: a larger explicit growth-or-support coefficient at logarithmic lengths (unconditional); a smaller absolute coefficient at doubly-logarithmic lengths (preprint-dependent); and a slowly varying coefficient at one fixed cycle cutoff (preprint-dependent).

## 6. Stretched-exponential and exponential local envelopes, conditional on Ma

These are consequences of the same one-step region theorem, with no extra structural assumptions beyond the indicated local support or girth condition.

### Fixed bounded local girth threshold

If the actual ball B_R(v), R≤ecc(v), has girth at least g_0, all its nested one-step enlargements do too. In (9) the support count is zero. Put M=|B_R(v)|, y=log M. At every complete step, b>m/(400h(m)), so m_{i+1}≥(1+1/(400h(M)))m_i. Taking logs, using log(1+x)≥x/(1+x), gives
$$
           y(1+\log(1+y))\ge T,\qquad T=R/401.
$$
For all T≥0 this implies y≥T/(1+log(1+T)): either y≥T already, or the logarithmic factor at y is no larger than that at T. Thus
$$
               \boxed{|B_R(v)|\ge
                  \exp\!\left(\frac{R/401}{1+\log(1+R/401)}\right).}   \tag{11}
$$
This is a true stretched-exponential volume lower bound in the local high-girth clearance radius. In particular, if such a high-girth radius can be forced for some chosen root, it supplies a corresponding order floor without knowing the entire graph.

More generally, call a complete step sparse-support if its interior count at cutoff g_0 is at most m_i/(800h(M)); (9) then forces b>m_i/(1600h(M)). With K such steps, not necessarily consecutive, the same derivation yields (11) with T=K/1601 in place of R/401. Thus a small exceptional cycle family is also allowed; no claim is made that support is absent.

### Logarithmic local girth, fixed growth

Suppose B_R(v) has girth at least max{4,ceil(5000 log(1+R))}, R≥2. If M≥exp(R), we already have an exponential volume floor. Otherwise all nested balls have log log m≤log R. At any complete step with enlargement order at least n_0, the second input applies with zero support. Equation (10) gives b>m_{i+1}/800, equivalently m_{i+1}>(1+1/799)m_i. Since m_i≥i+1, at least max(0,R-n_0) steps qualify. Hence in either case
$$
              \boxed{|B_R(v)|\ge(1+1/799)^{\max(0,R-n_0)}.}    \tag{12}
$$
This is a genuine exponential local envelope from logarithmic girth in the radius (subject to Ma's theorem). It does not require the girth of the entire minimum to be large.

Even without the local girth premise, every complete step with m_{i+1}≥n_0 and interior support at the adaptive cutoff of at most m_i/1600 gives the factor 1+1/3200 from (10). If K steps satisfy this, M≥(1+1/3200)^K. A polynomial-volume ball M≤R^p can therefore have at most p log R/log(1+1/3200) such steps: nearly all its other sufficiently large steps require linear low-degree support on doubly-logarithmic-length induced cycles in the one-step enlargement. This is the short-cycle obstruction that must now be processed rather than assumed away.

## 7. Research direction and scope audit

The central accomplishment is the elementary alternative (7) for arbitrary regions and every root, with an explicit high-surplus term. The conditional refinements (9)–(12) show why sufficiently large regions with few short cycles are particularly constrained. This is a direct answer to the requested growth-versus-obstruction program and a quantitative fallback: there is no motif-tiling premise.

The next problem is to convert the compulsory low-support families to compatible physical path adjustments, or to constrain their contacts and high labels. Low supports are disjoint even when high vertices are shared; handling such sharing is essential. One cannot treat the short cycles as an automatically disjoint triangle or polygon tiling, and one cannot immediately iterate their individual off-cycle expansion estimates on arbitrary unions. A universal fixed-rate expansion theorem has not been proved.

[Deterministic controls](check_pass_737.js) and [receipt](check_pass_737.txt) check the support deletion on structured host/region examples with repeated high labels and genuine defects, degree and surplus accounting, ordinary Moore inequalities, exact cutoff arithmetic, and logarithmic inversion. These are supplemental controls of the written elementary arguments, not a graph census or an independent check of Ma's preprint. The unrestricted vertex ceiling, radius-seven floor, and full conjecture remain open.
