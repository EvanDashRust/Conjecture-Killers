# A positive count of each parity through every fixed fraction of the maximum

31 December 2026 UTC. Written synthesis under the cited inputs. This concerns ordinary raw bodies **strictly below the one-defect minimum**. It closes the comparable-scale sparse-prefix branch of [restart 55](ViseRestart55.md). The unrestricted problem remains open.

## 1. Theorem and reduction

Let X be an ordinary raw body with actual terminal length set A of maximum p. For every fixed \(0<\theta\le1\) there exist \(c_\theta>0\) and \(p_\theta<\infty\) such that at \(p\ge p_\theta\),
\[
             |A\cap[1,\theta p]\cap(\sigma+2\mathbb Z)|
                         \ \ge\ c_\theta p
                  \qquad (\sigma=0,1).                            \tag{1}
\]
The constants are unevaluated and depend on the fraction. No uniformity at a vanishing fraction is asserted.

If false, choose a sequence with \(p\to\infty,\ H=\lfloor\theta p\rfloor\) and \(o(H)\) prices of one parity through H. Apply [the extremal selection](extremal_sparse_root.md) and [the originating-rail reduction](originating_rail.md). The new H is the raw cutoff on that favorable sequence. Use \(\Omega(H)\) disjoint components W with the following properties.

* One actual flank P of price at most \(H/128\) has ordinary count \(o(H)\) between its ends through \(H/2\) in tests avoiding the held opposite flank, reserve and marker. Use P at its fixed physical prices. Arbitrary simple logical paths cost \(O(H)\) at true maxima.
* Components are disjoint off the reference and a sparse cut. The common contact universe has \(O(H)\) actual logical sites. The physical interiors with open slots are connected off their contacts and full after restoring all incidences there. Open supports are private. The comparisons are strictly below N. The assigned contacts x are different sites on P outside the sparse cut.
* The maximum b of all proper passage prices of each W diverges uniformly and is uniformly \(o(H)\). Write \(a_v=|A_{xv}|\) for each contact \(v\ne x\). Then \(\max a_v=o(b)\), \(\sum a_v\ge c_0 b\) for an absolute \(c_0>0\), and outside the sparse set of destinations on P the sum is \(o(b)\), after \(o(H)\) losses.
* At a further fixed loss keeping a linear bank, fix \(C\ge1\) so every proper x,v price to P is at most \(C|v-x|\), by [the disjoint-span test](originating_rail.md#4-the-sole-remaining-destinations-at-linear-scale). Coordinates are physical.

We produce \(\Omega(H)\) records of [guarded wide returns](guarded_wide_returns.md) on P, using additional contacts only in the sparse set on P, hence different from every assigned start.

## 2. Cleaning and choosing the extreme contacts

Take any two lists of forbidden signatures \((v,x+p')\) and \((v,x-p')\), of total size \(o(H)\). A candidate is a destination in the sparse set on P with some proper price \(p'\) changing its x span and avoiding both lists. Call these choices available. By [the signature bound](originating_rail.md#3-a-small-cover-of-actual-signatures) the **whole** sum \(\sum a_v\) over noncandidates is \(o(b)\), off \(o(H)\) records. This allows all equal-span prices to be forbidden since each has one signed coordinate equal to the destination coordinate.

Handle each direction from x separately. Group candidate destinations by the dyadic floor of \(\min(|v-x|,b)\). The sum of \(a_v\) over **all classes of size at most two** is \(o(b)\). The top class costs at most \(2\max a_v\). For the others at scale D, \(a_v\le 2CD\). Below any fixed \(\delta b\) the geometric sum costs \(O(C\delta b)\). At higher scales there are boundedly many classes for fixed \(\delta\), paying \(o(b)\). Send \(\delta\) to zero.

If no larger class occurs on one side omit that side. Otherwise take the three farthest labels in the outermost class of size at least three. Join them as pendant leaves of a tree through W. Some pair has a true proper transit of price different from its P separation. Otherwise adding the two adjacent lengths and subtracting the outer length would give zero instead of twice the positive middle arm. Keep a changed pair y,z in order of increasing distance from x. Choose available prices from x to each separately. Since they lie in the same truncated class,
\[
                  p_{xz}\le \min(b,C|z-x|)\le 2C|y-x|.           \tag{2}
\]
Keep **every candidate on this side up to and including z**, with all its genuine incident slots. This omits at most one further candidate of the chosen class and only small-cardinality classes beyond it.

Write D for the set of kept contacts including x, and E for the omitted original contacts. Thus
\[
                         \sum_{v\in E}a_v=o(b) .                  \tag{3}
\]
At least one side retains a pair by the \(c_0b\) lower bound. No individual share \(a_v/b\) was required to be large.

## 3. A local count with deletions at the reference path

Write S for the length of the P hull of D. Keep that segment and the component with exactly the D incidences. Let s be the diameter of the price set between its extreme sites in this local graph. Every proper passage between members of D has price within s of their P separation, by single substitution. We show uniformly, outside \(o(H)\) records, that
\[
                               s\ge\epsilon S                  \tag{4}
\]
for an absolute sufficiently small \(\epsilon>0\). We give the count used twice below.

Take a **longest proper** x,u path R in a W of this family, for a contact \(u\ne x\), using physical sites and lengths. Write t for its length. Designate any other contacts to be dropped. Inside the open W interior delete every component off R having any incidence to a dropped contact, and remove the dropped contacts and their incidences. Keep the open component containing the interior of R, with x,u and all its remaining contact incidences. Assume \(t>1\). The interior of R is still present and connected. Every internal low site must be an internal site of R that had a direct incidence to a dropped contact or was adjacent to one of the deleted components. In particular every such loss admits a path from its R site to the dropped contact, otherwise in the open interior off R. Let d count the affected sites.

Let F denote the retained exterior labels other than x,u. The [prescribed entrance argument](proper_terminal_count.md#2-counting-all-the-extra-powers) with **fixed** terminal pair x,u and longest proper rail R gives
\[
                    t\le C_1\left(1+d+a_u+
                             \sum_{v\in F}a_v+e_W\right),       \tag{5}
\]
for an absolute constant. Indeed the proof bounds the length of this chosen rail itself. All proper prices it uses from x remain proper prices of the original W. The term \(e_W\) counts only the exceptional powers between labels in F or from u to F in the initial and final spoke tests, as in [the aggregate projection](originating_rail.md#2-an-aggregate-projection-bound).

In particular for **any** one such test chosen per W, \(e_W=o(b)\) outside \(o(H)\) records. The proof of the aggregate bound is unchanged, because the powers are proper original passages with endpoints among the common \(O(H)\) labels and price at most b. Their open interiors are disjoint in each counted family. The operation here deletes physical components off a physical path. It does not create edges or turn partial slot lengths into logical prices. The surviving exceptional powers have logical ends in the original graph. This argument also permits the tests to be chosen after seeing D and the forbidden lists.

## 4. Forcing width

Suppose (4) fails on a linear family for a sufficiently small fixed \(\epsilon\). First consider \(S\le \delta b\), for a sufficiently small absolute \(\delta>0\), and \(s<\epsilon S\). Some proper maximum from x is at least \(b/2\), by first hit on a passage attaining b and using the more expensive half. Take u attaining this x maximum. It is outside D since all x-to-D prices are at most \(S+s\). Use R in (5) and drop all of \(D-\{x\}\). A loss at coordinate i on R gives a proper passage from x to the dropped label by its prefix and the indicated approach. Hence \(i\le S+s\). Thus \(d\le2\delta b+1\), and all counted destinations are in E. By (3) and (5), on this list up to \(o(H)\) losses,
\[
                           b/2\le C_1(2\delta b+o(b)).
\]
Choose \(\delta<1/(10+10C_1)\). This excludes the case on any linear list.

Now use \(S>\delta b\), still with \(s<\epsilon S\). Choose a farther extreme u of D from x. Reflect to place it to the right. Put \(T=u-x\ge S/2\), using physical coordinates. A longest proper x,u passage R satisfies \(T-s\le t\le T+s\) and \(t\le b\). In particular \(S=O(b)\). In (5) drop \(D-\{x,u\}\). Again \(F\subseteq E\), and \(a_u=o(b)\).

* For losses with an approach to a member of D strictly between x and u, take the two rails \(P[x,u]\) and R. They are internally disjoint. The indicated approaches are rungs meeting the rails just at their ends. Every x,u price on these rails with these approaches is at most \(T+s\), by extending with the other held part of the D hull, if present. The [rail contact bound](rail_spread.md#counting-contacts-without-an-order-assumption) gives at most \(3(2(T+s)-T-t)\le9s\) affected R positions. This counts all of them even if the approaches intersect.
* For a dropped label \(v<x\), let the approach from coordinate i on R have price w. Taking the two halves separately gives proper x,v and u,v passages. Thus
\[
         |i+w-(x-v)|\le s,\qquad |t-i+w-(u-v)|\le s .
\]
Subtracting and using \(|t-T|\le s\) gives \(2i\le3s\). These losses together cost at most \(2s+1\) positions, regardless of how many such labels occur.

Consequently \(d\le11s+1\). By (5) we would have
\[
                      (1/2-\epsilon)S
                              \le C_1(11\epsilon S+o(S))
\]
on a linear list. Choose \(\epsilon<1/(100+100C_1)\). This proves (4) for the stated selection outside \(o(H)\) records. In particular, for any given forbidden lists of sublinear size one can still find a linear bank with (2), (3) and (4). No witness from a dropped destination has been reused as an available price.

## 5. Selecting simultaneously and finishing

Choose a maximal set of records satisfying (4) and the two-contact requirements of [guarded wide returns §1](guarded_wide_returns.md#1-records-and-bound), with bound \(2C\) in (2), using the same sparse candidate universe on P. Require each of the designated signed maps injective at each receiving site over the selected records, including both roles and directions. No injectivity at the other retained contacts is needed. The kept D set may be chosen separately in each record. Include all internal W edges and all incidences to D, even if the designated prices used only part of them.

If this set were \(o(H)\), forbid the two signatures of each designated x arm in each selected record, at most four arms per record. On the untouched linear bank apply §§2–4. There is a new wide record avoiding all these signatures. Its at most four designated receivers are themselves different. This contradicts maximality. Thus a linear set exists. No summation of exceptional charges over successive greedy choices has been used.

These records have a genuine common P-end test. Put \(H'=H/2\) in the [cutoff conclusion](guarded_wide_returns.md#3-main-induction-and-cutoff). The held P has price below \(H'/8\), and all designated prices are at most \(b=o(H')\). The P-end maximum is \(O(H')\) since a simple physical traversal between its logical ends in this union projects to a logical path with whole slots. The additional arbitrary-path requirement at the crossing cut uses one x-to-extreme transit per participating W with logical tips, hence has the same bound. All choices used in the inductive width count are actual simple paths even when a single local graph admits more than one visit to its interior. The fixed opposite flank and g are disjoint from every open support here. The full price count through \(H'\) is therefore \(o(H')\). The cited cutoff result forbids a linear set, the final contradiction.

This proves (1). In particular if a diverging H on ordinary raws satisfies \(p\ge H\) and a parity count \(o(H)\) through H, necessarily \(p/H\to\infty\). There is still no estimate here on how fast the lower coefficient deteriorates when \(\theta\downarrow0\), and no conclusion that any one length in a dense prefix must be present.

[Finite controls](check_fixed_fraction_parity.py) and [receipt](check_fixed_fraction_parity.txt) check the trimming inequalities on small weighted graphs and the two-contact choice. They are separate from the written proof. These graphs need satisfy neither the full-star condition nor dyadic avoidance.
