# Actual rim tightness without a logical degree assumption

This removes the degree hypothesis at the gap crossing in [the rim theorem](rim_tight.md). Use its real private derivations, order and margin assumptions, and require the recursive weak intervals $u\ge2\ell$ at every nonbare slot. Let $M\to\infty$ bound the logical circumferences of the opened descendant atoms and the length of the current rim (count two for a dipole). Then
\[
                 \lim_{J\to\infty}\limsup_i M_i^{-1}
                    |\{e\text{ on the rim}:p_e>J\}|=0 ,                       \tag{1}
\]
where $p_e$ is the **actual** maximum. In particular this holds for a longest logical cycle in an atom of maximal opened circumference. The key change is that a long daughter route need only give **many different prices**, with no need to find many nonbare edges on one route.

## Candidates on one rim

Suppose $W$, the sum of chosen widths on the current rim, is at least $\eta M$ for fixed $0<\eta\le1$. Fix $0<\delta\le1$ and a positive integer $B$. Consider candidate slots $e$ whose chosen endpoints are at most $B$, with no actual price in $(B,\delta M)$ and with some actual price at least $\delta M$. We prove their number is $o(M)$. Suppose instead there are at least $\epsilon M$ of them, with $\epsilon>0$ fixed.

First discard candidates with an interval $[x,2x-b]$ of actual prices, $x\ge5M,\ b\le2M$. There are at most two such candidates for large $M$. Otherwise take three with starts $x_1\ge x_2\ge x_3$. Using the first two high gives width at least $x_1+x_2-4M\ge x_3$. Thus one can use the third at its chosen low price or its high interval and obtain a full interval. Total signed cost (twice lower minus upper) is at most $M+6M-2(x_3-B)<0$, impossible by the rim test.

Put $\kappa=\eta/4$ and choose a large **fixed** integer $H>B$. Suppose at least $\epsilon M/2$ candidates offer two prices $x<y\le 6M$ with
\[
                               H\le y-x\le\kappa M .                             \tag{2}
\]
Then $y\ge\delta M$ by the empty middle. Take two groups of these candidates of sizes
\[
                  k=\lceil6M/H\rceil,\qquad j=\lceil(12k+4)/\delta\rceil.
\]
For $H$ sufficiently large in terms of $\epsilon,\delta,\eta,B$, and then $M$ sufficiently large, $k+j\le\epsilon M/2$ and $(k+j)B\le\eta M/2$.

The untouched chosen intervals have width at least $W-(k+j)B\ge\eta M/2$. Adding either $x$ or $y$ at each first-group position gives one integer interval, since the reserve bridges the difference. Its width is now at least $kH\ge6M$. Each second-group position can therefore be added either at its cheap price $\ell_e$ or at $y$, again with no gap. The signed cost of the resulting sum is at most
\[
               M+6kM+j(2B-\delta M)\le M+6kM-j\delta M/2<0 .
\]
This is impossible. No requirement of nonlattice spacing is made.

Choose one remaining candidate with no pair (2). Its menu in $[1,6M]$ has at most some fixed $K$ prices. Indeed partition this range into at most $\lceil6/\kappa\rceil+1$ intervals of length at most $\kappa M$. In each, occupied prices have diameter less than $H$. The fixed choice of $H$ here is essential.

## A small terminal set at the first crossing

Follow [the single-slot opening](descendant_jump.md#single-slot-lemma) from the actual minimum of this candidate to a realization of a price at least $\delta M$. At the first body opening that crosses the gap, retain the old route $P$ in that body at actual child minima, along with the fixed exterior inside the candidate. The total is at most $B$. The new terminal route in the atom, also evaluated at child minima with the same exterior, gives at least $\delta M$.

Take **all** sites of $P$ as terminals $T$, so $|T|\le B+1$. Let $Q$ be any simple path in the opened atom between different members of $T$, with all internal vertices outside $T$. It has at most $M$ edges, since it closes with the corresponding portion of $P$ to a simple circuit, except when it is that very edge. Insert $Q$ into $P$ in the required orientation. The retained prefix, suffix and outside have a fixed total cost $c_Q\in[0,B]$. This yields an actual interval in the candidate menu by taking the chosen intervals on $Q$, with
\[
             L_Q=c_Q+\sum_{f\in Q}\ell_f,\qquad
             2L_Q-U_Q\le B+|Q|\le2M.
\]
The outside choices remain fixed actual passages, including zero-cost identifications. No simultaneous use of intersecting alternatives is needed.

By the first discard $L_Q<5M$. The width of this interval is at most $K$ for large $M$, since it starts below $5M$ and only $K$ prices are present through $6M$. As $\ell_f\le u_f-\ell_f$ on nonbare edges, this gives
\[
             0\le L_Q-|Q|\le B+K .
\]
Thus every terminal pair, even a pair not including either old pole, has at most $K(B+K+1)$ distinct logical path lengths with interiors off $T$. The shift $c_Q$ need not be the same for different pairs.

For a rigid atom, the old route has at least two edges since its marker was removed from a simple graph. Hence $|T|\ge3$. Every nonempty set of nonterminals has at least three distinct exterior neighbors by 3-connectivity of the restored skeleton. The removed marker joins terminals only. Apply [the bounded-length-count lemma](terminal_few_lengths.md) to bound $|Q|$ by a constant independent of $M$. For a parallel opening every such path has one edge, with the same conclusion.

Split the new high route at successive visits to $T$. There are at most $B$ pieces, in any order. Each is a path $Q$ just tested. Its cost at true child minima is at most $\sum_{f\in Q}\ell_f\le |Q|+K$, now bounded. The outside price is at most $B$. This contradicts the lower bound $\delta M$ for the new total. Thus the candidate count is $o(M)$.

## Return to the actual maxima

If (1) fails, on a subsequence there are $\epsilon M$ positions with actual maxima tending uniformly to infinity, reducing $\epsilon$ if necessary. In particular $W\ge\epsilon M$. When $W\ge12M$, the two-hidden-slot argument of [descendant jump](descendant_jump.md#a-maximal-circumference-choice) bounds the sum of actual maxima apart from at most six exceptions by $O(M)$, impossible. It still works at nonnegative excess since only $u_e\le2w_e$ and signed cost at most one are used in the rim arithmetic, and the single opening already allows nonnegative excess.

Otherwise $\sum u_e\le M+2W\le25M$. The [visible enhancement estimate](visible_rim.md#prices-reachable-through-gaps) gives, outside possibly one exception, a total upper enhancement at most $2M$ when each interval is enlarged along successive actual gaps of at most $\lfloor W/3\rfloor+1$. This estimate uses only the signed upper bound as well. Consequently at least $\epsilon M/2$ of the large positions have upper enlarged endpoint at most a fixed $B$. Their next actual price is above $W/3$, so they are candidates with $\delta=\epsilon/4$, a contradiction.

This establishes (1) without uniform degree integrability anywhere in the descendant hierarchy. The [truncated moment calculation](rim_tight.md#the-visible-part-and-the-larger-neighborhood) therefore also applies. A statement about arbitrary nearby routes inspected at a sampled vertex still requires a disjointness or thinning argument at the inspecting rim. This count alone is not a bound on any fixed finite order.
