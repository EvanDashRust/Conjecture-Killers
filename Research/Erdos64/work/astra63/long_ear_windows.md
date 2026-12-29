# Long ears cannot occur densely on repeated bin pairs

Use the actual longest-rim hypotheses of [the three-scale cut](three_scale_cut.md) with \(M=|C|,\ L=\lceil\log_2(2M)\rceil,\ \lambda=\log_2 L\). Take any matching of genuine logical ears on C, vertex-disjoint including the tips. Let D be dyadic with
\[
                 V=\lceil2^{\lambda^6}\rceil\le D\le M.
\]
Use only ears of **logical length** in \([D,2D)\). Divide C into consecutive vertex-disjoint bins of \(D/128\) sites, with a possible shorter last bin. Each ear connects two different bins by maximality of C.

For sufficiently large M the following hold. Constants are absolute, with no degree bound.

1. The number of ears whose bin pair occurs at least four times is at most
\[
                    O\left(\frac{M}{\sqrt D}\,L\,Y\right),
                    \qquad Y=\lceil 2^{\lambda^4}\rceil .       \tag{1}
\]
2. The number of ears using at least one nonbare slot is at most
\[
                       O\left(MD^{-2/9} L^{14/3}\right).        \tag{2}
\]
This also applies to adjustable paths on the same private supports when their logical lengths are \(O(D)\), they use a nonbare slot and meet C at the same two tips only.
3. Among any \(M/D^{o(1)}\) ears at this scale one therefore needs \(M/D^{o(1)}\) **bare** ears on different bin pairs. This is still a genuine remaining case. The estimates for integer-price slots of length one do not automatically apply to a bare path of arbitrary length.

We prove (1) without any nonbare requirement. The small-scale gains use the [six-port and connected selection argument](even_word.md), [one-apex count](one_apex_count.md) and [independent packet](apex_packet.md).

## Making the repeated pairs disjoint

Call a pair of bins heavy if joined by at least four ears. In each pair the orders at the two ends are opposite along C. Otherwise use the two interlacing ears in place of the two short gaps, reversing the middle portion, for a longer cycle. Two heavy pairs cannot strictly interlace in the cyclic order of bins. Indeed choose two ears of each. In cyclic tip order they give \(16,25,38,47\), whose union with the long complementary arcs after dropping \(12,34,56,78\) is one circuit. The total price in logical edges gained exceeds the gaps lost. Thus the simple heavy graph on the bins is noncrossing and there are \(O(M/D)\) heavy pairs.

Different heavy pairs can share a bin. In every heavy pair discard its first and last contact on each side. This removes at most four ears per heavy pair. The hulls of the remaining contacts of different heavy pairs in any common bin are disjoint. To see this take a common bin I with the other two bins J then K in cyclic order after I. If a retained J contact comes before a retained K contact in I, then in the original family two J contacts precede two K contacts there. Use those four ears. In cyclic order the matching is
\[
                            16,25,38,47 ,
\]
again dropping just the short gaps \(12,34,56,78\), including two gaps in I. This is the same forbidden longer circuit. Thus every retained K contact precedes every retained J contact in I.

Use the two hulls of each surviving pair as rails. Put \(B=\lfloor\sqrt D/32\rfloor\). Split each rail into disjoint subpaths of at most B logical steps. The total number of subpaths is \(O(M/B)\). The orders within an original pair agree after reversing one side, so its number of occupied pairs of subpaths is at most the sum of the two subpath counts. On each subpath pair trim both rails to their actual contact hulls. These new hulls are disjoint even when two subpath pairs have a common subpath, by monotonicity. Omit any pair having fewer than forty ears.

This leaves \(p=O(M/B)\) disjoint pairs of rails, each with ordered rungs, at cost \(O(M/B)\) discarded ears. A pair with its two rails and rungs is called a window. All rungs still have length at least D. Let n be their total number. It suffices to bound n by (1). When n is positive, \(p\ge1\). The windows are otherwise in arbitrary cyclic order.

## Each window meets different off-rim components

No two rungs of one window have open interiors in the same component of \(G-C\). Otherwise join the two interiors in that component, first-hit trimmed at both ends. Join the two tips on the first rail using the corresponding portions of the rungs and this link. Do the same on the second rail. These are two separate proper ear tests, so each has length at most B. Their total is at least the sum of the two rung lengths, impossible.

## A cut of actual vertices

Here is the link count we need. Suppose there are k private links from different rungs to C sites outside their own windows, with disjoint tips. A link uses one of its source rung's tips, running first on a part of that rung, then off all rungs to a C site, possibly using parts of at most two further rungs. These latter rungs, when present, are in windows different from the source window. Require the other C site not to belong to any rail of the source window. In every case the link is a proper ear. Its length is arbitrary. Then
\[
                            k=O(M/D+pL).                         \tag{3}
\]

Indeed first trim and thin source positions on each ladder to spacing at least 16 and distance at least 16 rungs from either end. This costs \(O(p)\) near the ends and a constant factor elsewhere. Independently activate windows with probability one half. Retain links with active source window, with every other window met by their open supports passive, and with any window containing their other C endpoint passive. Some choice retains a constant fraction. Delete the designated source rung from the list of available rungs for each retained source, leaving the actual chosen initial link portion intact. The remaining source separation and end margins exceed six rung coordinates even after this deletion. All other rungs in the active windows are private and miss the open links.

Temporarily treat each remaining rung as one edge with its full path available on expansion. The [local six-port calculation](six_ports.md#the-global-assertion) and [connected selection](even_word.md#back-to-the-ladder-windows) are purely topological here. There is no same-window term, because every selected link goes to a passive stretch. Their single cycle uses at least the retained count divided by 32 minus \(O(pL)\) designated rungs. Expansion gives one actual simple cycle. Each such rung contributes at least D steps, so there are at most \(M/D\) of them. This proves (3). The word argument does not charge a length loss proportional to the size of the passive stretches.

Mark one internal site of each rung. In \(G-C\) the maximum number of vertex-disjoint paths joining different marked sites is \(O(M/D+pL)\). To prove this, orient the disjoint paths arbitrarily. From each initial mark follow its path up to the first hit of another rung. This is a different window by the preceding component test. Use the portion after the last visit to the initial rung. This gives a link between the interiors of those two rungs, open interior off all rungs. Different such links are disjoint, and their initial rungs are distinct.

Color rungs independently red or blue, keeping a constant fraction of links directed from red to blue. Extend each start to one tip of its red rung. At a blue rung hit just once, extend to one of its tips too. At a blue rung with more hits, pair them consecutively on the rung, discarding a possible last unpaired hit. Each pair makes one new link between the two red tips using the intervening blue segment. This retains at least a third of the previous count. Every resulting link has disjoint support, with no repetition of tips. The three involved rungs in a paired link are in different windows because they all belong to one off-rim component. Orient from one of the red tips and apply (3). Notice that the whole blue rung was never made into a single cut vertex.

There is a set \(S_0\) of \(O(M/D+pL)\) actual off-C sites separating all surviving marks. For completeness, choose a subcubic forest with no trivial components having as many marked leaves as possible, all leaves marked and no internal site marked. In a tree with l leaves take the unique binary subset of edges whose odd sites are all leaves or all but one according to parity. It exists by pairing the requested sites and taking symmetric differences of paths. Since the maximum degree is three, its nonempty components are \(\lfloor l/2\rfloor\) vertex-disjoint leaf paths. Consequently the total number of forest leaves is at most three times the packing bound. Delete all leaves and degree-three sites, at most twice this many sites. An unused mark could not still reach a degree-two forest site, since its first-hit path would add a leaf. A surviving path between unused marks away from the forest could also be added after trimming. This proves the separation.

Add both marker ends to the cut and omit every rung meeting it. In \(G-(C\cup S_0\cup\{\text{marker ends}\})\) the surviving rungs' open interiors now belong to **distinct** components, even across different windows. Make a bipartite graph between these rungs and their surviving C contacts outside the respective windows, using all contacts of the corresponding component. Any matching gives links by first-hit paths from the selected contacts to the indicated rung and then to a tip. The chosen C endpoint of one link may be the chosen rung tip of another. These conflicts have maximum degree two because both sets of ends are separately distinct. Retain at least a third with no conflict. To check privacy here, temporarily regard all previously omitted rungs as undesignated. A component cannot meet a different surviving rung, and the number of omitted rungs is \(O(M/D+pL)\). The estimate (3) still applies after omitting these rungs, using fresh coordinates on the retained ordered lists and dropping any window now having fewer than forty rungs. Such further drops cost \(O(p)\). Links in this step may touch arbitrary undesignated paths. They still avoid every designated rung other than their own source.

Take the endpoints of a maximal matching as a cover. Omit its source rungs and put its C sites into the cut. Omit also every rung with a tip in the cut. We have lost \(O(M/D+pL)\) rungs and obtained a label set S with
\[
                         |S|=O(M/D+pL).
\]
For each remaining rung the component E of \(G-(C\cup S)\) containing its interior has all its surviving C contacts on the two rails of its own window. These components are distinct. The labels are individual sites, even when an omitted rung is very long.

## Each surviving component reaches a label

Write A and B' for the two rails of the window of E. They have at most B steps each. Let T be all contacts of E on \(C-S\). Every proper T passage on one side has at most B logical edges by maximality of C. Let P be the surviving rung itself, joining \(a\in A\) to \(b\in B'\). Its middle site w has distance more than \(B+B^2\) on P from either end.

If E has no incidence to S, there is a three-fan from w to three distinct sites of T, open in E. Use 3-connectivity of the completion and stop at first C hits. The fan cannot use the missing marker since its ends belong to S. Two hits on the same rail give a proper passage Q through w of length at most B. Suppose that rail is A.

On Q departing from an endpoint, the first P hit lies at distance at most B along P from a. If the endpoint is a this is immediate. Otherwise join the initial portion of Q to the prefix of P from a at this hit. This is again a proper same-side passage. Now every two successive sites of \(P\cap Q\) in **P order** are separated on P by at most B steps. Indeed the intervening P segment can replace the section of Q between its two ends, with no other Q contact internally. It gives another same-side passage, or is already the common edge. Since Q has at most \(B+1\) sites, w is within \(B+B^2\) of a on P. This is impossible, with the same proof at b if the hits were on \(B'\). Thus E reaches S.

## Ordering all contacts

Given any prescribed opposite pair in T, there is a proper passage between them of length at least \(D-2B\) in logical steps. To change one tip of P, join the new tip through E to the first interior hit of P. The discarded portion and the new prefix give a proper same-side path, so at most B steps are lost. Repeat at the other tip.

It follows that the contact hulls on each rail are ordered consistently. Orient both rails so that the designated rungs occur in the same order. In the original cyclic order the two rail directions are opposite, by the initial heavy-pair reversal. For two different E's with ordered designated tips on the first rail, the entire contact set on the second of the earlier one lies weakly before that of the later one. Otherwise choose strictly reversed witnesses and the proper passages just supplied. The passages are disjoint because their interiors belong to different E's. They strictly interlace in C order and give a longer cycle by dropping two short gaps. Exchanging the rails gives the same hull order on the first rail.

At a point at most three hulls on the same rail can meet, since they are ordered and the representative tips are distinct. A hull meets others only at its ends. Keep at least a ninth of the records with hulls pairwise disjoint on both sides, by the degree-eight conflict bound. This choice works simultaneously over the windows.

## Actual menu prices

Restore all complete physical slots incident with each retained E, keeping T and identifying the S ends to one fresh apex in that comparison. As in [the chamber argument](common_label_chambers.md#private-chambers-and-complete-physical-folds), at most \(O(|S|L)\) of these folds fail. All C contacts of the comparison are private, and it omits all but at most \(2B+2\) sites of C. Thus every successful fold has the required strict order. Every E star outside the feet is full in the comparison and the apex has an actual incidence.

Apart from \(O(M/B+L^2)\) components, all proper same-rail passages in the nonapex graph have **physical** length at most B. Use the longest such passage in each offending component in place of the rail interval between its tips. These intervals are in disjoint hulls, so replacements give a single genuine logical cycle. Every selected passage uses only whole slots. Apply [price trimming](route_trim.md) to this cycle, costing \(O(L^2)\) exceptional passages and \(O(M)\) total physical maximum prices on the rest.

Let u be the maximum physical length of a proper T passage in one remaining nonapex graph. It satisfies \(u\ge D\) by P. Its ends are on opposite sides. The [two-orientation calculation](common_label_chambers.md#proper-passages-and-the-distinction-between-the-two-orientations) now gives, for the full through menu R between any prescribed opposite feet,
\[
               u-2B\le\max R\le2u+2B|T| .
\]
Here two disjoint proper opposite passages have total at most \(2B\) by joining their interiors for the two same-rail tests. Nonconsecutive pieces of a path split at T are disjoint. These facts account for visits to other T sites, which cannot simply be forbidden in the signed count. We have \(|T|\le 2B+2\), so \(2B|T|\le D/8\) for large D.

Group by a dyadic \(U\le u<2U\). At this class \(U\ge D\), \(U/2\le\max R\le6U\). With \(L'=1000L\) the [one-apex theorem](one_apex_count.md) and the [difference rule](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core) give
\[
                 |3R-R|\ge U/(2F),\qquad
                 \gcd(R-R)\in\{1,2\},\qquad
                   F=\lceil2^{\lambda^{5/2}}\rceil .
\]
Indeed \(\Phi(\max R)=2^{O(\lambda^2)}\), the number of degree exceptions is at most \(2B+2\), and every path in the nonapex graph has the polynomial physical price bound of the ordinary root. There are \(O(L)\) classes. As every E reaches S, the same comparison supplies an arm from a designated first-rail contact to a label in S of signed cost at most \(2u+1\le4U+1\). Its price chooses its actual label. Neither orientation of a through passage uses the apex.

In one class cut the rail lists at S sites and the \(O(L^2)\) exceptional edges from trimming the original cycle C. Omit any hit hull before splitting. This costs \(O(|S|+L^2)\) records and gives \(O(p+|S|+L^2)\) lists. Group into packets of \(r=\lceil 2^{\lambda^3}\rceil\) consecutive records inside each list. The total lower rail bill at the original choices is \(O(M)\), so at most \(O(M/U)\) packets have either rail bill above U. On every other packet the [one-apex weave](apex_packet.md#forcing-a-power-between-two-end-arms) applies with parameter U. It needs \(O(F\log^2(2U)+1)\) rungs. Use the through menus rooted at the feet facing the retained portions, with all other contacts in the skipped hulls. Any omitted records in the packet intervals simply supply no off-rail path. Reserved endpoint arms use neither an interior passage nor an interior label. Every choice is therefore an actual simple physical path between two labels, or a cycle at an equal label.

At most \(O(|S|L)\) complete affordable packets in this class can survive by private power projection. We count separately for the different classes, without any claim of disjoint rail portions across classes. In total, using \(p=O(M/B)\) and \(U\ge D\), the original n is bounded by
\[
  O\left(
      \frac{M}{B}+|S|L+L^2+
      Lr\left(p+|S|+L^2+M/D+|S|L\right)\right)
      =O\left(\frac{M}{B}L Y\right).
\]
The last estimate uses \(rL^a=o(Y)\) for each fixed a and \(M/B\ge\sqrt M\). This proves (1).

## The adjustable light pairs

On pairs of multiplicity at most three retain one adjustable ear per occupied pair, losing a factor at most three among adjustable ears. Apply [weak bins](weak_bins.md) with logical bound \(2D\) or a fixed multiple large enough for the supplied alternate paths. The count is \(O((M/D)D^{7/9}L^{14/3})\). The heavy-pair bound is smaller, proving (2). In particular summing dyadic scales at least \(R/2\) for \(R\ge2V\) gives the same \(O(M R^{-2/9}L^{14/3})\) upper bound for an arbitrary disjoint family of long ears, every one of which uses a nonbare slot.

This is a written comparison using the cited prior mathematical and computational inputs. Arbitrary bare light pairs are left untreated by (2).
