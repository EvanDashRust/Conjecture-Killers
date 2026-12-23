# A proposed exclusion of bounded additive slack in growing full poles

Use a sequence of finite simple 2-connected dyadic-free full poles X, with two bivalent terminals s,t and all other degrees ≥3, of order below N. Write d,b for the actual terminal minimum and maximum, and use \(q=b-2d\) to avoid confusion with terminal t. Suppose d tends to infinity and q is bounded, fixed after subselection. Then N is infinite, but we only need the finite-order tests already given and bounded modifications omitting divergent pieces. By full_third.md, q≥3 on X and every nonbridge full pole encountered below.

This is a reduction **conditional on integer transport (B) and its physical hypotheses** in pole_transport.md. The references to pole_phases.md concern direct comparisons, not any infinite binary assumption. We also use the ordinary spare and short-length theorems. All subsequence assertions refer to arbitrary sequences, including any resulting descendant family.

## 1. Decomposing into pairs

We need the following form of the finite chain reduction. A stage consists of two full private transits which must be crossed from the s side to the t side. Distinct stages are ordered serially. One may use either transit at a stage. Each transit has a physical minimum m, maximum B, ordinary surplus σ=B−2m+1. A bare transit is a single edge. A nonbare transit is a chain of nonbridge full blocks and bridges between its actual contacts, since its completion by the contact edge is 2-connected, its internal degrees are ordinary and no off-chain piece is possible. Every open nonbridge block has its entering and leaving vertices bivalent by N. If the nonbridge blocks have charges \(q_\ell\), then
\[
            \sigma\ \ge\ \sum_\ell(q_\ell-1),
\]
with equality only if there is one bridge between every two consecutive nonbridge blocks and a leaf edge at both ends. Indeed no two successive bridges are possible, so their number is at most the number of nonbridge blocks plus one.

For the disjoint-mark core use the full integer budget (1) of pole_transport.md at slope two. It applies to **two marks on each side**, even if the core K has a cutvertex, by the ordering and completions verified there under the low-cost side lemma. The use of the inequalities here requires only the auxiliary 2-connectivity, not that physical s,t are of any larger degree. The four private end arms form one pair at each end. Each gap has a pair of independent private moving rails, allowing a stationary site at cost zero with no surplus. Ignore any all-bounded pair in naming the *divergent* stages. By (B) the listed steps, bare movements, all nonbare private pieces and their nonbridge blocks have bounded count. All nonprivate local crossing prices and rung prices stay bounded. All such bounds depend at most polynomially on q: (1) bounds the total of errors, terminal discrepancy, short slack and private surpluses by \(2q+2\), then (B) bounds the total ordinary movement by \(O(q)\). Reading the discrepancies and local prices as in the proof after (1) gives polynomial bounds. This last observation is only used to bound the price of a connector consisting *entirely* of such steps and branches of polynomially bounded prices.

In particular the minima of the two members of each pair differ by a bounded amount, polynomially bounded in q, using the increments of the two global distance labels g and the short slack. Unbounded minima occur in pairs. Use a subsequence fixing which private block distances diverge and bounding all remaining ones. Let n be the number of divergent stages. There is at least one since d diverges. We have
\[
              \sum_{\rm all}\sigma_i\ \le\ 2q+2.                  \tag{1}
\]
The all sum includes the nondivergent private pieces. At equality all staircase errors and short slack vanish and the final γ is ≤1 in the notation there.

Here are the remaining core cases for this description.

* If X minus its terminals is disconnected, the two components each have one attachment edge to either terminal, by bivalence and 2-connectivity. These are the two transits between s,t. Both are divergent since each minimum is at least d, both maxima at most b, hence both σ≤q+1 and their minima differ by O(q).
* For a common mark x in the pruned core with two marks on each side, write i,j for the other marks if distinct. For a simple core path of length h between marks u,v on opposite sides the arm estimate gives
\[
 z_{uv}\le h\le 2z_{uv}+q+2-\sigma_u-\sigma_v,\qquad
              z_{uv}=d-m_u-m_v .
\]
If x is the only common mark, the i,x and j,x maxima each exceed the i,j minimum by at least one. Indeed K−x is connected since each component meets both i,j, and the core gives both orders x,i,j and x,j,i by the block-and-fan argument in critical_common.md. Write \(p=z_{ix},r=z_{xj},m=z_{ij},\epsilon=-z_{xx}\ge0\), distinguishing which side x denotes. Thus \(m=p+r+\epsilon\). The two indicated maxima together are at most \(2m+2q+4-\sum\sigma\), and at least \(2m+2\). Hence the four arms obey (1). The initial legs in the two orderings each cost at most \(2q+3\), since the final legs cost at least m each. Thus p,r are bounded above, and each is bounded below by the arm estimate. Also \(\epsilon\le(q+2)/2\), giving polynomial bounds on all mark-to-mark prices and on the differences between arm minima on each side.
* With two common marks x,y, the two crossed upper estimates similarly give \(2h\le2q+4-\sum\sigma\) for every simple x,y length h. Thus (1) holds and the arm minima in each pair differ by O(q), using the lower bounds on all four z's and the two nonpositive diagonal ones.

In the common cases only the two terminal arm pairs are counted. Connectivity of K suffices for the required path compositions. In the disjoint case the ordered cells between successive divergent pairs are connected at all the incident sites. In detail, between two such stages there is a rung or an active or disjoint interval joining the two rails: gaps were taken maximal between these listed steps. A rung joins its pair, an active interval joins all three ports, and a disjoint interval joins all four ports by its proper types. Each intervening private rail can be followed to a participating site. The side up to the first or after the last stage is connected similarly, using the actual terminal arms. In the common-mark case the core itself joins all the contacts. Thus an arbitrary choice of one transit per divergent stage and an arbitrary route in each picked transit extend to an s,t path, by separate connectors in disjoint intervening parts. A shared contact at a side is used only once with a trivial connector where needed. There is no claim that all these paths are disjoint from one another. In the case of disconnected terminal deletion a pair alone makes the stage.

Consequently, upon choosing either member of every divergent stage, then taking all its divergent nonbridge blocks as children i, one has
\[
                   d=\sum_i d_i+O(1),\qquad b\ge\sum_i b_i+2 .       \tag{2}
\]
For the minimum, the upper bound uses the bounded intervening pieces and the lower bound follows by compression or by \(2d+\Lambda=\sum m_i+\sum(A+D)\) in the disjoint case and the arm comparisons in the others. For the maximum the two extra edges are available at the two terminal sides. If a divergent stage is an end arm, that terminal has just one incidence in the arm and so its first edge is a leaf of the arm. Otherwise at least one edge on that side precedes the chosen first block or follows the last one. A private block might itself reach a core contact without a leaf edge. We account for this below.

The strongest comparison needed from (1) for several stages is this. At each divergent stage choose the rail minimizing the sum of \(q_i-1\) over divergent blocks. If there are r children in all, then
\[
              r\ge n,\qquad \sum_i(q_i-1)\le q+1 .                 \tag{3}
\]
For n≥2 this implies \(q_i\le q\).

## 2. Saturation at two chosen blocks

Suppose n≥2, r=2 and (3) is equality. Then n=2 and all comparisons in (1), the block count and the averaging of the two wires are equalities. At each stage the two wires have the same total weight \(q_i-1\) in their divergent blocks. They may at first have **different numbers** of such blocks. Nevertheless each of the four entire transits has a leaf edge at either end and no bounded nonbridge block. There are no other nonbare transits.

In the disjoint-mark case all errors vanish, so there is no disjoint step and the first listed step must be a unit rung (\(\theta=0\) initially). The same holds just after each double divergent move, since F=U there. Before another divergent move there can only be unit rungs and at most one bare gap between them. Here is one check of the constant details. Use the full update on unit rungs, which also obeys uncorrected integer transport with nonnegative errors and hence all its errors vanish. After a unit rung with F=U beforehand, the two new unrestricted values differ by at most one. After a single bare move between listed steps the new θ is at most two, since the stationary clean value now equals its old unrestricted value. After another unit rung the unrestricted difference is at most two, and the next such move gives θ≤3. Two consecutive single moves between three successive unit rungs give a square (adjacent triangles), and two moving edges between unit rungs give a square. An empty gap cannot separate two rungs. Empty or double bare moves leave θ at most its previous bound or reset it to zero. Thus one cannot first encounter an active zero step (needs θ≥15), or a long zero rung (needs θ≥14). No bare movement can precede the first divergent pair when starting with the terminal triangle, since even a single movement before another unit rung would give a square through the terminal. Similarly at the opposite end. At an end with divergent terminal arms, one bare single move between two rungs before the next divergent stage belongs to the middle region, as below.

For two common marks, equality of (1) forces the sole mark-to-mark length to be one, so K is the single edge by the one-deletion condition and the private spread. For just one common mark, equality forces both initial legs from x to be unit and the two final legs to have equal lengths m. In particular the edges xi,xj exist. All four transits are divergent and equality gives \(\epsilon=0\). We return to this case below.

In the first two cases the two outer pieces are each a singleton terminal (when divergent terminal arms are used), or a triangle at the terminal. Each has attachment costs of minimum \(u=0\) or 1 and maximum \(2u\) to each of its two sites. In the middle there is one unit edge between matching contacts, or a triangle with the two pairs sharing one site. The triangle is impossible. In fact the through minima on the four contact choices in that triangle are all one except the shared-site choice of zero. The maxima are twice those minima. With \(q_L,q_R\) the charges of the two chosen blocks, we have \(q_L+q_R=q+3\). The translated wire maxima are \(2m_i+q_L-2\) and \(2m_j+q_R-2\) on their respective sides. Thus for each pair choice the obtained longest path minus twice its short cost is \(q-1\). Every one of the four short costs must equal d by integrality of lengths and \(b=2d+q\). This would require the two matching sums of the middle minima to agree.

The single-edge case now forces the two transit minima on the same side to coincide. Indeed each straight choice, with middle cost zero, is shortest by the same computation. A crossed choice with unit price has longest minus twice shortest \(q-2\), so has minimum at most d+1. Both must have minimum d+1 by the total of the straight choices. This proves equality of the two minima at each end.

For just one common mark in the equality case above, the direct s,x,t path has longest minus twice its own minimum \(q-1\). Hence the two arm minima sum to d. By the two ordered estimates (both include their initial edges), each of the other two choices involving x has maximum external transit at least \(m+1\); its own minimum transit is one. We have \(p,r\le1\) from the two actual edges and \(m=p+r>0\), and the upper bounds on the two maxima sum to \(2m+2\). Since both wire charges are equal on their own sides, these two upper bounds individually are \(2p+1,2r+1\). Hence \(p=r\), giving \(p=r=1\) and \(m=2\). The two ordered paths yield a square with xi and xj. This excludes the case.

### Local phase bound in the remaining geometry

Write m for the common minimum on one side, \(q_0\) for the charge there and \(M=2m+q_0-2\) the common maximum. Call P the dyadic nearest m after limiting in relative units. More precisely, the following argument forces a dyadic P within \(O(q_0)\) of m with
\[
                            2P-M\le2 .                       \tag{4}
\]
Each underlying wire after removal of its two leaf edges is a connected full pole. In translated prices (including both edges) it has a price giving a dyadic after each of the single shifts \(-2,-1,0\), and some price after one of shifts \(1,2\). The first three follow by identifying the stripped terminals or adding an edge or adding a path of length two. The last is the triangle comparison. All distances diverge.

Let D be the next dyadic strictly above m. If \(m\le D/2+1\), take \(P=D/2\) in (4). If \(M+2\ge2D\), take \(P=D\). Otherwise all the tests at shifts −1, 0 and {1,2} use just D. A singleton outer piece gives a physical closure at offset one via the unit middle edge. Use the shifted witness at 1 or 2 on one wire and the witness at 0 or −1 on its mate. A triangle outer piece gives physical offsets 2,3. If the two positive shifted tests both use shift two, take one of them with a zero shift opposite; otherwise take the two positive shifts. Both alternatives contradict dyadic exclusion. This proves (4); only the shifts −1,0 and {1,2} were used.

Thus at saturation d has the form \(P_L+P_R+O(1)\). Also for the chosen two block children the individual values \(e_i=2P_i-b_i\) are at most four by (4), while
\[
             e_X=2(P_L+P_R)-b \le e_1+e_2-5\le3.             \tag{5}
\]
Here the longest crossed route has the four leaf edges plus the middle one, with any additional outer costs nonnegative.

## 3. One divergent pair, including possible shared vertices

Suppose n=1. Remove the leaf edges, if present, from both ends of each entire divergent transit, retaining the remaining full connected poles \(Y_1,Y_2\). A direct terminal edge alone was not divergent. After stripping, the two terminals of each \(Y_i\) are distinct of degree at least two, hence bivalent by N. Each side S of X, at s or t, is connected at all the contacts. Each of the two joins from S to its corresponding \(Y_i\) is either an attachment edge or a single vertex shared by S and \(Y_i\). Different \(Y_i\)'s are disjoint. At coincident original contact sites (the same terminal s or t) both join edges are present. A shared terminal of \(Y_i\) has degree at least one in S, by the degree condition in X. If that degree is one, put the shared site entirely in \(Y_i\) and make its unique remaining edge in S the attachment edge instead. This is just relabelling. The discarded leaf was not s or t, and the two contacts can still be joined within S. In the degenerate case where S was one edge between its two contacts, s would coincide with one of them. In such a case s was attached by an edge, and the other removal leaves a singleton.

Index the two sides by S and T. In S denote its two contact sites by x,y, with possible coincidences, and write \(\alpha_i(S)=0,1\) for the join length. For i=1,2 let \(m_i(S),M_i(S)\) be the minimum and maximum connector prices including this join, from s to the corresponding terminal of \(Y_i\). Set
\[
                   c_i(S)=M_i(S)-2m_i(S)+1 .
\]
Then \(m_i(S)\ge1,\ c_i(S)\ge0\). The claims in detail are as follows.

* For three distinct sites s,x,y in S the terminal s has degree two, x,y have degree at least two by the normalization, and all other sites have degree at least three. Use the connected one-spare estimate spare_detour.md from s to each, and add \(1-\alpha_i(S)\) to the ordinary difference to obtain c. If any shared site was removed in the normalization it became the near terminal of the slot, all its incident edges staying physical. A loss at another contact when deleting a leaf makes the contacts coincide and is covered separately.
* If s=x differs from y then s is a leaf in S and the attachment to s is by an edge. Delete s to see that the ordinary difference on the turn to y is at least two, by full_third.md. Indeed its former neighbor and y have degree at least two if distinct, and if equal a nonempty piece with only that common site possibly low is left, impossible by pruning. The turn at s itself costs just one including the join. If x=y differs from s, the same ordinary estimate, possibly stripping the contact leaf, gives ordinary difference at least two. Here too the pruned neighbor cannot be s by the one-defect test. Finally if x=y=s the side is a singleton and both attachment edges are present.

In the three-distinct case, the claimed minimum degree at a contact with attachment edge uses that this edge is its only loss in the side. A shared vertex not removed initially has side degree at least two. When α=0 at a repeated host in the second case, the side degree is allowed to be one there. Coincidence with terminal s always requires an attachment edge since s is bivalent in X.

Write \(q(Y)=b(Y)-2d(Y)\), using the actual full pole extrema. Every connector choice on each side extends any chosen child transit with exactly the corresponding added costs. The sides are disjoint and there is one attachment to the child on each side. Thus
\[
        \sum_{i'\subset Y_i}(q_{i'}-1)\le q(Y_i)-1
                 \le q+1-c_i(S)-c_i(T),                     \tag{6}
\]
where the sum is over its divergent nonbridge blocks. The first bound counts bridges as before; with no terminal leaf there are at most k−1 bridges between k nonbridge blocks. The second compares longest and shortest extended routes. In particular every descendant charge is at most q+2.

All prices between attachment sites in each side stay bounded along the sequence. For example, either connector to x or y has bounded minimum by the decomposition. Its maximum is bounded by extending the corresponding \(Y_i\) to the other side in a terminal path of X, using \(b=2d+q\), the bounded difference \(d-d(Y_i)\) and full_third.md. For any x,y path in S approach it from s at first contact and follow each of the two portions separately. Its cost is at most the sum of the two connector maxima before the join edges.

As in the four comparisons of pole_phases.md, join **both** terminals of \(Y_i\) to S, using its two actual join types \(\alpha_1(S),\alpha_2(S)\) at the two sites. If one or both were shared, perform the corresponding identification. Different shared attachments have distinct hosts. At repeated hosts at most one can be an identification, and the large distance in \(Y_i\) excludes any duplicate edge. Degrees are restored as required, since both \(Y_i\) terminals had degree two and the attachment types encode precisely the number of original missing incidences. Any dyadic cycle must cross the two pieces. The four resulting comparisons have length sets
\[
        {\cal L}(Y_i)+\alpha_1(S)+\alpha_2(S)+{\cal L}_{xy}(S)
\]
and similarly for T, writing \({\cal L}_{xy}=\{0\}\) at coincidence. Each contains a power. Opposite choices (i and j distinct in the two different sides) cannot have the same power, since their sum closes into a physical simple cycle of X. All four sets are in \([d-O(1),2d+O(1)]\). Hence the possible powers are \(P,2P\) for some \(P=d+O(1)\).

Write \(e_X=2P-b\) and take any high comparison, say \(Y_i\) joined to S producing \(2P\). With j the other child, the first-hit bound on a path between the two contacts gives
\[
   2P\le b(Y_i)+M_i(S)+M_j(S)
       \le b-M_i(T)+M_j(S).
\]
Hence \(M_j(S)\ge e_X+M_i(T)\). It follows that the branch j opposite the high comparison satisfies
\[
                 b-\sum_{i'\subset Y_j} b_{i'}\ge e_X+2.    \tag{7}
\]
The sum is again over the divergent nonbridge blocks only. The minimum one per connector was used. A large \(e_X\) necessarily makes a connector on a side long.

### A finite turn test for the small charges

We claim that in the three-distinct case with ordinary turn excesses
\(r_i=M_i(S)-\alpha_i(S)-2(m_i(S)-\alpha_i(S))\), one has
\[
             r_1+r_2\le1\quad\Longrightarrow\quad
                    \text{S is the triangle on }s,x,y .   \tag{8}
\]
Both x,y are then bivalent already in S. Indeed if one is of degree at least three, the other turn has excess at least three by full_third.md.

First S is 2-connected under this assumption. If deletion of a site v disconnects S, each component has at least one of s,x,y other than v (otherwise apply the one-defect test at its attachment, stripping it if a leaf). A component with exactly one such site p gives v,p excess at least three or at least two according as v has at least two incidences there or just one. For the latter strip the leaf, using the one-defect test if its neighbor is p. If every component has just one exceptional site, take a turn from s to a different named site across v or to v itself, a contradiction. Otherwise the two components contain one and two such sites, so v is not named and has degree at least three. Choose the s-to-other turn crossing from the singleton part to the two-site part. The latter continuation has excess at least zero by the connected spare result, or at least minus one if v is a leaf there. In the leaf case remove v first. If the neighbor is an exceptional site whose degree drops to one and is the target, the continuation to this target is the single edge. If it is the other exceptional site, strip that leaf too. The remaining neighbor and the target give an ordinary two-terminal test of excess at least three, so the two stripped edges still leave gain at least one. Coincidence of that remaining neighbor with the target is impossible by the one-defect test after pruning that site, since it originally had degree at least two. In all cases the two sides cannot both have a v leaf, so the total is at least two.

Use the pruning of turn_balance.md keeping x,y as the right marks. If there is a common mark x, let J be its private arm from s. If bare, the s,x maxima are at most three and the edge sx excludes a return of length three by a square. Every simple s,x path using the other part has length exactly two, with unique intermediate site by square exclusion; every vertex is on an s,x path by 2-connectivity. Thus S is the triangle. Otherwise \(b_x\ge2d_x+1\), the arm minimum is \(d_x\), and necessarily \(r_x=1,r_y=0\). Both s,x are leaves of the other side H containing y. In the notation of the common-mark analysis of turn_balance.md, split H into prefix and suffix distances a,c and the middle block on A,X containing y internally, with turn distances \(u=d(A,X),v=d(A,y),w=d(X,y)\), using a trivial block at a junction y. We have \(c\ge1\), since x is a leaf. Via H its maximum gives \(2d_x+1\ge 2(a+c+u)-2\), hence \(d_x\ge a+c+u-1\). Via J then back through H from x to y we have
\[
             2(a+v)\ge 2d_y\ge (2d_x+1)+(2c-1)+2w .
\]
Since \(v\le u+w\) this gives \(2c\le1\), impossible.

For disjoint marks with no interior separating pair, or a cutvertex in the core, the two-chart estimate of turn_balance.md gives \(A+\sum\sigma\le3\), A the smaller sum of proper crossing minima. In detail the two traversals cost together at least \(3A\), the two left arms at least twice their minima minus two plus their surplus sum, and the right total is at most twice the arm minima sum plus \(2A+1\). Hence the two arms are bare since \(A\ge2\). Both turn minima are at most three by the matching attaining A. Thus both maxima are at most seven and the short list in spare.md applies. Only the triangle has a prescribed pair of turns from s with total excess at most one, a contradiction here.

Otherwise use the integer transport from s up to the terminal pair x,y with global distance labels g. The final unrestricted sum minus twice its distance sum is at most one. Thus, since the input equals the sum of the two arm surpluses minus one, the budget gives
\[
        \sum\sigma+\sum\mathcal E+\max(0,\gamma_f-1)+2\Lambda\le1.
\]
Here the displayed σ sum includes the two initial arms and every moving rail. In particular they are all bare. At every output O≤0 (the final Ψ is at most one). A first active interval from the bare arms is impossible by strict_active.md. A first disjoint interval is impossible by bare_ordinary_chart.md, whose local hypotheses are exactly the ordinary interval and two-contact conditions here. Both exclusions still work immediately after a unit rung by ignoring it. A first rung can only be the unit, giving a bare terminal triangle. A second rung before an interval is impossible: a unit is ruled out by the square through the terminal with one bare move or the two moving edges, and a nonunit by its price at least fourteen. If there are no intervals one cannot reach the other disjoint pair.

After a bare triangle and one or two moving edges, the active step still gives O≥1 since the incoming clean sum is at least −2 by direct extension and strict_active.md applies. The corresponding disjoint interval has O≥2 except for the single hexagonal exception in ordinary_triangle.md, by [the one-move local chart](one_move_chart.md) and [the two-move local chart](two_moves_ordinary.md). These are its **local** one- and two-move chart estimates, which use no upper bound on terminal lengths beyond the local outgoing test. In that exception both unrestricted maxima are at least seven, the clean minima at most three, so final Ψ would be at least two. No further listed step is possible by the weak-prefix argument of ordinary_triangle.md: after bare movements the inter-site lengths two through seven, translated by the number of moves, exclude a unit rung and the incoming clean sum excludes a long one. A subsequent disjoint step already gains strictly by the disjoint I-to-O estimate. For an active step, with no intervening movement the discrepancy θ is two, and after a single movement at most one, while two movements reset it to zero. Zero error active requires θ≥15. Here one may use the exact small prefix data and propagate just the corresponding lower-bound families. This proves (8).

In particular when \(c_i(S)+c_j(S)\le1\) the side is either a singleton or this triangle. In either case the cost of any crossing of that side including its two joins is at most \(M_i(S)+1\) for **both** i. In a triangle this says \(2+\alpha_1+\alpha_2\le 2+\alpha_i+1\), and in a singleton it is immediate. Comparing with \(M_i(T)\ge1\), a high comparison using such a side forces \(e_X\le0\).

## 4. Finite sums of powers and the upper error

Here is a way of avoiding any hypothesis that different stages have comparable scales.

**Claim.** On a subsequence of every family in this note with fixed q, there is a number \(P_X\) at each index, a sum of a fixed finite number of diverging dyadics, such that
\[
                           d=P_X+O(1).
\]
As a total the number is unique eventually on common subsequences: two such totals differ by a bounded integer divisible by the smallest of the finitely many powers involved, and this divisor tends to infinity.

Induct on q. With n=1 the four comparisons already gave this conclusion with one power. With n≥2 use (3). If r=2 at equality, use the two local phases proved in Section 2. In all remaining cases every chosen child has \(q_i<q\), since each of the other r−1 children costs at least two. Use the finite sum of their answers and (2). This also proves the initial case q=3.

Define the integer
\[
                         e_X=2P_X-b,
\]
constant on a further subsequence. On selecting any route as in (2) we can apply the claim to all its divergent block children separately. By uniqueness their masses sum to \(P_X\) **exactly** on a common subsequence. Thus
\[
                   \sum_i e_i\ge e_X+2,                      \tag{9}
\]
and for the choice in (7) the stronger comparison is
\[
                   \sum_i e_i\ge 2e_X+2.                    \tag{10}
\]
Both equations are finite calculations on a common subsequence, independent of all future refinements.

For each fixed q the possible values of \(e_X\) when n=1 are uniformly bounded **above**, even though a bounded connector at a fixed node need not be bounded uniformly beforehand. Otherwise diagonalize by taking one sufficiently large graph for each increasing value e. Its neighboring dyadic P satisfies
\[
               d=P-h,\qquad h\longrightarrow\infty,\qquad h=o(P).
\]
Indeed \(2h=e+q\) and we can require \(P\) arbitrarily large at each fixed e. This new sequence has a subsequence represented within \(O(1)\) by a sum of a fixed finite number of diverging dyadics. Divide by P and pass to limits on each summand. Those of positive limit are exact fixed ratios of P eventually, since dyadic ratios are discrete away from zero. They sum in the limit to one, hence already sum to P exactly. The remaining terms are nonnegative. This contradicts approximation of \(P-h\) to bounded error. For n≥2 the same uniform upper bound at fixed q (with a possibly different constant) now follows by induction on q. In the two-child saturation case use (5); otherwise (9) bounds \(e_X\) by the sum of a bounded number of bounds for strictly smaller charges.

## 5. Descent

Contrary to the hypotheses, suppose such a family exists. Whenever \(e_X\le0\), (9) implies at least one child has a strictly larger e. Thus after finitely many refinements we may assume \(e_X>0\). We show how to pass at every step to a child with strictly larger positive ratio
\[
                            \frac{e_X}{q-2}.
\]
At n≥2 use (3). Except in two-child saturation,
\[
                        \sum_i(q_i-2)\le q-2.
\]
Indeed for r≥3 subtract r from the right side of (3) and for r=2 use strictness and integrality first. Apply (9) and choose a child with the improved ratio. In the saturation case \(e_X\le3\), and some \(e_i\ge(e_X+5)/2>e_X\) by (5); here \(q_i\le q\) as well. Thus all n≥2 steps can be taken without any increase of q.

At n=1 use the branch opposite the high comparison in (7). If it contains k divergent children then
\[
                 \sum_i(q_i-2)\le q+1-k ,
\]
by (6). For \(q\ge4\) or \(k\ge2\) this is at most \(2(q-2)\). Use (10), obtaining a strict improvement. For \(q\ge5\) the ratio increases by a factor of at least \(2(q-2)/q\ge6/5\). If \(q=3,k=1\), this argument still works for a child charge at most four. A single divergent child of charge five forces its entire wire charge to be five and both its side charges zero by (6). If the *other* wire has charge at least four, its two side charges sum to at most one. Thus at each side the sum of the charges on both connectors is at most one, impossible by (8) and \(e_X>0\). The other wire therefore has charge three. It contains just one divergent block of charge three by (6), and (9) applied to **that** wire gives the strict improvement without raising q.

### Preventing unbounded q

We need one further observation only for n=1. There are absolute constants C,p such that if
\[
                             e_X>Cq^p ,
\]
a strictly improving child **of charge at most q** can be chosen, by selecting the lower-budget wire. The reason is that, by (7) and its proof, one of the side connectors has maximum at least \(e_X+1\). That side excludes both selected transits (apart from the possible shared host sites). If there were fewer than two further nonbare private pieces in the decomposition of Section 1, every remaining private price would be polynomially bounded in q: an isolated nonbare transit would face a stationary site or bare mate, and the minimum difference and the surplus have the stated bounds. This includes the common-mark case; in the disconnected case there is no other material.

To spell out the polynomial bound for the side connector, the number of interfaces and all errors and surpluses are \(O(q)\) by (B) and (1). From final γ, the reverse bounds on γ at gaps and active intervals use respectively drops at most \(\mathcal E+2\) and \(2D+\mathcal E+2\), and a disjoint input has spread \(O(A+\mathcal E)\). Hence every γ is \(O(q)\). For an active step \(B=O(D+\mathcal E+2)\), and both proper maxima to the stationary site are \(O(q)\) by their difference bounded by B and the smaller bounded by \(j+\gamma'\) as in pole_transport.md. Its unrestricted maxima are then \(O(q)\). At a disjoint step every crossing is \(O(q)\) by extending from the cheaper clean prefix and using the bounded input spread and increase of S. A same-side passage is then \(O(q)\) by approaching it from the other side at first contact in the connected interval and using both continuations. The forward increase of θ is \(O(q)\) at any step: at a single private move the old moving discrepancy survives and is at most \(\theta+\gamma\), and the other becomes zero. With both moving it resets. At a rung the increase is at most \(\mathcal E+1\). Thus θ and all actual rung maxima are \(O(q^2)\). Each connector is split at its actual interface sites into \(O(q)\) legs in these pieces because the path is simple. The g-differences at interfaces are \(O(q^2)\) by the actual contact paths, so any lone remaining nonbare transit contributes \(O(q^2)\) as well. The other root-core cases have the direct arm bounds of Section 1. Consequently a polynomial bound suffices, also allowing the unit changes of the attachment normalization. This argument bounds the true prices even if partial lower-bound updates were used for rungs.

Thus at least two additional nonbare private pieces occur, each of surplus at least two. By (1), choosing the wire of the divergent stage with lower total weight now gives
\[
                \sum_i(q_i-1)\le q-1,\qquad
                \sum_i(q_i-2)\le q-2 .
\]
Apply (9), proving the observation.

Follow the descent, always taking this last option when \(e_X>Cq^p\). Once in this range, q can never increase, and the ratio strictly increases, keeping us in the range (take \(p\ge3\)). This is impossible by the fixed-charge upper bounds of Section 4 and integrality. Otherwise q must be unbounded for the same reason. Each increase is by at most two and comes only at n=1. At an n=1 step with \(q\ge5\) the ratio gains a factor at least \(6/5\). To reach arbitrarily high charges therefore requires ratios growing at least exponentially in those attained charges. This eventually forces \(e_X>Cq^p\), the same contradiction. This is a descent among families with subsequence choices, not a claim about an infinite path in any finite graph.

This concludes the proposed bounded-additive-slack exclusion, conditional on the transport inputs above. The implication for positive slopes also needs a separate argument in the absence of bounded slack, such as the scale selection argument.
