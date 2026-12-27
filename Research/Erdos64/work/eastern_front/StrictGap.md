# Remainders and free high vertices

**Written proof.** With the hypotheses of [WholeComponents](WholeComponents.md), a least unrestricted counterexample satisfies
\[
 88n-47e\ge 11\rho+88\varepsilon,\qquad
 e/n\le 88/47=1.8723404255\ldots .
\]
Here \(\rho\) is the cycle rank of the graph induced by the cubic vertices, and \(\varepsilon\) indicates that at least one high vertex is free. No argument here eliminates all cubic graphs.

The proof uses a second count of the remainders *from below*. A small gap in the earlier estimate forces many remainders of two. It also forces enough four-edge paths between the free high vertices to limit the remaining remainders of one.

## 1. Conventions

We use the groups, owner assignment, charges and notation in [WholeComponents](WholeComponents.md). In particular every group has one owner. There are \(m=h-t\) groups, including \(w\) double groups. Write \(S=n-h-a\), \(q=2n-e\), \(\Lambda=8q-n=15n-8e\). We may assume \(h>0\). In the cubic case take \(\varepsilon=0\) and use \(\rho\le 3n/2\).

A clean component of \(G-H\) misses \(L_0\). Its sites form a path or cycle in \(D_0=G[L_1\cup L_2]\). Write \(r_i\) for the sum of the ordinary remainders modulo three of clean components in group \(i\), and \(r=\sum r_i\). Other components contribute zero here. Let \(K_i\) count all base triples in the group and \(k'_i\) the sum of \((j-1)_+\) from the reserved ends at vertices of \(L_0\) there. Write
\[
 S=3K+2a+2k'+r-L,\qquad y=2h-K-k',\qquad
 E=x+y-\sum_i\delta_i .
\]
Thus \(L\ge0\) counts unused remainder allowance at components meeting \(L_0\). We use the established estimates
\[
 2t+2\rho=a+x+2w,\quad E\ge4\varepsilon,\quad
 \sum_i X_i\le x-2w+\sum_i d_i^*-2\varepsilon .\tag{1}
\]
Here \(X_i\) counts unmarked sites, \(d_i^*=\min(2,|A\cap V|)\) counts up to two dual sites, \(A\) denotes sites with a free high neighbor, \(V\) those adjacent to the group owner. All sites in this notation belong to \(D_0\). For a single group \(\delta_i=0\), and for a double group
\[
 r_i\le 1+2\delta_i,\qquad 0\le\delta_i\le 2. \tag{2}
\]

For the upper bound on the charge in (2), \(b_v=0,1,2,3,4\) gives respectively \(\alpha_v\le2,2,2,1,0\) in the formula of WholeComponents, Section 3. When \(\sigma_v=1\) we have \(b_v=2,\ \alpha_v\le1\).

## 2. Include the centers in the marked packing

We spell out a change in the local optimization. For a set \(B\) of sites use the following packets within a group.

* A path of three consecutive sites of \(D_0\) with both ends in \(B\) has weight one.
* A center in \(L_0\) with two or three distinct neighbors in \(B\) has weight one or two, respectively. Only the chosen neighbors are used.

In a packing, packets must be vertex-disjoint, including their centers. Write \(M(B)\) for the maximum total weight, and \(M=M(A\cup V)\). The base packing together with the reserved ends gives
\[
 M\ge K_i+k'_i-X_i. \tag{3}
\]
Deleting an unmarked end reduces a packet's weight by at most one, including when it must be discarded. When the group is a single clean component of positive remainder and \(X_i>0\), improve (3) by one. Keep any prescribed unmarked site from being a triple endpoint using the protected packing lemma.

No two outer sites of a packet can meet the owner, by square avoidance. Call a packet with marked ends a leg packet if one end is in \(V\). It yields a four-edge leg between the owner and a free terminal by choosing that end and one other end. Let \(p_i\) be the largest number of disjoint leg packets. Each leg packet can lose its unique end in \(V\) at a cost of at most one, leaving only ends in \(A\setminus V\). Deleting this end also frees that site. A dual site has just one cubic neighbor, so it cannot be the middle site of a packet.

We use the maximum \(f_i\) of these options.

1. \(M(A)\).
2. \(M-2\).
3. \(1+M(A\setminus V)\) if there are at least two dual sites.
4. Two if the group is a single clean path of order five with both ends dual and the central site in \(A\).

Option two allows the owner as an extra terminal at cost two. Option three uses the owner internally between two dual sites, joining their free neighbors by a four-edge route. Option four uses a single three-terminal label on the free neighbors at sites \(1,3,5\). The two ordinary triples give consecutive pairs, and the owner gives the outer pair. Each center packet with three outer sites likewise allows all three pairs. Any coincident chosen terminals within one label give a square. The groups have disjoint cubic sites and distinct owners. An owner used internally cannot be an extra terminal elsewhere. These options therefore give
\[
 \sum_i f_i\le 2t-2\varepsilon \tag{4}
\]
by the uniform four-edge projection bound.

Start with \(g_i=\min(2,(p_i-1)_+)\). Two or three disjoint legs give a two- or three-terminal label at length eight by joining each pair through the owner. Allow an upgrade to three whenever a direct eight-edge route along seven sites with free contacts at its ends and a three-terminal label at length eight using the owner can be realized in the group with disjoint interiors. The latter label can use different paths for its three pairs. All interiors must avoid free terminals. As usual coincident ends of any such route give an octagon. Applying the uniform projection bound at length eight gives
\[
 \sum_i g_i\le 2t-2\varepsilon. \tag{5}
\]
We make no disjointness assumptions across (4) and (5).

Define the integer
\[
 H_i=K_i+k'_i-X_i-f_i-g_i+d_i^* .
\]
Then \(H_i\le2\) in every group. Indeed \(M\le f_i+2\) handles \(g_i\ge2\). Otherwise any packing has at most \(1+g_i\) leg packets. Deleting their owner ends gives \(M\le f_i+1+g_i\), improved to \(M\le f_i+g_i\) when \(d_i^*=2\) by option three.

## 3. The positive-remainder improvement

For a single clean component of positive remainder, \(H_i\le1\) except possibly when \(r_i=1\) and both ends are dual. Write \(s=3k+r_i\). If \(X_i>0\) use the improved (3). If \(d_i^*=0\) use \(M\le f_i+1+g_i\). Hence suppose all sites are marked and at least one end is dual. This is a path. In its interior each site belongs to just one of \(A,V\). Two positions at distance two or six cannot both be in \(V\), by square and octagon avoidance.

With exactly one dual end, \(g_i\ge2\) suffices. Otherwise start the packing at the dual end if \(k>0\). Its first triple has free ends and can also be used as a leg. Thus at most \(g_i\) other triples may need discarding to realize \(f_i\ge k-g_i\). The same inequality holds for \(k=0\).

With both ends dual it suffices to treat \(s=3k+2\). At \(s=2\) take option three. At \(s=5\) take option four, since position three cannot be in \(V\). For \(s\ge8\) take the two end triples and pack \(k-2\) more between them. Both end triples are free-to-free and both are potential legs, so \(g_i\ge1\). If \(g_i=1\) no others can be legs and \(f_i\ge k\). If \(g_i\ge3\), option two suffices.

The last case \(g_i=2\) requires \(f_i\ge k-1\). Here we use the seven-site argument of [FifteenEighths, Section 4](projection/FifteenEighths.md). At orders 8 and 11 the two end triples suffice. Suppose \(s\ge14\). The first and last seven sites each supply a direct eight-edge route with free endpoints, since position seven counted from either end cannot meet the owner.

If the first seven contain two disjoint free-to-free triples, pack the remaining \(3(k-2)+1\) sites from the far dual end. In this latter packing at most two triples can be legs, or the direct route on the first seven together with a three-terminal label gives the upgrade to three. The far end triple can serve as a leg and has both ends free. At least \(k-3\) of the remaining packing are therefore free-to-free, enough together with the first two. The argument applies equally from the other end.

Otherwise read inward from either end. Positions \(1,3,7\) have free contacts, so position 5 must be in \(V\) to block the pair of triples at \(1,5\). Exactly one of positions 4 and 6 is in \(V\), since otherwise the triples starting at 1 and 4 are both free-to-free or there is a square. If position 6 is in \(V\), use the free contacts at \(3,4,7\) as a three-terminal label. For pairs \((3,4),(3,7),(4,7)\) travel through the owner via positions \((1,6),(1,5),(1,6)\), respectively. The two intervals in each route are disjoint, and their lengths in edges sum to four. The two owner edges and the two free contact edges make eight. This label and the direct route at the opposite end give the forbidden upgrade. Thus position 4 is in \(V\), forcing position 2 into \(A\). Each end begins with the pattern
\[
 (\text{dual},A,A,V,V,A,A).
\]
For \(s=14\) positions 4 and 10 violate octagon avoidance. For \(s\ge17\) the middle interval \([8,s-7]\) cannot contain any leg, since the last seven supply two disjoint legs (triples beginning at 1 and 5 read inward) and the first seven give the direct route. At \(s=17\) this forces 8 and 10 into \(A\), so triples starting at \(1,6,10,15\) work. At \(s\ge20\) every middle site has a distance-two partner in the middle and so must be in \(A\). Positions 6 through \(s-5\) then give \(k-3\) triples besides the two end triples. This proves the improvement.

## 4. Two counts

Define nonnegative integers
\[
 D_i=3+2\delta_i-H_i-r_i,\qquad D=\sum_i D_i.
\]
For doubles this follows from (2) and \(H_i\le2\), for singles from Section 3. Let \(P\) count the exceptional singles in Section 3, those of remainder one with both ends dual. By option three \(P\le \sum f_i\le2t-2\varepsilon\).

The first count uses \(K+k'+r=\sum (X_i+f_i+g_i-d_i^*)+3m+2\sum\delta_i-D\). Substituting (1), (4) and (5),
\[
 \begin{aligned}
 S &= 2(K+k')+2a+(K+k'+r)-k'-L\\
 &\le 4h-2y+2a+x-2w+4t-6\varepsilon+3m+2\sum\delta_i-D-k'-L\\
 &=7h+3a+4x-2\rho-t-2E-6\varepsilon-D-k'-L .
 \end{aligned}
\]
Since \(q=h+(a+x)/2\), this gives
\[
 \Lambda\ge t+2\rho+2E+6\varepsilon+D+k'+L. \tag{6}
\]

For the second count, a single with \(r_i=0\) has \(D_i\ge1\) and a single with \(r_i=1\) outside the exceptional set also has \(D_i\ge1\). At doubles use \(r_i\ge1+2\delta_i-D_i\). Thus
\[
 r\ge 2m-w+2\sum\delta_i-2D-P .
\]
Now \(n=7h+3a-3y-k'-L+r\), so
\[
 \begin{aligned}
 q+\Lambda
 &=2h+\tfrac32a+\tfrac92x+3y+k'+L-r\\
 &\le4t+\tfrac32(a+x)+3E+\sum\delta_i+w+2D+k'+L-2\varepsilon\\
 &\le7t+3\rho+3E+2D+k'+L-2\varepsilon .
 \end{aligned}
\]
The last line uses (1) and \(\sum\delta_i\le2w\). Subtracting from seven times (6) yields
\[
 88n-47e=6\Lambda-q
 \ \ge\ 11\rho+11E+5D+6(k'+L)+44\varepsilon
 \ \ge\ 11\rho+88\varepsilon .
\]
The proof is complete.
