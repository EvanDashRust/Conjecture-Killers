# No logarithmic loss in the off-cycle cost of an upper gap

2 January 2027 UTC. Use [the alternating-bin argument](shared_fat_gap.md#2-a-window-with-only-a-fixed-number-of-possible-far-ends). The change is to charge a failed fold at the contacts of **one component before any long interval is replaced**. Exact long intervals are nested or disjoint in their interiors. We can activate whole maximal intervals separately, and then use constant-size blocks on the remaining rail. This permits starting arms aimed at many different actual labels.

## 1. Result

Let G be finite, simple, 2-connected and dyadic-free at order \(n\le2N\), using the one-defect test strictly below N. Let S be a longest cycle of length \(m\to\infty\). Assume \(z=o(m)\) sites below degree three. If there is no simple cycle with saving strictly between the integers W and H, where
\[
           0\le W=o(m),\qquad \epsilon m\le H\le m,\qquad
                               t=m/(W+1)
\]
at fixed \(\epsilon>0\), then
\[
 \boxed{\quad
      \Omega_\epsilon(t)\ \text{different components off S
               each supply a proper S-ear of price }\Omega_\epsilon(t).
       \quad}                                                    \tag{1}
\]
No bounded multiplicity of the actual contacts of these ears is required. The open paths are disjoint. Consequently \(n\gtrsim_\epsilon t^2\). With \(p=1/(1-\delta)>1\) from [uniform physical paths](radial_uniform_all.md#1-statement-and-order-convention), when \(z=O(t)\),
\[
                         n\gtrsim_\epsilon t^{1+p}.              \tag{2}
\]
The constant in (2) also uses the coefficient for z. More generally \(n\gtrsim_\epsilon t^{1+p}(1+z/t)^{1-p}\) by the same path test. In particular a previous cycle length at most \((1-\epsilon)m\) forces order \(\Omega_\epsilon(m^{1+p})\), taking \(W=0\). This is a lower requirement on the order of a hypothetical witness at a given circumference and gap.

## 2. A single rail and tests on each component

Suppose (1) fails. Choose a contrary sequence with \(r\to\infty,\ r=o(t)\), on which only \(o(t)\) components have a proper S-ear costing at least r. Apply [the window construction](shared_fat_gap.md#2-a-window-with-only-a-fixed-number-of-possible-far-ends). That section requires only \(r=o(m)\) and \(o(t)\) exceptional components. It produces one actual rail I of length \(a\asymp_\epsilon m\) on S and a set Q of \(O_\epsilon(1)\) other S sites. Except at \(o(a)\) rail sites, every incident crossing chord or ear ends in Q and every incident off-cycle component is short, meaning that every proper ear through it costs below r. Positions within \(r+W+2\) of the ends are also set aside, still at cost \(o(a)\). For any remaining site, every S contact of any component at that site is in I or Q, by the gap condition. The same holds for other ends of incident chords.

Keep all such components with their actual incidences, and all such chords. No edge between Q labels is kept. Discard the components and local chords testing positive saving as in [the local comparison](shared_fat_gap.md#3-short-chunks-and-removal-of-every-positive-local-saving), now using all of I in one test. Specifically in each component with at least two I contacts take a shortest ear between its extreme I contacts. All local contact spans are below H by the bin size. Every positive saving is therefore at most W and the span at most \(r+1\) plus that saving. The disjoint-interval and longest-first covering argument bounds all affected positions by \(O(W(r+2))=o(a)\). The remaining components have either one I contact or two with all clean internal prices **equal to their span**. This uses the ordered forest argument at zero local loss. A chord within I would have positive saving. Chords from I to Q are retained.

## 3. A temporary list on the rail itself

Before making any rail replacements, test each remaining component Z with its one or two I contacts and with Q merged to a single new label, using only edges incident with Z. Set aside all Z with \(|Z|+3\ge N\), costing \(O(1)\) components and at most two local contacts each. Call an individual test failed if there is a duplicate or a dyadic. A failure gives a genuine power path between two **different** Q sites, possibly through one or both of the component's I contacts. This price is \(O(r+1)\): split the path at those I contacts and use shortness on each of at most three portions.

At each power choose a maximal list of failed components with mutually disjoint sets of I contacts. Their power openings are disjoint off Q, so at most \(\binom{|Q|}{2}\) can occur, since a repeated pair would close a doubled power. Let U be the union of the I contacts of all selected lists, at cost
\[
                               |U|=O_\epsilon(\log(2m)).
\]
Every failed test now meets U. The bounded list Q is off I, but the new list U is **on I**. It would be incorrect to merge both lists and assume that every resulting path is a proper arm off the final rail. We keep track of their roles separately.

For the local tests from now on treat incidences of a component to U as exits to additional labels. Omit components with no other I contact. Each component with two remaining local contacts has no incidence to U and passes its individual Q fold. Each component with one remaining local contact x and an incidence to \(u\in U\) has **exact** x-to-u price equal to their distance along I by §2. There is no other local contact. In particular moving a contact into U has not changed the positive degree information at any other retained site. The rail itself will still be kept unless replaced by a real passage.

## 4. Exact long substitutions

All intervals with two local contacts have mutually disjoint interiors or are nested. An alternating pair \(i<j<k<l\) would give a simple cycle using the ear from i to k, I backwards to j, the other ear to l and the complementary arc, with saving \(-2(k-j)\) by the two exact prices. This contradicts longestness. Equal intervals are possible.

Fix \(T=10^6\). Take every inclusion-maximal interval of length above T, choosing one witnessing component per interval. Their open intervals are disjoint and consecutive intervals may meet at endpoints. Each chosen component with its two local contacts and one folded Q label is a successful individual test of strict order. Use that component **instead** of its rail portion of length d. Before adding the folded label all terminal paths have exactly that same price d. In §6 we choose one of them and attach power offers at its internal positions. These are the long blocks. There are at most \(a/T\) of them. Their rail ends need no power offers.

Each residual closed rail segment between these long intervals, including the outer segments, can retain all the remaining components needed at its internal sites. Indeed a remaining two-contact interval reaching such a site cannot enter a long interval properly by nonalternation, and cannot contain one by maximality. Hence it is in the same residual segment, and has length at most T. A one-contact component at that site has no other retained rail contact. We need no components based only at a shared segment endpoint. Edges from internal sites to Q are kept.

## 5. Short blocks

Fix \(K=10^{12}\). Divide each residual rail segment of positive length into blocks of length K and a possible shorter last block. The number of blocks is at most \(a/K+a/T+1\). The number of internal cuts of the residual segments is at most \(a/K\). In each block keep the components belonging to its rail as in §4, except those whose two remaining contacts straddle a cut. At most \((2T+1)a/K\) rail sites can be affected by this exception since their span is at most T. Contacts at a block end can be retained when the other contact is in its interior. A part or edge touching only shared endpoints is never needed. In particular the retained open components are disjoint over the blocks. Every internal rail site outside the counted losses still has at least one extra incidence, counting incidences to the additional labels. A zero-price-change passage at a component is a real ear, not an extra incidence created by contraction.

Skip all short blocks containing a site of U, at cost \(O(K|U|)\) rail length. In the others merge the exits to \(Q\cup U\) onto a fresh label for that block. Keep no other edges at this label. With no exits, simply omit the new label. Skip blocks of order at least N, at most \(O(1)\) such blocks by disjoint open parts, allowing the two shared endpoints in the total count. Skip failed folds too. A failure opens to a power between different real members of \(Q\cup U\), with no interior there. Its price is at most \((K+2)(r+2)\) since successive visits to rail sites give genuine proper passages or single edges. Taking alternating blocks in rail order handles any shared endpoints. Thus there are only
\[
                   O((|Q|+|U|)^2\log(2m))=O_\epsilon(\log^3(2m))
\]
failures. This costs \(o(a)\) length since K is fixed. On every skipped block just keep the original rail without asking for any offers.

In each remaining short block every terminal path before adding the folded label has the actual rail length d. Each successive displacement between rail visits is priced exactly, giving cost at least d by the triangle inequality. A larger cost is impossible by closing with the unchanged complement on S. Such a path cannot visit an open component with only one local contact. All the open sites in each included component keep their original incidences up to the renaming in the successful test. In the long blocks of §4 this holds directly, without any requirement of a full star at the two rail ends.

## 6. Serving the new rail

For each unskipped block use the ordinary through core, before adding its possible extra label, between the two indicated ends. At nontrivial length this is 2-connected on adjoining an end edge. The rest consists of parts attached at one joint. Let j count ordinary sites of degree below three **in the test with the label**, excluding the two prescribed ends and the label itself. Apart from at most j exceptions, every internal bivalent of the through core has a private full decoration to the folded label. Use a direct incidence or a hanging component with no ordinary loss. Such a hanging component must reach the label because otherwise restoring the joint and pruning a leaf if needed contradicts strict one-defect comparison. Each joint left unpaid can be charged to a different ordinary loss, either itself or in its own hanging part. At a successful fold every retained ordinary star has its true number of incidences before and after relabeling. With one term per unskipped block we therefore have
\[
              \sum j\le z+o(a)+(2T+1)a/K .
\]
Here \(o(a)\) includes the discarded contacts of §2 and the excessive-order components. Endpoints of consecutive blocks are never charged as internal losses.

Apply [damaged power service](../../astra63/damaged_gcd_service.md) or [the signed version](shared_signed_service.md#1-a-local-replacement-for-congruence) with \(g=10^6\) in each such block. Every terminal option has exactly its rail length d, so the signed test holds. On some terminal path of length d the number of power offers is at least
\[
                         d-110d/g-200(j+1)-1 .
\]
A single edge is covered by the trivial bound. If there is no extra label, the site-deficit inequality on the through core gives \(d\le 2+3j\) and the displayed bound is nonpositive, so one can take no offers. The supports of the offers off their path are disjoint except for a matching of possible conflicts and their common last label. Each arm misses that path after its first site.

Concatenate the chosen terminal routes, using the original S portions on skipped blocks. This is a single simple physical path P of length a between the ends of I, avoiding Q. The open supports of the different replacements do not meet one another or other rail segments. At a long interval the original rail interior has been omitted entirely. On summing the service bounds with the stated T and K, at least \(0.95a\) positions have offers for large a. Indeed the number of unskipped blocks is at most \(2a/T+a/K+1\), the \(200\sum j\) term is at most \(200(2T+1)a/K+o(a)\), and the skipped length is \(o(a)\).

## 7. Restoring the actual endpoints

Long-block offers end in Q. Their price is at most \(r+1\) since, after restoring the last incidence, one can extend backwards from their starting station to the initial rail end along that selected block route. The result is a proper passage through one short component. All its open sites avoid S.

For a short-block offer, stop the arm at its first encounter with the original block rail or its final label, ignoring its start if on that rail. Between successive rail visits every open piece has two remaining contacts and contributes their exact distance, at most K. An initial portion starting off the rail can be extended backwards to the preceding rail site of the selected through route. This extension is disjoint from the arm after its start. If the arm next reaches a rail site, it cannot be that preceding site because it misses the selected through route. The initial portion is thus bounded by K in this case. If the first such encounter is the final Q label, the whole extended passage costs at most \(r+1\). The last portion to a Q label from a rail visit also costs at most \(r+1\), using its true last incidence. Thus every Q offer has price at most
\[
                              r+1+(K+2)^2=o(a).
\]

A restored terminal \(u\in U\) is different. This last exit is through a component with just one remaining local contact x, by §3. There is no direct rail chord to U, since it would have had positive local saving. The selected through path could not start an arm inside that one-contact component. Therefore every such arm passes through x and has total price
\[
                    |x-u|+c,\qquad 0\le c\le(K+2)^2,
\]
where \(|x-u|\) is distance along the original I. This uses the exact original two-contact price, even though u was temporarily moved out of the rail. As the total is a power of two, the number of possible sites x is at most \(O(K^2 |U|\log(2m))=o(a)\). Each appears on at most two of the service arms by the conflict matching. A block endpoint cannot be a shared internal visit of arms from different blocks, since it lies on their selected through routes. Discard **all** the offers to U before combining any physical arms. This is the step that avoids a fictitious traversal through a label of the rail.

We retain at least \(0.9a\) power arms to the fixed set Q off P, with their open parts missing P outside their starts. Different blocks retain disjoint supports off Q. Every surviving short-block arm avoids U because a temporary label could occur only at the end of an arm. The only remaining possible conflicts are the specified matching within blocks.

## 8. Final count

Use [the two-image calculation](expander_finite.md#7-paying-for-all-original-low-sites) on P. For completeness, let R be the least power strictly greater than twice the maximum arm price, so \(R=o(a)\). At station i of price w put \(i+w\) and \(i-w+R\). A conflicting pair can have at most one coincidence between their two lists. Delete one entry at each such conflict, retaining at least \(1.35a\) entries in at most \(a+R+1\) buckets. Pair without repetition within each bucket. Distinct nonconflicting stations are used by each pair and their two arms and intervening P segment have total power price at most R. Equal real labels would give a simple forbidden cycle. At each fixed power D greedily retain pairs with disjoint closed rail intervals and no arm conflicts between them. Each chosen pair removes \(O(D)\) others since stations occur at most twice and intervals have length at most D. Two retained pairs with the same unordered pair of real labels would close to a doubled power, so only \(O_\epsilon(1)\) pairs can be retained per power. The total original pair count is \(O_\epsilon(\sum_{D\le R}D)=O_\epsilon(R)\) over powers of two. This contradicts the positive linear bucket excess and proves (1).

The argument obtains real long passages in **different** original components. It makes no assertion of disjointness at their original S ends. In particular the conclusion alone does not construct a long simple cycle through all of them.

[The rigid transfer](shared_fat_hubs.md) treats terminal prices as well as cycles, and gives the degree alternative. [Finite controls](shared_fat_check.py) and [receipt](shared_fat_check.txt) test 5,005 alternating four-ear routes, 3,845 rigid openings, 59,436 two-site tests, 797 nested paths by index sum and 85 temporary label restorations. They test the interfaces without assuming the fixtures pass the asymptotic or degree hypotheses.
