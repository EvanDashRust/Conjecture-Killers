# Equality linkage with two spare bivalents

29 December 2026 UTC. Written proof using the [four-bivalent classification](four_bivalent_equality.md) and its computer-assisted dependencies. The terminals in this note can have arbitrary degrees. The conclusion is about a subgraph and two simultaneous physical paths.

## 1. Statement and pruning

Let G be finite, simple, 2-connected, dyadic-free and of order less than the [one-defect minimum](detour_margin.md) N. Fix distinct sites \(s,t\). Let \(a,b\) be the only bivalents off \(s,t\), and let the shortest and longest simple \(s,t\) lengths be \(d,p=2d-2\).

**Claim.** G contains a subgraph retaining \(s,t,a,b\) with the same shortest and longest \(s,t\) lengths, in which the [four-bivalent classification](four_bivalent_equality.md) applies with \(a,b\) the spares. In particular in G itself two vertex-disjoint paths link \(\{a,b\}\) to \(\{s,t\}\) in some order with total length T satisfying
\[
                          p\le T\le 12d .                       \tag{1}
\]
If the subgraph is of the paired kind one can take \(T\ge p+2\).

Choose a 2-connected subgraph retaining the four named sites, with no bivalents except possibly those four, of least order and then size. Both spares remain bivalent. Its minimum cannot decrease or its maximum increase. By [two spares](two_spare_detour.md) both extrema are unchanged. We work inside the chosen subgraph.

Use the [private-piece classification](four_bivalent_equality.md#private-pieces-and-the-alternatives-before-the-chain). A two-contact piece has surplus \(\sigma=B-2m+1\) at minimum m and maximum B. With zero, one, two internal spares the lower bounds are \(0,-1,-3\), respectively. An ordinary nonedge has surplus at least two and spread at least nine. With two spares and surplus minus three the minimum is at least five.

As there, \(d\ge3\), and a disconnection on deleting \(s,t\) gives the paired case with two ordinary links. Otherwise prune to the [marked core](core_detour.md#core-and-arms) with at least two marks on each side. A side now may have more than two marks. At every left mark i and right mark j, of respective arm minima \(a_i,b_j\) and surpluses \(\sigma_i,\tau_j\), every simple core length h between them satisfies
\[
            z_{ij}=d-a_i-b_j,\qquad
            z_{ij}\le h\le 2z_{ij}-\sigma_i-\tau_j .
\]

The [common-mark and nonchain arguments](four_bivalent_equality.md#two-common-marks) apply with the following checks.

* With two common marks \(x,y\), each gets one spare. The two comparisons still force the bridge \(xy\), a bare arm and an arm of minimum \(d-1\) and surplus minus one at each mark, with the two bare arms on the same side, say right. Any further right mark j would have both \(xj,yj\) lengths at most one by the displayed comparison, giving a square through the right terminal. Since the right marks are just \(x,y\), deleting either leaves a connected core by the surviving-mark property. Thus the core is the single edge and the classification applies.
* With one common mark x select i,j off x in a single leaf interior away from x, or in the sole block, as in [the two orders](spare_detour.md#pruning-and-the-common-marks). The proof uses only those three marks and the two-spare budget. With disjoint marks and no interior separating pair or with a cutvertex, [fixed selection](fixed_chart.md) still supplies the four ports for the same contradiction.

Thus only the separator chain remains. A mark on a side with at least three marks has core degree two. Otherwise deleting that entire arm except its ends preserves 2-connectivity and adds no new bivalent, as in [the interior pair argument](spare_detour.md#the-interior-pair). If any spare disappeared, the [one-spare](spare_detour.md) or [ordinary](full_third.md) estimate would contradict the inherited extremal inequalities. If neither disappeared this would contradict the subgraph choice.

## 2. Charge at a larger end

Use the [separator budget](spare_detour.md#budget-and-ordinary-approaches) with pair resources assigned just once. Write \(f_i,F_i,U_i\) for the clean minimum and maximum and unrestricted maximum, and
\[
 Z=f_1+f_2,\quad H=F_1+F_2-2Z,\quad
 \Phi=\max U+\min F-2Z,\quad\Psi=U_1+U_2-2Z,\quad
 I=\max(\Phi,H+1),\quad O=\min(\Phi,\Psi-1).
\]
At each join
\[
                     O_L+I_R\le-4,\qquad \Psi_L+H_R\le-4.       \tag{2}
\]
The usual [transport](two_spare_detour.md#transport-at-cost-ci) gives \(O\) after a listed step and \(I\) before one at least \(-1-C(i)\), counting i spares charged in that approach, with \(C(0),C(1),C(2)=0,1,3\). These are local inequalities, using the proven private-piece bounds on the present graph. The first and last listed steps are distinct.

Suppose the left end has at least three marks. Take its arms and first region up to its first interior pair, omitting pair resources. This is a listed step. If it uses no spare then \(O_L\ge3\) by [ordinary approaches](spare_detour.md#budget-and-ordinary-approaches), impossible since \(I_R\ge-4\).

If it uses **both spares**, then \(O_L\ge-4\), hence \(I_R\le0\) and \(H_R\ge-2\) by the ordinary dichotomy. Thus \(\Psi_L\le-2\).

* If both exits are marked, an inter-exit path of length \(h\ge2\) gives \(\Psi_L\ge2h-2-3\ge-1\).
* With just one marked exit A, use [the shared-end calculation](high_shared_end.md#one-marked-exit) with its notation \(i,q,r,\lambda\) for the other selected mark, contact minimum, local distance and contact surplus. We have \(U_A\ge f_w+2\), where w is the other exit. This uses only the unique core neighbor of A on this side and the first-pair condition. If the A arm is bare this gives \(\Psi_L\ge0\). Otherwise
  \[
        \Psi_L\ge U_w+F_A-2Z\ge 1+\sigma_A+\sigma_i+\lambda
  \]
  forces the three surpluses to total minus three. Thus A's nonbare arm has both spares and surplus minus three, while i's arm and the contact are bare. Now \(f_w\le1+q+r\) and \(U_w\ge2a_A+2q+r+\sigma_A+\lambda\), so \(\Psi_L\ge q+1+\sigma_A+\lambda\ge-1\).
* For disjoint exits use [the two matching sums](high_large_end.md#the-two-unrestricted-paths) P,Q on selected marks c,d (here d denotes a mark). Then \(\Psi_L\ge\sigma_c+\sigma_d-2+\max(P,Q)\ge-2\) since the larger sum is at least three by square exclusion. Equality forces one bare arm, one of minimum \(m\ge5\) and maximum \(2m-4\), and every proper minimum between the selected marks and exits at most two. Both \(f_i\le3\) from the bare mark and both \(U_i\ge2m-3\) from the long arm, a contradiction.

This rules out both spares at this end.

With just **one spare** the [one-spare first-step estimate](spare_detour.md#a-larger-end-containing-the-spare) gives \(\Psi_L\ge0\) and \(\Phi_L\ge-1\) if either exit is marked. We prove \(\Phi_L\ge-1\) for disjoint exits below as well. Consequently \(O_L\ge-1\), impossible since the opposite side has \(I_R\ge-2\).

Thus both sides have exactly two marks. Their arms need not initially be edges. The [budget at equality](four_bivalent_equality.md#the-budget-at-equality) and the remainder of that classification apply unchanged. Indeed those parts use two arms on each side, their actual private-piece bounds, and degrees at internal sites and at marks in the core. They do not use the two original terminal degrees. All resulting graphs have the two terminals bivalent. This establishes the subgraph conclusion subject to the local lemma.

## 3. Disjoint first pair with at most one spare

Use the setting of [the weighted first interval](weighted_first.md), with at least three left marks, arms from s and first pair \(x,w\) disjoint from the marks. Omit pair resources. Allow at most one spare among the arms and region. We prove \(\Phi\ge-1\).

Suppose \(\Phi\le-2\), taking \(F_x=\min F\). Use E for the region without s and arms. Work with its [trimmed graph](weighted_first.md#branches-after-removing-the-other-exit) H in \(E-w\) supporting x and all marks. From each site h incident to w we count a direct edge as a contact. Each discarded component produces a two-contact transit between w and its unique attachment h to H. A nonedge contact without a spare has spread at least nine. The symbol H in this section denotes a graph, not the budget variable.

For any two distinct marks c,d write \(z_i=f_x-a_i,\ p_i=f_w-a_i,\ S=\sigma_c+\sigma_d\) and let \(S_i\) be the longest \(x,i\) length in H. We have \(S_i\ge z_i\). A traversal in order \(x,d,w,c\), of excess e over \(z_d+p_d+p_c\), gives
\[
              S_d\le z_c-S-e,\qquad
              F_x-f_x\le 2a_d-a_c-1-\sigma_c-e .             \tag{3}
\]
Both follow from
\[
 U_x\ge 2a_c-1+\sigma_c+z_d+p_d+p_c+e,\qquad
 2Z-2\ge U_x+F_x,\qquad F_x\ge 2a_d-1+\sigma_d+S_d .
\]
Likewise any \(w,c,x,d\) traversal whose first leg has excess \(e'\) over \(p_c\) gives
\[
                              S_c\le p_d-S-e'.                 \tag{4}
\]
The excesses are nonnegative. Intermediate marks are allowed. In particular, **any** \(x,d,w,c\) with a bare d arm forces \(F_x=f_x\), since \(a_c+\sigma_c\ge1\).

### Getting a traversal with d bare

If two leaf interiors of H miss x, take any marks c,d in them. Both orders \(x,d,w,c\) and \(x,c,w,d\) exist by [the two-leaf construction](weighted_first.md#two-leaf-blocks-away-from-the-chosen-exit). Thus \(|a_c-a_d|\le-S\). At least one arm is bare since two nonbare arms have total surplus at least one. Choose d bare.

If H has multiple blocks but x is in one of the two leaf interiors, use [the exit-leaf construction](weighted_first.md#the-chosen-exit-inside-a-leaf). For d in the leaf containing x and c suitably chosen in the other one, both \(x,d,w,c\) and \(w,c,x,d\) occur. The latter gives \(S_c\ge t+1+p_c-k,\ e'\ge T-k\), with \(t\ge2\), contact minimum k and maximum \(T=2k-1+\lambda\). Consequently
\[
                    a_c-a_d\le-S,\qquad
                    a_d-a_c\le-S-t-\lambda .
\]
Since \(S\ge-1\) and \(S+\lambda\ge-1\), the first difference must be one and \(S=-1\). The shorter d arm is bare.

Finally if H is a single block it is 2-connected, since it has at least the three marks. Use [the selected charts](high_large_end.md#physical-prerequisites) \(x,d,w,c\) and \(w,c,x,d\). A fan from c gives \(S_d\ge z_c+1\), hence \(S=-1,\ e=0\). If d is not bare then c is bare and d's arm consumes the spare. Both contacts on the first traversal are direct edges by the zero excess. Their two distinct endpoints h in H are different from x. For **each** such h a simple \(x,h,c\) route in H (allowing \(h=c\)) gives \(S_c\ge p_c\), since replacing its prefix to h by \(wh\) gives a clean comparison. But (4) gives \(S_c\le p_d+1\le p_c\). Thus each prefix has length one. The two edges from x to the neighbors h of w give a square.

### The rigid clean graph

We have \(F_x=f_x\). Every arm is rigid by appending a fixed clean suffix. Hence every arm is bare except possibly one rigid arm with the spare, of minimum two by \(B\ge2m-2\).

Let D consist of H, s and all arms. Every vertex lies on a simple \(s,x\) path in D. For H this follows by rooting its block tree at x. Each leaf away from x supports a mark and each vertex of an intermediate block can occur on a passage from its parent junction to the selected child junction or final mark. The same holds in the single-block case. For arm vertices use their two-contact completion. No site other than \(s,x\) can separate these ends in D. A single arm cannot do so. A separating site v in H would give a separator \(\{v,w\}\) meeting all crossings of the original interval, against the first-pair condition. It follows that D is 2-connected. All its \(s,x\) paths have identical length.

The graph \(D-\{s,x\}\) has at least two components. Indeed two internally disjoint \(s,x\) paths exist, both with nonempty interiors. A connection between their interiors missing both ends would give a connector and two switched paths whose total length strictly increases. Call the components branches. Every such branch contains a mark, and corresponds to one component of \(H-x\), since all arms are private and \(E\) has disjoint mark and exit sets.

**Every contact at a site of \(H-x\)** occurs on an \(x,d,w,c\) traversal for some marks c,d. To see this, take that site h in one branch. A simple \(s,x\) path through h gives a mark c and a segment from h to c in this branch, possibly trivial. In a different branch choose a leaf block of H away from x. Its interior contains a mark d and a contact as in the two-leaf construction. Thus from x reach w through d using that branch, and return by the specified contact to h and then c. All these portions are disjoint except at consecutive joins.

For such a traversal (3) gives \(e\le2\) since \(a_d\le2\). Varying any contact transit changes the traversal by its whole spread. Therefore no nonedge contact at such a site can be ordinary. Each internal bivalent of D off \(s,x\) must itself be the spare, be adjacent to w, or lose an incidence into a discarded component at its attachment. The last possibility consumes the spare. Thus **all but at most one** such bivalent are joined to the common actual w.

To finish, consider a branch having no exception. Together with \(s,x\) and its contact edges it is a chain of blocks between these ends, since every vertex is on a passage. Each nonbridge block would be rigid between its chain ends and every internal bivalent would see w. This is impossible by [the rigid-block lemma](apex_width_one.md#rigid-parts). Thus this branch is a path with all internal vertices adjacent to w. It has at most three edges by square exclusion. Consequently the common length is at most three, and cannot be two since two branches would make a square. At length three any two distinct simple \(s,x\) paths must be internally disjoint. They are shortest, so a shared interior vertex has the same position on both, and the remaining two-edge alternatives give a square. Every edge in D lies on some such path by 2-connectivity. Thus there are at least four internal bivalents, of which at most one neighbor of s and one neighbor of x can see w by square exclusion. This contradicts the single exception and proves the local lemma.

## 4. The simultaneous linkage

In the classified chorded hexagon with chord \(02\), terminals \(1,4\) and spares \(3,5\), take \(3,2,0,1\) and \(5,4\). Their combined length is four, equal to p.

In the paired construction let \(u_i,v_i\) be the ends of the two private pieces \(Y_i\), with \(u_i\) on the s side and \(v_i\) on the t side. Write \(w_i\) for their respective spares. The \(u_i,v_i\) lengths have minimum \(m\ge7\) and maximum \(2m\), and \(d=m+2+j\) with j triangular links. In \(Y_1\) take \(w_1\) to \(u_1\) through \(v_1\). In \(Y_2\) take \(w_2\) to \(v_2\) through \(u_2\). Each passage can have length between \(m+1\) and \(6m\). Indeed take a cycle through the two ends of the piece. Its length is at most \(4m\). If the spare is on it choose the arc through the other end. Otherwise take a fan from the spare to two distinct cycle sites, meeting the cycle only there. Its combined length is at most \(2m\), since the resulting cycle ear is part of some simple end-to-end path. For feet on one end-to-end arc replace the intervening segment, and for feet on different arcs use the prefix of one and suffix of the other. Use a foot different from the desired destination and then proceed on the cycle through the other end. The lower bound follows from the final end-to-end portion.

Complete the first passage to s and the second to t, taking the longer available lead on each link. Their combined additional cost is \(2+2j\). No resource is shared, since the two passages use distinct pieces and distinct links. Thus \(2m+4+2j\le T\le12m+2+2j\), proving (1). Extra edges or vertices of the original G do not affect either path.

[Finite controls](check_equality_linkage.py) check the labelled equality and linkage tests through order eight, selected bare-arm disjoint first regions and the [large-activation aperture](dominant_linkage.md) endpoint arithmetic. The [receipt](check_equality_linkage.txt) is a check on the stated finite inputs only.
