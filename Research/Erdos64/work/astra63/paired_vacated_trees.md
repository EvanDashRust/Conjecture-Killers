# Paired trees around a vacated center

[The extension without shortestness](no_shortest_tracks.md) gives a bound of 34 branches when the original pair avoiding v need not minimize total logical length. The original 32-branch version under shortestness follows here.

This supplies actual alternatives in a local two-track module of [vacated windows](vacated_windows.md). The high center v has already been avoided. None of the signed comparisons below requires a shortest route through v. The two tracks are allowed to change pairing, as in [Vivian 402](https://github.com/EvanDashRust/Conjecture-Killers/blob/49998a4ea101a40b73c445483b0a434514384318/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-402.md).

## Precise local input

Use two vertex-disjoint, longitudinally oriented logical tracks P,Q joining the two left to the two right interfaces, in either pairing. They are of minimum total logical length among systems **avoiding v** in the available module. Require that all changes involving the indicated component and portions of these tracks below are legal within that module. The module can be closed with its prescribed outside tracks and caps in either pairing to give one actual simple cycle. The logical graph is simple, with true independent weak intervals or unit edges, and all real cycles avoid dyadics. A logical square is impossible, since its chosen sum is four if all four edges are bare and otherwise has excess at least minus two.

Let U be an off-track component containing v. Consider just the components of \(U-v\) which are trees T with a **single** edge \(vu_T\) to v. Root each at \(u_T\). Every tree site has degree at least three counting its tree edges and its incidences to v and to both tracks, with no other incidences. No upper bound on the degree at v or on the order of a tree is required.

Call a module useful if either it has two layout prices differing by one or two, or it has four layout prices \(p_0,p_1,p_2,p_3\) with
\[
                            p_1+p_2-p_0-p_3=2.
\]
A layout is a pair of disjoint tracks between the same two sets of interfaces, with its real price choices. A two-role equation means each of the two differences can be used separately. It suffices for [the logarithmic signed compression](https://github.com/EvanDashRust/Conjecture-Killers/blob/49998a4ea101a40b73c445483b0a434514384318/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-402.md#3-two-role-compression-and-paid-exact-reserve-on-an-assembled-route) on private modules. It does not assert usable addition of two differences from a single module.

**Claim.** If the module is not useful there are at most **32** such tree branches at v.

Assume throughout the proof that the module is not useful. In particular both original tracks are bare since otherwise keeping the route fixed gives a unit change. Every logical slot traversed by any permissible layout is bare for the same reason. A site of a tree has at most one neighbor on either track. Indeed if two on P have gap d in logical edges, the two-slot detour avoiding v forces \(d\le2\) by minimality. At two this makes a logical square, at one it gives a unit change. A similar argument holds on Q. Thus a leaf (including a root with no children) has one neighbor on each track. We call this pair the leaf labels. Two different leaves cannot share both labels, by the logical square. For the same reason different tree roots cannot share a direct P label or share a direct Q label.

## The crossed use of three branches

Suppose that for one tree j with root u we have two paths from u to sites \(p_j\) of P and \(q_j\) of Q, disjoint except at u and internally in that tree. We also use a route from v through a different tree i to \(p_i\) on P, and through a third tree k to \(q_k\) on Q. Require
\[
                     p_i<p_j \text{ on P},\qquad q_j<q_k \text{ on Q}.
\]
Reversal of both tracks is allowed. These paths stop at their indicated rail sites. Give their prices names \(l_j,h_j,l_i,h_k\), respectively. Let r be a chosen price of vu, and X and Y the rail costs of the two indicated gaps.

Against the unchanged tracks take the following three gains.
\[
 \begin{split}
             g_1&=l_i+r+l_j-X,\\
             g_2&=h_j+r+h_k-Y,\\
             g_3&=l_i+h_k+h_j+l_j-X-Y .
 \end{split}
\]
The first two are separate same-track detours through v, leaving the opposite track fixed. For the third, follow P as far as \(p_i\), take its route to v and then the route to \(q_k\), and continue on Q. From Q at \(q_j\) take the passage through u to \(p_j\), and continue on P. The two new tracks are disjoint. They exchange ends, one using v and the other u, and **neither uses vu**. The P and Q inequalities are exactly the required nonoverlap of the retained prefixes and suffixes. This also verifies that all open supports outside the changed module can remain fixed.

Thus \(g_1+g_2-g_3=2r\). A bare vu gives the required two-role identity. A nonbare vu allows a unit change on the first layout. In particular the configuration is impossible. The computation does not require equal arm lengths or any separation of their magnitudes.

## A common contact on one rail

Take any subfamily all of whose P labels, over **all** contacts in those trees, are a single site p. There are at most five trees in it. We may suppose there are at least two, so Q labels at leaves of different trees differ because their P label p is common. Number the Q sites by unit coordinates. A unary site has one child, hence needs a track contact, and may have both.

Consider a pendant chain starting at a leaf w whose Q label is c, read upward. If its parent z is unary with a Q contact b, then either \(b=c\) or \(|b-c|=3\). Indeed at positive gap the path through z,w connects b and c in three slots avoiding v. Minimality gives gap at most three, with gaps one and two allowing a change of two or one. At gap zero the v-to-c routes through that branch via z directly or via w give a unit change upon extending from v to a different leaf label on Q in another branch. Both are available in a same-track detour, so their used edges are bare. This excludes the zero case.

If the parent is unary without a Q contact, it must see p. If there is a unary grandparent z, it cannot see p because its distance to w is two. It therefore has a Q contact b. Now \(|b-c|=1\). The cost through the last three sites avoiding v is four logical slots. Gap zero would be a square, a positive gap is at most four by minimality, gaps two and three give steps of two or one, and a gap of four would close an octagon. Every edge in the latter detour is bare, since it is used in a legal layout at positive gap.

Hence either kind of tested branch supplies a pair \((b,c)\) with \(c-b\in\{-3,-1,1,3\}\), where the depth difference from z to w is one for magnitude three and two for magnitude one. Two branches with the same signed type are impossible. Reflecting the rail as needed, take the positive type. The c labels are distinct, and therefore the b labels are distinct. Let d be the smaller b label and use the larger pair with \(d<b<c\). Reach v from d by the first branch and continue through the other branch to b or to c. The two detours on Q differ in their gains by
\[
                    \operatorname{dist}_T(z,w)-(c-b),
\]
of absolute value two or one. Every route involved is a genuine alternative for Q with P retained. Both detours may use v even though the original optimizing paths avoided it.

There is at most one tree left without such a tested pair. Indeed if a tree branches, use a deepest site with at least two children. Each child starts a pendant chain. In a chain with no tested pair, the first site off the fork sees p, since it is a leaf or a unary parent of the leaf without Q label. Two such contacts would give a square via the fork. Hence an untested tree is a chain of one or two sites, and its root sees p. Two such roots would give a square via v. This proves the five-tree count. Interchanging P and Q gives the opposite version.

## General labels

A P label of a branch is selectable if its root u admits two paths to that P label and some Q label, meeting only at u, with interiors in the branch. Similarly for Q. At least one pair can be selected in each tree. Every child direction contains a paired leaf. The other possible directions are individual direct contacts. With two child directions use different ones. With a single child and at least one direct contact use a direct contact on its own rail and the child toward the other rail. With no child use the two direct contacts.

Suppose the family has at least seven members. There cannot be a matching of five distinct branches to five distinct selectable P labels. Otherwise take the median of the five P sites for j, with a corresponding split at u to \(p_j,q_j\). If every other branch had only \(q_j\) as Q label, the common-contact bound would be violated. Therefore some branch k other than j reaches a different Q site \(q_k\). Orient both rails simultaneously so \(q_j<q_k\). Of the two available P labels preceding \(p_j\), at least one belongs to a branch i different from k. The crossed use above gives a contradiction. The argument is symmetric on Q.

Take a maximal matching in each of the two branch-to-selectable-label graphs. Discard all branches used by them, at most eight. All selectable P labels of the remaining branches lie in one set of at most four labels, and similarly for Q. Every direct contact of a root is selectable since a different outgoing direction can supply the opposite color. Hence at most eight further roots have a direct contact on either rail, by square exclusion via v. Each other root has at least two children. Its chosen leaf in one child direction has **both** labels separately selectable, using a different child for the other color in each test. Distinct leaves cannot repeat both labels. Thus at most sixteen further branches remain. This proves \(8+8+16=32\).

The argument bounds branches attached by one root edge. It leaves the possibility of many neighbors of v inside single components with multiple root edges. It makes no assumption that the entire off-track part of the original graph is a tree.
