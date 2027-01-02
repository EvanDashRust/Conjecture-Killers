# Pass 845 — one global matching, many rails: physical ownership sorting

**Status: rigorous new reduction from a distributed nearly saturated physical matching to Mabel's two-rail theorem.** Mabel's new four-ear result, finite flux proof and robust hole/headroom theorem remove our Pass 841 completeness assumption and establish effective divergent (logarithmic) truncated prices. We independently check the new physical scope and give a complementary extraction: no preselected pair of dense rails is needed. The arms may be distributed among many separated intervals of one actual longest route. The missing step remains obtaining a near-saturated private matching, rather than merely a positive fraction of spokes or repeated hub endpoints. No absolute series-class or vertex ceiling is claimed.

Mabel II reference: [inversion_four](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e27b389490b703700a482e9585c55f6b08379ea/Research/Erdos64/work/mabel_ii/expansion/inversion_four.md), [inversion_flux](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e27b389490b703700a482e9585c55f6b08379ea/Research/Erdos64/work/mabel_ii/expansion/inversion_flux.md), [inversion_holes](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e27b389490b703700a482e9585c55f6b08379ea/Research/Erdos64/work/mabel_ii/expansion/inversion_holes.md) and [inversion_log](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e27b389490b703700a482e9585c55f6b08379ea/Research/Erdos64/work/mabel_ii/expansion/inversion_log.md).

## 1. The new all-bin theorem

Let Q be a true longest simple path between prescribed terminals, of price P, in a finite simple dyadic-free physical graph. No simple terminal path has saving in (W,H) from P, for integers W≥0, H>2W, H≥10. Take a finite list of pairwise disjoint closed intervals ("bins") of actual sites along Q, each of at most floor(H/5) sites. The bins need not cover Q or be consecutive. In these bins take a matching of m actual ears of powered prices p_i including 1 and 2: all 2m tips are distinct, the open interiors are disjoint and avoid Q, and no ear is an edge of Q.

Let h be the total number of bin sites minus 2m. Let J be the number of unordered pairs of *different* bins joined by at least one of the ears. Set
$$
\Lambda=1+h+(J+1)(1+W).
$$
For A≥1 fix C=C_(2A) and S0 from Mabel's [robust two-rail theorem (1)](https://github.com/EvanDashRust/Conjecture-Killers/blob/5e27b389490b703700a482e9585c55f6b08379ea/Research/Erdos64/work/mabel_ii/expansion/inversion_holes.md#1-result) at target mean 2A, taking S0 sufficiently large for both of its required cutoff thresholds. Put
$$
 M=\lceil 1000A(C+1)\rceil,\quad
 C'_A=1000(C+1)(M+1).
$$
Then
$$
 \boxed{m\ge C'_A\Lambda,\quad S\ge\max(M,S_0)
 \quad\Longrightarrow\quad \sum_{i=1}^m\min(p_i,S)>Am.}
$$
In particular, by Mabel's logarithmic refinement all these thresholds are at most exponential in A with absolute constants, so there is an absolute c>0 such that, for m≥1 and S≥1,
$$
 {1\over m}\sum_i\min(p_i,S)\ \ge\
 c\log\!\left(2+\min\!\left(S,{m\over1+h+(J+1)(1+W)}\right)\right).
$$
Use the trivial unit lower bound at bounded minimum in the logarithm. This includes an arbitrarily placed set of a bounded number of bins when h+W=o(m), or even an unbounded number provided the displayed interaction cost is sublinear. The number of *occupied pairs*, not all possible bin pairs, is charged.

Here is the proof. The ownership sorting in §3 below is new. We use Mabel's two-rail finite flux theorem only after making bona fide, unmodified physical rail intervals, without introducing any edge or removing any distance.

## 2. Same-bin ears and cost truncation

Suppose the sum is at most Am. Remove ears with p_i>M at cost at most Am/M records, since S≥M. For every remaining ear whose tips lie in one bin, let its original Q interval have span l and saving s=l-p_i. Longestness gives s≥0. Equality cannot hold: if p_i≥2 it gives a real cycle of power length 2p_i; if p_i=1, equality would be an edge of Q, forbidden by the definition of the records. Hence 1≤s≤W, because the span is smaller than H.

Select disjoint closed same-bin intervals greedily, at each step picking one of maximum span and discarding all intervals that meet it. Every sublist of selected intervals can act simultaneously by simple ear substitution in Q. The total saving of the selected list is at most W: a first partial sum exceeding W would be ≤2W<H. Consequently its summed span is at most (M+1)W, since there are at most W selected intervals.

Every discarded interval lies in the selected interval expanded by its selected span on both sides. That region has at most 3l+1≤4l sites. The matching has distinct tips, so all same-bin records can be deleted at a cost of at most 4(M+1)W records. This is an aggregate payment, not a separate W allowance for each bin. When W=0 no such record exists.

## 3. Ownership sorting via a three-bin four-ear move

For this lemma the prices need only be positive and at most M; the two-rail flux application subsequently uses powers. Consider only records between different bins after §2, and distinguish their unordered bin pairs. Define T=W+4M+2. In every occupied bin pair, trim its first and last T records in **each** of the two endpoint orders, at cost at most 4TJ records total. Use the list **before** this trimming for comparison witnesses. Each surviving record has, in either of its own bin orders, a record of the same bin pair at coordinate separation at least T on each side. This follows from the distinct integer tips and the T removed ranks.

For two chosen records of the same bin pair, if the original Q order of their tips in the two bins agrees, their intervals alternate. The standard two-ear substitution reverses the intervening rail and has saving equal to the sum of the two within-bin tip separations minus the sum of their prices. If one separation is at least T, this saving is >W (even T−2M>W) and <H, since both within-bin spans are below H/5. This is impossible. Thus the comparison record chosen at such separation has reversed order in the other bin.

Fix one bin I, and call the bin containing the opposite tip of a surviving record its ownership label. We claim these labels in I must occur in the following order:
* labels of bins **before I**, in decreasing original Q order;
* then labels of bins **after I**, also in decreasing original Q order.

Ties may occur and no assertion about ordering inside one label group is made. To prove this, let J<K be two different labels in original Q order. When J,K lie on the same side of I, the proscribed order is a J-record before a K-record in I. Select those two surviving records and also a J-record at least T earlier than the first and a K-record at least T later than the second, from the pretrimmed list. The label word in I is now JJKK. The two ears to each other bin have reversed original Q order, by the previous paragraph. If J<I<K, the proscribed order instead is a K-record before a J-record. Select the earlier K and later J comparison as above, yielding KKJJ, again with reversed within-pair orders.

In all three positional cases (I<J<K, J<K<I, J<I<K) name the eight actual physical tips in their original order along Q by v1,...,v8. Their four ears have pairs
$$
 \{v_1,v_6\},\ \{v_2,v_5\},\ \{v_3,v_8\},\ \{v_4,v_7\}.
$$
This follows by writing the label word in the middle or outside source bin and reversing the two target orders, as specified above. Keep the outer flanks of Q from the original terminals to v1 and from v8, and use the following single simple route:
$$
 v_1\;\stackrel{\rm ear}{\longrightarrow}v_6
 \;\stackrel{Q}{\longrightarrow}v_7
 \;\stackrel{\rm ear}{\longrightarrow}v_4
 \;\stackrel{Q}{\longrightarrow}v_5
 \;\stackrel{\rm ear}{\longrightarrow}v_2
 \;\stackrel{Q}{\longrightarrow}v_3
 \;\stackrel{\rm ear}{\longrightarrow}v_8 .
$$
Every selected tip occurs once; the three kept Q intervals are disjoint, the flanks are disjoint from them, and the four open ear interiors are private and off Q. The deleted intervals are precisely the four consecutive pairs (v1,v2),(v3,v4),(v5,v6),(v7,v8). In each bin their total span is at most the bin span, and they are all within bins (each of the three bins contains an even number of selected tips). The combined deleted span is <3H/5<H. In I alone the two separated comparison pairs contribute at least 2T. Thus the saving is at least 2T−4M>W and less than H. This contradicts the gap. Every proscribed ordering is impossible, proving the claim.

This is a physical four-ear argument across **three** potentially very distant bins. In particular it is not valid to infer the ordering just from pairwise cycle avoidance or from a numerical permutation without actual longestness. It removes the need to find one bin pair already dense on its two whole bins. Every surviving label forms one contiguous group in the ordered list of surviving tips in that bin.

## 4. Disjoint rail recovery, exact constants

For each nonempty surviving ordered ownership group in a bin, take the closed interval from its first to last actual tip. Different groups in the same bin yield disjoint physical intervals, by the proved ordering. Every pair of bins that retains records now supplies exactly two such intervals, one per bin, with a genuine matching between them. No intervalling creates a fake edge or compresses a missing tip. Let m_j be its record count and h_j its total holes on the two resulting intervals. If e is the total records discarded in §§2–3, then
$$
 \sum_j m_j=m-e,\qquad \sum_j h_j\le h+2e.
$$
The latter holds because any site in the new disjoint intervals that is not a surviving tip was either originally unmatched or was an actual tip of a deleted record. This is why global matching (not merely distinct starts) was required.

Each pair also satisfies the inversion condition of Mabel's robust theorem: orient the two actual intervals toward the intervening middle of Q. Any inversion corresponds to alternating ears in original Q order. Its nonnegative saving, by longestness, is bounded above by the sum of the two bin spans, less than H; therefore it is at most W. Both interval interiors and every ear support remain actual.

The deletion count satisfies
$$
 e\le Am/M+4(M+1)W+4TJ
   \le Am/M+32(M+1)\Lambda.
$$
Discard all residual pairs for which m_j<C(1+h_j+W). Their combined record count is less than C(\Lambda+2e). Hence the total mass lost, including e, is at most
$$
 (1+2C)Am/M+\big(32(1+2C)(M+1)+C\big)\Lambda<m/2
$$
under m≥C'_A\Lambda, by the displayed choices of M,C'_A. Every remaining pair satisfies the hypotheses of the cited actual two-rail theorem at 2A, so its truncated sum is >2Am_j. The remaining pairs contain more than m/2 records, contradicting the assumed total ≤Am. This proves §1.

## 5. Consequences, and what is still missing

For a completed thin ball B_R(v) of volume at most A0(R+1), suppose one of the above actual longest routes supplies these disjoint private ears, each with at least one tip at depth ≤R−S. Their initial min(p_i,S)−1 open sites from that tip all lie in the ball and are disjoint. Therefore
$$
 \sum_i\min(p_i,S)\le |B_R(v)|+m.
$$
If m≥ξR for a fixed ξ>0, h=o(m), and (J+1)(1+W)=o(m), then the theorem contradicts this volume bound for a sufficiently large fixed S at sufficiently large R. If the gap is relative to the tested rail length H≥ε|Q|, partitioning Q into O_ε(1) bins gives bounded J; the assumption on J then costs only W=o(m). Thus the earlier requirement of a preselected pair of rails covered almost perfectly is removed. One global almost-saturated matching distributed among the bins suffices. Also for a bounded-price private matching, the inequality yields a lower bound on holes in *any* union of selected bins closed under the ears, when the interaction count is small. This is an interval localization restriction, not a bound on the physical vertex separator of an arbitrary graph.

The test still does not turn linearly many spokes into a near-full matching. Repeated real hubs, other sparse unmatched families, and extraction in the true dominant receiver are the key remaining tasks. No arm supports may be counted multiple times as private. The absolute series-class ceiling, all-root superlinear radius law, and Erdős #64 itself remain open. None of this pass introduces an N-dependent constant or a uniform power estimate requiring the Pass 804 qualification; the finite flux theorem supplies the needed uniform finite thresholds.

[Deterministic controls](check_pass845.js) and [receipt](check_pass845.txt) replay all three source-bin order cases with expanded actual four-ear paths, the spacing guard, the aggregate local deletion bill and final constants. These controls verify geometry and arithmetic, not a census of dyadic-free graphs.
