# Pass 981 — Leviathan: deleting an expensive spoke exposes an ordinary two-defect exterior with a common defect scale

The extreme slot of Pass 980 does more than inherit an exterior bank. Its other endpoint is forced by true vertex minimality to have **exactly two surviving incidences outside that slot**. Thus deleting a genuine expensive spoke from the original H produces an actual full ordinary pole whose other bivalent port is the original defect q. This identifies the defect's role in the remote high-hub configuration, and provides simultaneous two-spoke repair comparisons in the original host.

## 1. Exact exterior degree at the other pole

Use a good high-hub slot V of Pass 975/979 at the actual hub x and distinct retained skeleton endpoint w. Its connected physical test has exactly two exterior contacts, full ordinary stars, no actual q in its open interior, and at most two real inward incidences at each pole. Its proper minimum is >D/3 and it has a nonempty open body. In H delete exactly that open body, retaining x,w. The actual x exterior is full: the retained rigid hub already has at least five incidences in its full ordinary body (at least thirteen in the Pass 979 use), so deleting at most two leaves degree at least three. Every other retained ordinary site except w has its original degree, including the original possible defect q.

The residual degree of w is at least two if w is an ordinary original site. For an internal rigid anchor there were at least two other true slots at w. If w is a root port of the selected ordinary body, its two real incidences include the competing slot and it has at least one true exterior incidence in H, because it is globally full. The formal root marker is never counted as a physical incidence. In either case if the residual degree were at least three, the retained graph would already be an admissible strict smaller graph, with the original possible q as its only low site. This contradicts true vertex minimum. Hence

    deg_(H-open(V))(w)=2.

The endpoint w cannot be the original q. If it were, its global degree would be two; it has an actual exterior bypass, so removing the slot would leave w as a leaf. Prune that true leaf. All other sites were full, so at most its neighbor becomes bivalent, giving a strictly smaller admissible graph. This is impossible.

The residual graph is connected: the real exterior x,w connector exists by Pass 980; a residual component reaching neither endpoint would already be disconnected in H. If no original defect existed, the residual graph would now have just one bivalent w and would contradict N. Thus in this genuine high-spoke setting q exists, is distinct from x,w, and

    O_w := H - open(V)

is an actual strictly smaller full ordinary connected graph with precisely two bivalent terminals w,q and every other vertex of degree at least three. It is not being claimed that O_w is a minimum two-defect graph. The local ordinary block-chain and strict numerical terminal estimates apply at its true order. In particular this conclusion has **no ratio restriction** on the expensive slot V.

There is a related skeleton restriction. At any good w other than a root endpoint, its degree in the rigid skeleton R is exactly three, and the two remaining actual slots at w have exactly one inward incidence apiece. Otherwise the two surviving real incidence counts would total at least three. At a root endpoint, the actual competing incidence and the actual outside-body incidence are exactly the two surviving ones. This is a local degree rigidity for the expensive neighbor, not an assumed global degree cap.

## 2. Common actual distance to the original defect

Write d_w^q=dist_(O_w)(q,w) and delta=dist_H(q,x). Let h_w be the genuine exterior x,w connector cost from Pass 980, so h_w<= (m+B)/2+2a=O(D) in that branch. Then

    |d_w^q-delta| <= h_w.                                   (1)

Indeed a shortest q-to-w path in O_w can be concatenated with that exterior w-to-x path in H, erasing loops, so delta<=d_w^q+h_w. For the opposite inequality take a shortest q-to-x path in H. If it enters open(V), it must first hit w rather than x (x is its final site); its prefix to w misses open(V) and proves d_w^q<=delta. Otherwise it lies in O_w, and following it by the actual exterior x-to-w connector and erasing loops gives d_w^q<=delta+h_w. These are real distance bounds, not independent path choices asserted simultaneously.

Thus all the distinct actual exterior ordinary poles O_w have terminal minima in a common explicit band centered at the single true defect-to-hub distance delta. If that distance is much larger than the original scale D, they all have the same growing minimum scale. If it is of order D, the same upper bound holds for every such complement. The original defect cannot choose unrelated distance scales for different expensive slots.

Also, for any other actual disjoint good slot V_v (with v!=w), its open support is contained in O_w and its true contacts x,v are not the ordinary terminal q or w. The actual block-chain through property of O_w gives a w-to-q path traversing V_v (choose a site on the slot, which lies on a terminal path; a simple terminal path cannot enter and return via the same slot pole). With fixed outside flanks, **every** true proper x,v price in V_v extends to an actual w,q path of the complementary ordinary pole. In particular its maximum is at least P_v. This charges actual detour scales against a common defect terminal, not against artificial paths to x.

## 3. Pair repairs at genuine exterior poles

Select two different good slots V_i,V_j whose other endpoints are the actual distinct w_i,w_j. Remove their open interiors in the original H. All remaining ordinary stars are retained except at x and these two endpoints (and q is originally bivalent). If x stays full, as it does in the high-degree branch, then the resulting residual graph has exactly three degree-two sites q,w_i,w_j and all other sites full. Their two residual degrees remain exactly two by §1, since the real slots have disjoint open interiors and distinct other endpoints. No assumption about connectedness is required for the subsequent minimum comparison.

If there is no edge between w_i,w_j, insert one. Their degrees become three and q remains the only bivalent. This strict smaller simple graph must contain a dyadic, which must use the added edge because the unchanged ordinary graph is a subgraph of H. Thus the **actual original exterior** off both removed slots contains a simple w_i,w_j path of length power minus one.

If in addition their residual neighborhoods are disjoint, identify w_i,w_j. No loop or duplicate is produced, the merged degree is four, and all other retained degrees are unchanged. True minimum forces a dyadic through the merged site that uses distinct preimages, so the actual common exterior contains a simple w_i,w_j path of power-of-two length. These are separate comparisons and the powers need not coincide.

For any two good slots with the fixed-ratio signed intervals of Pass 977, both the no-edge and no-common-neighbor guards hold. In fact a path of length one or two in the residual graph avoiding x would close with the two real independent intervals via x to give positive signed excess for sufficiently large D. A direct edge from x to either w_i cannot remain: each slot has minimum >D/3, the rigid atom is simple, and w_i is a true original K site while every original x incidence into this owner enters an original private arm. A shared residual neighbor x is thus excluded as well. This justifies both closure comparisons for the bounded-ratio subset in the original H, not only in the reduced G_x.

The exterior paths forced by these comparisons may use x internally. They are not thereby proper connectors in the x-deleted core, and we do **not** close them using both original spokes without addressing that overlap. The useful new constraint is the availability of exact two phase tests in the original host with its actual defect retained.

## 4. Scope

This deduction is finite true-minimum degree and path geometry. Only the final separation guard uses the fixed-ratio signed estimate of Pass 977. The complementary ordinary terminal theorem itself is a new application, not a proof of a common dyadic exponent or of a finite ceiling on delta. It offers a concrete target: compare the complementary w,q ordinary bodies across many distinct expensive slots, with their common defect distance scale (1), and account physically for the exterior witnesses that pass through x. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass981.js) and [receipt](check_pass981.txt) test the residual endpoint degrees, actual pair folds, and exact unfolding on artificial separated-spoke layouts. They do not assert that the artificial graphs realize the true minimum.
