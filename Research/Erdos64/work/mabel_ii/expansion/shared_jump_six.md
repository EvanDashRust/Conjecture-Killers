# Two disjoint outer spans in the many-label gap

2 January 2027 UTC. The [actual landing theorem](shared_jump_actual.md) and the [signed turn bound](expander_jump_hub.md#3-long-genuine-turns) improve the many-label coefficient at their common scale. A third-label escape from every possible interior test forces a **left** and a **right** occupied subinterval, each at least three gap lengths. At equality their strong real pairs have a specified form.

## 1. Price bound

Use [the proper test](shared_jump_exits.md#1-statement). In particular X is simple, 2-connected and dyadic-free of order \(n\le2N\), z counts sites below degree three in X, U is connected and open, and every proper price across the full true label set is at most a or at least \(b>a\). A high price is attained. The endpoints of a least high path have an actual exterior connection off U of price at most h. Write \(t_0\) for the protected-price scale of that proof. Use also [the signed-distance input](radial_signed_rate.md#1-result) at any of its fixed admissible exponents \(0<\beta<p/(1+p)\), or the earlier weaker rate with its own assumptions.

For every fixed \(\eta>0\) we have
\[
          \boxed{b\le(6/5+\eta)a+
                         O_\eta(t_0+n^{1-\beta}+h).}            \tag{1}
\]
In particular one may take the error of order \(z\ln^2(2n)+n^{1-\beta}+h\) by choosing the protected exponent smaller than \(1-\beta\). Dependence on all the fixed rate inputs is understood.

Suppose there is a sequence with g equal to \(b-a\), growing faster than the entire displayed error scale, and \(b/g\to L<\infty\). Use the actual least high price for b. We prove \(L\ge6\), which suffices since \(L/(L-1)\le6/5\). The same argument imposes the equality restrictions of §4 when \(L=6\).

## 2. The coverage that remains at this scale

Use the real limit jump set S and actual third-label exit set D of [the exit proof](shared_jump_exits.md#2-exits-and-the-full-cover), including \(D\subseteq[1,L-1]\). Use the stabilized collection E of strong **real** pairs of [the actual landing proof](shared_jump_actual.md#2-stabilize-physical-tests-before-choosing-the-pairs), and let K be the projection of E onto the union of its two tip sets. It is closed and its pairs do not interleave strictly. We claim
\[
                   K\cup D=[0,L],\qquad
            y-x\le L-1\quad\big((x,y)\in E\big).               \tag{2}
\]

Indeed on a closed positive-length interval disjoint from K and D, the [bounded physical matching argument](shared_jump_actual.md#4-from-bounded-matchings-to-a-bounded-real-list) applies directly. Its only local hypothesis is that no starting position there belongs to a strong pair. After shrinking the interval it gives a fixed finite list of actual destinations. Some destination remains by full coverage and absence of D. No arbitrarily cheap outside departure to a third label is possible there. This gives a geodesic in the full host after the displayed bounded deletion, and the two real approaches to a single one of the retained destinations give \(g=O(z+n^{1-\beta})\) by the signed-distance estimate. This contradicts the sequence guard. If coverage failed only at an endpoint, the closed sets would miss nearby interior points as well.

If a strong pair has span greater than \(L-1\), [the long-span argument](shared_jump_actual.md#6-controlling-outside-exits-in-the-proper-version) bounds the exits on the selected interior interval by one true extra destination after shrinking. At least one ordinary destination or actual exit label occurs, even if only third exits remain there. The same signed-distance contradiction proves the second assertion.

## 3. A full cover within each outer span

Since \(L\ge3\) by [the augmented cover](shared_jump_exits.md#3-use-one-virtual-orientation-at-a-time), neither endpoint is in D. By (2) there are strong pairs \((0,r)\) and \((s,L)\). We have \(s>0,\ r<L\), so noninterleaving gives \(r\le s\).

There is **no** \(t\in D\cap(r-1,r)\). To verify this in the presence of a limiting tie at zero, take a sufficiently small box about \((0,r)\) in the orientation giving strength. Take two jump sequences in the box with separated starts and physically different destinations. Keep one whose left tip is a strictly positive actual P coordinate, possible at each index since the tips are different. Pass to limits \(u,v\) of its normalized left and right positions, respectively. Choose the box small enough that \(u<t<v\) and
\[
                               0<u+v-t<1 .
\]
It is possible that \(u=0\). Use an actual exit approaching t at cost \(o(g)\). The exit and this jump have disjoint open parts. A meeting would give a prohibited ordinary P shortcut between the t and v tips with limiting separation \(v-t\in(0,1)\). Now start at the exit label, follow the exit to P, go back to the **positive** left tip, take the jump and resume toward the original final label. Neither original label occurs internally, and the retained reverse interval has positive normalized length. The normalized saving tends to \(u+v-t\), impossible. Reflection gives \(D\cap(s,s+1)=\varnothing\).

Every position strictly between 0 and r in K has some strong partner in \([0,r]\), since any exterior partner would interleave \((0,r)\). The two ends are already covered by this same real pair. All remaining interior points belong to D and are in \([1,r-1]\). Hence the compact list
\[
           \big(E\cap [0,r]^2\big)
                  \ \cup\ \{(0,t): t\in D\cap[1,r-1]\}
\]
covers the entire interval \([0,r]\) by tips. It is a sublist of the left augmentation for the whole original P. It therefore satisfies the reversal and three-jump conditions already proved there. In particular no new terminal or order license is needed at r. The [cover lemma](jump_projection.md#1-cover-lemma) gives \(r\ge3\). For \([s,L]\) use the right augmentation, then reflect, obtaining \(L-s\ge3\). As \(r\le s\), this proves (1).

## 4. The borderline geometry

For \(L=6\) necessarily \(r=s=3\). The two restricted lists of §3 satisfy [the equality classification](shared_jump_equality.md#3-the-first-low-target-and-the-forced-constant). In \([0,3]\) the only strong pairs are the diagonal
\[
                              (u,3-u),\qquad 0\le u\le1,
\]
and all of them must be present. Indeed the diagonal is required by either orientation of the classification, and the virtual points have initial coordinate zero and final coordinate at most two. Every star member in either classification would interleave a diagonal chord. Thus none of those members can be strong, so the only possible star in the restricted list is the virtual left star. In particular \([1,2]\subseteq D\). Reflecting gives the other diagonal \((u,9-u)\) for \(3\le u\le4\) and \([4,5]\subseteq D\). No strong pair can cross the common endpoint strictly from either interval into the other, since this interleaves one of the two outer pairs or has full span six.

The first-exit restrictions of §3 and \(D\subseteq[1,5]\) leave at most the additional position 3 in D. The assertion here concerns strong pairs. Extra real jumps which are **not strong** may cross these subintervals, so the clean two-rail clearance used at length three does not follow solely by applying the classification separately. The strict improvement below \(6/5\) in this many-label setting is left open.

For the finite interfaces see the [third-exit lifts](shared_jump_exits_check.txt), [strict matching tests](shared_jump_check.txt) and [actual-destination checks](shared_jump_actual_check.txt). The new argument at a limiting endpoint uses two different physical tips and only one of their jumps.
