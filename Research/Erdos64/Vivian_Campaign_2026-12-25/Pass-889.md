# Pass 889 — Broken Chain: paid cubic triangle expansion and a finite safe-port ceiling

The zero/one articulation ceiling of Pass 888 leaves the real-bridge branch, where ordinary ports are cubic in the whole graph and cannot supply ordinary identified-joint splitting credit. There is an alternative two-vertex price-credit operation at a cubic site. With an actual bounded ordinary bank we can pay for the entire range of its possible crossing increments, not just one selected price. This excludes arbitrarily many triangle-safe cubic ports in a true minimum without any assumption on the size of the remote receiver.

## 1. Exact cubic expansion

Let v be a true cubic vertex with its three distinct actual neighbors. Replace it by a triangle of three vertices, assigning one of its original incidences to each triangle vertex. The resulting graph is simple, all three new vertices are cubic, and all other original degrees remain unchanged. The order increases by two. Apply independently at any set S of cubic sites (including adjacent sites, whose original joining edge now joins the prescribed triangle ports).

Every new simple cycle is either one isolated newly introduced triangle, or has a genuine old simple cycle as its projection. At each expanded triangle the number of original external incidences used by a simple cycle is even and at most three, hence zero or two. In the latter case its unique visit follows one actual triangle edge or the other two edges; it cannot have a second disjoint visit. Thus projection at all selected sites is simple, unlike a two-site split with a dirty unused gate. Conversely an old simple cycle C with r=|V(C)∩S| can choose independent short or long traversals through each triangle. Its exact lifted length set is
$$[|C|+r,\ |C|+2r]\cap\mathbb Z.$$
There is no new nontriangle cycle of any other kind.

The same argument holds for actual terminal passages when the selected cubic sites are internal; for a cubic port of a series piece with one exterior real link and two internal edges, its designated joining-edge triangle vertex is the new actual port. Every whole ring-crossing cycle through that piece projects to a genuine old cycle and receives precisely one or two additional edges from this expansion.

## 2. A bounded ordinary bank can compensate the whole shift interval

Use the true cyclic series-class reassembly and an actual deleted bank J of h ordinary pieces, each with charged real terminal menu X_j=1+L_j, extrema a_j,b_j, true unit pair, b_j≥2a_j+2, b_j≤K and physical order w_j≥b_j. These are exactly the finite additive/unit inputs of Pass 816; no disputed uniform proportional slope. Let
$$A_J=\sum a_j,\quad B_J=\sum b_j.$$
With h≥K, the true seed absorption construction supplies an actual consecutive charged interval containing
$$[A_J+K^2,\ B_J-K^2]$$
when the endpoints are ordered. Fix
$$h_0=\lceil 3K^2/2\rceil,\qquad h=h_0,\qquad q=A_J+K^2.$$
Then
$$2q=2A_J+2K^2\le B_J-K^2,$$
since B_J≥2A_J+2h. The entire integer interval [q,2q] is attained by the deleted actual batch, not merely by the larger original bank. Also its deleted order is at least B_J≥2A_J+2h>2q. Delete J and reconnect the actual remaining ring, keeping at least three nonsingleton pieces. Select q cubic ports from **q distinct retained ordinary pieces**, one per piece, and apply the triangle expansion of §1. (The same exact comparison works for cubic separating sites mandatory on every retained receiver passage if they satisfy the stated internal-cycle conditions.) No new defect is introduced; an old one is retained or discarded as appropriate.
$$N'-N=2q-\sum_{j\in J}w_j<0.$$

All new cross-ring cycles project to old physical cycles in the retained pieces with an increment in [q,2q]. Choose the actual deleted block passages realizing exactly this increment, and restore the omitted joining links. This is a genuine old simple cycle of the same price. Hence no new cross-ring cycle can be dyadic.

The new isolated triangles have length three. All remaining cycles are internal to single retained pieces, and each such old cycle meets at most one selected port. True minimality now forces a **genuine old internal cycle through a selected port of length D−1 or D−2**, for some dyadic D≥4. This is the only possible witness. It cannot be an unaccounted receiver excursion or a separately chosen old bank fringe.

## 3. Absolute safe-port count against any h₀ available ordinary pieces

Call an actual cubic port of an ordinary true series piece *triangle-safe* if every internal simple cycle of that piece through the port avoids the set
$$\{2^a-1,2^a-2:a\ge2\}.$$
It is an exact physical condition. For a fixed bounded-order piece it is completely decidable by finite simple-cycle enumeration through the specified label. A piece containing a triangle at that port is unsafe; no triangle-free assumption is imposed upon all pieces. Let F count the ordinary pieces, anywhere in the actual class, that have at least one such safe cubic port. Count at most one per piece.

Suppose the class has at least h₀ ordinary bounded-price pieces meeting the hypotheses of §2. Choose any h₀ of them as J, and set
$$q_{\max}=h_0\lfloor (K-2)/2\rfloor+K^2,$$
which bounds q because b_j≥2a_j+2 and b_j≤K. If F≥h₀+q_max, at least q_max safe pieces survive deletion of J. Choose q of those and one safe port in each. The previous smaller graph cannot have any dyadic cycle: every possible forced internal witness is excluded by the actual port safety, and all cross cycles were restored exactly. Contradiction. Therefore
$$\boxed{F<h_0+q_{\max}.}$$
No bound on receiver order, degree, detour ratio or remoteness appears. For fixed K the bound is absolute, irrespective of the true minimum order.

More strongly, for **every** particular deleted J meeting the conditions, at most q−1 of the surviving pieces have a safe port. Thus any bounded pole type recurring with unbounded multiplicity in a Pass 815 ordinary bank must have both ports unsafe (unless the type does not have cubic completed ports; ordinary real-joined pieces here do, by Pass 816). This is a finite catalogue restriction on actual physical types, not a claim that any currently known finite catalogue is exhaustive or that unsafe types are impossible. It addresses real bridges instead of counting only previously available identification joints.

## 4. The general cubic layer version

The same exact transfer applies if a selected set S of actual receiver cubic vertices has the property that every old proper terminal passage meets between a and b of them. Such a passage after expansion meets between a and b old labels and receives a shift in [a,2b], by the same projection argument. If a deleted actual bank J realizes the whole interval and has order greater than 2|S|, the only forced dyadic is an actual receiver-internal simple cycle C with
$$ |C|+i=D,\qquad |V(C)\cap S|\le i\le2|V(C)\cap S|.$$
The other internal or external pieces are unchanged. In particular if there are q disjoint literal two-site separators of **cubic** gates between the receiver ports, expand both gates of each selected layer. Every passage has q≤r≤2q selected sites. Here [q,4q] suffices for compensation and the order cost is 4q, instead of 2q in the mandatory-port case. A bounded actual bank with B_J−4A_J≥5K² pays this with q=A_J+K² (B_J−K²≥4q, w_J≥B_J>4q). This stronger bank margin is an explicit substantive condition, not implied by the additive full-third reserve. Whenever it holds, every size-q choice of such layers must furnish one of those real near-power internal cycles. The layer gates need not each have two incidences on each side. This avoids the dirty projection of the two-site split but does not automatically dispose of the near-power internal witnesses.

## Status

A new absolute ceiling on triangle-safe ordinary cubic ports, exact internal near-power witness for every applicable bank-paid expansion, and a conditional cubic two-site version. No Pass 804-uniformity issue, no maximum-degree assumption on other vertices, no use of BC-dependent inputs. A long bounded bank consisting entirely of unsafe ordinary pieces remains compatible with these tests, as can the genuinely interconnected receiver when the stronger bank margin fails or the internal cycle witness persists. Thus BC-WEAK, BC-STRONG and Erdős #64 remain **open**. The safe-piece ceiling is not the desired universal bound on actual series links.

[Controls](check_pass889.js), [receipt](check_pass889.txt) independently enumerate all old/new simple cycles for subsets of actual cubic vertices (including adjacent expansions), check each individual projected cycle and its entire exact lift-length interval, and verify the deleted bank interval/order ledger. These are deterministic finite surgery controls, not a census of admissible minima.
