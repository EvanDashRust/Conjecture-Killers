# Pass 829 — Broken Chain: exclude compatible multi-contact returns at a top-gap middle

**Status: a strict physical improvement on Pass 828.** At a genuine last (top) gap, ordinary two-contact bodies cannot serve the middle of the upper track, as shown in Pass 828. We now remove the arbitrary compatible multi-contact option as well: an actual tripod through three contacts creates a strictly smaller crossing cycle. Consequently a large top gap forces real contacts into components meeting the common fixed strips. An ordinary receiver with an empty fixed strip set cannot have a nonunit top gap under the shortest-crossing choice. This is an absolute exclusion of this subclass, not the universal series ceiling.

## 1. A rigid short-span price near a top gap

Use Pass 828 notation: minimum (M,c) crossing tracks U,V of lengths l,L, M=l+L, full prices p_-=c+l≤a and p_+=c+L≥b, gap g=b-a. Write Delta=a-p_-, T=P-p_+, where P is the true maximal terminal price. F is the common fixed strips excluding x,y. C is relatively isometric in G-F.

For any actual clean passage of price r between two V sites of along-V separation s, with interior avoiding C and F, substituting it for that span gives a real terminal path of price p_+-s+r. If r<s and that path were still on the upper side, it would form an elementary crossing with the old lower path, active size M-s+r<M. This is impossible. Hence any such shortening crosses to price at most a, so s-r≥p_+-a=Gamma-Delta, where Gamma=L-l. The old and shortened upper paths themselves now give an elementary crossing cycle of length s+r≥M. Together these yield

\[
       2s\ge M+p_+-a=2L-\Delta .
\]

Thus for every span s<L-Delta/2, no compatible clean route can be shorter than s. Nor can its price exceed s+T by the true global maximum. We have the uniform exact restriction

\[
       \boxed{s\le r\le s+T\quad(s<L-\Delta/2).}              \tag{1}
\]

At a top gap T=0, all these actual clean path prices are precisely s. This strengthens ordinary same-track circular-distance information even when the span is greater than M/2.

For an internal U contact i and internal V contact j, any compatible clean passage r gives both actual crossed terminal prices; their maximum cannot exceed P. As in Pass 828,

\[
 r\le T+\min(j-i,\Gamma-j+i),\qquad
 r\ge\min(i+j,M-i-j).
\]
Since the latter minimum is at least the former minimum without T plus 2 min(i,l-i), a cross body requires T≥2 min(i,l-i). In particular at T=0 there is **no** compatible clean passage between internal U and internal V, regardless of the number of other contacts in its body or the degrees of its interior. This uses no ordinary-pole margin.

## 2. Rigidity of compatible tripods

Set D=floor(Delta/2). Consider a middle V site at coordinate j with D<j<L-D. Its span to every other V site is strictly less than L-Delta/2. Let Z be a connected component of H-V(C) lying entirely in G-F, with three distinct V contacts a_0<j<b_0 in the order along V. Even without ordinary interior degrees, inside Z choose an actual tree connecting these three contacts as leaves: attach one real contact edge for each and take a minimal connecting tree among their interior neighbors. Its branch site lies in Z, giving three positive arms alpha,beta,rho to a_0,j,b_0 respectively, disjoint except at the branch.

Write s_1=j-a_0 and s_2=b_0-j. By (1),

\[
 \alpha+\beta=s_1+e_1,\qquad \beta+\rho=s_2+e_2,\qquad
                  0\le e_1,e_2\le T.
\]
The extreme clean passage through this tripod has price alpha+rho=s_1+s_2+e_1+e_2-2beta. If beta>T it strictly shortens the original V span from a_0 to b_0. The resulting full path is on the lower side, by the argument of §1 (otherwise a smaller crossing with the old lower path exists).

But there are also two upper-side paths: replace just the a_0-to-j V segment by the two corresponding tripod arms, or just its j-to-b_0 segment by the other two arms. Their full prices are at least p_+ (and at most P by definition). The shortened path and the first of these upper paths agree up to the branch site, and again from b_0 onward. Their intervening tracks are disjoint: one is the rho arm, the other is the beta arm followed by the actual original V segment j-to-b_0. They form an elementary crossing cycle of size

\[
                   \beta+\rho+s_2=2s_2+e_2 .
\]
The other upper path gives the symmetric crossing cycle of size 2s_1+e_1. Both must be at least M. Hence s_1+s_2+T≥M, in turn L+T≥M, equivalently T≥l.

We have proved: if T<l, then every such physical middle tripod has **beta≤T**. At a top gap T=0 this is impossible, because its middle arm is a nonempty real path to an interior branch vertex. No shared or repeated route sites are being counted as independent.

More generally, for any clean path R between two V contacts a_0,b_0 straddling the middle j, connect j through the component to the first meeting with R by an actual path avoiding its open interior. The same price equations hold for the two R sections, and the two splice comparisons above imply that when T<l the connector has length at most T. This is an actual proximity law to any such chosen extreme passage, not just a potential triangle inequality.

## 3. At a top gap, every compatible body with a middle contact is impossible except one defect body

Assume T=0. Any compatible component with an internal V contact cannot also have a contact on internal U by §1; its contacts therefore all lie on V (the two active ends may be included). If it has three or more V contacts, consider any triple in their V order. A real tripod among these three exists as above. The two consecutive clean passage prices are at most their corresponding V spans because p_+=P. Consequently the extreme tripod path is strictly shorter than the full V span, by twice its positive middle arm. The argument of §1 forces the extreme span ≥L-Delta/2.

Therefore if a component has a middle contact j∈(D,L-D), j cannot be an extreme in any such triple (its span to any other V site is too small). If it has at least three contacts, there must be one on each side of j; otherwise choose two on the same side along with j to obtain a forbidden triple span. Now its straddling tripod is impossible by §2. Thus no compatible body with three or more contacts can serve the middle at a top gap.

If an ordinary compatible component has exactly two contacts, one of which is j, (1) makes every clean passage price exactly its V span. Pass 828 §3's finite additive comparison after stripping at most two real leads gives maximum≥2 minimum+1, contradiction. A single-contact component is impossible by 2-connectivity of H. We allow at most the original bivalent site itself and the two contacts of a possible exceptional exactly-two-contact body containing that defect: at most three middle sites. If the receiver is ordinary, all these exceptions are absent.

Every other middle V vertex is full in H and C is induced, so it must have a neighbor in some noncompatible component of H-V(C). Any component outside the physical receiver but missing F can touch C only at the two actual receiver terminal ends (Pass 826), not its middle. We obtain the exact price-and-site bound

\[
 \boxed{\begin{array}{l}
 T=0:\quad\text{at least }L-2D-1-3\ \text{distinct middle V sites}\\
 \text{touch actual components of }H-V(C)\text{ meeting }F .
 \end{array}}                                                \tag{2}
\]

Replace 3 by zero when the receiver is ordinary. Since Delta=Gamma-g at the top gap and 2D≤Delta, the right-hand side is at least l+g-4 (ordinary: l+g-1).

In particular when F is empty, an ordinary actual receiver **cannot** have such a shortest active exchange at any nonunit top gap, indeed at any positive gap, since l+g-1≥1. For an exceptional receiver with F empty, (2) forces g≤4-l≤3. Hence a top gap of ≥4 forces a nonempty common fixed strip, even if the defect lies inside the receiver. These conclusions concern the chosen minimum-M comparison and are not claims that arbitrary receiver gap-crossing paths have empty strips.

## 4. Status and next target

This closes the compatible high-contact alternative for the *middle of a genuine top-gap exchange*. The large gap in Pass 816 is the last gap exceeding the absorption width, not necessarily the actual top gap, so T can be large. Pass 828's exact upper reserve bill and Pass 818's aggregate signed top-cluster debt remain necessary for that general case. For T<l we now have a strong proximity law for multi-contact returns, without insisting T=0. For T=0, any large gap's middle reconnects in the actual components reaching the fixed strips, not merely in expensive bodies of arbitrary boundary size. The next step is to handle those strip-reaching components or reduce the headroom T on the relevant last-large-gap receiver by a legitimate smaller comparison.

No unrestricted graph-independent series-class ceiling or radius floor improvement is asserted. The ordinary two-contact exclusion uses only the separately named finite full_third theorem, not the disputed Pass 804 numerical power estimates. The tripod argument itself is exact finite physical path geometry.

[Controls](check_pass829.js) enumerate actual top gaps and compatible bodies, including explicit one-tripod constructions in which an apparently natural top-gap cycle necessarily has a smaller real crossing exchange. Two independent tripod fixtures also verify the larger backtracking terminal path. [Receipt](check_pass829.txt). These are synthetic geometry checks, not a dyadic-free minimum census or Lean proof.
