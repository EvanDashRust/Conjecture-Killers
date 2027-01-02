# Pass 838 — Broken Chain: dense two-rail powered matchings cannot sustain a near-maximal top gap

**Status: a quantitative additional obstruction in the actual nested-ear frontier of Pass 837.** It rules out dense, equal-powered two-rail matchings with a top gap approaching its maximum too closely. In particular, a cubic spanning-path receiver cannot keep its top gap within a constant of half its maximum terminal price as its order grows. This is not a universal ceiling on the gap, class length or vertex order.

## 1. Physical geometry for an equal-price matching

Let Q be a longest actual terminal path of P edges in a dyadic-free receiver, with adjacent prices a<P, and put H=P-a (so W=0). Choose two disjoint path intervals, left before right, containing L and R consecutive Q positions respectively. Select m actual Q-ears, all of the same price p which is a power of two (allow p=1 for a chord). Require all left endpoints different, all right endpoints different, with each ear joining the two intervals, all ears private in their open vertices. These conditions are additional: the collection of all powered ears supplied by Pass 837 need not itself be such a matching.

Write ell=L-m and r=R-m for the numbers of unmatched positions on the two intervals. Order the selected records by increasing left endpoint i. For a pair of records with left coordinates i<i' and right coordinates j<j', the actual terminal reversal path has saving
\[
             s=(i'-i)+(j'-j)-2p.
\]
It is nonnegative by longestness, and it is either zero or at least H. The two ears plus the two rail segments between their endpoints also form one simple physical cycle, of length \(2p+(i'-i)+(j'-j)=4p+s\). Since 4p is dyadic, s cannot vanish. Thus every strictly increasing pair satisfies
\[
                 (i'-i)+(j'-j)\ge H+2p.                 \tag{1}
\]
For a decreasing pair j>j', the two actual ears and the two end segments likewise form a physical cycle, of length \(2p+(i'-i)+(j-j')\). Therefore a decreasing pair cannot have both coordinate differences equal to p. This uses genuine private ears, not two independent unrestricted choices in one component.

## 2. A run bound that counts holes in both rails

Define
\[
               K=\max(1,m+\ell+r-H-2p+2).
\]
For successive matched left positions, their coordinate difference is at most ell+1. If the right position increases, (1) makes its increase at least H+2p-ell-1. Its lower right endpoint therefore lies in the first
\(\max(0,R-H-2p+\ell+1)\) positions of the right rail. These endpoints are distinct. Hence there are at most K-1 ascents in the entire left-to-right matching order. The identical argument in the inverse matching gives at most K-1 ascents there, too.

Divide the left-ordered records into their maximal decreasing runs, and label them consecutively 1,...,k, where k≤K. Read these labels instead by increasing right coordinate. An increase in the labels implies an increase of left coordinates, so there are at most K-1 upward label changes. Each upward change raises the label by at most K-1; including the initial-to-final difference, the number of downward changes is at most K(K-1). Their total together is at most K²-1.

Call a consecutive pair in right-coordinate order good when it has the same run label, its right coordinate rises by one, and its left coordinate decreases by one. All other consecutive pairs cost either a label change, a missing position in the right rail, or a missing position in the left rail. These charges can be made injectively within each rail. Indeed two successive right-ordered records of the same label are consecutive in their decreasing run on the left; no matched record sits in the open left interval between them. Distinct such intervals have disjoint interiors, even across runs. The same is immediate on the right.

There are thus at most \(K^2-1+\ell+r\) bad transitions. There cannot be p consecutive good transitions: the first and last of those p+1 records have both coordinate differences exactly p in decreasing order, yielding the actual dyadic cycle of length 4p. Partition the m-1 transitions into disjoint groups of p. Each complete group contains a bad transition. Consequently
\[
 \boxed{\displaystyle m\le p\big(K^2+\ell+r\big).}             \tag{2}
\]
All coefficients are explicit. This is qualitative new pressure beyond the same-price forbidden span differences of Pass 837: the matching's missing endpoints now also have an exact bill.

For example, for fixed p, if L and R are both H+O(1) and only O(1) endpoints are missing, K is bounded and so m is bounded. Without the near-complete matching, or when the power colors are mixed, (2) does not assert a ceiling.

## 3. A near-maximal top-gap exclusion in a chord-spanning cubic receiver

Specialize to a receiver R whose longest terminal path Q contains every vertex. Suppose the ordinary vertices have degree exactly three except its two distinct terminals, which have degree exactly two, and at most one other vertex of degree two. Denote the number of extra defects by e≤1. Every vertex of Q except that extra defect has precisely one chord. Hence the physical chords are a matching covering P+1-e positions. There is no assumed extra incidence or virtual edge.

Every chord saves at least H, so has span at least H+1. Put C=P-2H and split Q at its midpoint into consecutive left and right rails of lengths L=floor(P/2)+1 and R=P+1-L. If P≤2H-1 there are at least two middle positions from which no chord of span H+1 can leave, impossible. Thus C≥0. If C=0, all chords cross the midpoint; the only possible omitted position is the extra defect. Equation (2) with p=1 gives H≤2 in this case (not a claim of a realizable graph).

For C≥1, both rail lengths are at least H+1. Within a rail of length L, a chord entirely in that rail must start among its first \(L-H-1\) vertices by the span requirement. These starts are distinct. Similarly on the right. Remove all same-side chords and keep the actual cross-rail matching. Its total number of unmatched positions is therefore bounded by
\[
               h=\ell+r\le 2(C-1)+e.
\]
Also \(m=(P+1-h)/2\), and for p=1 the K of (2) equals \(\max(1,(C+1+h)/2)\). Substitution gives
\[
 H\le\max(1,(C+1+h)/2)^2+(3h-C-1)/2.
\]
Using e≤1 and the bound on h yields the explicit universal restriction in this specialization:
\[
                 \boxed{\quad 4H\le9C^2+10C-8,\qquad C=P-2H\ge1.\quad}       \tag{3}
\]
Thus the cubic chord-only carrier cannot have bounded P-2H as H→∞. There must be at least a square-root-size separation from the near-equality case of the top-gap bound, or an actual departure from the spanning cubic-path hypotheses. The proof uses only actual 4-power cycles, the top gap, and the matching structure; it does not require maximum-degree restrictions elsewhere in the campaign.

The same hole bill (2) applies to any explicitly selected private equal-power matching, without cubic hypotheses. A dominant receiver with a comparable top gap that could previously hide entirely in near-complete nested powered matchings now has to pay for missing endpoints, different power colors, substantial slack from half the maximum price, or high-degree/multi-contact structure. The next target is to prove that full stars and Pass 837's closed-interval descent supply precisely the coverage absent from the arbitrary matching, or else force a cheaper full-star descendant. No claim is made that all-windows-top scalar models (whose gap can be tiny compared to P) are eliminated by (3).

## 4. An extra exact constraint on mixed powers

For any two actual crossing records of prices p and q (not necessarily equal) with strict interleaving, their reversal saving is \(s=\Delta i+\Delta j-p-q\), and their two-ear cycle has length \(2(p+q)+s\). Thus if their total price p+q is itself dyadic, the zero-saving alternative is impossible, even for different actual ear constructions. This explains exactly why an equal-power matching cannot reset its decreasing runs inside a small endpoint box at W=0. It does **not** justify treating arbitrary unequal power colors as one equal-color matching. Additional color constraints must be proved.

## 5. Verification

[Exact controls](check_pass838.js), [receipt](check_pass838.txt). All partial matchings up to five ears on rails up to seven sites, with powered prices 1,2,4, check actual pair-cycle arithmetic and the run/hole counting inequalities at admissible top-gap thresholds. 69,991 matching instances, 144,823 threshold tests, 42,634 good transitions, and 19,316,130 larger integer bookkeeping tests exercise the chord-only corollary. These are deterministic arithmetic geometry controls, not a graph census or an end-to-end Lean verification. No unrestricted result is claimed.
