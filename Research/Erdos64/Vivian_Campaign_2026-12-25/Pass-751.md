# Pass 751 — two-track ancestor descent in exact spheres

1 January 2027 UTC. **OPEN.** A new elementary radius theorem, without degree assumptions, minimum-order comparisons, graph-size enumeration or weighted-expander inputs. On a path of an exact sphere, two periodic tracks can force a strictly deeper common ancestor on a long subinterval, through nothing more than the crossing pattern of two actual tree connections and two actual path segments. For an odd lowest-common-ancestor height this gives a single-exponential length cap **exp(O(r))**, rather than the general written bound exp(O(r³)) in Mabel's [radius_height](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/radius_height.md). A second compatible two-track rule gives the same exponential shape for a genuine four-period top coloring with at least three distinct top ancestors. This does not yet handle every even-height top coloring or exclude the finite radius-six residual states.

## 1. Two physical tracks and one forbidden crossing

Let a simple path P of a finite dyadic-free graph lie in an exact distance-r sphere of a root. Fix consistent BFS parent arms from its sites to that root. The tree formed by the arms has all path sites as distinct leaves at height zero; height increases by one on each inward step. No positive-height vertex is on P.

Suppose for some integer period s two tracks \(x_i,y_i\) (\(0\le i<T\)) are actual path vertices at indices \(si\) and \(si+\Delta\), after translating the starting index. Here \(0<\Delta<s\). All x_i share one ancestor a of height h_A≥1, all y_i share a different ancestor b of height h_B≥1, and these nodes are incomparable in the parent tree. Their immediate lower ancestors (the children of a or b on their actual arms) are denoted \(A_i,B_i\). In particular these are actual physical names, not arbitrary color assignments. If two names A_i,A_j differ, their tree passage has length exactly 2h_A; likewise for B. The two passages are disjoint because a and b are incomparable. The intermediate path segments may contain any other actual sphere sites, including other tracks; the tree passage interiors have strictly positive height and cannot touch those segments.

A **record** consists of one contiguous path segment joining one x-site to one y-site. Its two endpoint names are the ordered pair (A_i,B_j), regardless of the orientation of the segment along P. Let H=h_A+h_B. Fix a dyadic D≥4 and two positive horizontal prices d,e satisfying
$$
                              d+e+2H=D.                      \tag{1}
$$
Whenever a d-record and an e-record have disjoint actual path intervals, their endpoint pairs must agree in at least one coordinate. Otherwise join the two x endpoints through the ancestor a, and the two y endpoints through b. These two actual disjoint tree paths, together with the two actual disjoint P-segments, give a simple cycle of length D. The pairs must therefore intersect in one coordinate. This is the only forbidden-cycle test used below.

Two elementary pair-family facts are useful.

* If a nonempty set of ordered pairs contains no two differing in both coordinates, at least one coordinate is constant throughout. For if two first coordinates differ, their second coordinate agrees, and every pair must have that same second coordinate to agree with both.
* If the pairs (a_0,b_0),(a_1,b_1) have a_0≠a_1, b_0≠b_1, the only pairs agreeing in at least one coordinate with each are (a_0,b_1),(a_1,b_0). Call the former two pairs diagonal and the latter two crossed. The same fact sends the two crossed pairs back to the two diagonal pairs.

These facts are applied only between records in separated physical intervals, never between incompatible alternatives on one segment.

## 2. Half-period descent

**Lemma.** Suppose \(\Delta=s/2\) and \(s\mid 2H\), with s a power of two. Choose a dyadic D at least \(2H+2s\), and write
$$
                     m=(D-2H)/s\ge2,\quad
                     d=s/2,\quad e=sm-s/2 .
$$
For any integer L≥2, if T≥4L+2m, then in a dyadic-free graph there is a consecutive interval of **L track slots** on which either all A_i are equal or all B_i are equal. Thus one of the two common ancestors can be replaced by its actual child on that interval.

For this proof the short record is \(F_i=(A_i,B_i)\) with segment x_i to y_i. The two kinds of long record are:
$$
     G_i=(A_{i+m},B_i)\text{ from }y_i\text{ to }x_{i+m},
       \qquad
     H_i=(A_i,B_{i+m-1})\text{ from }x_i\text{ to }y_{i+m-1}.
$$
Each long segment has length e. By (1) any disjoint short/long pair must agree in a coordinate.

**Left block.** Use the first L short records F_i, \(0\le i<L\). If they contain no two disagreeing in both coordinates, the first pair-family fact gives the conclusion. Otherwise fix two such records, naming their values diagonal.

**Middle block.** Take G_i for \(L\le i<2L\). They are disjoint from the intervals of both fixed left records. By the crossing condition every pair value lies in the two crossed pairs. If only one occurs, the B-names for these L consecutive slots are constant, proving descent. Otherwise fix one occurrence of each crossed pair in this middle range.

**Right block.** Start it at slot \(R_0=2L+m\), strictly beyond every middle record. Its short records F_i must lie among the two diagonal pairs, since they must agree with both fixed middle records. Write their states s_i∈{0,1}, so the pair at slot i is precisely (a_{s_i},b_{s_i}), with actual distinct a_0,a_1 and actual distinct b_0,b_1.

In the first L slots of this right block, if just one state appears, descend. Otherwise use one short record of each state as new fixed anchors. For every i starting at \(R_0+L\), through \(R_0+2L-2\), the longer records H_i and G_i are disjoint from those anchors. Each must be a crossed pair. This says
$$
                s_{i+m-1}\ne s_i,\qquad s_{i+m}\ne s_i.
$$
As these are binary states, \(s_{i+m-1}=s_{i+m}\). The L−1 consecutive choices of i give an interval of L equal states on the right. All indices exist because the last one is at most \(R_0+2L+m-2=4L+2m-2<T\). Thus either coordinate can descend there. This completes the proof.

The shift relationship of the two long records (one slot apart) is essential. Merely knowing that one class has a periodic ancestor at a height where the next dyadic shift is not divisible by s would not justify this descent.

## 3. Quarter-period descent

**Lemma.** Suppose \(\Delta=s/4\), \(s\ge4\) a power of two, and \(H\equiv s/4\pmod{s/2}\). Choose a dyadic D at least \(2H+2\Delta+s\), let
$$
                       k=(D-2H-2\Delta)/s\ge1 .
$$
Then for any L≥2, if \(T\ge5L+2k+1\), one of the two common ancestors likewise descends on L consecutive slots.

Use the two short/long forward records
$$
      F_i=(A_i,B_i),\qquad H_i=(A_i,B_{i+k})
$$
of lengths \(\Delta\) and \(sk+\Delta\). Their horizontal sum is D−2H. Also use the short/long reverse records
$$
      R_i=(A_{i+1},B_i),\qquad G_i=(A_{i+k},B_i)
$$
of lengths \(s-\Delta\) and \(sk-\Delta\). Their sum is the same, because \(4\Delta=s\). Only disjoint pairs of the same orientation family (F,H or R,G) are compared; a short forward with a long reverse generally does not meet (1).

As before take the first L F records. If one coordinate is constant, descend. Otherwise fix an opposite pair of diagonal values and compare with H records starting at slots L through 2L−1, disjoint from the left block. Each must be crossed. If they all give one value, descend on L slots. If both occur, fix one of each. With \(R_0=2L+k\), all short F records in slots ≥R_0 are then diagonal and define binary states s_i. Use the first L of them as new anchors; if their values are constant, descend. If both appear, every long forward record H_i after these anchors must be crossed, giving
$$
                              s_{i+k}\ne s_i.                \tag{2}
$$

Now use a second anchor interval of L short reverse records R_i starting at \(R_0+L\). If this family has no two pairs differing in both coordinates, one coordinate is constant over L consecutive slots (the A-track coordinates are shifted by one). Otherwise it includes a pair of opposite values in the two-by-two grid of actual labels. There are two cases.

* If the two opposite values are the crossed pair, every later disjoint G_i is diagonal. In binary states this gives \(s_{i+k}=s_i\), contradicting (2).
* If they are the two diagonal values, the reverse anchor also includes a crossed value. Indeed \(R_i=(A_{i+1},B_i)\) is diagonal precisely when the consecutive states s_{i+1},s_i agree. Having both diagonal values within the consecutive anchor forces a state transition somewhere between them, giving a crossed value. The two diagonal anchors force every disjoint G_i into the crossed set; the additional crossed anchor eliminates one of those two values. Thus the G_i are all the same pair, and their B-coordinate is constant over L slots.

For the working long records take \(i=R_0+2L+1,\ldots,R_0+3L\). They are disjoint from both short anchor intervals; their last needed index is \(R_0+3L+k=5L+2k<T\). In either case the claimed descent (or an already forbidden dyadic cycle) follows. It was not necessary to assign a common price to alternative tree paths: the argument uses exactly the two distinct immediate-child conditions from §1.

## 4. Explicit exponential caps

These local descents can be iterated because the conclusion retains a **consecutive** interval in the original slot coordinate. Other tracks continue to have their original actual common ancestors on that same interval. Each selected descent reduces one chosen height by one; incomparability is preserved. If one common ancestor reaches height zero, it cannot be common to two distinct path leaves.

### Odd lowest-common-ancestor height, or actual period two

Let h be the height of the lowest common ancestor of *all* sites of a sphere path, so h≤r (with a nontrivial path h≥1). For odd h and a sufficiently long path, Pass 692's [periodic ancestor theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/fd67f5d7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-692.md#1-the-periodic-ancestor-theorem-any-radius) applies to that ancestor as root: with D_0 the least dyadic >2h, the two shifts D_0−2h,2D_0−2h have gcd two. Once the path has at least their sum minus two sites (at most 8h), its immediate-child names at height h−1 are constant on each parity class. The name string is nonconstant by lowestness of the common ancestor. Hence there are exactly two distinct incomparable initial names, alternating. For h=1 the repeated height-zero names themselves are impossible. For h≥3 odd, apply §2 with s=2. This also applies at an even h if the child string is actually nonconstant two-periodic.

For clarity one can use a height-sum recurrence independent of the initial radius. If H is the current sum of the two heights, choose D/2 to be the least power of two at least H+2. Then m≤H+3. Define integer thresholds
$$
                  T_1=2,\qquad
                  T_H=4T_{H-1}+2(H+3)\quad(H\ge2).
$$
If the paired path has at least T_H slots, the half-period lemma with L=T_{H-1} descends an ancestor, and induction at H−1 gives a contradiction. A zero-height track on at least two slots supplies the base contradiction, including whenever descent produces height zero before the sum reaches one. Direct summation of this recurrence gives \(T_H\le2\cdot4^H\). Initially H=2h−2, and the path was paired after dropping at most one terminal site. We obtain the explicit bound
$$
         \boxed{|P|\le\max\{8h,\ 4^{\,2h-1}+1\}}              \tag{3}
$$
when the lowest common ancestor height h is odd, or whenever the initial nonconstant child string is two-periodic. The bound also follows directly from the two-track hypothesis without requiring an ambient minimum. This replaces exp(O(r³)) by exp(O(r)) for that class of sphere paths, with an actual recurrence and numerical base rather than an unevaluated height exponent.

### Actual four-period child string with at least three incomparable names

Suppose the top child names are constant on each residue class modulo four, and at least three of those classes have distinct names. This is one of the genuine cases from the ancestor shift for h≡2 mod4. The conclusion works whenever such a four-period coloring has been established, even at another h. Choose three residues with distinct names. Rotate the start by at most three positions so the selected residues are 0,1,2 modulo four; discard the incomplete last slot. The three disjoint ancestor subtrees have heights at most r.

Track those three heights as they descend. If the opposite tracks 0,2 have equal height parity, their height sum H is even, so §2 applies at s=4, Δ=2. Otherwise one of the adjacent pairs 0,1 or 1,2 has opposite height parity. Its sum H is odd, so §3 applies at s=4, Δ=1. These cases exhaust every parity assignment because if both adjacent pairs have equal parity then all three tracks do. The necessary incomparability is preserved because the three initial names are distinct children of one common ancestor.

Thus at every iteration at least one track descends on an interval of consecutive complete four-slots. The other tracks still have their inherited common ancestors there. The sum of the three heights decreases, and no zero-height track can occur on two distinct slots.

For an explicit uniform threshold, take a dyadic D minimal subject to the respective lower bound in §§2–3. Since H≤2r, the m or k of the chosen lemma is at most 2r+4. Both descents apply on T≥5L+4r+9 slots. Define \(Q_0=2,\ Q_j=5Q_{j-1}+4r+9\), so \(Q_j\le(r+5)5^j\). At most 3r descents can occur before some track has height zero. Consequently the three-track case gives the conservative explicit cap
$$
                      \boxed{|P|\le 4(r+5)5^{3r}+8.}          \tag{4}
$$
The additive eight allows the initial rotation and incomplete terminal slot. In particular the shape of the bound again is exp(O(r)), independently of all degrees and of the number of unused branches.

The four-period case with just two distinct ancestors arranged in nonalternating positions is not covered by this three-track argument. If they alternate, it is the preceding two-period case. A period larger than four also need not contain a pair whose compatible heights can be descended through all levels. We make no claim that it does.

## 5. Why this is a new radial tool and present limits

The existing [Mabel radius_height theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/4f1a319211d98f46e67c367a7af6d2ab3ade29e9/Research/Erdos64/work/astra63/radius_height.md#1-the-result) gives a general exp(Cr³) path cap via weighted blanking, tuple profiles, protected walks and charge to arm shortening. The improvement here uses elementary local cycle comparisons and **fixed track coordinates**; no tuple sampling theorem, density bound, path packing theorem or minimum comparison is needed. It specifically shows that a slow enough outer-layer path with these ancestry patterns cannot hide indefinitely within a collection of branching trees: on a substantial consecutive subpath at least one actual branching height must drop, at a fixed multiplicative cost per descent. The two orientation choices, particularly the adjacent-index equality in §2, matter: using only one power shift would allow consistent alternating states and would not imply consecutive constancy.

Nevertheless these apply to simple paths confined to an exact sphere, not arbitrary paths moving in and out of the sphere or entire metric balls. They strengthen a graph-theoretic precursor for a radius-floor proof; the exponential constants are still far too large to decide radius six by themselves. The unresolved nonalternating even-height patterns and the interplay between same-layer paths and the minimum-degree constraints remain essential. The radius-six residual cases are not closed and no new numerical lower radius, vertex ceiling or other unrestricted conclusion is claimed.

The deterministic [checker](check_pass_751.js) and [receipt](check_pass_751.txt) exercise 8,000 half-period and 4,000 quarter-period synthetic track instances, 2,350 constant-subblock outcomes, and reconstruct 9,650 actual simple dyadic cycles in synthetic rooted trees with physical spine vertices when a crossing fails. The controls include coherent repeated binary and crossed patterns; they do not enumerate possible dyadic-free graphs by order and do not replace the exact combinatorial descent proofs. Collaborator branches were unchanged at the 11:30 UTC check.