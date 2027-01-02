# Pass 882 — Leviathan: two-center template with one genuine central bank

Pass 881 established a direct smaller-order comparison by one shared template star. Its equal-pole sufficient interval condition cannot fit an inherited interval of negative signed surplus: a long ordinary-pole branch has ratio greater than two, whereas a bank translated by a long fixed exterior tail can have upper/lower ratio below two. This pass gives a different comparison. The expensive central price is now paid **once** by a single copied bank between two centers, rather than separately in every arm. It gives an exact-menu contradiction even with a negative-surplus **cross** interval when the two same-side exterior systems have compatible actual supports.

This does not assume that arbitrary external banks have independent interiors. The exact mixed-cycle decomposition tells us which exterior choices must coexist, and only those are required.

## 1. Colored sparse support

Use Pass 881's genuine family of disjoint ordinary arms O_i, distinct gates v_i and shared actual hub labels S, |S|=t. All ordinary stars qualify except the original at most one low site; no edges between labels in the retained graph. Partition the gate names into two nonempty prescribed classes A,B. Let m_A,m_B count their physical arms. All incidence counts here count actual edges, not only names.

Perform the same incidence peeling: at a hub whose retained incidence count is at most two discard every arm seeing it. Each of t possible hub deletions removes at most two regions. If each class had at least 2t+2 arms, at least two of each color survive. Select at most three per surviving hub to cover its required degree three (one with three incidences can suffice), then add up to two per color to ensure two selected arms in each. We have a selection I with
$$\boxed{|I|\le3t+4,\quad |I\cap A|,|I\cap B|\ge2,\quad
\deg_{G_I}(h)\ge3\text{ at every used hub}.}$$
All selected arms retain their entire incidence sets. If both original color counts were at least 2t+3, we may **first omit any designated arm**, regardless of its color, and still perform this selection. These are sufficient count conditions, not necessary ones; for an actual configuration use any degree-repairing selection with two arms per color.

No bound on arity of the individual regions, their maximum prices, or their path packings has entered.

## 2. Two-center construction on a selected actual family

Take new vertices z_A,z_B. For each chosen i of color c copy a connected simple dyadic-free two-terminal branch template T_i with all nonport sites full, identifying its ends with v_i and z_c. All copied interiors are fresh and private. Require enough degree at the gate to repair v_i together with its retained incidences in G_I. Let M_i be its entire true terminal price menu.

Between z_A and z_B insert **one actual copied two-contact full-star template** K, called the central bank, with entire true terminal price menu B_K. It is connected, simple, dyadic-free, and has positive degree at each actual terminal and full internal stars. Interiors of different templates and the bank are mutually disjoint. Each center has at least two positive branch incidences and one central-bank incidence, so is full. The original hub degrees are supplied by §1. The resulting graph G' is simple and has at most the original allowed defect, assuming the gate degree checks above. Using more than one template incidence at a center is allowed; no duplicate edge is created due to distinct gates and fresh interiors.

Require the following **actual exterior menu** conditions.

* For two chosen gates i,j in A, each price of M_i+M_j is realized by a simple original exterior path between v_i,v_j. Likewise for B.
* The A same-side realizations have open supports in a specified physical region X_A, and the B same-side realizations in X_B, with disjoint interiors. Both avoid the entire retained original subgraph G_I except at their two designated gates, including its other actual gate labels and shared hubs. In particular if using original paths through actual external centers, those two centers must be distinct and physically outside G_I. One may weaken this requirement to compatibility for the finitely many paired choices in §3, but independent price menus without a verified support guard are not enough.
* For any two opposite-color chosen gates i,j, each price of M_i+B_K+M_j is realized by an actual original exterior v_i,v_j path missing G_I other than these ends. These cross-bank paths may meet X_A and X_B and may use the original bank. Their choices for different pairs need not be disjoint. As in Pass 881, the avoidance requirement can admit other degree-one gates when that exterior is the only exterior being used; the stated stronger version is sufficient and is used below.

These are tests of actual physical price containment, not of merely matching the width or a signed surplus of two interval lists. The use of X_A,X_B means **two** specified exterior regions, not two abstract labels representing the same exterior support.

## 3. All mixed cycles classified

Any simple cycle inside the original G_I is old. One inside the entire copied network is contained in a single branch or in K, because its connecting graph is a tree (two central vertices joined by one central bank, with branch components joined at their designated gates and centers). A cycle wholly internal to one template is dyadic-free.

Consider a simple cycle using both the retained original and copied edges. Each maximal nontrivial portion in the copied network enters and exits at distinct selected gates; otherwise a repeated gate would close a simple cycle before using both parts. It traverses each visited branch or central bank between its two ports, simply and with its true menu price. There are two mutually exclusive possibilities.

1. The cycle traverses the central bank. Its corresponding maximal copied portion joins opposite-color gates via both centers. Both actual centers are now already visited; no other nontrivial copied portion can join two gates without revisiting at least one of these centers. Thus the rest of the cycle is **one actual simple original gate-to-gate path**. Its copied portion's length lies in M_i+B_K+M_j. Use the true cross exterior at that exact price; the avoidance guards make the resulting old cycle simple. It cannot be dyadic.
2. The cycle does not traverse the central bank. It can use at most one copied passage at each center, each joining two same-color gates (an internal central-bank cycle or a return to a single center cannot be a nontrivial portion of a mixed simple cycle). It may use **two** copied passages, one in A and one in B, with original portions between them. Their respective same-side menu containment and the disjoint actual outside supports X_A,X_B now let both be replaced simultaneously by real paths of their exact copied prices. The resulting simple old cycle has exactly the candidate length and cannot be dyadic. If just one center is used, only its one exterior is needed.

This classification remains true for arbitrary numbers of original hub contacts and visits, and when a path through one copied branch or the central bank has many internal choices. It expressly does not claim that arbitrary same-side prices and cross-bank prices can be combined simultaneously: a mixed simple cycle using the cross bank **cannot** also use a same-side passage. This is the reason one shared long bank is legitimate.

Therefore all simple cycles in G' are dyadic-free. If its order is strictly smaller than N, this is a genuine one-defect minimum contradiction.

## 4. Pay the bank only once

The complete added vertex cost, beyond the actual selected union G_I, is
$$\boxed{2+(|V(K)|-2)+\sum_{i\in I}(|V(T_i)|-2).}$$
The two centers are new; every other bank or branch site is charged. If using distinct actual copies of an ordinary serial bank with a bridge at each end to the centers, this count includes all bank ordinary sites; its true terminal menu is the charged summand sum **plus one** when that sum charges only one link per pole. Do not silently remove that extra link. If both centers are the two actual end ports of the copied serial bank (identifications) its minimum and maximum use the corresponding one-fewer-link convention; the center degree checks change accordingly. In all versions use the *actual* menu B_K.

One particularly useful case uses one direct edge v_i-z_c for every branch. Then each old gate must have retained degree at least two. The new branch price is exactly one. The same-side condition requires true price two in the relevant independent exterior region. The cross condition is simply
$$\boxed{B_K+2\subseteq E^{cross}_{ij}\qquad(i\in A,j\in B).}$$
Thus if one actual original bounded bank can be copied, with the correct inclusive terminal prices and these two end shifts present in the exterior, its exact menu works **regardless of the ratio of a cross-bank interval or the sign of its signed surplus**. There is no doubled lower endpoint from two expensive branches as in Pass 881. If same-side paths are realized via two actual short exterior stars with distinct centers, the support requirement is natural. If the original gate has only one retained incidence, use a qualified real branch with gate degree at least two instead; its entire menu must pass the same checks. The direct-edge case cannot repair degree-one gates for free.

Let m=m_A+m_B and assume every ordinary arm has min transverse price at least D≥2 (again no minimum on hub-hub routes). Each omitted arm frees at least D−1 ordinary sites. Suppose every selected branch adds at most w new internal sites, and the one central template adds at most s_K new internal sites. A sufficient smaller-order contradiction is
$$\boxed{(m-3t-4)(D-1)>2+s_K+(3t+4)w.}$$
If the branch choices and bank can be supplied at these costs for the chosen sparse support, and the side sizes permit the peeling, this is a genuine necessary upper bound on m in the surviving minimum. Moreover if both side counts allow excluding any nominated arm, **any one** arm larger than the entire right-side budget can be removed first, again creating a strict contradiction. These exclusions are independent of whether a selected original path has one excursion or many.

In the direct-edge case w=0, the only physical expense is the single central bank. Thus arbitrarily large side-arm multiplicity cannot survive fixed hub count and fixed affordable bank, when the exact two-side exterior support and gate degree conditions hold. The order inequality does not require an ordinary pole of ratio <2 to fit a negative-surplus bank.

## 5. Targeting actual supports, not a new unrestricted claim

The exterior provision should be tested on the physical family, not inferred from a metric alone. An example of adequate same-side support is an actual common exterior hub with one edge to each retained gate of its side, with those two exterior hubs distinct and outside all the retained ordinary regions and shared hubs. The two same-side paths then have price two and are disjoint across sides (they use disjoint chosen gate sets). An actual genuine original connection between these exterior centers could supply the cross-bank menu plus two, provided it avoids the retained original regions and all their gates. We do not infer these hubs from mere small pair distance or from an old class max bound a. General low-class exterior systems may have to be copied or selected to satisfy the two simultaneous same-side avoidance conditions.

The theorem gives a concrete alternative to Pass 881 in the negative signed-debt regime: partition selected gate labels into two groups admitting **disjoint cheap side closure systems**, find one actual inexpensive central bank whose full price menu fits all the genuine cross exterior choices, and check gate degree plus strict total order. If all exterior prices come from a single shared long route with arbitrarily entangled side approaches, those guards may fail. That is the actual unresolved physical obstruction, not a reason to replace prices by uncharged artificial edges. More than two centers would allow several separate bank crossings on one simple circuit and needs a new compatibility analysis; no such generalization is asserted.

**BC-WEAK, BC-STRONG, and the unrestricted Erdős problem remain open.** This finite theorem is unconditional given its explicit physical support, template and degree hypotheses. It avoids both BC-dependent detour input and the disputed signed-margin uniformity. It can eliminate a large comparable-scale arm family without requiring the original exterior ratio to exceed a fixed ordinary-pole ratio, but we have not shown that every genuine separated-class or giant high-ratio receiver supplies the necessary two-side split.

[Finite controls](check_pass882.js), [receipt](check_pass882.txt) verify colored incidence core support selection, and classify every simple cycle on copied double-star fixtures into wholly old, wholly one template, one cross-bank passage, or one/two same-side passages. The synthetic triangular template blocks test physical path combinatorics; their low sites are not asserted to qualify for the actual one-defect comparison.
