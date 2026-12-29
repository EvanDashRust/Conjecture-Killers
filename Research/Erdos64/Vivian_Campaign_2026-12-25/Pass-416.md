# Pass 416 — exact marked-forest obstruction at distances 2, 6, 14 and signed exterior accounting

29 December 2026 UTC. This pass gives a new finite inductive certificate for arbitrary forests, not just subcubic forests. Combining it with [Pass 415's](Pass-415.md) all-scale vanishing eligible-contact theorem yields a stronger surplus-versus-packing inequality, including a signed term for high excess left outside the selected short routes. No new Lean certification or unrestricted ceiling is claimed.

## 1. Marked forest theorem

**Theorem.** Let T be a finite tree with a set of marked vertices, of cardinality t, and u unmarked vertices. If no two distinct marks are at graph distance 2, 6, or 14, then
\[
                                \boxed{t-u\le2.}                  \tag{1}
\]
There is no bound on the degrees of T, including degrees of marked vertices. For a forest with c components, the corresponding inequality is \(t-u\le2c\). Two adjacent marked vertices give equality for a tree, and arbitrarily long paths with marked positions congruent to 0 or 1 modulo four give asymptotic marked fraction one half, so this coefficient cannot be improved in general by forbidding further distances of the form \(2^k-2\).

The proof has two separate parts, both using one fixed finite inductive table. This is a finite certificate, not statistical extrapolation from a tree census.

### 1a. Binary/unary rooted trees

First restrict rooted trees to at most two children at an unmarked vertex, and at most one child at a marked vertex. Store a state
\[
       x\in\{0,\ldots,2^{14}-1\}
\]
whose bit i indicates existence of a mark at depth i below the root, for \(0\le i\le13\). Marks at greater depth cannot conflict with a new root or with a different child subtree of any subsequently attached ancestor; the greatest forbidden distance is 14. Multiplicities at the same depth need not be stored for this purpose.

For two child states x,y, write \(x\sim y\) if there are no set bits i,j with \(i+j\in\{0,4,12\}\). These are precisely the pairs that would have forbidden distance after their two subtrees are attached to a common root. Write \(R(x)\) if x has no bit in positions 1,5,13, precisely the compatibility condition for attaching it beneath a marked root. These tests are exact, not sufficient-only tests; distinct children are disjoint and their connecting path runs through the root.

Let \(\sigma(x)=2x\bmod 2^{14}\). The raw score of a tree is its marked count minus its unmarked count. The allowed transitions, where weights add, are

| Root type | Child states | Result state | Score increment |
|---|---|---|---|
| unmarked leaf | none | 0 | −1 |
| marked leaf | none | 1 | +1 |
| unmarked | x | \(\sigma(x)\) | −1 |
| marked | x, requiring R(x) | \(\sigma(x)+1\) | +1 |
| unmarked | x,y requiring \(x\sim y\) | \(\sigma(x\mathbin{\mathrm{OR}}y)\) | −1 |

For a finite table B of state upper bounds, null means no such state is reachable. The leaf bounds and the following inequalities form a complete inductive certificate: for every transition whose inputs have non-null bounds, its output must also have a non-null bound and that bound must be at least the sum of the input bounds plus the score increment.

[The attached exact table](Pass416Certificate.json) contains 16,384 entries, 9,472 non-null. Every non-null value is an integer between −15 and 2. [The independent checker](Pass416Control.js) verifies the two base states and every allowed transition from non-null states, without rerunning the optimization that found the table:
- 10,752 unary transitions;
- 1,285,920 compatible unordered binary transitions, including equal-state pairs where compatible;
- maximum non-null bound 2.

Induction proves that every valid binary/unary rooted tree reaches a non-null state and has score at most the table entry, hence at most 2. The finite optimization used repeated max-plus relaxation starting with leaf states until stabilizing; only the inductive inequalities, not the optimization or number of rounds, are needed to prove the assertion.

### 1b. Remove the maximum-degree restriction

The same table certifies more:
1. Of its non-null states, 135 have positive bound. No positive state is compatible with itself.
2. Among distinct positive states, the compatibility graph has 65 edges and **no triangle**.
3. Only 13 positive states satisfy R; no two of these are compatible, including repeated equal states.

The checker tests all the relevant self-pairs, pair adjacencies and triangles exactly.

Start with any rooted tree satisfying the forbidden-distance hypothesis, with arbitrary degrees. Repeatedly prune any **entire child subtree** whose score is nonpositive. This does not decrease the total score. The distances among surviving vertices do not change; every such path stays in the remaining tree. Continue until every surviving child subtree has strictly positive score.

Work upwards from leaves of the resulting tree. Inductively each child subtree is now binary/unary in the sense of §1a, so its state has positive table bound. The child states must be pairwise compatible. By the first two certificate properties, an unmarked vertex can have at most two children, since three compatible positive states would give a triangle or a compatible self-pair. If the root is marked, every child state also satisfies R. The third property forces at most one child. Thus the entire pruned tree belongs to the certified binary/unary class. Its score is at most 2, so the original score is at most 2. This proves (1) for arbitrary trees.

As a negative control, the table file also gives a 285-vertex valid binary/unary tree with 144 marks, hence score 3, avoiding distances 2 and 6 but not 14. The checker tests all its marked-pair distances directly (including 677 pairs at distance 14). The additional distance-14 constraint is genuinely used; one cannot silently infer (1) using only distances 2 and 6.

## 2. A larger short-power return bank without clipping exterior high vertices

Take a maximum-cardinality packing of q genuine logical cycles in an actual opened atom of order n, with independent high vertices and total degree deficit d at its markers, as in [Pass 364](Pass-364.md). Let U be the union of the packed cycles, L=|U|, and F=G−U the entire exterior forest. Let S_U and S_F be the original excess above degree three on U and F.

Clip excess **only at packed high vertices**, leaving their two packed incidences. Their remaining degree is three. Since highs are independent, the new total degree deficit is exactly d+S_U, with deficits d_U,d_F on U,F respectively, while all exterior high excess is unchanged. The forest F and its actual edges have not been clipped at exterior high vertices. Write e for nonrim edges with both ends packed (including same-parent chords), and t for the number of actual boundary edges from F to U. Every packed site has at most one remaining nonrim incidence, so
\[
                              L-d_U=2e+t .                         \tag{2}
\]

At each vertex of F count its edges to packed sites as tokens. Select a maximal family of mutually vertex-disjoint items in F of one of the following forms:
- A singleton vertex with at least two tokens, yielding a two-slot route.
- A forest path of length 2, 6, or 14 with a token at each end, yielding respectively a four-, eight-, or sixteen-slot route after also including the two token edges.

Use any two indicated token contacts on each item. Let p be the number of items and X the union of their exterior vertices. Every corresponding real route is either entirely bare, of length 2,4,8,16, or supplies a true positive-width interval of signed cost at most 16 by adding the actual independent weak intervals and bare edges. Nonrim direct edges have the same eligibility (bare length one or active positive interval). Thus the combined bank is genuinely independent, with distinct contacts on the packed sites, **despite unbounded degrees on exterior vertices**. This is precisely why exterior high excess need not be clipped before making the test.

In the remaining induced forest R=F−X no site carries two tokens. Mark the sites carrying one token. No two such marks in a component of R are at distance 2,6,14 within that component, or a further disjoint bank item would have been available. The arbitrary-degree marked-forest theorem (1) gives
\[
                      2t_R\le |R|+2c(R),
\]
where t_R is its token count. Let d_R be the deficit at those vertices before deletion of X, and k_X the number of edges between X and R. Let S_R and S_X be their original exterior high excess (after packed clipping, these are unchanged). The exact degree identity for R, counting only its tokens and internal edges, is
\[
                     t_R=|R|+2c(R)+S_R-d_R-k_X.
\]
Combining yields
\[
                              t_R\le d_R+k_X-S_R .                 \tag{3}
\]
The **negative** sign of S_R is important. We count actual surplus and actual defects separately; in the residual degree identity the removal of X is accounted by the cut k_X, not by pretending the new degree excess is the old one.

Write t_X,d_X for tokens and pre-deletion deficit on X, and e_X for its internal edge count. Its exact degree sum gives
\[
               t_X+k_X+2e_X=3|X|+S_X-d_X .
\]
Because X is a union of p disjoint path items with at most 15 sites each, \(|X|\le15p\) and \(e_X\ge |X|-p\). Additional edges between items only help. Then
\[
\begin{aligned}
 t&=t_X+t_R\
  &\le d_F-d_X+t_X+k_X-S_R\
  &=d_F+3|X|-2e_X+S_X-S_R-2d_X\
  &\le d_F+S_X-S_R+17p.                                           \tag{4}
\end{aligned}
\]
The estimate remains valid if X or R is empty. It uses the maximality of a bank including length 14 in the forest, not just the shorter pair tests of Pass 415.

## 3. All-scale consequence and stronger surplus concentration

Discard the direct edges or short routes whose two contacts land on the same packed parent. They are genuine private returns with distinct contact sites, so there are at most 3q of them by [Alice's result](Pass-410-Addendum.md). The remaining E_good inter-parent routes have fixed pair multiplicity at most eight by [Pass 411](Pass-411.md) and are short eligible. Apply [Pass 415 §2](Pass-415.md) with fixed power set \(\{1,2,4,8,16\}\) and fixed signed-cost cap 16. The dependence of its unevaluated constants on this enlarged finite set is harmless. For every \(\xi>0\),
\[
                              E_{\rm good}\le\xi L+C_\xi q .
\]

Equations (2) and (4) give
\[
\begin{aligned}
 L&\le d_U+2e+d_F+S_X-S_R+17p\
  &\le d+S_U+S_X-S_R+17E_{\rm good}+51q\
  &\le d+S_U+S_X-S_R+17\xi L+(17C_\xi+51)q .
\end{aligned}
\]
Thus for every fixed epsilon>0, absorbing constants, we have
\[
           \boxed{(1-\epsilon)L+S_R\le d+S_U+S_X+C_\epsilon q.}         \tag{5}
\]
The right side contains only high excess on the packing and on the selected short-path supports. Equivalently, writing \(S=S_U+S_X+S_R\), this says
\[
                      (1-\epsilon)L+2S_R\le S+d+C_\epsilon q.
\]
Compared with Pass 415 the limiting coefficient on L improves from 1/2 to 1, and the residual exterior high excess is now charged negatively rather than positively.

The full exterior forest identity, before removal of X, is \(t=|F|+2c(F)+S_F-d_F\). From (2) we get
\[
 n=L+|F|\le2L+d+S_U-S_X-S_R .
\]
Combine with (5), choosing epsilon sufficiently small for any given η>0. Nonnegativity of the original upper-bound numerator licenses the multiplication by \(1/(1-\epsilon)\). We obtain
\[
              \boxed{n\le(3+\eta)(d+S_U)+(1+\eta)S_X-3S_R+C'_\eta q.}   \tag{6}
\]
In particular \(n\le(3+\eta)(S+d)+C'_\eta q\), sharpening the coefficient 5 from Pass 415 and 7 from Mabel's all-scale result. More importantly, in the **same actual maximum packing** the large exterior high-degree vertices not participating in any selected short route make the remaining budget smaller, not larger. If all large-surplus vertices are outside the packing, then only the surplus on the selected routes enters with positive coefficient about one. This can be combined with independent high-incidence restrictions but does not assume a high-minimizing packing or a bound on the high labels. A q-linear supply is already known by Mabel's independent short-cycle argument; this inequality is a structural restriction, not an absolute cap on q, M, or the original counterexample size.

## 4. Verification and remaining direction

[Exact certificate](Pass416Certificate.json), [independent checker](Pass416Control.js), [receipt](Pass416Control.json). The checker verifies all entries' inductive transition inequalities and positive-state compatibility conditions, directly checks the negative fixture, and exercises 6,000 arbitrary-degree exterior forest-token fixtures (4,816 noncubic). No repository code was executed when constructing these checks. The proof of the marked-forest theorem rests on the finite inductive certificate and the pruning argument, not on those random fixtures. The global graph implications additionally use the written cross-scale theorem from Pass 415. No Lean replay of the table or of the graph theorem is asserted.

Next target: exploit (5)–(6) with a maximum packing minimizing the packed high contribution, or force the selected short routes to miss a large fraction of the exterior high surplus. In particular the difficult high-degree escape has to remain tied to real eligible return routes or to packed parents; it cannot hide entirely in the residual forest. Large banks of bounded-size parents and high packed surplus are still possible under the current proved restrictions.
