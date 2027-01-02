# Supplement to Passes 838–839: mixed-price transport obstruction

Independent review supplied the following simpler linear separation in the *near-half* regime. It does not use any finite-deficit theorem or power-specific ear prices. In the actual full-star receivers Mabel II's newer one-third grid bound is already stronger asymptotically, so this is an independent matching-level result, not a new frontier bound.

Let Q be a longest terminal path of P edges with top gap H=P-a, W=0. Assume 2H≤P≤3H and H≥20. Partition its positions into left L=floor(P/2)+1, right R=P+1−L≤L. Select m≥P/4 real private cross-rail ears, with distinct endpoints on each rail. Write their left and right coordinates i,j (the latter starting at the first right position), and let their positive prices p_i save at least H. Put ell=L−m, d=max(0,L−H−1). Then z=j−i≥H−L+p_i≥−d. Summing the occupied coordinates gives Σz≤ell(L−1) because the complete right-coordinate sum does not exceed the complete left-coordinate sum. Thus Σpositive z≤md+ell(L−1). Set
\[
 B=\lceil 2d+2\ell(L-1)/m\rceil+1\le2d+4\ell+2.
\]
At least m/2 selected records have |z|≤B.

If B≤H/8, split the left positions into windows of floor(H/4) consecutive positions, at most eight windows. Three good records within one window with successive source differences≥2B+1 strictly increase on both rails. Any two of these have an actual reversal saving
\[
 s_{uv}=i_v-i_u+j_v-j_u-p_u-p_v
\]
which is nonnegative by longestness and <H by the window width and the |z| bound (coordinate difference sum≤2 floor(H/4)+2B≤3H/4). At a top gap each such saving is zero. But \(s_{13}=s_{12}+s_{23}+2p_2>0\), impossible. Greedy spacing picks at most two good records per window, and every unpicked good record is within one of the next 2B positions after a picked record. Each window has at most 4B+2 good records. Therefore
\[
                           m\le64B+32 \quad(B\le H/8).
\]
When B>H/8 the defining inequality itself charges linearly many holes or slack relative to H. This is valid for mixed positive prices, even if they are not powers.

For the spanning cubic-path situation of Pass 838, set C=P−2H≥0. Dropping same-side chords yields total holes h≤2C+1, m≥H−C/2, d=floor(C/2). If H≥2048 and C≤H/2048 then m≥P/4 and B≤9C+6<H/8. The inequality implies m≤64B+32≤(576/2048)H+416<H−C/2≤m, a contradiction. Thus C>H/2048 in that special setting, independently of the stronger Mabel result with receiver hypotheses. No absolute gap, class-size or vertex-order ceiling is asserted.

The argument is a physical matching condition, not a statement that every receiver has near-complete private-ear coverage. Pass 839's mixed-power dense nested-strip theorem remains the more relevant next step far from the near-half regime.
