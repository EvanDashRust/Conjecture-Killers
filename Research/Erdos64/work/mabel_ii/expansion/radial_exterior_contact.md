# All external P contacts cost only a small fraction of a chosen route

2 January 2027 UTC. In the [interior-contact test](radial_interior_contact.md) one can use an arbitrary pair of P contacts for the through service, without counting the number or incidences of **any contacts outside that pair**. In particular the estimate is uniform for consecutive contacts regardless of the total number seen by the owner. All supports are real.

## 1. Result

Use [the physical hypotheses and notation](radial_interior_contact.md#1-setup), allowing an owner W with just two P contacts too. Take different P contacts p and r, in this order on P. Write h for the number of **other** W contacts strictly between them, and d for the minimum length of a proper p,r path through W. Then \(r-p\le d\le T\), using the coordinate convention. There exists one actual p,r path of price \(w\in[d,T]\), meeting P only at its two ends, with power arms to y at every internal site except at most
\[
            \boxed{\displaystyle
              910w/g_0+800(1+\log_2 n)h+1000 .}                \tag{1}
\]
Arm and last-decoration privacy are as in [signed service](shared_signed_service.md#1-a-local-replacement-for-congruence), allowing only its matched conflicts. The supports miss P apart from the two ends of the selected route, and no power arm uses either of those ends. At \(g_0\ge10^5\) and
\[
                     d\ge 2\cdot10^5(1+(1+\log_2 n)h)
\]
at least \(0.98w\) positions have such offers. The full route need not be a maximum. There is no lower bound on d in terms of the unrestricted maximum in this statement.

## 2. External labels along an arbitrary passage

Take a shortest proper p,r path F in W and write v also for its edge coordinate from p, from zero to d. Consider sites v strictly inside F with a path to a P contact t **outside** the interval \([p,r]\), using only W internally and missing F apart from v. Allow one direct edge. Use all actual labels and no contraction. If the approach has cost c then
\[
                        v+c,\qquad d-v+c
\]
are genuine proper prices from p and r, respectively, to t. Both are at most T by hypothesis. The savings on the whole original J given by these two substitutions are
\[
              a_v=|p-t|-v-c,\qquad
                 b_v=|r-t|-(d-v)-c .
\]

Indeed retain the respective P flanks each time. The whole price is at most \(B+T\le2B\). For all earlier contacts \(t<p\) we have
\[
                     a_v-b_v=d-2v-(r-p)
\]
and for all later contacts \(t>r\) the sign of the final term reverses. The approach price has canceled and so has the location of t within its own side. For two sites \(v_1<v_2\) reaching the same side, the difference of these differences is \(2(v_2-v_1)\), positive and therefore greater than \(g_0\) by the four-price condition. They need not reach the same physical label. Their approaches may intersect.

Consequently the number of such sites on F is at most
\[
                           2+4d/g_0 .                            \tag{2}
\]
This uses only four genuine substitutions per comparison. We do not need them to be simultaneous.

## 3. Removing the other P contacts

First remove from W each [private part V](radial_interior_contact.md#2-the-label-tree) attached to one of the h intermediate labels. None meets F. Its only W joint is q, so a passage avoiding its own P label cannot enter it and leave simply. The remaining W sites miss incidences at most at the corresponding q sites. These number at most \(2(1+\log_2 n)h\) by the actual power comparison there. Every incidence of any of the h labels to W ended in a removed V.

In the remaining W off F discard each entire component seeing any P position before p or after r. Discard also edges from those P positions directly to F. Include all remaining incidences to p,r and y in the test. Newly lost sites other than these three poles are all on F and are among the sites counted in (2), since a discarded component reaching a site of F provides precisely such an approach. No degree factor has been charged. We may take the connected part retaining F before restoring y.

Take the through core between p,r in this last test without y and keep its available true decorations to y. Its p,r paths all miss the remainder of P, have price at most T and can use the identical P flanks. Thus its whole menu inherits the signed separation. Every internal bivalent not supplied with a direct y edge or a private full decoration there is charged to a lost site, on the core or in a hanging part with one joint. A hanging part without any losses sees y by the strict one-joint comparison. Different affected bivalents incur different charges. This uses order at most \(|W|+3<N\), never a graph obtained by combining different P labels.

The number of exceptions is at most
\[
                   j=2(1+\log_2 n)h+2+4d/g_0 .
\]
By [the signed theorem](shared_signed_service.md#1-a-local-replacement-for-congruence) a passage of length w loses at most \(110w/g_0+200(j+1)\) internal positions. Here \(w\ge d\) since it is a genuine passage in the original owner. This implies (1). To check the last fraction, include one endpoint loss and use \(910/g_0\le0.0091\) and \((800(1+\log_2 n)h+1001)/w\le0.0051\).

## 4. Replacing intervals in the presence of overlaps

The following gives one scope for using the conclusion on a list of different owners. At each step the current rail is P on J with disjoint closed intervals already replaced by actual supported passages of different owners, using one per owner. Consider any unused owner with two contacts still present on P outside all those **closed** intervals. If the pair meets the price hypotheses above, one can replace the entire current portion between the contacts by its offered passage, retiring any previously used intervals there. Every old interval is either entirely inside the new interval or disjoint from it, since the new ends were outside all of them. A surviving old support has no open site in the new owner or at an original P station inside the new interval. Consequently this remains one simple path with the retained service. The total covered subset of original P positions only increases, and the actual replacement price is at least the original P displacement, even when it is less than the previously installed length.

For example fix \(K\ge2\), and use all qualifying owners with at most K contacts in total. Put \(H=2\cdot10^5(1+(1+\log_2 n)K)\). Whenever one owner has uncovered contacts of span at least H, choose its **outermost currently uncovered pair**. They meet the lower bound of §1 even by displacement alone. All of its contacts are now covered permanently, so it can never be used a second time, including after a retirement. The procedure terminates with disjoint intervals of span at least H and service over \(0.98\) of their replacement prices. Each of these owners still having any uncovered contacts has them confined to a single P interval of length less than H. In particular the remaining contacts cannot occur in two different uncovered gaps. This conclusion permits many individual intervals to have been skipped altogether. It does not control the prices of crossings to already covered positions or provide a simultaneous power arm to a given single remaining contact.

[The contact regression](radial_contact_sums_check.py) and [receipt](radial_contact_sums_check.txt) check differing exterior labels, true nested reversal routes, both signed identities and the final charge coefficients.
