# A strict improvement by reusing the short paths

**Written proof, 27 December 2026.** Under the hypotheses of [TreeCover](TreeCover.md),
\[
     58q\le231\Delta,\qquad
     e\le\frac{3349}{1790}n,\qquad q=2n-e,\quad\Delta=8q-n .
\]
This uses the same small finite check as TreeCover. The coefficient gain is small. The structural conclusion is that very little slack would force many short paths with two different uses for their high contacts. No power of two is inferred just from the occurrence of different route lengths.

## Exact accounting

Use TreeCover throughout, in particular its definitions of \(H_i,D_i,\delta_i,P_i\) and the projection weights \(f_i,g_i\). We can assume \(h>0\) as usual. Write \(w_i\) for the indicator of a double group, set \(\omega_i=2w_i-\delta_i\), and abbreviate \(d_i=d_i^*\), always capped at two. Define nonnegative integers
\[
 \begin{aligned}
 U&=x-2w+\sum(d_i-X_i),\\
 F&=2t-\sum f_i,\qquad G=2t-\sum g_i,\\
 A_i'&=r_i+2D_i+P_i-2+w_i-2\delta_i,\\
 B_i'&=1+f_i+g_i-P_i-K_i+7D_i+\omega_i+L_i^{\rm slack}+\rho_i-\delta_i+w_i .
 \end{aligned}
\]
Here \(F,G\) are unused weight budgets. The last two nonnegativities are the clean-remainder bound and (3) of TreeCover. Write \(A',B'\) for their sums. Retain the differences in the proof there, giving
\[
\begin{aligned}
 \Delta&=t+2\rho+2E+U+F+G+D+L+k',\\
 q+\Delta&=5t+3\rho+3E+2D+L+k'+P-\omega-A',\\
 q&=4t+2\rho-x-P+7D+\omega+L+E+k'-F-G-B'.
\end{aligned}\tag{1}
\]
In particular
\[
\begin{aligned}
 Z:=2(4\Delta-q)&=13\rho+14E+9U+10F+10G+7L+7k'+x+A'+B',\\
 2P&=\rho-x+U+L+k'+6D+2\omega+A'-B'.
\end{aligned}\tag{2}
\]

We need the stronger \(B_i'\ge2D_i\) and \(B_i'\ge\max(w_i,\omega_i)\). In the forest estimate (2) of TreeCover the upper bound \(f_i+2\) on the number of disjoint marked triples can be sharpened to
\[
 f_i+\min(2,g_i+\mathbf1_{d_i\le1}).
\]
This follows by the marked packing count of its Section 2 including the possible packet centers in \(L_0\). In (4) of that note the term \(2d_i-g_i\) is thus replaced by
\[
 2d_i-g_i-3\big(2-\min(2,g_i+\mathbf1_{d_i\le1})\big)\le2.
\]
For a nonclean single with \(D_i>0\) this gives \(B_i'\ge5D_i-3\ge2D_i\). For a double with \(D_i>0\) the same follows using \(r_i\le1+2\delta_i\). Single clean components with \(D_i>0\) have \(B_i'\ge5D_i-2\) by Section 5 there. On a double with \(D_i=0\) the two cases of Section 4 give \(B_i'\ge2\) for \(\delta_i=0\) and \(B_i'\ge1\) for \(\delta_i=1\).

Call a group **regular** here if \(B_i'=0\). The remaining groups number \(b_*\le B'\). Every regular group is a single clean path with \(D_i=0\). Indeed a whole component containing \(L_0\) at a single owner has \(r_i=0\), forcing \(D_i\ge1\). At a single clean cycle with \(D_i=0\), the estimate in Section 5 of TreeCover already gives \(K_i-1-f_i-g_i+P_i\le0\), and \(\rho_i=1\). For regular paths of remainder two,
\[
 X_i=d_i,\qquad k:=K_i=1+f_i+g_i.
\]
At remainder one they are all marked with two dual ends and \(k=f_i+g_i\).

## Which terminals can be changed

Use the free-contact and owner-contact sets \(A,V\) of TreeCover locally. A path of order \(3k+2\) has an interior tiling of \(k\) triples beginning at site two, using neither path endpoint. The following properties will be used for regular paths.

* With \(g_i=0\) the path has order four or five. The order-four paths have both ends dual and the two inside sites in \(A\), so they have \(f_i=1\) realized with only one extreme site used. At order five \(f_i=0\).
* With \(g_i=1\) the path admits \(f_i\) triples with both ends in \(A\) avoiding the extreme sites. It also admits \(f_i+2\) marked triples avoiding the extreme sites.
* With \(g_i\ge2\) the path admits \(f_i+2\) marked triples. Any extreme site used in this last packing is dual.

Here a marked triple joins free terminals or the owner and a free terminal. For the first statement at order five every path vertex incident to the owner or a free terminal is available regardless of its role at length eight, because the two projections are separate.

**Proof of the properties.** Suppress the index. At remainder one, if \(s\ge7\) a full packing can include both dual end triples. They are free-to-free and also legs. If \(g\le1\), these are the only possible legs in that packing, \(g=1\) and \(f\ge k\), impossible. For \(g\ge2\) a full packing suffices. At \(s=4\) square avoidance gives the two indicated free sites, and \(f\ge1,\ k=f+g=1\).

At remainder two, if \(X=d=2\) the two holes are adjacent by the two-site argument of TreeCover. The left hole cannot have index one modulo three, as splitting there would again allow avoiding both holes as endpoints. Thus they are within one triple of the interior tiling. In particular \(M\ge k-1\), where \(M\) is the maximum marked packing size. If \(d=0,1\), \(M=k\) by full packing or single-site protection. Therefore \(g\ge2\) forces \(d=2\), by \(M\le f+2\). Discarding one interior triple suffices in that case.

For \(d=2,\ g\le1\), we have \(f\ge1\) from the dual pair, so \(k\ge2\). If sites \(3,s-2\) are both marked, take the two end triples and pack the middle, avoiding one unmarked endpoint if necessary. This gives at least \(k-1\) marked triples including two convertible legs, so \(g=1\) and \(f\ge k-1\), impossible. Otherwise orient so the adjacent holes include 3. For \(s\ge14\) the direct intervals of seven at both ends give \(g\ge2\) (their inward contacts cannot be in \(V\) by octagon avoidance). At \(s=8\) the first seven already give \(g\ge1\), incompatible with \(f\ge1,\ k=f+g+1=2\). At \(s=11\) the direct label again gives \(g\ge1\), and sites \(5,7,9\) are in \(A\) since they are at gaps six or two from the dual ends. The triples \(5,6,7\) and \(9,10,11\) give \(f\ge2\), impossible.

If \(d=1\) orient from the dual end. The only hole must be site 3. Otherwise take the first triple and pack the remainder protecting the single hole. The first is a convertible leg, so \(f\ge k-g\), impossible. The interior tiling has only marked endpoints. For \(d=0\) all sites are marked anyway. Thus if \(g=1\), at most two triples in that tiling can be legs and \(k-2=f\) have free endpoints, as claimed. If \(g=0,\ d=1\), a path of order at least eight would have a direct route on the first seven sites.

Lastly suppose \(g=d=0,\ s\ge8\). All sites are marked and at most one disjoint leg exists. Two owner contacts at distance at least three supply disjoint legs. If both sites admit forward triples use those, and likewise for backward triples. If neither applies the two contacts are within the first two and last two sites respectively, so take the inward triples. A gap two is forbidden. Since at least two contacts are needed, the owner has exactly two adjacent contacts. They cannot both have room for outward triples. Up to reversal, they are sites \(1,2\) or \(2,3\). In the former case sites \(3,\ldots,s\) give \(f\ge k\). In the latter, at order eight the first seven are a direct route and at order at least eleven the final seven are one. This is impossible. Order two would have \(k=0\), so order five is the only case left.

## Recovering unused two-edge routes

Write \(J\) for the ordinary two-edge graph on all high vertices. It has \(2h-x\) edges. Write \(Q\) for the owners of regular paths with \(g_i=0\), \(p\) for their number of order four, \(v\) for their number of order five, and \(Y\) for the owners of regular paths with \(g_i=1\). Thus \(p\le P\). We prove that for every independent set \(I\) of \(J[Y]\), with \(T=Q\cup I\),
\[
 v+|I|\le e_J(T)+C,\qquad
 C=x+\tfrac{13}2 b_*+2w+\tfrac52D+L+\tfrac32F.\tag{3}
\]

Use the terminal set \(H\setminus T\) at length four. A regular path owned outside \(T\) provides \(f_i+2\) routes by the preceding properties. Marked ends go to free terminals or that owner. Any extreme site used in this case has both high neighbors outside \(T\), so does not correspond to a crossing edge of \(J\). For regular paths owned in \(T\) use the indicated \(f_i\) free routes. At most \(p\) crossing edges can have their sites used in these routes.

On every nonregular group use a marked packing of weight at least \(K_i+k'_i-X_i\) as follows. Start with the base triples and the assigned ends, then discard unmarked ends as in StrictGap. The cost relative to \(f_i+2\) is at most
\[
 f_i+2-(K_i+k'_i-X_i)=2+d_i-H_i-g_i\le3+D_i .
\]
We can ensure that the number of \(L_2\) sites used anywhere in this packing on all nonregular groups together is at most
\[
 \mu=2b_*+2w+D+L.\tag{4}
\]

To see this, work within a nonregular group, omitting its index. Its \(c\) whole components have \(a+2c-2\rho\) sites in \(L_2\). A touching path with one link to \(L_0\) is pendant. A path with two links is internal. Let \(C_0\) count the zero-layer vertices receiving no assignments, \(J_1\) the remainder-one touching paths and \(I_2\) the internal remainder-two paths. Thus \(L^{\rm slack}=J_1+2C_0\). Each remainder-two pendant path can reserve both ends in the base packing, with the assigned end at the zero layer and its other end a still unused \(L_2\) site. The number of such paths is \(a-C_0+k'-J_1-I_2\).

We have \(I_2\le C_0+D\). This is immediate if there are no internal paths. Otherwise offer both ends of each internal remainder-two path to their neighboring zero-layer vertices, in addition to the original one-end assignments on the other positive paths. These ends are all distinct. Using the flexible labels at those vertices now gives at least \(k'+I_2-C_0\) units of extra weight, of which some may be lost on discarding unmarked sites. Thus \(M\ge K+k'+I_2-C_0-X\). As in TreeCover, \(M-f-g+d\le2\), whence \(I_2-C_0\le2-H=D-1-2\delta+r\). For a single having an internal path \(r=0\), and for a double \(r\le1+2\delta\). This proves the bound. Subtracting the unused pendant ends from the total \(L_2\) count now leaves at most \(2c+D+L^{\rm slack}\). Sum over the nonregular groups, which contain all doubles, to get (4).

For each \(u\in T\), let \(j(u)\) be the number of its crossing edges in \(J\) whose \(L_2\) sites are unused. Such a vertex has at most four incidences in \(J\) since at most two come from its own clean path and at most two are exterior. With \(j(u)\ge2\) choose up to three of those edges, and join each pair through \(u\) to form a flexible four-edge label of weight \(s(u)=\min(2,(j(u)-1)_+)\). The crossing edges are distinct across centers, and no deleted center is a retained terminal. These labels use interiors disjoint from the retained packing and from each other. By the four-edge count on \(H\setminus T\),
\[
 \sum_{u\in T}s(u)\le F+3b_*+D.
\]
Indeed the retained weight is at least \(\sum f_i+2(m-|T|)-3b_*-D\). On the other hand \(J[H\setminus T]\) has at most \(2(h-|T|)\) edges by degeneracy, so
\[
 2|T|-x-e_J(T)-p-\mu\le\sum_{u\in T}j(u)
 \le |T|+\tfrac32\sum_{u\in T}s(u).
\]
The latter inequality uses \(0\le j(u)\le4\). Since \(|T|=v+p+|I|\), this proves (3).

## A mixed pair with exact total length eight

We now bound the edges in \(J[Q]\) without lifting a mixed-length cycle. On a regular five-site path, there are routes to free terminals from the owner of all three lengths 3, 4 and 5 that stay inside that path apart from the two high ends. At \(d=0\) every site has one of the two marks and sites at gap two have opposite marks. The word of marks is \(u,v,\bar u,\bar v,u\), giving all of the gaps 1, 2 and 3 between opposite marks. At \(d=1\) the first site is dual, the third unmarked, and sites 2 and 4 have opposite marks. These three sites \(1,2,4\) again suffice. On the regular four-site path, the two dual ends and two free interior sites also supply all three lengths.

Consider an edge in \(J[Q]\) whose \(L_2\) site is marked. Its two high neighbors are owners in \(Q\), so one is the owner of the site. This cannot be a regular four-site path, whose extreme sites are dual. On its five-site path the extreme site defining the edge has no free neighbor. From the **other** owner, across this site to a free terminal, there is a route of length 3, 4 or 5. If \(d=0\) use site 3 of the path, which has a free contact by square avoidance. If \(d=1\) start across site 5 opposite the dual end and use whichever of 2 and 4 has a free contact. Concatenate at this other owner with a route of the complementary length on its own path as just proved. The resulting route has exactly eight edges and disjoint interiors on the two component paths apart from the joining owner. Equal free contacts would form an octagon.

A matching of these marked edges gives independent such routes between free terminals. They use no interiors of the other length-eight labels since the owners in \(Q\) have \(g_i=0\). Hence a matching has size at most \(G\). These marked edges can be partitioned into five matchings: the graph is 2-degenerate and has maximum degree four, so in every nonempty edge subgraph some edge has at most four other edges incident to its ends. Use reverse greedy edge coloring.

Every regular path has marked extreme sites by the classification above. For the nonregular groups use the definition of \(U\). Regular paths of remainder two have \(X_i=d_i\), and regular paths of remainder one have \(X_i=0,\ d_i=2\). Thus
\[
 \sum_{\rm nonregular}X_i\le x-2w+2b_*+2P .
\]
Consequently, writing \(e_Q=e_J(Q)\),
\[
 e_Q\le5G+x-2w+2b_*+2P.\tag{5}
\]

## Closing the count

Apply (3) first with \(I=\varnothing\), giving \(v\le e_Q+C\). Next partition \(Y\) into three independent sets by degeneracy of \(J\) and sum (3) over them. Each regular four-site owner has two edges to free neighbors at its own dual ends, and all owners in \(Q\) have degree at most four in \(J\). Thus
\[
 3v+|Y|\le3e_Q+e_J(Q,Y)+3C\le e_Q+4v+2p+3C .
\]
It follows that \(v+p+|Y|/2\le 2e_Q+2p+3C\). Every regular owner outside \(Q\cup Y\) uses at least two units in \(g_i\), so
\[
 m\le b_*+t-G/2+2e_Q+2p+3C .
\]
Use \(q=m+2t+\rho-w\), (3), (5) and \(p\le P\) to obtain
\[
 q\le3t+\rho+\tfrac{19}2G+\tfrac92F+\tfrac{49}2 b_*+5x
       +6P+w+\tfrac{15}2D+3L.
\]
By (2),
\[
 \begin{aligned}
 q\le{}&3t+4\rho+\tfrac{19}2G+\tfrac92F+3U+2x+6L+3k'+3A'\\
       &+\tfrac{49}2 b_*+w+\tfrac{51}2D+6\omega-3B'.
 \end{aligned}
\]
The second line is at most \(57B'/2\). Check this by group. At \(D_i\ge1\), use \(B_i'\ge2D_i,\ w_i\le1,\ \omega_i\le2\). At \(D_i=0\), nonregular singles cost \(49/2-3B_i'\), and doubles with \(\delta_i=1\) cost \(63/2-3B_i'\). Doubles with \(\delta_i=0\) have \(B_i'\ge2\), enough as well. Regular groups contribute zero to that line. Therefore
\[
 q\le3t+\tfrac{57}2Z\le3\Delta+57(4\Delta-q),
 \qquad 58q\le231\Delta .
\]
Equivalently \(231n\le1790q\), proving the claimed estimate. In the cubic case the density conclusion follows directly without a witness assignment.
