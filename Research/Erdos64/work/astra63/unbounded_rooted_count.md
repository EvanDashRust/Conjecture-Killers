# A rooted count independent of the edge prices

**Theorem.** Let J be a finite simple 3-connected graph on at least four vertices with a specified edge st. Assign *arbitrary strictly positive real weights* to the edges of \(G=J-st\). Write k for the number of distinct weights of simple s,t paths. Every simple s,t path has at most
\[
                               O(k^{37})
\]
vertices. In particular every cycle of J has \(O(k^{37})\) vertices, by attaching the two terminals to a cycle avoiding st in G and using the arc with more vertices. Here G is 2-connected since one vertex deletion in J leaves a 2-connected graph and deleting the additional edge preserves connectivity. The theorem bounds the **number of edges traversed**, not their sum. Even the path under inspection need not maximize weight. For prices with bounded ratio there is a better exponent in [the bounded-price proof](rooted_weighted_count.md).

## Intervals and sectors

Fix the path P. Use its weight coordinates from s, strictly increasing by positivity. Write S for its weight minus the weights of all simple s,t paths, so \(|S|=k\), with zero and possibly negative elements. A bridge is a chord of P in G or an off-P component with all its edges to P. Its feet are its sites on P. An ear has distinct feet and runs in this bridge internally off P. Between any two feet of a bridge there is an ear. Every nonchord bridge has at least three feet by 3-connectivity (P has at least three sites). With feet \(a<b\) and price p the saving \(\delta_{ab}=b-a-p\) belongs to S. The notation refers to a specific chosen ear.

For ears of different bridges at \(a<c<b<d\) on pairs \(a,b\) and \(c,d\),
\[
      \delta_{ab}+\delta_{cd}-2(b-c)\in S,\qquad
      b-c\in R=(S+S-S)/2.                                      \tag{1}
\]
Indeed take the first ear, run backwards from b to c on P, then take the second ear. Everything is simple by distinct endpoints in the strict order and disjoint interiors. Write \(r=|R|\le k^3\).

Each bridge has \(f=O(k^3)\) feet. To see this choose a tree with one edge at each foot, making the feet leaves, and consider its path between the first and last feet l,u. Each intermediate foot x has a projection at tree distance \(p_x\) from l on that path, with pendant distance \(e_x>0\). Color x by its two tree savings to l and u. There are at most \(k^2\) colors. Within a color the two identities
\[
     x-l-(p_x+e_x)=\delta_{lx},\qquad
     u-x-(p(l,u)-p_x+e_x)=\delta_{xu}
\]
give a common e and \(p_x-x\) constant. Taking consecutive disjoint pairs in this color gives disjoint tree paths. The projections occur strictly in order, their pendant paths are disjoint, and the P intervals are disjoint. Each replacement gains \(2e>0\). Thus fewer than k such pairs are possible. Chords trivially obey the bound.

Stab the following closed intervals by a set of \(O(kf)\) sites of P.

1. The span of any ear with nonzero saving.
2. The entire span \([a,d]\) in (1) when both individual savings vanish.

In a disjoint collection choose greedily a subcollection with all bridges different, using at most two per interval. Each bridge is involved in at most f disjoint intervals since each uses one of its feet. Thus a fraction at least \(1/(2f)\) survives. Every selected operation has nonzero change, and at least half have the same sign. Performing these one at a time gives distinct prices since the operations are independent on closed disjoint intervals. Thus the original collection has size \(O(kf)\). Greedy interval stabbing proves the claim.

Make each stab a singleton sector and each remaining nonempty open run a sector. There are \(h=O(k^4)\) sectors. Every ear with both ends in one sector is neutral, meaning it has zero saving. Three feet of one bridge cannot lie in one sector since their tripod has strictly positive arm at the middle foot, whereas neutrality would give additivity. The within-sector ear intervals do not strictly interleave by the second stabbing rule and the three-foot observation.

## One fixed foot

For **any** q on P there are at most \(H=O(k^7)\) distinct sites x sharing a bridge with q. Treat \(x<q\), then reflect. We may suppose \(q\ne s\).

If \(q\ne t\), take the rightmost \(a<q\) having an ear to some \(b>q\). Such a bypass exists by connectivity of \(G-q\), taking consecutive P hits. Fix one such ear. For \(x<a\) discard its bridge, costing at most f sites. Choose one x,q ear at each remaining x, and thin to one per bridge, losing at most a factor f. Fix the earliest such x, called l. For each other retained x go on P to l, use its ear to q and the other ear back to x, follow P to a and use the bypass to b, then finish on P. This is simple. Its saving is
\[
                \delta_{lq}+\delta_{xq}+\delta_{ab}-2(q-x).
\]
So there are at most \(k^2+1\) retained sites. If \(q=t\), simply use \(a=s\) and skip this part.

Let p be the immediate predecessor of q. For every \(a<v<p\) some ear has feet \(u<v<w<q\). Indeed deleting v and q cannot isolate the open interval \((v,q)\) from the prefix before v in J. No P-edge crosses out after the deletion, and the edge st has no endpoint in that open interval. Some bridge must connect it to the outside. No foot there can reach beyond q by choice of a (or \(q=t\)).

Cover all these v by **open** ear intervals with right end less than q. Repeatedly take one ending as late as possible over the first still uncovered site, until finished. Consecutive choices strictly interleave. The later one covers the preceding right end, and its left end cannot precede the site designated at the preceding step by maximality. They belong to different bridges, since otherwise an ear joining the first left end to the second right end was available. Thus the closed span of each consecutive pair contains a stab. Any one stab occurs in only a bounded number of those spans, since the left endpoint of the interval two steps later is at least the old right endpoint. Consequently there are \(O(h)\) intervals. In one such open interval \((u,w)\) there are at most \(f+r\) sites x sharing a bridge with q. Exclude the feet of its witnessing bridge and use (1) at \(u<x<w<q\), which gives \(w-x\in R\). Counting a,p separately proves the asserted bound.

## Local bypasses

Call a position visible if it lies strictly inside no ear interval confined to its own sector. For a site x in X let \(a(x)\) be the last visible site at or before x in X. It exists. If \(a(x)<x\), there is a maximal local ear from \(a(x)\) to the next visible site covering x strictly. This follows from noninterleaving and maximality by inclusion. For a site y in Y write \(b(y)\) for the symmetric next visible site at or after y.

For ordered sectors X before Y, consider sites x of X having an ear to Y. At most \(r+1\) such sites can have the same \(a(x)\). Indeed with a nontrivial local bypass to d, each strictly covered x satisfies \(d-x\in R\) by (1). The bridge to Y and the local bypass bridge must differ since otherwise there are three feet in X. For the same reason at most \(r+1\) Y sites reaching X have the same \(b(y)\).

## A nested list in two sectors

For every bridge meeting exactly X and Y take its **outermost pair** of feet, the earliest x in X and latest y in Y. Consider a list with
\[
                  x_1<\dots<x_l<y_l<\dots<y_1,
\]
one such pair per bridge. Thin the list greedily so all \(a_i=a(x_i)\) are distinct and all \(b_i=b(y_i)\) are distinct, losing at most a factor \(2(r+1)\). Reindex the thinned list. The closed ranges \([a_i,x_i]\) are disjoint and increasing, the ranges \([y_i,b_i]\) disjoint and decreasing. In fact each is inside the half-open cell starting at its own visible site in the indicated direction.

At each interior index i delete \(a_i,b_i\) from J. Some bridge F has a foot v strictly inside \((a_i,b_i)\) and a foot u strictly outside the closed interval. Indeed \(x_{i+1}\) lies inside and \(x_1\) outside, no remaining P-edge connects the two sides, and neither endpoint of st is inside. F is different from the chosen bridge at i by outermost choice and because the latter meets no third sector. Suppose \(u<a_i\); the other case follows by reflection, keeping the same list order from outside in. Fix an F ear from u to v.

* **v lies in X.** Then u is strictly before X by visibility of \(a_i\). We have \(u<x_1<v<y_1\), and F differs from the first chosen bridge since the latter has no foot before X. Thus \(v-x_1\in R\), leaving at most r possibilities for v. If \(v\le x_i\), its range \([a_i,x_i]\) identifies i. If \(v>x_i\), then \(v-x_i\in R\) by (1) with the i-th bridge. This costs at most \(r(r+1)\) indices.
* **v lies after X but before \(y_i\).** Then \(v-x_i\in R\) by (1). At a fixed value of this difference take the first such i. For every later j with the same difference we have \(u_i<x_j<v_i<v_j<y_j\), using that \(v_i\) is after X. The bridge \(F_i\) differs from the j-th bridge by its foot before \(x_j\). So \(v_i-x_j\in R\), bounding this group by \(r+1\).
* **\(y_i\le v<b_i\).** Both \(y_i,v\) are strictly inside the same neutral local bypass \([c,b_i]\) in Y. Use P to u, the F ear to v, P backwards to \(y_i\), the i-th ear backwards to \(x_i\), P forwards to c, the local bypass to \(b_i\), and P onwards. The backwards P section may be trivial. The local bypass cannot be from either other bridge because of three feet in Y. All P sections are disjoint except for permitted joins. The saving is
\[
                       \delta_{uv}+\delta_{x_i y_i}-2(v-x_i).
\]
Thus \(v-x_i\in R\), and these differences strictly decrease over this case since the ranges \([y_i,b_i]\) decrease. This costs at most r indices.

The thinned list therefore has \(O(r^2)\) entries, including the two extremes. Before thinning there were \(O(r^3)\).

## All positions

Take a maximal matching of the outermost pairs for X,Y. The occurrences chosen for these disjoint pairs use different bridges. In order of increasing x, a subsequence with y increasing has length at most \(r+1\) by (1) against its first pair. A decreasing subsequence has length \(O(r^3)\) as just proved. Hence the matching has \(O(r^4)\) pairs by the elementary increasing/decreasing subsequence lemma. Every other bridge meeting just these sectors has a foot among the matched endpoints, so **all** their feet number \(O((H+1)r^4)\) by the fixed-foot bound.

For bridges meeting at least three sectors use [the three-sector reversal](rooted_weighted_count.md#three-or-more-sectors), needing no sign condition on the savings. For clarity, fix three sectors and one of the three whose feet are counted. Keep one bridge per distinct such foot and then one record per bridge, losing at most two. For the first sector fix the earliest foot and its ear to the middle sector. Ear endpoints from later first feet to the last sector interleave it, so (1) bounds those later feet by r. Reflect for the last sector. For the middle sector fix the latest middle foot with its ear from the first sector, and use ears from the earlier middle feet to the last sector in (1). This gives \(O(h^3(r+1))\) feet in total.

Expose all intersector feet, the stabs and s,t. Their number is
\[
                 O(h^2(H+1)r^4+h^3(r+1)+2)=O(k^{27}).
\]
Every remaining site meets a chord in its own sector by minimum degree, as nonchord bridges need at least three feet. No chord can have both ends in one unexposed run. Otherwise take an innermost such chord. Some P site lies strictly between its ends by simplicity. A required chord there would either strictly interleave it or give a smaller one.

A chord between unexposed sites in different runs of the same sector therefore strictly encloses an exposed intersector foot x (a stab or s,t cannot be strictly inside). Fix once and for all an intersector ear there. If it goes to the right, (1) places the right end d of any such enclosing chord among the at most r choices with \(d-x\in R\). If it goes to the left it restricts the left end instead. Each resulting site has at most H chord neighbors. Chords directly incident to exposed sites also cost only H per such site. Thus counting all the required endpoints gives \(O(k^{27}(1+rH))=O(k^{37})\), as claimed.

## Scope

On a simple 3-connected skeleton, choose one positive physical price per private two-root link. If expanding the skeleton routes gives simple paths with their exact sums, the count uses only this single choice, even if different links have arbitrarily different prices. It bounds logical sites per simple route, not the number of vertices in one expanded link. A proper rigid skeleton does not itself account for the mass of the other decomposition nodes. No Lean replay is asserted.
