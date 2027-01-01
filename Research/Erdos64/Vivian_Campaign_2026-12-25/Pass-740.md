# Pass 740 — robust two-connected core and a sharp clean-pocket exclusion

1 January 2027 UTC. **Erdős #64 remains OPEN.** This pass attacks the specific routing obstruction of Pass 739. There are three principal results:

1. A low-deficit expanding core has a genuinely two-connected block containing all but a vanishing proportion of its vertices, even after arbitrary fixed-polylogarithmic deletions of bounded total degree mass.
2. For an innermost donor of a maximal, minimum-total-length short-cycle packing, **the volume of its entire trapped pocket is at most ten times the core degree-deficit mass in that pocket.** In particular an innermost pocket with no degree-deficit sites cannot exist. The proof allows arbitrary high degrees.
3. In the cubic branch this gives many switches with both labels in their exterior giant, unless the donor closures form a long nested chain. In the latter case there is an actual single path containing simultaneous **nonzero** arc-length choices through the outer donors.

The remaining routing issue is simultaneous protected access for the accessible labels, or a real cycle closure of the nested path. These results are elementary given the earlier true-minimum framework and irregular Moore estimate; they do not depend on Ma's unverified large-girth interval theorem.

## 1. A tunably low-deficit expanding core

Let H be an order- and edge-minimum dyadic-free graph under the ordinary or one-defect degree requirement, and let N be the one-defect minimum order. We use the exact comparison N≤|H|≤2N−1 for the ordinary minimum, as proved in [Mabel's terminal_comparison.md, exact reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/terminal_comparison.md#exact-reduction).

Set κ=1/10000 and fix an integer p≥3. Define
$$
                       f(t)=\frac{\kappa}{(1+\log t)^p}.
$$
For any graph J let Z(J) be the sum of its positive degree deficits relative to three. As in Pass 739, provided H is eligible, choose an induced nonempty K=H[U] of minimum order u with Z(K)≤uf(u). For an ordinary true minimum H this eligibility is automatic. For a one-defect minimum require its order to be large enough. The following asymptotic statements also require u sufficiently large for the fixed κ,p and deletion exponent; we do not assert that an unspecified first finite counterexample necessarily meets such thresholds.

The overlap proof in Pass 739 applies unchanged to this f. For fixed a in (0,1),
$$
         f(au)-f(u)\ge\frac{\kappa p\log(1/a)}
                                  {(1+\log u)^{p+1}},
$$
by integrating its derivative on [au,u]. Thus K has vertex expansion
$$
 \boxed{|N_K(S)\setminus S|\ge\alpha|S|,
        \quad\alpha=\frac{\kappa p\log(4/3)}{6(1+\log u)^{p+1}},
        \quad 0<|S|\le u/2.}                                 \tag{1}
$$
In particular K is connected. The point of the tunable fixed exponent p is to make the core's degree-deficit density as small as an inverse power of log u while preserving an inverse-polylogarithmic expansion guarantee.

## 2. After sparse deletions, almost all the core lies in a two-connected block

Let D⊂U have order d and total ambient degree mass at most a fixed power of log u. In the cubic case a polylogarithmic order bound alone suffices. Assume u is large enough that d<αu/4.

By the giant-component argument of Pass 739, K-D contains a unique giant V of order v>u/2, with
$$
                    u-v\le d+d/\alpha.
$$
We use V also for its induced graph. Its actual truncated deficit satisfies
$$
             Z(V)\le Z(K)+\sum_{x\in D}d_H(x)
                    =O(u/(1+\log u)^p)+\operatorname{polylog}(u).
                                                               \tag{2}
$$
A vertex in V has no edge to another component of K-D, so only the deleted sites can add to this local deficit.

Consider the block-cut tree of V, including bridges as blocks. Give each articulation node weight one and each block node the number of nonarticulation vertices belonging to that block. Total weight is v. There exists a weighted centroid node whose deletion leaves branches of weight at most v/2; for example move along an edge into a branch of weight greater than v/2 until no such branch remains.

If the centroid is an articulation x, the branches P are the components of V-x. If the centroid is a block B, for each articulation x in B let P be the union of the off-block branches attached there, excluding x. In either case a nonempty branch P has no external V-neighbor except x, and |P|≤v/2≤u/2. In K its external neighbors lie within D∪{x}, so (1) bounds
$$
             |P|\le(d+1)/\alpha,\qquad
             M=1+\lceil(d+1)/\alpha\rceil
                  =\operatorname{polylog}(u).                \tag{3}
$$

**Every such branch costs a degree-deficit site in V.** Otherwise take one of its components, still denoted P, all of whose vertices have degree at least three in V. Restore x. All P vertices retain their actual V-neighbors, and x has degree at least one. If x has degree at least two, this is a full or one-defect dyadic-free graph. If x has degree one, remove x, leaving at most one bivalent vertex and minimum degree at least two. Either is strictly smaller than N, since (3) is polylogarithmic in u and u≤|H|≤2N−1 for an ordinary minimum. For the one-defect minimum itself the same check is immediate. This contradicts the defining minimum N. In particular the original branch had Z_V(P)≥1, where Z_V(P) means the deficit in V summed only on P.

The induced region H[P∪{x}] is a proper smaller set than U. Every P site keeps its V-neighbors there, while x contributes at most three to the deficit. Therefore minimality of K gives
$$
       (|P|+1)f(|P|+1)<Z(H[P\cup\{x\}])\le Z_V(P)+3
                                                   \le4Z_V(P).
$$
Consequently all the disjoint branches in this centroid decomposition have total order at most
$$
 \boxed{w\le\frac{4Z(V)}{f(M)}
       =O\left(u\left(\frac{\log\log u}{\log u}\right)^p\right)
                     +\operatorname{polylog}(u)=o(u).}        \tag{4}
$$
Constants may depend on the fixed exponent p and the polylogarithmic deletion budget. The logarithmic estimate uses log M=O(log log u).

A centroid that is an articulation would have branches covering v-1=u-o(u) sites, contrary to (4). Hence for sufficiently large u it is a block B, whose size is v-w=u-o(u). It has more than two sites, hence is genuinely two-connected. Passing from V to this block loses internal incidences only at articulations of B with off-block branches. Each such branch group costs at least one distinct deficit in V as just proved. Therefore
$$
                  \boxed{|B|=u-o(u),\qquad Z(B)\le4Z(V).}     \tag{5}
$$

This upgrades Pass 739's robust giant component to a **robust huge physical two-connected block**, surviving arbitrary prior deletions of fixed-polylogarithmic degree mass. In a cubic ambient graph the degree-mass premise is automatic for polylogarithmic site deletions. We have not assumed a degree cap for the structural trimming argument itself.

### Expansion inherited by the central block before deletions

For D empty, let B be this large central block, w=u-|B|≤u/8. For S⊂B, 0<|S|≤|B|/2, put T=N_B(S)\S, t=|T|. If t≥|S|/2 there is nothing to prove.

Adjoin to S every off-block branch attached to a vertex of S, giving S^+. Its actual K-neighborhood outside it is exactly T. We have
$$
 |S^+|\le(u+w)/2\le9u/16,\qquad
 |S^+|+t<13u/16<7u/8.
$$
Apply the earlier overlap calculation to S^+∪T and U\S^+. They are proper induced sets; every vertex outside T retains all its K-incidences in its respective child. As before,
$$
 6t>|S^+|\{f(7u/8)-f(u)\}.
$$
Consequently B itself satisfies
$$
 \boxed{|N_B(S)\setminus S|\ge\beta |S|,\qquad
        \beta=\frac{\kappa p\log(8/7)}{6(1+\log u)^{p+1}}.}     \tag{6}
$$
In particular, for a cubic true minimum H, B before deletions is a near-cubic, weakly expanding, two-connected actual region of size u-o(u) and deficit O(u/(log u)^p). Its ambient edge cut c_H(B) is at most Z(B), and its ambient high surplus is zero.

## 3. A sharp innermost-pocket port theorem

Now work in such an expanding block B (the next pocket theorem itself allows high degrees). Put b=|B| and choose
$$
        r=\left\lceil\log_{3/2}(b+1)\right\rceil,\qquad g=2r+1.
$$
Choose a maximum-cardinality family of pairwise vertex-disjoint **induced actual cycles** in B of length less than g, breaking ties by minimum total cycle length, exactly as in Pass 738. Use the full extremal family here, not just the subset that subsequently supplies switches.

For each donor C, delete its body and let G_C be the unique giant of B-C (for sufficiently large u, g<β b/4). Let P_C consist of the other vertices outside C and the giant; let R_C=C∪P_C. By Pass 739 these closures form a laminar family and |P_C|≤|C|/β.

Consider a leaf or **innermost closure** R_C, one containing no smaller closure from this full pack. Write P=P_C and s=|C|. The laminarity lemma implies that no other packed donor body lies in P. Thus
$$
                        \operatorname{girth}(B[P])\ge g.      \tag{7}
$$
Indeed any shorter cycle there would yield a shortest induced short cycle disjoint from every packed body, increasing the packing cardinality.

Let T⊂P be its vertices with a neighbor on C. Each T vertex has **at most one** such neighbor: if some x has two C-contacts and s≥5, the shorter arc between them and their two edges to x give a cycle of length at most floor(s/2)+2<s. A shortest cycle in these actual sites is induced and can replace C without touching any other packed body, reducing total length. For s=3, two contacts give a square using the third triangle site. Length four is forbidden. This is exactly the minimum-total-length license, now available because P contains no other donor body.

There is a considerably stronger restriction.

**Attachment lemma.** The graph B[T] has maximum degree at most one; if s≥7 it has no edges at all.

Proof: let x,y∈T be adjacent, with their unique C-labels a,b. When s≥7, equal labels give a triangle; otherwise the shorter C arc together with a-x-y-b gives a cycle of length at most floor(s/2)+3<s. In either case a shorter induced replacement is possible within C∪{x,y}, contradiction.

If s=6, equal labels give a shorter triangle, label distance one gives a square, and distance two gives a shorter five-cycle. Thus adjacent attachment sites must have opposite labels at distance three. If x-y-z is a two-edge path of attachment sites, the labels of x and z are the same antipode of the label of y. This gives a real square through that common label and x-y-z.

If s=5, adjacent attachment labels must have distance two (equal labels give a shorter triangle, distance one gives a square). In a two-edge path x-y-z of attachment sites, the end labels are either equal, giving a square as above, or the two different distance-two neighbors of the middle label on the pentagon. In the latter case those end labels are adjacent on C. Their **long** arc in C has length four; their path through the two exterior edges and x-y-z has length four, giving an actual simple octagon.

If s=3, adjacent attachment sites must have the same C-label, since two different labels give a square using their original triangle edge. Again a two-edge path of attachment sites gives a square through the common label.

These are all allowed s. Hence there is no two-edge path on three distinct sites in B[T], which proves the claimed maximum degree. No degree bound on the C-labels was used.

## 4. Every innermost pocket is paid for linearly by its actual deficit

Let p_0=|P| and z=\sum_{v∈P}(3-d_B(v))_+. If P is empty the conclusion is immediate. Put
$$
 \varepsilon=(g/\beta)^{1/r}-1
       =O\left(\frac{\log\log u}{\log u}\right).
$$
For sufficiently large u, ε≤1/8. Since p_0≤g/β and (7) holds, the elementary irregular Moore inequality of Pass 737 gives
$$
                   e(B[P])\le(1+\varepsilon/2)p_0.
$$
Write t=|T|=e_B(P,C), the last equality by the unique attachment property. All B-neighbors of P are within P or C. Thus summed degree gives
$$
                   2e(B[P])\ge3p_0-z-t,
          \qquad t\ge(1-\varepsilon)p_0-z.                   \tag{8}
$$
On the other hand each attachment vertex has exactly one edge to C, so its degree inside P is at least two minus its own deficit in B. Counting edges of B[P] incident to T and using the attachment lemma,
$$
 \begin{split}
 e(B[P])&\ge\sum_{x\in T}d_{B[P]}(x)-e(B[T])\\
        &\ge 2t-z-\tfrac12t
         =\tfrac32t-z .
 \end{split}
$$
Combine with (8) and the Moore upper bound:
$$
       (1+\varepsilon/2)p_0
        \ge \tfrac32(1-\varepsilon)p_0-\tfrac52z.
$$
Therefore
$$
               \boxed{|P_C|\le\frac{5}{1-4\varepsilon}
                                  Z_B(P_C)\le10Z_B(P_C).}    \tag{9}
$$
This is the new sharp pocket estimate: the entire pocket of an innermost donor, not just its number of components or a selected anchor, is bounded linearly by its actual deficit mass. **An innermost donor with a clean pocket has no pocket at all.** This conclusion holds even when B has unbounded-degree vertices. In particular no additional high-degree cost appears on the right side.

The innermost closures are pairwise disjoint by laminarity. Their pockets therefore have total order at most 10Z(B). The number of actual C-to-pocket contact incidences across all these innermost donors is also at most 10Z(B), since each pocket vertex has at most one C-neighbor.

This gain depends essentially on using the innermost donor of the **full** extremal pack, not merely a subbank of already qualifying switches. Otherwise its pocket could contain a different packed short cycle and the girth assertion (7) would be invalid.

## 5. Near-antipodal labels that really lie in the exterior giant

Return to the cubic ambient branch. For each innermost donor cycle apply Pass 738's eligible-port test, but now require each chosen eligible exterior label to lie in that cycle's giant G_C, not in its pocket. The extra ineligible incidences caused by pockets are at most their total order 10Z(B) by (9).

The original Pass 738 ineligibility count on disjoint cycles in B is 4X(B)+4c_H(B)+2. In this cubic branch X(B)=0 and c_H(B)≤Z(B). Thus all ineligible incidences on innermost donors together are at most
$$
                            14Z(B)+2 .
$$
A cycle failing the near-antipodal port test must have at least a fifth of its sites ineligible. The total length of those unqualified cycles is at most 5(14Z(B)+2); each has at least three vertices. Discard also a donor containing the possible genuine defect. Among L innermost donors the number failing to provide a valid pair of giant-side labels is therefore at most
$$
                           24Z(B)+5.                          \tag{10}
$$

If L≥48Z(B)+10, at least L/2 supply real near-antipodal switches with both labels in the giant **after removal of their own donor**. Both labels are degree three in H with full stars in B, as in Pass 738. Each has exactly one edge into its own donor by minimum total length (an outside-of-pack label with two donor contacts would shorten that cycle). Since the label is in the giant of B-C it has no neighbor in P_C, either. Thus it has exactly one edge into its own entire closure R_C.

The closures of all these innermost donors are disjoint. Select an independent subfamily against any conflicts caused by label membership in another closure, adjacency into another closure, or coincidence of labels. Each chosen label has one edge into its own closure and only two other neighbors, and can belong to at most one other closure. As coincidence is covered by adjacency, there are at most three conflicting incidences per label, at most six per donor. The simple conflict graph therefore has at most six times its vertex count in edges and admits an independent set of at least one thirteenth of its vertices by the local-minimum averaging argument.

We have consequently proved a quantitative outcome:
$$
 \boxed{\text{at least }L/26\text{ private switches with both
 labels in their own exterior giant, if }L\ge48Z(B)+10.}        \tag{11}
$$
The full chosen closure bodies are disjoint; labels are distinct, avoid all chosen closures and have no edge into another chosen closure. Their two unused neighbors remain in B outside the chosen closure union. Each switch uses the actual donor cycle's two arcs, differing by one or two in length. This fixes the original one-donor pocket obstruction for the selected leaves.

It is important that **individual** giant access is now proved, not that all labels stay in a giant simultaneously after deletion of all the other selected closures, buffers and connecting paths. The latter is a separate protected-access problem.

## 6. Many accessible leaves or a long nested chain with nonzero length choices

The tunable exponent p in Section 1 now has a useful effect. In the cubic ambient case B has b=u-o(u), X(B)=0 and
$$
                         Z(B)=O(u/(1+\log u)^p).
$$
The elementary support inequality of Pass 738, applied to the full maximum-cardinality pack in B with the same short-cycle cutoff g, gives total low support s_total satisfying 4s_total+c_H(B)+d_0>b/2. Thus the number q of cycles in the full pack is Ω(u/log u).

The laminar closure forest has L leaves and depth d_chain, with q≤L d_chain. Consider the threshold
$$
                        L_0=\frac{q}{(1+\log u)^{p-2}}.
$$
For large u, L_0 dominates Z(B) by a growing factor (at least order log u). Hence either L≥L_0, giving by (11) a bank of Ω(u/(log u)^{p-1}) individually giant-accessible private switches, or d_chain>(1+log u)^{p-2}. The latter is an actual chain of nested donor closures, and we can improve the nested-path conclusion of Pass 739 because B is now two-connected.

Suppose
$$
                           R_{C_1}\supsetneq\cdots
                           \supsetneq R_{C_l}.
$$
Start on the innermost donor C_l, and choose one of its edges going to G_{C_l}; such an edge exists by connectivity. Route in this giant component to C_{l-1}, stopping at the first actual contact with that cycle. This is possible because the next outer donor lies in the giant of the inner one. All those connector vertices avoid the inner closure. Moreover the path starts inside the next outer pocket and cannot exit it without first encountering its enclosing body.

At any such first contact p on C_i from P_{C_i}, we can choose an exit q on C_i going into G_{C_i} so that q is not antipodal to p. Indeed in a two-connected graph the giant component of B-C_i has neighbors at at least two distinct sites of C_i; deleting its sole attachment site otherwise disconnects it from the remainder of C_i. In the cubic ambient graph each induced-cycle site has at most one edge off its body, so the entry p from the pocket is not any of these giant-exit sites. Of two distinct giant-exit positions at most one is antipodal to p. Choose a non-antipodal one, q.

Use either of the actual C_i arcs between p and q, and then the real exit edge to G_{C_i}. For the next outer stage again route in this giant to its enclosing C. Each new connector stays outside the entire previous closure and meets the next outer donor only at its endpoint. Previous connectors and choices therefore cannot be revisited; the closures are strictly nested and all selected donor bodies are disjoint. The result is a single actual simple path, with
$$
                      \boxed{l-1\text{ independent,
                             strictly nonzero arc gains}.}    \tag{12}
$$
Each gain is bounded by g; for odd donor order it is odd, and for even donor order it is a positive even integer. We do not claim all gains are one or two in this nested branch: these entry/exit pairs are chosen to guarantee actual outward routing and a nonzero alternative, not prescribed nearly antipodal positions.

Thus with any fixed p≥3 the large cubic-core case has an explicit **accessible-bank versus adjustable-common-path** alternative:
* either many individually accessible private one-/two-step switches as above;
* or one real path with more than (1+log u)^{p-2}-1 private positive arc adjustments.

The exponent can be increased by choosing a fixed larger p in the core definition, with the stated sufficiently-large-u qualifications. This is a simultaneous path statement, not yet a cycle with the required length. An external bypass of the path and appropriate arithmetic among its gains remain to be forced in the nested branch.

## 7. What has actually been removed

The original near-antipodal switches of Pass 738 could have their labels blocked by their own surrounding pocket even before attempting other connections. The new attachment-geometry lemma charges innermost trapped volume directly to genuine deficit mass, showing clean innermost donors have no such pocket. The large two-connected core procedure simultaneously lets us deal with actual nested separators, despite arbitrary fixed-polylogarithmic prior deletions of controlled degree mass.

For the accessible-bank branch, the remaining problem is a uniform protected-access construction joining enough label pairs while preserving the buffers of unused switches. For the nested branch, it is finding an actual compatible exterior closure and handling the gain arithmetic. The high-surplus core case is still separate. None of these reductions proves that a hypothetical counterexample exists, or gives an unconditional radius-seven floor, universal fixed expansion rate, vertex ceiling, or complete solution.

[Deterministic checker](check_pass_740.js), [receipt](check_pass_740.txt): 168,419 ordered attachment-label tests, all 29 possible two-edge-path extensions obstructed, slope/deficit/leaf arithmetic controls at fixed exponents, and 288 actual nested donor paths with 1,152 independently chosen nonzero arc replacements. These support the finite local geometry and arithmetic; the unbounded claims are the written arguments above, not a new graph census or Lean end-to-end proof.
