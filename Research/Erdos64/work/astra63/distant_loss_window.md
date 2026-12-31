# Distant deleted labels and the local count on a longest path

31 December 2026 UTC. A lost vertex may have arbitrarily many incidences. The decisive test uses its distance from the stations being counted. The [short-price argument](short_price_localization.md) is used after separating the long choices. Signed sets are only used for counting.

## 1. Statement

In a simple 3-connected skeleton R use a connected logical subgraph G with genuine private slots and two prescribed terminals. Allow a set Z of damaged sites. Outside Z, missing R incidences all go to a set T disjoint from G. For individual restoration tests retain these edges too with their original slots. Require the full physical comparison to be simple, dyadic-free and strictly below N, with complete stars at open slot sites and undamaged logical sites after restoration. In G alone take the physical terminal menu K and a longest terminal path Q. Use physical coordinates on Q, including interiors of its slots, unless specified otherwise.

Let \(H\to\infty\) be integral and \(0<\epsilon<1\) fixed. Require
\[
  L\le H^{2-\epsilon},\quad \log(2+B)=H^{o(1)},\quad
  |T|\le H^{1-\epsilon/3},\quad |Z|=o(H),
\]
where L bounds all simple logical path lengths within G and B bounds the individual slot maxima, including restorations. Let f be 1-Lipschitz on the logical edges of G and on the additional edges to T. Suppose
\[
                    \sup_t|4(K-K)\cap[t,t+H]|=o(H).           \tag{1}
\]
Divide Q into bins of H successive sites with a possibly shorter last bin. Use n nonempty source bins of full size, \(n\ge1\), such that

* each logical site in those bins has f-distance at least \(50H\) from every member of T,
* only \(O(n)\) bins contain a logical site within \(20H\) in height of some logical source site.

Assume Q has at least \(2H\) edges. **Some source bin has \(\Omega(H)\) different logical stations x with private pieces of the following kind.** In a distinct open component off Q one can reach a joint u at cost at most \(4H\) from x, allowing \(u=x\), otherwise never revisiting Q. At u there is a nonempty connected open piece D missing Q with exactly three exterior neighbors in R, namely u and two different labels in T. The approach avoids D. It has full internal stars on restoration, with exactly one physical incidence at each T end and at most two at u. Thus deleting either T end with its slot gives a test with at most three damaged sites and logical distance at least \(46H\) to the other. In particular (1) is impossible with **just one** lost label.

## 2. Per-bin bookkeeping

The summed maxima of the nonbare slots of Q are \(o(H)\). Indeed one menu with maximum at least a fixed fraction of H has positive density on some H-window by [linear slot counts](rigid_width_exit.md#2-a-bounded-number-of-real-splits) and partition of the range. If every such maximum is \(o(H)\) but the total is not, take a sublist totaling a fixed small fraction of H up to \(o(H)\). Integer addition of the excess cardinalities gives the same contradiction to (1). Precisely this proof gives the same uniform \(o(H)\) estimate on the nonbare maxima of **any one proper Q-ear**, substituting that ear and fixing the remainder.

All but \(o(H)\) sites per source bin are undamaged logical internal stations with two incident bare Q edges. Select one further incidence in G at each. No direct T incidence is possible by height. A chord, including a direct nonbare slot, has maximum one or \(o(H)\), so is covered directly by [short-price localization](short_price_localization.md#1-statement-in-physical-coordinates). Its other tip is in the indicated destination bins.

Otherwise assign a component U off the logical Q, taking all its contact incidences. For any h components the assigned stations in one bin number at most \(4h+o(H)\) by [tree counting](tree_normalization.md#an-ordinary-terminal-count). Indeed the Q section in that bin is longest for its ends with the tested components restricted to the contacts in the bin. Its ordinary price count is \(o(H)\) by substitution and (1). Thus damaged components cost \(o(H)\) stations. One representative per remaining component per bin suffices, with different starts x. Use one source bin at a time until the final short-price application. All small-order losses below are uniform across such bins.

For U let \(C_U\) be its Q contacts, including x. A proper price joins two distinct contacts inside U with their slots, without further contact visits. Call a destination \(b\in C_U-\{x\}\) large if the largest proper x,b price exceeds \(4H\).

Outside \(O(H^{1-\epsilon/2})\) representatives, all large destinations belong to a set J of \(O(H^{1-\epsilon/2})\) Q sites common to the bin. Indeed a large passage has more than \(3H\) logical edges by the nonbare estimate, and its Q span exceeds \(4H\) by longestness. Take a maximal matching from the assignments to large destinations. Separate the two directions. In each, the chosen passages are mutually disjoint rungs between the source bin and a separate segment of Q, after projection onto logical sites. The rails can be restricted to their extreme tips. The [two-order traversal](almost_linear_rungs.md) gives \(r^{1-o(1)}\) whole rungs in a single logical path for growing matching size r in a direction. Thus \(3H r^{1-o(1)}\le L\), which gives the bound. Drop the matched assignments and take their matched destinations as J.

## 3. The low-contact core and one-joint comparisons

For each U retain as low contacts x and all its Q destinations that are not large. These can include members of J large only for **other** assignments. Remove the large destinations and T temporarily. Take the union F of the low contacts and all proper passages between them, or just x when there is no other low contact.

Each interior site of the logical core F has an approach from x of physical price at most \(4H\). In fact it lies on a proper path from x to some other low contact. Join x to an interior point of a low-pair passage containing the site at a first interior hit, then take the direction containing the specified site. If x is an end already use that passage. This gives an approach in F avoiding all other contacts.

Every component D of the open part outside F attaches at one joint u of F. For at least two low contacts adjoin a fresh site adjacent just to those contacts. They and the new site lie on the same block by connectivity of U. The sites on cycles through the new site are exactly the core with the site added, since splitting at intermediate low visits gives proper passages. The single-joint property follows. Here the joint is internal to U because U is connected without any contacts. In the singleton case \(D=U,\ u=x\).

Such a D has other neighbors only among its own large destinations and T. There are at least two by 3-connectivity of R. Restore each D to these contacts and u, retaining just the slots meeting D. Identify its other neighbors to one site. Outside \(o(H)\) representatives this succeeds for **every** such D. Take one failure per offending representative. A duplicate or a new dyadic supplies a power path, allowing two, between different sites of \(J\cup T\), possibly through u. Witnesses are private outside that set since a Q joint is just the distinct x, and J sites are outside the bin. The price is at most \((L+2)B\). Project at each power. A repeated pair doubles to a dyadic and any projected dyadic lifts at the same power multiplier. The simple projection has at most \(2|J\cup T|\) edges by the order comparison below N. This costs
\[
               O((|J|+|T|)\log(2+(L+2)B))=o(H)
\]
representatives. No other low contacts were used internally.

By [the one-defect test](extremal_folded_apices.md#2-chambers-in-the-same-rigid-opening), success leaves exactly two distinct other labels, one physical incidence each, and at most two at u. Indeed a merged degree above two would give a one-defect example after pruning the other terminal if a leaf. With the merged site bivalent, three or more incidences at u are also impossible. Open the labels again and delete one and its slot. At most one interior anchor loses a star. Every open site of D lies on a simple passage from u to the retained label b. Adding a formal edge between these terminals gives a 2-connected graph, since a component after one deletion without a surviving terminal would be separated in R by that deletion and the unused label. The passage through an interior site does not use the formal edge.

## 4. A quantitative last passage

When the retained label b of §3 is on Q, the maximum u,b price through D after deleting the other label is \(o(H)\). Otherwise by [linear terminal counting](linear_terminal_unbounded.md) with at most three low sites, a fixed positive fraction of the maximum occurs in its actual menu. Some H-window then contains \(\Omega(H)\) prices even if the maximum is much higher than H. Each price can follow the **same** short x,u approach, giving a proper x,b return to Q. The approach does not visit b or the open D, and the resulting menu is a fixed translate. This contradicts (1) without aggregating over different stations. Since each site of D occurs on such a passage, each is within \(o(H)\) in height of u.

If a surviving U sees T, any interior site incident to T is outside F by height separation. Its D has **no** other label on Q. Otherwise the joint is within \(4H\) of x and all D sites would be within \(o(H)\) of the joint, impossible. This gives a piece of the announced kind. Its two T labels are genuine. A one-joint piece inside U is permitted even when U has other Q contacts.

## 5. Full components cannot pay the bill

Suppose no source bin has a linear number of the private pieces in §1, passing to a contrary sequence if necessary. By the preceding steps the components seeing T cost \(o(H)\) starts per bin. For all the rest, each representative U is full with just the Q contacts.

Every Q contact is in an allowed destination bin. Indeed if it is low this follows from its access from x. If it is large it is adjacent either to a core site, or to an open D as above. In the latter case use §4. In the former use the short approach to the site followed by its slot to that contact. The final slot has maximum at most one or \(o(H)\) by the nonbare estimate, using this very proper Q-ear. Thus in all cases the f-displacement is at most \(5H\), even though other proper returns could cost much more. With just one large contact both its final slot and the final cost beyond the low core on a longest proper passage satisfy [the cap condition](terminal_cap_prefix.md#1-scope): in fact no open D is possible by 3-connectivity with only one large label. At least two other Q contacts exist for the same reason.

We have therefore verified [all the long-price hypotheses of short-price localization](short_price_localization.md#4-allowing-long-powers-with-few-large-destinations) with threshold \(4H\) and the sparse list J per source bin. Its noncrossing selection first reduces to a bounded number of destination bins at any proposed positive mass. It then reduces to a single large contact and applies the cap estimate. The resulting count for full components and chords together is \(o(nH)\), a contradiction to §2. For this use one may first select **one** representative of each component per bin. If an arbitrary assignment paid a positive fraction, the tree bound in that bin pays up to four times as many sites plus \(o(H)\) from those representatives. No combination ever requires two visits to a single resource.

All label folds were individual tests strictly below N. The counting comparisons only use real passages between the specified contacts.

## 6. A simple way to obtain the source bins

For instance suppose the initial point s of Q has f-distance at least D from all T labels, \(D\to\infty\), and Q has at least D physical edges. Take \(H=\lfloor D/\log^2(2D)\rfloor\), keeping the other hypotheses of §1 with that scale. Assume \(\log L=O(\log D)\), as is automatic in §1. If (1) holds, Q has only \(o(H)\) nonbare length by §2, so has polynomial length in D. At height radius \(D/8\) about \(f(s)\), at least one full bin is already contained. Count the full bins having a logical point within that radius. At some radius between \(D/8\) and \(D/2\), increasing the radius by \(22H\) at most doubles the count. Otherwise successive increases would give exponential growth in \(\log^2 D\), impossible. Take these bins at the smaller radius as sources. Every logical point in one bin is within H in height of every other such point, so the destination-bin condition holds, including the possible single shorter last bin. All source sites are far enough for §1.

In particular with a single far lost label the signed price set has a positive-density H-window. A long-range use of several such windows still requires real independent placements and sufficient combined width. The proposition does not say that every designated price in a local window corresponds to an independent movement of a global path.
