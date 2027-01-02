# Pass 940 — Leviathan: the repeated-bank hubs cannot separate the minimum, and the defect pins large branches behind actual bridges

This is a separate true-minimum argument, independent of the bounded-ratio and local path-width inputs. It is aimed at converting the local banks (repeated arms, diagonal and extended cells) into an actual global connected geometry. Large repeated banks cannot occupy many independent components once their two hubs are punctured. Furthermore, in the one-defect case the side containing the defect imposes a genuine bridge condition on any further cut that leaves many intact arms elsewhere.

## 1. A finite deletion rule

Let H be the true vertex-minimum simple dyadic-free graph in the at-most-one-bivalent class. If a nonempty vertex set C can be removed while every retained vertex still has degree at least three apart from at most one bivalent, then H-C contradicts minimality. The retained graph need not be connected: one of its actual components is a strictly smaller qualifying graph, and all components are dyadic-free as subgraphs. This use does not identify vertices or change any cycle lengths.

In the repeated-bank setting there are m literal pairwise internally vertex-disjoint arms s-v_i-b_i-y, with the indicated original hub incidence at each end. The ends s,y are distinct and full. The original defect, if any, is not one of the chosen interiors (omit at most one arm if necessary). Every retained intact arm provides one distinct true neighbor at each hub.

Let F=H−{s,y}, the actual punctured graph. Each arm's two interior vertices are adjacent, hence lie in one real F component. If F were disconnected, choose a nonempty component containing at most floor(m/2) intact arms (if any component contains no arm choose it). Removing that component affects outside degrees only at s,y, and when m>=5 at least three intact arms remain, so both hubs retain degree at least three. All other retained degrees are unchanged, and if the defect was removed the retained graph has no defect. This violates minimality. Therefore
```
   m>=5  =>  H−{s,y} is connected.
```
In particular the original diagonal and extended-bank bases of this setting all lie in one actual connected punctured graph. The many separated short-link clusters of Pass937 are not allowed to be disconnected from each other except through the hubs. There must be real connections through the punctured complement, possibly long.

## 2. Articulation and the arm-count quota

Take an actual articulation x in F. Omitting x destroys at most one of the selected intact arms. Write m_x>=m−1 for the number of remaining intact arms, assigned to the actual connected components of F−x. Call C a removable-scale side if at least three intact arms lie outside C. Such a side can be deleted in H while keeping both hubs full, and the only additional retained vertex that may lose degree is x. All other vertices have no edge to C (apart from the two hubs) since C is a component of F−x.

Write d_x=deg_H(x) and e_C for its actual number of incidences to C. In every removable-scale side the deletion rule implies
* if x is an ordinary vertex and the original defect is outside C (or at a different retained site), then d_x−e_C<=2, since leaving x full would be admissible;
* if the original graph has no defect, or if the original defect lies in C, then d_x−e_C<=1: leaving x bivalent is now allowed;
* if x is itself the original defect, it must retain at most one neighbor, since otherwise its original bivalent allowance still holds.

For the first case the necessary inequality is also valid as a weaker statement in the other cases. Every removable-scale side consumes at least d_x−2 actual incidences if x is ordinary. Thus a vertex of degree >=5 can have at most one such side, since two would require total 2d_x−4>d_x. For degree four there can be at most two, and for degree three at most three. If x has degree two, it has at most two components directly. These are incidence counts in H, including possible hub incidences in d_x; distinct components cannot reuse one incidence.

When m>=7, there is at most one component of F−x that is not removable-scale: such a component contains at least m_x−2 intact arms, and with m_x>=6 two different components cannot each contain that many. In particular for a high articulation x with d_x>=5, there must be this unique large side (otherwise removing-scale criticality fails at two actual components); there is exactly one other component, with at most two intact arms. Thus HIGH articulations cannot separate two large groups of repeated arms. This is independent of degree magnitude and does not count a high hub as a separating vertex inside F.

## 3. The side containing the original defect forces a bridge

Now suppose the actual unique defect q lies in F−x and its component is C_q. If there are at least three intact arms outside C_q, then by the stronger deletion inequality x must retain at most one neighbor in H−C_q after deletion of C_q. Yet x is an articulation of the connected F, so at least one actual component of F−x other than C_q sees x. Consequently:

* x cannot be adjacent in H to either s or y, because such a hub neighbor would be a second retained neighbor;
* there is exactly one component of F−x other than C_q, and exactly one actual edge from x to that component.

That edge is a genuine bridge in F. This is not a claim it is a bridge in H (it usually has a real hub bypass). It is forced by the one-defect allowance after deleting the q-side. In particular an articulation x that is itself an original repeated-arm interior v_i or b_i, hence adjacent to a hub, cannot have three or more intact arms on the side away from the actual q-component at all. If original H has no defect, the same stronger one-neighbor bound applies to every removable-scale side. An articulation between two groups each containing at least three intact arms is then impossible: removing either side would require at most one remaining neighbor of x, so x has at most two neighbors in total (and no hub neighbor), contrary to original degree at least three. In the one-defect case large separations, if present with q on one side, are behind actual one-edge exits in the punctured graph, not arbitrary high-connectivity branching.

## 4. Actual use and remaining question

This can be combined with the isolated cells/short-link cluster work: the punctured graph is connected, high-degree cuts do not split two large arm banks, and the original defect anchors any large remaining cut along genuine punctured bridges. In particular one cannot evade the short-connector matrices by putting the enormous bank in unrelated components of H-minus-hubs. However connectivity does not bound the lengths of the connecting paths or eliminate the degree-two/three bridge geometry in F. Bridge classes in F are not automatically physical two-edge-cut classes in whole H; the true hub bypasses must be retained and checked. No unjustified transfer of BC-WEAK or BC-STRONG is made.

[Controls](check_pass940.js) and [receipt](check_pass940.txt) exhaust finite arm allocations and cut-incidence vectors for the stated deletion-count consequences. The actual minimality implication is the finite rule in §1, not an assumed numerical graph-order bound.
