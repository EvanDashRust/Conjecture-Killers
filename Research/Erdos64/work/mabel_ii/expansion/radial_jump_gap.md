# A factor two for every adjacent gap at the protected price scale

2 January 2027 UTC. We use [the protected interval theorem](restart_power.md#4-physical-implications-and-remaining-gap), either at its original inputs or via [the alternative crossing proof](restart_unweighted.md). The geometry groups the short connections along a **least high** path into at most two families. The access to gaps throughout the price list is important here. No bound on the length of a longest path, or its excess over the current gap, is required.

## 1. Statement

Let X be simple, dyadic-free and 2-connected of order \(n\le2N\), with z sites below degree three. Keep the strict numerical comparison below N and the stated protected interval inputs. Fix any \(c>0\).

* If \(a<b\) are consecutive attained lengths of simple paths at **one prescribed pair** of distinct vertices in X, then
\[
                          \boxed{b\le2a+O_c(z+n^c).}              \tag{1}
\]
* The same holds for consecutive attained simple cycle lengths, also when requiring a **specified edge** on every cycle.
* Let U be a connected open set with exterior labels exactly \(L=N_X(U)\setminus U\). Use simple paths between different labels with nonempty open part inside U. Suppose every such proper price is at most a or at least b, and some high price occurs. If every pair of different labels is connected off U at price at most h, then
\[
                          \boxed{b\le 2a+O_c(z+n^c+h).}          \tag{2}
\]
Here a may be zero, and only the pair of labels of one shortest high path needs the exterior connection. The case \(a=0\) already follows from the direct [terminal crossing argument](protected_interval.md#2-a-prescribed-boundary-cut-with-arbitrary-multiplicities).

In the **first** statement one cannot impose arbitrary other forbidden vertices without paying for their new losses. In (2) it is the gap on the union over the true pairs that permits the label clearance. An assertion about just one specified pair of a many-label proper test would need a different clearance proof.

We will use one integer scale r and constants \(0<\mu\le1/2,\ 0<\epsilon<\mu/10\). Assume that at every pair at X-distance r there are simple paths realizing every integer from \((1+\epsilon)r\) to \((2+\mu)r\), each with its internal vertices strictly in both open X balls of radius r. Here and below take r sufficiently large in terms of these fixed slopes to absorb rounding. We can use any
\[
                       r\ge C_c(z+n^c)
\]
by the cited theorem, increasing \(C_c\) if necessary. For (2) require also \(r\ge h\). All further arguments are finite once this one-scale test is available. An r-step subpath that is a true X geodesic then supplies zero increment, and separately all increments in
\[
                      [\lceil\epsilon r\rceil,\
                                    \lfloor(1+\mu)r\rfloor].
\]
On j independent such subpaths, \(j\ge1\), **every** increment from \(\lceil\epsilon r\rceil\) through \(j\lfloor(1+\mu)r\rfloor\) is available by using some number of the j intervals, since \(2\lceil\epsilon r\rceil\le\lfloor(1+\mu)r\rfloor+1\). In particular the loss at the lower end need not be paid j times.

## 2. The path and the prohibited shortening

Take an actual simple path P of length b and coordinates \(0,\ldots,b\), satisfying the following condition. Any allowed simple route with those same ends that shortens P has length at most a. In the first statement of §1 all routes are allowed. For cycle lengths take a cycle at the upper price, delete the specified edge (or any one edge), and forbid that edge. In this case write \(a,b\) during the proof for the two prices **minus one**, and restore the unit at the end. In (2) use an actual least high proper path P and increase b to that price. Only proper paths are allowed there. We can also allow the hypothesis of no paths of length at most a when an exterior closing path is available.

Fix
\[
                  K=\lceil10^6/\mu\rceil,\qquad R=Kr,
                        \qquad g=b-a .
\]
Suppose for a contradiction
\[
                       b-2a>10^5 R/\mu .                       \tag{3}
\]
Then \(g>a\), and, in particular, \(g>10^4 R\).

Call a **jump** an ear from coordinate x to coordinate y of P with \(x<y\), otherwise off P, costing \(p\le R\) with \(p<y-x\). Exclude the forbidden edge in the cycle case. In the proper test require all non-P sites of the ear to be in U. Substitution gives
\[
                     y-x\ge g+p,\qquad x<a,\quad y>g .          \tag{4}
\]
This applies equally to a chord. The two tips are called the left and right tip. In every case open portions avoid any forbidden vertex or edge by definition.

Here is the extra clearance in the proper test. From an internal P site t with \(R<t<b-R\), no path of price at most R to a **third label**, meeting P only at t and with open part in U, exists. Its two continuations along P would be proper, both shorter than b, and together cost at least b, impossible since \(b>2a\). We will use the same fact at the last P visit when testing a short path.

Consequently from a P site farther in coordinates than \(4R\) from both ends and from every jump tip, all X paths of cost at most R have the following properties. They visit P only at coordinate differences at most the price paid. They avoid the forbidden edge if present, and stay in U in the proper case. To see this, split at visits to P up to any first violation. Before a first shortening, every portion pays its coordinate displacement, so the reached positions remain more than \(3R\) from the ends and every jump tip. A shortening would be a jump. Using the forbidden edge would require an end visit. In the proper case a first arrival at either prescribed label is again a visit to P, while reaching a third from the last visit is excluded by clearance.

## 3. Two families of approximately nested jumps

Order the jumps by
\[
      (x,y)\prec(x',y') \quad\text{if}\quad
       x<x',\ y<y',\ (x'-x)+(y'-y)>4R .
\]
This is a strict partial order. Each comparable pair satisfies
\[
                            (x'-x)+(y'-y)\ge g .                \tag{5}
\]
Indeed if the open ears meet, connecting their left tips and separately their right tips through a meeting gives prices at most \(2R\). Neither side can be shortened at all by this route, since the two sites on that side have coordinate difference less than \(g\) by (4). Thus the displacement sum is at most \(4R\), excluded. Otherwise \(x<x'<y<y'\) by (4). Traverse P to x, take the first ear to y, reverse P to \(x'\), take the second ear to \(y'\) and resume P. This is **one allowed simple path** shortening by
\[
                         (x'-x)+(y'-y)-p-p'>0 .
\]
The saving must be at least g. This proves (5).

A chain of three would have total displacement at least \(2g>2a\), exceeding the range of the left and right tip coordinates combined. Thus split into two antichains, first the jumps with no predecessor, then all others. Ties of either coordinate are allowed within an antichain.

For any sublist of one antichain with spans in \([u,v]\), all its left tips are in one interval and all its right tips in one interval with **summed lengths**
\[
                               \le v-u+16R.                    \tag{6}
\]
Here length is coordinate difference. Indeed if a jump has no smaller span than another, its left tip lies no more than \(4R\) to the right of the other's left tip, and its right tip no more than \(4R\) to the left of the other's right tip. Otherwise they would be comparable. Use intervals bounded by the respective coordinates of a maximum- and a minimum-span jump, extended by \(4R\) at each end. Their total length is exactly the difference of the two spans plus \(16R\). This includes the case of tied spans.

## 4. One physical jump cycle reaches the chosen power

Suppose at least one jump exists. Let m be the minimum jump span. Take D to be the least power of two at least \(m+(K+4)r\), and set \(B=D-(K+4)r\). Choose a jump of **largest span** \(s\le B\), say from x to y, of cost p. In particular the simple cycle consisting of this jump and the P portion \([x,y]\) has price
\[
                           s+p\le D-4r .
\]
All jumps of span at most B have span in \([m,s]\).

Use consecutive whole r-step windows on \([x,y]\), restricting to sites farther than \(4R\) from the jump tips of **all** jumps and from 0 and b. A collection of such windows with disjoint interiors can be taken to have total length T at least
\[
                 s-2(s-m)-(b-B)_+-200R .                       \tag{7}
\]
In fact the tips of jumps with span at most B are covered by four intervals of summed length at most \(2(s-m)+32R\) by (6). In the other antichain from the selected jump, all remaining spans lie in \((B,b]\), so their tips cost two further intervals of summed length at most \((b-B)_++16R\). In the selected jump's own antichain the higher spans have left tips at most \(x+4R\) and right tips at least \(y-4R\). Thus inside \([x,y]\) they require only two end margins of length \(8R\) including their neighborhoods. Expanding the other six intervals by \(4R\) at either end, keeping the end margins, and losing at most \(r+2\) steps per complementary interval proves (7). For example there are at most nine complementary intervals. To ensure a second lower bound, use the fixed grid of consecutive windows starting at x and keep **all** qualifying complete ones. Rounding away grid windows at both ends of each complementary interval loses at most \(2r+2\) per interval, still within \(200R\). The central portion \([a,g]\) has no jump tips at all, so
\[
                                 T\ge g-a-20R .                 \tag{8}
\]
This bound just removes collars at both ends of the central portion and the incomplete grid steps.

Each retained window is a geodesic of X by §2. All its replacements are independent of all the others and of the remainder of the cycle. Here are the disjointness checks.

* A replacement cannot use a P site outside its own open interval internally, since each of its open sites has witnesses of cost strictly below r to both window poles, and the coordinate check in §2 applies to those witnesses.
* If two open replacements intersect, the first left pole and last right pole are connected within price strictly below \(2r\), in violation of the same check. Adjacent windows may use the shared original end.
* A meeting with the chosen jump would connect a tested pole to a jump tip at price below \(r+R/2<R\), impossible by its separation along P. This uses the nearer tip **along the jump**, even if p is near R.

Hence the largest available price using those windows is at least
\[
 \begin{aligned}
       s+p+(1+\mu/2)T
        &\ge 2m-(b-B)_+-200R+\mu T/2 .
 \end{aligned}
\]
If \(b\ge B\), subtracting D leaves at least \(2m-b-(K+4)r-200R>0\) by \(2m\ge2g\) and (3). Otherwise \(D<2m+2(K+4)r\) and (8) gives the same strict conclusion. The original price was at most \(D-4r\), so the integer coverage of §1 supplies D itself on this simple cycle. Thus there is **no jump**.

## 5. A short closing edge or an exterior of cost at most r

In the cycle case, with the deleted edge for closure, take every full r-window on P outside collars of \(5R\) at its two ends. There are no jumps. The very same checks prove independence with the restored edge. In the proper case take a simple external path of length at most h for the closure. All the retained open choices avoid it, since their witnesses stay in U by §2 and the closing path is off U. Again all choices are simultaneous. The selected length T is at least \(b-12R\). On this one cycle the available interval, using §1, starts at most at \(b+r+\lceil\epsilon r\rceil\) and ends at least at \(b+(1+\mu/2)T\). The latter is greater than twice the former by (3). Thus a power of two occurs, impossible. This finishes the last two statements of §1.

## 6. Ordinary terminal prices with no fixed short closing path

Here P is an actual terminal path of X, and the lower price a is attained. With no jump and no forbidden edge the displacement check is global on P. For any path between P sites of price at most R, every consecutive pair of P visits pays its coordinate displacement. Thus total price bounds net displacement, including near both endpoints.

Take an X geodesic Q between the same ends of length \(d\le a\). Call a Q time j near if \(d_X(Q_j,P)\le3r\). At each near time choose one nearest P site and a shortest connector to it. At times zero and d take the original common ends. Put \(M=\lceil1000/\mu\rceil\). Two consecutive near times \(j<k\) cannot have gap \(l=k-j>Mr\).

Indeed let x,y be the respective P tips. The two connectors are disjoint, including their P tips, since otherwise they would join the two Q sites at price at most \(6r\). From each tip trim its connector at the first Q hit. Each trimmed connector is internally disjoint from P and Q. The new Q contacts have coordinates in \([j-3r,j]\) and \([k,k+3r]\) respectively, since Q is geodesic and times strictly between j,k are not near. The part of Q between these new contacts has no internal P visit. To check the short collars, a P site strictly between the first new contact and j would be nearer to \(Q_j\) than the original chosen connector, since the Q-coordinate displacement to the new contact is at most the original connector length. If \(Q_j\) itself is on P the trimmed connector is trivial. The other end works identically. Together the two trimmed connectors and indicated P and Q portions form a simple cycle. The common endpoints of trivial connectors count just once.

Tile the P portion in full r-windows with \(10r\) omitted at each end, doing nothing on a short portion. Tile the Q portion between times \(j+10r,k-10r\) the same way, losing at most one final short remainder. Every window is a geodesic of X. On P the global displacement bound proves the same independence as in §4, and on Q use geodesicity. Each Q-window pole has distance greater than \(3r\) from P, so no open choice of one rail meets the other rail's choices. Every P-window choice avoids the connectors and Q collars, which are within \(6r\) of the two indicated P tips. A meeting would give a path between P sites of length at most \(7r\) against separation at least \(10r\). It also misses the open Q segment between j,k by the near-time definition. The Q choices miss the trimmed connectors by distance along the geodesic Q.

Consequently on a simple cycle the combined selected length T is at least \(l-22r\) and the fixed cost is at most \(60r\), allowing all collars, connectors and remainders. Using the positive interval at **every** selected window gives upper price minus twice lower at least \((\mu/2)T-60r>0\), a contradiction. This proves the gap bound on near times.

Finally thin the near times starting at zero by taking the first one at least \(Mr\) steps later whenever possible, and appending d if necessary. All resulting gaps are at most \(2Mr\). Between consecutive chosen tips on P the walk using their connectors and Q has price at most the time gap plus \(6r\), less than R. The global displacement bound applies after erasing loops. Summing gives
\[
                    b\le d+6r(1+d/(Mr))
                       \le (1+6/M)a+6r ,
\]
contrary to (3). This proves the first statement.

## 7. Scope

Only the full unpunctured, two-connected X is used for the protected interval test. The estimates are effective in a supplied r and \(\mu\), without an absolute evaluation of the threshold r in the ambient order. In particular at bounded z no adjacent gap can have upper-to-lower ratio exceeding two by a fixed positive margin when its upper price is at least a fixed positive power of n. For cycles the same restriction holds even on the sublist through a single prescribed edge. The cost scale \(z+n^c\) need not be negligible relative to a subpower upper price, nor does a ratio close to two alone give an exact power.

[The strict improvement](radial_jump_strict.md) replaces the factor two here by \(2-\lambda\) at the same protected order scale. The [finite controls](radial_jump_check.py) and [receipt](radial_jump_check.txt) exercise reversals, the two-family bound, the surviving clean lengths and trimmed physical cycles.
