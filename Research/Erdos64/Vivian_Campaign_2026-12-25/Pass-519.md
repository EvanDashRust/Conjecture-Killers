# Pass 519 — Source-local physical mass survives a missing cycle band

30 December 2026 UTC. Written consequence of the local path-price theorem, with independent finite structural controls. Mabel's new [absolute polynomial band](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa7c291525dbcc5d54a258cc55d94ce9dcdc17f6/Research/Erdos64/work/astra63/absolute_polynomial_band.md) removes the maximum-degree term from the scale-jump theorem. For at most two bivalents, a cycle of length at least \(L\) forces one in \([L,CL^a]\), with absolute unevaluated constants. Even with arbitrarily many bivalents a missing band bounds order by \(2^{CL^a}(1+z)\). This is an important written intermediate result, not an absolute circumference bound. Its marked variant pays the neighbors of the marked set as well as the set. The following **source-local** result needs no neighbor charge and can be used even when the band is absent only off the marked set.

## 1. Setting and the two bounds

Use Mabel's [local path cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa7c291525dbcc5d54a258cc55d94ce9dcdc17f6/Research/Erdos64/work/astra63/local_path_cut.md) with positive absolute \(\eta\) and \(B(L)=CL^C\). Let \(G\) be finite, simple, dyadic-free, of order at most the one-defect minimum \(N\). Put every site of degree less than three into a nonempty set \(H\), of order \(h\). Assume the band \([L,K]\), \(K>4L\), is missing in \(X=G-H\), **not necessarily in \(G\)**. The short-class facts in [polynomial band §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa7c291525dbcc5d54a258cc55d94ce9dcdc17f6/Research/Erdos64/work/astra63/polynomial_band.md#1-the-incidence-graph) apply to \(X\): equivalence classes from cycles shorter than \(L\), including bare edges, have circumference below \(L\); different classes share at most one real site. Within any class every simple path has length at most \(P=L^2\).

Let \(I\) be the incidence 2-core (class centers and actual port nodes) of \(X\), \(Y\) the union of the **whole physical classes** whose centers belong to \(I\). Suppress degree-two runs of \(I\), leaving separate all-degree-two cycle components unsuppressed, to obtain \(Q\). Use the same construction as [healthy core](https://github.com/EvanDashRust/Conjecture-Killers/blob/fa7c291525dbcc5d54a258cc55d94ce9dcdc17f6/Research/Erdos64/work/astra63/healthy_core.md). In particular a branch center means a class center of degree at least three in \(I\), NOT a physical high-degree vertex.

Take any vertex-disjoint family of prescribed simple physical cycles of length at least \(L\) and positive-length simple physical paths. Denote the individual lengths by \(m_i\), and the total physical edge mass by \(m\). Let \(k_p\) count just the paths, and suppose the entire terminal menu of path \(i\) has interval excess at most \(e_i\ge0\). Cycles have \(e_i=0\) by dyadic avoidance. It is enough to impose these bounds on the simultaneously usable substitutions below, rather than on all possible routes. Let \(e=\sum_i e_i\). Set \(y_i\) to the number of its actual edges lying in \(Y\), and \(y=\sum_i y_i\).

**Physical retention:**

\[
 \sum_i\big[\eta (m_i-y_i)-y_i-e_i\big]_+
       \le C B(L)(h+k_p). \tag{1}
\]

Consequently
\[
 \eta m \le (1+\eta)y+e+C B(L)(h+k_p). \tag{2}
\]

**Local skeleton retention.** Trace the family's portions inside \(Y\) through their actual class transitions, as in §3 below. Count \(q\) distinct edges of \(Q\) visited by these traces or containing a degree-two class center in which a member uses an actual edge. Count \(c\) distinct separate cycle components so visited. Then

\[
 \eta m \le e+C B_*(L)(h+k_p+q+c),\qquad B_*(L)=CL^{C}. \tag{3}
\]

The constants do not depend on the degree, total host volume, number of unused classes, or the number of neighbors of \(H\). For example if \(e\le\eta m/2\) and \(h+k_p=o(m/B_*(L))\), then the actual prescribed family visits \(\Omega(m/B_*(L))\) distinct skeleton edges or separate cycles. These are not arbitrary edges elsewhere in the host. For cycle banks one can omit both \(k_p\) and \(e\). No raw interval V or W hypothesis is used.

## 2. Price the private tails, not their neighbors

The incidence subtrees omitted by peeling \(I\) meet the core at most once. In physical terms each component of \(X-V(Y)\) has at most one distinct neighbor in \(Y\); all its cycles have length below \(L\). The latter follows since a simple cycle changing class would trace a nonempty closed incidence trail, impossible in the omitted incidence tree. Also every simple path in \(X\) between two distinct \(Y\) sites stays in \(Y\). A departure and reentry from a hanging component would repeat its sole attachment. There is no hidden extra edge between Y sites: an omitted bare class or omitted class center with two core-site incidences would survive.

A prescribed cycle avoiding \(H\) lies wholly in \(Y\) because it has length at least \(L\). Delete \(H\) from the remaining family. There are at most \(h+k_p\) noncyclic surviving path pieces, including singleton pieces; this counts the at most one surviving interval per H site on a cycle and the at most one additional interval per original path. Along each piece, the sites in \(Y\) form a contiguous interval or are absent. Its exterior vertices therefore meet at most two hanging components (one if the entire piece is outside \(Y\)). Pay the sole attachment site of **each touched hanging component**, even if the prescribed piece itself never reached that attachment. This costs at most \(2(h+k_p)\) vertices. Let \(H_1\) be \(H\) with those payments added.

Every touched exterior component off \(H_1\) is isolated from \(Y\) and has circumference below \(L\). We mark just those components of \(G-H_1\). On every family member keep the edges in \(Y\) and the edges meeting \(H_1\) fixed (count an edge only once). The other edges lie in the marked components. Prescribe the disjoint remaining path pieces there and protect their endpoints and singleton pieces. There are \(O(h+k_p)\) such pieces: cutting the disjoint family at \(H_1\) suffices, and none of the long cycles avoiding \(H\) needs an exterior piece. Mabel's local cut gives simultaneous genuine intervals for precisely these pieces.

For each member, let \(f_i\) be its number of fixed edges, \(t_i=m_i-f_i\) its priced length, and \(E_i\ge0\) its total local error allocation, so that the sum of signed local costs \(2l-u\) is at most \(E_i-\eta t_i\). The total \(\sum E_i\le C B(L)(h+k_p)\). All intervals concatenate with the fixed pieces, never touching another member or an unpriced vertex. For cycles, interval signed cost on the whole cycle cannot be negative, since an interval with upper at least twice its lower contains a power of two at least four (every realization is a physical simple cycle). For paths it is at least \(-e_i\). Thus
\[
 \eta(m_i-f_i)-f_i-e_i\le E_i.
\]
Now \(f_i\le y_i+d_i\), where the disjoint family has at most \(2|H_1|\) edges in total incident to \(H_1\), so \(\sum_i d_i\le 2|H_1|\). Taking positive parts and absorbing that additive cost proves (1).

In particular a longest terminal path of length \(p\) in a real ordinary body with true menu excess \(o(p)\) retains a constant fraction of its original physical edges in the core whenever the marked cut plus its two poles has order \(o(p/B(L))\). This does not merely find a large unrelated core.

## 3. Source-local string cut

We now count only the visited strings instead of all the edges of \(Q\).

On each noncyclic portion of the family within \(Y\), partition its edges into maximal consecutive runs in one physical class. The class centers joined by the intervening real transition sites form an incidence walk in \(I\) (start and end at the first and last centers). Use the cyclic version for a cycle avoiding \(H\). Each real transition site is used at most once over the entire prescribed family, and each occurrence uses two distinct incidence edges. This makes the walks trails on incidence edges; a center itself can be visited many times. Inside a degree-two incidence run a walk can neither stop nor reverse except at a true source-piece end. So each fully traversed edge of \(Q\) is used at most once over the family. A trace can have two partial Q edges at its ends; these may be shared by different traces, but there are at most two per noncyclic piece. A source may also use edges in a single degree-two class without using any class transition. Count that string in \(q\) as specified above. Direct branch incidences and zero-price identifications (two centers sharing a single port) count as Q edges when traced even if they contain no physical run of an internal class.

A branch-center visit is preceded by a fully traversed Q edge or by the initial partial string, except for the first center of a noncyclic trace. Thus the total number \(r_b\) of maximal physical edge runs in branch centers is bounded by \(q+3(h+k_p)\). A cyclic trail cannot be contained in a branch center alone: that would be a short-class cycle of length below \(L\). The cyclic count charges at most one branch-center arrival per full Q edge. A long cycle avoiding \(H\) either traverses a full Q edge (unique to that cycle), or uses a separate incidence cycle component (unique to that cycle, since all its core ports are then used). Therefore the number of prescribed cycles is at most \(h+q+c\).

Enlarge \(H_1\) to \(H_2\) by paying both actual endpoint ports of every visited Q edge with an interior class, and one actual port on every visited separate incidence cycle component. One may also pay the real endpoint port of a direct incidence or a zero-price Q edge; this causes no problem and still costs at most two per Q edge. Ends of a loop are interpreted as their real ports, possibly identical. We have
\[
 |H_2|\le 3h+2k_p+2q+c.
\]
The union of the internal classes of a Q edge can meet other core classes only at its two end ports. The hanging decorations off those internal sites have only a single core attachment. Thus deleting the end ports isolates the internal classes with their hanging decorations in components of circumference below \(L\). The separate incidence cycle is broken by its paid port; every remaining union of classes there consists of an incidence forest, hence all its cycles are short. The previously isolated exterior components remain short as well under the additional deletions.

Mark only the components off \(H_2\) which contain the touched exterior regions or the interiors of these visited strings/separate cycles; a deleted region contributes nothing. Every source edge not incident with \(H_2\) either lies within a branch-center class or is in a marked component. No uncut fixed branch-class source edge meets a marked component: the only possible intersections are the paid string ends or the paid attachment of a touched exterior region. All source pieces in actual marked components (including relevant singleton pieces) are protected and priced together. There are \(O(h+k_p+q+c)\) pieces by cutting at \(H_2\), using the cycle count above. No entire prescribed cycle is in a marked component. Any source edges left fixed have total length
\[
 f\le P r_b+2|H_2|=O\big(L^2(h+k_p+q+c)\big).
\]
This estimate is independent of the number of unused port incidences of any branch center. In particular it does not require deletion of all its ports. Use local path pricing and the same signed-cost argument as in §2, now with \(f\) and \(H_2\). This proves (3).

## 4. Scope and audit notes

The new degree-free band theorem is a powerful restriction on an actual missing range of lengths. Its multiple-round accounting uses fixed original short classes, a monotone physical core, and one elimination-depth payment per group. Distinguish the use of a missing band in the whole graph from a missing band only after marked-site deletion. In the latter case its parallel-approach grouping at a marked endpoint cannot infer that a short cycle through that endpoint lies in an original class of the unmarked graph. Mabel's stated boundary variant avoids this by paying the neighbors; we have not removed that charge in the full order theorem.

Equations (1)–(3) avoid it for **prescribed low-excess paths and physical cycle mass**. They hold at each H in a nested sequence, using the same original family. A big family cannot simply be located in the discarded hanging trees or behind a few visited strings. This couples the path/cycle bank of Passes 515–518 to Mabel's new core machinery, and supplies a local quantitative target for successive port deletions. It does not ensure a missing band occurs in a genuine counterexample. It also does not force a power of two within a polynomial length band, nor a uniform bound on total circumference.

The accompanying controls test actual class incidence, physical trace bookkeeping (including partial strings, zero-price transitions, separate cycles and cut attachments not visited by the source), and the fixed-edge accounting on synthetic graphs. They do not test the local price theorem or establish dyadic avoidance for these fixtures. No new unrestricted vertex ceiling or Lean closure is claimed.
