# All cross-rail returns reduce to small ordinary through cores

2 January 2027 UTC. We use the [intersecting tripod count](shared_clock_aligned.md), permitting arbitrarily long second and third legs. In the real [clock core](clock_core.md), volume alone then leaves only ordinary two-contact pieces for the cross-rail starts. The whole ordinary through core of each retained piece has a single signed comparison, even when the piece up to its true labels is large.

## 1. No upper price on either later leg

In [the combined statement](shared_clock_aligned.md#1-the-combined-result), remove the length restrictions on the p and q legs. Keep the first-leg restriction of one or two, the three distinct tips, the same actual support order W and all other hypotheses. The same conclusion holds,
\[
                 \#\text{starts}=O(v+W\ln^2(2n)/L),               \tag{1}
\]
for tripods with at least two rails or at least three bins.

Here are the additional steps in the original proofs, first at initial length one, then at two. At the first-neighbor reduction for length two, using the length-one result on newly exposed centers keeps the order bound W whether or not prices are large.

* In [the two-exit proof](shared_clock_overlap.md#3-a-graph-with-two-kinds-of-terminals) after establishing distinct centers and private spokes, each of the two remaining arms already meets the required terminal at its end. It may use the indicated extension along a blue bin in the second class. Choose \(O(1+W\ln(2n)/L)\) further passive sites hitting the first \(\lfloor L/2\rfloor\) ordinary open sites of each arm long enough, by the [fixed path sampling](shared_clock_aligned.md#3-two-exits-after-omitting-the-starting-bin). These sites are off the active rails. Discard records centered there and stop all other arms on first such hit. The paths stay disjoint in each individual pair and end at distinct terminals. Their combined cost is now \(O(L)\). The recursion has just the extra initial passive weight, within (1).
* In [the one-local-tip proof](shared_clock_aligned.md#3-two-exits-after-omitting-the-starting-bin) positive answers already used arbitrarily long topological paths followed by truncation. For negative answers obtain the disjoint open regions U in §4 there before using any price. The two trimmed arms from the center to p and to the joint y lie inside U up to their ends. If y represents a blue bin, the extension to a common site has cost at most h. Omit U with order greater than \(L^2\). Each has all its starts in one bin, so these omissions cost at most \(hW/L^2=O(W/L)\), for large n at fixed g. Keep the omitted regions removed when grouping outer joints. Every price required in §§5–7 there is now within its original guard. The path beyond the first hit of y is used for connectivity only.

In both applications \(v\ge1\) whenever there is work. We need no bound on the sizes of off-rail components outside the actual supports.

## 2. At a third incidence in the clock core

Use [the clock core construction](clock_core.md#3-one-level-and-actual-vertices), in the alternative giving J and Y. Write M for the original linkage order and N for the one-defect minimum from now on. Let S be **all** the retained rail sites in J. They are intervals in the displayed full-interval paths. In particular J contains no other site of the original rails. Indeed the construction keeps a subset of the union of the selected sites and proper returns through its short budget R, and every such proper return has no rail interior by [the first-visit argument](clock_core.md#4-no-proper-unit-and-the-core-cut). All endpoints of a return in J have the signed tests from the full interval containing it. We use the clock parameters
\[
 \begin{gathered}
 |J|=O(M L^{1/10}),\qquad |Y|\le M L^{-1/10+o(1)},\\
 |S|=\Omega(M),\qquad
 \#\text{intervals}\le M L^{-1/4+o(1)},\qquad
 n\le 2N,\quad z=n^{o(1)},\quad L\ge n^\epsilon
 \end{gathered}
\]
for some fixed positive \(\epsilon\). The order M is polynomial in n in the sense of a fixed positive lower exponent, by \(jH\le Mn^{o(1)}\), \(H\ge n^{\epsilon'}\).

At different sites x of S choose one incidence into a component W of \(J-S\) meeting at least two different original rails. We only count such assignments. At cost
\[
                             O(M/g)+o(M)                         \tag{2}
\]
we can remove positions so that the following description holds. In particular if a positive density is assigned and g is chosen sufficiently large relative to that density, a positive density survives.

For each remaining x there is a genuine connected nonempty open part V in J with just two exterior contacts x,b in J. Write \(V^+\) for its enlargement by all outside components of \(X-(J\cup Y)\) having their one joint in V. Every exterior contact of \(V^+\) is x, b or an actual Y site. The edges tested on a part are only those meeting its open sites. The following hold.

1. Distinct \(V^+\) are disjoint and contain no pole of another selected part. The same part can be selected with interchanged poles by at most two starts. Either b is another rail site or b is off all the original rails.
2. All ordinary proper x,b prices, with interiors in \(V^+\), are in
   \[
                                 [3,\,1+L^{1/5}].
   \]
   They are congruent modulo a common integer greater than g for that part. These are **all** prices, without a cap on the part's decoration prices. In fact all such traversals use just V and their ends.
3. Each open site of \(V^+\) has its full X star restored at its actual contacts and has degree at least three. Each individual part has strict order below N including the poles and one folded Y vertex. There are at least two edges from \(V^+\) to Y. The fold to a single Y vertex is simple and dyadic-free, separately on that part.
4. For every subset B of the destinations b one has
   \[
       \#\{x:b(x)\in B\}
        \ \le\ |B|+2\lceil\log_2(2n)\rceil (|Y|+|B|).           \tag{3}
   \]
   One can moreover require each b to receive at most \(8\lceil\log_2(2n)\rceil\) starts.

This conclusion does not count the positions with a selected part confined to one original rail, or make any metric assertion after an arbitrary deletion.

## 3. Choosing V

If W sees just two different S sites x,b take \(V=W\). In this case a traversal of length two is charged by the [short-incidence test](shared_clock_chords.md#6-counting-all-incidences-into-multiply-attached-vertices), so we may assume the minimum is at least three.

Otherwise W has at least three S contacts. In W with those contacts adjoined, using no edges between contacts, form the [return core](return_volume.md#2-the-entrance-set-and-its-return-core) of the contacts except x **after deleting x**. Write a for the chosen neighbor of x in W. If a belongs to the core, we have a tripod at x with first leg one. Indeed a lies on a path between two different other contacts. Trim at the nearest contact on either side. If neither contact is on another rail, use a path in W from a to an actual contact on another rail. At its last meeting with the two arms follow this new path to the other rail, retaining the opposite arm. At a meeting at a itself either old arm can be retained. This gives a genuine three-tip tree meeting at least two rails.

Otherwise V is the component of W off this core containing a. It has one joint b in the core since W is connected to the other contacts. This joint lies in W, because a route inside W from a to one other contact can miss any prescribed different contact. The only J neighbors of V outside V are x and b. At any x,b through price two we get a tripod as above with that initial leg. The path through b is in the core. A further path from b inside W to another rail cannot use V, since it cannot return to b and cannot proceed via x. Thus this tripod too is a true physical one.

Apply (1) simultaneously to all the indicated short-leg starts, one witness per start. Every support lies in J and only its tips are on the original rails. Each component of J belongs to one full interval. Thus the sum of W in the notation of (1) over the different intervals is at most \(|J|\), and v sums to \(O(M/g)+o(M)\). This justifies the losses in (2) without an upper bound on any outer arm.

The distinct pieces have disjoint interiors. In the same W with at least three contacts, the parts for two different starts x and \(x'\) have exterior pairs x,b and \(x',b'\), both b sites internal to W. If the parts overlap then the joint of each belongs to the other part, by following a route in that other part out to its contact on S. The union then has exterior only \(x,x'\), impossible since W sees a third contact and is connected. If a joint lies in the other part without overlap, the edge to that joint forces the opposite joint to belong to the first part, also impossible. All other cases follow from different W or the two-contact rule. The enlargement to \(V^+\) preserves this by the one-joint condition of the clock core.

## 4. Price and fold controls

Drop parts with \(|V|>L^{1/5}\), losing \(O(|J|L^{-1/5})=o(M)\) positions. Drop parts carrying an original low or with \(|V^+|\ge N-3\), losing \(O(1+z)\). No proper x,b transit can enter a component added to V and then leave it, by the single joint. This gives the full price bounds, with the lower end already proved.

In each assignment require a true route in W from x to another S site through the selected V of cost at most L. If the cheapest such route exceeds L, its initial \(\lfloor L/3\rfloor\) ordinary sites are disjoint from the corresponding sites at every other failing x. Otherwise use the two prefixes to their first common site to reach that other start within L, beginning inside the prescribed V. When b is off S such a route must pass through b on leaving V. This argument also applies if the initial choice was one of several components attached at x,b. The loss is \(O(|J|/L)=o(M)\). Keep a suffix beyond b to the other S site, trivial if b itself is that site. It misses V before its end because the original route cannot visit b twice.

Now any x,b passage extends by that fixed suffix, giving a true route between S sites of length at most \(L+1+L^{1/5}\), otherwise off all original rails. On one original rail insert it in rail order into the full interval. With different rails use the initial flank of one and the final flank of the other. All prices fit the signed cap and all changes use the same translation for that part. This proves item 2.

Take the through core C of the x,b test in \(V^+\), consisting of all x,b paths. At an internal bivalent the omitted degree requires a Y edge or an ordinary component attached just there and seeing Y. Indeed the core is induced on the retained sites in the test, with one joint per outside component. A full component with its sole contact and no Y incidence would contradict strict one-defect comparison, pruning the contact if a leaf. Each bivalent thus accounts for a separate actual Y incidence. A path C has at least two such sites. If a nonbridge block occurs on its block chain, it must have at least three bivalents other than its entry and exit. Otherwise [the two-spare theorem](../../astra63/fixed_two_spare_step.md) gives two true transits differing by one or two at that block. Keep the other blocks fixed. This contradicts the full signed comparison. These internal block bivalents are also bivalent in C. In particular item 3 has the needed two incidences before any fold.

## 5. Destination multiplicity and individual tests

Fix B as in (3) and omit starts in B, at most \(|B|\). For the other assignments to B, merge b and all Y endpoints to one vertex **separately** at each selected \(V^+\), leaving x as the other pole. Use no edges between exterior sites. The merged vertex has at least three incidences by §4. A duplicate gives a path of length two between distinct names. If the merger is simple, dyadic-freeness there would contradict strict comparison, since only x can be deficient. Prune x if it is a leaf. Thus there is a genuine path of power length between different actual labels of \(Y\cup B\), with interior in \(V^+\) and possibly x.

These paths have disjoint interiors. In particular when the two-contact piece was selected at both ends only one start can remain after the omission, and the other poles belong to B. For each fixed power the projected graph on \(Y\cup B\) is simple and dyadic-free by doubling and lifting, giving at most \(2(|Y|+|B|)\) edges by strict comparison when the label order is below N. For label order at least N the original total number of starts already fits that bound. Summing proves (3). Apply (3) to all b receiving more than \(8\lceil\log_2(2n)\rceil\) starts each. All of their starts together cost \(O(|Y|\ln(2n))=o(M)\), so we can drop them.

For the Y-only fold, a failed test gives a power path between distinct Y names which may now use both poles. A matching of failed assignments on their two poles has size \(O(|Y|\ln(2n))\) by the same disjoint projection. Every remaining failure touches a pole of a maximal such matching. After the preceding multiplicity bound this costs \(O(|Y|\ln^2(2n))=o(M)\) positions. This is [the repeated-end fold](radial_extreme_parts.md#3-folding-even-at-a-repeated-endpoint) here with the destination count made explicit.

In particular each kept assignment has an actual power arm from x to a true Y label by the same fold argument. Merge x with the successful Y vertex, taking a common-neighbor price two directly or pruning b first if b is a leaf. All internal stars are full, the merger has degree at least three and at most one deficiency remains. The resulting forced power opens to the required arm. It may visit b. Also each internal bivalent of C has a genuine decoration, as in §4. Thus [clean signed service](shared_signed_service.md#clean-pieces) is licensed on a maximizing ordinary passage in every retained part independently, taking g above its fixed threshold. We have not imposed simultaneous placement at different b or bounded the true power price by the size of C.

[Controls](shared_clock_owner_check.py) and [receipt](shared_clock_owner_check.txt) test the one-joint choices, actual alternate tip, prefix packing and destination count.
