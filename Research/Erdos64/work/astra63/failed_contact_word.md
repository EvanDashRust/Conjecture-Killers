# A failed side without a bounded signed certificate

This is a negative control for one local step in a true-slot extension of [the old bridge tree](free_failure_tree.md). It also tests a possible repair using [signed images](constant_w2.md#signed-price-certificate). It uses abstract price menus with a degree-relaxed physical realization. The realization has additional bivalents. It is **not** a full host or a genuine counterexample to the graph theorem.

## The word and the claim

Take a parent x, the six-edge descending path
\[
                      x,v_0,v_1,v_2,v_3,v_4,v_5
\]
and the following seven private contacts, each leading to its own distinct exterior label or labels.

| site | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| decorations | W | D | V | V | D | D and W |

D is a bare edge of price 1. V is a pole with a lead edge at each end, of charged menu S. W is a folded pole with one lead, of charged menu U. At W there are two actual label choices before folding. The arm may choose either label. All labels are disjoint off the tested side, and the main access to x may be rigid.

The following hold for the menus below as a scale K tends to infinity.

* The V's have fixed maximum 251 and unit changes. All W prices diverge. Each W has three socket pairs, each with an unbounded interval of consecutive prices and all gaps, including the first, at most \(4K\). Its price scale b can be arbitrarily large compared with K.
* Both uncharged pole types satisfy all ordinary ring tests of any multiplicities, the single-pole comparisons below and the pair alternatives of [pole phases](pole_phases.md). The input uses just one scale b at a time.
* Every power opening between contacts on the side uses D and W and has price \(2b\). The two contacts at \(v_5\) give such an opening. Therefore the fold fails at the last bridge and all its ancestors. D,D distances \(2,6,14\), adjacent W's and three W neighbors are all absent. The [terminal-tree comparison](terminal_trees.md) on any selection of at least three arms of the displayed tree has at least two excess bivalents unless a pair in the selection opens.
* Let E be the entire price menu from x into this side and out to a label, using one final decoration. There is **no bounded** \(a\in E\) for which some \(c\in E\) has \(a+c\) a power, even allowing an unbounded c and independent choices of either arm. In particular no bounded power arm from x is present.

Thus the bounded-power conclusion for the old failed tree does not follow from these contact and ordinary price tests once two-lead slots are allowed. The stronger failure of \(a+c\) is relevant when a failed side is offered as a single zero-length contribution at x to a signed-image count. It does not exclude certificates formed jointly with a different part of a route.

## Menus

Use powers of two \(K\ge65536\) and \(b\ge64K\), with K tending to infinity. To make the mesh \(O(b^\eta)\) for any prescribed \(\eta>0\), one may take \(b=K^h\) at any fixed integer \(h\ge\max(2,1/\eta)\). All intervals below are integer intervals. Put
\[
\begin{aligned}
 S&=[64,72]\cup[192,200]\cup\{127,251\},\\
 D_*&=\{64i+{\bf1}_{i=4}:0\le i\le15\}\cup\{1,2,6\}
               \cup\{2^j:1024\le2^j\le b\},\\
 T_0&=[b,b+K/256]\cup[3b,3b+K/256]
              \cup\{2b-d:d\in D_*\}\cup\{4b-3\},\\
 \rho&=5K/16,\qquad H=7K/16,\qquad d_0=9K/32,\\
 T&=T_0\ \cup\ \{jK+\rho:1\le j\le 4b/K\},\\
 U&=T\cup (T+H).
\end{aligned}
\]
The underlying uncharged poles have prices \(S-2\) and \(U-1\).

Here are useful residue checks. In units of \(K/1024\), modulo 1024, every element of T is within 16 of
\[
                       A=\{0,-512,-256,-128,-64,-32,320\}.
\]
This follows by examining \(D_*\). In the same units \(2d_0,-H,-2H\) are each at distance at least 64 from \(A+A\), and \(-\rho,-\rho-H\) are at distance at least 64 from A. Every fixed shift of absolute value at most 261 costs less than five units. These separations are verified by the [script](check_failed_contact_word.py). In particular no new grid term paired with an old or new term of T can make a power after adding five. No term of \(T+T+H+5\) or \(T+T+2H+5\) can be a power. All tested totals exceed K, so any such power would vanish modulo K.

## The exclusions and the parent

Inside S the single offsets between 0 and 13 giving powers are \(0,1,5\). For \(S+S\) they are \(0,2,10\). This checks the D,V and V,V pairs, whose offsets are respectively in \(2,3,4\) and equal to 1. The D,D distances are \(1,3,4\).

In \(T_0+T_0+5\) a power could only be \(4b\). A low band plus a high band is already at least \(4b\) before the five, and no two elements of \(D_*\) sum to five. The remaining ranges miss \(4b\), using \(2b-d\ge 3b/2\) for \(d\ne b\). The isolated \(4b-3\) is already too large with any other term, and even its double plus five is less than \(8b\). The residue checks above handle the remaining cases for \(U+U+5\).

No term of \(S+U+t\) is a power for
\[
                              t\in\{2,3,4,5,9,10\}.
\]
For \(T_0\) the only question is whether \(S+t\) meets \(D_*\), which it does not. For the grid use \(\rho\), and for \(T+H\) use the separation of \(-H\) from A, since \(0\in A\). This covers W,V pairs at distances two and three. Similarly \(U+t\) contains no power for \(t\in\{4,7,8,9,12,13\}\). Its shifts from one to six giving powers are exactly 1, 2, 3 and 6. Of these, shift 3 never occurs between a D site and a W site in this word. The remaining opening pairs, written as zero-based indices in the list \(W,D,V,V,D,D,W\), are
\[
                            (0,1),\ (0,5),\ (4,6),\ (5,6).
\]
Each opens at \(2b\). Ignoring all subsets containing one of these four pairs leaves 27 selections of at least three contacts. They have distinct base positions. Suppress the unselected sites on the line. With at least three contacts the two outer arms pay their own leads and the distance to the next selected site, the middle arms pay just their own leads, and gaps between interior sites are tree links. The [checker](check_failed_contact_word.py) evaluates the stated comparison budget on all 27.

Now
\[
 F=\{3,6,7\}\cup(S+3)\cup(S+4),\qquad
 E=F\cup(U+1)\cup(U+6).
\]
Exactly F stays bounded. Direct enumeration of the 27 prices in F finds no power in \(F+F\). For the remaining pairs use the displayed exclusions for \(U+t\) and \(S+U+t\). Thus \(F+E\) contains no power. This is stronger than a missing small D at one of three preferred depths. The entire menu E does have a power \(2b\) via W. Also \(130+254=384\) occurs in \(F+F\), so a two-ended repetition test with modulus dividing 128 would still reject this example. No element of \(F+F\) is divisible by 256, since its maximum is 510 and 256 itself is missing. Failure of a bounded signed certificate and failure of a residue test are separate questions.

## All ring multiplicities

Take m copies of \(S-2\), n copies of \(U-1\), with \(m+n\ge2\). For \(0\le t\le m+n+1\) set \(c=2m+n-t\). It suffices to hit a dyadic in \(mS+nT_0-c\).

If \(m\ge16\), taking only the two bands of S fills \([64m,200m]\). Indeed changing one band increases the starting point by 128 and each interval has width \(8m\). For \(n=0\) this suffices. The 14 remaining V-only multiplicities are covered by exact sums in the checker.

For \(n\ge1\) and \(m\ge b/64\), take n copies of \(b,2b,3b\). Their possible sums are the multiples of b from \(nb\) to \(3nb\). The intervals after adding the m-copy band sum overlap, giving \([nb+64m-c,3nb+200m-c]\), whose upper end exceeds twice its lower.

Suppose \(n\ge1,\ 0<m<b/64\). Choose a power u in \([n+1,3n-1]\). Write \(ub\) using one designated \(2b\) and \(n-1\) further choices from \(b,2b,3b\), among which at most one is \(2b\). This follows by first using only b and \(3b\), changing one to \(2b\) if parity requires it. Decrease the designated term by
\[
 d=\begin{cases}
        64m+{\bf1}_{m=4},&m<16,\\
        \text{least power at least }64m,&m\ge16 .
    \end{cases}
\]
This is in \(D_*\). The required compensating amount after taking \(64m\) is \(d-64m+c\), nonnegative since \(c\ge m-1\). The other W choices allow an interval of increments of width at least \((n-2)_+K/256\). The S bands allow an additional width \(8m\) when \(m<16\), enough because \(c\le n+2m\). For \(m\ge16\) they allow width \(136m\), enough since \(d\le128m\). This gives exactly \(ub\).

Finally if \(m=0\) then \(n\ge2\). Use the same base \(ub\) with one designated \(2b\). For \(c=-1\) replace this term by \(2b-1\). For \(0\le c\le n\) use the other W bands as above when \(n\ge3\). For \(n=2\) take \(b,3b\) and increase the first term by c.

The separate single-pole tests at offsets 0, 1 and 2, and at some offset in each of \(\{3,4\}\) and \(\{5,6,7,8\}\), hold for both uncharged types. For V use in particular charged shifts 1 and 5, and for W use shifts 2 and 6. For the two-pole alternatives, besides the ordinary ring shifts, the uncharged sums hit some offset in each of \(\{4,5\}\) and \(\{6,7,8,9\}\). On V,V use charged shifts 0, 2. On W,W use 2, 4. On V,W use 1, 6, from \(127+1=128\) and \(251+6=257\) in \(D_*\).

## Degree-relaxed realizations and fine meshes

These are literal subdivided graphs. Their large number of bivalents prevents any inference of a genuine donor.

For a set P of positive pole lengths, designate one \(M\in P\). Join its terminals a,z by an M-edge path. In parallel put two common stems of positive total d, each of positive length, and between their inner ends put one separate path of length \(p-d\) for every other \(p\in P\). Use disjoint interiors. Besides the \(M+p\) cycles the only cycles are the pairs of different inner branches. The graph is 2-connected, and the poles are bivalent. For V use \(P=S-2,M=249,d=16\), and add the two actual lead edges after this test. The checker verifies all cycle prices directly.

For W use \(P=T-1,M=K+\rho-1,d=d_0\). Choose the two stems of equal length. Name the two neighbors of z by r and s, with s on the M-path. Add a path of length H between r and s with fresh interior. The new cycles have length \(H+2\) or \(H+M+p-2\), \(p\in P-\{M\}\). No price just listed is a power. Indeed \(H+2\) lies strictly between \(K/4\) and \(K/2\). For the inner-branch cycles use separation of \(2d_0\) from \(A+A\), since each length is \(t_1+t_2-2-2d_0\) with \(t_i\in T\). For the cycles with M use separation of \(-\rho\) and \(-\rho-H\) from A. These latter cycle prices all exceed K. This accounts for every cycle of the folded pole.

Delete z, replace its two incident edges with edges to two different labels and add a single lead at a. The remaining heart is 2-connected. It consists of several paths with the same two end vertices and disjoint interiors, including the outer path via r,s and a. The three distinct sockets \(a,r,s\) are bivalent in this heart. The complete charged arm set is U. In detail, with \(P'=P-\{M\}\), the three heart menus from a to r, a to s, and r to s are
\[
   (P'-1)\cup\{M-1+H\},\qquad
   \{M-1\}\cup(P'-1+H),\qquad
   \{H\}\cup(P'+M-2).
\]
A heart path to r or s followed by its label edge and with the initial lead gives exactly the asserted charge. Each list contains the translate of the grid \(jK+\rho\) from \(j=2\) through \(4b/K\), and the remaining values are between zero and \(4b+3K\). The displayed formulas bound every gap including the first by \(4K\). Each has an interval of width at least \(K/256\). Attaching these pieces and V's at the displayed sites with fresh exterior labels introduces no further cycles.

The [checker](check_failed_contact_word.py) verifies the normalized residue separations, evaluates two dense examples at \((K,b)=(65536,2^{22}),(131072,2^{24})\), and exhausts the small tree tests. The further bitset trials at \(b=2048,4096,8192\) are smaller controls with the same S and the same isolated shifts in \(T_0\), bands of width \(b/64\), no grid, and a different three-socket bypass \(17b/2\) using the longest branch as M. Their purpose is to check literal sums and cycles. The uniform ring and dense-mesh proofs concern the displayed infinite family. [Receipt](check_failed_contact_word.txt).

The large W's are hanging bodies, not direct slots with a required positive-excess interval. The control says nothing about repeated labels across many different branches, a common packing, true logical 3-connectivity, the absence of additional bivalents, or the full consequences of one-defect comparisons outside the listed tests. Any of these can impose more restrictions.
