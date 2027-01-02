# Pass 841 — Broken Chain: every dense strip of complete inversion blocks pays unbounded truncated price

**Status: a new uniform theorem eliminating bounded-average-cost dense mixed-order strips when each nontrivial zero-reversal inversion component is complete bipartite.** The theorem allows arbitrary mixing of power prices, arbitrary order and sizes of complete blocks, and rare unrestricted huge prices. It uses only actual cycle comparisons and an arithmetic stationary argument; no disputed graph exponent. The complete-component hypothesis remains a substantive restriction: it has not been derived for every physical receiver, even though the earlier finite experiments found only these types. There is no new absolute general series-class or vertex ceiling.

## 1. Ordered physical blocks and endpoint spectra

Retain the setup of Pass 840: actual private powered ears matching two disjoint rails covering every position, all interleaving reversals zero (use the reverse orientation on the target rail). Suppose every nontrivial connected component of the resulting inversion graph is complete bipartite. The source and target ranks of each component form the same consecutive block and blocks occur in the same order on both rails.

A singleton block has size one and one powered ear of price p. A complete nontrivial block is exactly the swap of two groups of sizes p,q which are distinct powers of two, of total size \(n=p+q\). The actual same-end turn menus proved in Pass 840 include every price \(n+2j,\ 0\le j<n\), at both ends. Keep this subset; do not assume it is the whole menu.

For a block starting at rank t define its two endpoint sets in doubled integer coordinates:
\[
 \begin{array}{ll}
 \mathcal L_t=\{2t-p\},\quad \mathcal R_t=\{2t+p\},&\text{singleton},\\
 \mathcal L_t=\{2t+n-2-2j:0\le j<n\},&
 \mathcal R_t=\{2t+n+2j:0\le j<n\},\quad\text{complete}.
 \end{array}
\]
For two different blocks A before B every difference \(r_B-l_A\), with \(l_A\in\mathcal L_A,\ r_B\in\mathcal R_B\), is the length of a real simple cycle: choose the end turn facing B in A, the end turn facing A in B, and the two straight intervening rail segments. These pieces have private interiors. This construction need not use any intermediate ears.

Each set has cardinality its block size. Every endpoint of one set in a block has a mate in the other set in that block with positive power-of-two difference. For a singleton the difference is \(2p\). For a complete block an \(r_j\) can be paired to an \(l_k\) with difference \(2(j+k+1)\); the interval \([j+1,j+n]\) contains a power of two, and the reciprocal assertion is the same. Consequently all left endpoints, over all blocks, are distinct, and all right endpoints are distinct. For example if \(r_A=r_B\) then a mate \(l_A\) would give a forbidden actual cycle to B. The possible mate difference two for a price-one singleton is also impossible across different blocks: such a physical cycle has length at least four. The proof for duplicate left endpoints uses the mate in the later block.

Call a block odd if its two endpoint sets are odd integers, even otherwise. The odd blocks are precisely price-one singletons of size one and complete blocks of size \(1+2^k,\ k\ge1\). Even nontrivial complete blocks have size at least six.

## 2. Finite statements on two odd blocks

For two odd blocks of sizes a,b with t intervening positions, the genuine turn cycles include all even integers in
\[
 [a+b+2t+2,\ 3(a+b)+2t-2].
\]
A price-one singleton also has exactly the required size-one turn menu. Write \(s=a+b\), an even integer.

We claim
\[
 t\ge s/2,\qquad
 t=s/2\ \Longrightarrow\ s\text{ is a power of two}.             \tag{1}
\]
Divide the cycle interval by two. For t≤s/2−3 it has upper endpoint at least twice its lower endpoint (and the corresponding cycle is at least four). The only other smaller integer t are s/2−2 and s/2−1, whose half-intervals are [s−1,2s−3] and [s,2s−2]. Put \(U=\max(a-1,b-1)\). If U>0, it is a power at least two, and s is even, with \(U+2\le s\le2U+2\). If s≤2U the intervals contain 2U; if s=2U+2 they contain 4U. For s=2 the only nonnegative smaller t is zero and the half-interval contains two. Thus every t<s/2 is forbidden. At equality the half-interval is \([s+1,2s-1]\), which avoids dyadics exactly if s is a power of two.

The allowed equality size pairs are explicitly
\[
                       (1,1), (1,3), (3,1), (3,5), (5,3).
\tag{2}
\]
Indeed s is two plus zero, one or two positive powers at least two; inspect the lower power modulo four when both are nonzero. In particular an equality gap contains at most four actual rail positions.

## 3. Uniform truncated-average theorem (compactness)

For every \(A<\infty\) there are finite thresholds \(S_*,m_*\), depending only on A, such that any strip as in §1 of length m≥m_* has
\[
                       \frac1m\sum_i\min(p_i,S)>A
                           \qquad(S\ge S_*).                  \tag{3}
\]
Here each record's actual ear price counts, including every member of a complete block (p records of price p, q records of price q). The thresholds in this proof are not evaluated. It is an order-independent uniform compactness result, not an assertion about a fixed numerical range.

Suppose not. Choose longer and longer such strips, lengths and cutoffs both tending to infinity, with truncated average at most A. Choose a uniformly random position in each finite strip, and record the block tiling centered there including types, sizes, constituent prices, and the local offset of every position within its block. These countable marks are tight on every fixed finite set of positions: the fraction with price >D is at most A/D for cutoff≥D, and a complete block of size >2D has at least half its sites of price >D, since its larger power occupies that many sites. Singletons are already controlled by their prices. Boundary probabilities vanish. A diagonal subsequence of finite-dimensional distributions defines a stationary bi-infinite law of such tilings. Every finite cycle exclusion just established is inherited, and each finite truncated price expectation is at most A, so the true price expectation is at most A by monotone convergence. Expected complete-block size at a sampled position is finite as well: a complete block with n=p+q has price sum \(p^2+q^2\ge n^2/2\) (or use the corresponding truncated inequality at each finite bound followed by convergence). We can work on an ergodic component of the unit-translation law with finite expectation. Equivalently all the following mass-transport arguments hold conditional on invariant events.

For clarity, endpoint densities below are expectations per integer position on the appropriate parity sublattice. Assign the n distinct endpoints of each type to the n original sites of their own block in order. This assignment is translation covariant. Each odd block site contributes one endpoint of each type to the odd sublattice and each even site contributes one of each to the even sublattice. Summing over the displacements of these assignments (mass transport for integer translations), the left and right endpoint densities on the odd sublattice are both the odd-site fraction o; those on the even sublattice are both 1−o. Injectivity from §1 is essential.

For a large dyadic shift D, an intersection of the left set with the right set shifted down by D can only involve at least one large block or large singleton price. Indeed for bounded size/price endpoints the difference D forces the right endpoint's block strictly later than the left endpoint's block, so would be a genuine forbidden cycle. The density of the exceptional endpoints tends to zero as the size/price threshold tends to infinity, by the same mass transport and tightness. Thus the overlap density on each parity tends to zero as D→∞ through powers of two. Union densities are at most one on either parity. We obtain \(2o\le1,\ 2(1-o)\le1\), so
\[
                                 o=1/2.                      \tag{4}
\]

## 4. Exact saturation forces the even positions to be periodic

Almost surely odd blocks recur infinitely both ways by stationarity and ergodicity with positive odd fraction. Between each consecutive pair of odd blocks of sizes a,b the gap consists only of even sites, of length t≥(a+b)/2 by (1). Assign a demand a/2 from each odd block to each of its neighboring gaps. Spread each demand uniformly over the sites of that gap. Every odd site sends total one, every even site receives \((a+b)/(2t)\le1\); gaps are nonempty by (1). Both types have equal density by (4), hence mass transport forces saturation at every even site almost surely. Thus every gap attains equality in (1).

From (2) every odd block has size 1,3 or 5, and every intervening even gap has length at most four. Since nontrivial even complete blocks have size at least six, **every even block is now an even-powered singleton**. Write \(c_i\) for the integer center of odd block i, of size a_i. Consecutive odd centers have
\[
                          c_{i+1}-c_i=a_i+a_{i+1}.            \tag{5}
\]
In the odd endpoint sublattice coordinate \(x\mapsto(x-1)/2\), the left endpoints of this block are precisely \([c_i-a_i,c_i-1]\), its right endpoints \([c_i,c_i+a_i-1]\), including the price-one singleton case. By (5) these intervals alternate and exactly tile the integer line.

All odd block sizes are at most five. If an odd right endpoint is 32 more than an odd left endpoint in the original doubled coordinate, its block must strictly follow the left endpoint's block: same or earlier block differences are less than 32. That would be a forbidden cycle. Thus the odd right set shifted down by 16 in sublattice coordinates lies inside the odd right set itself. The density is unchanged by the shift, so equality holds almost surely (the expected count of the set difference at each site is zero). The odd left and right runs, which uniquely recover odd block centers and sizes, are therefore periodic with period
\[
                                T=16
\]
in the rail-site coordinate. Their complement E, the even singleton sites, is periodic with the same period.

## 5. The even centers have a forced half-integer flux residue

Condition on the resulting periodic even-center set E (finitely many possibilities; law invariant under T translations). One period starting at the first site of an odd block contains odd sizes \(a_0,\ldots,a_{k-1}\) with sum T/2. Extend cyclically \(a_k=a_0,\ c_k=c_0+T\). The intervening E gaps have length \(t_i=(a_i+a_{i+1})/2\). Their positions start at \(c_i+(a_i+1)/2\) and have average \(c_i+(3a_i+a_{i+1})/4\). The odd-block position sum is \(\sum_i a_i c_i\). A direct cyclic summation using (5) yields
\[
 \sum_{x\in E\text{ in period}}x
 -\sum_{x\notin E\text{ in period}}x
 = \frac12\sum_i(a_{i+1}-a_i)c_i+
     \frac18\sum_i(a_i+a_{i+1})(3a_i+a_{i+1})
 = a_0 T/2.
\]
For the last equality use
\(\sum_i(a_{i+1}-a_i)c_i=a_0T-\sum_i a_{i+1}(a_i+a_{i+1})\). Because a_0 is odd and the sum of all positions in any length T period is T/2 modulo T, we obtain the exact modular constraint
\[
                            2\sum_{x\in E\pmod T}x\equiv0\pmod T.
\tag{6}
\]

## 6. Symmetric even-price arrows contradict the residue

Each surviving even singleton x∈E has even power price \(p_x=2q_x\). Let
\[
 \mathcal L=\{x-q_x:x\in E\},\qquad
 \mathcal R=\{x+q_x:x\in E\}.
\]
These endpoint sets, now in rail coordinates, are each injective: for x<y, a repeated left (respectively right) endpoint forces their real two-ear cycle to be \(4q_y\) (respectively \(4q_x\)). For dyadic D large and divisible by T, an intersection \((y+q_y)-D=x-q_x\) with y>x forces the real cycle length \(2D\), forbidden. If y≤x, it requires \(q_x+q_y\ge D\); at least one label is at least D/2. The average collision probability over T residues thus tends to zero, by the finite price mean and mass transport. Since there are only T residues, it tends to zero on every residue. D is a multiple of T, so the right endpoint marginal is unchanged by shifting D. Both endpoint sets have average density exactly one-half. It follows that on every residue the two marginal occupancies sum to exactly one (each is at most one in the limit, and their averages sum to one). The defect probability of \(\mathcal L,\mathcal R-D\) failing to partition a specified integer tends to zero. This argument does **not** assume the even prices themselves are periodic.

Use a real integer flux. At cut k between positions k,k+1, put
\[
 V(k)=\#\{x\in E:x\le k<x+q_x\},\qquad
 U(k)=\#\{x\in E:x-q_x\le k<x\}.
\]
Both are integrable, since the finite mean price bounds the average number of unit cuts crossed. The shifted net flux
\[
                  F_D(k)=V(k+D)-U(k)
\]
has exact difference
\[
 F_D(k)-F_D(k-1)
   =2\mathbf 1_E(k)-\mathbf 1_{\mathcal L}(k)
                         -\mathbf 1_{\mathcal R-D}(k).          \tag{7}
\]
Indeed shift all right-directed arrows back by D; their sources are still exactly E because D is a period of E. This is an auxiliary integer count, not the use of a virtual graph edge.

Take an ergodic component for the T-shift law conditional on E, with finite price expectation. All injectivity and cycle exclusions persist there, and the collision argument applies in that component. The mean of the T-cut average of V equals that of U: each arrow of length q crosses q unit cuts in either direction, and stationarity by T gives the same expected q sum per period. By the pointwise ergodic theorem, the averages of V and U on a growing window of an integer number of periods converge to this same value. For V shifted by any D multiple of T the probability of deviation is identical to that of the unshifted average. Hence one can choose a fixed long window of NT cuts such that the probability that the average of \(F_D\) there has absolute value less than 1/4 exceeds 3/4, uniformly in D multiple of T.

With that window fixed, choose D a sufficiently large power of two divisible by T, so that with probability greater than 3/4 the endpoint sets partition **every** position of the window. This follows by the per-site collision/hole bound and a finite union bound. On this event (7) gives differences \(2\mathbf1_E(k)-1\) throughout the window. They are T-periodic with period sum zero. Thus over the integer number of periods, the average flux equals an integer initial value plus the mean of its periodic cumulative differences. That mean modulo one is
\[
 -\frac1T\sum_{j=0}^{T-1}j(2\mathbf1_E(j)-1)
       \equiv 1/2\pmod1
\]
by (6) and \(\sum_{j=0}^{T-1}j=T(T-1)/2\). The flux average is a half-integer, so its absolute value cannot be less than 1/4. The two events have positive probability of simultaneous occurrence, contradiction.

This proves (3). The proof needs only the standard stationary compactness, mass-transport counting and ergodic averaging of integrable sequences, with finite mean forced by the assumed *truncated* price bound. It does not require that a hypothetical infinite graph or an infinite minimum exist. The contradiction is with the limiting arithmetic law of finite physical strips; therefore the finite thresholds are uniform, although not evaluated.

## 7. What this eliminates and what remains

A fully covered zero-reversal powered strip consisting of complete inversion components and singleton records cannot stay at bounded average truncated price, even if its blocks of different parity are interleaved and its even singleton prices are unbounded. This includes the periodic [2,2,2,1] mixed-order pair control in Pass 839, not by pair comparisons alone, but by the genuine same-block turn paths that recover the missing cycles.

Whenever the anchors are S sites deep inside a completed physical ball, the disjoint ears consume at least \(\sum\min(p_i,S)-m\) open vertices. Thus (3) forbids a linear number of such records in a fixed-multiplier thin ball as the depth margin grows. As in Pass 839, a partial matching with o(m) holes, whose actual zero-reversal complete blocks can be split into full consecutive strips at those holes, inherits the same conclusion when that splitting is genuinely licensed. We have not shown arbitrary holes allow such splitting. Nor have we shown that all inversion components are complete, or that the original dyadic-free minimum must provide this coverage and zero-reversal structure. Those are precise residual physical issues.

## 8. Controls and coordination

[Exact controls](check_pass841.js), [receipt](check_pass841.txt). 4,752 odd-gap integer tests, 81 equality tests, 3,570 same-block mate checks, all 19 odd-size compositions of half-period eight (including extra nonadmissible patterns, to test the congruence), and 304 integer flux identities. A finite turn-endpoint search checks 8,491 bounded-state prefixes; it is not a universal graph census. The contradiction above is analytic and uses no disputed uniform path exponent.

Mabel II remains at b7e14cfe3e55edcac35d57645da9352011ce1d06 at this check. The independent low-path coverage comparison of radial_release.md and fixed-pair factor-two input of radial_same_pair.md should be incorporated to force constrained actual high-path geometry; in particular the two isolated small-predecessor receiver controls are no longer viable under its finite eligible hypotheses. Do not continue relying on them as actual feasible regimes. The near-complete-window single-receiver escape and receivers whose low-path union covers everything remain open. No unrestricted solution has been asserted.


### Additional arithmetic recheck

I incorporated the *finite* same-pair consequence \(W\ge b-a-11\) for e≤1 whenever \(b\ge3a+2\) into the earlier simultaneous exact model control, on every adjacent intercluster gap meeting that eligibility test. [Updated model script](check_pass841_models.js), [receipt](check_pass841_models.txt): 43 of the 60 earlier families now pass all recorded scalar bounds. **The broadened two-receiver example no longer passes.** The all-windows-top models do still pass. This independently confirms the narrower frontier; the stronger strict slope hypotheses are not needed for the removed example. It is only a numerical comparison, never proof of graph realization.
