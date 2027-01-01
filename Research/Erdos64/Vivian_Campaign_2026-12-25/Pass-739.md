# Pass 739 — robust switch regeneration, short routing, and actual donor-pocket absorption

1 January 2027 UTC. **Erdős #64 remains OPEN.** Pass 738 supplied many actual independent one-/two-step length switches in slowly growing near-cubic regions. This pass develops the routing infrastructure needed to use them: a weakly expanding low-deficit core, a regenerating large switch reservoir after arbitrary sparse deletions, short paths between sufficiently accessible sets, and a laminar geometry for the pockets that can trap a switch's attachment labels.

There is also a real path assembly result for nested cycle separators, and, conditional on an established written terminal comparison from Mabel's work, a replacement switch for clean two- and three-exit closures. None of these results assumes that distinct switch labels can already be routed along one common cycle.

## 1. Selecting a low-deficit expanding core

Let H be a true order- and edge-minimum dyadic-free graph in the ordinary or one-defect class. Write
$$
 Z(G)=\sum_{v\in V(G)}(3-d_G(v))_+,\qquad
 X(S)=\sum_{v\in S}(d_H(v)-3)_+.
$$
Use the absolute constant κ=1/10000 and the decreasing function
$$
                         f(t)=\frac{\kappa}{1+\log t}.
$$
If H itself satisfies Z(H)≤|H|f(|H|), select a nonempty induced graph K=H[U] of minimum order u subject to Z(K)≤uf(u). The eligibility holds for the ordinary minimum and for a sufficiently large one-defect minimum. We make no unsupported claim on how large the resulting core must be. Below, the asymptotic routing and reservoir conclusions concern cores of sufficiently large order.

The minimum-deficit-core selection is inspired by [Ma's Lemma 2.1](https://arxiv.org/html/2612.42014v1); the needed short expansion derivation is included here and does not depend on the large-girth theorem of that preprint.

For S⊂U with 0<s=|S|≤u/2, put T=N_K(S)\S, t=|T|. If t≥s/2 the desired conclusion is immediate. Otherwise A=S∪T has order less than 3u/4 and B=U\S is also a proper nonempty set. Every vertex outside T keeps all its K-neighbors in the one child containing it. The vertices of T contribute at most six to the combined deficits. Thus
$$
                     Z(K[A])+Z(K[B])\le Z(K)+6t.
$$
By the minimum-order choice, both smaller induced graphs violate the cutoff. Monotonicity of f therefore gives
$$
 \begin{split}
 6t&>(s+t)f(s+t)+(u-s)f(u-s)-u f(u)\\
    &\ge s(f(3u/4)-f(u))\\
    &\ge \frac{s\kappa\log(4/3)}{(1+\log u)^2}.
 \end{split}
$$
The last step is direct subtraction of the two reciprocals. In particular,
$$
 \boxed{|N_K(S)\setminus S|\ge\alpha|S|,
       \qquad\alpha=\frac{\kappa\log(4/3)}{6(1+\log u)^2},
       \quad 0<|S|\le u/2.}                                  \tag{1}
$$
This is a vertex-expansion theorem for a small-deficit core, without a maximum-degree assumption. In particular K is connected. It is not a fixed α independent of the order; its deterioration is only logarithmic squared.

For its actual ambient edge cut c_H(U)=e_H(U,V(H)\U), each vertex satisfies
$$
 d_H(v)-d_K(v)\le (3-d_K(v))_++(d_H(v)-3)_+.
$$
Summation yields
$$
                          c_H(U)\le Z(K)+X(U).                \tag{2}
$$
Consequently if X(U)≤u/10000, then X(U)+c_H(U)≤3u/10000. This is the near-cubic expansion-core case considered by the following reservoir theorem. If instead X(U)>u/10000, considerable ambient high-degree surplus is already concentrated inside a low-deficit expanding core. That branch remains separate. In a cubic true minimum we always have X(U)=0.

## 2. Robust regeneration after arbitrary sparse deletions

A standard expansion consequence has particular value for actual physical routing. Let D⊂U, d=|D|<αu/4. The residual graph K-D has a unique component V of order v>u/2. Indeed if every component had order at most u/2, we could union components until their total lies in [u/4,u/2] (take an individual component of that size if one exists). Such a union has all its external K-neighbors in D, contrary to (1). The union of all components other than V has size at most u/2 and its neighborhood also lies in D, so it has at most d/α vertices. We obtain
$$
                         u-v\le d+d/\alpha.                   \tag{3}
$$

There is a useful exact cancellation when passing to a smaller region. For any V⊂U,
$$
 \begin{split}
 c_H(V)&\le c_H(U)+3|U\setminus V|+X(U\setminus V),\\
 \boxed{X(V)+c_H(V)}&\boxed{\le X(U)+c_H(U)+3|U\setminus V|.}  \tag{4}
 \end{split}
$$
Indeed the new outward edges are incident to removed sites, whose total ambient degree is at most their count times three plus their surplus. The surplus of those removed sites disappears from X(V), exactly canceling that additional term. This is why arbitrary high degrees at deleted sites need not impose an extra loss on the near-cubic reservoir budget.

Suppose X(U)≤u/10000, and delete **any** set of sites satisfying
$$
                         d\le\alpha u/20000.
$$
Then (3) gives v≥0.9999u, and (2),(4) give
$$
     X(V)+c_H(V)\le6u/10000\le v/1000.
$$
As long as 0.9999u≥32(g(u)+11), where
$$
                 g(w)=2\lceil\log_{3/2}(w+1)\rceil+1,
$$
we can apply the elementary private-switch theorem of [Pass 738](Pass-738.md) directly to the actual induced graph H[V]. It supplies
$$
          \boxed{k_{\rm new}\ge\frac{0.9999u}{144(g(u)-1)}}    \tag{5}
$$
private one-/two-step switches with their two degree-three labels fully inside V. Each has exactly one neighbor in the new donor union and retains two actual neighbors in V outside that union. Previously deleted sites are avoided altogether.

This is a regeneration statement, not merely a bank of switches chosen once. For sufficiently large u, any fixed polylogarithmic-size set of previous used paths or protected sites lies within the deletion budget. We do not need to know that set in advance. The new switches are found in the giant component, although deleting their own bodies can still trap their labels in smaller components. That distinction is addressed below.

## 3. Short actual routes between sufficiently accessible sets

Still with d<αu/4, take two sets A,B in K-D of respective sizes at least max{1,ceil(2d/α)}. As a reached set in K-D grows and has size s≤u/2, it acquires at least αs-d≥αs/2 new sites on the next step. Hence each of the two sets grows past u/2 after at most
$$
                  h=1+\left\lceil
                    \frac{\log u}{\log(1+\alpha/2)}
                         \right\rceil
                       =O((\log u)^3)
$$
steps. The two grown sets intersect. So there is an actual path, avoiding D, with one end in A, one in B and length at most 2h. This is a short routing bound with a precise access condition: if a label can already reach a sufficiently large set while avoiding previous reservations, this estimate completes the connection cheaply. It does not supply that access from an individual label automatically.

## 4. The small components trapped behind individual donor cycles are laminar

Let C be a donor body (the vertex set of one of the actual induced cycles from Pass 738). Suppose g=g(u)<αu/4, which holds for sufficiently large u. Delete just C from K. By (3) there is a unique giant G_C of order greater than u/2. Let P_C consist of all other vertices outside C and the giant, and let
$$
                      R_C=C\cup P_C.
$$
Then
$$
                  |P_C|\le |C|/\alpha,\qquad
                  |R_C|\le g(1+1/\alpha).                    \tag{6}
$$
Each component of P_C touches C because K is connected. A chosen donor label outside C is unusable for direct access to the giant if it belongs to P_C. Thus R_C is the actual closure containing the donor and every pocket it cuts off from the large remainder.

**Laminarity lemma.** For vertex-disjoint donor cycles C,D, their closures R_C,R_D are either disjoint or strictly nested. In the latter case the inner closure lies entirely in the outer pocket, not partly on the outer cycle.

Proof: because D is connected and disjoint from C, it lies entirely in one component of K-C. If D⊂P_C, the giant G_C is unaffected by deleting D and remains connected with more than u/2 sites. Hence G_C⊂G_D. Moreover C is connected, disjoint from D and touches G_C, so C⊂G_D as well. Therefore R_D⊂P_C. There is the symmetric case with C,D exchanged. Otherwise each donor lies in the giant of the other. Every pocket component of C is disjoint from D and attaches to C, which lies in G_D, so that pocket component also lies in G_D. Accordingly R_C⊂G_D and the closures are disjoint.

This proves laminarity using actual components and actual cycle bodies, not an abstract nesting assumption.

For a family of q pairwise disjoint donor cycles, a strictly nested chain of their closures has depth at most g(1+1/α)/3, since all the disjoint donor bodies in the chain lie in its largest closure and each body contains at least three sites. By dividing the family into depths in the laminar forest, there is an antichain of disjoint closures of size at least
$$
                   \frac{q}{\lceil g(1+1/\alpha)/3\rceil}.
                                                               \tag{7}
$$
In particular a reservoir on the order of u/log u gives on the order of u/(log u)^4 pairwise disjoint bounded-size closures. This separates many individual pocket obstructions rather than allowing them to be charged repeatedly to the same interior region.

### Sharper bound when a pocket has little deficit

All K-neighbors of P_C lie in R_C. Thus the total deficit of H[R_C] is at most the deficit of these pocket sites in K plus 3|C|. Since R_C is proper in U, minimality gives, with r=|R_C| and z=Σ_{v∈P_C}(3-d_K(v))_+,
$$
                   r f(r)<z+3|C|\le z+3g.
$$
For a=(z+3g)/κ≥1 this means r/(1+log r)<a. Because the ratio is nondecreasing for r≥1, and at r=2a(1+log(2a)) it is greater than or equal to a, we obtain
$$
                      r<2a(1+\log(2a)).                      \tag{8}
$$
This is a size bound on the particular closed obstruction. If the pocket contains no degree-deficit mass of K, the closure has size O((g/κ)log(g/κ)), smaller than the general O(g/α) bound. For a disjoint antichain, the deficit masses used in this accounting are also disjoint. We do not infer that every closure is clean or has few exits from this estimate alone.

## 5. Nesting produces simultaneous actual path choices

There is a separate benefit of the nesting branch in the cubic case. Suppose the strict laminar chain is R_{C_1}⊃R_{C_2}⊃...⊃R_{C_l}, and each outer donor C_i has ambient degree three at every vertex. This holds in a cubic true minimum. Choose an actual simple path in K from a vertex of C_l to a vertex of G_{C_1}.

For each i<l, the starting point lies in the pocket of C_i, and the final point in its giant, so the path must cross the actual cycle C_i. Since both ends of this crossing are outside that cycle, it must meet at least two distinct cycle vertices: an ordinary cubic vertex on an induced cycle has only one edge outside that cycle, whereas crossing through just one vertex would require two distinct outside edges.

Process the outer cycles in order from outermost to innermost. For each C_i replace the part of the current path between its first and last contact with C_i by either simple arc between those two contact vertices. This produces an actual simple path since no C_i vertex occurs outside the replaced portion. Every deeper donor has already been crossed before the first outer contact: the starting point is in its pocket, while the outer body is in its giant. After leaving the last outer contact the path cannot return to this outer pocket without meeting that body again. Therefore replacing the current segment does not lose the necessary deeper crossings, and the later inner replacements do not intersect an already fixed outer arc.

This yields a simultaneous bank of independent arc replacements **on one actual physical path**, one for every outer donor on the nesting chain. A cycle of odd length contributes a nonzero odd length difference; an even cycle may contribute a positive even difference or zero in its exactly antipodal case. The two chosen arcs need not be the near-antipodal pair of Pass 738, so we make no general claim that their differences are one or two.

Thus nested donor closures, instead of only constituting a nuisance for exterior routing, give a concrete simultaneous-path structure. This does not give an exterior bypass of that whole path in K, nor a single cycle containing the desired choices. High-site crossings can use two exterior edges at one vertex, so the asserted arc bank is restricted to the indicated low-only bodies.

## 6. Repairing a trapped attachment by absorbing a clean few-exit closure

This step uses the written terminal comparison from Mabel's pinned work, not an independently Lean-verified input. In [terminal_comparison.md at 4f1a319](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md#no-fixed-congruence-for-terminal-lengths), the proof of the terminal difference-gcd statement supplies two actual simple terminal paths differing in length by one or two in a smaller dyadic-free graph with two roots of degree at least two, all other vertices of degree at least three except possibly one bivalent. The comparison order N is the least one-defect order. The unrestricted minimum order n satisfies N≤n≤2N−1 by the same written exact reduction.

Take one of the actual closures R_C from Section 4. Assume it is **globally clean**: no site of R_C has an original H-edge to outside U. Suppose its actual original exterior edges consist of two or three exits, at distinct inside sites, with distinct outside labels of original degree exactly three whose full stars lie in U. Exclude the genuine defect in the three-exit case; in the two-exit case it can be allowed as a third low site provided the two chosen roots still have degree at least two.

All exits here are to the current giant G_C. Because g<αu/4 and α<1, (6) implies |R_C|<u/2≤n/2<N (or directly smaller than the one-defect H). Its induced graph is dyadic-free. The two chosen distinct terminal sites have internal degree at least two, since they each lose just their own cut edge. All other sites have full degree except possibly the third outlet's site in the clean three-exit case, or the permitted separate defect in the two-exit case. So the terminal theorem applies to the actual body R_C and the chosen pair of roots.

Choose the two actual simple paths of lengths differing by one or two and append their actual cut edges. This makes a new private switch between the corresponding exterior giant labels. Each chosen label has exactly one edge into this whole closure, because the full exit list had distinct labels, and it retains two other actual neighbors in U. Thus the formerly trapped attachment is repaired by **absorbing the entire pocket**, not by pretending its original roots are connected to the outer graph.

This procedure can be made simultaneous on disjoint qualifying closures from (7). For a chosen label in one closure's exterior, it may lie in another closure (one possible conflict), and at most two of its other neighbors may lie in other closures (two more conflicts). Coincident labels are covered by the neighbor conflicts since each is adjacent to its own body. So q such repaired switches have a conflict graph of at most 6q edges. The same random local-minimum argument as in Pass 738 gives an independent subset of at least q/13, with distinct labels, bodies avoiding other labels, and two residual neighbors per label.

This repair is a real new route choice on the physical induced closure. It does not say every closure has only two or three exits or is clean. Dirty closures, repeated exterior labels, or four-or-more-exit closures remain separate obstructions. It also does not say that the repaired labels have already acquired a large protected access region after simultaneous deletions.

## 7. Exact remaining access problem

We now have several compatible pieces:
* a general weakly expanding low-deficit core;
* genuinely near-cubic private-switch regeneration after arbitrary sparse prior deletions, inside the actual surviving giant;
* logarithmic-cubed routes between sufficiently large accessible sets;
* disjoint localizations of trapped labels, or nested bodies making real simultaneous path choices;
* repair of clean few-exit closures into real one-/two-step switches, under the stated written terminal theorem.

The missing step for the near-cubic core is a sufficiently large family of switches whose two labels can be given protected large-access regions in the same residual core, even after avoiding the already reserved bodies and used routes. A label retaining two residual neighbors does not by itself supply this property; both neighbors may lie in a small pocket. The closure theorem and laminarity isolate precisely where that issue occurs. The high-surplus-core alternative is another unresolved branch.

The full conjecture, unconditional fixed radial multiplier, radius-seven floor and vertex ceiling all remain open.

[Deterministic controls](check_pass_739.js), [receipt](check_pass_739.txt) verify the elementary expansion/regeneration constants, 15,876 pairs of structured pocket regions, and 4,590 independent actual arc choices in 510 paths through synthetic nested cycle bodies. The proofs above establish the general elementary claims; these controls are not a graph census or an independent reproof of the imported terminal comparison.
