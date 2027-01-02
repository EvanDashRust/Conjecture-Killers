# A linear set of physical paths slowing all other routes

2 January 2027 UTC. Combine [bounded path supports](expander_binary_intervals.md) with the [fixed-stretch calculation](radial_fixed_stretch.md#2-a-finite-time-and-height-calculation). One can choose a bounded number of paths before seeing **any** of the other routes. The conclusion applies at most positions of the original geodesic at once and uses an intrinsic branch coordinate.

## 1. A projection on all real vertices

Use X with the hypotheses in [the bounded support theorem](expander_binary_intervals.md#2-linear-support-for-the-protected-test), including a strict slope and fixed \(2<Q<3\). Use the [uniform width profile](radial_thin_packing.md#5-width-over-many-levels-and-many-roots). For integer \(r\ge2\) put
\[
                 B(r)=(1+z)\ln(2r)+n r^{1-Q}L_r^E ,
\]
with E sufficiently large for the two inputs, using \(L_r=\ln(2n)\) generally and the stated local version when available.

Fix a geodesic \(P=P_0,\ldots,P_d\) in X of any length d. Let f be distance from \(P_0\). Write \(D_t\) for the component of \(X[f\ge t]\) containing \(P_d\), and put
\[
                      g(v)=\max\{0\le t\le d:v\in D_t\}.
\]
So \(g(P_j)=j\) and \(g(v)\le f(v)\). This is a 1-Lipschitz function. In fact if \(uv\) is an edge and \(g(u)<g(v)=t\), then \(f(u)<t\), else u is in \(D_t\). Necessarily \(f(u)=t-1\) and \(f(v)=t\). The edge puts u in \(D_{t-1}\), hence \(g(u)=f(u)\) and \(g(v)=f(v)\). In particular every upward step of g uses the actual f-levels of both its ends.

## 2. One fixed set of ordinary paths and regular positions

At all sufficiently large integer r one can choose a subgraph S containing P, the union of a fixed bounded number of simple \(P_0,P_d\) paths of length \(O(d)\) each. The constants and the choice of S are independent of C below. It satisfies
\[
                    |\{v\in S:g(v)\in I\}|\ll |I|+r              \tag{1}
\]
for every interval I of integer levels. All its sites are within distance r of P.

For each fixed \(C\ge1\), there is a set of regular levels \(T_C\subseteq\{0,\ldots,d\}\) and a constant \(A_C\), with
\[
                      |T_C^c|\ll_C B(r)+r .                      \tag{2}
\]
Consider **any** interval \([a,b]\) of g-levels meeting \(T_C\), with \(l=b-a\ge A_Cr\). Then
\[
 \boxed{\displaystyle
    g(u)\le a,\ g(v)\ge b,\ |W|\le C l,\ W:u\longrightarrow v
          \quad\Longrightarrow\quad
     W\cap S\cap\{a<g<b\}\ne\varnothing.}                        \tag{3}
\]
In particular, all paths avoiding S stretch by more than factor C on such projected intervals. The endpoints in (3) may be far from P. One fixed regular set works for all the paths, intervals and endpoints at the given C.

Take consecutive full r-step windows of P, leaving fewer than r final edges. Test with [the compressed aggregate estimate](expander_binary_intervals.md#2-linear-support-for-the-protected-test) at \(\epsilon<1/20\). For disjointness take the open r-ball intersections with ends restored and use alternate windows. In fact each intersection can meet only strictly intermediate g-levels apart from its two poles, by the 1-Lipschitz bound on g. On successful windows add the entire bounded supporting lists. On a failure use the original window alone. Include the original path P throughout. Align lists by repeating as necessary, concatenating at common indices. Since every supporting path stays strictly between its end levels on its interior, every concatenation is a simple physical path. This is S. Each window uses \(O(r)\) vertices. Thus (1) holds, even counting every distinct support used in each window.

Declare exceptional the following levels.

* All levels of failed windows or the final remainder. Their number is \(O(B(r)+r)\), by the disjoint tests in two colors.
* All t where a vertex with \(f(v)=g(v)=t\) has \(d_X(P_t,v)>r\). Such a v and \(P_t\) are in the same component at or above level t of f. There are \(O(B(r))\) such levels by the width profile at \(\lfloor r/3\rfloor\).

Let \(A,\kappa\) be the constants of [the finite time calculation](radial_fixed_stretch.md#2-a-finite-time-and-height-calculation) at \(K=C\). Take \(T_C\) to exclude every integer interval with more than \(\kappa/1000\) of its levels exceptional. The union of the excluded intervals has at most \(3000/\kappa\) times the exceptional count. Indeed greedily keep disjoint ones in descending number of levels. Every discarded interval is contained in the triple enlargement of a retained one. This proves (2). Use \(A_C=10A\).

## 3. An avoided interval

Suppose (3) fails. Simplify W and take the portion Q up to a first visit to \(g=b\), starting at the last \(g=a\) before that visit. Its interior is wholly at \(a<g<b\) and avoids S. For each integer t in
\[
                      [a+l/8,b-l/8]
\]
use the last Q site \(v_t\) at \(g=t\). The next step must increase g to \(t+1\), so \(f(v_t)=t\). At a nonexceptional t a shortest connection from \(P_t\) to \(v_t\) therefore has length at most r. Take its first Q hit, and then the last P site before this hit. Neither hit can be at a level outside \((a,b)\). Since Q and P have no common site at these levels, the resulting connector has distinct ends and avoids both paths internally.

Label its Q time by \(s_t\), its P coordinate by \(a_t\) and its cost by \(h_t\). With F the linear interpolation of g on Q, one has
\[
        |F(s_t)-t|\le r,\qquad |a_t-t|\le r,\qquad 0<h_t\le r .
\]
At least \(l/2\) records survive, since the whole interval meets the regular set. We have \(|Q|\le Cl\). The finite time calculation gives two records j,k, with \(|j-k|>2r\), and a power of two p such that
\[
  L=|a_j-a_k|\ge\kappa l,\qquad
   0.4L\le p-(L+|s_j-s_k|+h_j+h_k)\le0.6L .
\]
The two connectors are disjoint by the original \(P_j,P_k\) neighborhoods of radius r. They form a single simple cycle with the P and Q portions between their contacts. Both Q contacts are internal and the Q portion is disjoint from the P portion. The order of the contacts on Q is irrelevant.

Use all complete successful windows at least \(3r\) away in P coordinates from the two P contacts on this interval. Their combined lengths are at least
\[
                      L-8r-\kappa(l+1)/1000\ge0.95L .
\]
Their paths avoid the chosen Q portion by (3)'s assumed failure, the connectors by their distances from the P contacts, and the fixed P edges outside the windows by their g-levels. Each window supplies every increment from \(\lceil r/20\rceil\) to r on its fixed support. Their sums contain the full desired increment between \(0.4L\) and \(0.6L\). Thus we obtain length p on one simple cycle, a contradiction. This proves (3).
