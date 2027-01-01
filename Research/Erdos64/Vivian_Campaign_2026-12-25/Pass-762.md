# Pass 762 — Two-ended four-edge escape in a marked graph

1 January 2027 UTC. **Open.** [Pass 759](Pass-759.md) proved a four-edge extension off any full-star geodesic endpoint. [Pass 761](Pass-761.md) used it at the distant endpoint of a shortest contact route to get power-price seeds through P12-free components. Here we prove the complementary **marked-start escape theorem**. A contact mark may have only two original internal neighbors, but forbidding a two-edge path between different marks compensates for the missing third incidence.

Let F be a simple graph without C4 or C8. Let M be a nonempty set of marks. Marked vertices have degree at least two and all other vertices degree at least three. No simple path of exactly two edges joins distinct marks. Let \(Q=(p_0,p_1,\ldots,p_d)\) be a shortest path from M to \(p_d=x\), with \(p_0=s\in M\) and \(d\ge4\). In particular the distance of \(p_i\) from M is exactly i.

## 1. A four-edge escape from the low-degree marked start

**Theorem.** Every component of \(F-V(Q)\) adjacent to s contains a simple four-edge path beginning at s, otherwise wholly inside that component.

Here degree assumptions are internal to F, not counts of exterior labels. A mark s has at least two neighbors, and its only possible neighbor on the geodesic is \(p_1\), so at least one off-Q component exists.

**Proof.** Fix an adjacent component C and suppose no four-edge escape into it exists. Let \(A=N_C(s)\). As in Pass 759 §1, for each \(a\in A\) there is no three-edge path starting a within C. Hence C is a rooted bouquet about a, consisting of isolated triangular petals, single leaves, and depth-two branches. Any vertex at distance j from s via C has Q contact indices at most j+1, by geodesicity. In particular C is within three steps of s.

If two distinct members a,b of A exist, their distance in C is at most two. Distance two makes a square through s, so they must be adjacent; A is a clique, at most two by the square exclusion. Then C is a double star attached at that edge, exactly as proved in Pass 759. Neither a nor b can be marked: either would give a two-edge path between itself and s through the other. A leaf c attached to either also cannot be marked, by the two-edge path from s through its branch center. Thus the two-star proof of Pass 759 applies without change: each leaf must see \(p_2,p_3\) (it cannot see \(p_1\), square through s and branch center), so at most one leaf exists. Neither center a,b can see \(p_1\) (square across their edge and s) nor \(p_2\) (square across s and \(p_1\)). Each needs its own leaf to be full. Contradiction.

Now suppose \(A=\{a\}\). Every a-neighbor b in C is nonmarked, because \(s,a,b\) is an actual two-edge path. Its only possible Q neighbors are \(p_2,p_3\) (contact \(p_1\) would make a square through s and a). Thus a leaf b sees both, and a triangular petal is impossible: the two full-degree petal sites would need different labels \(p_2,p_3\) by the square test with common neighbor a, but their mutual edge and those consecutive Q labels form a square.

There might be a depth-two branch from a, containing a leaf c at distance three from s. **Such a c cannot be marked.** If it were, its internal degree one in C would require at least one Q-neighbor. A marked vertex can see only \(p_0,p_1\) on Q since \(d_F(p_i,M)=i\); \(p_0\) is excluded by uniqueness of a and \(p_1\) would give the forbidden two-edge path \(s,p_1,c\) between distinct marks. Hence c is nonmarked and full. Its Q contacts are among \(p_1,p_2,p_3,p_4\); \(p_4\) closes a physical octagon with the three-edge route from s and the geodesic tail. The pair \(p_1,p_3\) gives a square. It must therefore see \(p_2\) and one of \(p_1,p_3\). Two leaf children of the same branch center b would share \(p_2\) and b, impossible. The full b, with one child, then needs a Q-neighbor \(p_2\) or \(p_3\), either of which gives a square with c using adjacent Q labels, as in Pass 759. So there are no depth-two branches.

C now consists of a with at most one leaf b: two leaves would have the same two Q contacts. If a is nonmarked, the only remaining Q contact beside s is \(p_1\); if a sees \(p_1\) and has a leaf, that leaf sees \(p_2\), giving a square. Thus a cannot be full. If a is marked, it cannot see \(p_1\), because \(s,p_1,a\) would join marks by two edges. To reach even degree two, a must have the single leaf b. But b sees \(p_3\), and the route \(a,b,p_3\) gives distance at most two from M to \(p_3\), contradicting its exact shortest-path level three. This eliminates the last marked exception. □

The shortest-from-M hypothesis, not just shortest-from-s, is essential for this final level test. No degree upper bound, size bound or external radius theorem is used.

## 2. Escapes from both ends simultaneously

The other endpoint x has distance d from M, so every vertex within three steps of x is nonmarked for \(d\ge4\). The Pass 759 full-star theorem supplies an actual four-edge extension of Q from x. The new theorem supplies one from s; both miss Q away from their starting points.

If the two new paths are disjoint, their union with Q is a simple physical path of \(d+8\) edges, hence \(d+9\) sites.

If they meet, choose a common site minimizing the sum of distances along the two extension paths. Their prefixes to that site are internally disjoint and disjoint from Q except at their starts. They give a genuine alternative s,x route of length \(L\le8\), and geodesicity gives \(L\ge d\). Together with Q they form an actual simple cycle of length \(d+L\), between \(2d\) and \(d+8\). In particular:
* For \(d\ge9\) the meeting alternative is impossible, by the shortest-path inequality alone.
* For \(d=8\) it requires \(L=8\) and makes a cycle of length 16. Thus if F is also C16-free, the paths are disjoint already for \(d\ge8\).

The new theorem is not a claim that a meeting at a smaller d always produces a dyadic; its length is an explicit small interval and still needs an exact capture argument.

## 3. Contact-distance consequences at arbitrary fixed path scale

Return to a full-star induced region U of an ordinary dyadic-free G and its actual boundary S. In a connected component C let M be the sites seeing S. If a site sees two S labels, a private proper power-price-two path is available. Otherwise every mark has internal degree at least two and every nonmark internal degree at least three. If distinct marks are joined by a two-edge path, append their boundary incidences to get a proper power-price-four path (same boundary label instead closes a physical square, impossible). In the remaining case the hypotheses of §1 hold in C, including C16 exclusion.

Assume M is nonempty, as in the compact-component arguments. If C is P_k-free, the two-ended result for any site of distance \(d\ge8\) from M supplies \(P_{d+9}\). Necessarily
\[
  \boxed{\operatorname{dist}_C(x,M)\le\max(7,k-10).}
\]
Equivalently, any component without such a price-two or price-four contact and with a site eight or more steps from the served set has a physical simple path of at least \(d+9\) sites.

For \(k=16,17\) this is a radius-seven contact-distance ceiling without a graph-order or degree assumption. For larger k the saving is two layers over the simple one-ended bound obtained by appending four edges at the full endpoint and at most two at the marked start.

If a free-center radius-(k−9) exclusion theorem is available with \(k\ge17\) (and radius eight for k=17), merging actual S labels would then give the exact compact-component power seed as in Pass 759. The current unconditional radius-five exclusion is not enough for that implication; even the radius-six case remains unfinished. Thus no price seed through P16/P17 or radius-seven exclusion is claimed on that basis. The immediate target is the meeting branch for \(4\le d\le7\), particularly the explicit small cycle and its two genuine outside paths, where the known radius-five theorem may still be sufficient. The two-ended escape theorem applies directly even when the marks are not produced by boundary incidences.

## 4. Controls

[Control](check_pass_762.js), [receipt](check_pass_762.txt). The local rooted template checks extend the self-authored controls of Pass 759 to all compatible mark masks, weakened degree at marks, actual two-edge mark refusals, all tail contacts allowed by distance, and the shortest-from-all-marks test. No compact marked pocket survives. These finite checks supplement the written proof, not a finite bound on possible graph order. No Lean certificate or full Erdős–Gyárfás proof is claimed. Native Dot only.
