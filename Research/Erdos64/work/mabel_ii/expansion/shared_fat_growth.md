# Linear hub load persists for a growing upper tail

2 January 2027 UTC. Use the [rigid occurrence and hub argument](shared_fat_hubs.md) and the [two-level restoration](shared_fat_exact.md). We improve the dependence on the upper price tail. First a family of components using many **different** rail sites must itself be large. Then a second list of temporary labels lets us pay a positive local saving without discarding its whole span.

## 1. Conclusions

Use either the simple terminal prices or the simple cycle lengths of a finite simple dyadic-free graph of order \(n\le2N\), with the numerical one-defect test strictly below N. Take a longest such route of length \(m\to\infty\), and assume \(z=o(m)\) original sites below degree three. Suppose no saving lies strictly between W and H, where
\[
           0\le W=o(m),\qquad H\ge\epsilon m,\qquad B=1+W .
\]
Use all the finite and geometric dependencies of the two preceding notes. Then
\[
 \boxed{\quad
         \Delta(G)\gtrsim_\epsilon m/B^2,\qquad
         B^2\ln^2(2m)=o(m)\ \Longrightarrow\
                             \Delta(G)\gtrsim_\epsilon m .
       \quad}                                                    \tag{1}
\]
Thus when the maximum degree is sublinear in m, a gap with fixed positive relative saving requires \(W+1=\Omega_\epsilon(\sqrt m/\ln m)\). At bounded maximum degree it needs \(W=\Omega_\epsilon(\sqrt m)\), allowing dependence on the degree cap. No sublinear degree assertion is inferred for the unrestricted minimum.

When \(B=o(\sqrt m)\), there are \(\Omega_\epsilon(m)\) arms from different sites of the prescribed longest route to \(O_\epsilon(B^2)\) other actual sites of that route. They have disjoint open parts off the route, starts avoiding the final labels, and prices \(\Omega_\epsilon(m/B)\). When \(B^2\ln^2(2m)=o(m)\), the number of final labels can be taken bounded and the prices \(\Omega_\epsilon(m)\). In a 2-connected ambient graph the [all-scale estimate](radial_uniform_all.md#1-statement-and-order-convention) at \(p=1/(1-\delta)\) therefore gives
\[
             n\gtrsim_\epsilon m^{1+p}/B^p,\qquad
        B^2\ln^2(2m)=o(m)\ \Longrightarrow\ n\gtrsim_\epsilon m^{1+p}
                                                                    \tag{2}
\]
respectively, dropping just the terminal sites of the arms. The first bound of (2) is asserted for \(B=o(\sqrt m)\).

## 2. The count of different starts

Use the deepest rigid occurrence of [the previous proof §§3–5](shared_fat_hubs.md#4-the-deepest-occurrence). Write R for its longest terminal route, of price \(P\asymp_\epsilon m\). A cycle is treated by the initial deletion of one chosen edge as there. Each saving on R lifts to the same saving on the original route. Every simple physical path in this occurrence between skeleton sites has length at most \(5P\). Only \(o(m)\) rail sites are not skeleton sites. Components off R meeting any such site can affect only a further \(o(m)\) sites, because they stay inside the corresponding traversed nonbare slots, poles included. The same holds for chords touching those sites. We will keep only the components and chords with all contacts at skeleton sites.

For any list of f of the kept components the number of **different** R sites among all their contacts is
\[
                        O_\epsilon(f+B^2+B\sqrt m).             \tag{3}
\]
Assign each such rail site to just one of its components. Split R into \(O_\epsilon(1)\) consecutive bins of length below \(H/10\). In one bin consider all closed intervals between two of the contacts of one component for which some proper passage saves positively. Its saving is between 1 and W by the gap. Choose a first interval with least right endpoint b, remove every interval whose left end is at most \(b+W\), and repeat. Since later intervals have right ends at least b at that step, each removed interval meets \([b,b+W]\).

There are at most W chosen intervals in a bin. Chosen intervals are at distances greater than W. Two of their realizing paths in the same component cannot meet internally. Indeed such a meeting would give an ear between the two outer tips of cost at most the sum of the two old spans, saving more than W on a span less than H. This is impossible. Thus all chosen paths have disjoint open parts, and their disjoint rail substitutions give a simultaneous terminal path. A first sum past W would be at most \(2W<H\). This proves the count.

Around each chosen b set aside all sites within \(2B\) of b. This loses \(O(B^2)\) sites per bin. In each remaining consecutive portion each owner has at most two assigned sites. If there were three, a clean ear between the first and last saves positively, by the three-leaf calculation at zero loss. Its interval would have missed every \([b,b+W]\).

At a chosen b count owners having assigned sites on both sides after these exclusions, within this bin. Take one ear per such owner at two assigned sites surrounding b. All tips are distinct and all open parts private. The spans have a common interval of length at least \(4B\). Any two in alternating order would give a terminal path with saving equal to the sum of their individual savings minus twice the overlap. This is negative, impossible. Thus all are nested. The [nested zigzag](shared_fat_hubs.md#5-the-price-and-degree-bill-in-the-rigid-occurrence) is a simple physical path between skeleton sites, so the sum of their prices is at most \(5P\). With k owners their summed spans are at least \(k^2\) by distinct integer tips around b, and their prices are at least half their spans by the common interval. Hence \(k\le\sqrt{10P}\).

One owner appearing in j remaining portions crosses at least \(j-1\) of the chosen cuts, even when the excluded intervals overlap. Count its first portion free and charge each later one to a different intervening cut. This proves (3).

By [the prescribed starting-site test](shared_fat_hubs.md#2-the-off-rail-test-for-a-terminal-path), linearly many rail sites see components with a proper price \(\Omega_\epsilon(m/B)\). For \(B=o(\sqrt m)\), (3) gives linearly many different such components. More precisely we can assign linearly many sites to different components, each site meeting the one to which it is assigned. Assign each site arbitrarily first. The proof of (3) applies to the owners actually used, hence they number \(\Omega_\epsilon(m)\). Pick one assigned site per owner and use the longer-side extension in the cited test. Alternatively take a maximal packing of long ears with distinct tips and components, of size \(O_\epsilon(B^2)\) by the index-sum argument. Its components together touch only \(o(m)\) rail sites by (3). Drop those sites and the selected tips from the available starts, still leaving linearly many. Using (3) again, keep one per different component. Every long partner of a remaining start is among the selected tips by maximality. This gives the first arm assertion and (1) at \(B=o(\sqrt m)\). For a denial of the general first inequality in (1) one necessarily has \(B^2=o(m)\), since \(\Delta\ge1\). This covers all B.

## 3. Paying long positive intervals at their endpoints

For the stronger conclusion suppose \(B^2\ln^2(2m)=o(m)\). We claim that linearly many different R sites meet components with a price at least \(c_\epsilon m\), for a fixed \(c_\epsilon>0\). Suppose otherwise on a sequence with a threshold \(r\to\infty,\ r=o(m)\), above which the number of such sites is \(o(m)\). Keep only the skeleton-contact components and chords of §2. The discarded ones and the long ones cost \(o(m)\) sites, as do the original low sites. The alternating-bin construction of [the terminal version](shared_fat_hubs.md#2-the-off-rail-test-for-a-terminal-path) therefore gives a bin I of order \(a\asymp_\epsilon m\), a fixed-size list Q of far labels outside I, and all its nonrail supports needed to preserve full stars except at \(o(m)\) sites. As in [the exact argument §2](shared_fat_exact.md#2-a-single-rail-and-tests-on-each-component), each retained component has all its contacts in I or Q. Every proper ear through it costs at most r. Keep the original rail. A local chord has span at most \(W+1\).

The change is that \(Wr\) need not be small compared with m. Choose an integer D with
\[
       B\ln^2(2m)=o(D),\qquad D=o(m/B).
\]
This is possible since \(B^2\ln^2(2m)=o(m)\). Use the at most W cuts b found in §2 on the positive intervals in I, including local chords. Every such interval meets some \([b,b+W]\), including any positive interval formed by just two of many local contacts. Every positive interval of span at least D consequently contains one of the two points \(b-D/4,\ b+D/4\) with both its ends at distance at least \(D/8\) from that point, for all large instances. Indeed a point of the interval lies in \([b,b+W]\), at least one of the lengths to its ends is at least \(D/2\), and \(W=o(D)\).

At each of these \(O(B)\) points take a maximal matching of positive intervals of span at least D surrounding the point by that margin, with distinct tips and distinct open components. Two of them cannot alternate, by the same overlap test, since \(D/4>W\). Thus all are nested, their summed prices are at most \(5P\), and each costs at least \(D-W\). Each list has \(O(m/D)\) members. Put their tips in \(U_1\), so
\[
                             |U_1|\ll_\epsilon B m/D.
\]
Discard all their open components at a loss of \(o(m)\) local sites, by (3), since \(Bm/D=o(m)\) and \(B=o(\sqrt m)\). Now treat every incidence to \(U_1\) as a temporary exit. Every remaining positive interval among the remaining local contacts has span below D, by maximality. A component with any positive local pair has a positive extreme pair among its remaining local contacts. Indeed a zero extreme saving forces just two contacts with all prices exact. Thus all its remaining local contacts are within \(D+W\) of a cut b. Discard those components and positive local chords at cost \(O(B(D+W))=o(m)\). Ignore components with no remaining local contact.

Every subsequent component has one remaining local contact or two with all their transits exact. The sites of \(U_1\) are still on the original rail, not new vertices. A chord to \(U_1\) may be kept. It will be charged through the price estimate in §5.

## 4. A second temporary list

Repeat [the individual folds](shared_fat_exact.md#3-a-temporary-list-on-the-rail-itself), with \(Q\cup U_1\) as the current set of labels. Discard the bounded number of excessive-order components. An individual failure gives a power opening of price \(O(m)\) between distinct true labels, internally using at most its two remaining rail contacts besides the private component. At each price choose a maximal list with disjoint contact sets. It has size \(O(|Q|+|U_1|)\) by projection. The projection is simple by doubling a repeated pair and dyadic-free by lifting using disjoint interiors. Its order is \(o(m)<N\), so it is 2-degenerate. Put all their local contacts in \(U_2\), with
\[
                         |U_2|\ll_\epsilon(1+|U_1|)\ln(2m).
\]
After moving these into the temporary labels too, every remaining component with two local contacts has a successful individual fold. It has no incidence to \(U_2\), although it may have exits in \(U_1\). Omit all components no longer touching a local station.

Apply the exact long-substitution and short-block rules of [§§4–6 of the exact proof](shared_fat_exact.md#4-exact-long-substitutions), using the same absolute constants T and K. There is one change to the count of failures. Skip short blocks containing any temporary label of \(U_1\cup U_2\). At each power and in either alternating class of the remaining blocks the openings of failed folds are disjoint off the actual labels. Use the same linear projection, now on \(Q\cup U_1\cup U_2\), still of order \(o(m)<N\). Thus the loss from all these short blocks is
\[
                    O_{\epsilon,K}((1+|U_1|)\ln^2(2m))=o(m).
\]
An interior site of a long interval from \(U_1\cup U_2\) on the old rail need not be retained. Its whole interval is replaced by the actual selected transit, with no use of any folded label on that transit. The proof again gives one rail traversal and at least \(0.95a\) power offers in its local tests. The retained traversals have their true original spans in every block. In particular their visits to the chunk rail are monotone, because the absolute successive displacements sum to the displacement between ends. Their visiting coordinates are the original rail coordinates. Marking the temporary sites costs \(o(a)\), which fits the earlier degree argument.

## 5. Which temporary powers to remove

Index the sites of the selected rail traversal by their unit coordinates on the original I axis, which is possible because every replacement preserves the full span. An offer to \(u\in U_2\) has price
\[
                            |x-u|+O_K(1)
\]
at its station x. Indeed the only possible last component has one retained rail contact, and had two after the \(U_1\) stage. Its true price to u is therefore exact. There is no direct chord to \(U_2\) because positive local chords were discarded before choosing this set. Long blocks have no such exits. This is [the old temporary-label estimate](shared_fat_exact.md#7-restoring-the-actual-endpoints), changing from last contact to station by at most K. It costs \(O_K(|U_2|\ln(2m))=o(m)\) stations.

For \(u\in U_1\) the price at x differs from \(|x-u|\) by \(O_K(W+1)\). For a short-block arm visiting the old rail, the final excursion to u has cost between its span minus W and its span, since both ends are in I and the span is below H. The preceding price is at most \((K+2)^2\) and its last rail site is within K of x in coordinates. A direct chord is included here. It remains to check an arm starting off the old rail and reaching u before its next visit to that rail. This includes **all long-block cases** of this type.

The serving path there uses an exact passage between local rail contacts i and j, \(i<j\). The arm starts at a through site of coordinate \(i<x<j\) and has price l. Using separately the two through-path portions and the arm gives true ears of prices \(x-i+l,\ j-x+l\) to the restored u, since the open arm misses the chosen through path. Both ear prices are at most their respective spans. Thus u cannot be strictly between i and j, by adding. If \(u>j\) use the first comparison, and if \(u<i\) use the second. The saving is at most W since the span is below H. In either case
\[
                         |u-x|-W\le l\le |u-x|.
\]
The use of a coordinate x for an off-rail site asserts only its position on the chosen path. No vertex identification is made. It would be too costly to sum a width W error over all the labels of \(U_1\). We instead use the at most W cuts b of §3. Here is the precise additional count.

* If a short-block arm reaches \(u\in U_1\) from its last rail site v by an **exact** passage of price \(|u-v|\), charge \(O_K(|U_1|\ln(2m))=o(m)\) stations in total. The previous cost and displacement are bounded in terms of K, so each label and power gives only \(O_K(1)\) possibilities.
* In the rest, at a short block take v to be the last rail site of the arm. The interval \([v,u]\) in either order has a positive saving, including for a direct chord. It therefore meets some \([b,b+W]\). We have \(|v-x|\le K\).
* If an arm reaches u before visiting the original rail, take v to be the **nearer end of its underlying exact interval** \([i,j]\) to u. For example if \(u>j\), take \(v=j\). The ear from i to u using the arm has saving \(u-x-l\). The ear from j to u has saving \(u-x-l-2(j-x)\ge0\). Therefore \(0<j-x\le W/2\) and the i to u interval has positive saving. The same is true with i and j exchanged when \(u<i\). This analysis applies also to short blocks.

In the last case pick a cut b whose window meets the positive interval from the farther end to u. If \([b,b+W]\) meets \([i,j]\), charge that **block** directly. For each b this costs \(O_K(B)\) stations: in short blocks, all such sites are within K of this window. Long blocks have disjoint interiors and the charged sites in each are within \(W/2\) of an end. All intervals contained in the window cost at most its sites, and at most two additional intervals cross its ends, apart from endpoint ties which cost at most two more. Thus over the cuts this costs \(O_K(B^2)\). Otherwise the interval from v to u itself meets \([b,b+W]\).

It remains to count stations associated with an interval from v to u meeting a fixed \([b,b+W]\). In every case the interval is realized by an actual ear in the original test, with saving at most W, and
\[
              |x-v|\le K+W,\qquad
                   \big||u-x|-\text{offered power}\big|\le C_K B .
\]
Fix the power and the direction (u to the right or to the left of v). Stations within \(10(K+1)B\) of b number \(O_K(B)\), and when u lies this close to b the power equation gives another \(O_K(B)\) positions. All other intervals straddle b with margin greater than \(2B\). For a fixed direction, if two station coordinates x are separated by more than a sufficiently large constant times \(B\) depending only on K, their v coordinates and their u coordinates are strictly ordered in the same way. Indeed v differs from x by at most \(K+W\) and u differs from x plus or minus the fixed power by \(O_K(B)\). Here the sign agrees with the chosen direction since both endpoints are far from b.

These two intervals use different components or chords. A retained open component belongs to at most one active block. Within one short block the two positions would be at distance at most K. Within one long block the direction fixes its nearer end, and the two sites would be within \(W/2\) of that same end. Thus the two real ear interiors are disjoint. Their intervals alternate with overlap more than W, contradicting the reversal calculation of §2. It follows that only \(O_K(B)\) positions occur for this cut, power and direction. Summing over cuts and powers gives \(O_K(B^2\ln(2m))=o(m)\). This completes the count of offers to \(U_1\).

Delete both sorts of temporary offers. The fixed off-rail label set Q remains. Its power prices are at most \(r+1+(K+2)^2=o(m)\), since their genuine final excursions are in short components. The [final two-image count](shared_fat_exact.md#8-final-count) gives the same contradiction. This proves the claim of §3.

Finally use (3) and the index-sum argument of §2 with threshold a fixed multiple of m. A maximal packing now has **bounded** size, hence a bounded list of tips. The selected components account for \(o(m)\) sites by (3). The remaining linearly many starts supply linearly many different owners, each reaching one selected tip at a linear price as claimed. This proves the second assertions in (1) and (2). The constants depend on the fixed gap fraction and the indicated finite inputs. An unrestricted degree bound or an absolute vertex ceiling is not inferred.

[The additional controls](shared_growth_check.py) and [receipt](shared_growth_check.txt) check 2,256 long interval guards, 2,544 short interval charges, 3,200 owner inequalities, 6,400 ordered station comparisons and 123,858 temporary off-rail prices. The [earlier controls](shared_fat_check.py) cover the actual rigid decomposition, interval routes and zigzags.
