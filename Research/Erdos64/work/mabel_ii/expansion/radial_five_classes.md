# Every short edge class through length five has at least three low sites

1 January 2027 UTC. This strengthens [the elementary rank bound](radial_five.md) to the **incidence** rank. We work with actual edge classes even if the selected short cycles in one class miss some cycle directions in it. The proof is local and uses [the pentagon analysis, §§2–5](radial_five.md#2-the-shared-paths). There is no comparison guard.

## 1. Statement and conventions

Let G be a finite simple graph with no C4 or C8 and with independent high sites (degree at least four). Let C be a nonsingleton edge class under chains of simple cycles of length at most five meeting on edges. Use just its own edges and incident vertices. In this paper high, low, and physical degree within this class refer to C. Put \(z_C=\#\{v:d_C(v)=2\}\). Then
\[
                     z_C\ge3,\qquad |V(C)|\le 9z_C .                 \tag{1}
\]
Every vertex in C has degree at least two. We prove in §7 that, for the whole graph of order n with c components, \(z=\sum_v(3-d_G(v))_+\) and [incidence rank](radial_rank.md#1-statements) \(g_5\),
\[
                   \boxed{ n\le54(g_5-c)+27z . }                    \tag{2}
\]
In particular at the ordinary order-then-edge minimum the short classes at this scale need incidence rank at least \(1+n/54\). A connected dyadic-free graph of minimum degree two and with at most two bivalents must have \(g_5>0\) under high independence. In particular the conclusion can be used on the physical graph of any such body before adding a marker.

Use all triangles and select pentagons extending them to a basis for the short-cycle span. This gives exactly the original edge classes. Indeed restricting the sum for any short simple cycle to a single class in the selected system gives an even edge set. No proper nonempty subset of a simple cycle is even. Thus an omitted short cycle cannot cross classes of the selected system. If C has no selected pentagon, it is a single triangle by square exclusion and (1) holds. Otherwise take the pieces H of [the three component types](radial_five.md#4-the-three-component-types), defined on selected pentagons alone.

## 2. Recording the triangles

A **seam** is a triangle containing edges of two different pieces. Its two edges used by these pieces meet at a high site s, the seam center. Their other ends are nonhigh and so the third edge lies in no piece. Indeed another piece incidence at either such end would make it high. An end other than s is cubic, with two edges in its own piece and the third edge of the seam. In particular it occurs in only one piece.

At every piece H adjoin the edges and sites of each non-seam triangle containing at least one H edge. Denote the result by K. Different K have disjoint edge sets and every site in each has degree at least two there. Two of them can meet only at high sites. All edges of C are now accounted for, including the separate third edges of seams. The graph J with these K as nodes, connected by one edge per seam at its two pieces, is connected. Indeed the selected cycles are connected by edge overlap, every triangle touches a pentagon, and no two triangles overlap in an edge. Parallel edges are provisionally allowed.

Use \(d=d_J(K)\) locally. A **demand** of K is a degree-two site in K other than the center or other end of a seam edge at this piece. A demand is either physically low or shared with another K at a high site. Indeed an incidence with a different seam's third edge alone is impossible by the description of its nonhigh ends. Every physical low site is a demand and belongs to just one K. Write \(z_K\) for the count of these low sites belonging to K, so \(\sum_K z_K=z_C\).

Here are the basic estimates. The local descriptions proving them follow in §3.
\[
 \begin{gathered}
 d\le2,\qquad \#\{\text{demands of }K\}\ge3-d,\\[2mm]
 z_K>0 \ \Longrightarrow\ |K|\le6z_K+3-d .                         \tag{3}
 \end{gathered}
\]
In particular J is a path, a cycle or a single node. Throughout, two high sites joined by a two-edge path have a common **nonhigh** intermediate site. Such a site belongs to only one K. Two different K cannot both have such a two-step connection between the same two high sites by square exclusion.

## 3. Local lists

The triangle restrictions are [the six-cycle and seven-cycle tests](radial_five.md#5-triangle-charges-on-a-piece). In counting demands, whenever a triangle uses only one H edge and is not a seam, it contributes a new bivalent tip in K. The verifications below include distinctness of these tips.

### Single pentagon

At most two pentagon edges are triangular. Their triangles have distinct third sites off the pentagon. At most two original sites per such edge cease to be demands, while every non-seam one adds a tip. This gives the first two estimates in (3), and \(|K|\le7-d\).

### One shared path

Write the shared path as \(u-w-v\) and the k returns as \(u-x_i-y_i-v\). Without a chord among returns there is at most one triangular return edge in total, by taking any two returns together. All remaining triangular edges are on the shared path. They lie with that possible return edge in one selected pentagon, so there are at most two in all. Outside tips are genuinely new. For a return edge, the site w would give a chord of its pentagon, and any third site on another return would give a chord among returns. For a shared edge, all other H sites are on a pentagon with it. Distinctness follows within the common pentagon. Of the \(2k+1\) original bivalents, at most two are covered by a triangular return edge and at most one by all the shared-path triangles. If \(h\le2\) edges are triangular, at most \(h+1\) bivalents are covered. Counting the \(h-d\) extra tips gives at least \(2k-d\) demands.

With a chord, say \(x_1x_2\), its triangle at u covers \(x_1,x_2\). At most one further triangle touching H occurs. For \(k\ge3\) it can only use the shared path. At \(k=2\) it either uses that path or one other return edge. This follows from the same six-cycle test and the two-triangle limit on each pentagon. In either case the extra triangle, if present, covers at most one further original bivalent and its third site lies outside H. Hence \(d\le1\) and there are at least \(2k-1-d\) demands.

Here \(|K|\le 3+2k+2-d\). At \(k\ge3\), the two ends u,v are high, so all \(2k\) sites \(x_i,y_i\) adjacent to them are nonhigh. Any not touched by a triangular H edge must be low. At most two return edges are triangular, giving \(z_K\ge 2k-4\). This proves the size estimate of (3), including at \(k=2\) whenever \(z_K>0\).

### Two shared paths

Write the paths as \(u-c_1-a,\ u-c_2-b\), with private edge ab, and the returns as \(u-x_i-y_i-a,\ u-w_j-z_j-b\), with counts \(m,l\ge1\) and \(t=m+l\). The center u is high. The return and ab edges can only be triangular via one of the chords
\[
                          x_i w_j,\qquad y_i b,\qquad z_j a .
\]
Only one such chord is possible. Every seam is therefore on the central pentagon and \(d\le2\).

A triangle using an edge of a shared path has third site outside H. For \(u-c_1-a\), any other site on a pentagon with that path is excluded by inducedness. For edge \(u c_1\) the opposite site \(w_j\) would make an outside detour on the seven-cycle through the two returns and ab, and \(z_j\) would give a second triangle at \(u z_j\) through \(w_j\). For edge \(c_1a\), a third site \(w_j\) would be high next to the high site u, while \(z_j\) would make a square \(a-c_1-z_j-b-a\). The other side is symmetric. The tips are distinct by the central pentagon.

If the chord \(x_i w_j\) occurs then \(m=l=1\). Neither edge on \(u-c_1-a\) can be triangular, by the seven-cycle
\[
                          u-c_1-a-b-z_j-w_j-x_i-u
\]
and the tip exclusion just proved. The opposite path works likewise. Both \(c_1,c_2\) are therefore low, since they are adjacent to u. Without this chord every \(x_i,w_j\) is low by the same reasoning, as no edge of H at any of them is triangular.

There are originally \(2+2t\) bivalents, and at most two can lose demand status through triangles. A tip chord \(y_i b\) or \(z_j a\) covers just one and allows only one additional triangular edge on the central pentagon. A chord \(x_i w_j\) covers two and allows none. With no chord at most two shared-path edges are triangular, each covering just one bivalent. Thus there are at least \(2t\) demands, and \(z_K\ge t\). The estimate \(|K|\le7+2t-d\) concludes (3).

## 4. Reach from one seam

Fix a K incident to a seam centered at s. For **high** sites of C in K other than s, the following exhaustive rules hold.

1. Every such site has distance two from s in K except possibly one farther site. A farther high site requires \(d=1,\ z_K\ge1\). There are just two possibilities for this site, in the sense of the two shapes listed below.
2. When \(z_K=0\), K is a leaf of J of order at most seven. It has two demands, both shared high sites, reached from s at distance two and also by paths of length four in K. They have a mutual length-four path in K through s. These two demands and s are its only possible high sites.

Here are the details.

* On a pentagon \(s-a-b-c-d'-s\), take \(sa\) to be the seam edge, using \(d'\) for the fourth site after s. The only possible farther high site is the outside tip on \(bc\), in which case \(d'\) is low, adjacent to high s. This is the **first far case**. At \(z_K=0\) there must be two disjoint triangular edges, since otherwise two adjacent untouched bivalents would both have to be high. They have to be \(sa,cd'\) since \(d'\) is nonhigh. Then b is high, so neither c nor \(d'\) is high, and \(cd'\) is not a seam. Write w for its tip. The demands are b,w. Paths of length four are \(s-d'-w-c-b\) and \(s-a-b-c-w\). The two-step routes via a and \(d'\) have separate middle sites.
* With one shared path, first suppose \(k\ge3\). Then the center can only be u or v, since all other H sites are adjacent to one of them. All H sites are within two steps. A possible extra tip on a shared-path edge is adjacent to a high site. A tip at \(x_i y_i\) is within two of either end, and any other return tip is adjacent to a high site. This case already has low sites.
* For \(k=2\) and the chord \(x_1x_2\), the only extra triangle is the seam. Up to exchange of 1 and 2 the possibilities are on \(uw,vw,v y_1,x_1y_1\), with centers respectively \(u,v,v,x_1\). The center in each case is forced because it already has degree at least three before the seam's third edge and therefore must be high. All sites are within two. A seam at \(vw\) forces \(y_1,y_2\) low, and one at \(v y_1\) forces \(w,y_2\) low. A seam at \(uw\) leaves demands \(y_1,y_2\), reached in four steps via the other return and v. At \(x_1 y_1\) the demands are \(w,y_2\), reached by \(x_1-x_2-y_2-v-w\) and \(x_1-u-w-v-y_2\). In the last two possibilities the demands' two-step routes have distinct middle sites. No further high site is possible, since every other site is adjacent to one of the three high sites when the demands are both high.
* For \(k=2\) without a chord, one return has no triangle incidence at either of its two internal sites. They are adjacent so at least one is low. A seam centered at u or v has all H sites within two, and any other triangular tip farther than two is adjacent to a high end, as above. A seam on an edge at u or v must have that end as center since it becomes high. This leaves a seam at \(x_1 y_1\), centered at \(x_1\) after relabeling. Only \(y_2\) can be a farther high site. A shared-path triangle would make either u or v high, impossible next to \(x_1\) or a high \(y_2\), respectively. Its tip cannot be high either. Thus when \(y_2\) is high this is the **second far case**, with demands \(x_2,y_2,w\) and \(x_2\) necessarily low.
* With two shared paths there are always low sites. The seam center belongs to \(\{u,a,b\}\) since \(c_1,c_2\) are adjacent to high u. From u every H site is within two, and so is every other possible tip. From a, all H sites except possibly the \(w_j\) are within two, and those are adjacent to high u. A new tip farther than two could occur only on \(u c_2\) and is likewise adjacent to high u. Exchange a,b for the last choice.

When \(z_K=0\), concatenating the separate two-step routes in the listed cases supplies the mutual path in rule 2. In particular each of the two high demands requires a second K somewhere in the actual class.

## 5. A node with no low sites forces a long path of pieces

Assume first that J has more than one node. Call a node with \(z_K=0\) full. It is a leaf by §4, so if there is one then J is a path. Start at a full leaf F with seam center s and consider a demand x of F. It belongs to some later node K.

We first account for distances **through the intervening nodes**. Let t be the center of the seam entering K. In each intervening node the incoming and outgoing seam centers are either identical or connected by a two-edge path, by §4 since the node has degree two. Thus through at most two intervening nodes s and t are joined by a path of length \(h\in\{0,2,4\}\), removing repetitions and using length zero at equal ends. Its intermediate sites on each two-edge segment are nonhigh and belong to exactly that node. Its only possible high sites, including s and t, all belong to the node next to F, except possibly t. No demand of F can equal a high site belonging to that neighbor when it has degree two in J, since two-step routes from s in the two pieces would give a square.

If \(x=t\) and the number of intervening nodes is at most three, the same construction gives \(h\in\{2,4,6\}\) since \(x\ne s\). At \(h=2,6\) add the two-step route in F. At \(h=4\) add a four-step route. The only issue for the last sum is a high site internal to the h-path that might also be the other demand of F. It must be joined to s by two steps in a different K, so cannot equal that demand by square exclusion. Thus we get a square or octagon.

Next suppose \(x\ne t\), at distance two in K from t, with at most two intervening nodes. If \(h=0\), the two connections to x make a square. If \(h=4\), add the two-step connections in K and F, obtaining eight. If \(h=2\), use the two-step connection in K and the four-step connection in F, again obtaining eight. The latter is simple since t is reached in two steps from s outside F so cannot equal the other high demand of F. For \(h=4\) the high site halfway to t likewise cannot be x. Every nonhigh internal site in each connection is private to its K, including those in F.

Consequently among the next three nodes after F, a demand can be shared only at a farther high site as in §4. Such a site requires a leaf and there is at most one there. Since F has two demands, the path has **at least five nodes**. If both leaves are full and there are just five nodes, the two demands of F must both belong to the opposite leaf. Neither can equal its seam center t by the \(x=t\) argument with three intervening nodes. Thus these are also the two demands of the opposite leaf. The two mutual four-step paths from §4 would give an octagon, since their interior nonhigh sites are private and \(s\ne t\). Equality \(s=t\) would already have given a square using either demand. Hence two full leaves require **at least six nodes**.

## 6. The remaining small cases

Suppose \(z_C\le2\). There can be no full node in a nonsingleton J by §5, since all but at most two nodes would be full. A singleton J has no shared demands and at least three demands by (3). Thus J has exactly two nodes, each with one low site.

For a double edge between the nodes, every high site lies within two steps of either seam center in each node. The two centers must coincide, and there can be no other common high site, by square exclusion. But each node has at least two demands. Indeed for a single pentagon the two seam edges are adjacent, leaving two sites. The chord case with one shared path cannot support two seams, and in all other cases the stronger demand counts of §3 suffice. This is impossible.

For a single seam, write s for its center. Each node has at least two demands. Any additional common site is high and must be farther than two from s in at least one node. Use the two far cases of §4.

If one is the pentagon case with the far tip w shared, its only high sites are s,w, since they cover all remaining sites by adjacency. Thus just one demand in each node can be shared. Each node must have exactly two demands. By §3, for a leaf with two demands it is either the pentagon with disjoint triangular edges or the \(k=2\) chord case. In the far pentagon there is a four-step route \(s-a-b-c-w\). In any of the other listed cases with a shareable demand there is a four-step route to it by §4, including the other far pentagon if applicable. The two routes share only their ends. This would give eight.

Otherwise every additional common site comes from the second far case. Such a node has three demands, so needs at least two shared demands. Thus both nodes have this form and each has the two shared demands \(y_2,w\). Write primes for the other node. We cannot have \(w=w'\) since that would give two different two-step paths from s. Hence \(y_2=w'\) and \(w=y_2'\). The paths
\[
                   s-u-x_2-y_2-v-w,\qquad s-u'-x'_2-y'_2
\]
are internally disjoint, since the only common sites besides s can be the two shared demands. They give an octagon. This finishes the proof of \(z_C\ge3\).

## 7. Summation on the physical sites

Write b for the number of nodes of J and f for the number of full leaves. In the case \(b=1\) we have \(z_C\ge3\) so there is no full node. For each full leaf the size estimate in (3) may be restored by adding five to its right side, since \(|K|\le7\) there and \(d=1\). Thus
\[
             \sum_K |K|\le 6z_C+3b-2(b-1)+5f .
\]
To count physical vertices subtract at least \(b-1\) for the identifications along a spanning tree of J. In addition subtract at least f for the two demands at each full leaf. Indeed neither demand occurrence in that leaf has participated in any tree identification. Each has another occurrence of the same physical site. Merging s such remaining claims at one site costs at least \(s/2\) identifications, even for one claim since it is shared. We obtain
\[
                         |V(C)|\le6z_C+3+4f .
\]
At \(f\le1\) we have \(z_C\ge3\), while at \(f=2\) we have \(z_C\ge4\) by §5. This proves (1).

For (2) let R be the number of nonsingleton classes. For each vertex v let h count those classes containing it, s count incident singleton edges and a count the classes among h where v is bivalent. Put \(z_v=(3-d_G(v))_+\). Then
\[
                 a+{\bf1}_{h=0}\le 2(h+s-1)-s+z_v .
\]
For \(h=0\) use \(s=d_G(v)\), for \(h=1\) a bivalent costs either a singleton or a deficit, and for \(h\ge2\) use \(a\le h\). Let \(Z=\sum_C z_C\) over nonsingletons and let \(n_0\) count sites in none of them. By [the incidence rank identity](radial_rank.md#4-the-incidence-graph-and-the-open-chains), summation gives
\[
          Z+n_0\le2(g_5-c)+2R+z,\qquad Z/3+n_0\le2(g_5-c)+z ,
\]
since \(3R\le Z\). Thus \(n\le9Z+n_0\le27(2(g_5-c)+z)\), as claimed.

[The structural checks](radial_five_check.py) and [receipt](radial_five_check.txt) independently recover short classes, seam centers, demands and the two ranks on 957 test graphs, including all eligible nonempty atlas graphs and long chains of pentagons. Five chains have a genuinely full leaf whose two otherwise missing incidences are supplied at distant physical identifications. These fixtures check the distinctions in §5. They do not supply counterexamples to dyadic exclusion, and only lengths four and eight are tested here.
