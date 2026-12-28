# A four-site linkage inequality

Let $H$ be any finite 2-connected undirected graph, with nonnegative real edge costs. Parallel edges are allowed. For a two-element set $X$ of sites write $M_X$ for the maximum cost of a simple path between them. Such a path may pass through the other marked sites. For two pairs $X,Y$, let $T$ be the minimum **sum** of costs of two vertex-disjoint paths from $X$ onto $Y$ in either matching. A shared endpoint must be matched to itself by the trivial path.

Then
\[
                         2T\le M_X+M_Y.                       \tag{1}
\]
An alternating unit square has equality. The choice of matching, permission to pass through other sites in the maximizing paths, and vertex disjointness *within* each linkage are important. There is no disjointness requirement between paths used as separate lower bounds on the two maxima.

## Four distinct sites

We use only two standard consequences of 2-connectivity. Two sites lie on a common cycle, and from a site outside a subgraph with at least two sites one can add a simple ear through it between distinct sites of the subgraph. The latter is the two-fan form of Menger's theorem, cutting each fan path at first arrival. All comparisons use the original additive costs, with subdivisions summed along the displayed arms.

**Common cycle.** If all four sites lie on one cycle, in alternating order the two complementary linkages sum to its cost while each maximum is at least half that cost. In grouped order the two gaps from one group to the other form a linkage. Each maximum is at least the cost of both gaps combined by taking the complementary arc.

**A triple on a cycle.** Add the remaining site by an ear. We may suppose the four-site case has failed. Each of the three arms of this theta between poles $L,R$ must contain an interior mark, since the other two arms together form a cycle. Name the singleton arms' marks $a,b$ and the third arm's marks $c,d$ in order from $L$ to $R$. If there is a marked pole, take it to be $c=L$ and put its own mate $d$ on the third arm, relabelling the arms as needed.

Write $A=a_L+a_R$ for the cost of the first arm, split at $a$, and $B=b_L+b_R$ for the second. Write $C=c_L+z+d_R$ for the third, with $z$ the $c,d$ segment.

* If $X=ab$ and $Y=cd$, link $a$ to $c$ via $L$ and $b$ to $d$ via $R$, then interchange $a,b$ for a second linkage. Their total is $A+B+2(c_L+d_R)$. For $ab$ average the two opposed routes through the whole third arm. For $cd$ average the two complementary routes through the first or second arm. This gives
\[
 M_{ab}\ge (A+B)/2+C,\qquad
 M_{cd}\ge c_L+d_R+(A+B)/2.
\]
* Otherwise name the pairs $ac,bd$. Both $c,d$ are interior. Link $a$ to $b$ via either pole and $c$ to $d$ directly. The two linkages total $A+B+2z$. Taking $a$ via $L$, the whole second arm and $R$ to $c$, and $b$ via $R$, the whole first arm and $L$ to $d$, gives
\[
 M_{ac}\ge a_L+B+d_R+z,\qquad
 M_{bd}\ge b_R+A+c_L+z.
\]
Each sum of maxima dominates the sum of the two linkages.

**No triple on a cycle.** Start with a cycle through two marks, add the third by an ear, and obtain a theta with one mark in each open arm. The fourth cannot already lie on the theta, since a cycle would contain three marks. Add it by another ear. If the attachments lie in distinct open arms, close through the whole third arm, choosing the orientation so that the return route includes the old mark of one of the two hit arms. This would give a triple. Thus both attachments are on one closed arm. Its old mark must be strictly between them, else replace that subarc by the ear and close through another arm to obtain a triple.

The two intact outer arms run from $L$ to $R$ through $c,d$ and have costs $C=c_L+c_R,\ D=d_L+d_R$. The remaining branch starts with a stem $L$ to $L'$ of cost $s$, splits into two arms $L'$ to $R'$ through $a,b$ with costs $A=a_L+a_R,\ B=b_L+b_R$ and ends with a stem $R'$ to $R$ of cost $t$. Either stem may be trivial. Write $Z=s+t,\ W=A+B+C+D$.

* If the pairs are $ab,cd$, link $a$ to $c$ via $L',L$ and $b$ to $d$ via $R',R$, then reverse the two sides of this same matching. Total cost is $W+2Z$. Average the $ab$ routes using the first outer arm in one orientation and the second outer arm in the opposite orientation. They total $W+2Z$. The $cd$ routes using the two inner arms in opposite orientations do the same.
* Otherwise name the pairs $ac,bd$. Link $a$ to $b$ via $L'$ and $c$ to $d$ via $R$, then via $R'$ and $L$ respectively. The linkages are valid also for trivial stems and total $W$. The two $ac$ routes of costs $a_L+B+t+c_R$ and $a_R+t+D+c_L$ total $W+2t$. Likewise $b_L+s+C+d_R$ and $b_R+A+s+d_L$ total $W+2s$ for $bd$. Hence $M_{ac}+M_{bd}\ge W+Z$.

This proves (1). In fact, in each case two paths for each maximum dominate four linkages in total, edge by edge with multiplicity. One can repeat either path or linkage as needed.

## Shared sites

If $X=Y$ the claim is immediate. For $X=uv,Y=uw$, it suffices to link $v$ to $w$ avoiding $u$. On a common cycle take that arc and bound both maxima using the complementary routes that contain it. Otherwise add the third site to a cycle through the other two as before to get a theta with one interior mark per arm. Denote the arm costs by $U,V,W$ according to their marks. Linking $v,w$ via either pole gives $2T\le V+W$. Averaging the opposed routes through the unused whole arm gives
\[
 M_{uv}\ge (U+V)/2+W,\qquad M_{uw}\ge (U+W)/2+V.
\]
This also proves (1).

## Exclusion for weak intervals

Give each edge $e$ integral prices $[\ell_e,u_e]$, bare $[1,1]$ or heavy with $\ell_e\ge1$ and $u_e\ge2\ell_e+1$. Assume each simple circuit's summed interval avoids all powers of two of size at least four. All path costs below use **lower** prices.

Let $H$ be a 2-connected subgraph and $e,f$ two heavy edges outside $H$, each with both endpoints in $H$. Write $M_e,M_f$ for the two maximum endpoint distances in $H$. Then
\[
                    \min(\ell_e,\ell_f)\le\max(M_e,M_f).        \tag{2}
\]
In particular at most one unused heavy edge inside $V(H)$ can have lower price larger than the maximum cost of any simple path in $H$. No minimum degree or upper bound on an edge price or price ratio is used. For a multigraph the avoidance test must include simple circuits with two parallel edges.

Suppose contrariwise that $P=\max(M_e,M_f)<\min(\ell_e,\ell_f)$. For $i=e,f$, put $A_i$ equal to the least power of two strictly larger than $\ell_i$ and $q_i=A_i-\ell_i$. Since $P\ge1$ we have $4\le A_i\le2\ell_i$. Every simple route in $H$ joining the ends of $i$, of lower cost $r$, gives the circuit interval containing $[\ell_i+r,2\ell_i+1+r]$. Its upper end exceeds $A_i$ and its lower end is below $2A_i$. Hence
\[
                         q_i+1\le r\le 2q_i-2.                 \tag{3}
\]
In particular $q_i\le P-1$. By (1) the cheapest two-path linkage costs $T\le q_e+q_f-2$ and closes with $e,f$ to a simple circuit. Suppose $A_e\ge A_f$. The new interval begins at
\[
         A_e+A_f-q_e-q_f+T\le A_e+A_f-2<2A_e
\]
and ends at least at
\[
         2A_e+2A_f-2q_e-2q_f+2+T>2A_e,
\]
since $q_e\le P-1<\ell_f=A_f-q_f$. This is impossible.

One outlier really is possible without further assumptions. Take a bare $10$-cycle with two opposite sites and a heavy chord $[D-4,2D-7]$ for a large power $D$. Each cycle using the chord has prices $[D+1,2D-2]$, and the remaining cycle has length $10$. This attains one outlier in a 2-connected light graph for $D\ge16$. The eight degree-two sites prevent direct use as an all-full witness.

## Independent support check

Run `python -B check_four_point.py` with the standard library. The script starts from two parallel edges representing a cycle through the first pair, inserts each remaining mark either on the existing subgraph or by a two-fan, and compares simple paths and vertex-disjoint linkages on all 444 resulting labelled support records. It counts costs edge by edge so that the check is simultaneous for arbitrary nonnegative weights on those edges. Only 323 records admit one path per maximum dominating two whole linkages edgewise. All 444 admit two paths per maximum dominating four whole linkages. The script also checks the single-outlier formula for powers from $2^4$ through $2^{40}$. The proof above is independent of this computation.
