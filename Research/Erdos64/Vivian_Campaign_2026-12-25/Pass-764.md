# Pass 764 — Marked far-end escape and exact contact prices through P15

1 January 2027 UTC. **New positive local and regional theorems, computer-assisted.** [Pass 763](Pass-763.md) closes the full-star off-geodesic escape problem through nine physical edges by exact local DFS profiles. Here we retain the marks in every profile, rather than incorrectly assuming they have degree at least three. This moves the exact compact-contact theorem of [Pass 761](Pass-761.md) from P12 through **P15**, and exposes a useful distinction between an impossible individual component and an impossible full terminal.

## 1. Marked profile theorem

Let F be a finite simple dyadic-free graph with mark set M. Every marked site has degree at least two, every other site degree at least three. Assume no simple path of length two or six joins distinct marks. Take a shortest path from an unmarked x to any mark, of length q; write its real sites \(p_0=x,p_1,\ldots,p_q\), so \(\operatorname{dist}(p_i,M)=q-i\).

The exact local inductions below prove that an off-Q escape of length k exists from x for the pairs
\[
       (q,k)\in\{(5,6),(5,7),(6,7),(5,8),(6,8),(5,9)\}.
\]
No degree bound or ambient order bound is needed. An escape is a simple actual path starting at x and otherwise disjoint from Q. The theorem uses full degree at x in the final case.

### Actual marked DFS boundary states

As in Pass 763, suppose no such k-edge escape exists, and run ordinary undirected DFS from x through every off-Q component seeing x. All tree depths are at most k−1; any edge between distinct incomparable child subtrees is excluded by the exact undirected DFS property. A subtree whose parent is at depth t contacts only its actual ancestor labels at coordinates \(-t,\ldots,-1\) or actual Q labels \(0,\ldots,q\). All the older private vertices of a DFS branch are actual labels, not merged abstract marks.

Each state retains the following additional information:
* the exact set of marked ancestor coordinates, represented by a bitmask;
* which child root and descendants are marked;
* their exact exterior label contacts and child profiles, just as in Pass 763.

An ancestor at depth j<q cannot be a mark, since the root path to it would contradict x's distance q from M. Two ancestor sites separated by two steps along the ancestor spine cannot both be marks, by the two-edge marked-path exclusion. Thus the finite ancestor masks are enumerated exactly using these necessary restrictions. When the root of a child is marked, use degree threshold two, otherwise three. Its children use the same extended ancestor mask; the marking of the actual root is retained consistently across them.

All Q sites are nonmarked except \(p_q\). Each represented graph includes the actual Q and ancestor spine, and retains all marked flags. At every step require:
1. no two-edge path between distinct represented marks (no site adjacent to two different marks);
2. no actual six-edge simple path between distinct represented marks;
3. no square or longer dyadic cycle;
4. exact distances \(q-i\) from all represented marks to \(p_i\) by multi-source BFS. These equalities also prove the required geodesicity of the actual Q: a shorter route between its sites would contradict the difference of distance levels;
5. no physical k-edge simple off-Q path from x.

These are necessary checks on a literal physical subgraph. The distances cannot be falsely longer by omitting outside marks because the entire Q to its last marked site is represented, providing matching upper bounds; a shorter represented route is a genuine contradiction.

At each depth enumerate all actual exterior contact masks with parent incidence; use the same two simple prefilters on contact pairs as Pass 763 (literal spine cycle and Q shortcut). For each root-mark choice consistent with the mask, enumerate every compatible child family from the already completed deeper roster. As before explicitly verify that duplicating any profile makes an invalid graph, then enumerate all subsets consistent with the actual tests. All such duplicate checks passed in these runs. Root degree is the sum of its listed exterior contacts and the actual incidences from all descendant contacts naming that root coordinate. Non-tree back edges are retained. Every child was already sufficiently full (degree two if marked and three otherwise). Thus no valid rooted subtree is lost by choosing an arbitrary order for sibling profiles; any hypothetical obstruction appears by induction.

A guard failure, especially a compatible duplicate or unfinished large roster, would make the run inconclusive. Every listed run completed normally.

## 2. Full results: in the hardest case the one possible outside neighbor is not enough

| q (distance to mark) | k (escape edges) | Profiles at root | Compatible root families including empty | Max actual neighbors of x outside Q | Actual graph tests |
|---:|---:|---:|---:|---:|---:|
|5|6|0|1|0|789|
|5|7|0|1|0|5,679|
|6|7|0|1|0|6,574|
|5|8|0|1|0|67,543|
|6|8|0|1|0|86,657|
|5|9|16|17|**1**|887,880|

For the first five runs the root profile roster is empty, so each adjacent off-Q component individually has the required escape. The last run is deliberately different: there are 16 locally allowable single-component profiles. However the complete compatible root-family enumeration has only 17 families (including empty); at most one actual off-Q neighbor of x is possible in any. This count includes edges from any descendant naming x as exterior contact, not just DFS root children. Since the unmarked x has only one geodesic neighbor and degree at least three, that family cannot be the full neighborhood of x. Thus the nine-edge escape is guaranteed somewhere outside Q even though we have not proved it in every individual adjacent component of that case.

The receipt records every marked-state roster and a witness for the maximal one-neighbor partial graph. That witness is not a full-star counterexample: x is underfull. This distinction matters, and avoids mistaking a surviving local fragment for a failed theorem.

[Self-authored verifier](check_pass_764.js), [receipt](check_pass_764.txt). Replay all six runs with:
~~~sh
node check_pass_764.js
~~~
or a selected pair with, for example, \`node check_pass_764.js 9 5\`. The reported actual graph checks include all state, family, duplicate and contact validations. The proof is by the exact DFS induction and finite local tests, not an a priori ambient graph-order census or an end-to-end Lean certificate.

## 3. Exact compact-contact theorem through P15

Return to a full-star region U in a simple dyadic-free G, with actual vertex boundary \(S=N_G(U)\setminus U\). Let C be any connected component of G[U] that has no P15.

If C has no contacts to S, its vertices are all full. By Pass 763 any geodesic of length at least five extends by nine edges (a private dummy Q tail may supply the extra spine labels if necessary), giving P15. If C had diameter at most four instead, the existing radius-five theorem already excludes C. Hence C has a nonempty served set M.

A vertex seeing at least two distinct S labels supplies an actual proper price-two path. Otherwise every served vertex has a unique S-label, internal degree at least two, and all unserved sites are full in C. Any simple path of length two or six joining distinct marks gives a proper price-four or price-eight path when its two boundary incidences are appended. If the two S labels were the same, it would instead give a physical forbidden square or octagon, so that case cannot occur. We may consequently assume no such marked path; all hypotheses of §1 now hold.

Suppose x has distance d≥5 from M. If d=5, use (q,k)=(5,9) from §2; its five-edge shortest route and nine-edge disjoint escape give a real fourteen-edge path in C. If d=6, use (6,8) to obtain the same length. If d≥7, all sites within six steps of x are unserved and hence full, so use the unmarked seven-edge escape of Pass 763 with the actual shortest route (or a seven-edge tail thereof when longer). Again a path of at least fourteen edges results. All cases contradict P15 exclusion.

Hence every C-site lies within four steps of its contacts M. Merge its actual exterior labels to a free center, retaining C and all its contact incidences. Since the duplicate-contact case was handled, every C-site now has degree at least three and the merged center has eccentricity at most five. Mabel's existing [radius-five theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/be704880ea7e6dbbb3e711c584b19f431e4167a0/Research/Erdos64/work/astra63/outer_short_proof.md) supplies a genuine dyadic cycle through the merged center. Open that cycle at its two original roles; the actual S labels differ, since equal labels would already have given a dyadic in G. There are at most fourteen internal C-sites on a simple path, so the power price is at most fifteen, and is **4 or 8**. In total we have proved
\[
 \boxed{\text{Every P15-free full-star component has a proper exact price in }\{2,4,8\}.}
\]
This is a genuine arbitrary-order, arbitrary-degree compact-region theorem. The intermediate P13 and P14 statements follow either by inclusion or by the shorter respective profile runs. No radius-six theorem or five-step marked-start theorem was assumed.

## 4. Explicit boundary estimates for the new path caps

At the true order minima use the simple equal-price projection edge/order bound \(A=2\), as in Passes 757–763. For a full-star region U with actual boundary s=|S| and no P_k, for \(k=13,14,15\), choose one of the proper prices 2/4/8 guaranteed by §3 from each component containing P6. These paths have disjoint interiors between components. Each equal-price count is at most 2s by literal simple projection, so the number \(a\) of these components is at most 6s.

As in Pass 759, keep the four sites at both ends of a longest path of p sites in each of the a components, and delete its p−4 middle label set. The union H of deleted labels has size \(h\le (k-5)a\). The retained-end argument of Pass 759 is unchanged (off-path components touching next-to-end labels are singletons; the two crossing edges cannot coexist; a common singleton is incompatible with either crossing). Thus each residual component meeting the four end labels is P6-free.

For any detached off-path component, a disjoint path Q on q sites and the original longest path on p sites can be joined by an actual shortest connecting path. The longer halves on both sides have at least \(\lceil(p-1)/2\rceil\) and \(\lceil(q-1)/2\rceil\) edges. Therefore
\[
              \lceil(p-1)/2\rceil+\lceil(q-1)/2\rceil+1 \le p-1
\]
is necessary. In particular for even p the detached component is P_(p−2)-free, and for odd p it is P_(p−1)-free. This gives the following uniform residual caps:
* k=13, p≤12: residual P10-free and \(h\le48s\);
* k=14, p≤13: residual P12-free and \(h\le54s\);
* k=15, p≤14: residual P12-free and \(h\le60s\).

The residual vertices retain their full ambient degree; their boundary lies within \(S\cup H\). Applying the earlier explicit coefficients \(C_{10}=6478\), \(C_{12}=278596\) gives
\[
\boxed{\begin{array}{c|r}
\text{Path excluded in region} & |U|/|S|\text{ upper bound}\\
P13 & 317470\\
P14 & 15322834\\
P15 & 16994416
\end{array}}
\]
These are conservative, actual vertex-boundary costs. They are not constants for universal expansion of balls without the path restriction. In an arbitrary full-star ball U, deleting a maximal family of p vertex-disjoint \(P_k\)'s gives \(|U|\le C_k|S|+k(C_k+1)p\). Thus sufficiently stalled growth forces a linear disjoint bank now of length fifteen sites. The challenge remains to turn these long physical paths into a common forbidden-cycle mechanism.

Problem 64 remains open; no new unrestricted vertex ceiling or radius-six exclusion. All computations were on native hosted Dot, no user Codex work.
