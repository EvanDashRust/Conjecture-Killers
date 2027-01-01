# Pass 823 — Broken Chain: minimal physical gap exchanges force strict two-track skew

**Status: a finite physical gap reduction, with an explicit decreasing pair of integer quantities.** The large-gap receiver in the Pass 819 reduction is an actual 2-connected block. To investigate its missing prices without assuming a common dyadic or relying on the qualified quantitative path theorems, start at any adjacent terminal-menu gap and pass to a minimal real *exchange* across it. The resulting two tracks have exact strict crossing and same-track constraints. The penalty from possibly overshooting the original gap is handled by the minimization itself. This identifies a physically isolated gap core, not yet an absolute gap or class ceiling.

## 1. A crossing exchange always exists

Let G be any finite simple connected graph with distinct terminals s,t. Suppose a<b are consecutive attained lengths of actual simple s,t paths, with gap g=b−a. An **elementary exchange** replaces one contiguous portion of a simple s,t path by an actual path between the same endpoints whose open vertices avoid the first path. Equivalently the two resulting s,t paths share a fixed initial and final part, and the differing tracks U,V are internally disjoint, with the same two distinct ends; all their open vertices avoid the fixed parts.

Start with a real path of length a and target a real path of length b. Repeatedly retain their currently shared initial segment. At its first divergence follow the target path until its next contact with the current path. Such a contact exists (at latest t), cannot be in the common prefix (the target is simple), and its preceding open segment misses the current path by first-contact choice. Exchange that section. The shared target prefix strictly increases at each exchange, so this finite process reaches the target. Since no attained path has price in (a,b), some consecutive exchange crosses from a price at most a to one at least b.

Among all ordered elementary exchanges crossing this same threshold, choose one minimizing the following **lexicographic pair of integers**:
\[
      (\Gamma,\,M)=(\text{upper full price}-\text{lower full price},
                    \ |E(U)|+|E(V)|).
\]
Both quantities refer to real paths. The set is finite and nonempty, so this choice exists, with \(\Gamma\ge g>0\). Write l=|E(U)|, L=|E(V)|; since the fixed prefix and suffix have equal price c for both paths,
\[
     L-l=\Gamma,\quad c+l\le a,\quad c+L\ge b .
\]
The active interval between the two exchange contacts may differ from the original terminal pair; fixed prefix and suffix remain actual disjoint paths exactly as chosen. The two full prices may overshoot the original gap endpoints, so we do **not** assume \(\Gamma=g\), or that l=a or L=b.

To use this selected pair, remove the open vertices of the fixed prefix and suffix, leaving their two active endpoints. When speaking of an ear below, its internal sites avoid **both** active tracks and the removed fixed paths. All splices restore the same prefix and suffix, ensuring actual simple original s,t paths.

## 2. The strict crossing constraint

Let an actual ear of length r≥1 join a site of U at coordinate i strictly between its ends to a site of V at coordinate j strictly between its ends, with open interior outside both tracks and the fixed outside paths. Put δ=j−i. Its two genuine simple crossed routes have active prices
\[
                         l+\delta+r,\qquad L-\delta+r.
\]
These arise by crossing in opposite directions and following the other track to the appropriate end.

**Claim: neither crossed price lies even in the closed interval [l,L].** Suppose a crossed price lies strictly between l,L. Its full price cannot lie in the missing original (a,b). If on the lower side of that original gap, pair it with the old upper path; if on the upper side, pair it with the old lower path. In each case the two paths differ by an elementary exchange at the connector: the new path shares either the corresponding track's initial portion or its final portion, and their other portions are disjoint. This yields a crossing difference smaller than Γ. Contradiction.

If a crossed price instead equals l or L, pair it with the opposite old price. This is again a crossing exchange of difference exactly Γ, but it shares a strictly longer initial or final portion of one original active track (the ear contacts are internal). Its total active price M decreases strictly, as at least one nonempty shared track segment is moved into the fixed part. For example if the route using the U-prefix and V-suffix has price l, pair it with V; the two routes now agree along the strictly nonempty V-suffix from j to the right end, so their active total is smaller by \(2(L-j)>0\). The other equality cases are symmetric. This contradicts the second coordinate of minimality. The two minimization steps therefore remove **all** overshoot slack from the crossing restriction.

Solving the two strict exclusions gives
\[
 \boxed{\quad
  \delta<-r\quad\text{or}\quad
  \delta>\Gamma+r\quad\text{or}\quad
  \Gamma-r<\delta<r\ (\text{only when }2r>\Gamma).
       \quad}                                                    \tag{1}
\]
The two crossed prices cannot both be below l (their sum is l+L+2r). If both exceed L, the third interval follows; otherwise one is below l and one above L, giving the first or second alternative.

In particular any short connector with 2r≤Γ must satisfy
\[
                         \delta<-r\quad\text{or}\quad
                         \delta>\Gamma+r .                      \tag{2}
\]
Even the boundary equalities are forbidden. There is a genuine forbidden middle band of width at least the original gap g plus twice the connector charge. This is not the weaker assertion about nominal slot prices or about two arbitrary adjacent-price terminal paths being internally disjoint.

## 3. Same-track ears also have opposite strict restrictions

For an ear with both ends on one active track at distinct coordinates i<j, missing both tracks and the fixed outside in its interior, let span=j−i and let r be its real price. If its ends are not both the two active endpoints, then
\[
 \begin{array}{ll}
  \text{ear on U:}& r\le {\rm span}\quad\text{or}\quad
                                             r-{\rm span}>\Gamma;\\
  \text{ear on V:}& r\ge {\rm span}\quad\text{or}\quad
                                             {\rm span}-r>\Gamma .
 \end{array}                                                     \tag{3}
\]
Indeed substituting the ear changes the lower or upper active price by r−span. If the resulting price is strictly between l,L, its full price is on one side of the original gap; it pairs either with the opposite disjoint original track or with the same original track via this actual ear swap to give a smaller crossing difference. If the new price reaches the opposite endpoint exactly, compare the two same-track versions. They share the unchanged pieces of that track and give a difference Γ but a strictly smaller active total, since the span is a proper subinterval. This again contradicts minimality. No restriction is asserted on a whole-track replacement reaching exactly the opposite price with the same active total.

Consequently in a proper window of V of span at most Γ there can be no shorter actual ear compatible with the fixed exterior and missing U, whereas a U-ear of length at most Γ cannot lengthen a proper span. This provides real local geodesic windows on the upper-price track and real opposite restrictions on the lower-price track. The price gap constraints are **physical**, even if the global gap lies at high terminal prices.

There is also a simple geometric consequence of (2). If Γ is much larger than l, any V-site at coordinate j with \(l+r<j<\Gamma-r\) cannot have a short ear of length at most r to any internal U site (for r≤Γ/2), since every corresponding δ then lies in the forbidden middle band. This is an actual separated strip, not an assumed exclusion of all routes; paths through the fixed outside or through intervening track sites are not ears in this sense.

## 4. Relevance to the surviving large-gap receiver

Pass 819 reduces remote series-ring receivers to actual individual 2-connected blocks. Pass 816 yields a physical gap g→∞ in some such receiver in the Pass 815 thin-corridor branch; Pass 817 restricts cheap replacements of its clusters; Pass 818 supplies first-over locks and actual large-distance neighboring contacts. Apply this exchange reduction *inside that same actual block*: any such physical menu gap has a genuine elementary crossing with effective gap Γ≥g, whose two disjoint tracks satisfy (1)–(3). This gives a strict physical-descent rule whenever a connector would produce an intermediate price or an endpoint tie with a shorter active comparison. It avoids all disputed quantitative path/signed-margin inputs.

What remains is to show that a 2-connected ordinary or sole-defect receiver can never support this rigid skew structure at arbitrarily large Γ. Its off-track components can still have very remote connectors, or meet the fixed outside portions of the exchange, and a highly nonlocal price gap may have a long fixed prefix/suffix. There is no assumption that every such component has bounded physical order or cheap exposure. The next task is to use the actual minimum comparisons to force a short connector in the forbidden skew band, a short same-track change, or a genuine smaller replacement through those physical attachments.

This is the missing two-track condition for the actual gap, stronger than applying the sum arithmetic to independent arbitrarily selected paths, but not an absolute bound on any series class or receiver.

## Controls

[Deterministic physical path-exchange control](check_pass823.js) enumerates actual simple paths for small synthetic graphs, chooses lexicographically minimal crossing exchanges for every price gap, and checks all proper ears between and on the active tracks. In addition to random cycle/chord and theta fixtures, deliberate skewed two-track examples and long crossing connectors test both nontrivial permitted connector regimes. [Receipt](check_pass823.txt). No dyadic-free graph census or proof of the missing receiver theorem is asserted.
