# Pass 222 — A ceiling with monochromatic hubs and an opposite-degree Ramsey bound

**Status:** The unrestricted Erdős–Gyárfás conjecture remains open. This pass improves the conditional order ceiling of [Pass 221](Pass-221.md) by charging the **number** of high sites in one color rather than their total degree excess. It also gives a very crude finite bound for the previously untreated case of four high columns in the tight bipartite exterior. The results are written deductions under the cited inputs, not a numerical unrestricted ceiling.

Principal branch at the start: [54a49e0](https://github.com/EvanDashRust/Conjecture-Killers/commit/54a49e0e511366d852cdb925e6a8f142d2ae45d4). Use [high_opposite.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/54a49e0e511366d852cdb925e6a8f142d2ae45d4/Research/Erdos64/work/astra63/high_opposite.md), [three_high.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/54a49e0e511366d852cdb925e6a8f142d2ae45d4/Research/Erdos64/work/astra63/three_high.md), and [one_high.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/54a49e0e511366d852cdb925e6a8f142d2ae45d4/Research/Erdos64/work/astra63/one_high.md).

## 1. A monochromatic-hub upper bound

Let H be a smallest one-defect witness, of order N, as in [terminal_comparison.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/54a49e0e511366d852cdb925e6a8f142d2ae45d4/Research/Erdos64/work/astra63/terminal_comparison.md). Thus H is simple, dyadic-free, 2-connected, and has minimum degree at least two with at most one bivalent. Let Z0 be a nonempty set containing the possible defect, with X=H-Z0 bipartite, and P=N_H(Z0)∩V(X). Suppose Y is a subset of **one color** in X and F=X-Y has maximum degree at most a fixed Delta≥3. Write t=|Y| and h=1+|Z0|+|P|+t.

**Theorem.** There is a constant K_Delta, independent of all degrees at Y and of N, such that

    N <= K_Delta h.                                                 (1)

In particular no bound on the total excess at Y is required. The constants used here are the principal's written bounded-degree [linear-loss theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/54a49e0e511366d852cdb925e6a8f142d2ae45d4/Research/Erdos64/work/astra63/linear_loss.md), with constant C_Delta, and its [many-hubs version](https://github.com/EvanDashRust/Conjecture-Killers/blob/54a49e0e511366d852cdb925e6a8f142d2ae45d4/Research/Erdos64/work/astra63/many_hubs.md), with constant M_Delta. Their constants have not been made numeric.

### 1a. Mark the terminal-free leaf regions

Start by marking P∩F. In each component of F with a cut vertex use its block-cut tree. For each leaf block, write x for its unique cut vertex and U for the open block (all its vertices other than x); U is connected, including singleton open bridge blocks. Add a single mark to U if it has no mark in P. In components of F with no cut vertex add enough arbitrary marks to give two marked sites, or one if the component is a singleton. Call the final mark set Z_F.

Then every nonempty U'⊆F-Z_F has at least two outside neighbors in F. Indeed every component of F contains a mark, and every nonempty component remaining after deletion of any one site contains a surviving mark. In a cutvertex component this last fact follows from the leaf blocks in the corresponding branches of the block tree; deleting a noncut site keeps the component connected and at least two distinct marks were present. For a component that was a single block the mark count handles the same possibilities. A set with boundary zero or one would be a union of components after deleting that boundary, contradicting the mark property.

It remains to count these marks without a degree bound on the deleted hubs. Consider the following disjoint-interior collection of bodies:

* an unmarked whole component of F that has no cut vertex;
* the open interior U of a leaf block of F with no site of P in U, with its joint x.

Each U has its original H-stars when counting edges to its possible joint x and to the actual labels Y. It has no edge to Z0, since U misses P. In the latter case its only F exit is x. In the former case it has none. H is 2-connected and Z0 is nonempty, so a body with a joint has at least one actual Y-label incidence, and one without a joint has at least two distinct labels. Every interior vertex has degree at least three in H. The labels of every body belong to the same original color.

### 1b. Fold the single color; the parity descent pays for all but boundedly many large bodies

For a body U keep the edges at U and its possible joint x, and replace all Y ends by one fresh apex in the color of Y. This is a *bipartite* auxiliary graph, because Y is monochromatic. A duplicate edge gives the actual price-two path between two different label sites through one U site. If the graph is simple but contains a dyadic, that cycle uses the apex (before the fold its other edges were physical). The cycle opens to an actual path of the same power length between two labels, with interior in U and possibly x. Equal original labels would give an actual dyadic in H. Thus these failures supply genuine different-label openings.

Suppose instead the fold succeeds. In a body without a joint the apex has degree at least two, and every other vertex retains degree at least three. Its size is strictly below N, contradicting the minimum. Indeed the body avoids Z0 and has at least two distinct Y labels before replacement. In a body with joint, only the apex and x may have degree one or two. Retaining the bipartite core after pruning leaves leaves at most two bivalent sites and no smaller degree. The core is nonempty: the sum of degrees is at least 3|U|+2, and in the simple fold that has |U|+2 vertices this is strictly more than twice the tree edge count. If |U|=1, simplicity already prevents its full degree three, so it would have been a duplicate case. The number of low-degree sites does not grow in leaf pruning, because deleting one leaf can create at most one new deficient neighbor. A core with zero or one bivalent immediately contradicts minimality. If it has two bivalent roots, the parity double from Pass 221 gives a smaller one-defect witness unless

    2|U|+3 >= N.

In the parity double, identify one pair of corresponding roots in two disjoint copies and join the other pair by one edge; every crossing cycle is odd, as the two root-to-root paths have the same parity. This works with or without the roots in the same color. The fold plus subsequent prune is bipartite, precisely because all actual labels were the same color. We have included x as a possible defect, not assumed it has its other physical incidences.

The open bodies under consideration are disjoint across leaf blocks and whole components. If N>10, at most two of them have order ≥(N-3)/2. Thus all but at most two successfully folded bodies are excluded. These large exceptions may be marked without knowing their internal size.

### 1c. Charge the opening count logarithmically in the ratio N/t, then absorb the logarithm

Pick one opening for every failed body. At a given joint x at most Delta different leaf bodies meet there, since each contains an F neighbor of x and these neighbors are distinct. Retain one failed body per joint and retain every failed jointless body. Their selected opening interiors are disjoint: open bodies are private, no leaf joint lies in another open leaf, and selected joints are different.

For each fixed power D≥2 project the selected openings of price D to a simple graph on Y. Two equal unordered endpoint pairs would physically close to a 2D-cycle. Every simple logical dyadic cycle lifts to a physical dyadic by the private interiors. Hence the logical graph is 2-degenerate: a subgraph of minimum degree three would itself be a smaller dyadic-free witness on at most t<N vertices. In particular it has at most 2t edges. The number of selected openings at that price is also at most N/(D-1), by charging their distinct interior vertices. When t≥1, summing

    min(2t,N/(D-1)) over dyadic D>=2

gives at most 2t(log_2(2N/t)+1). Split at D<=2N/t, charge 2t for each small power, and use D-1>=D/2 and a geometric series for the rest. For t=0 there are no different-label openings and the estimate is read as zero. Using the unrestricted N/(D-1) plus fixed-price count, rather than summing O(t) over **all** powers through N, is what yields a linear ceiling instead of just N=O(t log N).

Undoing the choice of one body per joint loses at most Delta. Each unmarked whole component cost at most two new marks; each open leaf cost one. Components of F with no cut vertex that already had a site of P cost at most one extra mark, at most |P| in total. Thus, allowing slack for the large success exceptions, for N>10,

    |Z_F| <= 2|P| + 4 + 4Delta t(log_2(2N/t)+1).                    (2)

Small N is trivial for the final ceiling.

### 1d. The three-neighbor condition away from the hubs is automatic in a large minimum

The other hypothesis of the many-hubs theorem says that for every nonempty U'⊆F-Z_F missing the set of F-neighbors of Y, the F-boundary has at least three sites. Suppose otherwise. Choose a connected component in F minus its at most two outside neighbors. It has no neighbor at Y, no site of P, and hence all its H incidences are internal except for these F-neighbors. It must have exactly two actual boundary sites by 2-connectivity of H and the preceding two-neighbor mark property.

Among all such components disjoint from P and the F-neighbors of Y (not merely from the added marks), choose one of smallest order. As in Pass 221, take its two boundary poles and add the cap edge if missing. The resulting graph is a simple 3-connected host: after a two-site deletion, a component avoiding the surviving poles would be a strict smaller component of F minus those two sites, still missing P and Y-neighbors. If the whole U survived it could not be disconnected from any surviving pole, because both poles have actual neighbors in U. Both poles are joined by the cap when they survive. The interior U has maximum degree at most Delta and misses incidences only to these two boundary vertices, at most 2Delta sites. Therefore |U|<= C_Delta(1+2Delta) by the linear-loss theorem. The physical U plus the poles is bipartite and all its U-stars are full. Prune any leaves at the two poles and apply the parity double of Pass 221. This gives

    N <= 2 C_Delta(1+2Delta)+3.                                     (3)

This bound is already a ceiling. If N exceeds it, the required three-neighbor condition holds. No 3-connectivity of H, F, or X has been assumed. The host here is the small capped graph constructed for this purpose.

### 1e. Apply the many-hubs theorem

Use J=X, hub set Y, F=X-Y, neighbor set B=N_X(Y)∩F, and the marks Z_F. All hypotheses of the many-hubs theorem have just been verified, so |F| <= M_Delta(1+t+|Z_F|). For N above (3) and 10, substitution of (2) gives

    N <= |Z0|+t + M_Delta(5+t+2|P|+4Delta t(log_2(2N/t)+1)).       (4)

For t=0 read the logarithmic term as zero. Let x=N/h and suppose x≥1. For 0<t<=h, t log_2(h/t)<=h (the function r log_2(1/r) has maximum less than 1). Consequently

    t(log_2(2N/t)+1) <= h(log_2(2x)+2).

Writing A=1+M_Delta(5+8Delta), B=4Delta M_Delta, (4) yields x<=A+B log_2(2x). For x≥1, log_2(2x)<=3 sqrt(x), by ln u<=u-1 for u=√x. Thus x<=A+3B√x<=A+x/2+9B^2/2, giving x<=2A+9B^2. Take

    K_Delta = max{10, 2C_Delta(1+2Delta)+3, 2A+9B^2}.

This proves (1). The two cited constants are non-effective, so this formula is a mathematical ceiling, not a numerical census threshold.

## 2. Consequence for a tight bipartite exterior with very few high sites on either one side

Take the genuine one-defect H with q,s,t removed as Z0. Its tight bipartite exterior X has four bivalent sockets of alternating colors, all other sites of degree at least three, and independent high sites. P consists of the four sockets. Let Y be all high vertices of the first color, |Y|=t. If the opposite-color degrees are bounded by Delta, (1) gives

    N <= K_Delta(t+8).                                             (5)

In particular if one part has 1≤t≤3 high sites, the principal's high-opposite and three-high theorems show **all** high vertices in the other part have degree four, regardless of their count. Thus Delta=4 after deleting Y, and

    N <= 11 K_4.

This is a fixed ceiling in a strictly larger class than the Pass 221 bounded-total-excess ceiling. It does not require the opposite high count or the total excess to be bounded. The t=0 case of the tight exterior has no high vertices in either part by equality of degree sums. Equation (5) still applies with Delta=3, though earlier finite projection results already excluded that case.

More generally the theorem asserts a linear lower bound on the number of high sites on either color, in sufficiently large minima when all opposite-color degrees have a fixed bound. The obstruction when both colors contain unbounded degree sites is not addressed by a monochromatic fold.

## 3. A Ramsey bound for the opposite degrees when four columns are high

Here is a finite extension of the principal's one-, two-, and three-high comparisons in a less sharp form. Suppose X has the tight bipartite hypotheses of high_opposite.md, with **exactly four high columns**. Then every row degree is bounded by an absolute finite constant. The bound is enormous; unlike the principal's three-column theorem this does **not** show it is at most four.

Use the deletion and two tests of high_opposite.md. If a row z has degree r≥5, choose r distinct neighbor indices, with two-row sums s_i. In the binary incidence quotient W and high-column coordinate space U=U_1⊕...⊕U_4, the dimension is dim W=dim U-4. An edge block means coordinate weight one or two, equivalently a two-symbol even subset using a dummy symbol. Test 1 says every nonzero representative of zero or a pair sum s_i+s_j, i≠j, has at least two edge blocks; every pair sum is nonzero. Test 2 says every s_i and each physical row label is admissible (all representatives of itself and of its shifts by a pair sum have at least one edge block).

For any triple i,j,k the kernel of (u,ε,η)↦φ(u)+ε(s_i+s_j)+η(s_i+s_k) projects injectively into U and has dimension at least six. Constraining any three edge indicators to zero leaves only zero on the projected kernel. Their quadratic equations over F2 bound its dimension by six by the same polynomial-sum argument as the principal. Hence the map is onto for every triple; with ≥5 indices the quotient by φ(U) must have dimension zero (if dimension one, three images coincide; if two, a pair coincides, and the differences from that triple fail to span). So C=ker φ has dimension four.

The edge-in-each-specified-block observation of three_high.md holds unchanged: for any admissible x, any block j and any triple, its representatives including shifts zero and the three pair sums give an affine translate of the six-dimensional kernel. The product of the three other factors (1+q) has sum one on the kernel and on every translate, because its degree is at most six and translation does not change the top coefficient. Some representative has no edge in the other blocks, so admissibility requires an edge in block j.

### Homogeneous pair colors

Choose representatives Q_i of s_i+s_0. Color each unordered pair i,l by, for each of the four blocks, whether Q_i^j=Q_l^j, together with its sixteen activity bits: whether Q_i^j+Q_l^j+ψ_j(c) is an edge, for each c∈C. Here ψ_j denotes projection of C to block j. There are at most q=2^68 colors. If r is at least the multicolor clique Ramsey bound R_q(700), a set of 700 indices has one common pair color. A crude explicit bound is q^(700q+2) by the usual greedy forward-monochromatic sequence of 700q vertices and pigeonholing its outgoing colors. Work on this homogeneous set.

Each block is constant on the set, or has all distinct Q-values. For any distinct-valued block which is active at a direction c on all pairs, write J=ψ_j(c). If J is nonzero then |J|<=6 (sum the three translated edges of a triangle of indices). With a base index fixed the 699 different vectors e_i=Q_i+Q_base+J are edges, and every e_i△e_l△J is also an edge. At any symbol w of these edges, at most |J| edges have their other end in J, and at most one has its other end outside J. Otherwise the two edges with outside ends give a symmetric difference disjoint from J of size two, which becomes too large on adding nonzero J. Thus their edge graph has maximum degree at most 7. At most 42 edges meet J and at most one edge can avoid J (the symmetric difference of any two distinct edges avoiding J has size two or four disjoint from J). This contradicts 699 edges. Hence J=0. In every distinct-valued block active at any c, the pair differences are therefore edges at c=0 too, and the activity directions are exactly the zero-image directions of ψ_j.

Call the subset of such active varying blocks V. Other blocks are constant or never active. At c=0 a constant block is not active, so |V|≥2 by Test 1. For each j∈V, the edges giving differences from the base form a pairwise intersecting family of size 699, hence a star (a non-star pairwise-intersecting family of different edges is a triangle). Name the star symbols by the 700 indices. Then a pair difference in that block is exactly the edge {i,l}.

### Exclude two, three, and four active varying blocks

Write v=|V| and L for the remaining block set, size 4-v. For c∈C nonzero, if no block in L is an edge, none of these blocks is active at c (constant blocks are active precisely at edge images and the others never active). Test 1 at any pair forces at least two active V blocks, all with ψ_j(c)=0. Also Test 1 on c itself forces at least two edge blocks. Thus for v=2 or 3 this is impossible. We conclude that

    ∏_{j∈L}(1+q_j(ψ_j(c)))

equals one on C exactly at c=0 in those cases. If v=3, this polynomial has degree at most two, and its sum over the four-dimensional C is zero, contradiction. If v=2, it has degree at most four, and its sum is one; the sum on any translated set of the block forms remains one. Hence for any translate there exists a c making **both** L blocks nonedges.

Now construct a shift of an admissible s_i at which no V block can be an edge for ANY representative. Choose reps V_i=V_base+Q_i+Q_base in U. For each V block, by the edge-in-each-block property applied to s_base and one triple, we may shift V_base^j by some ψ_j(c_j) so that the resulting vector has weight at most four: a pair shift is itself an edge or zero. Do this locally in each V block as a bookkeeping change; we are not asserting these separate shifts give a single global representative. All other V_i^j differ from this locally shifted V_base^j by the star edge {base,i}, so have weight at most six.

In each such block exclude the base symbol, the at most four symbols of the locally shifted base vector, and all symbols occurring in ψ_j(c) of weight at most ten. There are at most 16 such images, so at most 165 excluded indices per block. Across the at most four V blocks this excludes at most 660 of the 700 indices. Choose three distinct remaining indices i,a,b. For the coset s_i+s_a+s_b, the local representative in any V block is the shifted base plus {base,i} plus {a,b}, plus an image of C (the local bookkeeping shift permutes possible c values). Before adding that last image the weight is at most eight. If the image has weight greater than ten the result has weight greater than two. Otherwise the three free symbols i,a,b survive, and again the result is not an edge. This works for every c and each V block, with no compatibility of the local bookkeeping shifts required.

For v=4 this directly contradicts admissibility. For v=2 the translated parity-sum result for L supplies one actual c making both L blocks nonedges; the V conclusion holds for that same c. This also contradicts admissibility. All possible v have been ruled out.

Thus when t=4 no row can have degree at least R_q(700), with q=2^68. This is an extremely weak bound, obtained by a general Ramsey argument rather than a new finite case closure at degree five. It is independent of all column degrees and order. It proves that in the tight bipartite exterior with at most four high sites on one side, deleting the high rows of that color leaves a graph of bounded maximum degree B=max{4,q^(700q+2)}. Apply (5) to obtain a fixed (non-numerical, since K_B is non-effective) ceiling N<=12 K_B on this new case. The general t≥5 Ramsey patterns with four or more varying blocks and an additional constant-block family are not excluded by this proof.

## 4. Finite checks and scope

The self-contained native JavaScript `MonochromaticHubs222.js` enumerates all labelled graphs of orders five and six, all initial marked sets, all block-cut leaf marking procedures, and all same-color hub choices in square-free bipartite examples. It verifies the two-neighbor condition after marking, private open leaf interiors, joint multiplicity bound, simple label fold and duplicate-incidence detection; a separate explicit six-cycle fixture produces a four-cycle after folding two same-color contacts, lifting to the actual different-label path of length four. These are controls on the graph decomposition and fold interpretation only, not proofs of the quoted many-hubs or linear-loss theorems. The Ramsey bound is written (not a finite census). 

These conclusions concern a bipartite exterior with one monochromatic hub set and bounded residual degree, or the specific tight bipartite algebraic hypotheses. They neither deduce that an arbitrary minimal counterexample has such an exterior, nor bound the numbers of high sites of arbitrary minima. The nonlinear price synchronization and unrestricted degree/odd-structure obstructions remain. The ceiling is conditional but now independent of the opposite high count and high degrees in the removed color.
