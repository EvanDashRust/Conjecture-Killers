# A path in a sphere has at most singly exponential order in a polynomial of the radius

1 January 2027 UTC. This uses the ancestor shift in [Vivian 692](https://github.com/EvanDashRust/Conjecture-Killers/blob/fd67f5d7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-692.md), [truncation at two colors per height](sparse_sphere_paths.md#2-a-bounded-number-of-roles-on-one-path), and [sampling the ends of a power word](tuple_sample.md). The height recurrence from the earlier sparse sphere estimate can be avoided altogether. The changes are to start at the **lowest common ancestor of the entire line**, to preselect two differently colored sites per short block and to put extra weight on those sites throughout the descent.

## 1. The result

Let G be any finite simple graph avoiding cycles of powers of two. For a positive integer r every simple path in a sphere of exact radius r about a vertex has at most
\[
                                 \exp(C r^3)                    \tag{1}
\]
sites, with C absolute. This also holds in a path plus a single rooted tree of height r, where each path site is a leaf of depth r and the tree otherwise misses the path.

More generally let k be the size of a nonempty set of roots and take p disjoint paths in its exact distance-r sphere. Their total order n satisfies
\[
                   n\le \exp(C r^5)
                        \left(p+k\log_2^{C r}(2+k)\right).       \tag{2}
\]
Constants can be increased between displays. There is no minimum-order comparison, vertex degree hypothesis, width assumption or girth restriction. The price paid by a radius is now displayed rather than hidden in the exponent of an iteration over the preceding height bounds. This does not bound the radius of an unrestricted obstruction.

## 2. A uniform multicolor estimate

Take p disjoint paths on n sites and a forest of upward arms from **all** their sites, consistent at heights and avoiding all the paths after the initial sites as in [the arm formulation](finite_sphere_paths.md#1-the-stronger-statement). Stop at an initial set of K actual names, at lengths from one to r. Call their names the initial colors. Suppose no interval of J consecutive sites on one path is monochromatic, with \(J\ge2\). We claim
\[
 n\le 2p B+
        \exp\!\big(O(r^2\log(2B))\big)\,K\big(\log_2(2+K)\big)^{O(r)},
 \qquad
 B=16^{128r} b_0,\quad
 b_0=\lceil\max(8r^2,4J)\rceil_2 ,                               \tag{3}
\]
where the ceiling is dyadic. The implicit constants are absolute. In particular the number of label extensions needed is linear in r, no matter how long the individual monochromatic runs are.

On each path divide from its start into groups of J sites. Ignore the last incomplete group in choosing weights. In each complete group give two sites of distinct initial colors extra weight J apiece. Give all sites base weight one. Total weight is at most \(3n\); the weight of one site is at most \(1+J\). Every interval of at least \(4J\) sites includes whole groups on at least half of its sites. Thus if deleting sites leaves at most one initial color there, it has cost at least half the interval length in deleted weight. This remains true for any refinements when more labels are added on the arms. A common new first-hit label implies a common initial color by the forest property.

## 3. Obtaining one record from any lightly blanked B-block

At any later stage use the first currently named site on each arm. Its level h is fixed at that name. Arms of different colors are disjoint before reaching their names and contain no other names. Temporarily blank any sites. In a B-block with total blank weight at most \(B/100\), use the [sixteen-way subdivision](sparse_sphere_paths.md#2-a-bounded-number-of-roles-on-one-path). At each height h count the different remaining colors, truncated to two; let q be the sum of these counts. Over the \(128r\) subdivisions the total of the average drops in q is at most \(2r\). Some level therefore has average drop at most \(1/64\). At most a quarter of its parents have even one child with a strict drop. At most half of its parents have blank weight more than \(1/50\) times their length. Take one of the remaining parents, of size \(16b\), \(b\ge b_0\).

By §2 it has at least two different remaining colors. Every child has the same truncated counts \(q_h\) as the parent. Put
\[
          2\le q\le 2r,\qquad H=\sum_h hq_h,\qquad d=4b-H .
\]
Here \(H\le 2r^2\) and \(3b\le d<4b\). Among the first \(3d\) positions the d disjoint triples \(i,i+d,i+2d\) include one with no blank site. If two successive colors there differ take those positions as extremes. Otherwise take the outer positions, having a common color. In between there is a whole child. Use the extreme names toward the quotas \(q_h\), counting a repeated end once. Fill the remaining quotas from this child with distinct other names. This is possible at each height because the child has at least \(q_h\) different names there.

Use these names in order. Each step has the price of the two arms plus their horizontal distance. At distinct extremes include a return step from last to first; at identical extremes the last step is already the return. The sum of horizontal distances is \(2d\) in either case, so the cyclic sum is \(2d+2H=8b\). For any other required pair use the first occurrence of each name. All passages are individually simple paths missing every other name. They need not be compatible in this one record. The obstruction uses **different** records for different steps as in the tuple proof.

## 4. Number of records and payment

With k' current names, greedily take a maximal family of these records disjoint off the names, using as support just the line interval and the at most \(2r+1\) arms. Count all possible lists of the kind just obtained, before blanking. The union A of their supports off the names satisfies
\[
                   |A|\ \le\ \exp(O(r\log(2B)))\,
                                       k'\log_2(2+k').            \tag{4}
\]
Indeed, group by at most \(2r+1\) positions relative to the first, their heights and the repeat case. This specifies all cyclic and chord prices, each at most \(B+2r\); the number of groups is at most \((2B(r+1))^{O(r)}\). The actual names can vary. The [one-logarithm theorem](tuple_sample.md#1-claim) gives (4) in total, even counting \(B+(2r+1)r\) sites per record. Its \(q^{2q+1}\) factor, polynomial in \(q(B+2r)\) in the other coefficients besides its single logarithm, and all grouping costs fit the displayed exponential. The hypotheses hold because every single step has fixed ends in that record and uses open sites private from all other records. Every step has positive interior length. If \(k'\le1\) no record is possible.

If \(n>2pB\), disjoint B-blocks cover at least \(n/2\) sites. Blank all sites on the paths within B steps of an A site on their path, and all sites whose stopped arm has an open vertex in A. Any record on surviving sites would contradict maximality. By §3 total blank weight is greater than \(n/200\). The first blanking costs at most \((1+J)(2B+1)|A|\). Thus either
\[
                n\le400(1+J)(2B+1)|A|
\]
or adding all off-line sites of A as names shortens stopped arms at sites of total weight greater than \(n/400\). Restore the blank sites before this addition. All new names have a defined level because the only off-line sites in a record are on arms.

The potential equal to the sum of the weighted arm lengths is at most \(3rn\). Each addition costs it more than \(n/400\), so there are fewer than \(1200r\) such additions. Each increases the count of names by at most (4). For clarity, setting \(L_i=\log_2(2+K_i)\) for that count at step i, we have
\[
               L_{i+1}\le L_i+C_1r\log_2(2B)+\log_2 L_i .
\]
For this many steps \(L_i\le 2^i(L_0+C_1r\log_2(2B))\) by \(\log_2 L_i\le L_i\). Hence \(\log_2 L_i\le\log_2 L_0+O(r\log(2B))\). Substitute back and sum to obtain (3) from the stopping bound.

## 5. Starting colors without height recursion

First use one path and one rooted tree. Take the **lowest common ancestor of all the path sites** at height \(h\le r\) above the line. Assume the line has more than \(2r\) sites; otherwise (1) is immediate. The least dyadic D strictly above \(2h\) gives a shift \(d=D-2h\in[1,2h]\).

By [the ancestor shift](https://github.com/EvanDashRust/Conjecture-Killers/blob/fd67f5d7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-692.md#1-the-periodic-ancestor-theorem-any-radius), sites d apart already share their ancestor at height \(h-1\); otherwise the tree path and the intervening line give a physical D-cycle. In particular \(h=1\) is impossible. The names at height \(h-1\) therefore form a periodic string of period d. It is nonconstant by lowestness. Every d consecutive sites have at least two different names, including at either end of the line.

Take these named children as the initial tips in §2. This has \(K\le d\le2r,\ J=d,\ p=1,\ \log(2B)=O(r)\). Formula (3) proves (1). Only the first of Vivian's two shifts was needed. The proof used the line and its upward forest alone, so it holds for a common root extracted from a larger forest.

For (2) take a shortest-path parent forest toward the k roots and use them all as initial names. Every interval of sites on any given path that reaches just one initial name satisfies (1). Take \(J=\lfloor\exp(Cr^3)\rfloor+1\), enlarging C if needed. Now \(\log(2B)=O(r^3)\). Applying (3) directly gives (2). There is just one use of the one-root estimate, independently of the number of roots and the number of paths.

[Finite controls](check_radius_height.py) and [receipt](check_radius_height.txt) check the weighted payment and profile reconstruction. The general lifting and asymptotic bounds are written proofs.
