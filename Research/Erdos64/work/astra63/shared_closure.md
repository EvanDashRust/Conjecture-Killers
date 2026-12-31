# Excluding the equal intersecting parents of Pass 651

31 December 2026 UTC. This finishes the unrestricted-degree **four-bivalent strict-window problem**, subject to the reduction and finite checks of [Vivian 651](https://github.com/EvanDashRust/Conjecture-Killers/blob/680fef98/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-651.md) and the local checks below. It does not finish the Erdős–Gyárfás conjecture. The first cutoff at 683 in [the shorter calculation](shared_window.md) is superseded here.

## 1. Result and the last case

Write \({\cal W}\) for the lengths strictly between \(D/2\) and \(2D/3\) for some power of two D. A finite connected simple graph of minimum degree at least two with at most four bivalents, having neither a dyadic cycle nor a cycle in \({\cal W}\), is one of the following.

* A triangle.
* Two disjoint triangles joined by a single bridge edge.
* Two triangles sharing one vertex and otherwise disjoint.

In particular the only 2-connected possibility is a triangle. No order or degree ceiling is assumed. By Pass 651 we need exclude only the following case. The graph has four bivalents and a pair of edge-disjoint **intersecting** cycles A,B covering all vertices, of equal length
\[
                 m=4a-1,\qquad D=6a-2,\qquad
                 a=3,11,43,171,683,\ldots .
\]
D is a power of four. Every common site has degree four, with all its incidences used in the two cycles. The remaining edges form a matching on some private sites. Its edges between the parents are seams and the others private chords. Write \(l_A,l_B\) for their respective private chord counts and \(b_A+b_B=4\) for their bivalent counts.

Call a length forbidden if dyadic or in \({\cal W}\). The following useful intervals are entirely forbidden:
\[
                  [(3a-1)/2,2a-1],\qquad [3a-1,m-1].
\]
The case \(m=11\) is handled directly in §7. For now \(a\ge11\).

## 2. Consecutive contacts on one parent

A contact of A is a common site or a seam tip. Map it to itself or its seam partner, respectively, on B. These images are distinct. There are \(u_A=2l_A+b_A\) noncontacts. Each A edge between two contacts gives a proper B-ear by using the seams at its private ends. With p its length and d the shorter B span, we have
\[
 \begin{array}{ll}
 d\le p:& (p,d)=(2,1)\text{ or }(3,3),\\
 d>p:& a+p+1\le d\le(3a-3)/2-p
               \quad\text{or}\quad 2a-p\le d\le 2a-1.            \tag{1}
 \end{array}
\]
Here \(p=1,2,3\). In the first row use simplicity, square and pentagon exclusion on \(d+p\), and edge-disjointness at \(p=d=1\). In the second use \(m-d+p\) and \(d+p\) against the two displayed intervals. Call the rows near and far. Each private B chord also satisfies the far row with \(p=1\).

Two near A edges cannot meet at an A-private position. Otherwise take the two-edge A segment as one B-ear using just the seams needed at its outside ends. With both ends shared the displacement on B is two and the ear costs two, giving four. With one shared the displacement is two or four and the price three, giving five or \(m-1\). With neither shared the displacement is six and the price four, giving \(m-2\). These are all forbidden. We used that the two displacements add or subtract on B, with different images and with \(m\ge43\). Since there is no near edge between two shared sites, every run of near edges has length at most two.

Let \(v_A\) be the size of a maximum matching of far edges on A. Then
\[
                              m\le4u_A+4v_A .                     \tag{2}
\]
At most \(2u_A\) edges have a noncontact end. In a run of q far edges, count q plus at most two immediately following near edges at cost \(q+2\le4\lceil q/2\rceil\). At most \(u_A\) further near runs follow segments touching noncontacts. The case of all far edges uses \(m\le4\lfloor m/2\rfloor\), and all near is impossible.

The B-ears from this matching have disjoint closed supports. The A-private sites they use are distinct, their B tips are distinct by injectivity, and no such tip is on a private B chord. Combine these ears with all private B chords. Give weight two to each price-one record and one to each price-two or price-three record. If U bounds the resulting weight on either parent, then
\[
                       2l_B+v_A\le U,\quad 2l_A+v_B\le U,
                       \qquad 2m\le16+8U.                       \tag{3}
\]
The last inequality adds the two versions of (2). The opposite-parent estimates are separate physical tests. We never combine both original parent arcs through common sites.

## 3. Doubled centers and clusters

Orient each of the records on B along the shorter span, starting at x. Give it doubled center \(c=2x+d\bmod 2m\). Call records in the first range of the far row ordinary and those in the second long. For two records put
\[
 h=\text{circular distance of their centers},\qquad
 b=|d_i-d_j|,\quad s=d_i+d_j,\quad P=p_i+p_j .
\]
Their unwrapped intervals have endpoints \((c-d)/2,(c+d)/2\). We use \(s<m\). Equalities \(h=b,s\) are excluded by endpoint disjointness. If \(h<b\), the intervals nest and give a cycle of length \(b+P\). If \(b<h<s\) they interlace, giving lengths \(h+P\) and \(m-h+P\). If \(h>s\) they are disjoint and using both ears instead of their spans gives \(m-s+P\). These formulas hold also across the origin by lifting the centers at distance h.

In particular, within any center window of diameter \(a+2\), the intervals always overlap and
\[
         h\ne b,\qquad h<b\text{ or }h\le P,\qquad
                \max(h,b)+P\text{ is not forbidden}.            \tag{4}
\]
For an interlacing pair the second condition uses \(m-h+P\ge3a-1\). We will also need the following two implications for more distant centers:
\[
 \begin{split}
 h>a+2 &\ \Longrightarrow\
   h\in [a+P+1,(3a-3)/2-P]\ \cup\
       [2a-P,2a-1+P]\ \cup\ [(5a+1)/2+P,m],\\
 h\ge2a+6 &\ \Longrightarrow\
    \min(h,s)\ge(5a+1)/2+P .                                   \tag{5}
 \end{split}
\]
Indeed \(b<a\). In the interlacing case apply the two forbidden intervals at both \(h+P\) and \(m-h+P\), noting that \(h> a+2>P\). In the disjoint case \(s\ge2a+2+P\), so \(m-s+P\le2a-3\). It must be below \((3a-1)/2\), giving \(s\ge(5a+1)/2+P\). The second implication now follows since \(P\le6\).

Suppose \(a\ge43\). Work with the ordinary records first. Form clusters by circular center distance at most \(a+2\). This relation is transitive. Indeed all ordinary spans lie in a common interval of
\[
                             w=(a-7)/2
\]
values. By (4), two close centers have distance bounded by \(\max(6,w-1)\), less than half of \(a+2\). Each cluster therefore has a common lift to a window of that smaller diameter. For long records the same reasoning works separately with just three span values.

There are at most six ordinary clusters and at most six long clusters. Choose one representative per cluster of a single kind. All circular gaps are at least \(a+3\), so at most seven representatives fit. With seven, every two consecutive gaps have sum at least \(2a+6\) and at most \(2m-5(a+3)<m\). Thus each sum is at least \((5a+1)/2+2\) by (5). Twice the circumference \(2(2m)\) of this center circle is too small for the seven sums.

In each ordinary cluster i write
\[
            u_i=\min(d-p),\qquad w_i=(3a-5)/2-u_i .
\]
The actual spans in the cluster use at most \(w_i\) consecutive values, since they are between \(u_i+1\) and \((3a-5)/2\). In particular \(1\le w_i\le w\). For any two **nonconsecutive** clusters in cyclic order, representatives from them have distance at least \(2a+6\) by counting intervening gaps. Take representatives attaining their minima \(u_i,u_j\). Then (5) gives
\[
                         w_i+w_j\le(a-11)/2 .                    \tag{6}
\]

## 4. The range \(a\ge171\)

Under (4), the weight in any interval of t span values within one cluster is at most \(t/2+3\). The [local table](check_shared_closure.py) checks this for \(1\le t\le20\) and gives at most ten at \(t=20\). Partition longer intervals into twenty-value blocks and one remainder. For long records use the sharper table value four at three span values. The table construction is given in §7.

For \(k\le3\) ordinary clusters, their total weight is at most \(3w/2+9\). For \(4\le k\le6\), sum (6) over all nonconsecutive pairs to obtain \(\sum w_i\le k(a-11)/4\). The ordinary weight is at most \(3(a-11)/4+18\). Add at most 24 for long records. Both resulting bounds U satisfy \(16+8U<2m\) already at \(a=171\) and for all larger a, contradicting (3).

## 5. The range \(a=43\), ordinary weight at most 30

Here \(m=171\) and the center circle has circumference 342. For an ordinary cluster i define
\[
             z_i=\max(d+p),\quad \sigma_i=z_i-u_i,\qquad
             r_i=\max(c+p)-\min(c-p)
\]
in a lifted window as above. Write \(q_i\) for its weight. The [ordinary table](check_shared_closure.py) using just (4) gives
\[
\begin{array}{c|rrrrr}
 w_i &1,2&3,4&5\text{--}9&10\text{--}13&14\text{--}18\\ \hline
 q_i\text{ at most}&2&3&5&8&10 .
\end{array}                                                    \tag{7}
\]
The same upper bounds apply with \(\sigma_i-1\) in place of \(w_i\): translate all d by \(63-z_i\), and all centers by the same amount. The parities and (4) remain valid and the new \(d+p\) maximum is 63. In particular \(q_i\le\sigma_i\). For \(w_i\le6\), weight at least five requires a price-one record. For \(w_i\le13\), weight at least eight also requires a price-one record. These are two additional table checks.

For at most three ordinary clusters we are done by (7). For four or five use \(w_i+w_j\le16\) on nonconsecutive clusters. For four, group opposite pairs. The two weights sum to at most 13 by (7). For five, if any width is at least 14, its two nonneighbors have weights at most two each, and its two neighbors have total at most 13. Otherwise at most two widths are at least ten, and any two such are consecutive. A total over 30 therefore requires exactly two consecutive clusters of weight eight and the other three of weight five. Each of the latter is nonconsecutive to at least one of the former, hence has width at most six. In particular every cluster has a price-one representative. All have \(u_i\le57\), and \(z_i\ge62\). For the latter observation, weight five requires \(\sigma_i\ge6\) and \(w_i\le6\), and weight eight requires \(\sigma_i\ge11\) and \(w_i\le11\) since it has a nonneighbor of width at least five. Recall that \(u_i=62-w_i\).

Call a gap between successive cluster representatives primary if in the first interval of (5). With five or six clusters a gap is less than 171 since each other gap is at least 46. Being primary is independent of the choice of representatives: a change in one cluster moves a gap by at most 17, whereas the first interval ends at most at 61 and the second starts at least at 80. Change one representative at a time.

Here is a three-record calculation used twice. On any two consecutive primary gaps take arbitrary representatives \(1,2,3\) in order, with \(h=c_3-c_1\) in the unwrapping. Then
\[
       \max\{h+p_1+p_3,\ d_1+p_1+d_3+p_3\}
                               \le63+(d_2-p_2).                  \tag{8}
\]
Each successive pair interlaces, since the primary gaps are at most 61 and each span is at least 45. Write \(x_i,y_i\) for starts and ends in increasing order on each side. The three intervals together fit into one circle without wrapping in these coordinates, since \(h\le122\) and \(d_i\le62\). Their endpoint order is either
\[
            x_1,x_2,x_3,y_1,y_2,y_3
                \qquad\text{or}\qquad
            x_1,x_2,y_1,x_3,y_2,y_3 .
\]
Joining consecutive pairs starting at the first in this list gives a single simple cycle using all three ears. Its length is
\[
             \max\{h,d_1+d_3\}-d_2+p_1+p_2+p_3 .
\]
Indeed in the first order the three gaps sum to \(d_1-d_2+d_3\), in the second to \(h-d_2\). This length is at most 82: \(d_i+p_i\le63\), \(d_2-p_2\ge44\), and the two primary upper bounds give \(h\le126-p_1-2p_2-p_3\). Lengths from 64 through 85 are forbidden. This proves (8).

With five clusters and the weight profile above, choose price-one representatives first. A primary gap is at least 46 and a nonprimary gap at least 84. Three nonprimary gaps are impossible since \(3\cdot84+2\cdot46>342\). Thus two primary gaps are consecutive. Apply (8) after choosing the outside records attaining their \(z_i\)'s and the middle one attaining its \(u_i\). It would give \(124\le63+57\), impossible. This finishes the case of five.

With six clusters every gap is primary. Indeed each two successive gaps have sum at least 92 and at most \(342-4\cdot46<171\), so at least 110 by (5). A nonprimary gap of at least 80 would make two of those sums at least 126. That would require \(4\cdot110+2\cdot126>684\).

Apply (8) at every triple. The representatives can be changed independently in each test. First take outside maxima of \(c_3+p_3\) and minima of \(c_1-p_1\) with the middle minimum of \(d_2-p_2\). Sum around the circle, counting the wrap at the last two triples. Then use the two \(d+p\) maxima instead. This gives
\[
           684+\sum r_i\le6\cdot63+\sum u_i,\qquad
                  2\sum z_i\le6\cdot63+\sum u_i.
\]
Hence \(2\sum\sigma_i+\sum r_i\le72\). Each \(r_i\ge2\), so the total ordinary weight is at most \(\sum\sigma_i\le30\), as claimed.

## 6. Remaining numerical comparisons

For \(a=43\) the direct circular calculation of §7 bounds the combined weight of **all long records** by ten. With §5 use \(U=40\) in (3), but \(16+8\cdot40<342\). For \(a=11\), use the direct calculation on **all** records giving \(U=8\), but \(16+8\cdot8<86\). The only remaining length \(m=11\) has the separate graph enumeration below.

## 7. Scope and replay of the finite checks

Use Python 3.10 or later with assertions enabled, with [the local routines](check_shared_window.py) beside [the main script](check_shared_closure.py).

~~~sh
python -B check_shared_closure.py
~~~

**Short tables.** For §4 translate the least span to zero and the first center among those of least span to zero. Every new center has the parity of its new span. Every difference of centers is at most six or below the corresponding difference of spans by (4). Thus for a table on t consecutive span values the centers needed are in \([-\max(t,6),\max(t,6)]\). List every candidate compatible with the initial record for each possible price of that record. Use maximum-weight clique on the pair conditions (4), deleting or taking one candidate, saving equal subproblems. This is an upper bound, without presuming every clique is realizable.

At \(a=43\), to bound weight in an ordinary cluster at width at most w use
\[
         62-w+p\le d\le63-p,\qquad c\equiv d\pmod2 .
\]
The cluster lies inside eighteen consecutive doubled-center coordinates by §3. By rotation take their first coordinate zero or one. Use the same maximum-weight clique. Above width thirteen the universal twenty-value bound ten is enough. The two extra tests omit price-one records.

**Direct circular calculations.** List every \((c,d,p)\) in the selected range on the full circle with \(c\equiv d\bmod2\). Discard pairs with any shared tip or a forbidden pair cycle from §3. The pair rule is also checked against the actual alternating-arc test at each possible pair up to rotation. At every larger chosen subset, including those of size three, place its \(2k\) tips in actual circular order. In a cycle using those k ears and otherwise only parent edges, the remaining edges are one of the two pairings of consecutive tips around the circle. Use either pairing when together with the ear matching it makes one circuit. Check exactly its length, including all ear prices. Only prohibitions on these genuine cycles of the parent and the private ears are used.

For the enumeration fix a record of least price and rotate its center to zero or one, with no restriction on the order of the other records. Branch on taking or excluding each remaining pair-compatible choice. The exact maximum weight in the remaining **pair** graph, ignoring all higher tests, is an upper bound for pruning. The main search then tests every subset of at least three ears at its last addition if its branch still has a chance to exceed the claimed bound. There are 1,026 long records at \(m=171\) and 344 records in total at \(m=43\). The [receipt](check_shared_closure.txt) gives the search counts.

**Intersecting 11-cycles.** Fix B and use any shared site as position zero of each cycle. Extend A one step at a time. A successive site may be an already present B vertex not yet assigned to any A position or seam, a new private vertex joined to such a B vertex by its seam, or a new noncontact. Close the final A edge. If there are u noncontacts on A then there are u on B, so a total of \(u-2\) private chords is required since precisely four bivalents remain. Try all matchings of that size between noncontacts on their respective parents. A private chord can only have span five by checking its own two cycles. Each test edge inserted between existing sites is tried only if it is new and if every simple path joining its ends before insertion avoids making a forbidden cycle. These tests are exhaustive ordinary depth-first traversals. An edge to a fresh private vertex cannot itself close a cycle. All tested exclusions persist under later insertions because physical vertices are never merged after they are chosen. There are no surviving completions.

The finite tables and last graph search are computer-assisted, not formal proofs. They do not replace the preceding hand arguments or the earlier small cases in Pass 651.
