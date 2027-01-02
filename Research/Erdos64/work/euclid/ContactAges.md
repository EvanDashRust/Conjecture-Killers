# Two fresh incidences at an early contact

2 January 2027 UTC. A finite refinement of [Vivian 915](https://github.com/EvanDashRust/Conjecture-Killers/blob/b85c89beca724b959cfb1fbdb4caa4ca0dfaf370/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-915.md). We first work on one actual cut, without a pricing theorem. An early ordinary site with a short way back from the remaining component needs **two different incident edges** in the new age window. The two useful tests of the short-return premise in §5 have different debt guards.

## 1. Setting and a metric on all remaining excursions

In a finite simple graph take an open set U with all actual exterior labels L and a prescribed nontrivial bipartition of L. A transverse path has opposite label ends and nonempty interior in U. Define \(\mu(v)\) for \(v\in U\) as the least price of any such path through v, taking infinity if absent. Set \(\mu=0\) on L. Write \(F_a=L\cup\{v\in U:\mu(v)\le a\}\), for an integer \(a\ge0\). Work only with edges meeting U. Consider the graph \(G_a\) of **all** edges touching \(U-F_a\), including those joining the latter to its boundary in \(F_a\). No edge inside \(F_a\) is present. Its distances can use several excursions and several boundary labels.

For two different sites c,d of \(F_a\), call them compatible unless they are both old labels of the same color. For compatible c,d and any two disjoint approaches in \(F_a\) to opposite old colors of summed price t, stopped at the first labels and allowing trivial approaches, we have
\[
                         d_{G_a}(c,d)+t\ge a+1.                \tag{1}
\]
Indeed follow a shortest route between them. Up to its first hit on the second approach take its last visit to the first. The intervening part, including at least one outside site, meets the two approach tails only at its ends. Join with those tails to opposite old labels. If it visits additional old labels, split there. Some consecutive labels have opposite colors and their part contains a site outside \(F_a\). This last point uses the absence of old labels internal to either approach, and the fact that each edge of the connecting part touches an outside vertex. Thus even with repeated **components** or intervening contacts the resulting simple transverse path costs at most the left side and cannot be low. If there is no route use infinite distance.

Recall the two-approach rule. For distinct ordinary sites in \(F_r\), \(r\le a\), if one low witness contains both, take its two outer tails. Otherwise send half a unit along each of the two sides at each site, directed to the two color sinks, using the union of the two witnesses. Each ordinary or label site has vertex capacity one. The starting sites are exclusive and the other sites each see at most two half-units. Integral minimum-cost flow after vertex splitting gives two disjoint actual approaches of total price at most the floor of the mean witness length. For one old label use its trivial path and the other site's opposite tail. Thus for compatible early c,d
\[
                         d_{G_a}(c,d)\ge a+1-r .               \tag{2}
\]
This is stronger than an individual price test confined to one outside component. The same lower bound on the **total** price holds for a simple path between these sites open off \(F_r\) which visits an outside site of \(F_a\). Join directly to the two approaches in \(F_r\).

## 2. Mandatory passage through the early contact

Let c be ordinary with \(\mu(c)\le r\), and let d be another \(F_a\) site at finite distance \(s=d_{G_a}(c,d)\), with \(2s+r\le a\). Then d is ordinary and
\[
                \mu(d)>r,\qquad
                \text{every transverse witness through d of price at most a visits c}.
                                                                    \tag{3}
\]
On **each** such witness P of price p the c,d segment has length t satisfying
\[
                      1\le t\le s-1,\qquad p\ge a+1-s+t.       \tag{4}
\]
Indeed (2) excludes a second early site, including an old label. A low witness at c of price at most r misses d. If P missed c the mean-cost case in §1 would contradict (1), since \(s+(a+r)/2\le a\). With c on P use its outer tails of summed price \(p-t\) in (1). This proves (4).

For a **single** proper excursion R of price s from c through one component of \(U-F_a\) to d, (3)–(4) apply even if its cost is above that distance, provided \(2s+r\le a\). Moreover its interior misses the entire P, so
\[
           \mu(w)\le p-t+s\le a+s-1
                     \quad(w\in R^\circ).                     \tag{5}
\]
All these sites have age above a. If the graph is dyadic-free, \(s+t\) is not a power of two. At \(s=2\) there is exactly the one-step P segment, p equals a, and R completes a real triangle. At \(s=3\) the one-step case is excluded by the square, so \(t=2,\ p=a\). These conclusions are for proper excursions. A route composed of several excursions gives (1)–(4) but the sum \(s+t\) need not be a simple cycle price.

## 3. The entire short intervening part is late

With R a proper excursion as in §2, orient the c,d part of P from c towards d. At **every** position j steps after c on that part, \(1\le j\le t\), we have
\[
                       \mu(P_j)\ge a+1-s-t+j .                \tag{6}
\]
If a position j failed, put \(r'=a-s-t+j\), so \(r'\ge r\). Take the last position on the c,d part with age at most \(r'\). Call its index i. Then \(i\ge j\), and c and \(P_i\) are two distinct ordinary sites of \(F_{r'}\). Go from c along R, then backward along P from d to \(P_i\). The open part misses \(F_{r'}\) and it contains an outside site of \(F_a\). The length is \(s+t-i\). By the last assertion of §1 its price is at least \(a+1-r'=s+t-j+1\), impossible. This proves (6).

In particular c now has two **different** neighbors of ages in
\[
                 [a+3-2s,a]\quad\text{and}\quad [a+1,a+s-1] . \tag{7}
\]
The first is the step along P toward d, by (4) and (6). The second is the step along R, by (5). Both ages exceed r. The original witness at c uses two further neighbors of ages at most r. Thus \(\deg(c)\ge4\). This counts one fresh site in the late part of the old hull **and** one in the newly reached part. It is insufficient just to exhibit a late contact somewhere on the whole boundary.

If S is an integer with \(2S+r\le a\), a site in \(F_a\) is within \(G_a\) distance S of at most one early ordinary site by (2). In particular the late arrival d in (3) cannot have a different early donor in another component of the same test. For distinct outside components meeting the same c, (5) uses different outside neighbors. The late neighbor on P in (7) could be shared. We do not pay it twice.

## 4. Packing and bottleneck consequences

For any collection of q different ordinary contacts with ages at most r, assume each sees a component of \(U-F_a\) with at least one other contact. The radius-\(\lfloor(a-r)/2\rfloor\) balls in \(G_a\) about them are disjoint by (2). For a guaranteed path length inside each ball one needs reach to that depth. For example if each can reach a second **early** site in \(G_a\), each ball contains a path of the indicated length by (2). This supplies q vertex-disjoint physical paths in the original graph. In a 2-connected true order minimum on the guarded disjoint-path input, with \(a-r\ge4\),
\[
                        q\ll n (a-r)^{-1/(1-\delta)}.
\]
Indeed \(q(a-r)\ll n(q/n)^\delta\) for \(q\ge1\). A ball with no distant site cannot be charged this way.

Alternatively in one component Z let \(D_*(Z)\) be the smallest threshold at which its proper price graph on the entire boundary M is connected, equivalently the maximum of its cut minima. With q early **ordinary** contacts there, \(q\ge2\),
\[
                     2(|M|-1)D_*(Z)\ge q(a+1-r).                \tag{8}
\]
Take a tree of actual short pair prices, traverse each edge twice and record visits to the q sites in cyclic order, suppressing successive equals. At least q different-site transitions occur. Realize each edge by its own proper path. The resulting object can be a walk. Each transition pays (2) after loop erasure within \(G_a\). This counts many necessary other contacts whenever the proper bottleneck is small. Distinct labels along a transition cannot be suppressed for an ordinary price assertion.

## 5. Two licenses for the short-return premise

First stay in a true 2-connected H with an ambient geodesic bound T. Assume L connected off U, and every ordinary site of U has all its true incidences. Then each component Z off the low hull has at least two actual contacts, and they are connected outside Z, since each hull witness reaches L. Therefore \(D_*(Z)\le100T\) by [CutActivation §1](CutActivation.md#1-the-first-transverse-price-needs-only-a-linear-metric-bound). The same conclusion with a shorter constant S applies whenever the original cycle space is generated by cycles of length at most S. For every cut of the new labels, count modulo two the incidences into Z of one class. This is one on a transverse passage closed outside Z, so some generator has it odd. One of its proper excursions crosses the cut. Neither argument applies a metric bound to a deleted graph. These tests work with the original debt convention unchanged.

Second use a purely finite version of [the Pass 913 state](https://github.com/EvanDashRust/Conjecture-Killers/blob/b85c89beca724b959cfb1fbdb4caa4ca0dfaf370/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-913.md). For **each** pair of labels a true exterior integer interval is retained, of width at least W and signed debt \(2l-u\le F\). Take the maximum cut minimum \(D_*\). Choose an integer \(L_0\ge4\) first and permit
\[
                              F\le 2L_0D_* .
\]
This is a looser debt condition. It must not be used where a small fraction of the minimum is required. Starting at any such state, whenever at any cut and \(a\ge 2L_0D_*\) a residual component Z has \(D_*(Z)\ge a/L_0\), descend to Z. Pairwise bank transfer via the two tails of §1 gives \(W'\ge W\) and
\[
            F'\le F+a\le2a\le2L_0D_*(Z),\qquad D_*(Z)\ge2D_*.
\]
Both old contacts of the same color use their own old bank with trivial approaches, without a transverse assertion. Other pairs use the opposite-color tails, with total cost at most a. All inherited paths avoid Z internally, even the old banks that visited additional labels. The ordinary site count decreases since the old cut had a witness at most \(D_*\). The closed order stays strict since the new labels are retained old sites. No minimum-order assumption on the new state is made.

At a common stopping state, simultaneously for **every** prescribed cut and \(a\ge2L_0D_*\), every residual component has \(D_*(Z)< a/L_0\). Its every contact has some proper excursion to a different contact of price below \(a/L_0\). This uses only the singleton cut. The excursion need not use a prescribed first edge at that contact.

## 6. Degree bounds on actual age changes

Fix a cut and use an integer S bounding all the relevant \(D_*(Z)\) at the threshold under consideration. For an ordinary c of finite age, if \(a\ge\mu(c)+2S\) and any neighbor has age above a, (7) holds for some \(s\le S\), using a component containing that neighbor. Thus
\[
 \deg(c)=3\quad\Longrightarrow\quad
          \max_{w\sim c}\mu(w)\le\mu(c)+2S                     \tag{9}
\]
when S is the uniform first license in §5, by choosing \(a=\mu(c)+2S\). Under that license even without the degree cap,
\[
                \max_{w\sim c}\mu(w)
                       \le \mu(c)+2S+(\deg(c)-2)(S-1).          \tag{10}
\]
Indeed at each threshold a at least \(\mu(c)+2S\), if there is a later neighbor there must be one in \([a+1,a+S-1]\). Move to the least such new age. The number of increments is at most the number of neighbors not on the two early edges.

At the stopping state of the second license write
\[
               a_0=\max\big(2L_0D_*,\lceil L_0\mu(c)/(L_0-2)\rceil\big).
\]
Use (7) at each integer threshold at least \(a_0\), with actual \(s<a/L_0\). A cubic c has no neighbor of age above \(a_0\). More generally
\[
           \boxed{\max_{w\sim c}\mu(w)\le
                  a_0 (1+1/L_0)^{\deg(c)-2}.}                 \tag{11}
\]
Use the successive least higher neighbor ages as in (10). Each gives a distinct incident edge and a factor below \(1+1/L_0\). This yields a pointwise requirement on every jump in age, not merely existence of some late contact per remaining component. The same argument gives finiteness in these tests without requiring a prescribed order of removal.

These constraints leave slow evolution of the ages along a long ordinary route and very large degree at a genuine cliff. No claim of uniform bounded depth or a ceiling follows.

## 7. An exact forest and a band count

Here are consequences not needing an order comparison.

**Ordinary edges of the hull.** For two adjacent ordinary sites x,y of finite age, the least price of a transverse path using their edge is between \(\max(\mu(x),\mu(y))\) and \(1+\max(\mu(x),\mu(y))\). Use the disjoint approaches of §1 and join by the edge. If \(\mu(y)\ge\mu(x)+3\), **every** witness attaining \(\mu(y)\) uses this edge. Otherwise, if it misses x, the mean-cost proof with one shortest witness through x produces a path through the edge at price at most
\[
                         1+\lfloor(\mu(x)+\mu(y))/2\rfloor
                                           <\mu(y).
\]
If it uses x but avoids the edge, replace its x,y section by the edge to get a strictly shorter witness through y. Both are impossible.

In particular the ordinary edges with finite age difference at least three form a forest. Orient toward the earlier end. There can be at most one such neighbor x at y. Two of them would have disjoint approaches of total price at most \(\mu(y)-3\) inside that earlier hull, avoiding y, and could join through y at additional price two. This contradicts minimality of its age. The orientation strictly decreases age, so an undirected cycle is impossible by considering a greatest-age site. The proof does not make a simultaneous choice of shortest witnesses on different trees.

**An arrival in every component.** Assume every component of \(U-F_a\) touches an ordinary site of \(F_a\), has at least two contacts and has bottleneck at most S. The first property holds whenever U is connected and some transverse low witness exists. Every such component then has some ordinary site newly reached by \(F_{a+S}\). Indeed from an ordinary contact take a proper passage of price at most S to any other contact, using the singleton cut. The two tails of §1 lift it at cost at most \(a+S\), through that component and using only that excursion outside \(F_a\). Hence the old graph realizes an actual transverse price **in \((a,a+S]\)**, separately through each outside component. This also charges each component to a different new site. It does not follow that every price up through the maximum has this property: after the last site has arrived the argument stops.

**A count with repeated names.** In the same test let \(a\ge2S\). For each outside component Z count every distinct ordinary contact of age at most \(a-2S\), repeating a contact at different components. Their total is at most
\[
                                |F_{a+S-1}-F_a|.               \tag{12}
\]
Indeed select an excursion of price \(s\le S\) from each such contact within Z, and use its first ordinary site by (5). In the same component different early donors cannot have a common first site, by (2). In different components the sites are distinct. Also, the number of early ordinary sites having any outside neighbor, counted once per site, is at most \(|F_a-F_{a-2S}|\). Use their late d contacts in (3); two different such donors could not reach one d at these costs even across different components.

For each of the selected excursions one old witness of price \(p\in[a+1-s+t,a]\) at d changes to a price \(p+s-t\in[a+1,a+s-1]\). This changes at most \(s-1\) original edges, preserves its actual two true labels and uses at least one outside site. It is a same-pair price comparison on that threshold. It need not have the same old label pair as the comparison at a different threshold.
