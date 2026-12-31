# A return count using an inner interval and one outer choice

31 December 2026 UTC. This finite estimate allows repeated destinations on a single rail. It uses [the repeated two-rail count](repeated_unpriced_rails.md#1-setting-and-result), Kneser's theorem and Plünnecke–Ruzsa. It does not use the repeated three-rail estimates. Only the outermost choice in either direction needs a sign test. A separate [physical application](nested_core_realization.md) constructs the intervals.

## 1. Records

Take a simple path P with positive integral edge lengths, with coordinates measured along P. Mark a set Y of h of its sites. In each of n different records specify the following.

* A distinct site x outside Y is the start. An open connected part off P has contact edges to x and to some distinct sites of Y. Use these edges and the open part as the record. Distinct records have disjoint open parts and no shared edges. Omit any unneeded sites of contact when defining the records. A proper passage in a record has distinct ends at its contacts and visits P nowhere else. It need not be the unique passage between those two tips.
* The full contact interval is \(I=[l,r]\). Choose a nontrivial inner interval \(J=[a,b]\subset I\) containing x, with both ends contacts. On the right either \(x=b=r\), or \(x<b<r\) and \((b,r]\) contains at least three contacts of this record. On the left either \(x=a=l\), or \(l<a<x\) and \([l,a)\) contains at least three contacts. Use all the record's contacts in J when working on the inner interval. The price set of simple paths from a to b in the union of the single record with \(P[a,b]\), using no contacts outside J, has diameter at least \(\epsilon |J|\). Here \(0<\epsilon\le1\) is fixed and lengths of intervals are coordinate differences.
* For each outermost contact \(v\in\{l,r\}-\{x\}\) specify one proper passage from x to v of price p. At each v separately the values \(x+p\) are distinct over the records using v in this role, and the values \(x-p\) are distinct too.

The three outer contacts can be replaced by the weaker condition of **one proper passage changing its rail gap**, with both ends in that outer strip. Indeed attach three of the contacts to a tree inside the open part, using one edge at each. For coordinates \(u<v<w\) the tree distances obey
\[
                         d(u,v)+d(v,w)-d(u,w)>0,
\]
twice the positive middle arm in the tripod. The rail equality is zero, so one tree passage changes its gap. All the specified passages and the other available choices within one record may overlap. No argument uses different choices from its interior on the same path without checking simplicity.

Let K count ordinary prices of simple paths between the two ends of P in this union. Let \(L\ge n\) bound the sum of the prices of prescribed outermost passages on any simple path formed from P and at most one such passage per record, with arbitrary ends on P. Then for \(n>0\)
\[
                 K\ \ge\ c_\epsilon\frac{(n-100h)_+^4}{n L^2}.       \tag{1}
\]
Y is a **common** set of actual rail sites. The h error is incurred only at leaves of a recursion.

## 2. Signed count at a cut

Take any subinterval containing a subfamily's full intervals. For this subsystem write D for all the ordinary savings from the straight price, of either sign, between the two ends. It contains zero. Set
\[
                         j=2+\lceil3/\epsilon\rceil,\qquad
                         F=j(D-D).
\]
Here and below j times a set means a j-fold sumset. For a proper passage price p over span d, its single saving \(s=d-p\) belongs to D. For strict interlacing \(u<v<w<z\) and chosen passages \(uw,vz\) from **different** records we may travel along the first, reverse P from w to v, then use the second. Its saving is
\[
                            s_{uw}+s_{vz}-2(w-v).
\]
In particular \(2(w-v)\in 2(D-D)\). These are separate actual paths and an additive identity.

At a cut between two consecutive sites, let s be the number of full intervals straddling the cut. We claim
\[
                              |F|-1\ge c s                        \tag{2}
\]
for an absolute positive constant c. Split by the side of x, reflecting as necessary so \(x\) is left of the cut and r is right of it.

First take the records with b to the right of the cut. Read them in increasing order of x. If the previous minimum b exists and is strictly below the current r, take the previous record giving this minimum and its passage from its start to b. Interlace it with the current x to r. This gives twice the previous minimum minus twice x in F. These positive numbers strictly decrease, even across interruptions. In the other cases charge the current \((b,r]\). These charged intervals are pairwise disjoint, since at each such occurrence the right endpoint is at most the previous minimum. The change from §1 inside each interval may be used independently on P. Thus D has excess at least the number of these occurrences, by ordinary integer addition. Since \(0\in D\subset F\), this pays the first class up to a fixed factor, without charging Y at the cut.

For the other records \(J\) lies entirely to the left of the cut. Take an inclusion-minimal cover of the union of their closed J's by these intervals. In increasing order of left endpoints the right endpoints strictly increase, and every other interval is disjoint from the others in that parity. In fact a triple overlap permits deletion of the middle interval. Keep a parity covering at least half the starts under consideration. The retained intervals have disjoint closed ranges. Their positive diameters alone give at least one unit of excess apiece by independent addition.

For any other tested start \(x'\) covered by a selected \([a,b]\), we have \(a<x'<b\) since all starts are distinct and outside Y. Take a proper passage of the selected record between a and b. Interlace it with the other record's passage from \(x'\) to its outermost r beyond the cut. This gives \(2(b-x')\) in \(2(D-D)\), distinct within each selected interval. Translate the values of each interval by
\[
            \lceil3/\epsilon\rceil
              \sum_{\text{preceding selected intervals}}
                          \operatorname{diam}(\text{inner menu}).
\]
The prefix sum belongs to \(D-D\), by installing disjoint maxima and disjoint minima in two separate traversals. The translated positive ranges are disjoint since the shift increment is at least three times the preceding interval length. All these values belong to F. Adding back the already paid selected starts proves (2). The translated expression need not be realized as a single passage.

## 3. Dividing by a common divisor

For every such nonempty subsystem let \(M=\operatorname{diam}D\) and \(g=\gcd D>0\). Use n and h for the local counts, including every Y site in the local rail interval. Then
\[
                         M/g\ge\epsilon(n/2-h)/6 .                 \tag{3}
\]

By reflection on a subfamily of at least half the records, take \(x<b<r\). For each b omit the earliest start at this b. Every remaining record had such an earlier start u, so \(u<x<b<r\). Use its \(ub\) passage and the current \(xr\) passage in the strict interlacing identity. It follows that
\[
                       x\equiv b\pmod{g_0},\qquad
                       g_0=g/\gcd(g,2).
\]
This calculation keeps the original g and M and the omitted records' passages available.

For the remaining chords \([x,b]\), every interval of length T contains at most \(T/g_0\) whole chords. Here are details avoiding any general bound on geometric graphs. Restrict first to the chords in that interval. Group chords by connected components for the relation of strict crossing or sharing an endpoint. Each component has all its endpoints in one residue modulo \(g_0\) by the same crossing identity. A component of q chords has at least \(q+1\) different sites since the starts are distinct and outside Y. Its hull therefore has at least q consecutive gaps, of lengths positive multiples of \(g_0\).

Different components have disjoint or strictly nested hulls. In the nested case the smaller hull lies inside one open gap of the larger component's sites. Indeed if a chord of one component contains a site of another strictly inside, it must contain the whole incident chord since there is no strict crossing or shared endpoint. By succession it then contains the entire other component. The union of the intervals of a connected component covers its hull. Applying the preceding observation first to a hull endpoint and then to any enclosed site proves the assertions. Induct up the inclusions. A gap of length v can pay for at most \(v/g_0-1\) chords strictly inside it, by the induction hypothesis on the disjoint immediately inner hulls whose summed lengths are strictly less than v. This leaves one unit at each gap for the enclosing component's own chords. Summing over outer hulls proves the interval estimate.

Select disjoint closed inner intervals J greedily in decreasing length among the remaining records. The chosen J of length d pays for at most \(3d/g_0\) records since every interval charged to it is contained in its triple enlargement, and so is the corresponding chord. The selected actual diameters add on P, hence \(M\ge\epsilon\sum d\). This proves (3).

## 4. From signed to ordinary

Build a binary tree of subsystems. At \(n\le100h\) stop. Otherwise cut between median starts, leaving at most \(\lceil n/2\rceil\) starts on either side before dropping the s straddlers. The remaining records give the children with disjoint supports. Let \(u=(n-100h)_+\) locally. If \(u>0\), then \(u_1+u_2\ge u-s\), because the children have disjoint Y sets. Sibling savings sets add inside D, by joining paths over the fixed cut edge. Therefore sibling F sets add inside F.

First prove by induction
\[
                          |F|-1\ge c'_\epsilon u^2/n                \tag{4}
\]
for nonempty nodes. If \(u=0\) or \(s\ge u/100\), use the trivial estimate or (2). Otherwise \(u_1+u_2\ge.99u\) and the child sizes lie between \(.47n\) and \(.51n\), since \(n>100h\) and \(h\ge1\).

Translate the two child F sets to minimum zero, calling them A and B, with \(a=\max A\ge b=\max B>0\). Write \(k_A=|A|-1,\ k_B=|B|-1\). Modulo a let Q be the stabilizer of \(\bar A+\bar B\). As in [the median argument](power_ear_count.md#the-two-halves), above each residue of B there is an extra element from \(a+B\). Hence
\[
                         |F|-1\ge k_B+|\bar A+\bar B|.
\]
If \(\bar B\subseteq Q\), then \(a/|Q|\) divides B and \(|F|-1\ge |Q|\ge b/(a/|Q|)\). The gcd of differences of each translated F equals \(\gcd D\) of its own child and its diameter is at least that of D. Thus (3) applied there gives \(|F|-1\gtrsim\epsilon n\) since \(h_B<n/100\). Otherwise [Kneser's theorem](https://arxiv.org/abs/1303.3539) gives \(|\bar A+\bar B|\ge k_A+k_B/2\), since \(\bar B+Q\) contains at least two Q cosets. Use induction and
\[
    \frac{u_A^2}{n_A}+\frac{3u_B^2}{2n_B}
       \ge\frac{(u_A+u_B)^2}{n_A+2n_B/3}
       \ge\frac{(.99u)^2}{.85n}>\frac{u^2}{n}.
\]
This proves (4), including when a child has \(u_i=0\).

Now prove (1) by induction on the same tree, with the local K equal to \(|D|\) and the original L throughout. The case \(u=0\) is immediate. If \(s\ge u/100\), use the designated outermost options crossing the cut on the larger orientation class, between the two rail segments with their original outside ends specified. One can keep just one option per record. By [the repeated two-rail theorem](repeated_unpriced_rails.md#1-setting-and-result), the two signs and the bill bound give at least \(c s^3/(s+L)^2\) distinct ordinary prices. The X-end bill in that theorem uses only the selected options and their rail portions, so is at most L. This suffices since \(L\ge n\ge u\).

Otherwise both \(n_i\le.51n,\ n_i\ge.47n\) and \(u_1+u_2\ge.99u\). If either \(u_i\ge.9u\), then its own inductive bound suffices by \(.9^4>.51\). Else both \(u_i\ge.09u\). By [Plünnecke–Ruzsa](https://arxiv.org/pdf/1101.3507#page=2),
\[
                    |D_1+D_2|^{2j}
                      \ge |D_1|^{2j-1}|j(D_2-D_2)|.
\]
The first term uses \(|D_1|\ge c_\epsilon(.09)^4 u^4/(n L^2)\) by induction. The final factor is bounded below by \(c'_\epsilon(.09)^2 u^2/n\) by (4), hence by \(c'_\epsilon(.09)^2 u^4/(n L^2)\). Taking \(c_\epsilon>0\) sufficiently small in terms only of \(\epsilon\) absorbs these fixed factors. This proves (1).

## 5. With a cutoff

In a sequence suppose P costs at most \(H/8\), the number of P-end prices through H is \(o(H)\), and the actual maximum P-end price in the whole union is \(O(H)\). Suppose \(h=o(H), L=O(H)\), and every designated outermost price is at most \(H/8\). Then \(n=o(H)\).

At any cut a linear number of straddlers would give a linear list of designated crossings from distinct starts, after choosing one orientation. The [affordable repeated two-rail theorem](repeated_unpriced_rails.md#3-descent-with-no-tied-end-penalty) gives linearly many different prices with total off-rail bill at most \(H/8\), a contradiction. Thus each cut loses \(o(H)\) records uniformly. If n were linear, cut P by start rank into any sufficiently large fixed number of successive intervals. Drop straddlers at the cuts. Every interval retains linearly many records. The sum of the maximum end prices of the local systems is \(O(H)\) since the maximizing paths concatenate on P with fixed cut edges. On some interval that maximum is at most \(H/2\). Formula (1) gives linearly many prices there, which extend through H by keeping the rest of P. This completes the cutoff deduction.

[Finite controls](check_nested_core.py) and [receipt](check_nested_core.txt) test the residue interval bound on all admissible lists on twelve sites for moduli two through six. They also exercise the actual reversed crossings, disjoint outer changes, translated wing prices, median arithmetic and associated rail damage tests. They do not formally verify the theorem or its inputs.
