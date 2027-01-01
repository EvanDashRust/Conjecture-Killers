# Pass 832 — Broken Chain: independent terminal-menu cardinality bound

**Status: an unconditional polynomial cardinality theorem for actual series components, from vertex minimality and physical path geometry only.** Mabel's much stronger linear terminal-count result has a long chain of local dependencies; here is an independent weaker bound with explicit constants. It is useful as a certified fallback in Pass 822's arithmetic sumset test. It also yields an absolute finite class-size bound for the special case of bounded actual menu cardinality. No universal class-size cap is claimed.

## 1. Setup, exact ordinary savings

Let G be a nonsingleton physical component of a maximal series class in the true vertex-minimal one-defect dyadic-free H of order N. The two distinct actual ports s,t are its only exterior incidences. It has order <N, and every interior site is full except at most the original bivalent q. No degree bound or assumption that G is itself 2-connected is needed here.

Choose a true longest simple s-t path Q of length P. Denote its actual savings set and its excess cardinality by
\[
 K=\{P-r:r\text{ an attained simple s-t path price in }G\},
 \qquad k=|K|-1 .
\]
All savings are nonnegative and zero occurs. All subsequent coordinate differences refer to positions along this physical Q. Every component Z of G-V(Q) has at least two distinct Q contacts, since it has no exterior incidence in H and H is 2-connected. A clean passage uses two different contacts as ends and only Z sites in its open interior. Any such passage between coordinates i,j has price at most j-i by longestness; its saving j-i-price is in K by a real segment replacement.

## 2. A new independent contact-count lemma for arbitrary bodies

Fix one actual component Z of G-V(Q), with its extreme contacts at coordinates u<v. Take any actual clean u-v path R, length p. Put d_0=v-u-p∈K. For every intermediate contact j, take a *shortest* connector from j to the open interior of R, using interior sites of Z and stopping at its first R contact. Such a connector exists because Z is connected and R has nonempty open interior. Let r_j≥1 be its length and z_j the coordinate of its R end, measured from u along R. It misses Q elsewhere and misses the remaining R sites in its open interior. The two genuine clean routes through this connector to the extremes have ordinary savings
\[
 A_j=j-u-r_j-z_j,\qquad B_j=v-j-r_j-(p-z_j).
\]
Thus both A_j,B_j are in K, and
\[
             2r_j=d_0-A_j-B_j,\qquad z_j=j-u-r_j-A_j.        \tag{1}
\]

Group the intermediate contacts by their exact pair (A_j,B_j). In one such group the connector lengths r_j are the same positive integer r, and the R coordinates have the same differences as the Q coordinates: if i<j then z_j-z_i=j-i. If two connectors in this group were disjoint, joining them along the intervening R section would replace Q's span j-i by an actual longer path of price j-i+2r, contradiction. Therefore they meet at an open site of Z; their R ends are distinct, so the meeting is not on R.

**The crossing of two shortest connectors is exact.** At any common open site w, both remaining suffixes down to R have length equal to distance from w to the open R in the graph on Z. Each connector was chosen shortest to that target, and a shorter suffix would shorten the initial route as well. Since the total lengths are equal, w has the same depth on both connectors. Along either connector in Z the distance to the target decreases strictly one per edge. Thus a prefix of the first connector to w followed by the second connector's suffix is simple, and has length exactly r, ending at the second R anchor. Distinct levels preclude accidental repeated open vertices. It leaves the first contact, misses all other Q vertices, and meets R only at its last vertex.

Fix the earliest contact i in a group. For any other j in the same group, use this crossed connector from i to the second anchor z_j, followed by the remaining R section to the extreme v. Its saving as a real i-v clean passage is
\[
           (v-i)-(r+p-z_j)=B_i+(z_j-z_i)=B_i+j-i .
\]
These values are all distinct in K as j varies, including B_i from the original connector choice. Therefore the group has at most |K| contacts. There are at most |K|^2 ordered pairs (A,B). We conclude

\[
                   \boxed{|B_Z|\le 2+(k+1)^3.}              \tag{2}
\]

Here B_Z is the actual set of Q contacts of one component. This bound also holds for the exceptional component containing q, uses unrestricted incidence multiplicities, and does not require the finite additive detour theorem. The shortest-connector condition in this argument is essential; arbitrary intersecting approaches do not automatically have the same crossing price.

## 3. Count ordinary powered returns by their actual saving, without counting power scales

As in Pass 830, every off-Q component containing no global q supplies a real clean passage of price p a power of two at least two. Fold its Q contacts to one center keeping only the interior and their incidences: a duplicate gives an actual length-two passage, otherwise the folded simple graph has ordinary full interiors and a center of degree at least two, and order <N. The forced dyadic must run through that center and is opened to a clean passage between distinct old contacts. Choose one such powered passage from each ordinary component, with genuine mutually private open interiors.

Its span s exceeds p, since s=p would give an actual cycle of length 2p, and s<p contradicts longestness. Its positive saving d=s-p belongs to K. Group by this actual saving d, **not by the power p**.

In a fixed saving group the closed Q intervals of these powered passages cannot be nested, including containment at a shared endpoint. Indeed if an inner interval is contained in an outer interval, replace just the inner segment along the outer Q span by its selected powered passage. The resulting actual path across the outer span has price s_outer-d=p_outer. Its open support misses the outer powered passage because the bodies are different. Joining these two actual routes makes the forbidden 2p_outer cycle. Identical intervals are included in this argument. Thus all left tips in the group are distinct, all right tips are distinct, and any strict overlap is an interleaving.

For two interleaving actual passages with endpoint order i<c<j<e, use the original prefix to i, the first ear i-to-j, the reversed Q section j-to-c, the other ear c-to-e, and the original suffix from e. This genuine terminal path has saving
\[
                    2d-2(j-c)\in K.                         \tag{3}
\]
Fix an interval I with saving d. For every strict right-crossing interval, its left coordinate c is different, so the savings in (3) are distinct members of K. Thus at most k+1 such intervals cross to the right. Similarly at most k+1 cross to the left (distinct right coordinates). At most two further intervals can merely touch its extreme endpoints. Including I itself, at most 2k+5 intervals of this fixed saving group intersect I.

A maximal vertex-disjoint interval subfamily of the group has cardinality at most k: they supply independent real detours, and their cumulative savings, all of size d, give k+1 or fewer distinct menu values. Every interval intersects some retained one. Therefore for each fixed positive saving d at most k(2k+5) ordinary powered bodies are represented, and since there are at most k such savings,

\[
       \boxed{\#\{\text{ordinary off-Q components}\}
                                  \le k^2(2k+5).}            \tag{4}
\]

This counts all power prices together, removing the log(maximum price) factor that would appear in a separate projection by power. It does not presume that the different powers are equal.

## 4. Full-degree site count and the independent polynomial menu theorem

Every chord of Q has price one and saving span minus one, which is positive and belongs to K. For a fixed d all chord spans are d+1; distinct chords have neither repeated endpoints as a pair nor nested spans of equal length. The same crossing-reversal identity (3) applies, and the same fixed-saving disjoint/overlap count applies. Hence the total number of actual chords of Q is at most \(k^2(2k+5)\). This is merely a counting argument on their real edges, not an assertion that a chord's price is an allowed powered passage.

Every internal Q vertex other than the original defect must have at least one incidence outside the path edges. It is either a chord endpoint or a contact of an off-Q component. Equations (2),(4), together with at most one exceptional component and one possible bivalent vertex on Q, imply
\[
 P-1\le
  2k^2(2k+5)+[k^2(2k+5)+1][2+(k+1)^3]+1.
\]
For k≥1, \(k^2(2k+5)\le7k^3\) and \((k+1)^3+4\le12k^3\). Rearrangement gives the clean absolute bound
\[
                           \boxed{P\le96k^6\quad(k\ge1).}    \tag{5}
\]
For k=0 the exact displayed count gives P≤5. Thus a receiver of very large actual maximum cannot have just a bounded number of attainable terminal prices. Whenever its menu is nonconstant, its cardinality excess satisfies \(k\ge(P/96)^{1/6}\). No outside conjectural slope, graph-order power bound, or unresolved Mabel linear-terminal theorem enters the proof. This is weaker than the proposed linear theorem, and is meant as a separately proved explicit fallback.

## 5. Apply this independent cardinality count to the series ring's sumsets

Use Pass 822 notation in an actual large maximal series ring: charged menus X_i=1+L_i, extrema sums A,B, total width W=B-A, maximum individual width H_*, total cardinality excess L_* = sum_i (|X_i|-1), and signed excess E=B-2A. The optional singleton contributes zero width and zero cardinality excess. Every nonsingleton menu of positive width w_i has maximum uncharged price P_i≥w_i. By (5),
\[
 L_*\ge96^{-1/6}\sum_i w_i^{1/6}
          \ge\frac{W}{96^{1/6}H_*^{5/6}}.
\]

To combine this with the earlier arithmetic ingredient, retain exactly the dependencies of Pass 822 §4: the finite terminal gcd-one theorem and the explicit uneven-sumset interval test, together with the strict finite additive margin. In particular for m≥7 actual pieces Pass 822 proved \(L_*<72H_*W/E\), and E≥2m-3. We now conclude
\[
 \boxed{
    E<72\,96^{1/6}H_*^{11/6},\qquad
    m<\tfrac12(72\,96^{1/6}H_*^{11/6}+3).
 }                                                               \tag{6}
\]
Unlike the conditional dense-menu phase conclusion in Pass 822 §5, this application does not assume that L_* is a fixed linear fraction of W or rely on the disputed uniform quantitative order estimates. It is a count-to-price-width relation, with explicit named finite dependencies as just stated.

If each actual piece has cardinality excess bounded by a fixed k_0, (5) bounds all its widths (zero-width cases cost zero). Equation (6) thus gives an absolute finite cap for that particular subclass, independent of N or physical component orders. For the unrestricted series ring, H_* may grow: the large-gap receiver of Pass 816 has just such a growing width. Equations (5),(6) do not solve that remaining branch. They provide an independent effective cardinality constraint and show exactly which input remains unbounded.

## Controls

[Deterministic checker](check_pass832.js) enumerates actual longest terminal paths and savings in small synthetic graphs, clean components, shortest connectors and same-pair classes, and the same-saving interval crossing counts. A deliberately tied-shortest-connector fixture has an actual shared interior hub and three distinct savings obtained by crossing equal-depth connectors. Nested same-saving powered ears in synthetic non-dyadic-free hosts are treated as an explicit exclusion case before checking the nonnested count. [Receipt](check_pass832.txt). These controls are physical geometry and arithmetic tests, not a dyadic-free graph census or a Lean verification of the finite additive/gcd dependencies in (6).

No unrestricted series-class or radial ceiling, complete proof of #64, or independently verified counterexample is asserted.
