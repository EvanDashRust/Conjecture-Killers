# A prescribed level in a tree of parallel choices

2 January 2027 UTC. The proof uses only the forbidden distances and elementary conditional probabilities. The two sides of a choice can have different lengths and their random walks can be fully correlated.

## 1. Marks at a prescribed depth

Start with a finite rooted binary tree in which every nonleaf has two children. Subdivide every edge into one or more edges. Mark exactly the subdivision sites. Assume that no two different marks have tree distance \(2^i-2\) for any integer \(i\ge2\). Start at the root, taking a uniformly chosen child at each fork and following a subdivided edge to its end. Stop at a leaf. Then at each depth d
\[
             \Pr(\text{visit a marked site at depth }d)
                        \le \frac{256}{d+2}.                      \tag{1}
\]
Depth counts actual tree edges. Early termination contributes zero at later depths.

Put \(r_i=2^{i-1}-1\) and use every \(2\le i\le j=\lfloor\log_2(d+2)\rfloor\). On a successful walk consider the sites at depths
\[
                             d-2r_i,\qquad d-r_i
\]
called u and w for this i. The following are necessary tests decidable by the time the walk steps out of w.

* The walk reaches both sites, u is a fork and w is not a leaf. Indeed a marked u would be at distance \(2r_i\) from the target mark.
* If w is not marked, take a child of w having a marked descendant at depth d, counting the child itself as a descendant. There is at most one possible child, since marks at distance \(r_i\) below w in different directions would be at forbidden distance \(2r_i\).

Conditional on reaching u with any fixed past, the chance of a mark at w is at most \(1/2\) when u is a fork, by that same argument applied at u to the level of w. Thus the test probability is at most \(3/4\). The tested portions are successive without any overlap of the random decisions: \(r_{i+1}=2r_i+1\), so the step out of the w for \(i+1\) stops exactly at the depth of the u for i. Multiplying the conditional bounds gives the preliminary estimate \((3/4)^{j-1}\), with the trivial bound at d zero.

Now apply that preliminary estimate in the rooted subtree at u. For depth \(r_i\) it gives probability at most \((3/4)^{i-2}\) of w being marked, uniformly in the past up to u. The test probability is therefore at most
\[
                       \tfrac12(1+(3/4)^{i-2}).
\]
Multiplication gives at most \(2^{1-j}\exp(4)\), which is bounded by (1). In particular the expected number of marked positions through depth m is at most \(256\ln(m+2)\).

## 2. Two-sided movements through a price palette

Use a full binary tree with positive integer maxima \(m_v\) at its nodes. At each edge let \(\ell,r\in\{1,2,3\}\) be two charges. A child has maximum \(m_v-\ell-r\). On each side separately realize the tree of §1, subdividing each edge to the corresponding length. Both marked trees obey its distance exclusion. The two charges need not be independent and the two trees use the same sequence of branch choices.

Suppose a fixed integer A bounds the width of a common set of decrements \(\mathcal D\subseteq[0,A]\) containing 0, with some member not divisible by four. At a node v the two alternatives each realize all prices \(m_v-\mathcal D\). Two such prices in **different** alternatives always sum to a permitted length, so assume their sum cannot be a power of two at least four. Assume this applies at every node with \(m_v> A\), and each such node splits.

**Lemma.** The root maximum m is below \(10^{18}(A+1)\).

Otherwise choose a power D with \(m/4\le D\le m/2\), and put \(t=m-D\). There exists an odd integer \(b\in[1,A]\) such that **neither** D nor \(D+b\) is allowed as a node maximum above A. At D use both undecreased prices. If \(\mathcal D\) contains an odd b, use it on both alternatives at \(D+b\). Otherwise some \(2b\in\mathcal D\) has b odd, and at \(D+b\) use 0 and \(2b\). Each case gives \(2D\). In the applications D is much larger than A.

Follow the random choices of §1 until the first node with maximum at most \(D-6\), pruning the tree there. Both sides now have depth at most m. The sum of the two depths is the cumulative decrement in maxima. It passes t and \(t-b\) without hitting either. Thus on every ray some step **starting at a total depth in \([t-b-6,t]\)** has one of its two side lengths above one. Indeed steps cost from two to six, and if all the indicated steps cost two they would hit at least one of the two targets of opposite parity. This argument includes the step crossing the first target.

Let \(H_0=\lceil 1024\ln(m+2)\rceil\). By (1) and Markov's inequality the combined number of marks on both walked sides is at most \(H_0\) with probability at least \(1/2\). On this event the two depths at every reached node differ by at most \(H_0\), since their common unsubdivided depth cancels. The long step just found produces a mark on at least one side at a physical depth within
\[
                          L=A+H_0+10
\]
of \(t/2\). By (1) the probability of any such mark is at most
\[
                         \frac{512(2L+2)}{m/4-L}.
\]
This is below \(1/2\). For instance \(L<m/10^5\) follows from the assumed lower bound on m and \(\ln(m+2)\le 2\sqrt m\). This is the contradiction.

The argument needs both sides to have **positive** movements. A common pole retained by a branch could give zero on one side. In [CleanPrices](CleanPrices.md) positivity is proved by the original numerical one-defect comparison, not by orienting the tree to preference.
