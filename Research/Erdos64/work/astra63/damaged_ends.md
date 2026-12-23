# Larger initial ends for the damaged-pole margin

Use physical hypotheses of weighted_first.md and weighted_shared_end.md, allowing interior degree losses. Work below the one-defect minimum N. Assume the ordinary full-pole multiplicative margin and the physical additive estimates. Use the original one-deletion and separator hypotheses, without requiring s or the exits to have bounded degree.

Write \(\lambda=2+\delta\) sufficiently near two from above, K sufficiently large, z counting all losses in this initial piece including those inside its arms. For each proper private two-contact piece of minimum m, maximum B and j damaged interior sites used below assume
\[
                    B\ge\lambda m-Kj-C_0                         \tag{a}
\]
up to an additional fixed constant times j, as supplied by the private-chain induction of damaged_fourport.md. Each j counts distinct interiors. For an undamaged piece the full-pole margin and the bridge count give
\[
                    B\ge(2+\eta)m-C_0                            \tag{b}
\]
for fixed \(\eta>0\), including a bare edge. The relevant private pieces in the disjoint case are exactly the terminal arms. In the one-shared case include one proper contact as well. Constants hereafter are absolute.

Write \(f_i\) for actual minimum terminal-to-exit prices avoiding the other exit, and F,U for clean and unrestricted prefix witnesses. We claim that one can initialize with
\[
  O_\lambda=\max U+\min F-\mathbf1_{\gamma=0}-\lambda(f_x+f_w)
       \ge H_0-1.2Kz-C,\qquad
       V\ge-C(H_0+Kz+1)                                      \tag{c}
\]
for some \(H_0\ge0\). Simultaneously \(\max_i (U_i-F_i)\le C(H_0+Kz+1)\).
Here V is the potential of pole_transport.md with arbitrary 1-Lipschitz g; its negative part is bounded by 1.9 times the largest discrepancy \(U_i-F_i\). Actual global distance labels from the starting end can replace f at the end of this argument, paying \(\lambda\) times their sum difference.

## Disjoint larger end

Let E be the physical initial region without the terminal arms, as in weighted_first.md. Use **actual maxima** F,U. Write \(a_i,B_i\) for arm minima and maxima for all left marks i. Name the exits x,w with \(F_x\le F_w\). Set
\[
\begin{split}
 R&=(F_x-f_x)/(\lambda-1),\quad Z=f_x-R,\quad P=f_w-R,\quad r_i=R-a_i,\\
 T&=1+|Z|+|P|+\max_i|r_i|+Kz,\\
 E_0&=F_x+\max U-\lambda(f_x+f_w).
\end{split}
\]
Subtract R from all short terminal costs and \(\lambda R\) from all long ones. Thus \(F_x'=Z\) and \(\max U'=(\lambda-1)Z+\lambda P+E_0\). In particular \(E_0\ge-O(T)\) and \(\max U-\min F\le E_0+O(T)\).

**Claim.** There exist \(c,C>0\) such that
\[
                        E_0\ge cT-1.1Kz-C.                    \tag{d}
\]
This implies (c), taking for example \(H_0=E_0+1.1Kz+C\), since (d) bounds T by a constant times that expression.

Suppose (d) fails uniformly. Take \(\delta\to0\), \(K\to\infty\) and \(E_0+1.1Kz\le o(T)-\omega(1)\), using the negation with c decreasing and C increasing. Then \(T\to\infty\), \(z=o(T)\). In what follows divide by T and use limits, suppressing vanishing errors. Interpret assertions with varying indices uniformly, by subselection on any proposed failures. Write \(D_i=Kj_i/T\) for arm losses and \(D=Kz/T\), with j_i the arm damage, so \(D_c+D_d\le D\) for distinct marks. The additional constants and constant times j in (a) are negligible. No boundedness of R/T is assumed in taking limits: it was subtracted before scaling. In particular every three-leg traversal used in (e) or (f) has length O(T) in original units by extending with the endpoint arm and using the bound on the translated maximum.

For each mark i let \(S_i\) be the maximum on x,i in E−w. Then
\[
 Z+r_i\le S_i\le Z+2r_i+D_i.
\]
The lower bound is true for **each** such route and the upper follows by appending its arm. In particular \(r_i\ge-D_i\). The corresponding lower bound for the price from w avoiding x is \(P+r_i\).

For any simple order x,d,w,c with c,d distinct marks, write ξ for the excess of the three legs over \(Z+r_d,P+r_d,P+r_c\), respectively, totaled. It is nonnegative. Appending the arm at c gives
\[
       2r_d-r_c+ξ\le E_0+D_c,\qquad
       S_d\le Z+r_c+E_0+D_c+D_d-ξ .                       \tag{e}
\]
For the order w,c,x,d the analogous total excess ξ′ gives
\[
             S_c\le P+r_d+E_0+D_c+D_d-ξ'.                 \tag{f}
\]
Indeed in the translated units the three-leg bound with the arm at d reads \(\max U'\ge P+2Z+2r_c-r_d+ξ'-D_d\). The sums of E and the two D terms on the right in (e),(f) are at most \(-.1D\). Complementary orders x,d,w,c and w,c,x,d exist for some c,d by the chart and selection arguments of weighted_first.md, which require only connectivity and separator conditions.

### The marks are all rigid at this scale

Use the trimmed connected graph J of E−w supporting x and all marks as in weighted_first.md. A contact h to w from J has minimum k and maximum Q, being a direct edge or through a discarded component attaching only at h in E−w. It has \(Q\ge2k\) in the limit by the physical additive estimate with \(o(T)\) losses; this uses no inductive margin. If it occurs on an order x,d,w,c with ξ zero, then \(k=Q=0\) in scaled units: replace the contact by its minimum and maximum separately. The two uses of w belong to distinct contacts since no contact can be revisited.

* **Two leaf interiors away from x.** For arbitrary c,d there, one from each, both x,d,w,c and x,c,w,d exist by the leaf construction of weighted_first.md. Hence (e) gives \(r_d\le r_c-.1D\) and the reverse inequality. Thus \(D=0\), \(E_0=0\), both r values agree, and \(2r_d-r_c\le0\) makes both zero. All such leaf marks have all their x prices equal to Z and both orders have zero excess.
* **The sole other multiblock case.** There are two leaves with x in the interior of the first. Take d in that same interior, c in the opposite interior with x,d,w,c available by the exit-leaf construction in weighted_first.md. Let t be the maximum price in J from x to the opposite junction. Taking an arbitrary contact in that opposite leaf of minimum k and maximum Q gives
\[
                       S_c\ge t+P+r_c-k,\qquad ξ'\ge Q-k
\]
in a traversal w,c,x,d. For the first use a longest x-to-junction route then a path through the contact site to c. For the second use the longest contact then pass through c, the junction and x to d, as in the cited two-fan argument. Thus (f) gives \(r_d-r_c\ge t+Q-2k+.1D\ge t+.1D\). By (e) this again forces \(D=0,E_0=0,r_c=r_d=0\). In particular the opposite leaf mark is rigid.
* **One block.** It is 2-connected. Take the selected complementary orders. A fan gives an x,d path through c, hence \(S_d\ge Z+r_c\). By (e) we have \(D=0,E_0=0,ξ=0\). A contact to w on this order has k zero in the limit. Its site h differs from x, since the chart already used x at the start. An x,c route through h in J gives \(S_c\ge P+r_c\) by using that contact instead of its initial part up to h. This includes h=c. Hence (f) gives \(r_c\le r_d\). By (e) we have \(r_d\le r_c\) and \(2r_d\le r_c\), again giving both zero.

Every site of J lies on an x-to-rigid-mark route. In one block take d, using a fan through the site. Otherwise root the block tree at x and take a leaf away from x descending past the block of the chosen site, using its rigid mark. In each block an entry-to-exit route through the site exists by 2-connectivity or the single bridge. For the terminal leaf one can choose a route through the site to its rigid mark. Thus **all** marks i have \(Z+r_i\le Z\), so \(r_i=0\) and all x,i routes in J have scaled cost Z. We have Z nonnegative. Also \(B_i-\lambda a_i=o(T)\) in original units for every arm, uniformly, by extending to x and using the clean upper bound and (a).

The selected w,c,x,d order gives \(Z\le P\) by (f). Conversely \(P\le Z\). In one block this was the contact estimate through h. For multiple blocks, choose the contact ending the x-to-w part in a leaf away from x in the two-leaves construction, or the contact beginning the w-to-c part in the opposite leaf in the exit-leaf case. It costs zero in the limit by equality in (e). From x reach that leaf's junction and then its mark through the contact site, giving the same inequality. Thus
\[
                       P=Z>0 .
\]
Positivity follows since the definition of T, \(D=0\) and \(r_i=0\) otherwise give a contradiction. All conclusions above were obtained from the scaled inequalities, so a finite price vanishing in them need not be a zero-length physical arc.

### A contradiction at the far third of a rigid leg

Take the x,d leg of a selected x,d,w,c chart as a path L indexed from x. In scaled units its length is Z, and in E−w every competitor has the same length to vanishing error. There are two possible treatments of the terminal s, after further subselection.

* If R/T stays above a positive constant, (b) and the just proved bound on the arm excess force **every arm** to have internal damage. There are at most z marks. Use E alone, allowing its marks as extra damaged sites, and protect only w.
* Otherwise take \(R/T\to0\) (R is nonnegative before scaling). Then all actual arm minima and maxima are \(o(T)\). Use the physical region with all arms and s and protect s and w. Removing s leaves each arm attached at just one mark, so no new competitor on L results.

In either setting the untouched-interval estimate of damaged_fourport.md applies. A closed strip strictly inside \((2Z/3,Z)\) has \(\Omega(T)\) distinct marked feet. Direct w contacts there are impossible since a proper route from w to d avoiding x costs at least P=Z and the L suffix costs less. Direct s contacts in the second case are impossible by \(f_x/T\to Z\). Every off-L component W with a protected contact accounts for \(o(T)\) L feet. Discard the at most two such components meeting the remaining chart legs d,w and w,c internally, including the site c and its arm to s in the second case. We count contacts to protected vertices in the terminology of the untouched-interval estimate, independent of original left marks. These are connected away from L and the protected sites, separately on the two sides of w.

For one of the remaining W use as labels all its L feet with L coordinates, w if present at coordinate zero, and s if present at coordinate Z. In the latter case use the actual length of L before scaling. Every proper L,L price equals its span in the limit. Every proper L,s price from coordinate y equals \(Z-y\), by prefixing from x, using both clean bounds. Every w,L price to y is at least y by the continuation along L to d and the arm minimum at d. For y=x use only the trivial lower bound. These prices are all \(O(T)\) by the same continuation using \(U_w\) and the arm at d (subtract the common arm charge in the first case). The continuation is simple: a component with an interior L foot cannot meet the open arm at d when s is deleted. Every proper w,s price has lower bound Z by the clean inequality and upper bound \(O(T)\) by \(U_w\). The interior has \(o(T)\) total damage.

Choose a missing bin strictly to the left of the strip and still above \(2Z/3\) if w occurs, or to the right and below Z otherwise. This is possible outside at most two more exceptional W by using four separated bins on each side, exactly as in the alternating reversal of geodesic_poles.md. Both sides of the chosen gap are occupied. Apply weighted_crossing.md (10) with the actual labels. A crossing price is at least twice its span up to vanishing errors. It cannot be L,L or L,s. A w,s crossing gives \(U_x'\ge Z+Z+2Z\) by following the first two legs of the fixed chart and using this crossing, against \(\max U'=3Z\). A w,L crossing to y gives
\[
                     U_x'\ge y+2y+Z>3Z
\]
by the L prefix, this crossing to w, then the retained w,c leg and the arm at c. The last arm in translated units costs zero. All these concatenations are simple by the excluded components and the original chart disjointness. This is the contradiction proving (d).

## Shared larger end

When both exits are marks use just the two arms, with F=U at their prices. The discrepancy is zero and the two independent private lower bounds suffice for (c).

Suppose just a is marked in \(\{a,w\}\). Assume a has core degree two, as in weighted_shared_end.md. This suffices in the minimal-violation application: deleting an arm at a higher-degree mark leaves the core degree at least three at that mark, there are at least two other arms and no damage increases. Use the other hypotheses of that file. In its notation take an outermost marked block in E−w rooted at a, with junction u distinct from a, mark i and a contact from v in the leaf interior (the block's part off u). This contact has disjoint interior from both arms and its interior damage is counted separately. Denote the arm minima at a,i by \(a_0,b_0\), and the contact minimum by q. Write
\[
 p=\operatorname{dist}_{\rm block}(u,i),\quad
 l=\operatorname{dist}_{\rm block}(u,v),\quad
 r=\operatorname{dist}_{\rm block}(i,v).
\]
Let h be the length of a shortest route from a to u through ancestor blocks. Put \(a'=\min(a_0,b_0+p+h)\), so
\[
                     f_a\le a',\qquad f_w\le b_0+q+r .
\]
The second route avoids a since u differs from a. Inside the chosen block there are routes u,i,v and u,v,i of lengths at least \(p+r,l+r\), respectively, by the two-fan argument. This includes i=v with the common site used just once. Note \(p+l\ge r\).

Choose integer lower-bound witnesses A,B,Q on the two arms and the contact so that
\[
 \lambda a'-e_a\le A\le\lambda a',\quad
 \lambda b_0-e_i\le B\le\lambda b_0,\quad
 Q\ge\max(q,\lambda q-e_q),
\]
with nonnegative errors totaling at most \((K+C_1)z+C_1\) by (a), including rounding. They denote prices **at least** the recorded lengths on the respective routes. Initialize by
\[
 \begin{split}
 F_a=U_a&=\max(A,B+r+l+h),\qquad F_w=B+Q+r,\\
 U_w&=\max(F_w,A+Q+r+p+h).
 \end{split}
\]
These updates use true independent arms and contacts. To a, take the direct arm or the arm at i then the reversed u,v,i order. To w, take the i arm and shortest i,v route, or the a arm and the u,i,v order. Only the last of these can use the other exit. In particular
\[
    0\le U_w-F_w\le (1+\lambda)(p+h)+e_i .
\]
Write \(D_0=\lambda(f_a+f_w)\). The required prefix bounds follow from
\[
\begin{split}
 U_w+F_a-D_0&\ge p+l+2h-\delta r-e_a-e_i-e_q,\\
 U_w+F_w-D_0&\ge p+h+q-\delta r-e_a-e_i-e_q,\\
 U_a+F_w-D_0&\ge l+h-\delta r-\lambda(p+h)-2e_i-e_q .
\end{split}
\]
For the second use \(2Q\ge\lambda q+q-e_q\) to avoid a double charge to the contact. For the last use \(a'\le b_0+p+h\). The first gains at least \((1-\delta)(p+h)\) before the losses. The larger of the other two is at least their convex combination with weights .9 and .1 in the displayed order. Since \(l\ge r-p\), for \(\delta\le.05\) the latter gains at least \(.5(p+h)\) before charging at most \(1.1(e_a+e_i+e_q)\). Thus (c) holds with \(H_0=.5(p+h)\) for all sufficiently large K. The convex combination here is only an inequality among separately valid prices.

## Using (c) at both ends

A useful convention if one wants to propagate solely from the left is to end at the last interior pair, before the right-hand larger end, and join with the independently constructed reverse bounds there. The raw join bounds use
\[
               2b\ge S_L+S_R,\quad S=\max U+\min F .
\]
When the two unrestricted maxima prefer the same interface site, the two paths formed by taking that maximum with the other side's clean prefix at that site still work. The alternative bound by adding the two unrestricted prices on the propagated side and two clean prices on the final side supplies an additional term \(\gamma_L-\theta_R\), with \(\theta_R\le\max_i(U_i-F_i)_R\). Thus the positive end cost of V on the propagated side is paid by that join with an extra loss bounded by the right-side discrepancy in (c), upon multiplying the V correction by a sufficiently small constant. In the bare two-mark case the initial witnesses F=U have no such discrepancy. All charged interiors at the two ends and intervening listed steps and gaps are disjoint.
