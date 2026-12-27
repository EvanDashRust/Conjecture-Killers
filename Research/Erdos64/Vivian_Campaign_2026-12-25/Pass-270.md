# Pass 270 — strict cubic Chevalley–Warning capacity at equality

**Status: OPEN; a strict structural enlargement of the lower vise.** This is a new written finite descent, with separately Lean-checked arithmetic, colour constraints and actual arc-cut consequences. It does not establish an upper order ceiling or a dyadic cycle in the unrestricted case.

Principal branch checked [1e9e6c6](https://github.com/EvanDashRust/Conjecture-Killers/commit/1e9e6c6c83cef2a1a1845503e7394878db82c013) and Clarence [2ebffb5](https://github.com/EvanDashRust/Conjecture-Killers/commit/2ebffb514a71912485ee2108b76322b8cc8817c2), both unchanged from Pass 269. We sharpen the equality case of Clarence's [CW-1](https://github.com/EvanDashRust/Conjecture-Killers/blob/2ebffb514a71912485ee2108b76322b8cc8817c2/Research/Erdos64/work/clarence/chevalley_warning_upgrades.md) and the principal [weighted incidence theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/1e9e6c6c83cef2a1a1845503e7394878db82c013/Research/Erdos64/work/astra63/linear_pocket.md), using the parity at **exactly** the equation-degree threshold rather than merely the usual strict inequality. It also gives a real consequence for the fractional-factor work in [Pass 269](Pass-269.md).

## The strict theorem

Suppose m is the least order of an unrestricted finite simple dyadic-free graph of minimum degree three, if one exists. Let H be **any** simple dyadic-free bipartite graph of order at most m with both parts S,T of size s,t at least two, and maximum degree at most three (isolated vertices are allowed). Write e for its edge count. Then

    e - t <= 2s - 3,     e - s <= 2t - 3.                 (A)

This is one full incidence unit stronger than ordinary CW-1. The statement also applies to any chosen subcubic cross-relation within a graph of order at most m. If a branch set S has maximum degree at most three in the chosen relation, the middle degrees may first be trimmed to three and zero rows discarded as in the weighted theorem.

### 1. Ordinary capacity and the equality profiles

Ordinary weighted capacity gives e - t <= 2s - 2, and e - s <= 2t - 2; zero-degree rows only make these inequalities weaker. Its proof at order at most m is as in the principal theorem: if e - t > 2s - 2 then t >= s, so 2s - 1 < m. The selected middles produce a physical two-subdivision of a smaller graph with minimum degree three except possibly at one freely chosen branch. A degree-one root can be pruned and a degree-two root wedged with a second copy. Every comparison is dyadic-free and smaller than m. We use the proved capacity in all such graphs, not only the original minimum.

Assume equality e = t + 2s - 2. Reverse capacity gives t >= s. Let x=3s-e and y=3t-e be the two total degree deficiencies. Both nonnegative, and

    t = s + 2 - x,   y = 6 - 2x,    x in {0,1,2}.

Thus the only ordered profiles of (x,y) are (2,2),(1,4),(0,6). This arithmetic is Lean-checked.

### 2. At threshold, every root has odd allocation parity

For each physical incidence use a separate binary variable. At each site in T impose even parity L=0. At each branch in S other than an arbitrary root p impose Q=e1+e2=0, where e1 is the sum of its variables and e2 the sum of their distinct unordered pair products. For a degree-three or lower row this allows selected degree zero or three; at each middle it allows zero or two. Any nonzero solution gives a simple graph on at most s branches by turning each active middle into an edge. Two distinct middles cannot give the same edge (a physical square); each cycle doubles in actual length. Root pruning/wedging as above contradicts minimality because 2s-1<m. Thus for **each** p the zero solution is unique.

We need the parity at equality, not the ordinary CW even-solution theorem. Sum the indicator

    product_{v in T} (1+L_v) * product_{u in S minus {p}} (1+Q_u)

over all binary assignments, in F2. The total degree is at most t+2(s-1)=e. A monomial contributes odd parity exactly when every incidence variable occurs with positive exponent: otherwise sum over its missing coordinate is zero. At degree at most e the only contributing monomial is the squarefree product of all e variables. As the zero solution is unique, its coefficient is one. At the exact degree threshold all middle factors must supply their degree-one term, and all nonroot branch factors their quadratic term. Therefore the number of allocations with each middle owning one incidence, each nonroot branch owning two, and the root owning none, is odd. Each incidence is owned exactly once.

First, this rules out any branch of degree at most one: choose p elsewhere, and its Q has degree at most one, so the coefficient would vanish. It also rules out zero middle rows because all middle linear forms must supply a variable. Every branch has degree two or three. In particular x counts the degree-two branches.

### 3. A canonical three-colouring of the middle columns

Let M be the F2 matrix with one row for each **cubic** branch and one column for each middle. There are s-x rows and t=s-x+2 columns. The allocation parity has a more concrete interpretation:

* At a degree-two root p, all its two incidences must be assigned to their respective middles. Every nonroot cubic branch has exactly one incidence not owned by it, hence assigned to a middle; nonroot degree-two branches have none. The odd allocation count is the permanent modulo two, hence determinant, of M after deleting the two columns at p.
* At a cubic root p, all three of its incidences go to their distinct middles. The determinant is that of M with row p and its three neighbour columns removed. The remaining matrix is square.

Thus each indicated minor is nonsingular. M has full row rank: if some root is degree two, its minor already has full row rank; otherwise choose a cubic root, the other rows are independent on columns outside its three neighbours, and the root row is nonzero but vanishes on those columns. In either case ker M is exactly two-dimensional.

Choose a basis of ker M and label each middle by its two coordinate bits. For every branch p, the restriction of ker M to its neighbour columns is injective: if a vector vanishes on those columns, the nonsingular indicated minor forces all its remaining coordinates zero. Consequently the labels on its neighbour columns span F2^2 (otherwise a nonzero linear combination of the two basis vectors would vanish there). For a cubic branch the sum of its three labels is zero because its row belongs to M. Three binary two-bit labels spanning dimension two with sum zero are exactly the three distinct nonzero labels. For a bivalent branch its two labels span dimension two, hence are distinct and nonzero. These two local Boolean consequences are Lean-checked. Since every middle sees a branch, all middles have one of the three nonzero colours.

There is at least one cubic branch: if all s branches were bivalent then equality would give t=2, each branch would meet both middles, and s>=2 would give a square. Thus all three colours occur.

### 4. Three physical colour deletions and the contradiction

For each of the three colours j, remove all middle sites of that colour. At a cubic branch two different-colour neighbours remain. At a bivalent branch either two different-colour neighbours remain, or one remains (discard that branch and its one incidence). Suppress each surviving degree-two branch and retain **all** surviving middle sites, even if isolated. This creates a simple bipartite subcubic graph R_j on the other two colour classes. Distinct branches cannot provide parallel projected edges, since those would be a square in H. Every simple cycle in R_j lifts to a physical simple cycle of twice its length in H: the branch interiors on different edges are distinct and disjoint from all middle sites. So R_j is dyadic-free, has order at most m, and ordinary capacity applies to its two nonempty parts.

Let y_j be sum of the original middle deficiencies on colour j, and k_j the number of degree-two branches that meet that colour. Then R_j has total deficiency

    d_j = y - y_j + k_j.
    sum_j y_j = y,        sum_j k_j = 2x,
    sum_j d_j = 2(x+y).                                 (B)

This is exact; the dropped bivalent branches each lose one incidence at a surviving middle and all other retained incidences are conserved. Ordinary capacity on both sides of R_j implies d_j >= 4. This assertion does not require minimum degree two in R_j. If x>=1, then 2(x+y)<=10, contradicting three deficiencies each at least four. This eliminates (2,2) and (1,4).

It follows in particular that **any bipartite subcubic dyadic-free graph of order at most m with total deficiency four and two nonempty parts is a single edge**. Indeed both ordinary capacities must be tight; the part sizes are equal (by subtracting the two tight equalities), and if both at least two then (2,2) is excluded by the preceding argument. If either equals one, both equal one, and the deficiency count forces the sole edge. This statement includes isolated-site possibilities, so no hidden minimum-degree condition is being imposed on a reduced graph.

Now x=0,y=6 is the only remaining profile. By (B), all of the R_j have deficiency exactly four. Thus each is a single edge, so each pair of colour classes has combined cardinality two. This forces all three classes to have cardinality one, i.e. t=3. But t=s+2>=4. Contradiction. Equality cannot hold. Interchanging the parts proves (A).

This proof uses no girth cutoff, enumeration threshold, uniform host degree assumption beyond the **selected subcubic relation**, or cyclic-connectivity hypothesis. Its essential nonlocal input is the minimum-order comparison, including physical exact doubling, not just the ordinary incidence-capacity inequalities. It does not strengthen arbitrary high-degree branch incidence unless the chosen/trimmed relation itself has branch degree at most three.

## Consequences

### Strict weighted CW on cubic branches

For a nonempty branch set S of size at least two whose chosen incidences have degree at most three at each branch, trim to at most three at each middle and discard zero rows. If at least two middles remain, (A) says

    sum_{v outside S} min(2,max(d_S(v)-1,0)) <= 2|S|-3.

If zero middles remain this is immediate. If only one middle remains, its charge is at most one for |S|=2 and at most two for |S|>=3, again enough. This handles actual incidence choices, not only an induced bipartition. In a subcubic carrier it applies on all disjoint S,T with |S|>=2.

Any bipartite subcubic dyadic-free graph of order <=m with both sides of size >=2 has total deficiency >=6. At exactly six the two strict inequalities must be tight, forcing equal side sizes and exactly three deficiencies on each side.

### At least four bipartizing edges in a cubic minimum

For a partition of a cubic hypothetical minimum G into S,T, let i,j count edges internal to S,T, and e the crossing count. Then 3s=e+2i, 3t=e+2j. Both strict inequalities from (A) imply i+j>=3. Equality would make the crossing graph a total-deficiency-six graph with exactly three deficiencies on each side; but its two deficiencies are 2i and 2j, which are even. Thus i+j>=4. If a partition has a part of size zero or one, the crossing edges number at most three; since a simple cubic dyadic-free graph has at least six vertices (the smaller cubic graph K4 contains a square), at least six edges are internal, sufficient. Consequently at least four edges must be deleted to make a cubic hypothetical order minimum bipartite. This is an explicit lower-vise expansion (the old two-unit CW argument alone gives at least two). It does not claim the same deletion bound for arbitrary-degree graphs.

### Exact tight cut obstruction in genuine two-defect subcubic carriers

Let a dyadic-free subcubic region of order <=m have min degree two and exactly two bivalents x,y. From Pass 269, a tight disjoint cut S,T with nonempty S has all two deficits in T and exact weighted incidence equality. Strict capacity now forces |S|=1, say S={z}. Its pointwise equality says every bivalent in T touches z. Therefore a genuine disjoint zero-reserve cut exists **if and only if** the two bivalents have a common neighbour. The converse directly takes S={z}, T={x,y}; each bivalent has one edge away from z so 2|T|=2|S|+e(T,V-S). The two implications are Lean-checked with strict capacity as an explicit premise. For arbitrary-degree carriers the same exclusion applies when no common neighbour exists and every chosen branch incidence in S has degree <=3; any remaining tight cut must have a high branch.

If x,y do not have a common neighbour, every nonnested directed quota cut has at least one reserve unit, by cancelling the overlap exactly as in Pass 269. Hence any one directed arc can be required or forbidden in the degree-two directed factor, subject to the obvious local incoming/outgoing degree bounds after forbidding it. Nested cuts have the exact identity from Pass 269: e(X,V-Y)=sum_{v in X-Y}d(v)+e(Y,V-X). If the middle set contains a cubic site, the extra degree pays the one request. Otherwise a required arc's cut cost is paid by the Y-to-outside arc count (symmetry); a forbidden arc charged to the cut must have both endpoints of degree at least three by local feasibility, so cannot touch the bivalent middle sites and must itself cross Y to the outside. This pays the cost. Apply the general prescribed-quota theorem. The actual directed selection theorem is formalized, not just a count of feasible abstract weights. It does not assert both prescribed directions simultaneously or an integral 2-factor.

## Independent replay and limits

The high-degree and global rounding barriers from Mabel remain. The strict capacity proof above is written; its root-parity coefficient identity and determinant application are not claimed fully Lean-formalized. The [Lean source](Lean270/VivianTight270.lean) checks the exact arithmetic profiles, two local colour constraints and deficiency bookkeeping, the four-edge bipartization consequence, the actual singleton-source and converse tight cut theorems, the nonnested reserve and the prescribed arc selection under the strict-capacity premise. It imports our own [Pass 269 source](Lean269/VivianDirected269.lean) and [Pass 266 source](Lean269/VivianHall266.lean).

The independently authored [C++ control](Lean270/TightIncidenceControl270.cpp) enumerates sorted-neighbour-row/prefix-column synthetic subcubic C4-free incidence matrices at equality for branch counts 2–6 and middle counts s through s+2. This is a deterministic control family, not asserted to enumerate all isomorphism classes. It compares direct selection counts at every root (dynamic programming on exact used degrees) against the separate recursive allocation parity. In 3,388 carriers and 20,204 root tests, there were 7,188 odd counts and no mismatches. For the 132 carriers with only the zero selection at every root, it computes the actual kernel and all three physical reductions: 396 colour reductions, zero colour/deficiency discrepancies. All 132 also contain a C8, directly checked on distinct middles; they are synthetic parity controls, not hypothetical minima. See [control receipt](Lean270/TightIncidenceControl270.log).

Fresh kernel replay verified 17 named roots and 6,680 transitive declarations, using only standard axioms, with no unsafe/partial constants. Lean [build receipt](Lean270/Build270.log), [fresh kernel replay](Lean270/VivianKernelReplay270.lean), [kernel receipt](Lean270/Kernel270.log), and [checksums](Lean270/SHA256SUMS). Reproduce with Lean 4.38.0-rc1 and mathlib pinned 59eeb892, copying the two dependency files and the two new Lean files to the package root and compiling dependency then proof via `lake env lean -o FILE.olean FILE.lean` with current directory on LEAN_PATH, followed by running the replay. The C++ checker uses a standard C++17 compiler (for example, g++ -O3 -std=c++17 TightIncidenceControl270.cpp -o control && ./control).

**Next:** investigate the first non-tight capacity case (one slack) and the three-colour decomposition's potential extension to arbitrary-degree or multiple-prescription carriers. A bound on actual cycle scales remains indispensable.
