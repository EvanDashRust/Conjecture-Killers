# Counting the triples that a forest cover must hit

**27 December 2026. Written proof with a small finite check.** At a hypothetical unrestricted minimum of order \(n\), with edge count \(e\) minimized at that order,
\[
 4n\le31q,\qquad e\le\frac{58}{31}n,\qquad q=2n-e.
\]
This argument refines the [whole-component assignment](../WholeComponents.md) and [second count](../StrictGap.md). The one-free-terminal binary comparison is used only at the projection orders allowed in that proof. All other structural comparisons are at the unrestricted minimum.

## 1. Interface

Assume \(h>0\), as the claim follows immediately in the cubic case. We give the equations needed from the whole-component count and specify the choices that matter here. All of its graph conventions are retained.

* The \(h\) high vertices are independent. The remaining cubic sites have zero, one or two high neighbors, with layers \(L_0,L_1,L_2\). Set \(a=|L_0|,\ b=|L_2|,\ x=2h-b,\ S=|L_1|+|L_2|\), so \(q=h+(a+x)/2\). Every component after deleting the high vertices is assigned to a high witness that has at most two contacts outside that component. The assigned components of the same owner form one group. The \(m\) owners include \(w\) double owners. Each double has exactly two contacts in each of its two components. There are \(t=h-m\) free high vertices. With \(\rho\) the cycle rank after deleting the high vertices, and \(\epsilon=\mathbf1_{t>0}\), we have
  \[
  a+x+2w=2t+2\rho.
  \]
* In group \(i\) write \(a_i,b_i,c_i,\rho_i\) for the numbers of \(L_0,L_2\) sites, components and cycle rank. In particular \(c_i\in\{1,2\}\), and \(b_i=a_i+2c_i-2\rho_i\). The path and cycle components after removing \(L_0\) inside this group have total order \(3K_i+r_i+R_i\), where \(K_i\) counts the base triples, \(r_i\) sums the clean remainders and \(R_i\) the remainders touching \(L_0\). Every positive remainder touching \(L_0\) reserves an end adjacent to some \(z\in L_0\). A group of \(j\) such ends at \(z\) supplies a flexible label of weight \((j-1)_+\). Write \(k'_i\) for the total of those weights. Then
  \[
  L_i^{\rm slack}=2a_i+2k'_i-R_i\ge0
  \]
  since the number of assigned ends is at most \(a_i+k'_i\). Use \(K,k',L\) for the sums of \(K_i,k'_i,L_i^{\rm slack}\).
* Write \(\delta_i\) for the repeated-owner charge in [WholeComponents, Section 3](../WholeComponents.md#what-double-owners-cost), zero for single owners. We use \(r_i\le1+2\delta_i\) on doubles and \(0\le\delta_i\le2\). For the upper bound, if the number of owner contacts in \(L_2\) is \(j=0,1,2,3,4\) then the number of positive clean assignments with an \(L_1\) owner contact is at most \(2,2,2,1,0\), respectively. When \(j=2\) and the spoke bonus is one this number is at most one. Let
  \[
    y=2h-K-k',\qquad \delta=\sum_i\delta_i,\qquad
    E=x+y-\delta\ge4\epsilon,\qquad \omega=2w-\delta\ge0 .
  \]
* On group \(i\), \(A,V\) mark sites in \(L_1\cup L_2\) with a free neighbor or the owner as a neighbor, respectively. Write \(X_i\) for the number in neither set and \(d_i^*=\min(2,|A\cap V|)\). The two-edge projection gives
  \[
    \sum_i(X_i-d_i^*)\le x-2w-2\epsilon .
  \]

## 2. Projection choices

Use the four- and eight-edge weights \(f_i,g_i\) from [StrictGap, Section 2](../StrictGap.md#2-include-the-centers-in-the-marked-packing), including the following choices. Each weight can be maximized separately. Each use of a flexible two- or three-terminal label is at one common length within that projection. Its weight is the number of terminals minus one. Route interiors for different labels must be disjoint. Equal free ends of a proposed four- or eight-edge route are impossible since its interior is simple. Write \(F=\sum f_i,\ G_8=\sum g_i\). We retain
\[
 F\le2t-2\epsilon,\qquad G_8\le2t-2\epsilon .
\]

1. A **marked triple** is any three-site path within the group with endpoints in \(A\cup V\). Its middle may be in \(L_0\). For any disjoint collection of these paths one can use the owner as an additional branch terminal in the four-edge projection. Thus \(f_i\) is at least the size of the collection minus two. For any collection with both endpoints in \(A\), it is at least its size. These two options include arbitrary triples through a site of \(L_0\), irrespective of the reserved assignments.
2. In the marked packing supplying \(K_i+k'_i-X_i\), include the flexible labels at \(L_0\). Restrict each such label to marked assigned ends, dropping at most one weight unit per unmarked site. Ordinary triples losing a marked endpoint are discarded. At most one assigned site in any such label can be adjacent to the owner, by square avoidance. A **leg** joins the owner to a free terminal by a marked triple. A label with an owner contact can supply a leg, and dropping that site's incidence loses at most one unit of weight. These facts give the same marked packing inequalities as for ordinary triples. In particular if \(p_i\) is the maximum number of disjoint possible legs, \(g_i\ge\min(2,(p_i-1)_+)\) by concatenating through the owner. A dual site is a member of \(A\cap V\). When two are available, one can take their four-edge route via the owner together with all surviving free labels avoiding them. The interior of a retained label through \(L_0\) need not contain the dropped site. Dual sites cannot be middle sites.
3. Allow in \(g_i\) any direct free-to-free eight-edge route on seven consecutive sites. Also allow any three-terminal label of weight two using eight-edge routes on the group's sites and possibly the owner. Such a route via the owner uses two disjoint rail intervals whose lengths sum to four. A direct label and another label, through the owner if needed, can both be counted if their interiors are disjoint. In particular one direct label together with a disjoint three-terminal label gives weight three. Distinct groups have disjoint sites and distinct owners, so these choices respect the projection budgets.

Define
\[
 H_i=K_i+k'_i-X_i-f_i-g_i+d_i^*,\qquad
 D_i=3+2\delta_i-H_i-r_i,\qquad D=\sum_iD_i.
\]
Then \(H_i\le2\) universally, \(H_i\le1\) on a single clean component of remainder two, and \(D_i\ge0\). We give details to fix the conventions. A marked packing of weight \(M\) as in option 2 always gives \(M\le f_i+2\). If \(g_i\le1\), at most \(1+g_i\) labels can supply a leg, so dropping the owner sites gives \(M\le f_i+g_i+1\). With \(d_i^*=2\), use the additional route between dual sites to obtain \(M\le f_i+g_i\). This also holds whenever \(g_i\ge2\). Taking \(M\ge K_i+k'_i-X_i\) gives \(H_i\le2\), and \(H_i\le1\) for \(d_i^*=0\).

On any positive clean component a specified site can avoid being an endpoint of the base triples. If any such site is unmarked this improves the bound on \(M\) by one, giving \(H_i\le1\) for the whole group. For a single clean component of positive remainder with \(d_i^*=1,\ X_i=0\), start a full packing at the dual end if \(K_i>0\). That first triple is a possible leg and also free-to-free. If \(g_i\le1\) at most \(g_i\) other triples can be legs, giving \(K_i\le f_i+g_i\). The same inequality holds when \(g_i\ge2\) or \(K_i=0\), so again \(H_i\le1\). On a single clean all-marked path of order \(3k+2\) with two dual ends, \(f_i+g_i\ge k+1\) by the [seven-site interval argument](FifteenEighths.md#both-ends-dual-every-site-marked), which uses exactly the weight-three option above. These observations give \(D_i\ge0\) on singles, and for doubles use \(r_i\le1+2\delta_i\).

Write \(P_i=1\) on single clean paths of remainder one with both ends dual, and zero otherwise. Let \(P=\sum_i P_i\). With \(\Delta=8q-n\), summing the counts just listed gives
\[
 \begin{aligned}
 \Delta&\ge t+2\rho+2E+6\epsilon+D+L+k',\\
 q+\Delta&\le 5t+3\rho+3E+2D+L+k'+P-\omega.\tag{1}
 \end{aligned}
\]
Indeed
\[
 S=2(K+k')+2a-k'-L+\sum_i(K_i+k'_i+r_i).
\]
Substitute the definition of \(D_i\), then the three projection bounds to obtain the first estimate. For the second observe
\[
 \sum_i r_i\ge2m-w+2\delta-2D-P.
\]
On a single, \(r_i\ge2-2D_i-P_i\) by the positive-remainder bounds just proved. On a double, \(r_i\ge1+2\delta_i-D_i\) by \(H_i\le2\). Substitute in \(n=7h+3a-3y-k'-L+\sum_i r_i\) and use \(a+x+2w=2t+2\rho\).

## 3. Hitting all marked triples

In each group the following inequality holds:
\[
 3K_i+r_i+R_i-2X_i
 \le 2a_i+2c_i+\rho_i+3(f_i+2).\tag{2}
\]
First delete at most \(\rho_i\) sites to leave a forest. For example, take one endpoint of each edge outside a spanning forest. In the remaining forest all marked triples can be hit by at most \(f_i+2\) sites. To see this, root each tree and choose a triple whose closest vertex to the root is as deep as possible. Every remaining triple intersecting it contains that closest vertex, by connectedness in the tree and maximality of the depth. Record the vertex and remove all triples containing it. Continue until none remain. The chosen triples are disjoint and each contributes one recorded vertex. Apply option 1 of Section 2.

Let \(Y\) consist of these recorded vertices and the earlier deletions. Off \(Y\) each vertex has at most one marked neighbor off \(Y\). In the whole group the sum of the degrees of marked vertices, measured within the cubic subgraph, is therefore at most
\[
 |\text{group}|-|Y|+
 \sum_{v\in Y}|N(v)\cap((A\cup V)\setminus Y)|
 +\sum_{v\in Y\cap(A\cup V)}\deg(v)
 \ \le\ |\text{group}|+3|Y|.
\]
Each marked deleted vertex has degree at most two here; an unmarked one has degree at most three. On the other hand the degree sum is at least \(2(3K_i+r_i+R_i-X_i)-b_i\). Use \(b_i=a_i+2c_i-2\rho_i\) to prove (2).

## 4. The extra count

For each group we claim
\[
 K_i-1-f_i+P_i-g_i+\delta_i-\mathbf1_{c_i=2}
 \le 7D_i+(2\mathbf1_{c_i=2}-\delta_i)+L_i^{\rm slack}+\rho_i.\tag{3}
\]
We first verify all groups except single clean components. They have \(P_i=0\). For readability suppress the subscript \(i\) on local quantities. Substituting \(X=K+k'-f-g+d^*-3-2\delta+r+D\) into (2) gives
\[
 K-1-f-g\le
 2D+L^{\rm slack}+\rho+2c-1+2d^*+r-4\delta-g.\tag{4}
\]
An unclean single has \(r=0,\ D\ge1\); the last five terms total at most five. On a double with \(D\ge1\), use \(r\le1+2\delta,\ d^*\le2\). Its right side is at most \(2D+L^{\rm slack}+\rho+8-2\delta\), which gives (3).

Consider a double with \(D=0\). Then \(r\ge1+2\delta\) and equality holds. Since \(r\le4\) we have \(\delta=0,1\) and \(H=2\). There are no unmarked sites on any positive clean assignment by Section 2. If \(\delta=1\), both components are clean of positive remainder and \(X=0\). Since \(d^*\ge1\), \(H=2\) gives \(K-1-f-g=1-d^*\le0\), sufficient for (3).

If \(\delta=0\), the definition of the witness charge forces a clean path of remainder one with both \(L_2\) ends contacting the owner, and the other assignment has two \(L_1\) contacts. The path has order at least four. Only the path ends can be dual. In fact they are both dual. With just one dual, start a full packing on the path at that end. The first triple is a leg and also free-to-free, with a free contact at its third site by square avoidance and the absence of unmarked sites. As in Section 2, if \(g\le1\) all other labels in the group's marked packing require at most \(g\) lost weight units to be made free-only. If \(g\ge2\), the same bound follows by using the owner as an extra terminal. This would give \(H\le1\), impossible.

Write \(k_0\) for the base count on this path. Every path site belongs to \(A\), since the owner has just its two path contacts. On the other component, every disjoint collection of marked triples has size at most \(f-k_0+g\). Indeed, its free-to-free triples together with the \(k_0\) path triples are counted by \(f\). Any remaining triples each give a leg, with at most two such triples since the owner has just two contacts there. Together with the leg at the dual end of the path these give at least as many weight units in \(g\) as the number of remaining triples. Apply the forest proof of (2) to the other component with this sharper packing bound. The path contributes neither unmarked sites nor cycle rank. Thus
\[
 3(K-k_0)+R-2X\le2a+2+\rho+3(f-k_0+g).
\]
Here \(K+k'=X+f+g\) by \(H=d^*=2\), so \(K\le2+L^{\rm slack}+\rho+f+g\), sufficient for (3).

## 5. Single clean components

Now \(K=k,\ k'=0,\ c=1,\ \delta=0,\ L^{\rm slack}=0\). Let \(M\) be the maximum number of disjoint marked triples. We have \(M\le f+g+\mathbf1_{d^*\le1}\) by Section 2. The path bound
\[
 3k+r-2X\le3M+2
\]
also holds for cycles. For a path, hit all marked triples by \(M\) sites as in Section 3. Each remaining subpath without marked triples has at most two marked sites per four consecutive sites and at most two more in a remainder of at most three. Hence twice its marked count minus its order is at most two. The \(M\) deleted sites each contribute at most one, giving the stated inequality. On a cycle with \(M=0\), the marked set and its translate by two are disjoint. Otherwise remove one whole marked triple and apply the path bound with packing size at most \(M-1\).

Thus
\[
 k-1-f-g+P_i\le2D-5+r+2d^*+3\mathbf1_{d^*\le1}+P_i\le2D+2.
\]
This proves (3) if \(D\ge1\). Suppose \(D=0\). At remainder zero this is impossible. At remainder one it forces \(P_i=1,\ H=2,\ X=0\), so \(k=f+g\) as needed. At remainder two we have \(H=1\), hence
\[
 k=1+f+g+X-d^* .
\]
It suffices to prove \(X\le d^*\). If \(d^*=0\) and \(X>0\), protecting one unmarked site gives \(M\ge k-X+1=f+g+2\), contradicting Section 2. For \(d^*\ge1\) this is a path. Any two nonadjacent sites can simultaneously avoid being endpoints of a full packing on \(3k+2\) sites. Indeed for \(i<j\), split after any \(p\equiv1\bmod3\) in \([i,j)\) and apply the single-site rule on each side. If there is no such \(p\), then \(i\equiv2\bmod3,\ j=i+2\). Pack through \(j-1\), skip \(j\), and pack the suffix. This proves \(M\ge k-X+2\) whenever there are two nonadjacent unmarked sites. It contradicts \(M\le f+g+\mathbf1_{d^*\le1}\).

### The adjacent pair

Only \(d^*=1,\ X=2\) with adjacent unmarked sites remains. Orient the path from its dual end. We have
\[
 k=f+g+2,\qquad M\ge k-1,\qquad g\le1.
\]
The last bound uses \(M\le f+2\). If site 3 were marked, the first triple could both be a leg and join free contacts. Use that triple, and pack the remaining \(3(k-1)+2\) sites avoiding one unmarked endpoint, discarding at most one triple. In a marked packing of size at least \(k-1\) with the first triple, at most \(g\) others can be legs. Thus \(f\ge k-1-g\), impossible. The two holes are therefore \(2,3\) or \(3,4\).

Site 7 is now marked and cannot contact the owner at gap six from site 1. Thus \(1,\ldots,7\) gives a direct length-eight label and \(g=1\). Consequently \(k\ge3\). The order is below 17. Otherwise the nine fully marked sites \(8,\ldots,16\) would give another disjoint label. To see this, index them locally from one to nine. If a pair at gap six has two free contacts, it gives a direct label. Otherwise exactly one of each pair \((i,i+6)\), \(1\le i\le3\), has an owner contact. There must be both an early and a late owner contact, since three consecutive owner sites are impossible. Choose an early owner site \(i\) and a late one \(j+6\) with \(i\le j+1\); only \(i=3,j=1\) could fail, and then the pair indexed by 2 supplies a replacement. The intervals \(i,\ldots,i+2\) and \(j+4,\ldots,j+6\) give disjoint legs. This proves the order assertion.

For the two remaining orders 11 and 14 the [integer verifier](check_tree_cover.py) lists the possible words with no owner contacts at gaps 2 or 6, at most two disjoint legs, and at most \(k-3\) disjoint triples with both endpoints in \(A\). These are necessary conditions, since \(g=1,\ f=k-3\). There are five words of order eleven and nine of order fourteen. In each there are three sites of \(A\) joined pairwise at length eight by the direct interval or the two disjoint intervals via the owner. In particular they supply a flexible label of weight two, contradicting \(g=1\). The computation gives the actual three sites and the owner-contact pairs in the [receipt](check_tree_cover.log). It uses no assumption that the three chosen routes have disjoint interiors within the label. This completes (3).

## 6. Combining the counts

Sum (3) and use \(F+G_8\le4t-4\epsilon\):
\[
 K\le m+4t-4\epsilon-P+7D+\omega+L+\rho-\delta+w.
\]
Since \(K=2h+x-\delta-E-k'\) and \(q=h+t+\rho-w\), this becomes
\[
 q\le4t+2\rho-x-P+7D+\omega+L+E+k'-4\epsilon.
\]
Adding the second estimate of (1) cancels both \(P\) and \(\omega\):
\[
 2q+\Delta\le9t+5\rho+4E+9D+2L+2k'-4\epsilon-x.
\]
Subtract from nine times the first estimate of (1) to obtain
\[
 8\Delta-2q\ge13\rho+14E+7L+7k'+58\epsilon+x.
\]
The left side equals \(62q-8n=116n-62e\), proving the claim. The comparison applies to unrestricted order minima, without any higher tie-break on the number of witnesses or on cycle rank.

## Verification

Run from this directory with Python 3.10 or later and the Lean toolchain named in the sibling Lean project.

~~~sh
python3 -B check_tree_cover.py | diff -u check_tree_cover.log -
(cd ../Lean && lean ../projection/TreeCover.lean) | diff -u TreeCover.log -
~~~

[TreeCover.lean](TreeCover.lean) checks the arithmetic of the forest bound, several local cases and the final estimate, given the graph inequalities in the hypotheses. The complete graph proof is written mathematics. The finite word enumeration uses Python independently of Lean.
