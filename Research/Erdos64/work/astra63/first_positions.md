# A physical first-position test on a common-label line

Use a simple bare path \(x_1,\ldots,x_n\) and an exterior vertex z. At every \(x_i\) take a connected private physical arm to z with positive incidence at either end and full degree at all open sites. Arms meet only at z and meet the path only at their own bases. Write \(A_i\) for all available arm lengths. Assume the resulting simple graph is dyadic-free and below the [one-defect minimum](terminal_comparison.md). The argument also works inside a larger host when each new comparison is below this minimum and every nonwrapping price on the original line is safe. In a folded application the latter condition has to cover the entire span used in that argument.

Fix an arm i with two actual unit leads \(x_i u,tz\) and a physical interior P from u to t. Thus u and t have degree at least two in P, all other vertices have degree at least three there, and \(A_i=2+L_{ut}\), where \(L_{pq}\) denotes all simple p-to-q lengths within P. Put \(L_{pp}=\{0\}\). Allow arbitrary degrees and do not assume any interval in a menu. No logical edge is split. The new contact is at an actual vertex.

## Single new contact

For each \(v\in V(P)-\{u\}\) put \(X_v=2+L_{vt}\). Either \(2+L_{uv}\) contains a power of two at least four, or the following holds separately in each direction that has two more positions. In the right direction,
\[
         X_v+(A_{i+1}+1 \ \cup\ A_{i+2}+2)
                   \quad\text{contains a dyadic}.                       \tag{1}
\]
Every witnessing \(p\in X_v\) lies **outside**
\[
                    H_i^-=\bigcup_{j\le i}(A_j+i-j).                   \tag{2}
\]
Use \(H_i^+=\bigcup_{j\ge i}(A_j+j-i)\) for a left witness. These can be different prices.

For (1), take just the three stations i through \(i+2\) and their complete arms, then add the edge \(x_iv\). Its order is within the comparison. The first station is full, so are the second station and z, and only the last station may be bivalent. A forced dyadic uses the new edge. If it uses the old \(x_i u\) as well, it closes internally via a path from u to v in P. A route leaving P via \(tz\) in this case could only reenter it by reusing that edge. Otherwise it uses a v-to-t path in P and the edge \(tz\), then one of the two other arms and its intervening rail. This gives (1). A representation of p as in (2) would realize exactly that length on the old line with the arm at j and the same right witness arm. This cycle is simple since the selected supports are disjoint off z. It proves the exclusion even if the proposed representation uses \(A_i\).

Suppose u has exactly two neighbors \(a,b\) in P. Write \(A_i^a\) for the prices starting through a and \(A_i^{b,\neg a}\) for the prices starting through b and avoiding a. For \(v=a\),
\[
             X_a=(A_i^a-1)\ \cup\ (A_i^{b,\neg a}+1).                 \tag{3}
\]
Indeed a path starting at a either avoids u or visits u as its very next vertex, since u has just one other neighbor. If \(a=t\) the trivial path gives the first term and the second is empty. The internal exception \(2+L_{ua}\) hits precisely when a cycle through u in P has length \(D-1\) for some dyadic D. The direct edge costs three after the translation, and a longer path closes by the direct edge. This exception is the same for a and b. In the absence of such a cycle **both** first-edge tests are compulsory. The avoidance in (3) matters when a later visit to a would repeat the initial contact.

## More continuations and two genuine openings

Here are exact extensions. Use any list of positions to the right, with gaps one or two beginning from i. Suppose the last gap is one. For the extra edge test take the first gap one also and at least two additional arms. In the nonexceptional case (1) holds with the right union replaced by the union of \(A_j+j-i\) over just this list. In particular, if distance one does not witness, distance two does. Thereafter along the odd distances up to the first further odd witness each immediately following even distance in range must witness. For example take the successive distances \(1,3,\ldots,2k-1,2k\) when available.

For the proof use two bare rails as in the [branch comparison](no_raw_branch_power.md), with the modified arm as their initial rung. Start both rails at that rung. For each gap one advance one rail by one new edge. For a gap two advance both rails by one new edge each. Install the genuine arms as successive rungs. At the first gap advance the base of the modified arm, keeping its z end stationary. There are at least three positions, so this stationary end gets a second arm and either a third arm or a rail edge. Every used internal rail position has a rung. At the end only the last moving site can be bivalent. The number of rail sites for ending index j is \(2+j-i\), equal to the original count of line sites in the span plus z. All kept arms use disjoint interiors. A circuit outside the individual rungs uses two rungs, since on either rail successive incidences must be paired in the same order by disjoint sections, with a tie giving an empty section. Thus the distance contribution between any two chosen rungs is their index difference. The proof of (1) and (2) applies again.

There is also a compulsory test **without** a new contact. Absorb \(x_i u\) by making u the first rail site. Its new menu is \(A_i-1\), and its initial degree into the arm is two or higher. The same continuation test holds with that menu and has no internal exception. Upon absorbing both leads the menu is \(A_i-2\), and now a first gap two is permitted as well. A single additional position at gap one suffices in this latter test. When there are just two rungs at gap one the stationary starting end receives an incidence from each rung, at least three in all.

## Four simultaneous tests against the very next arm

Suppose u,t are bivalent in P, at distance at least three. Write their respective neighbors as \(a,b\) and \(c,d\). The choices of v in the first pair and w in the second give four tests. The same internal exceptions work for all of them. They are

* a cycle of length \(D-1\) in P through u or t,
* a cycle of length \(D-2\) in P through **both** u and t.

The powers in the two tests can differ. In the absence of these exceptions, fix only the very next arm j in either direction. Each of the four cells \((v,w)\) must have a price y from one of the following three sets with \(y+A_j+1\) containing a dyadic.
\[
          X_v,\qquad Z_w=2+L_{uw},\qquad Y_{vw}=2+L_{vw}.              \tag{4}
\]
Again every such y lies outside the historical set (2) on the opposite side. There is no need for a second later arm. The order test uses just i, j and z.

Indeed add both \(x_iv\) and \(zw\) on the same initial arm. Every cycle within the resulting arm using just one of the two enlarged ends is covered by the first exception. A cycle visiting both ends uses two internally and mutually disjoint paths joining \(\{u,v\}\) to \(\{t,w\}\) in P. Neither path can use \(uv\) or \(tw\). Replacing the two new two-step turns by those original edges gives a single simple cycle through u and t of length two less. Conversely, every cycle through both terminals uses both prescribed edges, by bivalence. Expanding them to the two turns gives the corresponding cycle in the enlarged arm. This proves the internal characterization. The arm now supplies two incidences at each end. The rail to j and the arm at j give a comparison with at most one bivalent. The old \(A_i\) prices cannot witness. The three alternatives (4) are exactly the remaining possibilities. The same reasoning allows any rail list with gaps one or two, a final gap one and at least one further rung, using the sum of the true displacements.

Here is a way to test the genuinely paired contribution in (4). Call a row v unsupported at j if \(X_v+A_j+1\) misses every dyadic, and define unsupported columns w via \(Z_w\). For **every** cell of the rectangle of unsupported rows and columns there is a witness of one of the following two kinds.

1. A price in \(A_i\) using the prescribed first edge \(uv\) and last edge \(wt\), reduced by **two**.
2. A price in \(A_i\) using both opposite edges, avoiding v and w altogether, increased by **two**.

The shifted price must lie outside the historical set. Indeed a v-to-w path in P containing u must start by u, since v itself is its endpoint and u is bivalent. Similarly a visit to t must be penultimate. If neither occurs, appending the prescribed edges gives case 1. If both occur, erase those two edges of the path to obtain case 2. With just one occurrence, erasing one edge and adding one gives an unshifted price of \(A_i\), which cannot witness. In particular an arbitrary near price on another choice of first or last incidences does not pay this test.

## Short spans with two modified arms

For arms i and j at actual separation \(d\in\{1,2,3\}\), build only those two rungs. At d equal to one let the rails have lengths one and zero, at two use one and one, at three use one and two. Each rung may be modified at either, both or neither end by the same extra contacts. Check the indicated internal exceptions for each performed modification. With one moving rail, it suffices to modify one moving end and at least one stationary end. With both rails moving by one, three of the four ends must be modified. At separation three modify all four. Then there is a pair of actual modified through prices summing with d to a power. The bare rail sites have exactly the asserted degree allowance, including the single intermediate bivalent for separation three. The number of rail sites is \(d+2\), again paid by the original span. Only disjoint supports of distinct actual arms are compared. Price choices on the same arm are alternatives, never simultaneous passages.

These are strict reductions whenever the indicated compulsory prices and internal exceptions are all missing. The new one-defect comparison itself would be an obstruction of smaller order. The tests impose conditions on **actual** terminal incidences, simultaneous disjoint paths and omitted first contacts. A black-box table of whole-arm prices does not by itself supply that information. I have no proof that all physical assignments violate these tests.

The [control](check_first_positions.py) and [receipt](check_first_positions.txt) independently compute the route identities and both internal exception rules on small physical two-terminal graphs, allowing lower degree elsewhere for the control. They check the rail incidences and actual circuits in the displayed wiring diagrams. They do not verify the one-defect conjecture.
