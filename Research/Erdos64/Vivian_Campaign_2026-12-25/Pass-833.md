# Pass 833 — Broken Chain: cubic terminal-cardinality theorem from pendant trees and median cuts

**Status: independent strengthening of Pass 832.** A fixed tree through the boundary contacts of one actual off-path component gives a linear contact count, rather than the previous cubic shortest-connector bound. A median induction on one real powered-ear/chord family gives a quadratic number of bodies. Together they yield an explicit cubic terminal cardinality bound without invoking the more extensive linear terminal-count proof or any disputed uniform graph-order estimate.

## 1. A linear contact bound in one actual component

Use [Pass 832](Pass-832.md) notation: G is an actual nonsingleton receiver in the true minimal one-defect H, Q its real longest terminal path of P edges, K the true attainable savings relative to P, including zero, and k=|K|-1. Every off-Q component has at least two contacts because its open vertices have no exterior incidence except through the two original G ports (these are endpoints of Q), and H is 2-connected.

For any one component Z of G-V(Q), choose a tree spanning its open connected interior, and append each actual Q contact by exactly one of its actual edges into Z, making the contacts pendant leaves. Every tree route between two contacts is a clean physical passage missing the other Q sites. Write the contacts in strict order \(u_1,\ldots,u_b\) along Q, and let D(i,j) be the length of their tree path. For i<j, the saving
\[
                            S(i,j)=u_j-u_i-D(i,j)
\]
belongs to K and is nonnegative by longestness. For i<j<r the middle leaf lies a positive integer distance t off the tree path joining the other two leaves, so
\[
 \begin{split}
 S(i,r)&=S(i,j)+S(j,r)+D(i,j)+D(j,r)-D(i,r)\\
       &=S(i,j)+S(j,r)+2t \ge S(i,j)+2.
 \end{split}
\]
Thus the b-1 values S(1,2),...,S(1,b) strictly increase, and all are in the actual menu K. This gives the simple **linear** bound
\[
                              \boxed{b\le k+2.}              \tag{1}
\]
It holds for the possible exceptional component as well and for arbitrary incidence multiplicities. It is not a claim that the tree routes can all be taken simultaneously; each separate replacement suffices.

## 2. One family containing the chosen powered ears and all chords

As in Pass 832 §3, every ordinary off-Q component (no original q) supplies a real clean passage whose price p is a power at least two, by folding its contacts to one center and using true vertex minimality (or taking a price-two passage when folding would introduce duplicates). Choose one per ordinary component. Add all real chords of Q to the same family, treating each as a price-one passage with empty open interior. These choices have disjoint private open interiors. Each has strictly positive ordinary saving d = span minus price: a chord spans at least two Q edges; equality for a powered ear would create a physical cycle of length 2p, forbidden.

For a fixed d the closed intervals of this family cannot contain one another, including equal endpoints. If an outer powered interval contained another with the same saving d, the inner replacement, followed by actual Q sections up to the outer endpoints, would give a clean outer return of price exactly the outer power p. The outer powered path and this real return have disjoint open interiors, and would form a dyadic 2p-cycle. If the outer interval is instead a chord, the common saving d gives its span d+1, whereas a nested powered ear would span at least d+2. Two nested chords with common saving have equal spans and hence identical endpoints, which would be the same chord, not distinct choices. Thus the nonnesting property holds for the **combined** family, not only within separate price or support categories.

The actual crossing-reversal computation is unchanged: if two equal-saving intervals strictly interleave as i<c<j<e, the path using the first return i-to-j, the reversed real Q section j-to-c, and the second return c-to-e (plus fixed prefix/suffix) produces ordinary saving
\[
                            2d-2(j-c).                       \tag{2}
\]

## 3. Median-cut count with actual subfamily savings

We prove that the number n of passages in the combined family obeys
\[
                           \boxed{n\le12k^2.}                \tag{3}
\]
For this use every subfamily of the chosen passages. Take the actual graph consisting of Q and the actual selected passages in that subfamily (not every path in their original bodies). Its attainable terminal savings set K_sub includes zero and its cardinality excess k_sub is at most k. The longest path Q is still longest there. The nonnesting and crossing facts from §2 apply literally: they use only the selected actual routes and Q. In the induction below use the subfamily's own k, not the initial ambient count.

At a cut between consecutive actual Q sites c,c+1, consider the closed intervals straddling the cut. Within one positive saving d they are pairwise strictly interleaving: none contains another and all overlap the same cut edge. Fix the earliest starting one. The later starts are distinct, and by (2) the crossings with that earliest interval produce distinct savings (the first one's end j is fixed and the later start c_i varies). Hence at most |K_sub|+1=k+2 intervals with this saving straddle the cut. Summed over the at most k positive savings, the total cut charge is at most k(k+2)≤3k^2. Also at any one starting coordinate there are at most k passages, since equal starts with the same saving would be nested.

Suppose some subfamily violates (3), and choose a violation with smallest number n of passages. Then k≥1 and n>12k^2. Choose the median starting coordinate c; the number of starts ≤c is at least n/2, and the number of starts >c is at least n/2-k (ties cost at most k). Every start >c is wholly right of the cut. Subtract the cut charge from starts ≤c to get the wholly left family. Both counts therefore strictly exceed n/4:
\[
                     n_L,n_R\ge n/2-3k^2>n/4.
\]
They are proper nonempty subfamilies with actual saving excesses k_L,k_R. Their own savings add in the original subfamily: the left graph has all its selected endpoints at or before c and the right graph all at or beyond c+1; their off-Q supports are private. The Q edge c-to-c+1 separates the two selected sides, so actual local choices from the two real sides can be concatenated simply. In particular
\[
              K_L+K_R\subseteq K_{\rm sub},\qquad k_L+k_R\le k
\]
by the elementary cardinality lower bound on a sum of finite nonempty integer sets. No assertion is made about independent choices from intervals that straddle the cut.

By minimality of violating n, \(n_L\le12k_L^2,\ n_R\le12k_R^2\). Since each n_i>n/4,
\[
                     k_L+k_R>\sqrt{n/12}>k,
\]
contradiction. This proves (3) for every subfamily, hence the original combined one. The constant is absolute; no dependent cutoff on order, degree or price spread has entered the induction.

## 4. Cubic terminal-menu cardinality theorem

Every full internal Q vertex requires either a chord or an incidence to an off-Q component. Charge the one possible exceptional component containing q separately, and at most one possible original bivalent Q vertex separately. By (1) each component meets at most k+2 Q sites, and a chord meets just two. The combined family has one selected powered passage per ordinary component and all chords. Thus using (3),

\[
 \begin{split}
 P-1&\le (12k^2+1)(k+2)+1,\\
 P&\le (12k^2+1)(k+2)+2.
 \end{split}
\]
For k≥1 this proves
\[
                             \boxed{P\le41k^3.}              \tag{4}
\]
For k=0 the preceding exact bound gives P≤4. This improves the sixth-power independent fallback of Pass 832 to a cubic bound. It involves only the true vertex minimality (to obtain the powered passage) and elementary physical tree, interval and path geometry. No separate linear terminal-count theorem, ordinary ratio, no_lines estimate or qualified Pass 804 numerical bound is required.

As a direct application, every nonconstant actual charged menu of width w has cardinality excess at least (w/41)^(1/3). For the actual maximal-class sumsets of Pass 822, put H_* for the maximum individual charged width, W for total width, E=B-2A, and L_* for the total cardinality excess. Then
\[
        L_*\ge41^{-1/3}\sum_i w_i^{1/3}
                 \ge W/(41^{1/3}H_*^{2/3}).
\]
Together with the **separately named finite** gcd, uneven-sumset interval, and additive margin dependencies in Pass 822, its exact inequality \(L_*<72H_*W/E\) and \(E\ge2m-3\) yield
\[
 \boxed{E<72\,41^{1/3}H_*^{5/3},\qquad
        m<\tfrac12(72\,41^{1/3}H_*^{5/3}+3).}                \tag{5}
\]
This improves the class-versus-width bound without relying on an asserted uniform linear terminal-count theorem. Equation (5) is still not an unrestricted class-size ceiling because the actual remaining receiver width can diverge. For bounded terminal cardinality of every physical piece, however, the class has a graph-independent absolute finite cap.

## Controls

[Deterministic checker](check_pass833.js) constructs actual pendant-contact trees, tests distinct increasing real savings, builds the combined powered-ear/chord families, checks cut charges and the literal independent side sums on recursively selected subfamilies. Synthetic non-dyadic-free containment cases are removed before using the median theorem. [Receipt](check_pass833.txt). These are geometry and arithmetic checks, not a dyadic-free census or a Lean proof of the whole conjecture.

The live objective remains the absolute series ceiling; no unrestricted proof, counterexample or radius-floor movement has been established.
