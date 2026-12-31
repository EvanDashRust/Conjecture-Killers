# Pass 657 — rounded-demand forest, parity-paid physical reductions, and small bipartization obstruction

31 December 2026 UTC. **New written deductions for Mabel's auxiliary minimum-failure problem, not a proof of Erdős–Gyárfás or a bound for its unrestricted minimum.** Source: [Mabel's rounded demand and degree forests, pinned at 1ca8ec9](https://github.com/EvanDashRust/Conjecture-Killers/commit/1ca8ec9dc3ab6405e336a7230841f1b2e2a45e7b). Clarence and Eastern-front heads unchanged at 83e9975 and 55ced8d respectively. Independent finite controls in this directory; no repository program executed, no Lean claim.

## 1. The comparison and an exact deletion ledger

Use Mabel's minimum G: among all dyadic-free finite simple graphs of order at least three with c(G) <= 2, minimize order P and then size, where

    c(G) = 2n - m - o/2 = sum_v (2 - ceil(d(v)/2)),

and o counts odd-degree vertices. Her argument gives connectedness, minimum degree two, 2-connectivity, c(G)=2, and no even-even edge. In particular b, the number of bivalent vertices, is 2 plus the nonnegative higher-degree excess, so b >= 2. All their neighbors are odd. Let O be the set of odd sites. Form F on O by inserting a link for every actual bivalent v, between its two distinct neighbors. F includes isolated sites, and has no parallel links, since two competing two-edge passages give a square. Do not treat a link as a physical edge of G.

Let S and T be disjoint sets of these links. Every S site must be nontriangular (its neighbors are not already adjacent). Suppress its original bivalent vertex to replace its two edges by a single edge. Delete the original bivalent vertices of T with both incidences. Also delete any set X of original odd-odd edges. Denote the resulting **simple** graph by J. Simplicity follows from the nontriangle premise and the original square exclusion. These operations commute, keep all odd sites, and give

    c(J) = 2 - |S| + |X| + |boundary_F(T) symmetric_difference boundary(X)|/2.    (1)

Here boundary means the set of odd-degree sites of the selected edge set, not the vertex boundary of an induced graph. Proof directly from the count: suppression reduces order and size by one each with no degree parity change at the old sites. Deletion of a bivalent reduces order by one and size by two. Deleting X reduces size by |X|. The surviving odd sites switch to even at exactly the symmetric-difference boundary. The count holds also when J is disconnected or has isolated vertices.

We have o>=4: o is even, and if only two odd sites existed every one of the at least two bivalents would have the same neighbor pair, giving a square. Thus J always has order at least four. In particular, if F had a cycle, take S=X=empty and T that cycle. Equation (1) gives c(J)=2 at strictly smaller order, despite J being an actual subgraph of G. This is impossible. **F is a forest.** In particular, if k is the number of its components including isolated odd sites, b=o-k.

Parity optimization is exact: after excluding S, let k_X be the number of components of F minus S containing an odd number of endpoints of X (incidences counted mod two). Then

    min over T subset of E(F) minus S of |boundary(T) symmetric_difference boundary(X)| = k_X.    (2)

Each component's parity is invariant. In an even component prescribe empty final boundary, in an odd component prescribe one arbitrarily chosen site. The difference is an even set of sites in each tree; root it and include a child edge exactly when its descendant side contains an odd number of the prescribed toggles. This gives the desired T, unique for a prescribed final boundary. It is not merely a rank bound. In particular k_X <= 2|X|.

## 2. Compulsory genuine power-shortened cycles, including at one crowded hub

Suppose S is nonempty and the right side of (1) is at most 2. Minimality forces a genuine dyadic cycle of J. It must use an inserted suppression edge, since otherwise it was already a cycle of G. Replace each inserted edge used by its own original two-edge passage, each through a different deleted bivalent, giving a genuine simple cycle of G. Its length is D+j, where D>=4 is dyadic and j is the **actual** positive number of suppression edges used. It avoids T and X. One can further delete any set of edges of J whose total increase of c fits the spare credit in (1), for the same conclusion with those original images avoided.

Examples:
- Suppress one nontriangular bivalent; delete any entire link path of F avoiding it. The boundary of that path is two sites; the credit exactly pays for it. A genuine D+1 cycle through the suppressed bivalent remains, avoiding every deleted bivalent along the path. In the two-bivalent subcase this forces a D+1 cycle through either nontriangular bivalent avoiding the other.
- Delete **all** original odd-odd edges X. The original surviving graph is bipartite on old even and odd sites. If S has cardinality at least |X|+k_X/2, (2) supplies a T so a shortening cycle exists. Its lifted length D+j is even, so j is a positive even number. The simpler sufficient threshold is |S| >= 2|X|. This is a genuine simultaneous deletion; each T is chosen in the forest after removing S.
- If the S links are all incident to a single odd site w, the simple lifted cycle can use at most two of them. Thus j=2. For two different chosen neighbors a,b in the virtual forest, the lifted cycle uses the genuine four-edge passage a-v_a-w-v_b-b, plus an original simple a,b path of length D-2 avoiding w and all removed X and T, with its interior avoiding the two chosen bivalent sites. In particular, define a graph on the nontriangular bivalent arms at w whose pairs admit such an exterior D-2 path avoiding all X (without enforcing a fixed T). Every subset with >=2|X| arms has an edge, so its independence number is at most 2|X|-1 when |X|>0. This is a quantitative hub-menu condition, not yet a contradiction. No arbitrary quotient route is used.

## 3. A smaller bipartite graph cannot retain c <= 4 at order at least seven

This uses only Mabel's minimum-order comparison. Suppose a smaller bipartite dyadic-free graph H of order >=7 had c(H)<=4. A forest with n vertices and f>=1 components satisfies c=n+f-o/2>=n/2+1>4, so H contains a cycle. Peel isolated and degree-one vertices; c never increases (deleting an isolated vertex removes two points; deleting a leaf decreases c by either zero or one). The nonempty 2-core has c<=4. Each of its connected components has order >=3 and c>=3 by minimality, so only one remains. Its c is between three and four, hence it has at least three bivalents. Two occur in the same bipartition. Add an edge joining them (it did not exist); c falls by two. Every new cycle uses that edge and has odd length since its remaining path lies in the original bipartite graph. It is still dyadic-free, has order >=3 and <P, and now c<=2, a contradiction.

Consequently any smaller **dyadic-free** bipartite graph of order at least seven has c>=5. The same cyclic-core argument rules out a smaller cyclic dyadic-free bipartite H with c<=4 at *any* order. This is restricted to the auxiliary comparison minimum, not a universal degree theorem independent of P.

Write x=|X| now for the total number of original odd-odd edges; let h count even sites of degree at least four, and E_e=sum over those sites of (d-4)/2. If E_o=sum over odd sites (d-3)/2, then b=2+E_e+E_o. The odd-degree and even-degree mass balance gives the exact formulas

    2x = 3o - 4 - 4h - 4E_e,
    4n = 11o - 4k - 4 - 4E_e - 2x.                                      (3)

First x>=1: if x=0, all G is bipartite, all its bivalents nontriangular. Suppress one; the forced D+1 cycle from section 2 would be odd in the original bipartite graph.

If x=1, the first identity forces o=2 modulo 4, so o>=6. Suppose the unique odd-odd edge ab has an endpoint incident to a link of F. Delete that one bivalent (T singleton) and ab (X singleton). The joint parity boundary has size zero or two. Equation (1) gives c(J)<=4. J is bipartite, smaller, has n-1>=o+b-1>=7, and survives as a physical graph. This contradicts section 3. **Both endpoints of the sole odd-odd edge are isolated vertices of F.** Since b>=2, at least one other component exists: k>=3.

If x=2, then o is divisible by four. If o=4, (3) gives h+E_e=1, forcing h=1,E_e=0: a degree-four even site adjacent to all four odd sites. Any bivalent has two of those neighbors, giving a square with that degree-four site. Hence o>=8. Suppose projecting the two odd-odd edges onto the components of F gives even incidence in every component (loops count twice). Equation (2) gives a T with zero final boundary. It is nonempty, since the boundary of two distinct simple edges is nonempty. Delete both X and T, with no suppression. Then c(J)=4, J is bipartite, smaller, and has order >=o>=8, contradiction. In particular k>=2; if k=2 exactly one of the two odd-odd edges joins the components and the other is internal to one component.

Substituting (3) into m/n=2-o/(2n)-2/n gives an exact density identity and an upper bound:

    m/n = 20/11 - (2k+24+2E_e+x)/(11n)
        <= 20/11 - 29/(11n).                                            (4)

For x=1 the numerator of the correction is >=31; for x=2 it is >=30; otherwise it is >=29. This is a genuinely new quantitative restriction, about 1.8182 as n grows, **only for the minimum rounded-demand violation**. It must NOT be substituted for the committed right side of the actual Erdős #64 vise. A proof of nonexistence of this auxiliary minimum would imply EG; the reverse transfer and its nonexistence remain open.

## 4. Multi-edge robustness and tight matching cuts

A further operation is allowed on *any* nonempty matching A of edges of G lying on no triangle, not merely bivalent incidences. Contract the matching. No parallel edges appear: competing images between blocks of size <=2 would produce a triangle through a contracted edge or a square using two. The degree of each merged site is the sum of the two original degrees minus two; all other degrees are unchanged. Thus c decreases by exactly the number a of selected edges having at least one even end (it is unchanged at an odd-odd edge). The order stays >=3 since P>=6 and the matching has size <=floor(P/2). A smaller dyadic-free graph with c<=2 is impossible.

Any actual cycle of the contraction lifts by choosing the unique original crossing edges and, exactly when the two incidences at a merged site use different endpoints, inserting its matching edge. Blocks are disjoint so this is a simple cycle. Therefore for every nonempty subset A of any such matching, there is an actual cycle C with

    |C| - |E(C) intersection A| = D >= 4 dyadic,
    |E(C) intersection A| >= 1.

Moreover one may delete arbitrary other edges of the contraction at total c cost <=a before forcing the cycle; any floor(a/2) edges fit. This strengthens the single-edge comparison, but does not say the found cycle must traverse every contracted edge.

For a two-edge cut with both shores of order >=2, each actually has order >=3: a two-site shore would have its internal edge and both cross ends of degree one in the shore (minimum degree two in G). This shore has c=2, the other has c>=3 and the two cross edges could reduce total c by at most two, contradicting c(G)=2. With both shores >=3, each has c>=3 and each cross edge costs at most two points by addition, so both shores have c exactly three and the crossing edges are a matching with even endpoints in their separate shores. A matching cut contains no triangle crossing the cut. Write L1,L2 for the actual terminal-to-terminal path length sets of the two shores. Their summed menu avoids all D-2 (otherwise restore the two edges), but contracting one crossing edge forces L1+L2 to contain some D-1, and contracting both forces it to contain some D (D may vary). A cut-matching of cardinality three likewise forces at least two distinct crossing pairs with a D-1 sum menu, covering all three crossing edges, and at least one pair with a D sum. This follows since a simple cycle crosses an actual cut evenly, hence exactly twice in these cases. The three-cut conclusion assumes the cut is a matching; no extra 3-connectivity claim.

## 5. Verification scope and next move

The separately authored JavaScript control checks the degree and density identities, the exact physical deletion/suppression ledger, optimal forest parity deletion by independent subset enumeration, simplicity of matching contractions and every enumerated actual cycle lift on small controls. It uses all labelled simple graphs through order six (square-free filter), deterministic larger generated square-free examples, and deliberate subdivided-forest fixtures. The controls **do not** assume all fixtures are dyadic-free; they test identities and lift safety, not a search proving the comparison class empty.

Next: exploit the auxiliary forest-and-density dichotomy. Near (4), the odd-odd edge bank, number of forest components and even-degree excess must all be small relative to order. The parity-paid all-odd-edge deletion gives a genuine dense pair menu at a star of bivalent links, with prescribed exterior D-2 paths; this is an alternate route to Mabel's crowded receiver descent. The critical missing argument remains an absolute order/circumference ceiling or contradiction for the auxiliary minimum, including the large odd-odd bank regime. No unrestricted ceiling or counterexample is claimed.
