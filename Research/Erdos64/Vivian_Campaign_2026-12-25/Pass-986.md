# Pass 986 — Leviathan: all high-hub private receivers form one actual nested forest

Pass 984 gave an actual defect block for a high hub, without using an upper price or degree bound. We now apply that theorem simultaneously at **all** high hubs of the true minimum. Their private branches cannot cross. Inside a private branch, the full exterior of its parent remains in the defect block of any internal high hub. This supplies a genuinely well-founded physical receiver descent, though we still need to make the extreme price obstruction hereditary.

## 1. Every individual high-hub deletion has a two-connected exterior

Let H be the true 2-connected vertex-minimal one-defect graph, with actual q bivalent. At any actual site x of degree at least seven use Pass 984's global theorem: the unique actual block C_x of H-x containing q is 2-connected; every nonempty open branch A at a gate a of C_x is a private connected actual two-contact piece at x,a, with full stars away from its ports. Different branches have different gates, each with actual degree two in C_x and no bare x-a edge coexisting with the branch. Each inward degree is at most two. In particular the gate's global degree is at most four.

For such a branch A, H-A is a connected full ordinary pole with exactly two bivalent sites q,a, by the same degree ledger as 984. In fact H-A is **2-connected**, with no rigid-atom or ratio hypothesis. The degree of x after deletion is at least five, so it has at least three distinct remaining attachment labels in C_x (each remaining branch contributes at most two, each direct edge only one). Choose two of them; their actual x-through routes together with an actual connecting C_x path form a simple cycle through x and at least two distinct C_x sites. This cycle and C_x together are 2-connected. Each remaining branch vertex lies on a real simple passage through that branch between x and its own gate: it is a genuine two-contact open set in the original 2-connected H. To see the through property, take disjoint approaches from the vertex to the two contacts by the ordinary two-fan theorem, truncating each at first contact. Adding any such passage to the previous two-connected material preserves two-connectivity, since its endpoints are already in that material (split at all intervening hits into actual ears). This incorporates every remaining open site. Actual unused edges do not hurt connectivity. Thus every one-branch exterior, even the non-rigid cases, has no intervening series chain.

## 2. Nested owners: exact containment in the original physical graph

Use any two different high hubs x,y. Let A be a nonempty private open branch at x with its gate a, and B a private open branch at y with gate b. If y is an ordinary site inside A, the genuine 2-connected H-A of §1 is a subgraph of H-y, containing q. Thus all of H-A lies inside C_y, the unique q-block of H-y; it is not a different possible complement block. Since B meets C_y only at its gate, its open sites must lie entirely inside A. In particular

    y in A  =>  B is a strict subset of A.                   (1)

The containment is strict because B does not contain its own hub y. If b is not inside A, the real boundary of A says b is either x or a. The former is impossible since b has global degree at most four, whereas x is high. Thus the child gate is internal to the parent or exactly equal to the original gate a. This proves also that x cannot lie inside B in case (1).

In the equal-gate case, the two actual incidences of a in H-A are retained in C_y, and a has degree two in C_y since it is the gate of B. Hence all original incidences of a into A must enter B itself: there can be no direct y-a edge or second off-C_y branch there. This is an exact preservation of the physical terminal incidences at the shared gate.

## 3. No crossing of different high-hub branches

It remains to treat x not in B and y not in A. Neither hub can be the other's gate, since each gate has global degree at most four.

Suppose A,B intersect on an ordinary site. Follow a real path within A together with its hub to x. Because x is outside B and is neither of B's two contacts, it must exit B through b (it cannot visit y). Thus b belongs to A. Symmetrically a belongs to B.

Even if the interiors are initially disjoint, a in B implies b in A: a has an actual incidence into A, and this incidence must reach the outside of B through an actual B contact. That contact cannot be y, so is b. The converse is symmetric.

In all these cases consider the ordinary union U=A union B. Both a,b lie in U, x,y lie outside, and its only true contacts in H are x,y. Each of x,y loses at most two real incidences upon deleting U: it has no incidence into the other open branch because it is not one of that branch's contacts. Their residual degrees stay at least five, q is untouched, every other retained site keeps its degree. Thus H-U is a strict smaller admissible subgraph, contradiction. We conclude that if neither hub is inside the other's open branch then

    A intersect B is empty,   a not in B,   b not in A.      (2)

Combining (1) and (2), and the disjoint branches at any one hub, all high-hub private open sets across H form a laminar family. Any proper intersection is actual strict physical containment in the direction of the internal hub. There are no crossing cuts of this particular type, even if the underlying graph has general crossing two-cuts. In particular their inclusion relation is a finite rooted forest. Descents along branches containing newly identified high hubs cannot return to an earlier or unrelated receiver. No bound on the depth has yet been obtained.

## 4. Exact ordinary through core inside a parent receiver

Suppose y belongs to a branch A at x,a. In §2 we found H-A wholly contained in C_y. The open overlap C_y intersect A consists **exactly** of the ordinary sites lying on a genuine x,a passage in A with y avoided. One direction: any such passage and an exterior path in H-A form a simple cycle, whose union with the 2-connected H-A remains 2-connected, and therefore lies in C_y. For the reverse, use two disjoint approaches in the actual 2-connected C_y from a site in A to the distinct vertices x,a. Truncate at their first hits of the actual boundary of A. They give a genuine x,a simple passage through the chosen site in A, avoiding y. The same edge version follows by subdividing the selected edge for the two-fan argument. Hence all remaining material within the parent is exactly the disjoint ordinary child branches at y (and y itself), not unspecified extra external receivers.

More explicitly the parent's physical terminal menu splits into y-avoiding prices and y-using prices. For a y-using passage, its two approaches lie in the actual y-avoiding through core and run from x and a to distinct y attachment labels u,v. They are mutually vertex-disjoint, with trivial paths allowed at x or a; the two y-to-label traversals are the actual private child menus, or the real unit bare edges. Distinct children are physically disjoint off y. Conversely any such compatible pair of approaches and two chosen child traversals really makes a simple parent passage. In particular with P the parent maximum, P_0 its avoiding-y maximum, L the maximum of the total lengths of the compatible two core approaches, and M the largest child maximum (bare price one), one has

    P <= max(P_0, L+2M).                                     (3)

All length terms refer to actual simple physical choices. If a y-using price exists, its approach system exists; if none, take just P=P_0. Neither P_0 nor L is claimed to be bounded by the local shortest terminal distance. In particular a long terminal tail inside the core may still defeat a numerical ratio descent.

## 5. Scope and next target

The finite laminar theorem and physical recursion require only true vertex minimum, dyadic avoidance, 2-connectivity and the degree-7 threshold of Pass 984. They are independent of all uniform quantitative estimates. In the polynomial-price/subpower-minimum regime, [Mabel's cubic-load theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/183f2213e1f34dd7067d42e2abe523aa5914585d/Research/Erdos64/work/mabel_ii/expansion/shared_cubic_load.md) forces an actual internal high hub in a qualifying extreme ordinary branch. Such a hub's own branches now lie **strictly inside** the parent by (1), with the common gate effect explicitly accounted for. This is a valid route to true infinite descent if the extreme obstruction can be forced to recur in one of its child branches. The new theorem does **not** assert this recurrence: the large price may lie in the y-avoiding core or the two long approaches in (3), or y may have only bare attachments. Those are precisely the remaining geometric alternatives; no order-dependent bound is presented as an absolute ceiling.

BC-WEAK, BC-STRONG and Erdős #64 remain open. [Controls](check_pass986.js) and [receipt](check_pass986.txt) check genuine nested physical fixtures, deletion of every single vertex of the ordinary complements, pairwise branch containment and exact crossing-union boundary accounting. These are finite layout checks, not a search certificate for the original conjecture.
