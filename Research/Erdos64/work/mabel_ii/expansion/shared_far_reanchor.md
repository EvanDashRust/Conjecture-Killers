# Two further cuts make the attachment distance condition unnecessary

2 January 2027 UTC. We apply [the far excursion bound](shared_far_depth.md) to a return core. An attachment which is far from the principal terminals in the **current core** can be moved outside the next core by a small deletion. If a deep branch survives this operation, it gains a genuinely new exterior neighbor. Two such gains would force three exterior neighbors, which the individual [fold test](shared_far_fold.md#1-actual-groups) forbids except on a small list.

## 1. Result

Use a simple 2-connected dyadic-free physical graph K of order \(n\le 2N\) with strict numerical one-defect comparison, \(n=h^{O(1)}\), low count \(z=o(h)\), and circumference \(p\le h^{1.05}\). Let A be the actual \(\Theta(h)\) terminals on one cycle selected by [the cycle construction](width_cycle.md#1-the-terminal-and-path-assertions). Require its disjoint path bound and the [small support](width_support.md#1-a-small-induced-support-for-the-new-terminals), together with the inputs of [the fold](shared_far_fold.md) and [ordinary depth test](shared_far_depth.md). Put
\[
            D=h^{0.8},\qquad
                 B=\{v\in V(K):d_K(v,A)\ge D\}.
\]
For any given \(Q_0\) of size \(O(h^{1-\epsilon})\) at fixed \(\epsilon>0\) meeting all A-paths through B, there is an enlargement \(Q_2\) by at most \(h^{0.90+o(1)}\) sites with the following property if \(\epsilon\ge1/10\). For smaller \(\epsilon\) allow \(h^{\max(0.90,1-\epsilon)+o(1)}\) new sites. One can start unconditionally with \(|Q_0|\le h^{0.775+o(1)}\) by §2. An A-path here joins different A sites with no other A visit. Hitting all of these through B hits every simple A-return through B, by splitting at all A visits.

Let \(H_2\) be the component of \(K-Q_2\) containing all but \(o(h)\) of A. Let \(C_2\) be the induced graph on all vertices of \(H_2\) occurring on simple paths between two different surviving A sites there. Count the **different** \(C_2\) sites with a component of \(H_2-C_2\) attached there meeting B. Each component has only one attachment. Write l for this count.

If \(l=\Omega(h)\), K has \(\Omega(h)\) mutually vertex-disjoint simple paths of length at least \(h^{1.6-o(1)}\). In particular
\[
                             n\ge h^{2.6-o(1)}.                 \tag{1}
\]
Consequently for \(n\le h^{2.6-\epsilon'}\) at any fixed \(\epsilon'>0\), a further deletion of \(o(h)\) vertices leaves a component with all but \(o(h)\) of A and **every** one of its sites at K-distance below D from A. This does not bound that component's order or its diameter after deletion. Neither (1) nor the preceding path count applies the dyadic-free disjoint-path exponent at the large ambient order.

## 2. Choosing the two cuts

Disjoint paths with different ends on A, including any internal visits to A, have summed order at most \(h^{1.575+o(1)}\), by the stated path bound. For A-paths hitting B this permits at most \(h^{0.775+o(1)}\) disjoint ones. The claimed starting transversal follows by [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230#page=3), giving a hitting set of size at most twice the packing number.

Write \(E=\max(0.90,1-\epsilon)\). At a stage \(j=0,1\) with \(|Q_j|\le h^{E+o(1)}\), define \(H_j,C_j\) as above, with \(Q_j\) in place of \(Q_2\), and \(T_j=A\cap V(H_j)\). The definition of the core includes all surviving terminals in this component.
 The core is connected and every component off it in \(H_j\) has a single joint in the core. For example add a temporary site adjacent to all \(T_j\). The union of cycles through that site is a nonbridge block, exactly that site and the paths defining the core. Any off-core part with two attachments would extend this block. This uses no comparison after the temporary addition.

By the small support there is one induced U containing A of order at most \(h^{1.575+o(1)}\), with a component retaining all but \(O(\ln^3(2h)d)\) terminals after any \(d\le c h/\ln^3(2h)\) deletions. In \(U-Q_j\) use [the ball removal calculation](shared_far_fold.md#4-an-available-way-to-get-compactness) at radius \(h^{0.70}\). Its **temporary** deletions have size at most \(h^{0.875+o(1)}\). One resulting component therefore contains all but \(h^{E+o(1)}\) of A and has intrinsic diameter at most \(3h^{0.70}\). Denote its A sites by \(T'_j\). This proves existence of \(H_j\), also at the final stage by retention. The \(T'_j\) are in \(T_j\) and have pairwise distance at most \(3h^{0.70}\) **inside \(C_j\)**, since a simple joining path in the temporary component is itself a return. The temporary deletions do not have to be kept.

In \(C_j\) take the set
\[
                       B_j=\{v:d_{C_j}(v,T'_j)>h^{0.72}\}.
\]
A disjoint family of \(T'_j\)-paths through \(B_j\) has size at most \(h^{0.855+o(1)}\), since their lengths in the actual paths exceed \(h^{0.72}\) and the first bound of this section applies. Use Thomas and Yoo on **this induced core** to take a transversal \(S_j\subseteq V(C_j)\) of the same order bound. Set
\[
                      Q_{j+1}= Q_j\cup S_j\cup(A-T'_j).
\]

The size bound persists for these two steps. We have
\[
         H_{j+1}\subseteq H_j,\qquad
                      C_{j+1}\subseteq C_j-B_j .
\]
The first follows from the actual majority in nested deletions. Every return used for the next core has ends among \(T'_j\), lies inside \(C_j\) and avoids \(S_j\), so it misses \(B_j\). Moreover the new deletions inside \(H_j\) are all in \(C_j\). They remove **no site of any old open component** outside \(C_j\).

## 3. Following the final branches backwards

Choose one component at each of the l joints in the question, and one \(v_i\in B\) in that component. For \(j=0,1,2\) let \(U_i^j\) be the component of \(H_j-C_j\) containing \(v_i\), and let \(a_i^j\) denote its unique \(C_j\) joint. These are defined because \(v_i\) survives to the last majority and no \(v_i\) can have belonged to \(C_0\), by the initial transversal.

At each step the old \(U_i^j\) survives intact, still attached to its old joint. Indeed the vertices inside it were not deleted and they belong to the next majority through \(v_i\). The old joint must also survive, since otherwise the entire component containing \(v_i\) would contain no surviving A terminal. Thus \(U_i^j\subseteq U_i^{j+1}\). If \(a_i^j\) remains on the next core it must be the joint there too. If it does not remain then it is inside \(U_i^{j+1}\). In particular two branches with the same old joint would either have that same joint at the next level or would be joined off the next core. Inducting, the different final joints guarantee **different joints at every earlier level**. No disjoint linkage to A was required.

If \(a_i^j\in B_j\), there is a new actual neighbor of \(U_i^{j+1}\) in \(Q_{j+1}-Q_j\). In fact the old joint is then inside \(U_i^{j+1}\). It lies on a simple return with ends in \(T_j\).
 Neither end can be this joint, since it would then have been deleted as a member of \(A-T'_j\). One of the two directions from it avoids the new joint \(a_i^{j+1}\). Follow that direction on the old return until it leaves \(U_i^{j+1}\). Its terminal is either deleted or in \(C_{j+1}\) if reached in the new majority, so it must exit. The first exterior site cannot be a surviving neighbor other than the new joint, and the old return missed \(Q_j\). This gives the new contact. Every previous contact with \(Q_j\) persists because no open site of \(U_i^j\) was removed.

Initially each \(U_i^0\) sees \(Q_0\) by 2-connectivity. Hence if both old joints were in their respective \(B_j\), the final group would have at least three different exterior neighbors in \(Q_2\). The [first fold test](shared_far_fold.md#1-actual-groups) applied at the final different joints bounds the number of such groups by \(O(1+z+|Q_2|\ln(2n))=o(h)\). This is the reason two additional stages suffice.

## 4. Physical consequence

If \(l=\Omega(h)\), for at least one of \(j=0,1\) we have \(\Omega(h)\) different \(a_i^j\) outside \(B_j\). They are within \(h^{0.72}\) of A and at mutual \(C_j\)-distances at most \(2h^{0.72}+3h^{0.70}<h^{0.74}\). Use **the groups at this same stage**, with their \(Q_j\), joints, and original \(v_i\). They are pairwise disjoint and meet all the hypotheses of [the price comparison](shared_far_fold.md#3-the-high-contact-case-at-compact-attachment-sites). Hence the [ladder extraction](shared_far_depth.md#5-a-physical-path-and-the-remaining-distinction) supplies the paths asserted in §1. The fixed choice of stage can depend on the instance.

If \(n\le h^{2.6-\epsilon'}\), necessarily \(l=o(h)\). Delete the l actual final joints together with \(Q_2\). Retention in K leaves a component containing all but \(o(h)\) terminals. It is inside \(H_2\) and cannot meet a component of \(H_2-C_2\) containing a B site, since every such attachment was deleted. As \(C_2\) misses B, this proves the distance claim.

For clarity this changes the original transversal. It bounds the final **number of distinct attachments**, allowing unlimited branching at one attachment. If initially there were \(\Omega(h)\) disjoint paths from different A sites in \(H_0\) to different far attachments in \(C_0\), the same size lower bound (1) follows without assuming many final attachments. Indeed continue each of these paths to its own far site through its private group. They can be taken disjoint by using just the portions in \(C_0\) first, since a simple path between two core sites never enters a hanging component. Only \(o(h)\) of the paths can be lost to the extra cuts and to the terminals missing from the last majority. Each surviving path must pass a different final attachment, by disjointness. Thus the earlier restriction on the lengths of such a linkage is removed.

[Finite tests](shared_far_reanchor_check.py) and [receipt](shared_far_reanchor_check.txt) check the movement of sites, persistence of contacts and distinction of final joints in successively smaller graphs.
