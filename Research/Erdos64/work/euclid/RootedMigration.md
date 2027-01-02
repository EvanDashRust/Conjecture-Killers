# A same-pair obstruction with one separator budget

2 January 2027 UTC. Conditional on the local signed inputs identified below. Combine [JointForest](JointForest.md) with Archimedes' [HubDescent §7](https://github.com/EvanDashRust/Conjecture-Killers/blob/74bf048e2075acdb80d24ca30f89e5a8de326a15/Research/Erdos64/work/archimedes/HubDescent.md#7-a-reusable-count-of-branches). This allows arbitrary old arity, arbitrary excursion packing and an arbitrary number of hubs **in one child**. The extra price for an unbounded hub list in the class count is \(O(t/D)\). The argument also localizes the obstruction to many separate physical branches unless it occurs on an old-to-hub pair.

## 1. Statement

Use §1 of JointForest in the true 2-connected one-defect minimum H of order N. In particular S is a hitting set of t ordinary sites, \(t\le2q\) available by V876, D is the parent cross-class minimum lower bound, \(\theta=\gamma/32,\ a+2\le\theta^2 D,\ F\le\theta D\). A child C is a component of \(U-S\) seeing one old class X as well as hubs in S. In formulas below X means precisely the old labels used by C. Its minimum \(D_C\) is taken over X-to-hub proper paths inside C. The stars include all true incidences. The single possible old defect is allowed.

Fix \(R\ge 2\) and any desired finite scale separation \(A_0\) **before D**. There are constants depending on those choices and the fixed inputs only. Once D is sufficiently large, all but
\[
                         \boxed{t+O_{R,A_0}(t/D)}
\]
old classes have all the following properties.

* Every approach to S costs at least \(\theta D\). In every child there is an actual incidence e with \(p(e,f)>R D_C\) for every opposite-type exit f. This uses the same convention as JointForest.
* In every child, either some actual old-to-hub pair obeys \(p^C_{xh}>R d^C_{xh}\), **or** a smaller rooted region of scale \(L\ge D_C/2\) has at least \(c_{R,A_0} L\) separate attachment sites. Each has a private branch with a hub-to-hub pair of ratio \(>R\), with a hub at rooted distance \(>A_0 L\), and with at least \(c'_{R,A_0} L\) different ordinary feet of hub incidences. The far hub need not be an endpoint of the ratio pair.
* In particular every child has a genuine different-group ratio \(>R\). The multiplicity in the second alternative is a count of **disjoint regions**, not distinct hub names or simultaneous traversals. It costs \(\Omega_{R,A_0}(L^2)\) different ordinary sites if \(A_0\ge1\).

The first bullet and second can share an exceptional list but do not have to share any path witnesses. At fixed t the bound is at most t eventually. Here and below t is the order of the actual chosen hitting set. There is no deduction that t must be small.

## 2. A rooted test with a cheap actual prefix

It suffices to analyze a child in which **all** old-to-hub pairs satisfy \(p^C_{xh}\le R d^C_{xh}\), with \(D_C\ge\theta D\). A rooted test consists of a connected ordinary subset Z of C with all its incidences going to Z, a single designated root r, and a nonempty subset of S. The root is either an old label or an ordinary site outside Z, is used, and is distinct from S. An actual prefix from one old label x to r of length b avoids Z and S and has no other old label. The trivial prefix is permitted. Require
\[
          L=\min_h d^Z_{rh}\ge D_C/2,\qquad b\le\theta L .
\]
If X is a singleton use the original test initially. Otherwise apply the one-joint reduction in JointForest §2, cutting X from the hubs. It retains a path with the least original price apart from its prefix and has prefix cost at most \((a+2)/2\le\theta^2D/2\). The remaining minimum is at least \(D_C-(a+2)/2\), so both conditions hold.

Among these actual rooted tests take one with largest L. No assumption of a new minimum graph is made. For every retained hub h,
\[
             b+p^Z_{rh}\le p^C_{xh}\le R d^C_{xh}
                           \le R(b+d^Z_{rh}).
\]
The same prefix works for the minimum and maximum because it misses the entire rooted interior. In particular \(p^Z_{rh}\le 2R d^Z_{rh}\). The prefix and the rooted tests from separate old classes are disjoint off S and the original old labels.

## 3. Trim the rooted through-core

Choose a hub y realizing L. Inside Z with just the two terminal labels r and y, take K to be the ordinary sites of all simple r,y paths. Every foot at r or y is included since Z is connected. K is connected, and every component W of \(Z-K\) attaches to K at exactly one site v. To see this, the union of all through paths consists exactly of the blocks and bridges on the r,y block chain. In a nonbridge block each site lies on a path across the two chain contacts by the two-fan property. The ordinary vertices in the first and last blocks stay connected after deleting their end labels. If both labels belong to one block, deleting both could disconnect that block, but Z is connected and every off-chain part attaches at only one joint. Thus the ordinary through set remains connected also then. No omitted part can hang at r or y alone, for the same reason.

For each v choose a fixed r-to-v prefix of a through path, cost \(b_v\le 2RL\). Its concatenation with the old prefix is simple. Put
\[
    C_0=(2R+1)/\theta,\qquad A\ge\max(A_0,8R C_0,256R/\gamma).
\]
A gate v is marked if one attached component W has a hub h with \(H=d^Z_{rh}>A L\). This is a condition on the actual rooted **minimum**, not the cost of some chosen path in W. For every marked gate choose one such W and h. They are different components for different gates.

Each chosen W also contains an approach from v to a hub g of length at most \(C_0 L\), with open interior in W. Otherwise W with root v and prefix cost \(b+b_v\le(2R+\theta)L\) would be a valid rooted test of strictly larger minimum. The new prefix avoids W and all hub sites and all ordinary stars remain present. Therefore \(d^Z_{rg}\le(2R+C_0)L\), so \(g\ne h\). This is the first simultaneous distance variation in a single branch.

If there are fewer than \(\delta L\) marked gates, drop **all** off-core components at the marked gates, leaving K and all other off-core components. Only marked gates can lose ordinary incidences, regardless of degree. The path to y remains. Every surviving hub has \(d^Z_{rh}\le A L\) since an incidence directly on K is accessible within \(2RL+1\). Thus every root-to-hub price in the retained test is in \([L,2R A L]\), and the low count is at most \(1+\delta L\). Take \(\delta>0\) sufficiently small in terms of the threshold of M's [radial_cut_power §8](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/radial_cut_power.md#8-a-simultaneous-bound-of-arbitrary-moment) at ratio \(2RA\), exponent 1, tolerance \(\gamma/2\). This test qualifies once D is sufficiently large.

If it succeeds, lift its interval by the prefix b, obtaining excess at least \(\gamma/4\) times the price of a lifted actual minimizing path. Indeed \(b\le\theta L\); the new minimum used in the inequality is at least L. Hence this is a forest certificate of JointForest §3. Failures on a list from distinct old classes have total L at most \(C(t+f)\) for f failures since they use at most t hubs and f separate roots. Thus at most \(O(t/D)\) failures occur. The estimate allows the marked-gate cost within a fixed small fraction of L.

## 4. A far branch must have many distinct hub feet

At a marked gate take W and h from §3. Let m be the number of distinct ordinary sites of W with any hub incidence. Keep just W, its edges to v, and its edges to h. No direct vh edge is used. Count the low sites in this actual connected subgraph. There are at most \(m+3\), including v,h and the possible original defect. Denote its v,h extrema by d and P. The fixed r-to-v prefix avoids W. It gives
\[
                d\ge H-b_v,\qquad P\le 2R H,
                \qquad b+b_v\le \gamma H/64 .
\]
The last bound follows from the choice of A. If \(m\le\epsilon H\), use the guarded connected signed estimate [M label_detour §1 (2)](https://github.com/EvanDashRust/Conjecture-Killers/blob/4c22f73f65c1c46b7041893a6d451823f66eb16a/Research/Erdos64/work/mabel_ii/expansion/label_detour.md#1-statement-and-price-input) at \(\eta=\gamma/(32R)\). For a sufficiently small fixed \(\epsilon>0\) its error \(C_\eta(m+4)\le\gamma H/8\) at large D. It supplies an interval of excess at least
\[
             \gamma d-\gamma H/16-\gamma H/8 .
\]
After the actual prefixes of total cost \(b+b_v\) this is at least \((\gamma/4)(d+b+b_v)\), as \(d\ge(1-\gamma/64)H\). This again gives a genuine old-to-hub certificate. In these uses the actual terminal price \(d+b+b_v\) is for the path supporting the estimate. It need not be globally shortest at its old pair.

Therefore, when no such certificate is taken, **each** chosen branch at the \(\ge\delta L\) marked gates has more than \(\epsilon H\) distinct hub feet. Their hub incidence counts exceed two for large D.

## 5. Force many separate ratio witnesses

For each chosen W include its attachment v, all its ordinary edges to v, and all its hub incidences at W. Omit any direct v-to-hub incidences in this test. The rooted region \(W\cup\{v\}\) has only v as a potential lost-star site, apart from a possible original defect. These ordinary regions are disjoint over distinct gates and over selected classes. They miss S, and strict size holds by containment in the parent. Drop at most one region containing the original defect.

For the regions with every actual hub pair of ratio at most R, [A HubDescent §7](https://github.com/EvanDashRust/Conjecture-Killers/blob/74bf048e2075acdb80d24ca30f89e5a8de326a15/Research/Erdos64/work/archimedes/HubDescent.md#7-a-reusable-count-of-branches) gives \(O_R(t)\) regions in total. Its hypotheses concern at least three **incidences**, one possible root loss and common uncharged label reuse. Its proof uses the signed and simultaneous inputs and the finite bounded-price power projection. All three checks matter. We use it on the individual private branches, not on C, where a lost site need not be shared.

Consequently a chosen child with fewer than \(\delta L/2\) separate large-ratio branches uses \(\ge\delta L/2\) of these moderate regions or the one discarded region. Since \(L\ge\theta D/2\), this accounts for only \(O_R(t/D)\) classes. Any ratio violation inside one branch is an actual ratio violation in C on the same hubs. Restoring sites cannot decrease the maximum or increase the minimum. Distinct branches may report the same pair. Their supports include distinct gates and their own open sites.

## 6. One count and a further scale constraint

To count all exceptional classes at once, take one failed demand per class. Give priority to the short approach, then any entrance failure (JointForest §5), then one child failing the second bullet of §1. In the latter test all old-to-hub pairs are moderate. Steps 2–5 give one signed certificate, a charged aggregate failure, or at least \(\delta L/2\) charged branches. All signed certificates together with the short approaches form **one** forest by JointForest §3, since their old classes and ordinary supports are disjoint. Charge its at most t edges once. Separately sum the two \(O(t/D)\) failure counts. This proves the assertion, including simultaneous treatment of all children by choosing a violating one whenever one exists.

In fact each chosen far branch must see intermediate hub scales. Write \(d_j=d^Z_{rj}\) and let \(T\ge(2R+C_0)L\). If a hub incidence in W has \(d_h> C_1 T\), where \(C_1=2R+(2R+1)/\theta+2\), then W sees a hub j with
\[
                           T<d_j\le C_1 T .
\]
Take the ordinary union of all r-to-hub paths for names with \(d_j\le T\). This contains K. It has the same single-joint property by identifying just those hub labels to an auxiliary target **for the through-core geometry only**. Every through path is proper and has length at most \(2RT\). No dyadic avoidance or degree test is applied to the identification. The far incidence foot is outside this union. Its remaining component lies in W and has one gate, accessible at cost at most \(2RT\). It sees no hub of distance at most T, since every incident foot of such a hub is in the union. Its minimum from the new gate is at most \((2R+1)T/\theta\) by maximality of L with the extended prefix. Joining these two paths gives the required j. A suppressed core vertex need never be counted as an ordinary foot.

Thus the secondary alternative cannot be isolated to a single far hub against a bounded cluster of near ones as the separation factor grows. At fixed A only finitely many intermediate scales are obtained. The constant in the number of branches depends on A. An unrestricted ceiling, a positive exponent for congestion and a large **all-pair** minimum at a high-ratio descendant remain open.

## Verification

[Core controls](check_core.py) compare all actual paths to the rooted through construction, the losses at every subset of gates and the extension inequalities for repeated hub names. [Receipt](check_core.txt). These check finite geometry. The conditional analytic charges are not evaluations of their constants.
