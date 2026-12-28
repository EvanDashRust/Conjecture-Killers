# The local tree count does not require shortest tracks

Use [paired vacated trees](paired_vacated_trees.md) with the same clean stars, disjoint rails, true slot intervals, and freedom to make local changes in one module. Drop the requirement that the tracks minimize length among pairs avoiding v. Take success to mean a unit change or two layout differences summing to two. The [two-difference criterion](two_differences.md) substitutes directly for (1) in [the rooted block test](rooted_track_test.md). Every use of the six-role conclusion there, and in [the single-label proof](singleton_rail.md), therefore needs only two roles. No extra roles are used in extending through a fixed exterior or in the bare rung comparisons.

**Claim.** Without success at most **34** single-edge tree branches occur at v.

## Two possible exceptions

If three rail sites in order are joined to a common vertex by paths disjoint except there, internally off both tracks, the three detour gains satisfy
\[
                g_{12}+g_{23}-g_{13}=2r_2
\]
where \(r_2\) is the length of the middle arm. Each gain uses the same unchanged layout. Thus a single logical middle edge suffices, by a unit change on a nonbare edge or by the equation with the zero gain.

If any vertex in the component W of v sees two direct labels of one rail, they must be the two extreme labels of W on this rail. Otherwise join the vertex through W to a label outside the pair and use the preceding identity with a direct middle edge. Two different sites cannot both see the two extremes, since there is no logical square. Discard any tree branches containing one of these sites, at most two in total. All remaining branches have at most one direct neighbor per rail at each tree vertex. Every leaf has one on each rail.

## The common label count

Suppose at least six remaining branches have only one P label p among all their P contacts. All leaf labels on Q are different by square exclusion through p. Let F consist of these branches and v with the root edges. For the [single-label argument](singleton_rail.md#classification-with-a-fixed-root) use Q as the tested rail and p as the omitted contact. F has full stars counting Q and p, even at v since we kept at least six branches. After deleting any one site of F each component contains a Q contact. Every descendant tree contains a leaf, and the side of v when present still contains another whole branch.

Thus **any one label b on Q is reached directly from at most two of these branches**. Otherwise in F with b and its incident edges restored, three internally disjoint v,b paths through three branches give a theta in a single nonbridge block, contradicting the pentagon classification with b as root.

Read a pendant chain upward from a leaf w with Q label c. If its unary parent has a Q label, use that site as z. Otherwise if the parent and grandparent are both unary, the parent sees p and the grandparent cannot see p at distance two from w, so use the grandparent as z. In both tests z has a Q label b. If \(b=c\), extend a route from a different leaf label in another branch through v to z, finishing either directly or through w to c. This gives a difference of one or two, since the traversed edges are bare in the absence of a unit change.

If \(b<c\), no other branch of F can supply a Q label \(d<b\). Otherwise use the three arms from z to d via v, directly to b and via w to c. The middle edge is direct. Consequently among branches with a selected test \(b<c\) the values of b coincide. There are at most two such branches. Reversing order gives at most two with \(b>c\).

At most one branch has no such test. If it forks, at a deepest fork each descending pendant chain starts with a site seeing p, since an untested chain has at most two sites and a unary parent without a Q contact sees p. Two such children give a square. Without a fork an untested branch is a chain of one or two sites whose root sees p. Two such roots give a square through v. Thus at most five branches share only p on P, a contradiction. The same argument works on the other rail.

## Conclusion

[The selectable-label matching and crossed comparisons](paired_vacated_trees.md#general-labels) now apply without further use of shortestness. There are at most 32 remaining branches, proving the claim. In particular [the mixed tree bound](mixed_vacated_tree.md) holds with 162 in place of 160, and the single-label bound with 38 in place of 36, for arbitrary permitted local pairs avoiding v. This matters when the pair is obtained by a local augmentation but some contacts of its clean component extend beyond the smaller original window. All changes must still be allowed in the larger module.
