# A positive density of long adjustable arms to occupied path sites

30 December 2026 UTC. Written reduction beyond [activation on long returns](long_activation.md). It removes the separate alternative of a matching of adjustable returns **without any such conclusion about occupied sites**. The comparison uses a maximum path packing and actual lengths, at every diverging scale. It does not assume a raw interval condition, a bound on degree or a rate of divergence relative to ambient order.

## 1. Statement

Let X be a finite simple dyadic-free subgraph of a finite simple 3-connected host, of order at most the one-defect minimum N. All vertices of X losing any incidence of the host belong to Z. Let A be the sites of an optimal packing of at most h vertex-disjoint paths in X, maximizing \(m=|A|\) with singletons allowed.

Start with k vertex-disjoint A-returns, including distinct tips, of lengths at least R. A return meets A exactly at its two ends. Require at the same two tips options of lengths \(p,p+d,b\), with \(d=1\) or 2, \(p+d\le b\) and \(b\ge R\). Take b as the designated length. The whole supports, including all option paths for each return, are mutually disjoint between records. Every option meets A only at its two tips. Only the initial use of [adjustable projection](adjustable_projection.md) requires these small changes.

**Finite reduction.** For large R and \(|Z|\le m/4\) there is a set \(Y\subseteq A\) of
\[
             O\big(|Z|+m/\sqrt R\big)
\]
sites. All but
\[
             O\big(|Z|+m R^{-1/9}\log^{17/3}(2R)\big)            \tag{1}
\]
of the k records can be converted, one per record, to adjustable arms from **one of their own two tips** outside Y to Y. Different arms are private off Y and meet A only at their named ends. Each has two options differing by one or two and an option of price at least \(c\sqrt R\) for an absolute \(c>0\). One does not have to use the original small change.

In particular in the growing setting of [long private returns](long_private_returns.md), with \(m\to\infty,\ h+|Z|=o(m)\), one can pass to a subsequence and require **all** of the following.

* There are \(\Omega(m)\) such adjustable arms of uniformly diverging maximum price, with distinct tips and private supports except at their receiving sites.
* The receiving sites form a subset of **A itself**, of size \(o(m)\). Each receives a uniformly diverging number of arms.
* One can also forbid short bypasses at the receiving sites after one sparse deletion off A.

The asymptotic existence deduction uses the earlier written embedded argument and its dependencies. Only the finite reduction is needed for the conversion of any supplied bank. The occupied sites matter for the local payment question in [Vivian 525](https://github.com/EvanDashRust/Conjecture-Killers/blob/1d33abdc/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-525.md).

## 2. Separated windows without an ambient logarithm

We give the transfer in detail, since in this estimate one cannot assume that R grows faster than a logarithm of m. If there are no returns the reduction is vacuous. Join the packing in cyclic order by one formal edge after each path. Every simple circuit in this augmented graph has at most m sites by [formal closure](linear_word.md#formal-closure-for-the-path-version). The formal rim has exactly m edges. In particular every proper outside path between distinct rim sites is at most each of their two rim separations. A longer one would substitute into the rim. Costs of actual paths count physical edges.

Sort the returns by dyadic floor D of b. At any occupied class \(D\ge R/2\) there are \(O(m/D)\) bins of at most \(D/128\) sites apiece cutting each path separately. Indeed the open return alone supplies \(D-1\) sites off A, so all h paths were used and none has fewer than \(D-1\) sites. The two tips are on different bins.

On pairs of bins of multiplicity at most three keep one representative per pair. Actual bin intervals and adjustable ears of price at most \(2D\) give a physical simple projection graph, so the number of records here is
\[
                    O(mD^{-2/9}\log^{14/3}(2D))
\]
by [adjustable projection](adjustable_projection.md). Sum over D. This uses no artificial connection.

On the heavy pairs use the designated b-paths. Put \(B=\lfloor\sqrt D/32\rfloor\). Use the [ordered hull argument](long_ear_windows.md#making-the-repeated-pairs-disjoint). Its two forbidden comparisons drop gaps between nearby tips in a single cyclic order, retaining a single longer circuit. The two-ear comparison forces reversed order and the four-ear comparison on \(16,25,38,47\) forces noncrossing of heavy bin pairs and separation of their hulls after dropping at most four tips per end per pair. Both are legitimate on the formally closed rim. The heavy graph has \(O(m/D)\) edges by noncrossing. Cutting and trimming as there into pairs of rails of at most B edges costs \(O(m/B)\) records. The result consists of \(p=O(m/B)\) windows with disjoint rails and at least forty rungs apiece, in opposite orders around the rim.

In any one window two different rungs' open interiors cannot meet the same component of \(X-A\). Otherwise a link between them gives two separate same-rail tests on opposite sides, whose summed prices exceed \(2B\) since they use all of both rungs.

Apply [the cut construction](long_ear_windows.md#a-cut-of-actual-vertices) with the following changes.

1. For disjoint links from different rungs to sites of A outside their own windows, possibly using parts of at most two further rungs in other windows, the bound is \(O(m/D+p)\). Use the specified thinning to source spacing 16 and the independent active choice. Each link requires at most three other windows passive including its far endpoint's window.
 After deleting the source rungs the active ladders have the six-port spacing. Use [linear connected selection](linear_word.md#3-ladders-on-a-rim-or-an-optimal-packing) with bound \(8m/D+16p\) in place of the old logarithmic selection. This requires links to reach passive sites disjointly, exactly as in that construction.
2. Mark one interior site per rung. A disjoint family joining pairs of marks off A gives the links in step 1, up to a constant factor. Trim at the first foreign rung, color initial rungs red and receivers blue by random thinning, and pair multiple arrivals in order along a blue rung. A lone arrival extends to a blue tip. Two red sources paired on one blue receiver are from different windows since they are joined off A. The marked-leaf forest argument in the cited cut construction now costs \(O(m/B)\) sites off A. Every remaining intact rung is in a different off-A component after deletion.
3. Match those components to distinct A sites outside their own two rails. A matching gives the links in step 1 after avoiding conflicts with other selected tips, at a constant factor loss. Use a maximal matching. Discard the matched rungs and mark the matched A sites. The earlier omitted rungs are left undesignated in this second application, so links may run through their interiors. Renumbering and discarding short lists costs \(O(m/B)\) altogether, as in the cited construction.

Thus there are \(O(m/\sqrt D)\) exceptional records and a set \(S_D\) of that many sites, such that each remaining rung interior is in a component off \(A\cup S_D\) all of whose contacts on \(A-S_D\) are on its own two rails. This uses no assertion about contacts at omitted sites.

Take \(S=Z\cup\bigcup_D S_D\). Then \(|S|=O(|Z|+m/\sqrt R)\). Discard all rungs meeting S at an additional cost of at most \(|S|\). For each remaining rung write E for the component of \(X-(A\cup S)\) containing its interior. The same contact restriction holds on \(A-S\).

**Across classes** these E's are still distinct. Otherwise take the smaller D. The other rung's two tips would be on its two rails, necessarily one on each since its length exceeds B. A link between the interiors would again contradict the two same-rail tests, each of price at most B. This observation allows all the following arms and short openings to be charged together.

## 3. A physical switch or a short opening

Fix one E. Denote its designated rung by P from a to b, using b now as a site. Its length is at least D. Its contacts with \(A-S\) are among the two rails in §2, one with a and one with b. We will use only **a and b** as possible initial tips. We claim at least one of the following.

* There is an arm from a or b to S, open inside E, with a switch of one or two and a price at least \(\sqrt D/10\) at those same ends.
* There is a path of length two, four or eight between distinct S sites, interior in \(E\cup\{a,b\}\).

First E has an S neighbor. Otherwise take a three-fan from the middle of P to different A sites, stopping at first hits. This follows from host 3-connectivity since E has full stars and there are at least three A sites. Two fan legs give a proper path through the middle between contacts on one rail. Its length is at most B. The [first-hit and replacement test](long_ear_windows.md#each-surviving-component-reaches-a-label) puts the middle within \(B+B^2\) steps on P of the corresponding tip. Indeed the first P hit is within B of that tip by substitution, and consecutive common sites in P order are no more than B apart on P by substituting into the short return. This is impossible.

Use nonbridge blocks of **E alone**, keeping a,b outside. Consider a block F containing an edge of the middle third of P. The P section on F runs between distinct x,y in order, with the prefix from a and suffix to b possibly just single edges. There are two cases.

1. If that section has length at least \(D/6\), the [vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits) gives circumference at least \(\sqrt{D/6}>2B\) in F. Every two distinct sites in F have a path of at least half this circumference by two disjoint links to the cycle.
2. Otherwise the P prefix to x and suffix after y both have at least \(D/7\) edges for large D.

A contact edge out of E projects to the unique attachment on F of its interior end, using the end itself when in F. Every contact on the a rail **other than a** projects to x. For if not, use the P prefix and its disjoint approach from that contact, with an F path joining their distinct projections. In case 1 use the long F path. In case 2 the prefix alone suffices. Both contradict the same-rail bound B. Likewise on the b rail use y. This does not constrain repeated projections of a itself.

Mark on F every occurrence of a projection of an a or b edge in red and every projection of an S edge in blue. Both colors are present, and x,y are red. All bivalents of F are covered. Indeed at any bivalent other than x,y, a missing incidence is direct to a listed label or enters a branch attached only there. Such a branch must reach some exterior label by host connectivity and the full stars, and by the projection test that label is listed.

By [connectivity of marked switches](movable_marks.md) some red and blue projections at distinct sites permit two simple paths differing by one or two, except possibly on a cycle of length two modulo four with the parity classes exactly the two colors. Multiple occurrences at one mark cause no problem. A marked edge of the switch graph between distinct sites lifts to every choice of the two occurrences there, by disjoint approaches in branches with different projections.

Case 1 supplies the long option as well. For case 2 suppose the red tip is a, and the blue site w has an approach from \(s\in S\). When \(w\ne x\), use the original long prefix to x and a path in F to w. When \(w=x\), the red projection z used in the switch differs from x. Follow the s approach to its first hit t on the prefix from a to x. If the prefix from a to t is at least half the length to x, it joins the first part of that approach and suffices. Otherwise follow the approach to t, then P to x, an F path to z and the original red approach from z out to a. This is simple since the red approach stays on the z side and the part through t is on the x side. This gives at least \(D/14\) edges. The same argument works from b. The long option can use a different incidence at its named endpoint.

### Parity exception

Here every blue site is apart from x,y and every branch at it can see only S as outside labels. For a nonempty such branch at v, take its vertices with v and just the edges involving that branch. If cyclic, the [preferred entrance argument](preferred_exit.md#1-a-cyclic-component-or-a-repeated-preferred-label) gives a variable v-to-S traversal. In detail choose a nonbridge block. From its entry choose a different bivalent with a step by [arbitrary movable entrance](arbitrary_movable.md), possible by the strict one-defect test on that block. Follow a missing incidence there to the outside of the block, continuing if necessary to S. There is such an exit by full stars and host connectivity. The continuation stays in its own branch, not the entry branch. Prepend the a prefix and a path from x to v in F, taking a long path in case 1. This gives the arm with both the step and long price. If the branch with v is acyclic, some leaf other than v has two different S neighbors by degree, giving the second outcome.

With no such branches, consecutive blue positions in their parity class at cycle distance two have direct incidences to S. Together they give a four-edge opening or a forbidden square. This settles the parity exception.

### A middle consisting of bridges

Otherwise all middle edges of P are bridges of E. Use vertices of a slightly shorter central subinterval with both neighboring P edges bridges. Every off-path branch at a site v of this subinterval attaches only at v. Every outgoing contact there, including through such a branch, leads to \(S\cup\{a,b\}\). A different A contact on either rail would combine with the appropriate long P prefix or suffix to contradict the same-rail test.

Starting with an S-to-E edge, take an approach in E to the open interior of P and stop at its first P hit. Disregard that one position. At any remaining central v this approach avoids all off-path branches at v. Suppose such a branch with v restored is cyclic. As before get a variable route from v to one of \(S,a,b\) via this branch. If the recipient is in S, prepend the long prefix from a. Otherwise suppose it is a. Prepend instead the fixed S approach and the P portion from its first hit to v. This gives the switch. For the long option, if the first hit precedes v, use whichever is longer of the P portions from a to the hit or from the hit to v, in the latter case continuing along the new route to a. If the first hit follows v use the long P portion from a to the hit. All these paths are simple, by first contact and privacy of the branch. Use the reversed order for b.

Every remaining nonempty off-path branch is a tree with its joint restored. A leaf other than the joint sees two different labels. Two in S give the two-step opening. Two leaves with labels a and b give a square. Two with a and S give a four-step opening through a or a forbidden square. Likewise for b. Hence in the absence of the second outcome, at most three such sites need be discarded.

There are now four disjoint three-site intervals left, each with an available direct exterior edge at both ends. Their four-edge passages cannot have the same actual label twice, or two ends in S. Their remaining unordered types are \(ab,aS,bS\). A repeated type gives an eight-cycle or an eight-step opening through the common tip. This proves the claim in all cases.

## 4. Paying the exceptional records

Use at most one short opening per E. Their interiors are private outside S **even including a or b** by disjointness of the original tips and §2. For each fixed power 2, 4 or 8 the simple projection on S has at most \(2|S|\) edges. A duplicate pair gives a physical dyadic by the two copies. A projected dyadic would lift with the common multiplier. If any E remains, \(|S|<N\), so the absence of a minimum-degree-three subgraph gives the edge bound by deletion. Thus all but \(O(|S|)\) remaining records give arms with their two specified options and long price at least \(c\sqrt R\).

Use just the selected arms ending outside A. The [private arm estimate](ui_scales.md#statement) with the larger of their three prices, no upper cutoff and long threshold \(c\sqrt R\), gives at most
\[
                 2|S|+O(m R^{-1/9}\log^{17/3}(2R))
\]
such arms. Their open supports miss both A and S. With \(Y=A\cap S\), the light-pair cost and all discarded terms fit (1). This proves the finite result.

## 5. The occupied sites in the growing problem

In the stated embedded setting, [long private returns](long_private_returns.md) gives, on a subsequence, a positive density of disjoint returns with lengths tending uniformly to infinity. Apply [long activation](long_activation.md#5-consequences-and-limits) to their prefixes using the sparse damage Z. The preferred source is \(A-Z\) for that construction. Its output after the off-A count gives either a positive density of adjustable returns or a positive density of adjustable arms to \(o(m)\) sites of A.

In the first case the present theorem gives the second outcome too. Here the active options meet the original A only at their two endpoints, since the deleted source sites were themselves protected labels. Take a cutoff tending to infinity sufficiently slowly in (1). The loss is \(o(m)\). From either outcome discard hubs whose multiplicity is below the square root of \(m/(1+|Y|)\). This costs \(o(m)\) arms.

One may moreover assume that after deleting \(o(m)\) vertices off A and the retained supports, no such receiving site can be bypassed **within its own path** at any fixed span (equivalently at a sufficiently slowly growing span). Use the [simultaneous bypass argument](bypass_labels.md#simultaneously-available-bypasses), now with the packing. For precision, for fixed H choose disjoint closed bypass intervals of span at most H on the physical paths and mutually private open bypasses there, avoiding A internally. Each bypass length is at most H. Remove the \(O((H+1)|Y|)\) arms whose tips are in the selected intervals or whose interiors hit the bypasses. In the packing version of the private arm argument use the original coordinates. In a comparison using at most four bypassed hubs restore every bypass on retained portions whose designated hub was unused. Only entire intervals occur since no used tip is inside. A skipped gap pays its original length. The extra loss is at most H per used hub, absorbed by the diverging prices. The formal connectors in that argument restore the original path count bound, and physical bin projections use the shortened intervals on the bypassed paths. Thus only \(o(m)\) arms can end in any such selected family, by the same gap and overlay estimates.

Color the coordinates on each path modulo \(2H+1\), choose a maximal family at targets of each color with disjoint bypass interiors within that color, remove their recipients' arms and put the bypass interiors into the deletion. Discard the arms hitting those interiors. Any remaining short bypass would extend the selection in its color. Take H growing sufficiently slowly and prune small multiplicities once more.

The actual occupied-site obstruction remains. In particular the [longest rim control](bypass_labels.md#limit-of-a-path-only-test) without the full degree conditions explains why the final bank alone is insufficient. The theorem does not turn a growing argument into an order bound at a finite N.

See also the [independent rung review](rung_tip_review.md), [word replay](check_linear_word.py) and [local finite checks](check_occupied_hubs.py) with [receipt](check_occupied_hubs.txt). The finite exercises do not certify the limit theorems.
