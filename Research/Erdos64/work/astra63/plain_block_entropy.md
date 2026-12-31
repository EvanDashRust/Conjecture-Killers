# Long parity blocks are necessary in the unresolved plain-chain alternative

31 December 2026 UTC. Written consequence of [the nearly full image argument](plain_parity_images.md#1-data-and-claims) and an entropy test using the independent corrections at the forced odd interruptions. This argument does **not** bound the true price by a constant times M.

## 1. Conclusion

Use a proposed residual plain sequence with n steps and \(o(n)\) total cost at the interruptions as in the cited result. Its coordinates \(x_i\) are increasing integers in \([0,2n+o(n)]\), using the larger of the two indicated advances at every forced odd interruption. Each block I has constant parity in these coordinates, with \(L_I\) its last minus first coordinate plus one. For each pair in different blocks we have the simultaneous reduction by two **at each forced odd interruption between the pair**. No other price or alternation is needed. The two cap prices and every allowed movement assignment in between avoid a dyadic sum on a genuine simple cycle.

For sufficiently small fixed \(\eta>0\), the number of positions in blocks with \(L_I\le n^\eta\) is at most
\[
                           O(2^{-c/\eta})n+o(n)                  \tag{1}
\]
with an absolute \(c>0\). In particular almost all positions can be restricted to blocks of length at least \(n^\eta\), with any desired fixed loss by decreasing \(\eta\). A conclusion for a **single** fixed \(\eta\) with vanishing exceptional fraction does not follow here.

Consequently in the [large-power conclusion](plain_parity_images.md#5-large-even-powers) one can insist also on \(P_i\gtrsim L_I\ge n^\eta\) for a positive fraction. In a family of physical order at most \(n^D\) for fixed D, those opposed caps have [linearly many runs of each fixed length in each parity](numerous_terminal_runs.md#5-stronger-conclusion-a-positive-fraction-for-each-parity) relative to their **own maxima**. Yet [the early odd-price restriction](plain_parity_images.md#3-all-small-odd-prices) still holds at every scale up to \(L_I/3\), apart from \(o(n)\) sites for any fixed density threshold. This distinguishes a sparse initial range from low density on the full cap.

## 2. Testing one population and scale

Omit the \(o(n)\) permitted exceptions in the image argument. At each remaining position in the small blocks take an odd cap price \(Q_i+1\le n^\eta+1\), possible by [the small odd power conclusion](plain_parity_images.md#2-nearly-full-images). Work with one parity of the coordinate. Put a unit of mass at each of its retained positions. Every block contributes at most \(n^\eta\) units.

Use an interval on the integer axis of dyadic width A, left-end included and right-end excluded, at a scale \(A\ge n^{5\eta}\). Put \(K=2^{\lceil3\eta\log_2 n\rceil}\) and \(s=A/K\). Split into K bins of width s, and use also the 16 equal larger bins. For fixed \(\eta\), s is an integer for sufficiently large n. Call the interval heavy if it contains at least \(A n^{-\eta/4}\) units of mass.

Suppose every one of the 16 larger bins contains at least \(A n^{-\eta/2}\) mass. In the first larger bin pair each small bin with the small bin at displacement \(A/4+2s\). If both members of one pair contained mass, choose x,y at those positions in increasing order. Their separation lies in \([A/4+s,A/4+3s]\). Between x and y lies at least one complete larger bin. It accounts for at least \(A n^{-3\eta/2}\) complete or partial parity blocks, hence at least \(A n^{-3\eta/2}-1\) independent reductions by two. The full price before reduction differs from the dyadic \(A/4\) by a positive **even** number of at most \(3s+2n^\eta+2\). Half of that is smaller than the available count. We can therefore realize the dyadic, impossible. Thus at least \(K/16\) of the small bins are empty.

## 3. Entropy accounting

In any heavy parent consider the distribution of a random mass unit across the K bins, uniform on the mass units of this parent. Its binary Shannon entropy is at most \(\log_2 K-c_0\) for an absolute \(c_0>0\). In the preceding empty-bin case this is immediate. If some larger bin has mass below \(A n^{-\eta/2}\), its probability is at most \(n^{-\eta/4}\le1/32\). The entropy on the 16 bins is then bounded away from 4, for instance by placing probability \(1/32\) in that bin and dividing the remainder uniformly among the other 15. Conditioning within those bins proves the stated bound.

Use a root interval of dyadic width \(N_0\in[4n,8n)\) starting at zero. Recursively refine by K at every level whose parent width is at least \(n^{5\eta}\). There are at least \(1/(6\eta)\) such levels for sufficiently small fixed \(\eta\) and large n. At each level the light parents contain in all at most \(N_0 n^{-\eta/4}\) mass. If total mass m has positive limiting density on a subsequence, the probability of a heavy parent at each tested level is \(1-o(1)\). The chain rule, bounding the last cell internally by the logarithm of its width, yields
\[
                        \log_2 m\le\log_2 N_0-
                                     \frac{c_0}{6\eta}(1-o(1)).
\]
This is (1) after combining the two coordinate parities. If the limsup density is zero the same conclusion is immediate. The entropy computation is on the distribution of *positions*, not the cardinality of arbitrary simultaneous cap choices.

[Finite controls](check_linear_power_spacing.py) and [receipt](check_linear_power_spacing.txt) include the endpoint arithmetic and the count of available independent corrections in dyadic sample windows. They do not verify the asymptotic image premises.
