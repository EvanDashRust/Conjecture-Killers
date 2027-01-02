# Keep the signed interval proper even with unbounded label degrees

2 January 2027 UTC. In [the distant-site theorem](path_marks.md#1-statement) one can demand that all the selected paths avoid every designated vertex except their two ends. Thus a long **ordinary** tail and a long **proper** passage are treated separately, even when an individual designated vertex has arbitrarily many incidences. Use [the path sections](path_sections.md), [the free-label estimate](label_signed.md) and the connected [signed bound](label_detour.md#1-statement-and-price-input).

## 1. Result

For a connected simple dyadic-free graph G of strict order below N and designated sites M with \(|M|\ge2\), put
\[
 D=\min_{x\ne y\in M}d_G(x,y),\qquad
 c=\max(3,\operatorname{circ}G),\qquad
 z=\#\{v\notin M:\deg_G(v)<3\}.
\]
A proper passage joins two different designated sites with no designated site internally. We may take \(D\ge2\), so all these passages have nonempty interior. Use \(E^\circ_{xy}\) for the greatest signed interval excess on those paths at a pair which admits one. There is an absolute \(a>0\) such that for every \(\epsilon>0\)
\[
              \boxed{\ \max E^\circ_{xy}
                        \ge aD-\epsilon c-C_\epsilon(1+z).\ }   \tag{1}
\]
All quantities refer to G. In particular c counts cycles that may visit several designated sites. The coefficient of D is independent of the tolerance. For \(c=O(D)\) and \(1+z=o(D)\) the interval on one pair has positive excess linear in D.

## 2. A long link paid at its own maximum

For any connected strict-order subgraph with terminal extrema d,p, w low sites and circumference at most c, an interval of excess at least
\[
                          a_0 p-C_0(c+w+1)                     \tag{2}
\]
exists, with absolute \(a_0>0\). At \(d\le p/4\) this follows from [the full interval theorem](path_sections.md#5-the-full-interval-theorem), including its empty case. Otherwise use the connected signed bound at tolerance \(\gamma/8\). This also gives
\[
             E\ge a_1 d-\epsilon c-C'_\epsilon(1+w).             \tag{3}
\]
Indeed for \(p\ge K(c+w+1)\) with large enough fixed K use (2). Otherwise use the connected signed bound at tolerance \(\epsilon/K\). This does not require the longest terminal path to be comparable with the circumference.

## 3. At most ten long sections cover almost all the path

Choose the smallest K in [the four-site selection](path_marks.md#2-selecting-which-damage-to-retain), with its set J of at most four boundary sites. Let p be the greatest length of any ordinary simple path between **two different** members of \(M\cap K\). Take such a path P and the panel list of [the decomposition](path_sections.md#1-a-decomposition-of-a-specified-path) in K. We will show, at absolute constants,
\[
                   \max E^\circ_{xy}\ge a_2 p-C_2(c+z+1).      \tag{4}
\]

The consecutive list of bags containing any one specified vertex costs at most \(8c\) P edges. The two extreme panels cost at most \(3c\) each. Between the splits just inside these two panels, the same site belongs to both boundaries, so the intervening part costs at most \(2c\). Lists of length one or two need no interior test.

Omit the first and last panels and all panels containing any site in J. The cost is at most \(38c\). At most five runs of consecutive panels remain. Any such run costing more than \(2c\) is connected by the two-boundary proof, and contains at most one member of M. Indeed its induced closure in G is connected with at most four inner boundary sites by avoidance of J. It is proper since the initial and final panels contain the path ends outside the two inward splits. Thus two designated sites in the run would contradict minimality of K. Discard the shorter runs, and on each retained run omit every panel containing its possible designated site. This costs a further \(50c\) at most. There are now at most ten runs. Discard those costing at most \(30c\) each. If necessary shorten the rest by trimming panels at each end until at least \(3c\) edges of P have been trimmed at that end, at most \(6c\) there. Discard the shortened runs now costing at most \(30c\). The total discarded cost is at most \(1000c\).

The surviving sections satisfy [the long section lemma](path_sections.md#2-a-long-section-with-free-interfaces), separated by more than \(2c\) in transition coordinates. Together they account for at least \(p-1000c\) edges. Each actual section H is connected, contains **no** designated vertex and has at most \(z+4\) low sites. Use (2) independently in each, on the first and last hit pair of that lemma. Their terminal maxima sum to at least \(p-1160c\) by (1) there.

Install one such interval per section with the fixed P gaps before, after and between them. These are independent choices on one actual path. The remaining unchanged cost is at most \(1000c\). Now, and **only now**, break the path at successive designated visits. These are the same for every choice since no section visits any designated site. In particular a designated visit in an old shoulder removed by a new section is not counted. From each of at most ten varied sections the whole contribution goes to a single proper pair. The sum of interval excesses over the proper pieces containing at least one varied section is at least
\[
                a_0(p-1160c)-10C_0(c+z+5)-1000c .
\]
All possible costs of the intervals add with consecutive integer coverage inside each piece. If this lower bound is positive one of at most ten pairs gives at least one tenth of it. If it is nonpositive use the original shortest pair of price D as a singleton, using \(D\le p\) to enlarge \(C_2\) if necessary. This proves (4).

## 4. The smaller price case

If \(p\ge K_0(c+z+1)\) at fixed \(K_0>2C_2/a_2\), (4) gives at least \(a_2 D/2\). Otherwise take a connected component of K off M with at least two designated neighbors, restoring exactly its actual incidences to those sites in K. One exists since \(D\ge2\). Its open low count is at most \(z+4\), proper minimum at least D, and proper maximum at most \(K_0(c+z+1)\). Apply [the free-pair signed estimate](label_signed.md#1-statement) at tolerance \(\epsilon/K_0\), taking \(\epsilon\le1\). Its paths remain proper in G. This proves (1), using the smaller of the two distance coefficients.

In particular any actual exterior system whose paths miss the open part can now be used at a selected pair even if exterior paths visit unused labels, provided the internal test used just the original open set and each path of this test avoids all other labels. This replaces the longest proper price by the circumference of the **whole test with actual labels present**. No small bound on this circumference relative to D has been established for an arbitrary open set.

[Controls](path_receiver_check.py) and [receipt](path_receiver_check.txt) include the removals of all bags of a marked site, and the placement of the final breaks.
