# Local repetition suffices when the witnesses are disjoint paths

2 January 2027 UTC. In [cycle promotion](cycle_promotion.md) we bounded how many representatives an original group supplies in the entire graph. When the groups themselves follow disjoint paths it suffices to bound the count on each **initial consecutive list** of marks. Repetitions on different cycles can pay for more links.

## 1. Statement

Use a vertex-disjoint family of simple cycles with N marked arcs, different representatives and the same arc conventions as [before](cycle_promotion.md#1-statement). Let the ambient graph have a set A with fixed retention coefficient C. There are vertex-disjoint paths \(Q_i\) in that graph, each containing a different assigned member of A. Each representative lies on one of these paths. They need not be separate outside the cycles: the paths can enter and leave the cycles repeatedly, but the paths are mutually vertex-disjoint throughout.

Suppose P is a growing scalar parameter, \(N\le P^{O(1)}\). On each initial cycle split the cyclic list of its marked arcs into consecutive nonempty lists. Suppose there are u lists altogether, each \(Q_i\) supplies at most s representatives per list, and
\[
            \frac{us}{N}\le P^{-\epsilon},\qquad
           \text{each initial cycle has at least }sP^\epsilon
                                      \text{ marks}              \tag{1}
\]
for some fixed \(\epsilon>0\). Then one simple cycle contains at least \(N/16\) **whole** marked arcs at large P. In particular this holds when each list has length at least \(sP^\epsilon\). No upper bound on the total representatives on an individual \(Q_i\) is needed.

## 2. Charging links between the current cycles

Suppose the conclusion fails. Use the same stages and bin operation as in [the original promotion proof §§2–3](cycle_promotion.md#2-one-operation), with initial threshold \(H_0=sP^{\epsilon/2}\), \(H=H_0(3/2)^j,\ e=1/(200(j+1)^2)\). We need only \(O(\ln P)\) stages, through the first with \(H>N\), so all rounding requirements hold. Track pieces of the original lists, allowing reversal. After the operations in any stage, every retained arc belongs to one such piece lying consecutively on one current cycle. There are at most
\[
                   U=u+O(N/H_0)                                  \tag{2}
\]
pieces altogether. Indeed cutting at two sites within one bin can split at most two lists, with every removed mark in one deleted interval in cyclic order, including its two boundary losses. The retained lists stay consecutive within retained sections. A cycle consisting of a single list can be viewed with a fixed start. A cut meeting this start causes no extra loss beyond a constant per bin. Discarding whole cycles adds no splits. There are at most \(2N/H\) operations counted with multiplicity of used bins in a stage, and we sum a geometric series. In applying (2) below one may assume \(s\le N\).

In particular \(sU/N=O(P^{-\epsilon/2})\), including all cuts at later stages.

Consider the residual small cycles of a stage after the operations stop. In the original notation, fewer than or equal to
\[
                            W=10^5 N/(e^2H)
\]
disjoint links touching small cycles are possible. We claim their surviving total mark count S is less than \(N/\ln^2 P\), provided total surviving mass is at least \(N/2\). Suppose otherwise.

For a collection of these cycles with mark total T, let \(d_i\) be the number of surviving list pieces on cycle i and let \(a_i\) count the **different** paths \(Q_j\) represented by its marks. That cycle has \(h_i\le s d_i a_i\) marks. By Cauchy–Schwarz
\[
              \sum_i a_i\ \ge\
             \frac{(\sum_i\sqrt{h_i})^2}{sU}
                 \ \ge\ \frac{T^2}{2HsU}.                       \tag{4}
\]
For \(T\ge S/8\) this is much larger than W, since the ratio is at least a fixed multiple of \(P^{\epsilon/2}e^2/\ln^4 P\). We detail the use of this incidence count.

Call an incidence between a small cycle and a path \(Q_j\) multiple if that path has representatives also on any different current cycle. The number of multiple incidences is at most \(4W\). Indeed read the successive hits of that one path on the current cycles. For each indicated cycle some transition along that path goes from it to a different cycle, in one direction or the other. Retain the segment between those successive hits. One segment can account for at most two indicated cycles. The different segments along one path may share endpoints, so first keep a disjoint half in path order if necessary. All paths \(Q_j\) are disjoint and each selected transition is a genuine link. The endpoint issue is immaterial at this constant loss.

If \(H\le S/8\), partition the small cycles into two groups each carrying at least \(S/8\) marks by stopping when reaching \(S/4\). By (4) in each group there are \(\gg W\) incidences with ratio tending to infinity even after discarding all multiple ones. Choose one representative on each of those paths in each group. All the chosen paths are distinct. Their assigned A sites and the retention assumption give at least t divided by \(10(C+1)\) disjoint connections when t of these representatives are used on either side. This is the grouping proof with multiplicity one. Following each connection to a transition between different cycles, starting in a small cycle, gives more than W disjoint links. An intermediate large cycle is harmless because the first departure from the starting cycle already has a small end.

If \(H>S/8\), then \(W=O(\ln^6 P)\). Choose small cycles until their mass first reaches \(S/4\). As no cycle already has \(N/16\) marks the complement has mass at least \(N/2-S/4-N/16\ge N/8\). The chosen side supplies more than any fixed multiple of W different singly represented paths by (4). The complement supplies at least \(N/(8sU)\) different paths, since a path supplies at most s marks on each surviving piece. This too is more than any fixed multiple of W. Those paths are all different from the chosen single incidences. Apply the same disjoint connection argument to get the contradiction.

Finally the discard loss is at most \(O(N/\ln P)\) over \(O(\ln P)\) stages, besides the unchanged cutting loss through \(3N/100\). This justifies the retained mass assumption at each stage and proves the claim as in [the earlier proof](cycle_promotion.md#3-the-loss-from-the-residual-small-cycles).

The local restriction on marked lists and the available disjoint \(Q_i\) are separate requirements. In particular an arbitrary partition into unrelated groups with no actual paths would not justify the multiple-incidence step.

[Checks](cycle_local_groups_check.py) and [receipt](cycle_local_groups_check.txt) cover fragment counts, path-order selection and local repetition.
