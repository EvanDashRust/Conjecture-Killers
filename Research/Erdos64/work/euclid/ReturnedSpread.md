# Short external returns and bounded through spread

2 January 2027 UTC. This combines [ReturnedMarks](ReturnedMarks.md) with the small common cuts of [TwoLevels](TwoLevels.md). It removes the one-pole spread hypothesis of [MarkedSpread](MarkedSpread.md) for sites with short external returns.

## 1. Claim

Let G be a connected finite simple dyadic-free graph of strict order below N in a dyadic-free host, with z sites of degree below three. Let every site be on some simple s,t path for a given pair of distinct poles. Fix \(K\ge1,\lambda>0\), take D sufficiently large, and require

* the full s,t price spread is at most \(KD\),
* the sites of Y are pairwise at G-distance at least \(\lambda D\),
* for every pair in Y there is a simple connecting path of cost at most \(KD\), internally off G and using no G edge.

Then
\[
                          \boxed{|Y|\ll_{K,\lambda}1+z/D.}      \tag{1}
\]
The minimum d from s to t can be arbitrarily large compared to D. Use the strict finite linear input for TwoLevels and all the uniform inputs of ReturnedMarks, including those of LongPathSurplus. The proof below uses the **same real exterior paths** even when a cut vertex is charged to several tests.

## 2. Every cut test has bounded circumference

Apply TwoLevels §§2–3 with \(k=\lceil KD\rceil\) and \(L=10^{40}(k+1)\), in the entire-spread version. Obtain a set S of \(O_K(1+z/D)\) sites, tests U and their true boundary sites \(S_U\) with
\[
      \sum|S_U|\le4|S|,\qquad
      \sum z_U\le z+4|S|,\qquad
                     \operatorname{range}_U h=O_K(D),
           \qquad h(v)=d_G(s,v) .
\]
Count marks in S immediately. Each other mark occurs in just one U, and is counted there.

Each cycle in U is approached from s and t in G by two disjoint paths to distinct points on the cycle stopped at first hit, including trivial approaches. Indeed no single deletion can prevent the approach of both poles together as a source set to the remaining cycle, since each surviving cycle site lies on some simple s,t path and retains a tail to a surviving pole. Apply Menger. These two approaches together cost at least \(d-\operatorname{range}_U h\). Using the longer arc shows the circumference of U is at most \(2(k+\operatorname{range}_U h)=O_K(D)\).

Every ordinary U site outside S is within \(k+\operatorname{range}_U h\) of a site of \(S_U\) in U. Follow one s,t through witness between its neighboring S hits. That whole portion belongs to U because all its internal sites belong to the same component of \(G-S\), and its length has the same bound by subtracting the two outer tails. Thus the boundary sites admit a connected support of at most \(C_K D|S_U|\) edges in U, by linking boundary sites whose covering neighborhoods touch along a U edge, as in CompactExterior §1. This support contains **every** articulation of U. Each component after losing an articulation contains a boundary site. Otherwise all its sites would retain their G stars within it and that one joint, and none could be on a simple s,t path. This also follows from the leaf property of TwoLevels.

## 3. Marks at and away from articulations

In each U, marks within U-distance less than \(\lambda D/4\) of any articulation cost \(O_{K,\lambda}(|S_U|)\) in total. Assign one such articulation per mark. The assigned sites must be at least \(\lambda D/2\) apart by the distance bound in G. An Euler walk on a doubled spanning tree of the connected support pays for them by length between first visits. One may also pay one site if the support is trivial.

Every remaining mark belongs to a unique block, a nonbridge for large D. A bridge leaf outside S is impossible and any other remaining bridge end would be an articulation. In a nonbridge block B put \(m_B\) for its remaining marks and \(z_B\) for its internal degree-below-three count including the ends if low, counting at this point **only by degree in B**.

For each block with \(m_B>0\) we can use ReturnedMarks directly with any one of its own remaining marks as the root, obtaining
\[
                      m_B\ll_{K,\lambda}1+z_B/D .              \tag{2}
\]
We still need to control the constant **per block**. When there is only one block this costs one. Otherwise assign each occupied block one incident articulation \(a_B\).

Call a block isolated in this list if \(a_B\) is farther than D in U from every other assigned articulation, counting equality of two assignments as distance zero. Again the support walk shows there are \(O_K(|S_U|)\) isolated blocks. In any other occupied block take an occupied neighbor B' in this metric and a mark \(y'\) of B'. Reach B from \(y'\) in U at cost \(O_K(D)\), by first going to \(a_{B'}\), then to \(a_B\), stopping at the first B hit f and erasing loops. Indeed the diameter of B' is at most its circumference. The site f must be a B articulation in U.

For any remaining mark y of B the given exterior y-to-\(y'\) path and the just found approach give an exterior y,f path to B of length \(O_K(D)\). The connector in U sees B for the first time at f, and the original exterior misses G internally. Hence by LongPathSurplus (2)
\[
                            P_B(y,f)\ll_K D+z_B .
\]
The distance in B is at least \(\lambda D/4\). The guarded nonbridge estimate applied to y,f gives
\[
                     \lambda D/4\le \nu C_K(D+z_B)
                                          +C_\nu(1+z_B).
\]
Taking \(\nu C_K\le\lambda/8\) and D sufficiently large forces \(D\ll_{K,\lambda} z_B\). This absorbs one in (2) for each nonisolated block, even one containing only one remaining mark.

## 4. Sum without an arity error

For b occupied blocks the sum of \(z_B\) is at most \(z_U+2b+O(|S_U|)\) by the block-tree incidence count in MarkedSpread §4. Nonarticulation low sites are paid once. The positive excess over two at branching blocks is bounded by the number of block-tree leaves, each backed by a different boundary site. Therefore
\[
                  \sum_B m_B\ll_{K,\lambda}
                            |S_U|+(z_U+2b)/D .
\]
Use \(b\le\sum m_B\), absorb at sufficiently large D, then sum over U. This proves (1). It would not suffice to claim a bounded number of marks per degree-two block of a long chain.
