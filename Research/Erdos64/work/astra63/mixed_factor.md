# Disjoint triangles and pentagons with no seam between triangles

29 December 2026 UTC. Written finite proof, with local enumerations reproducible independently. The cubic conclusion was already proved on 27 December in [independent repeats](independent_repeats.md) at 72964ab0. This alternative proof restricts the fused turns on the path, which is useful for [protecting the defects](mixed_factor_holes.md). It also removes the extra restrictions in [Vivian 435](https://github.com/EvanDashRust/Conjecture-Killers/blob/8c0f3c76/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-435.md) and includes [the pentagon theorem](pentagon_factor.md). In particular the [mixed quotient triangles](https://github.com/EvanDashRust/Conjecture-Killers/blob/8c0f3c76/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-435-Addendum.md) are allowed, as are parallel seams. No size threshold or order comparison is used. The [two-defect extension](mixed_factor_holes.md) below needs only a subcubic graph with at most two bivalent vertices.

**Theorem.** Let a nonempty finite simple cubic graph have a spanning factor of cycles of lengths three and five. Suppose no two of the designated triangles are joined by an edge. The graph has a simple cycle of length \(4,8,16,\ldots\).

The proof works in any cubic subgraph with these properties even when the surrounding graph has other edges. An arbitrary spanning factor need not satisfy these restrictions.

## The path selection change for a simple quotient

There is a short proof when the quotient on the factor has no parallel edges. In the path optimization of Vivian 435 add the condition that every bad internal turn has an incoming pentagon-pentagon edge. Orient the path for this rule. The only unresolved case of Section 3 there has an **alternating** suffix with a bad turn strictly inside it. That is impossible. The rotation in Section 4 removes one bad turn in a pure pentagon tail without changing any earlier bad incoming edge. The two bad extensions tested afterwards already have a pentagon predecessor. All other extensions tested are good. Thus this one change suffices, without any condition on triangles in the quotient.

Here is a complete proof also treating parallel edges. It uses a slightly stronger directional rule.

## Real pieces and their prices

Suppose there is no physical dyadic cycle. Call the edges outside the factor seams. There is no seam within a pentagon since a diagonal and the complementary three-edge arc give four. Simplicity excludes such a seam within a triangle. A pair of seams between two pentagons gives four or eight, by the two independent arc choices. For two adjacent socket pairs take one edge on each side. For one adjacent and one diagonal take four and two. For two diagonal take three and three.

Parallel seams between a triangle and pentagon must use diagonal sockets of the pentagon, else there is a square. There cannot be three. Two triangles cannot each have such a double pair to a common pentagon. Deleting its fifth socket gives a path on four vertices. Two matching edges of this path must both go between the two diagonal pairs. The two three-edge excursions via the triangles and the matching give eight.

Group each such double pair as follows. Retain each remaining triangle T and pentagon P as a site. Write U for a grouped pair on the following physical sites, with the indicated internal seams:
\[
                (0,1,2,3,4),\qquad (5,6,7),\qquad 05,\ 26 .
\]
Its four remaining sockets are \(c=1,\ l=3,\ r=4,\ z=7\). Only z is triangular. Retain all other seams as distinct edges of a loopless multigraph Q on T, P and U. No seam joins two triangular sockets. A simple circuit in Q may be a pair of parallel edges. It lifts to a simple physical cycle at **every** independent choice of a simple passage through each visited site between the prescribed sockets. No passage is requested twice at any one site.

Charge one seam in each turn price. Use the following types and exact sets. A turn at P is good at adjacent sockets (A), bad at diagonal sockets (D). All T turns are good. We specify the permitted internal turns at U separately.

| Type | Turn | Augmented prices | Maximum minus twice minimum |
|---|---|---|---:|
| T | triangle | 2, 3 | −1 |
| A | good P | 2, 5 | 1 |
| D | bad P | 3, 4 | −2 |
| F | c with l or r | 3, 4, 6, 7, 8 | 2 |
| G | l with r | 2, 5, 6, 7 | 3 |
| H | z with c | 4, 5, 7, 8 | 0 |
| J | z with l or r | 4, 5, 6, 7, 8 | 0 |

The U rows follow by enumerating simple paths in the displayed eight-site graph. In particular each T paired with any U row hits a power, as does D with any U row. Thus a T has distinct neighbors and the two good exits at a P cannot go to one neighbor, since these exits are diagonal to each other. A good exit from P may still go to its predecessor via a second seam. We allow this until it has been excluded.

## Arithmetic on one circuit

Use \(t,a,q,f,g,b,j\) for counts of T,A,D,F,G,H,J respectively, h for their total, \(k=h+b+j\), and w for the number of seams of the circuit with two pentagonal sockets (including in U). Counting triangular sockets gives
\[
          w=a+q+f+g-t\ge0,\qquad w\equiv k\pmod 2 .
\]
Put \(S=w+f+2g\). The minimum L and maximum R of the price sum satisfy
\[
                  L=2k+f+q,\qquad R-2L=S-3q.               \tag{1}
\]
For \(t+q\ge2\) the sum fills \([L,R]\). Two unit changes supply width two and all gaps are at most three. If a full interval misses, the power E strictly preceding L satisfies
\[
                  1\le L-E,\qquad 2(L-E)<3q-S .            \tag{2}
\]
All the minima here are at least four.

* For \(q=1\) in a circuit containing T or U, a miss requires \(w=f=g=0\) and \(L-1=2k\) a power. With no T, D with any F,H,J already gives a full interval. If only G occurs among U types, D and one G give the full interval except \(L+2\). Adding A or G leaves at most this same offset as a hole, and that price is odd. Now \(S\ge2\), sufficient. In all the full cases use (2).
* For \(q=2,\ w\ge1\), a miss requires
\[
                   w=f=1,\qquad g=0,\qquad
                           k+1\text{ a power of two}.       \tag{3}
\]
Indeed for f even, L is even so (2) needs \(S\le1\). Hence \(f=g=0,\ w=1\) and k odd. Then \(L=2k+2\) is divisible by four with \(k\ge3\), impossible. For f odd, (2) needs \(S\le3,\ L-E=1\). Thus \(f=1,\ g=0\), and \(2k+2\) is a power. This forces k odd and \(w=1\).
* For \(q=0\) with at most one G or H in all, a miss can only have one of these multisets:
  1. Only A turns, or one T and otherwise A.
  2. One H and otherwise A.
  3. Exactly G,T,A, one each.

  Two T suffice, as does any J. The pairs F,F and F with T or H give a full interval. With one F and otherwise A and possibly a single G the only possible hole is \(L+2\), which is odd. With H and T there is a full interval. With one G and otherwise A the possible holes are \(L+1,L+2\). Here \(L+1\) is odd and if \(L+2\) is a power, its double is in range since \(R-2L=a+3\ge4\). With G,T and otherwise A only \(L+2\) can be missing and \(R-2L=a+2\). Again \(a\ge2\) suffices, and at \(a=0\) take L itself. The hole checks follow by summing the stated one- or two-site seeds and adding \(\{2,5\}\).
* On pure P circuits use [the elementary tests](pentagon_factor.md#three-local-tests). Two bad turns always hit, and three hit on lengths at least four. Every four-site circuit hits, and one bad turn hits at lengths \(3,4,6,7\). Two all-bad P triangles cannot share a site. If they share an edge use the outer square. Otherwise pair the four sockets of their common pentagon by two disjoint unit arcs after deleting the last socket. Both pairs go between excursions since the old pairs were diagonal, giving one physical cycle of length \(6+4\cdot2+2=16\).

## Choosing an oriented path

Choose a longest oriented simple path \(x_0,\ldots,x_m=v\) in Q with both of these conditions, minimizing the number of bad P turns among ties.

1. At internal U sites use F or J only.
2. Every bad internal P turn has **seven immediately preceding consecutive edges between P sites**. Between consecutive bad turns there must also be at least seven edges between P sites on the path segment joining them.

The second sentence matters when the prescribed seven earlier edges extend past a previous bad turn. We will use both conditions. Requiring only seven *total* P-P edges between bad turns would not provide the incoming edge restriction used below.

The path has at least one edge. At v every unused good exit at T or P, and every exit giving F or J at U, leads to a previous site. Otherwise one can extend. For each such exit take its **pivot** i and the suffix circuit from i along the path to v and back via that edge. Use the term forward turn at i for the closing edge with the next path edge, and backward turn with the previous path edge if present. We keep Q edges distinct even in a two-edge circuit.

If r old bad turns are strictly inside such a suffix, \(q\le r+1\). For \(r\ge2\) the circuit has \(w\ge7(r-1)\), so \(S-3q\ge4r-10\ge-2\), a hit. Thus \(r\le1\). For \(r=1\) an incoming P-P seam is inside the suffix, giving \(w\ge1\). Consequently a suffix with T or U and \(r=1\) must have a bad P pivot and satisfy (3). In particular its only pentagon-pentagon seam goes into that old bad site. Here and in this observation about w, a seam at a pentagonal socket in U is counted as pentagonal.

## U and T terminals

A U terminal always has an exit using F or J whose **outgoing** socket is pentagonal. From c take l or r, from l or r take c, and from z take l or r. For the corresponding suffix a miss with \(r=1\) is impossible, since its required P pivot would give a second pentagon-pentagon seam at closure. With \(r=0\) a bad pivot is likewise impossible by the \(q=1\) test. With \(q=0\) the terminal F or J forces a hit, since only the pivot could be G or H. This also covers a closing parallel seam.

Suppose v is T. Its two other exits have distinct pivots \(i<p\le m-2\). The longer suffix at i has at least four sites. Neither pivot is T. We examine first the case with no old bad turn strictly inside the longer suffix.

* If its pivot is good or U, \(q=0\), forcing just the terminal T with all other sites A. In particular i and p are P. The shorter suffix also needs a good forward turn at p by the \(q=1\) test, since it has a P-P seam. The old turn at p is good as well. Two distinct neighbors of one pentagon socket are diagonal, so the backward turn at p is bad. The middle circuit \(x_i,\ldots,x_p,v,x_i\) has one T, a P-P seam and exactly one bad turn. This hits.
* If the forward turn at i is bad, \(q=1\), so \(w=f=g=0\) and the value \(k_i\) of k on that circuit is a power of two. Every visited U uses J. The later pivot p cannot be U. Indeed the shorter suffix would have no bad turn, requiring exactly G,T,A. The path seam from that G to the intervening A joins two pentagonal sockets, contrary to \(w=0\) on the longer suffix. Thus p is P. The shorter suffix still has \(w=0\) since its new closing seam is P-T. A good forward turn at p would force only one T and otherwise A, requiring a P-P seam. So p has a bad forward turn, with \(k_p\) also a power of two. Both powers are at least four, and \(k_i>k_p\). The middle circuit has \(w=f=g=0\) and
\[
                           k'=k_i-k_p+2\equiv2\pmod4.
\]
Indeed every J internal to a segment contributes its extra unit in k on exactly that segment. There are either one or two bad turns, since i is bad forward. For one the power requirement on \(k'\ge6\) fails. For two the minimum \(2k'+2\equiv6\bmod 8\) misses the preceding power by at least six, contradicting (2).

It remains to consider \(r=1\) on the longer suffix at the T terminal. Then the pivot i is bad forward and (3) holds. The old bad site must be \(s=i+1\), since otherwise two of its required preceding P-P seams are on the suffix. Thus the shorter suffix at p has \(r=0,\ w=0\). As in the second case, p cannot be U since G,T,A needs another pentagon-pentagon seam. It is P with a bad forward turn and \(k_p\ge4\) a power of two. The shorter suffix contains no F, so the unique F is strictly between i and p and \(s<p\).

The middle circuit now has \(w=f=1,\ g=0\), and
\[
                  k'=k_i-k_p+2\equiv1\pmod4,\qquad k'\ge5 ,
\]
because \(k_i+1\) is a power by (3). Its two or three bad turns include i and s. The minimum \(2k'+1+q\) is congruent to five or six modulo eight, with preceding power at least eight. So the shortfall from that power exceeds the allowance in (2), where \(S=2\). This excludes a T terminal.

## A P terminal forces a pure P tail

Let the two good pivots be \(i<p\). They are distinct by the diagonal-pair observation. We have \(p\le m-1\), provisionally allowing a parallel closing edge. On their middle circuit the terminal v has a bad turn.

Suppose the longer suffix at i contains a T or U. A miss with one old bad turn would force a P pivot by (3) and the preceding suffix tests. The closing seam then adds a second P-P edge, impossible. Thus there are no old bad turns strictly inside. Likewise the forward turn at i cannot be a bad P turn by the \(q=1\) test. The possibilities with \(q=0\) are now the following.

1. **One T and otherwise A.** There are no parallel seams within this suffix or from v to another of its sites, since all T-P doubles were grouped and all P-P doubles excluded. If the T lies between i and p inclusive, the middle circuit has that T, at least one P-P seam, and one or two bad turns. Both counts hit. If the T is after p, the shorter suffix has a P-P closing seam, so its forward turn at p is good too. Its good old turn forces a bad backward turn there. The middle circuit is pure P with two bad turns.
2. **G,T,A.** Only i could use G. Then p would be the predecessor T with a second seam to v. These doubles are absent.
3. **One H and otherwise A.** Only i could use H. The middle circuit again uses this forward H turn, has a P-P seam \(x_pv\), and has one or two bad turns, at v and possibly p. Since \(f=0\), either count hits.

This proves the assertion about the pure P tail. In particular \(p\le m-2\).

## The remaining rotation and exits

Write s for the last old bad turn when one exists. We claim \(i\ge s\) then. Otherwise there is just one old bad turn strictly inside the longer suffix and the forward turn at i is good, since two bad turns would hit. If \(p<s\), the same holds at p, so its old good turn forces a bad backward turn, giving a two-bad middle circuit. If \(p>s\) the middle circuit has at least four sites and two or three bad turns. If \(p=s\) its backward turn must be good to avoid two bad turns on that circuit. Rotate to
\[
                x_0,\ldots,x_p,v,x_{m-1},\ldots,x_{p+1}.
\]
This makes the turns at p and v good, leaves the earlier bad turns with the **same preceding seven edges** and separations, and introduces no bad turn or U on the reversed tail. It contradicts the tie-break. Hence the claim.

Now the middle circuit has just the bad turn at v with both pivot turns good, or is an all-bad triangle. In the first case its length test gives \(p-i\ge3\). The old turn at p was good and its backward turn good, so its forward turn is bad. That suffix has one bad turn, giving \(m-p\ge4\). In the second case \(p=i+1\) and the longer suffix has one bad turn. Its length cannot be three, four, six or seven, or five since that would give a four-site shorter suffix. Thus in both cases
\[
                              m-i\ge7 .
\]

Consequently either bad exit at v could extend to an unvisited site. Its preceding seven edges would be pure P-P and would come after the last previous bad turn, if any. Both exits thus reach earlier pivots. A pivot before s would give a suffix with r old bad turns strictly inside, \(r\ge1,\ w\ge7(r-1)+7=7r,\ q\le r+2\). The terminal bad gives \(q\ge2\). By (1) the full interval hits. A suffix at a bad exit containing T or U starts before i, so has at least seven P-P seams and one or two bad turns, also impossible. All four pivots therefore lie in a pure P tail and are distinct. At either bad-exit pivot its forward turn is good to avoid a two-bad suffix. A later pivot than any other pivot was old-good.

For completeness use the diagonal argument of [the pentagon theorem](pentagon_factor.md#the-other-two-exits). After the incoming socket let the exits in order be A', B', C', D', with A', D' the good ones and A' earlier than D', by reflection. Each diagonal pair forces its middle circuit to have both pivot turns good or to be an all-bad triangle. If A',D' are not the exceptional triangle, A' has good forward turn. For A',C' both forward turns are then good, so the later pivot has bad backward turn. This gives two bad turns. Otherwise D' has bad backward turn. The diagonal pair B',D' cannot give another all-bad triangle at v. But its later pivot has bad backward turn, by the preceding fact if D' is later, and by the good forward and old turns if B' is later. This is the last contradiction.

## Checks and scope

The [finite check](check_mixed_factor.py) derives the U table from actual simple paths, verifies the matching and parallel-edge calculations, and tests the arithmetic and endpoint exclusions on finite lists of types. The [receipt](check_mixed_factor.txt) is computational evidence separate from the argument. No formal verification of the mixed theorem is asserted.

Only a designated spanning factor with no seam between two of its triangles is needed. This result leaves open a general factor with seams between triangles and graphs without such a factor or subgraph. In particular the orientation rule supplies no such factor in an arbitrary minimum.
