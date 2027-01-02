# The complete star requires divergent actual spread at every incident pair

2 January 2027 UTC. **Conditional structural theorem.** This rules out the bounded-scale complete-star branch of [Vivian 967–971](https://github.com/EvanDashRust/Conjecture-Killers/tree/19372b3d466b9d37c39ce38bdeceb79051a5dba7/Research/Erdos64/Vivian_Campaign_2026-12-25) and strengthens the conclusion even at unbounded relative scale. It uses the local signed, marked and finite-test inputs made explicit below. It does not establish Broken Chain.

## 1. Variables and statement

Use the true one-defect minimum H, a through-completed original two-pole receiver, its actual low hull at a, and one genuine outside owner Z, with full ordinary stars and at most the original defect. All local tests including their used labels have strict order below N. Use the actual owner support and the original joint costs of [PrivateLeaf](PrivateLeaf.md). Its true old contacts M have cardinality at least three. Use
\[
   m=\min_{y\ne z\in M}(\tau_{yz}+d^Z_{yz}),\qquad
   D=m-a,\qquad D_{yz}=m-\tau_{yz},\qquad
   H_{yz}=P^Z_{yz}-D_{yz}.
\]
The genuine **proper** extrema at a pair are \(d^Z,P^Z\). All these prices are at least the corresponding tree distance \(D_{yz}\ge D\). Select x in M and put
\[
           L=M-\{x\},\qquad B=\max_{y\ne z\in L} H_{yz}.
\]
Use \(\gamma\in(0,1]\) from the guarded [Mabel connected signed estimate §1(2)](https://github.com/EvanDashRust/Conjecture-Killers/blob/0223c16d0f8f2c198509ddf2dc437da146c014e6/Research/Erdos64/work/mabel_ii/expansion/label_detour.md). Fix
\[
             0<c<\frac{1+\gamma}{3+\gamma},\qquad B\le cD .
\]
In particular \(c=1/3\) is permitted. The V967 complete-star case has \(B<(D-6)/3\) or a stronger bound. The following holds under the written guards even without specifying which pairs at x exceed that threshold.

For D sufficiently large the x private-arm decomposition exists. Let T denote the **least** genuine x-to-joint minimum among its arms. Then, for each fixed \(R\ge1\) and sufficiently large D in terms of c, R and the named inputs,
\[
       \boxed{\qquad
                P^Z_{xz}-d^Z_{xz}>R T
                    \quad\text{for every }z\in L .
                 \qquad}                                     \tag{1}
\]
Here \(T\ge (1-c)D/2\). No bound on \(m/D\), on the tree diameter or on the number of labels is needed. The spread in (1) is the **raw spread at that same pair**. A pair with an entirely late narrow menu would violate it even when \(H_{xz}\) was enormous.

Moreover if \(J=\max_{y,z\in L,\ y\ne z}D_{yz}=O(T)\), the least actual ratio \(P^Z_{xz}/d^Z_{xz}\) over z in L diverges. This applies in particular when \(m/D\) is bounded.

## 2. Fixed pole in the core

The x pendant in the access tree has length at least \(D/2>1+B/2\) for large D. Remove x and use the return core K of L, with its true incidences. By [PrivateLeaf §2](PrivateLeaf.md#2-an-actual-arm-with-no-charge-for-arity) every component outside K attaches to one ordinary joint in K. Every such component sees x, since otherwise that one joint would disconnect H. All neighbors of x in Z belong to these components. They are the actual arms \(U_i\), with joints \(v_i\), and minima and maxima \(d_i,P_i\) between x and the joint. They retain every ordinary star, with no restriction on degree at their ends. Each \(d_i\ge(D-B)/2\) by the tree-map distance. Thus \(T=\min_i d_i\) has the asserted lower bound.

Every ordinary site of K is on a proper L-to-L route, by splitting a defining path at labels, and has degree at least two there. Its only possible degree losses below three are at the actual joints and the original defect. The ordinary part of K is connected. Indeed in the connected ordinary Z any off-core excursion between different ordinary sites of K would contradict the one-joint property. All actual proper prices between the labels in L are unchanged. These facts also follow from V968 §1. They use only the private-arm guard and the physical topology. We do not need an upper bound on x's inward incidence in any arm, or even that the joints are all different.

Assume for contradiction that **one** actual \(z\in L\) has raw spread at most RT at x,z. Choose any i. A route from \(v_i\) to z inside K, ordinary except at z, exists by connectedness. Every such simple path can be prefixed by any actual x-to-\(v_i\) passage in \(U_i\). Therefore
\[
   P_i-d_i\le RT,\qquad
   \operatorname{spread}\{\text{ordinary approaches in K from }z
                                       \text{ to }v_i\}\le RT .   \tag{2}
\]
Fix one continuation for the first inequality and one prefix for the second. This is the all-incident observation of V967 §1 applied to **differences**. The label z stays the same for all i. No pair attaining the overall activation m is needed.

## 3. The joints have separation proportional to T

We give the argument to specify the input from V971 §1. Each \(P_i/d_i\le1+R\). The strict connected arm test has at most three sites below degree three counting both terminals and the possible actual defect. By the guarded connected signed estimate with \(\eta=\gamma/(2(1+R))\), an interval of actual arm prices has signed excess \(E_i\ge\gamma d_i/2-4C_\eta\). Any two different arms with different joints use disjoint ordinary sites outside K and have only the common x. With a shortest K connector between their joints, their two intervals give a genuine interval of simple cycle lengths. Its excess is \(E_i+E_j\) less the connector cost. Nonnegative excess gives a dyadic, so the connector costs more than \(E_i+E_j\). In particular the **distinct** joints are separated by at least \(\lambda T\) in K, with \(\lambda=\gamma/2\) once D is sufficiently large. If several arms had the same joint, just use one of them for (2) and for the separation bound. Only distinct damage sites will be counted.

## 4. A second private branch with all damage visible

For \(|L|=2\) take A to be the entire K with the two genuine terminal labels, oriented from z. Its two-terminal minimum \(d_A\) is at least D, and its spread is at most B. All sites are on two-terminal paths. Each simple path from z to a joint in A that avoids the other label has spread bound (2). When using all paths for the mark test below, we must also account for paths visiting that other label. This issue is handled explicitly in §5.

For \(|L|\ge3\), fix any \(y\in L\). Restrict the same access tree to L. Write \(h_y\ge D/2\) for the pendant at y and put
\[
       B_y^0=\max_{b\ne b'\in L-\{y\}}H_{bb'},\qquad
       B_y^1=\min_{b\in L-\{y\}}H_{yb}.
\]
The same topology argument inside K, with no minimum-degree requirement, gives a genuine private branch at y. Use any one with open ordinary set V and sole ordinary joint w on the other-label core. Take A to consist of V with its true contacts y,w and all incident edges of V. There are no other contacts for V inside K. As in V969 §2,
\[
              d_A\ge h_y-B_y^0/2\ge (1-c)D/2,\qquad
                           P_A-d_A\le B_y^1 .                   \tag{3}
\]
The first bound follows by tree distance from y to the remaining core, the second by fixing a w-to-b continuation outside V for each other b separately. Every site of A lies on a y,w path. A proper through-K path visiting V must enter and leave through those two distinct contacts. The number of sites below three in A satisfies
\[
                         z_A\le n_A+3 ,
\]
where \(n_A\) counts distinct original \(v_i\) in its **open** part. The two terminals and original defect pay the three. This same inequality holds for K in the two-label case. No incidence from an arm attached to w is credited to V.

If \(z=y\), every simple y-to-\(v_i\) path inside A for these internal joints has the spread bound (2). The joint w is ordinary in K. If \(z\ne y\), prefix a fixed z-to-w path in K avoiding V and all labels other than z. This gives (2) for all w-to-\(v_i\) paths in A **avoiding y**. It does not bound paths going through y. The following slight extension of the mark test is needed in precisely these latter cases.

## 5. Omitting the opposite pole in the mark hypothesis

In [MarkedSpread](MarkedSpread.md), suppose only that the spread of s-to-u paths **avoiding t** is at most \(R D'\) for each internal mark u, with the s,t assumption unchanged and \(D'\) the scale of that theorem. In our applications \(D'=T\). The bound of that theorem still holds.

Use the same cut set S including both poles and the same tests U, **retaining** t wherever it occurs. For a mark u some s,t through path visits u. Its prefix avoids t and costs at most \(h(u)+k\), since the suffix costs at least \(d-h(u)\). Thus the avoiding maximum to u is at most \(h(u)+k+R D'\). In any U with marks, choose the prefix from s to its first U site r along such a path toward one mark. This prefix avoids t, in particular \(r\ne t\). For any mark u in U, the proof of MarkedSpread §2 now gives the required \(O_R(D')\) cap on all r,u paths in U **avoiding t**.

If one uses t, its r-to-t prefix is bounded by \(d+k-h(r)\) by the true s,t cap. This is at most the height range of U plus k. For the remaining simple segment from t to u, approach this segment from s along a true s,u path avoiding t. Stop at the **first** segment hit b, which cannot be t but may be u. The approach has cost at least \(h(b)\). Its continuation along the segment to t gives an s,t path, and its other continuation to u gives a path avoiding t. Hence the two segment parts cost at most
\[
                       d+k-h(b),\qquad h(u)+k+RD'-h(b).
\]
These are again \(O_R(D')\) because t,b,u belong to the same bounded-height U. The two continuations are tested separately. We now have the full bound (2) of MarkedSpread there, so its ordinary block argument applies unchanged. This avoids any degree charge per neighbor of t.

## 6. Absorb the damage and use the signed interval

Apply this form of MarkedSpread in A, from the pole specified in §4, with \(D'=T\). The scale grows, \(B\le 2cT/(1-c)\), and the simple paths avoiding the other pole have the requisite spread by (2). The distinct internal marks stay \(\lambda T\)-separated since A is a subgraph of K. We obtain
\[
                 n_A\ll_{R,c,\lambda}1+(n_A+3)/T .
\]
Absorb for large T, giving \(z_A=O_{R,c,\lambda}(1)\). A single large branch cannot evade this by concentrating many joints at a common height.

In either case \(d_A\ge(1-c)D/2\), \(P_A\le d_A+cD\), so \(P_A/d_A\le 1+2c/(1-c)\). Choose a fixed \(0<\gamma'<\gamma\) with \(c<(1+\gamma')/(3+\gamma')\). Apply the connected signed estimate in the strict graph A, choosing \(\eta\) so small that \(\eta P_A\le(\gamma-\gamma')d_A/2\). At large D it gives an interval \([l,u]\) with \(u-2l\ge\gamma'd_A\). Therefore
\[
                cD\ge P_A-d_A\ge (1+\gamma')d_A
                               \ge(1+\gamma')(1-c)D/2 ,
\]
a contradiction to the choice of \(\gamma'\). This proves (1). For three or more labels in L the more precise inequalities (3) similarly force \(2B_y^1\ge(1+\gamma')(2h_y-B_y^0)\) at **every** y under the supposed narrow x,z menu. There is no fixed positive gap below \(D/3\) required in the argument.

## 7. From spread to genuine ratios

For any z in L take an arm of minimum T and its joint v. A proper L-to-L path containing v exists in K. If it has z as an end, use its suffix to z. Otherwise approach its ordinary part from z using only ordinary sites after z and stop at first hit. Both continuations to the ends are genuine proper paths of cost at most \(J+B\). Taking the one through v shows there is an ordinary v,z approach of cost at most \(J+B\). Consequently
\[
                       d^Z_{xz}\le T+J+B .
\]
When \(J/T\) is bounded, (1) gives the ratio assertion uniformly over z. In particular this eliminates the entire bounded-\(m/D\), bounded-incident-ratio version of the complete star, including the equality-scale escape in V971. At unbounded \(J/T\), the spread conclusion need not on its own imply ratio divergence at each incident pair.

## 8. Assumptions and remaining alternative

The true-label topology and the tree lower bounds are finite. The small cuts in MarkedSpread use the strict site-deficit estimate from Astra with its finite computational inputs. The separated-site count inside an individual nonbridge block uses the guarded RemoteBlock lemma with the signed, arbitrary-terminal and rail-cut inputs there. The interval arguments in §§3 and 6 use Mabel's uniform signed estimate independently. These comparisons require their original finite-test conditions, including the uniformity qualification of V804. No outside owner is used as a new true minimum. No interval argument is being asserted for arbitrary increasing ratios.

A survivor can have a star whose **every** hub pair has divergent spread on the least-arm scale. For a star of bounded tree diameter on that scale **all** incident ratios must then grow, even if all pairs avoiding the hub have near-minimal prices. A different survivor may have costly pairs beyond one star. Neither possibility has been excluded in general.
