# Pass 717 — a missing terminal interval forces a remote induced exchange cycle

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 716](Pass-716.md) proved that a genuine exterior receiver block must omit an entire interval of terminal lengths, and that a large receiver cycle exists somewhere in a bounded family of exterior blocks. Here we synchronize the missing interval with a physical cycle in the **same gap-bearing block**. In fact it is an **induced (chordless) exchange cycle**, and it has a genuine third arm containing the fixed interval of the original geodesic chain. It must carry a constant fraction of its vertices to the remote collar or farther. A further elementary square/octagon calculation forces distinct actual off-cycle neighbors. These are new receiver constraints, not a contradiction or an unrestricted exponential growth rate.

## 1. Elementary induced-cycle exchange theorem for actual simple paths

This first statement is ordinary graph theory, independent of minimum-counterexample assumptions.

**Theorem.** Let G be any finite simple graph, and s,t fixed distinct connected terminals. If \(a<b\) are consecutive attained lengths of simple s,t paths (no attained lengths strictly between them), then G has an actual chordless cycle of length at least
$$
                                b-a+2.                         \tag{1}
$$
More strongly, for any two such paths there is a finite walk through actual simple s,t paths between them in which each move replaces a single subpath by an internally disjoint alternative, and the union of those two subpaths is a chordless cycle. No moves use additional copies of vertices. Consequently if every induced cycle of G has length at most L, the largest successive terminal price gap is at most L−2. When only one price is attained there is no gap to bound.

First connect two arbitrary actual paths P and S by simple ear exchanges, without the chordless requirement. Orient both from s to t. Maintain a current path agreeing with an initial segment of target S. At their first divergence x, follow S until its first subsequent vertex y on the current path; it exists at least at t. Since S is simple and the whole earlier prefix already agrees, y cannot lie on the matched prefix. Thus y lies after x on the current path. The new x,y route from S has no internal vertex on the current path by first-hit choice. Substitute it for the corresponding current segment. The new path is simple and agrees with a strictly longer initial segment of S. Iteration terminates. Every actual change uses a genuine pair of internally disjoint routes with distinct ends. Their union is a simple cycle.

Next refine any such exchange whose cycle has a chord. Denote the two alternatives from x to y by P_0,P_1; their open vertices are disjoint, and are disjoint from the fixed preceding and following context of the terminal path. If a chord joins two vertices on P_0, create intermediate route P' by replacing that P_0 subarc with the chord; P_0→P' and P'→P_1 are exchanges on strictly smaller cycles. More precisely for the first change factor the subarc-versus-chord exchange and retain its unchanged prefix and suffix within P_0. For the second the open vertices of P' and P_1 still are disjoint. If the chord lies within P_1, use the reflected argument. This includes a chord incident to a shared end, or between both ends if not itself a cycle edge. If it joins strict interior vertices u of P_0 and w of P_1, use the route formed by the P_0 prefix to u, chord uw, and P_1 suffix from w. It is simple. The two changes from P_0 to this route and from this route to P_1 have exchange cycles strictly shorter than the original (each omits the opposite pair of nonempty arc pieces, adding only the single chord). Factor those two exchanges in turn. Induct on the genuine cycle length to obtain chordless exchanges throughout. Only original vertices of the exchange cycle and real chords are used at every stage, so no step hits the fixed external context. Chordlessness is in G, not relative to an artificial deletion of chords.

Now start below the specified gap and finish above it, using actual paths of lengths a and b. In the chordless-exchange walk some step goes from a path of length ≤a to one of length ≥b, since no intermediate integer is attained. The difference of its two replacing arcs is at least \(b-a\), and each arc has at least one edge; their actual induced cycle length is their sum, at least \(b-a+2\). This proves (1) and the stronger reconfiguration statement. The argument does not require monotonicity of lengths throughout the walk.

This yields a general obstruction to reconfiguring terminal paths by only short cycle switches. It does **not** say that an arbitrary cycle-space basis can be used to reconfigure simple paths, nor does it make the path lengths consecutive. The induction exhibits actual simple intermediate paths, which is the missing condition in a cycle-space-only approach.

## 2. Put the missing receiver interval and its induced cycle in one physical block

Use the genuine one-defect minimum H and true chain Q with exterior K and menu \([A_Q,B_Q]\) of Passes 714–716. Its width \(W_Q=B_Q-A_Q\) is \(\Omega(R^{1-\epsilon})\) in a near-linear B_R with \(m\le K_0R^{1+\epsilon}\), \(0<\epsilon<\delta/32\). Pass 716 supplied a particular actual exterior constituent block X, a fixed choice of all other exterior passages of total cost f, and a dyadic D with the forbidden interval
$$
                      [D-f-B_Q,\ D-f-A_Q]                      \tag{2}
$$
strictly between two consecutive attained terminal prices of X. Every integer in (2) is missing. This was proved by a genuine monotone walk in the independent exterior menus, not by approximating them by their hulls.

Apply §1 inside X, connecting actual terminal paths at the two sides of the interval (or the consecutive prices already identified). Along the induced-exchange walk inside X, take the first passage from a price below (2) to one above it. Write the corresponding current and next physical paths as a common prefix, alternative arcs P_- and P_+ between genuine sites x,y, and a common suffix. The open arc interiors are disjoint and avoid the fixed parts. Set \(a=|E(P_-)|,\ b=|E(P_+)|\). If F includes f and the lengths of the shared prefix and suffix, the forced arithmetic is
$$
                       a+F+B_Q<D<b+F+A_Q .
$$
Hence
$$
                   \boxed{b-a\ge W_Q+2.}                       \tag{3}
$$
Their union is the actual induced exchange cycle \(C_*=P_-\cup P_+\) in X, so
$$
                           \boxed{|C_*|\ge W_Q+4
                                            \ge c R^{1-\epsilon}.}    \tag{4}
$$
It is **also chordless in H itself**. A nonbridge block contains all edges with both ends in its vertices (a chord could not lie in a different block). The actual receiver K retains the whole graph induced on the non-open vertices of Q; Q has no s,t edge because it is a long ambient geodesic chain. Thus a chord in H between vertices of \(C_*\) would be a chord in X, contrary to the chosen exchange. This is a genuine induced receiver cycle, not merely a block with large circumference and an unrelated missing interval. It lies in precisely the block where the missing interval occurs, though its length need only be of the order of that interval and not necessarily the linear-in-R length of the other large cycle of Pass 716.

There is also a physical theta configuration. The third x,y arm goes backwards along the shared prefix to the first port of X, follows all the fixed exterior passages and the chosen passage through Q, and returns backwards along the shared suffix from the other port to y. Each such route is simple. Its open part is private from both replacing arcs, since both terminal paths through X had the same fixed parts, and all other ring blocks and Q have private interiors. Every integer in
$$
                            [F+A_Q,F+B_Q]
$$
is attained by this third-arm family; the open region where its length varies is the actual original Q. Joining either replacing arc to it produces real simple cycles lying on the **opposite sides of the same dyadic D** by the displayed strict inequalities. The cycle \(a+b\) is the induced exchange cycle. No one of these constructions is a forbidden dyadic yet; they identify exactly what a further local argument would have to align.

If two paths' prices lie across (2), any sequence of induced-cycle exchanges connecting them must use such a long move at least once. In particular the low- and high-price paths lie in different components of the reconfiguration graph in which only switches on cycles of length at most \(W_Q+3\) are allowed. An extra terminal path of an intermediate price would settle the forbidden interval, and any argument based solely on these short switches cannot reach from one side to the other.

## 3. The same gap-bearing induced cycle has a substantial remote fraction

We can apply the physical cycle-portion argument of Pass 716 to \(C_*\), with its actual (possibly smaller) length scale. Fix a \(\theta\) satisfying
$$
                  2\epsilon<\theta\delta,\qquad
                       2\epsilon<\theta<1-2\epsilon
$$
(e.g. \(\theta=1/2\) for our parameter choices). Put \(w=\lfloor R^\theta\rfloor\), and choose a real cut depth \(j\in[R-w,R-\lceil w/2\rceil]\) such that both that cut and the one at its next depth have actual edge count at most \(C m/w\). This is possible by averaging their sum over a slightly shortened interval; edge minimality bounds the actual cut counts by three times their incident sphere sizes, each actual layer counted a fixed number of times, and both cuts have their spheres within B_R. Let \(G_j=H[B_j(v)]\).

For large R, Q is entirely in G_j but has no exterior return in it by Pass 714's actual activation wall \(U>R-O(R^{2\epsilon})\). Mark its two real ends, along with all actual boundary sites, the root and the original low site. The true block/site decomposition of G_j makes the same special blocks and full-star clean chains as in Pass 716. Because Q's ends are marked and it has no exterior return in this ball, no retained clean chain straddles Q's original interior and its exterior. The induced receiver cycle C_* stays in the genuine exterior K, so every chain that it traverses is disjoint from the open Q.

Let \(\ell_*=|C_*|\ge cR^{1-\epsilon}\). It cannot lie wholly in G_j (or in \(B_{j+1}\)): it would be a simple cycle in one actual 2-connected subgraph, with all-scale maximum path estimate \(O(m/w^\delta)=o(R^{1-\epsilon})\), using the low cutoff at either j or j+1. In particular split it into its inside path visits to G_j. Special block visits, including any one-block chains, have total length \(O(m/w^\delta)=o(\ell_*)\), by the genuine boundary contact count \(O(m/w)\), the number of cut excursions, and the all-scale path theorem on the real ball. Every other visit completely traverses a full-star clean multi-block chain (the cycle has an outside site and cannot repeat an end). The corresponding chains are disjoint in their open parts; their total circumference error by all-scale path packing is also \(O(m/w^\delta)=o(\ell_*)\). Use linear omission on their actual menus, as in Pass 716. Their best signed intervals add independently on the same exchange cycle, while its frozen outside and special price is paid once. If F_out is the number of C_* edges not wholly within G_j, dyadic avoidance gives
$$
                 F_{\rm out}+o(\ell_*)\ge
                       c(\ell_*-F_{\rm out})-o(\ell_*) .
$$
Thus for large R,
$$
                \boxed{|V(C_*)\setminus B_j(v)|
                              \ge c'\ell_*\ge c''R^{1-\epsilon}.}    \tag{5}
$$
Exactly as in Pass 716, the outside vertices count at least half its outside-edge count. The same argument holds at j+1 because of the simultaneous low cut choice. This is the remote fraction for the **gap witness itself**, not a separately identified cycle. It shows that one of its two physically reconfiguring arcs carries substantial remote travel (or both do); it does not determine which.

In particular either \(C_*\) has \(\Omega(R^{1-\epsilon})\) actual sites beyond B_R, or the last w ordinary root layers within B_R contain that many vertices of C_*. In the second case one actual sphere has order \(\Omega(R^{1-\epsilon-\theta})\), which dominates the near-linear ball's mean \(O(R^\epsilon)\) since \(\theta<1-2\epsilon\). This is a receiver-gap-specific outer growth or exposure alternative. It says nothing about every sphere at this scale, and does not yet give large enough incremental volume to force exponential growth.

## 4. Outside-neighbor cost of a long induced receiver cycle

The chordless property gives a simple further genuine vertex cost using just the forbidden lengths 4 and 8. The following fact holds for any actual induced cycle C of length L≥8 in H, where all but at most one cycle vertex have degree at least three.

At each ordinary cycle vertex u choose one actual off-cycle neighbor \(a_u\). Such a neighbor exists precisely because there are no chords and u has exactly two neighbors on C itself. Ignore the possible original bivalent vertex; it affects only O(1) of the length-two arcs considered below. For a forward arc \(u_0u_1u_2\) of length two around C, its two selected outside neighbors \(a_{u_0},a_{u_2}\) are distinct: if equal, that real neighbor and the two cycle edges close a 4-cycle. Associate the unordered pair of distinct outside neighbors to the length-two arc. If two disjoint length-two arcs have the same unordered outside neighbor pair, their four real attachment edges together with the two arcs form a simple cycle of length eight. Their two outside labels are distinct, both outside the entire C, and the arcs share no sites. Reversing the orientation of one arc as needed uses the same real edges. This is forbidden.

Consequently the arcs with one fixed unordered pair must be mutually intersecting. On a real cyclic order of length L≥8, any fixed arc of length two intersects only the arcs starting within cyclic distance two of its start (including itself), at most five. Therefore if h is the number of distinct chosen off-cycle vertices,
$$
                    L-O(1)\le5\binom h2
                  \quad\Longrightarrow\quad
                        \boxed{h\ge c\sqrt L.}                 \tag{6}
$$
This counts actual distinct outside vertices even when high-degree neighbors receive many attachments. It does not assert that they are all adjacent to just one cycle site. It is not based on a bounded maximum degree or on treating hubs as separate copies.

There is a local remote version on \(C_*\). Simultaneously choose the low cuts j and j+1 as in §3, and use the remote fraction (5) with j+1. At least \(c\ell_*\) vertices of \(C_*\) lie at true depth ≥j+2. Their maximal runs along the cycle have at most \(h_H(j+1)\) components unless the whole cycle is outside (then take one cyclic run), since transitions cross the actual j+1 cut. Hence at least \(c\ell_*-O(h_H(j+1)+1)=\Omega(\ell_*)\) length-two arcs lie wholly in that depth range. The inequality uses \(h_H(j+1)\le Cm/w=o(\ell_*)\) from the chosen parameters; the one possible defect loses only O(1) arcs. All chosen off-cycle neighbors of these arc ends lie at depth≥j+1, by real edge depth Lipschitz. Apply the same unordered-pair count just to those arcs. It requires at least
$$
             \boxed{c\sqrt{\ell_*}\ge c'R^{(1-\epsilon)/2}}
                                                               \tag{7}
$$
distinct actual vertices **outside \(B_j(v)\) and outside the induced exchange cycle**. They are fresh relative to the counted cycle, though they may lie in the last margin of the original ball. This does not automatically yield a linear expansion factor. It gives one genuine off-cycle growth obligation whose cost survives high hubs, and suggests seeking much stronger simultaneous constraints from all forbidden dyadic lengths, not only 4 and 8. We have not proved that the simple pair-counting bound can be improved to linear.

## 5. Controls and frontier

[Deterministic controls](check_pass_717.js), [receipt](check_pass_717.txt) check actual simple path exchange sequences, recursive chord-factorization, induced exchange cycles, real missing-price crossings and privacy of the third physical theta arm. Arithmetic controls verify the cycle-length inequality and feasible near-full collar exponent. Generic graphs may contain dyadic cycles and are not counterexamples. The induced exchange theorem and the outside-pair counting argument are written elementary proofs; the same receiver localization still uses the existing all-scale, signed, and linear-omission estimates, not a Lean proof.

The next target is to use all the forbidden powers simultaneously on the **same physical induced exchange cycle** and the actual neighbors/ears outside it, or to force the third-arm interval in its theta to enter the gap through a different genuine path choice. The receiver missing interval has now been synchronized with a large chordless exchange cycle and a physical third arm, rather than merely a large block. No numerical floor, unrestricted ceiling, fixed-layer exponential theorem or solution has been achieved. Ordinary radius≥6, five p5 joint arrangements remain open.
