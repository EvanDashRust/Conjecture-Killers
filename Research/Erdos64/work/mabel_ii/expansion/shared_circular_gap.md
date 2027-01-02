# Circular savings at an arbitrary longest cycle

1 January 2027 UTC. This is a cycle version of [the central-gap proof](central_gap.md). The scale of interest can be much smaller than half the circumference. We charge all genuinely noncrossing components, even a component whose contacts are not contained in a semicircle. For a crossing component we control individual contacts that cannot themselves make a large saving. The choices in the two-component comparison and in the interval cover are always made on a single physical cycle.

## 1. Setting

Let S be a longest simple cycle, of length m, in a finite simple 2-connected graph G. Denote circular distance along S by \(\rho\). A proper ear has different ends on S, all its open vertices off S and no edge of S. A chord counts as an ear. For a price r of such an ear between x and y put
\[
                         s=\rho(x,y)-r .
\]
This is a saving of an actual cycle, closing by a complementary S arc. It is nonnegative by maximality. In fact **both** closures are possible and \(r\le\rho(x,y)\). Suppose there is no simple cycle with saving strictly between W and H, meaning no length in \((m-H,m-W)\), for integers \(0\le W,\ H>2W\). An ear is crossing if \(s\ge H\), and a component off S is crossing if some ear through it is crossing. Other components and chords are noncrossing. Call an S site active if it is an endpoint of any crossing ear or chord.

For the volume-free count below assume G is dyadic-free of order at most \(2N\), with z sites below degree three, using the numerical one-defect convention. Take \(H\le m\). The main consequence, proved in §5, is
\[
                  \boxed{\quad 3H\le m+80(W+1)+12z.\quad}       \tag{A}
\]
In particular the second-largest different cycle length, if it exists, is at least \(2m/3-O(1+z)\), using \(W=0\). At an arbitrary pair of consecutive cycle lengths \(a<b\) take \(H=m-a,\ W=m-b\). This is stronger near the maximum than the bound obtained by fixing one edge in advance. At \(z=o(m)\) there is a second length eventually: otherwise one could use \(H=m,\ W=0\) in (A).

For \(H\ge4(W+1)\) we also obtain
\[
      \boxed{\quad m-\#\{\text{active sites}\}
                     \ll W+z+1+\frac{m(W+1)}H .\quad}           \tag{1}
\]
Thus if \(z=o(m),\ H\to\infty,\ W=o(H)\), almost every S site itself has a genuine return across a gap of size at least H. It does not suffice for this statement that the site see some component carrying a remote return.

## 2. One noncrossing component, including the complementary arc

Take a noncrossing component Z and contacts x,y of largest circular separation D. There are at least two contacts by 2-connectivity. Take a shortest x,y ear through Z with open sites \(v_j\), \(1\le j<p\), where \(p=D-\sigma,\ 0\le\sigma\le W\). Suppose first \(|Z|+2<N\). Let \(z_Z\) count its original low sites.

Use the flags of [the linear saving proof](central_gap.md#4-the-whole-span-is-paid-by-the-saving-of-one-ear): in Z off the open rail flag each component touching any other S contact. Assign it to just one such contact u and record \((u,j)\) for each neighboring rail site. Also record every direct incidence of another contact into the open rail. Keep one route of length l per distinct record. Its open part misses the rail. Records at distinct u have disjoint open parts. A route followed by either portion of the rail gives a true ear.

Use a separate S coordinate on each of the two arcs from x to y. For a contact u on an arc of length A write t for its coordinate from x there. We have
\[
                   \rho(x,u)=t,\qquad \rho(u,y)=A-t.
\]
This is automatic on the shorter arc. On the longer arc, \(A=m-D\), both relations hold by maximality of D: a value \(t>m/2\) gives \(m-t>D\) for a strictly intermediate u, impossible, and likewise for \(A-t\). It follows that
\[
      t-W\le j+l\le t,\qquad A-t-W\le p-j+l\le A-t .
\]
In particular
\[
           l\le t-j\le A-p-l,\qquad
                      |2(t-j)-(A-p)|\le W.                      \tag{2}
\]
For two records on the same arc with \(t<t'\), joining via the rail gives \(l+l'+|j-j'|\le t'-t\). At the same contact different j give different offsets. Thus the integers \(t-j\) are distinct **on each arc**. There are at most \((\sigma-1)_+\) on the shorter arc and at most \(W+1\) on the longer arc. The second inequality of (2) is essential when \(m-2D\) is large.

Remove all flagged components and the S contacts other than x,y. Retain all internal edges of the remainder of Z and its real incidences to x and y, with no direct edge between x,y. The graph is connected because each component off the rail had an edge to the open rail. The terminal minimum remains p and the maximum is at most D. Only recorded rail sites, the two ends and earlier low sites cost deficit, since other off-rail survivors have all stars. Every open rail site keeps degree at least two. By [site deficit](../../astra63/site_deficit.md) its terminal deficit k therefore satisfies
\[
     k\le 2+(\sigma-1)_+ + W+1+z_Z,\qquad
                  D\le 2\sigma-1+\lfloor3k/2\rfloor .           \tag{3}
\]
In particular \(D\le 5W+4+2z_Z\). A contact on the open longer arc requires \(m-D\le2D\), and therefore implies \(m\le 15W+12+6z_Z\). In this event (1) holds trivially.

Otherwise all contacts lie in the chosen shorter closed arc. The \(W+1\) term in k can be dropped, giving
\[
                             D+1\le5(\sigma+z_Z).              \tag{4}
\]
For \(\sigma\ge1\) this follows by substitution. At \(\sigma=0\) (3) gives \(D\le2+\lfloor3z_Z/2\rfloor\). With \(z_Z=0\) the only possibility is \(D=p=2\), excluded by the square formed with the two S edges. This verifies (4) also at zero. For a noncrossing chord \(D+1\le3\sigma\) follows from \(\sigma=D-1\ge1\).

## 3. The exceptional orders and the circular cover

On any closed S subarc of at most half the circumference in which the extreme contacts of one component have span below H, there are at most \(W/2+2\) such contacts. This is the [ordered forest proof](central_gap.md#3-only-linearly-many-contacts-in-each-noncrossing-component), since a clean path from the first to the last there has price at least its span minus W. The same calculation works without the span bound when the component is noncrossing. It uses no order hypothesis. Therefore one can pay the noncrossing components of order \(|Z|+2\ge N\) directly. There are \(O(1)\) of these by \(n\le2N\) at large N (small N gives bounded m), and their contacts number \(O(W+1)\) in two semicircles.

For all remaining noncrossing components and chords use one interval from (4) apiece, unless the direct conclusion of §2 already held. In any sublist of disjoint closed intervals, all the chosen **shortest ears** work together on S, since their open portions lie in different components or are empty and all intervals are disjoint. The resulting routing is one simple cycle. In particular at a first step exceeding total saving W the saving would be at most \(2W<H\), impossible. Thus such a sublist has total saving at most W.

To cover the union of the circular intervals, choose an inclusion-minimal subcover. At most two members cover any one site: among any three meeting there the extremal left and right extents in a lift around the site cover the third, or one interval contains another. Cut at a uniformly random S edge and ignore intervals using that edge. The remaining closed intervals are linear of depth at most two, hence two disjoint classes by sorting their left endpoints. Their total saving is at most \(2W\). Each interval is retained with probability at least one half, so the original subcover costs at most \(4W\). By (4) it covers at most \(20W+5z\) sites. This counts actual vertices, not the number of incidences at them.

## 4. Contacts of crossing components with no incident crossing ear

Call a contact v passive at a crossing component Z when no ear at v through Z has saving at least H. Take one crossing ear through Z with ends x,y, shorter span \(D\le m/2\) and price \(r\le D-H\). In coordinates \(x=0,\ y=D\), v must belong either to \([0,D]\) or to its antipodal translate by \(m/2\), each trimmed by \((H-W)/2\) at **both** ends. Half-integer coordinates are allowed in this assertion.

Indeed attach v as a leaf to the open part of the crossing ear through Z. Its tree distances to x and y are between their respective circular distances minus W and those circular distances. Their difference in absolute value is at most r. Thus
\[
                    |\rho(x,v)-\rho(y,v)|\le D-H+W.
\]
The asserted two windows follow immediately by the two circular distance functions. In particular from v the crossing contacts are in opposite directions by shortest S arcs, each at a distance of at least \((H-W)/2\).

Two passive contacts in any one interval of length at most \(H/4\) have separation at most W. First suppose they use the same component. They lie in the same one of its two windows, since the intervening gaps are at least \(H-W\). Attach both contacts as leaves to one tree extending the crossing ear. On the first window the [four-point calculation](central_gap.md#1-a-purely-geometric-statement) applies directly. For the antipodal window write the two coordinates as \(m/2+u,m/2+v\), \(0<u<v<D\), and \(\Delta=v-u\). The larger of the two sums of opposite contact distances in the circle is \(m-D+\Delta\), the other \(m-D-\Delta\). Their tree values lose at most \(2W\) each. The third sum in the tree is at most \(D-H+\Delta\), using the actual crossing ear and the upper bound on the distance of the two passive contacts. Since \(m-D\ge D\) and \(H>2W\), at \(\Delta>W\) the first sum is uniquely largest, impossible. This is the same tree identity even if the two contact approaches merge. These tree distances are individual ears, with no simultaneous use of intersecting routes.

For different components take nearby passive sites \(u<v\), using lifted integer coordinates. At v use the crossing endpoint i on its left within distance \(m/2\), at u use the crossing endpoint j on its right within distance \(m/2\). By the trimming and \(v-u\le H/4\), we have \(i<u<v<j\) and \(j-i\le m-(v-u)<m\). Take the ear from i to v through the second component, follow S **backwards** to u, use the other ear to j, then follow the rest of S from j to i. The open ears are disjoint and off S. The two arc portions are disjoint. This simple cycle has length at least
\[
                 m-(j-i)+(v-i-W)+(v-u)+(j-u-W)
                                      =m+2(v-u)-2W .
\]
Maximality gives \(v-u\le W\) again.

Partition S into \(O(1+m/H)\) consecutive windows of length at most \(H/4\). All passive contacts together occupy \(O((W+1)(1+m/H))\) sites. Every site of degree at least three has a chord or an incidence into a component. Combining §3 with this count and the original z losses proves (1).

## 5. Rotate at the first crossing and use a whole interval of forbidden starts

It suffices to consider \(H>m/3,\ H\ge4(W+1)\), \(m>15W+12+6z\) and \(N\ge4\). Otherwise (A) follows directly. The bounds in §§2–4 give at most
\[
             20W+5z+4(W+4)+12(W+1)+z=36W+6z+28                \tag{5}
\]
inactive sites. Here use at most four exceptional components of order at least \(N-2\), and partition the cycle into at most twelve intervals of span at most \(H/4\) by half-open real-coordinate windows. If no active site exists then (A) follows from (5) and \(H\le m\).

Among **all oriented crossing ears**, chords included, minimize clockwise distance from start to finish, reading both directions as possibilities for each ear. Rotate S so the chosen start is 0. Write D for its end coordinate and r for the price of that chosen ear. Then
\[
                        H+r\le D,\qquad D+r\le m-H .
\]
Consider every integral start d in the open interval
\[
                  \frac{D+r-H+W}{2}<d<
                             \frac{D+r+2H-m}{2}.               \tag{6}
\]
It has \(0<d<H/2\). Suppose it has a crossing ear of price \(r'\) in a **different** component or along a chord, with clockwise distance \(D'\). If the original was a chord, no component has to be avoided. Then
\[
                 D'\ge D,\qquad H+r'\le D',\qquad
                                        D'+r'\le m-H .
\]
Consequently the four endpoints are cyclically ordered
\[
                             0<d<D<d+D'<m.
\]
The real cycle goes from 0 by the first ear to D, backwards along S to d, by the second ear to \(d+D'\), and along S forwards back to 0. It is simple because the two rail pieces are disjoint and the two open ears are disjoint off S. Its saving is
\[
                             s=2d+D'-D-r-r'.
\]
It satisfies
\[
                     2d+H-D-r\le s\le 2d+m-H-D-r .
\]
By (6) we have \(W<s<H\), impossible. Thus **all** starts in (6) must be inactive or belong to the one first component. Minimality of D gives the order of endpoints. Only one ear price in the first component was ever fixed.

By §3 the first component has at most \(2W+8\) contacts in four intervals of span at most \(m/4<H\). The length of (6) is \((3H-m-W)/2\). Using (5) and allowing one for rounding yields
\[
                     3H-m\le 77W+12z+74 ,
\]
which proves (A). For a single missing dyadic P with no other information, taking \(W=m-P-1,\ H=m-P+1\) gives no useful bound in (A). The result concerns large gaps immediately below the upper end.

[The strict sequel](shared_circular_strict.md) improves the coefficient of the maximum by an absolute amount in the thin upper range. [Run the finite controls](shared_circular_check.py) with NetworkX and Z3. The [receipt](shared_circular_check.txt) covers 68 exact rational implications, including the explicitly impossible coordinate range, 19,281 simple alternating cycles, 777 offset records and 740 tested gaps. These checks do not reprove the finite site-deficit theorem or its dependencies.

[The ten-start certificate](shared_ten_ears.md) uses the inactive-site estimate to raise the leading lower bound on the predecessor to seven tenths, with an explicit additive loss in W and z.
