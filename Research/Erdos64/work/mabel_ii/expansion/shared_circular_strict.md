# A strict improvement over two thirds at the top of the cycle spectrum

1 January 2027 UTC. This continues [circular savings](shared_circular_gap.md). Near equality in the rotating-ear test would require three nearly equally spaced positions. Three alternating ears then impose nearly equal prices for every crossing return from a fixed small sector. A fourth external comparison lets us account for the resulting contact losses on one actual long ear. All operations used to obtain a price are on one simple physical cycle.

## 1. Result

Let G be simple, 2-connected, dyadic-free of order \(n\le2N\), for the numerical one-defect test strictly below N. Use the [finite site-deficit bound](../../astra63/site_deficit.md) with its stated dependencies. Let z be the number of sites below degree three. Take a longest cycle S of length m and suppose no simple cycle has saving strictly between W and H, where saving means m minus the length of that cycle, \(0\le W<H\le m\) are integers. Put \(\epsilon=10^{-12}\). Then
\[
 \boxed{\quad W+z+1\le\epsilon m/3
                    \ \Longrightarrow\ H<(1-\epsilon)m/3 .\quad}       \tag{1}
\]
For example with \(W=0\) the next lower distinct cycle length exceeds \((2+\epsilon)m/3\) under this size test. Taking \(H=m\) first ensures there is such a length. The same statement applies at any gap with upper price \(m-W\) in this thin top range. The argument does not fill all lengths in that range.

Use units \(M=m/3\) for lengths and coordinates for the rest of the proof. Thus the circumference is 3, \(w=W/M\le\epsilon,\ h=H/M\), and \(1/M\le\epsilon\). Suppose \(h\ge1-\epsilon\). A real cycle has nonnegative saving in these units, at most w or at least h. All prices below, including lengths of substitutions, are in the same units until the closing degree calculation.

Call an ear crossing when the shorter of its two arc spans minus its price is at least h, as in [the circular proof](shared_circular_gap.md). Thus a crossing starting at x has price p and endpoint y, lifted clockwise, with
\[
                        h+p\le y-x\le3-h-p .                   \tag{2}
\]
We may choose an active start (one incident with a crossing ear) in every interval of length \(1000\epsilon\), avoiding contacts of any specified four off-cycle components and all components Z with \(|Z|+2\ge N\). Here are the counts. The direct small-order case of [§2 there](shared_circular_gap.md#2-one-noncrossing-component-including-the-complementary-arc) is impossible. The circular cover costs at most \(20W+5z\) sites. Use sixteen windows in the passive estimate of §4 there, at cost \(16(W+1)\). Add at most z original low sites. Each specified or excessive-order component has at most \(2W+8\) contacts in four windows of span at most \(3/4<h\). There are at most four excessive-order components. Even including all these contacts the loss is below \(200\epsilon M\). A previously chosen chord requires avoiding only its endpoints if necessary. The test on each component used for contact counts requires only its extreme-contact ear and longestness. In particular all selections below are possible at the stated physical order.

## 2. The first two ears of span close to one

Take a crossing ear of least clockwise span D among both orientations of all crossing ears, with price r. Rotate its start to zero. Write \(d_0=(D+r-h+w)/2\), so \(0\le d_0<0.51\). Choose a crossing start d in \([d_0+\epsilon,d_0+1001\epsilon]\) away from the first component. Its span \(D'\) and price \(r'\) satisfy \(D\le D'\le3-D\). The cycle reversing the middle arc in [the rotation test §5](shared_circular_gap.md#5-rotate-at-the-first-crossing-and-use-a-whole-interval-of-forbidden-starts) has saving
\[
                  2d+D'-D-r-r'\ge 2d+h-D-r>w .
\]
Therefore it saves at least h, and
\[
              D'\ge D+r+h-2d\ge 2h-w-2002\epsilon .
\]
Consequently \(|D-1|,r\le \alpha=3000\epsilon\).

Use the following elementary assertion twice. Suppose a crossing ear starts at 0 and ends at \(D=1+\Delta\), with \(|\Delta|,r\le a\) and \(\alpha\le a\le10^{-5}\). A crossing from \(u\in[10a,1/5]\), to y of price p, using a separate component, satisfies
\[
                         |y-2|\le u-p+2a .                     \tag{3}
\]
Indeed \(0<u<D<y<3\) by (2). The reversing cycle has saving \(u+y-D-r-p\ge2u+h-D-r>w\). Its saving is at least h, giving the lower bound on y, and (2) gives the upper bound. In the other direction a crossing from \(v=D-t\), \(10a\le t\le1/5\), to z' of price q satisfies
\[
                         |z'-2|\le t-q+3a .                    \tag{4}
\]
Reflect the coordinates at D, using \(z'=3+D-y_{\rm reflected}\). Here and throughout, a separate component may be replaced by a chord with the indicated endpoints.

In fact the one-sided improvements
\[
                         y\ge2-18a,\qquad z'\le2+18a           \tag{5}
\]
hold. When comparing (3) and (4) take the two new ears disjoint off S and outside the first ear. If \(y<z'\), their six endpoints occur in order \(0,u,v,D,y,z'\). Use all three ears and keep precisely the S arcs \([u,v],[D,y],[z',3]\). This is **one** cycle, traveling \(0,D,y,u,v,z',0\). Its saving is
\[
                         u+t+z'-y-r-p-q .
\]
By (3)–(4) this lies between \(2(z'-y)-6a\) and \(2(u+t)+5a<h\). Thus \(z'\le y+4a\), also when \(y\ge z'\). For any given first new ear choose the other start with \(t\in[10a,11a]\), so \(|z'-2|\le14a\). Interchanging the roles use \(u\in[10a,11a]\). The available intervals have length at least \(\alpha\). This proves (5) for every indicated ear individually.

Apply this at \(a=\alpha\) to choose a second ear from \(v=D-t\), \(10\alpha\le t\le11\alpha\), to b. It has
\[
                   |v-1|\le12\alpha,\quad |b-2|\le14\alpha ,
\]
and span \(b-v\) and price qualifying for the same assertion after shifting the origin to v, now with \(a=\beta=30\alpha\).

## 3. A forced price near a particular start

Choose an active x in \([0.10,0.11]\) missing the two chosen components and every excessive-order component. For **any** crossing there, to y of price p, take another crossing from \(b-t'\), \(0.10\le t'\le0.11\), to a point c near 0 (using the representative near zero), of price q. Its component is different from all three already in use. Use (3),(5) at the first ear and (4),(5) at the second ear. They give
\[
 \begin{array}{ll}
      |y-2|\le x-p+2\alpha,\quad &y\ge 2-18\alpha,\\
      |c|\le t'-q+4\beta, &c\le19\beta .
 \end{array}                                                    \tag{6}
\]
Thus \(c<x<b-t'<y<c+3\). Use the two new ears and the intervening arcs from x to \(b-t'\) and from y to \(c+3\). This is one simple cycle of saving
\[
                           x-c+y-b+t'-p-q .
\]
It is below h, since it is at most \(2(x+t')+8\beta\). It is at least \(2(y-2)_++2(-c)_+-6\beta\) by (6). It is therefore at most w, giving \(y\le2+4\beta,\ c\ge-4\beta\). By (6) each of \(x-p,t'-q\) is at least \(-4\beta\), and their sum is at most \(22\beta\). Thus, with \(\chi=50\beta\),
\[
               |y-2|,\ |p-x|,\ |c|,\ |q-t'|,\ |b-2|\le\chi.   \tag{7}
\]
In particular every crossing at x ends within \(\chi\) of 2 and has price within \(\chi\) of x. Such a crossing cannot be a chord since its price exceeds \(1/M\).

Fix one such crossing, its actual component Z, and the last comparison ear from \(b-t'\) to c. Holding the latter and both intervening arcs fixed, every proper price between x and y through Z is at most \(x+4\chi\) by longestness and (7). Its shorter arc has length at least \(1.09\), so every such route is itself crossing. Therefore its price is actually within \(\chi\) of x by (7). Fix a shortest such route at price p.

## 4. Paying the missing neighbors on that shortest route

Use the records of [the circular saving proof §2](shared_circular_gap.md#2-one-noncrossing-component-including-the-complementary-arc), which are defined by the rail and contacts without needing any price bound. For each other contact at coordinate \(t\in[0,3)\) and each of its recorded rail coordinates \(0<j<p\), let l be the recorded access cost. The two genuine proper prices are
\[
    A=j+l\le\rho(x,t),\qquad B=p-j+l\le\rho(y,t),
\]
where \(\rho\) is circular distance at circumference 3. The record price need not be part of the previously chosen longest cycle. Both of these ear inequalities follow by separate closures. We count **different j**, so even a large number of direct incidences at one j incurs only one charge.

If \(|t-2|\le\chi\), then \(B\le2\chi\) and \(|j-x|\le3\chi\). Everywhere else the first ear is not crossing by (7), hence
\[
                         \rho(x,t)-w\le A\le\rho(x,t).         \tag{8}
\]
If \(\rho(0,t)\le5\chi\), we have \(B\le p+A\le2x+6\chi\), whereas \(\rho(y,t)\ge1-6\chi\). This forces the second ear to cross in the sense of the gap test, meaning \(\rho(y,t)-B\ge h\). Thus \(B\le7\chi\) and \(|j-x|\le8\chi\).

For \(5\chi<t<1.5+x\) use the **same disjoint external ear** as in §3 from \(b-t'\) to c. Now use it with the ear from t to y of price B, retaining the S arcs \([t,b-t']\) and \([y,c+3]\). The cyclic order \(c<t<b-t'<y<c+3\) is strict, and the new ear has its open part in Z. Thus the saving \(s=t-c+y-b+t'-B-q\) satisfies \(|s-(t-B)|\le4\chi\). Since \(B=p+A-2j\), (8) gives the two tests
\[
        |s-2j|\le6\chi\quad(t\ge x),\qquad
        |s-2(t-x+j)|\le6\chi\quad(t<x).
\]
In the former case \(2j\le2p<h-6\chi\), so \(s\le w\) and \(j\le4\chi\). In the latter case \(s\ge0,\ j\le x-t\) imply \(0\le x-t-j\le3\chi\). The offsets \(x-t-j\) for this latter list are distinct, by the rail injection using the coordinate \(x-t\) going left from x. Indeed two routes at different t are internally disjoint, and the ear between those contacts using the rail has length at most their separation. At the same contact different j give different offsets. The offsets are integer multiples of \(1/M\).

If \(1.5+x\le t<2-\chi\), then \(B\ge A-p\ge3-t-2\chi\), contradicting \(B\le2-t+\chi\). Finally for \(2+\chi<t<3-5\chi\),
\[
     \rho(y,t)< h,\qquad
     |B-(t-2)|\le2\chi,\qquad |j-(2.5+x-t)|\le2\chi .
\]
Here (8) gives \(A=3+x-t\) up to w, proving the j estimate. Thus \(l\ge0.5-3\chi\) and \(2.5-3\chi\le t\le2.5+x+2\chi\). Only one such t can occur. Different labels would supply an ear of price at least \(1-6\chi\) on a span at most \(x+5\chi\). Hence this last class has j in one interval of width \(4\chi\).

All j are thus paid by intervals of widths \(16\chi,4\chi,4\chi\) or by the injective offsets of width \(3\chi\). Allowing rounding, there are at most \(50\chi M\) recorded rail sites. Remove the flagged components and omit the other S sites exactly as in the circular proof. The minimum remains \(pM\), the maximum is at most \((x+\chi)M\), and the terminal deficit is at most \(2+z+50\chi M\le53\chi M\). The graph has order below N by the choice of Z. The site-deficit inequality requires
\[
                   (x+\chi)M\ge 2(x-\chi)M-80\chi M .
\]
This gives \(x\le83\chi\), impossible since \(x\ge0.10\) and \(\chi=4.5\cdot10^{-6}\). This proves (1).

[Run the finite controls](shared_circular_check.py) with NetworkX and Z3. The [receipt](shared_circular_check.txt) covers 68 exact rational implications, including the explicitly impossible coordinate range, 19,281 simple alternating cycles, 777 offset records and 740 tested gaps. These checks do not reprove the finite site-deficit theorem or its dependencies.

[The ten-start certificate](shared_ten_ears.md) uses the inactive-site estimate to raise the leading lower bound on the predecessor to seven tenths, with an explicit additive loss in W and z.
