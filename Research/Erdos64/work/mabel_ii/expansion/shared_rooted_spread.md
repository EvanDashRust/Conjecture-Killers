# A large spread at every designated root under denial of proper intervals

2 January 2027 UTC. An individual ratio at some pair, as in [the mixed block test](leviathan_mixed_block.md), need not locate a pair incident to a prescribed site. For the **absolute spread** one can force a large payment at every site. The proof selects a deepest vertex at a price threshold in the block tree of the graph with just one designated site restored. No bound on the longest path of an arbitrary nonbridge block in terms of its circumference is assumed.

## 1. Statement

Use a connected ordinary open set U with all its indicated incidences to a label set M of at least two actual vertices. Every label is used. Retain just edges with an end in U. Require simplicity, dyadic exclusion and strict comparison order below N including all labels. Let z count sites of U below degree three in this graph. For different labels x,y use \(d_{xy},p_{xy}\) for the minimum and maximum lengths of proper simple paths with nonempty open part in U. Let \(E^\circ_{xy}\) be the greatest \(u-2l\) on a full integer interval \([l,u]\) of these prices. Put \(D=\min d_{xy}\).

Use [the free-label interval estimate](label_signed.md#1-statement) with distance coefficient \(c_f>0\), [the prescribed-cut estimate](radial_cut_power.md#1-result) and [the connected estimate (2)](label_detour.md#1-statement-and-price-input) with coefficient \(0<\gamma\le1\). For any fixed \(s>0\) and \(0<\lambda<\min(c_f,\gamma)/10\), suppose along a sequence that
\[
                   D\to\infty,\quad z=o(D),\quad |M|\le D^s,
                   \qquad \max E^\circ_{xy}<\lambda D .
\]
Then
\[
          \boxed{\ \min_{v\in M}\ \max_{x\in M-\{v\}}
                              (p_{vx}-d_{vx})/D\longrightarrow\infty .\ } \tag{1}
\]
In particular for **each** prescribed v there is a true pair paying the large spread, although its minimum could also be much larger than D. The conclusion is uniform in v. For bounded \(|M|\) we give the individual ratio version at the prescribed v in §4.

Suppose (1) fails with one root v selected in each example and
\[
                             p_{vx}-d_{vx}\le K D               \tag{2}
\]
for every other contact x, at some fixed \(K\ge1\). Call these other contacts targets. Fix \(H>100(K+1)/\gamma\).

## 2. A first crossing from the leaves

Take the incidence tree of \(G=U\cup\{v\}\) **with target labels absent**, with a node for every vertex, a node for every block including a bridge, and edges for membership. Root it at v. At a vertex node w let \(G_w\) consist of w and all its descendant vertices with every G edge between them. Use also all target incidences from \(G_w\), and let \(b_w\) be the maximum price from w to any such target with no other target visited, or zero if none is present.

For each target x reached from w, the spread from w to x in this test is at most KD. Indeed fix a simple v-to-w prefix through the preceding blocks, trivial at v. It meets \(G_w\) only at w. Any of the prices to x extends with this prefix to a true proper v,x passage. At a nonroot w the only possible new loss of an ordinary star in the test is w itself.

We have \(b_v>2HD\) eventually. Otherwise every proper price between targets costs at most \(2b_v\), since reaching such a path through U from v up to first hit and taking the two continuations gives two proper prices. Thus all proper maxima are at most \(4HD\). The free-label estimate at tolerance \(c_f/(16H)\) contradicts the denied intervals.

Choose a deepest vertex node w with \(b_w\ge HD\). If \(b_w\le2HD\), we have \(w\ne v\).

* At two or more targets of \(G_w\), keep w as an **ordinary** site with \(G_w\). Every proper target pair here has minimum at least D since v is absent. Its maximum is at most \(2b_w\), by reaching the path from w to first hit and going both ways, including a trivial approach at w. The free-label estimate, now with at most \(z+1\) low sites, again gives a contradiction. Its chosen pair is an actual proper pair in the original U.
* At just one target x the distance from w is at least \((H-K)D\) by (2) and the fixed extension. Use the ordinary connected estimate at w,x with tolerance \(\gamma/8\), maximum at most \(2HD\), and at most \(z+2\) low sites. The resulting interval has excess at least \(\gamma(H-K)D-\gamma HD/4-o(D)>KD\), greater than the entire allowed spread from w to x. This too is impossible.

Thus \(b_w>2HD\).

## 3. A large jump occurs in a single block

Follow a maximizing passage from w through its initial child block B until last reaching B, say at u. Since only one ordinary attachment leads from any component off B back to B, the initial portion is a path wholly in B. The tail belongs to the descendant test at u and costs below HD by the choice of w. In particular \(u\ne w\) and the initial portion costs above HD. Every w,u path in B can use that fixed tail, so (2) forces
\[
                     d_B(w,u)>(H-K)D .
\]
Thus B is a nonbridge block, and its circumference c satisfies \(c\ge2(H-K)D\) since w and u lie on a common cycle.

For every \(t\in B-\{w\}\) with at least one target in the test at t, exactly the same fixed-tail argument gives \(p_B(w,t)-d_B(w,t)\le KD\) at the through maximum in B. A longest cycle of B and disjoint approaches from w,t to it, stopping at first hits, show \(p_B(w,t)\ge c/2\) by using its longer arc. The two approaches exist by vertex Menger in B, with trivial approaches at hits. Also \(d_B(w,t)\le c/2\) by a common cycle. Consequently
\[
                 c/2-KD\le d_B(w,t)\le p_B(w,t)\le c/2+KD
\]
at **every** such exit site t. We used no bound on the *number* of these sites.

Take as open graph all the \(G_t\) for \(t\in B-\{w\}\), with all ordinary edges on their union and the original incidences to w and to actual targets. This open graph is connected since \(B-w\) is connected. Every ordinary star is present, and hence there are at most z open lows. Its two label classes are the singleton w and all the targets present, with edges between labels excluded. Every transverse passage runs first inside B from w to some t as above, then through its descendant test to one target. Its length lies in
\[
                    [c/2-KD,\ c/2+KD+HD]\ \subseteq\ [c/3,2c].
\]
Apply the prescribed-cut estimate with \(\alpha=1/(2+2s)\) and tolerance \(\gamma/48\). There are at most \(D^s+1\) actual labels and the charge \(C(1+z+(D^s+1)^\alpha)=o(D)\). The supplied proper interval from w to one target has excess at least
\[
                        \gamma c/3-\gamma c/24-o(D)>KD .
\]
This again exceeds the spread allowed by (2), completing the proof. In particular the final cut need not keep the actual root v as an interior vertex or label. The fixed prefix always gives the required comparison in the original test.

## 4. A ratio conclusion for boundedly many labels

Under the same assumptions with bounded \(|M|\), in fact
\[
                    \min_{v\in M}\max_{x\ne v}p_{vx}/d_{vx}
                                             \longrightarrow\infty .       \tag{3}
\]
Otherwise suppose all individual ratios at one v are bounded by a fixed R. Put \(L=\max_{x\ne v}d_{vx}\), so \(L\ge D\). After a subsequence with the targets indexed consistently, group them as far when \(d_{vx}/L\) has positive limit and near when the limit is zero. The far set is nonempty. There is a fixed \(\delta>0\) with all far distances at least \(\delta L\). If there are no near targets, apply the prescribed-cut estimate to v and the others. The crossing minimum is at least \(\delta L\) and the maximum at most \(RL\). At tolerance \(\gamma\delta/(8R)\) its chosen interval has excess at least \(\gamma d_{vx}/2>\lambda D\) for large D.

Otherwise \(D=o(L)\). In U with v and the near targets restored form the [return core](return_volume.md#2-the-entrance-set-and-its-return-core) of those named vertices. Every ordinary site in it can be reached from v at cost \(o(L)\) through U. Indeed the proper pieces via v have length \(o(L)\) by the assumed ratios. A piece between two near targets can be reached through U to its first hit from v, and each continuation gives a proper v-to-near price \(o(L)\). A resulting approach can be taken inside the core because a component off it uses a single joint. There is no far-target incidence to an ordinary core site at large order.

Take any component off this core with a far incidence. Its sole joint w is ordinary because U is connected and has ordinary core sites. It sees no near target or v. Every proper passage from w through that component to a far x costs at least \(\delta L-o(L)\) and at most \(RL\), by extension along a fixed ordinary approach from v. All its open stars with these contacts are retained. Use the prescribed-cut estimate again on w against its far targets with the same tolerance. The interval has excess at least \(\gamma\delta L/2\) at large order. Adding the fixed approach back to v loses only \(o(L)\) in the excess and gives true proper paths of excess greater than \(\lambda D\), a contradiction.

For a growing target list (3) may be used under the additional condition of a fixed positive lower bound on all normalized distances at the selected root, or a fixed-scale gap with a near part \(o(L)\). The general spread conclusion (1) needs neither condition. The argument is a statement about prices at the chosen incident pair. Different roots need not have jointly compatible traversals.

[Controls](shared_rooted_spread_check.py) and [receipt](shared_rooted_spread_check.txt) test the actual subtree extrema, the two projected prices, the final block and the ratio separation.
