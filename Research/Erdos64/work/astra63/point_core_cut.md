# Protecting a dense incidence system with unrestricted point degrees

31 December 2026 UTC. This is the core estimate used for [single-site labels without an ambient logarithm](point_label_projection.md). The graph in this note only records incidences. Its vertices called points may have arbitrarily large degree. The remedy for losing many neighbors on deletion of such a point is to restore sparse sets **by name** across many small components. Their other lost neighbors have a bound of 36 per component.

## 1. Data

Let \(B\to\infty\), \(h=\lfloor B^{.95}\rfloor\), \(\tau=10^{-16}\),
\[
        k=\left\lfloor B^{1-\tau}/(4h)\right\rfloor,\qquad
        f(x)=x/\log_2(2x).
\]
Use bins of two kinds, ordinary bins and points. There are records with two or three different bins each, exactly one of them a point. Each ordinary bin has at most B records. A pair of bins belongs to at most h records. Give each record mass \(1/h\). Use induced systems on bin sets, retaining all records with all their bins present. As in [the signed core](SignedTripodCore.md#1-dense-core-and-incidence-expansion) let F have minimum order \(u\ge400\) subject to mass at least
\[
                               k\big(2(u-100)-f(u)\big).       \tag{1}
\]
Use the shadow graph on bins, joining two different bins when they occur in a common record. Let I be the bipartite incidence graph with a vertex for each bin and one for each record.

Here we consider the large-order case
\[
           \log_2 u>B^{10^{-10}},\qquad
           R=\max(B,\lceil\log_2(2u)\rceil) .                   \tag{2}
\]
In particular \(u\ge R^{4000}\) for large B. Suppose the following estimate holds for F, at every fixed C, uniformly over choices of the set D:
\[
 \begin{split}
 |D|\le \exp\big((\log(2R))^C\big),\quad D\text{ a set of points}
      \quad\Longrightarrow\quad
 \#\{\text{records meeting }D\}=O(u B^{1-2\tau}).              \tag{3}
 \end{split}
\]
The exponent on R in this condition is fixed before taking large B. Its numerical value can be very large.

Then I has vertex expansion at least \(c/R^4\) for an absolute \(c>0\). Consider any induced E in I omitting \(O(R^{504})\) vertices with this same expansion up to a constant factor. Call a bin of E protected when it belongs to the giant after any further at most twelve vertex deletions that miss that bin. Then all but \(o(u)\) bins are protected and
\[
            \#\{\text{original records with some bin unprotected
                      or missing}\}=o(u B^{1-\tau}).            \tag{4}
\]
The estimate is uniform in E. We count missing record vertices themselves separately, at most \(O(R^{504})\).

## 2. Expansion

All bin degrees in records exceed kh by deleting one bin. In fact \(u=400\) is impossible by the pair bound, and the increment of \(2(u-100)-f(u)\) from \(u-1\) to u exceeds one. Each bin therefore has more than k different neighbors in the shadow. For \(1\le x=|X|\le u/2\), with shadow boundary of size \(y\le x/2\), the two smaller systems on X with its neighbors and on the complement of X cover all records. Both have order at least 400 by the degree bound. Thus
\[
    2(y-100)> f(x+y)+f(u-x)-f(u)\ \gtrsim\ x/\log_2^2(2u).
\]
Use \(x+y\le3u/4\) in the first logarithm. In particular deleting up to twelve incidence vertices cannot separate the surviving bins: the smaller bin side would have had at most 36 outside neighbors in the shadow, accounting also for all feet of deleted records.

For a set V of incidence vertices, put \(Y=\partial_I V\). Let X be the bins in V and Z the bins outside both V and Y. Shadow adjacencies between X and Z use records in Y, since such a record cannot be in V. Thus the smaller of X,Z has at most \(O(R^2 |Y|)\) sites by the shadow expansion just proved, allowing also the bins of Y in its boundary. Every record in V is supported on X and the bins of Y, so there are at most \(B(|X|+|Y|)\) of them by the ordinary-contact cap. Similarly the records outside V and Y cost at most \(B(|Z|+|Y|)\). This proves the incidence expansion, without any bound on the degree of a point. Also \(|I|\le (1+B)u\).

## 3. Reducing the number of sites in the small sides

In E each unprotected bin v lies in a component of order at most \(C_0 R^4\) after some at most twelve deletions by expansion, using a fixed \(C_0\). The giant is unique since the order is much greater than \(R^4\). Take \(W_v\) to be the bins in such a component. Initially put in D all bins omitted from E and all bins in records omitted from E. Thus \(|D|=O(R^{504})\). We have
\[
                   v\in W_v,\qquad |W_v|\le C_0 R^4,\qquad
                   \partial_F W_v\subseteq D\cup L_v,
                   \qquad |L_v|\le36                           \tag{5}
\]
in the shadow graph. Include in \(L_v\) the additional deleted bins and every bin at an additionally deleted record. The same inclusion holds for \(W_v-D\) as D grows. At each enlargement of D we also include all points in records of any ordinary bin then in D. Include the initial closure as well, giving initial order \(O(R^{505})\). This operation multiplies its size by at most \(1+B\), and no further iteration is needed since only points were added in that closure.

We show that D can be enlarged to order at most \(\exp((\log(2R))^C)\) so that
\[
                         |W_v-D|< k/100                         \tag{6}
\]
at every unprotected v still outside D. The following estimate from minimality of F will be useful. For any X with \(x=|X|\le\sqrt u\), its shadow boundary has
\[
                           y\ge x/(10\log_2(2x)).               \tag{7}
\]
Indeed when \(y\le x/2\), use §2 and \(x+y\le 3x/2\), with the factor in the denominator at u at least approximately twice that at x. More explicitly, \(\log_2(2u)\ge (3/2)\log_2(3x)\) for large u and \(x\le\sqrt u\), and \(f(u-x)\ge(u-x)/\log_2(2u)\). Thus \(2y> x/(3\log_2(3x))\), which suffices for the stated constant for \(x\ge 2\). The case \(x=1\) follows by degree.

**First reduction.** Greedily select sets \(W_v\) that add at least \(s=\lceil10^8\log_2(2R)\rceil\) new bins outside D and the previously chosen union. This cannot take \(\lceil R^{600}\rceil\) steps. Otherwise the union X of their parts outside D has
\[
          s\lceil R^{600}\rceil\le x\le C_0 R^4\lceil R^{600}\rceil,
          \qquad y\le O(R^{505})+36\lceil R^{600}\rceil .
\]
This contradicts (7). Add the entire chosen union to D and close as specified after (5). Thus \(|D|\le R^{610}\) for large R and all residual sets have fewer than s sites.

**Smaller reductions.** When \(s\ge k/100\), given this residual size bound, put \(s'=\lceil\sqrt s\rceil\). In one round use D fixed. For each \(U_v=W_v-D\) the number of its distinct neighbors within D is at most
\[
                                    3B(s+36).                   \tag{8}
\]
In fact a record giving this adjacency has at least one ordinary bin. If all its ordinary bins were in D, its unique point and hence the whole record would be in D by closure. Thus an ordinary bin outside D is in \(U_v\) or in \(L_v\), proving (8) by the contact cap.

Group the \(U_v\) by the **actual set of these neighbors in D**, with at most \((2+|D|)^{3B(s+36)+1}\) classes. In a class greedily select sets adding at least \(s'\) fresh sites beyond previous selections within that class. Put \(l=\lceil (Bs)^3\rceil\). If l choices were possible the union X of those l sets would have
\[
                             s'l\le x\le sl,\qquad
                               y\le3B(s+36)+36l.
\]
For all sufficiently large B, \(s'\gg\log(Bs)\) with diverging ratio, since \(s\ge k/100\ge B^{.04}\). Also \(sl\le\sqrt u\) by (2) and \(s=O(\log(2R))\). Hence this again contradicts (7). After processing **all** classes add the chosen sets to D and close it. Now all residual sets have fewer than \(s'\) sites. Replace s by \(s'\) and repeat until (6).

Here is the size check even with arbitrarily many levels. For one such round,
\[
                \log(2+|D_{\rm new}|)\le (Bs)^5\log(2+|D|).
\]
This follows directly from the number of classes, at most l chosen sets per class, their order at most s and the final closure. In every round \(B\le s^{25}\), so the multiplier is at most \(s^{130}\). Also \(s'\le s^{.6}\) at these sizes, so the sum of \(\log s\) over the rounds is at most \(3\log(\lceil10^8\log_2(2R)\rceil)\). Thus \(\log(2+|D|)\le(\log(2R))^{500}\) eventually, as required.

## 4. The remaining incidence count

An unprotected bin v outside D has at most \(k/100+36\) neighbors outside D by (5)–(6). If it were a point all its neighbors would have to be ordinary bins, but none of its ordinary neighbors can lie in the closed D. This is impossible by the minimum degree. At an ordinary unprotected v outside D, at most \((k/100+36)h\) records can avoid D, by the pair cap. Thus at least half of all its records meet D since its degree exceeds kh. Sum over those v. A record is counted at most twice on its ordinary roles. The total number touching D is
\[
                             B|D|+O(uB^{1-2\tau})
                                   =o(uB^{1-\tau})
\]
by (3) on its points and the ordinary cap inside D. We used \((\log(2R))^{500}=o(\log u)\) uniformly from (2), even when \(R=B\). The minimum degree exceeds \(kh\gtrsim B^{1-\tau}\), so the number of unprotected bins is \(o(u)\) as well. This proves (4), without charging an unrestricted number of steps at any removed point.
