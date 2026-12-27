# Signed growth of a disjoint pair from private three-contact pieces

Orient disjoint rails A,J in their common through direction. Use actual physical coordinates. A through pair joins the two left ends to the two right ends by disjoint paths in **either** matching. Let K be the increments in total price from the straight pair. Thus \(0\in K\). No sign assumption is needed.

Take k records at distinct A sites \(x_i\), sorted by x, with two distinct actual J labels \(y_i<z_i\) each, from m sites in all. Allow repetition across records. Off the three indicated contacts the records are private and miss both rails. Within a record use an interior 2-connected logical body with distinct sockets u,v,w for the entry, lower and upper exits, and independent links to the three contacts. Alternatively the body may be one common site. Use actual slot choices throughout. The exit links have maxima at most \(J_0\) or full price intervals of width at least \(\delta_0\) times their own maxima. The entry link needs no price bound.

Write
\[
   r=2+\lceil2/\delta_0\rceil,\qquad q(K)=|rK-rK|-1.
\]
Then
\[
              k=O_{J_0}((m+q(K))\log(2+m)).                    \tag{1}
\]
This is a signed count of fixed order. A signed combination is not asserted to be a route. Labels must be actual J sites, so a separator site off J calls for a different test.


## Two crossing tests

Use K also for the local menu in a rectangle consisting of subintervals of A and J containing all tested sites. Actual gains concatenate for rectangles disjoint and in common order on both rails.

For \(i<j\) take arms to \(t_i>t_j\) of prices \(p_i,p_j\). The tail exchange gives
\[
              G_{ij}=p_i+p_j-(x_j-x_i)-(t_i-t_j)\in K.         \tag{2}
\]
For \(h<i<j<k'\) choose four distinct targets with both of \(t_h,t_i\) above both of \(t_j,t_{k'}\). Require
\[
                   t_h<t_i\quad\text{or}\quad t_j<t_{k'}.      \tag{3}
\]
Use all four arms, omitting the two A gaps within the pairs and the two J gaps within the high and low pairs. When \(t_h<t_i\), A left goes via h along the J middle to the larger low label. If it reaches \(k'\) it leaves on A right, while J left goes via j, the A middle and i to J right. If it reaches j it uses the A middle and i to J right, while J left goes via \(k'\) to A right. When \(t_h>t_i,\ t_j<t_{k'}\), h joins A left to J right directly, and the other path goes via j, i and \(k'\). Failing (3) would detach a cycle on the two middles.

Subtract from this gain the indicated single exchanges using the same actual arms. The prices cancel, giving
\[
 G_4-G_{hj}-G_{ik'}
    =2(x_j-x_i+\min(t_h,t_i)-\max(t_j,t_{k'}))\in K-2K.         \tag{4}
\]
The three choices need not coexist.


## Recovering one coordinate

Fix anchors h and \(k'\) before and after the moving records. Use \(z_h,y_{k'}\) at fixed prices. Suppose \(z_h>y_i\) and \(z_i>y_{k'}\) on those records. At i use the lower arm in \(G_{hi}\), the upper in \(G_{ik'}\). Thus with C fixed,
\[
     G_{ik'}-G_{hi}=2x_i-y_i-z_i+P_i^+-P_i^-+C ,
\]
where \(P_i^-,P_i^+\) are its two prices.

Take a simple socket path u via v to w by a two-fan from v to u,w. Choose actual passages. Write l for the common approach to v including the entry and c for the v,w suffix cost. Take \(P_i^-=l+e^-, P_i^+=l+c+e^+\) with the corresponding actual exit prices. Replace just the J gap between both labels by the two exit links and that suffix. It misses A and gives \(U_i=c+e^-+e^+-(z_i-y_i)\in K\). Hence
\[
                  G_{ik'}-G_{hi}-U_i=2(x_i-y_i-e^-)+C.        \tag{5}
\]
Instead take a path u via w to v and its J-only substitution. The same calculation gives
\[
                  G_{ik'}-G_{hi}+U'_i=2(x_i-z_i+e^+)+C.       \tag{6}
\]
These tests may use different internal paths. At a single common socket take c zero.


For an exit with maximum \(p>J_0\), vary that exit alone in the J-only substitution. Then \(K-K\) contains the full centered integer interval through magnitude at least \(\delta_0p\). Thus \(2e^\pm\in\lceil2/\delta_0\rceil(K-K)\) for that exit. This corrects (5) or (6) within \(rK-rK\). For smaller maxima leave error at most \(2J_0\). If the \(y_i\) are nonincreasing, \(2(x_i-y_i)+C\) rises by at least two per step. Thus (5) counts at most \(c_0(q(K)+1)\) records with \(c_0=2\lceil J_0\rceil+2\). The same holds for nonincreasing \(z_i\) by (6).

## Records spanning a common cut

Suppose every lower label is below every upper label. Use the earliest and last records as anchors. Ignore those two. Write n for the number including anchors. Let b be the last record whose lower label differs from \(y_n\), putting b zero if none. All interior records strictly after b have constant lower label, so (5) counts them. Ignore b itself if necessary.

For \(1<i<b\), if \(z_i\le\min_{h<i}z_h\), count this subsequence by (6), as the upper labels on it are nonincreasing. Otherwise choose the earlier minimizer h and use (4) on \(h,i,b,n\), with targets \(z_h,z_i,y_b,y_n\). The first pair is strictly increasing, the other targets distinct. The resulting values
\[
             2(x_b-x_i+z_h-\max(y_b,y_n))
\]
strictly decrease as i increases. This accounts for at most \(q(K)+1\) further records. Thus the entire common-cut family costs \(O_{J_0}(q(K)+1)\).


## Sorting the other records and adding the counts

Start with the full rectangle. Bisect the available J label ranks in each rectangle. First charge all records straddling the cut by the preceding argument. Among the rest call a record low or high according to which half contains both labels. Split their x list after exactly the number of low records. Then there are equally many misplaced high records on the left and misplaced low records on the right. If this count is at most one charge both directly.

Otherwise take any two misplaced high records h,i in order, choosing two distinct high labels, possible because each offers two. For each misplaced low record j choose a later misplaced low record \(k'\) maximizing \(z_{k'}\) if possible. When \(y_j<z_{k'}\) use \(t_j=y_j,\ t_{k'}=z_{k'}\) in (4). Condition (3) holds by its second clause. The values strictly increase with j since \(x_j\) increases and the suffix maximum does not increase. There are at most \(q(K)+1\) such j. The exceptional records, including the last, have strictly decreasing upper labels since \(z_j>y_j\ge\max_{k'>j}z_{k'}\) on this sublist. Charge their number to the number of available labels in the rectangle. This pays for both sets of misplaced records.

Discard the charged records. Recurse on the correctly placed low-left and high-right records, using the appropriate subintervals on both rails. A node with only one available label is empty. A node with a single record can be charged directly. Its within-node menu need not be tested. At one depth the nonempty nodes occupy disjoint rectangles in common order. Thus the local K menus add physically inside the full menu, with straight connections between rectangles. Their signed sets add in the full signed set, purely arithmetically. By integer sumset addition the local \(q(K)\) sum to at most the global \(q(K)\). The available label counts sum to at most m. The depth is at most \(\lceil\log_2 m\rceil+1\) for \(m\ge2\). This proves (1).


## Physical application to a successful pendant

Suppose a private logical connected open component has an entry link at x, exactly one logical link from x into it, and exactly two exit links ending at distinct sites y,z of J. Every logical site of the open component retains its full 3-connected host star. Then it has the socket geometry used above. A two-site component would need at least four outgoing edges by minimum degree. For at least three sites, repeated inward sockets at a site v would leave the remainder behind v and at most one other exterior neighbor. A cut vertex would similarly leave a component with at most one of the three external incidences. Both contradict the host connectivity. Thus the body is 2-connected with distinct sockets. The singleton was treated separately.

In the successful common-label fold for a W₁ arising at a terminal-core bivalent, one physical incidence at x implies one logical entry edge. The two physical incidences at the folded label and two different actual neighbors imply exactly those two logical exits. The test applies when the entry lies on the selected A traversal, the **actual** two exits are on J, and all used supports are private from other traversed parts. A positive lead introduced only by moving an identification in one physical direct slot need not be such a component. Nor does the criterion apply to an exit ending on a discarded internal rail without a separate proof of compatibility.


The same path tests work when there are two logical entrance links from the joint x into the open component, and exactly two other host exits at distinct J labels, as used in [paired section](paired_section.md). Include x and its two links in the body and take u=x, with a trivial approach allowed. The other two sockets cannot coincide: after deleting x and a common inward socket the remaining open sites would have no exit, and a singleton cannot have two links from x by logical simplicity. Removing x itself leaves a connected graph. After deleting an open site any component separated from x must have both exit labels, as otherwise the deleted site and one label would separate it in the host. At least one open neighbor of x still remains. Removing that deleted site and x then separates this latter nonempty portion from the host, again impossible. Thus the enlarged body is 2-connected. In (5) and (6) the v,w suffix does not meet u=x because the chosen directed path is simple and starts there. Consequently the J-only exchange keeps A untouched. A common socket on A, in contrast, would invalidate that exchange.

## Local controls

Run `python -B check_paired_two_label.py`. It checks 243 compatible four-rung choices, rejects the fully decreasing pattern by detecting its detached component, checks 10,000 unequal-exit identities and exercises the bisection charges on 750 finite label lists. These finite controls are separate from the general argument.
