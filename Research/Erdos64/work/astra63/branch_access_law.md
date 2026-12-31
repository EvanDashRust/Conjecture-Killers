# Periods seen from a marked strand in a locally treelike kernel

31 December 2026 UTC. A finite-walk compactness argument for the [marked density reduction](marked_girth_density.md). This permits every fixed power length, on a diagonal sequence. No expansion rate for the kernel or mixing-time input is needed.

## 1. The assertion

Take a sequence of finite simple graphs K with all degrees at least three, with no upper degree restriction. Subdivide their edges into strands, each of length between one and a fixed B. On every internal site of each strand allow trees attached by just that site, with marks on the site itself or in the trees. Assume these are actual trees with private vertices, attached to just that one strand and otherwise disjoint. Suppose no two different marks are joined by a simple path of length \(2^j-2\), for **every fixed** integer \(j\ge2\) once the sequence is sufficiently advanced for j. Require that for each fixed radius the proportion of **directed edges** in the kernel having a cycle in that radius at the arrival vertex tends to zero. Girth tending to infinity suffices.

Orient a strand of length d arbitrarily. A mark at the site of coordinate i, or in a tree at distance a from that site, contributes
\[
                            \pm i+a+1 \pmod{2d}
\]
to a set S for this strand. Use just marks at bounded distance from their site. Then on all but \(o(|E(K)|)\) strands,
\[
               (S+S)\ \cap\ \{2^j\bmod 2d:\ j
                          \text{ arbitrarily large}\}=\varnothing.        \tag{1}
\]
Repetitions in the sum are allowed. The choices of signs at the two occurrences can differ. The forbidden mark path in the proof takes place between **two different occurrences**.

A version sufficient for applications allows exceptional kernel sites. Require that for each fixed radius the proportion of directed kernel edges arriving within that distance of any exceptional site tends to zero. The prohibition on mark paths and the treelike-neighborhood hypotheses are needed only in the remaining neighborhoods for that fixed radius. In the proof omit the affected starts at the radius required, at negligible loss. One may assign exceptional strands arbitrary lengths from one to B for the walk, retaining all original kernel endpoints. The minimum degree assumption on K is unchanged.

## 2. The local period of a nonbacktracking walk

Suppose a positive fraction of the strands violate (1). Fix d and two offending marked positions with their distances and signs by passing to a subsequence. This gives \(\Omega(|E(K)|)\) designated oriented strands e from \(v_e\) to \(w_e\), possibly sharing endpoints. The walk uses only the subdivided kernel, ignoring the trees. Its states are directed edges, recording the last step arriving at a site. From there take a uniformly chosen next edge other than the reversal of that step. Write P for its transition operator on functions of states with the uniform probability measure \(\pi\), which is stationary by summing the incoming weights.

Define g to be the indicator of arriving at a kernel site \(v_e\) on its designated e. At an incoming state at a kernel site v of degree r let f be the number of designated strands starting at v **other than** the incoming one, divided by \(r-1\). At nonkernel sites take both functions to be zero. Thus \(0\le f,g\le1\), their averages on incoming states at each vertex agree, and their common mean under \(\pi\) is bounded below by a fixed positive constant.

For \(h\ge0\) put \(g_h=P^h f\). Pass to a subsequence on which \(\pi(f),\ \|g_h\|_2^2,\ \langle f,g_h\rangle\) converge for each fixed h. All subsequent assertions of vanishing error in h mean first taking an upper limit on that fixed subsequence for each h and then letting h grow. In particular
\[
               \|g_{h-1}\|_2^2-\|g_h\|_2^2\longrightarrow0
\]
since the limits of the squared norms are nonincreasing in \([0,1]\).

This difference is the expected conditional variance at the next step. Here is the uniform degree check. At a kernel vertex u of degree r let A be the mean of the r outgoing values of \(g_{h-1}\), and let V be their variance. At the arrival from neighbor i, \(g_h\) equals \(A+(A-a_i)/(r-1)\), where \(a_i\) is the outgoing value toward i. Thus the mean conditional variance over arrivals equals
\[
                          (1-(r-1)^{-2})V\ge 3V/4 .
\]
It follows by Cauchy–Schwarz that the outgoing values of \(g_{h-1}\) and the incoming values of \(g_h\) have mean absolute difference \(o(1)\) from A, averaged with kernel vertex weights proportional to r and using uniform incident edges. The normalization by subdivided rather than kernel edges costs only a bounded factor. The same mean-error assertion therefore holds on the designated incidences, each used at most once in each role. This does not require every pair of incident edges at a high vertex to have comparable values.

Use \(G_h(u)\) for the mean of \(g_h\) over edges arriving at u. Following the specified strand from one endpoint to the other, all transitions at its internal sites are deterministic. Thus
\[
 G_h(v_e)=G_{h-d}(w_e)+o(1),\qquad
 G_h(w_e)=G_{h-d}(v_e)+o(1)
\]
in mean absolute error over e. These are comparisons of conditional expectations, **not** a walk reversing over a strand. In particular \(G_{h+2d}(v_e)=G_h(v_e)+o(1)\).

## 3. Recurrent lengths and a real path

Write \(\alpha=\lim\pi(f)>0\), \(c_h=\lim\langle f,g_h\rangle\). By §2, \(c_{h+2d}-c_h\to0\). In fact \(c_{2dk}\ge\alpha^2/4\) for all sufficiently large k.

To prove this, take a maximal list I of nonnegative integer indices with \(c_{2d|i-j|}<\alpha^2/2\) on distinct pairs. A list has size at most \(2/\alpha\). Indeed in the stationary walk sum the values of f at the respective times \(2di\). Comparing the expected square with the square of the mean gives, in the limit for a list of length l,
\[
                  l^2\alpha^2\le l\alpha+l(l-1)\alpha^2/2,
\]
since \(0\le f\le1\). Thus the greedy maximal choice is finite. By maximality, for any k larger than every selected index there is \(i\in I\) with \(c_{2d(k-i)}\ge\alpha^2/2\). The difference between this and \(c_{2dk}\) tends to zero since I is fixed. This proves the lower bound.

For every sufficiently large **fixed** multiple h of \(2d\), the lower limit of \(\langle g,P^h f\rangle\) is positive. Indeed replacing the incoming values by \(G_h\) costs only the mean errors in §2, and the local averages of f and g agree. A walk contributing to this comparison starts with an arrival at some \(v_e\) on its designated strand. The first new step leaves on another strand. At the finish a designated strand other than that of the incoming step is available. Likewise for length \(h+d\) one can start at a \(w_e\) on the designated arrival and finish with positive f, using \(G_{h+d}(w_e)=G_h(v_e)+o(1)\) averaged over e.

For two positive signs the mark distances from the respective \(v_e\)'s are \(i+a,\ i'+a'\). Add a connecting length h divisible by \(2d\). For two negative signs reverse the two ends in the proof. For opposite signs take distances \(d-i+a,\ i'+a'\) from \(w_e\) and a \(v_{e'}\) respectively, and add the connecting length \(h+d\). In each case the hypothesized residue hit allows the sum of these three lengths to be **exactly** \(2^j-2\) for some sufficiently large fixed j, with h a sufficiently large multiple of \(2d\).

Choose the resulting walk in a treelike neighborhood avoiding the exceptional sites. This is possible since only a vanishing fraction of starts fail at the fixed radius, whereas the probability just proved has positive lower limit. With the initial arriving edge omitted, the walk is simple by nonbacktracking, and uses neither of the indicated terminal strands by the first and last direction requirements and the tree condition. It cannot finish on the same designated edge as it started, even at the other endpoint, since the local tree would force using that edge. Append the two short approaches to the marks. They are private in this tree neighborhood. This gives the forbidden simple path, proving (1).
