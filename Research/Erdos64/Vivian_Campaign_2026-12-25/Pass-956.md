# Pass 956 — Leviathan: remove an actual owner, repair only its true private locks, and force complementary power-minus-one paths

Pass954 identifies exactly which original contact becomes bivalent if one owner is deleted. We can exploit it without replacing every lost incidence. The whole owner can be removed as long as each newly bivalent site receives one real new neighbor (subject to the unique defect allowance). In particular a one-lock owner with arbitrarily many contacts and enormous detours must survive an exact family of comparisons deleting its entire body and inserting just one selectable edge. This is true original minimality, rather than an auxiliary damaged test.

## 1. The simultaneous actual repair ledger

Use the original two-pole low hull F_a of Pass953, actual owner components Z outside F_a in the original H, and D0=m-a>2 as holds at a real bank gap of width at least one. The full exterior of the original receiver stays in H. Choose any nonempty family A of actual owners, and let G_A be the physical graph after deleting all their ordinary sites. Only their actual hull contacts lose incidences. Each has degree at least two in G_A, since an ordinary hull site has two actual low-witness neighbors in F_a, and a pole retains at least one inside and one outside original receiver incidence. If the original defect q remains, its degree cannot fall below two; in fact it cannot be an affected contact since it had exactly two original incident edges.

Define the repair set L_A to consist of originally nondefect affected contacts with degree exactly two in G_A. This is an actual set of vertices, not a count of lost edges. If all these sites obtain a new distinct neighbor and every newly inserted ordinary site has degree at least three, the result is admissible. If the original q was removed (or was absent), one such site can remain bivalent. If q remains, every site of L_A must be repaired. The untouched defect allowance is never duplicated. The argument also works if G_A disconnects: an admissible smaller result has a component contradicting the numerical minimum.

For one deleted owner L_{\{Z\}} is precisely its private lock set of Pass954. For several deleted owners it also includes some shared sites: if a hull site has two preserved neighbors after deleting every outside owner, and all owners incident to that site belong to A, then it is bivalent in G_A. Sites with three preserved incidences or a surviving outside incidence are not newly bivalent. Thus merely covering the private locks of the individual owners is not enough in a simultaneous deletion. This is the exact additional degree guard.

## 2. A whole owner can be replaced by a selective star

For any selected owner Z, choose any sublist S_Z of at least three of its actual contacts. Remove all ordinary Z sites and insert one new center adjacent to exactly these actual contacts. No other incidence is asserted. A center has degree >=3; every included contact receives a new distinct neighbor. If the chosen sublists cover L_A (with the above defect exception), the total replacement graph is strictly smaller: each removed owner has at least two sites because distinct contacts cannot share a single outside neighbor at D0>2. All new ordinary degrees and all other original degrees meet the required bound. Different new centers are distinct, so no duplicates arise even at shared labels.

Every simple cycle in the replacement visits a center at most once. If it traverses the center between two actual different labels, replace the two-edge turn by any real proper passage at that pair in the deleted actual owner. These choices at different centers are independent (distinct owners have disjoint ordinary sites), and each lifted path has no other contact internally. Hence every such cycle lifts to actual simple old cycles with length set

    D + sum_Z (P_Z(x_Z,y_Z)-2),

where D is the quotient cycle length and P_Z(x,y) denotes the actual proper integer price menu at the used pair. The sum is a true Minkowski sum, not independently chosen paths inside one owner. A new dyadic witness cannot avoid all changed centers unless it uses some other changed part of the graph, so for center-only replacements at least one center must be used. If the bank stays unchanged and the witness traverses it, varying the original bank across its guaranteed interval remains legitimate independently.

For one owner, only its private locks must be contained in S_Z; all other actual contacts can be dropped. At most the entire old owner is deleted, and no new minimum for an auxiliary subgraph is invoked. The forced dyadic at a single used center is equivalently an actual external x,y path of price D-2 in H-Z, for one pair in the selected sublist. The original menu of that pair must avoid every positive q with q+D-2 a dyadic.

## 3. An even smaller one-lock / two-lock repair, and simultaneous edge repairs

Suppose one actual owner Z has exactly one private locking contact c. For **every** other actual contact d nonadjacent to c in H-Z, delete the entire ordinary owner and insert the one new edge cd. All other contacts already had degree >=3 after deletion; c receives its required third incidence. The result is strictly smaller and admissible. (If the only defect was in Z, one lock would contradict the earlier deletion theorem, so this case does not rely on spending two defects.) By true minimality there is a new dyadic cycle using cd, since all original edges of H-Z are unchanged. Equivalently there is an actual simple external c,d path Q in H-Z of price

    |Q| = 2^j-1, j>=2,                                        (1)

for **every such d**, not just for some pair of the original contacts. For any actual proper return q from c to d through Z, combining Q and that return is a simple actual cycle, so q must avoid all positive prices

    q = 2^k - 2^j + 1

at dyadics >=4. The external witness scale j may differ with d. No claim is made that these witness paths coexist disjointly. If an owner has exactly two private locks c,d that are nonadjacent in H-Z, the same single-edge repair applies to this pair.

More generally for a family A of owners choose one or more real proper passages in each removed body. Require the chosen passages of each owner have pairwise disjoint ordinary interiors; their ends may meet only at actual exterior labels. For each such pair add its edge when not already in G_A; coalesce any duplicates and keep just one physical representative path per added edge. Require the union of the introduced distinct edges, and any selective stars from *different* deleted owners, covers the exact repair set L_A (up to the one-defect rule). Multiple passages in one owner are permitted here only with actual simultaneous disjointness. This produces a simple strictly smaller admissible graph and a forced dyadic. Every cycle using the added edges lifts with independent chosen proper passages across different owners and the fixed compatible passage family within each owner. The price correction for such an added edge is q-1; for a star turn it is q-2.

In particular if many single-lock owners have a common available nonadjacent partner d, all can be replaced by edges to that one true d, provided the shared-contact repair guard is met. In the quotient at most two of these new edges are on any simple cycle, and their original owners are distinct. Thus deleting arbitrarily many such owners can force a dyadic supported by one or two actual original excursions, not a presumed sum of a huge number of arbitrary menus. Every subfamily meeting the degree guard can be tested independently. This is a new owner-specific analogue of the full-bank removal comparison: the common hub is an actual old hull label, not an identification of unrelated sites.

## 4. Exact internal-hull witness alternatives on a locking string

Consider the one-lock edge repair of §3, with both c=z_i and d=z_j internal to the same degree-two string of Pass955, i<j and h=j-i>=2 (h=1 would already be an edge). Let the whole string have length H_s, endpoints z0,z_(H_s), age r. Look first at a witness external path Q entirely in F. As both contacts have degree two in F, Q is either their direct string segment of length h, or it uses the two other string flanks and a real path between the two outer endpoints avoiding ordinary string interior, of some price k. There is no third form. The new cycle through the added edge then has respective prices

    h+1,    H_s-h+k+1.

The first is the local chord cycle. The second is exactly the price H_s+k of an original internal cycle through the full string, minus h-1. Thus whether an F-only dyadic witness exists depends on h and the actual outer-end path menu of this string, not on the exact location of c,d with that span. This is true even when other owners attach to the string because the path is expressly inside F.

For a crossing witness using the new edge and otherwise wholly F in the receiver, replace that edge with the omitted actual string segment. The two flanks must leave opposite ends, so this restores a simple old s,t path through the whole string (no repeated skipped site). Its old price is p_F and its new price p_F-(h-1). If the induced F hull is closed to high s,t paths, then t<=p_F<=a where t is the original shortest. Let T be the next power at or above t+l, and assume t+l>=3 and a<=T-u-1 as in the actual bank gap. If h-1<t+l-T/2, the guaranteed bank interval of the repaired path is strictly above T/2 and below T. Therefore this crossing witness class is impossible. Without the closure hypothesis a high in-hull path is not discarded. Nor does this exclude a route through another retained owner, an internal F cycle of the second form, or a bank passage outside the guaranteed interval.

We have consequently localized an actual family of compulsory witnesses from every nonadjacent partner of a one-lock owner. For many partners on a string, any spans avoiding the exact internal-hull tests above must force external paths using other regions or a different bank class. This is a constraint on the actual graph of repair options rather than expanding a conjectured receiver bound.

## 5. Verification scope

All degree, path and lift statements are finite and use actual original vertex minimality at the stated repair step. No bound on the number of private locks, no unrelated exterior-path compatibility, no artificial smaller minimum, and no conditional signed theorem is introduced. BC-WEAK, BC-STRONG and Erdős #64 remain open. [Controls](check_pass956.js) enumerate exact simultaneous repair sets, selective edge/center operations, physical cycle lifts, one-lock pair choices and string alternative path forms; [receipt](check_pass956.txt). The controls check literal incidences and lifts on artificial fixtures, not true minima.
