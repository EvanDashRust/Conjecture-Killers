# Adjustable arms to sparse sites off the rim, at arbitrary logical lengths

30 December 2026 UTC. A written extension of [the short-arm estimate](sparse_label_arms.md). We use the [physical point argument](ui_scales.md), its per-scale sampling step, and [the three orders of a tripod](sparse_label_arms.md#1-a-tripod-cost-independent-of-all-label-counts). This version allows the price change on one route and the long option on another.

## 1. Setting

Use the qualified top opening G of [mixed-rim access](mixed_rim_access.md), \(A=V(C)\) the logical sites of the maximum mixed-score rim C. Its length m is comparable to M. Put \(T=\lceil M^{.95}\rceil\) and retain the same scores \(w_e=b+\min(p_e,T)\), where \(p_e\) is the true slot maximum.

Fix any set Y of logical vertices outside A. Take arms starting at distinct A sites and ending in Y, disjoint except possibly at their Y ends. Require paths to meet \(A\cup Y\) only at the stated terminals. Each arm offers **actual physical** prices
\[
                             p,\ p+d,\ u,\qquad d=1\text{ or }2.
\]
Allow \(u\ge H\), with no other restriction on the sizes. Different options of one arm need not be disjoint. Require the union of each arm's offered paths to be private in the stated sense. All paths use whole slots, but they need not use the same slots. Then for \(2\le H\le T\) the count is
\[
                 \boxed{\,2|Y|+O\left(M H^{-1/100}
                                          +(1+M/T)^3\right)\,}    \tag{1}
\]
as an upper bound. Constants depend only on the fixed qualifications. Consequently if \(H\to\infty\), all but \(o(M)\) arms can be charged at two per label, allowing larger H by truncating to T.

For an arm let its score be the greatest score of the logical paths underlying its options. A designated path realizes that score as a logical sum. All its vertices are actual vertices of the physical arm, so two such paths retain privacy off Y. The same holds for all options considered below. Conversely any two arms meeting at one label can be combined there, one choice from each. The resulting logical path is a proper C-ear, even when the two choices used to obtain a price change differ in their logical projection.

## 2. Ladder version for private changes

We use this variant of [mixed-score ladders](mixed_score_ladders.md). In a matching of designated C-ears, require a physical change of one or two at the same tips with both prices at most \(c_1\) times the designated score, for a fixed \(c_1\). The offered options may use other paths. Require the union of all paths in one record private from every other record, including tips. All paths meet C only at the two given logical tips and project to proper ears. Then at minimum designated score H we still have the \(O(M H^{-1/100})\) losses and number of disjoint ladders of that theorem.

Indeed the only physical price input to that proof is its single-scale light-pair projection. Use the stated change in this projection, with size parameter a sufficiently large multiple of D and the same bin splits at high rim prices. No cutoff on a slot of an ear is required here since the two price choices are supplied. They miss all realized bins internally by the logical contact rule and the privacy of whole slots. All order, hit and gap tests use only the designated paths, in score. In particular no two different options of the same record need be combined. This proves the variant even if a designated path is entirely bare.

Thus for disjoint tripods with these data on each of their three designated pair paths, with each pair having score at least H, the number is \(O(M H^{-1/100})\). Apply [the three-order argument](sparse_label_arms.md#1-a-tripod-cost-independent-of-all-label-counts) verbatim. The reversal of orders on one ladder uses just two designated paths on a single circuit.

## 3. Preparations and bounded multiplicities

First discard labels with fewer than three arms, charging those arms to \(2|Y|\). Call an arm exceptional if **any** of its offered paths uses a slot of true maximum above T. At each remaining label with such an arm take one corresponding path and a path from one other arm. This gives a matching of ears using expensive slots, so [the return-core cut](clipped_routes.md#4-global-physical-consequences) gives \(O((1+M/T)^2)\) such labels. Indeed an intact ear between surviving starts would be in that core. Any two exceptional arms at the same label have starts separated by at least T in cyclic score distance on C, by maximizing score. Hence at most \(O((1+M/T)^3)\) arms are exceptional. Set those arms aside.

All remaining scores dominate all the stated prices of their arm. At each label now discard its two highest scores, or all if fewer. This and the first discard together cost at most \(2|Y|\), as labels were disjoint between the two charges. Every surviving arm has score between H and \(O(M)\). For every dyadic D, the number of labels with a survivor of score at least D is
\[
                            O(M D^{-1/100}).                    \tag{2}
\]
Indeed use three arms originally tending to that label, all nonexceptional and of score at least D. They give the tripod of §2. At each pair the sum of the two designated scores is available as a logical path. One arm's physical change and any choice on the other give the required price change within that sum. Across different labels these entire supports are disjoint.

For a class \(D\le w<2D\) of surviving arms write \(t_y\) for the number going to label y. By (2) labels with \(t_y<16\) contribute \(O(M D^{-1/100})\) arms altogether. This replaces the multi-scale interval overlay in [the older argument](ui_scales.md#points-with-few-arms-in-each-scale). There is still no summation of the two-per-label exception over dyadic classes.

## 4. The many-arm class

Partition C into consecutive disjoint bins of score diameter at most \(D/128\) and true maximum internal cost at most D. There are \(N'=O(M/D)\) such bins, **even for \(D>T\)**. Use [clipping](clipped_routes.md) on C, cutting at its J exceptional steps. Subdivide greedily at the joint bill \(w_e+p_e\), skipping an edge when it would overflow the bound \(D/128\). This joint bill totals \(O(M)\) off the exceptional cuts, and \(D=O(M)\).

Now use [the single-scale point calculation](ui_scales.md#many-arms-at-one-scale). The needed order facts hold on this C. Two arms at the same label use distinct bins by score. Two labels cannot share three bins, since the two corresponding paired returns at each two shared bins have to reverse the orders, by maximality of C. For a heavy pair of bins, meaning four or more labels that each have an arm in both bins, two interlacing heavy pairs would afford four distinct labels giving the \(16,25,38,47\) comparison, again impossible in score. Thus the heavy graph is noncrossing.

For \(16\le t\le t_y<2t,\ t<D^8\), choose bins independently with probability \(1/(2t)\). Each such label has probability bounded below of having exactly two chosen bins with their pair light. There are at most \(2t_y\) heavy pairs within its list, and the remaining pairs each cost just \((2t)^{-2}(1-1/(2t))^{t_y-2}\) in probability. One surviving label per light pair, losing at most a factor three, now supplies a private adjustable passage of both prices at most \(4D\), internally missing the bins. By [adjustable projection](adjustable_projection.md) and taking expectations the class has \(O((N'/t) D^{7/9}\log^{14/3}(2D))\) labels. This counts arms at \(O(M D^{-2/9}\log^{17/3}(2D))\) over the dyadic t classes.

The labels with \(t_y\ge D^8\) number at most \(M/D^8\). In every bin touching at least two such labels take one pair and connect them by their corresponding arms and the bin turn at any fixed true choice. These give paths private except at the labels, with two prices at distance one or two, both at most \(5D\). A label pair occurs in at most two bins by the order fact above. Retain one per pair and, if needed, a majority with one common difference. The [physical point estimate](ui_scales.md#point-projection) bounds the number of these bins by \(O(MD^{-4})\). Each contains at most \(D+1\) tips. All other bins supply at most one such high-multiplicity arm each. This part costs \(O(M/D)\).

Adding the errors over the dyadic D gives (1), using trivial counting for bounded H. All auxiliary projections use one real simple circuit at a time, with no need to compare the price of a switch to that of a different prescribed logical path as if those choices occurred together.

## 5. Consequence for ordinary arms

For **any** matching off Y with each arm a fixed logical path containing a nonbare slot, use the entire independent slot support to supply a unit change and the true maximum. Thus only \(o(M)\) of these arms to \(o(M)\) labels can have true maxima above any uniformly diverging threshold. This includes logically long arms with just one small nonbare step. The result does not apply to unadjustable bare arms by themselves or to a label on C.

The route version of §2 is used again in [the long-access reduction](occupied_logical_access.md). See the [finite checks](check_occupied_logical_access.py) and [receipt](check_occupied_logical_access.txt) for selected geometric and counting steps only.
