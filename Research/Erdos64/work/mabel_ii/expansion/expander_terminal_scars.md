# Intrinsic volume despite a boundary as large as the terminal set

2 January 2027 UTC. In [the fixed outer layer argument](physical_terminal_growth.md#3-successive-inner-cuts) we can split every path at the exceptional positions instead of dropping all the paths that meet them. The resulting bound is useful for a lower block whose entire terminal set might lie among its damaged sites. Volume retention then replaces both the small-order condition in the width step and the upper cutoff on the radius.

## 1. A local cut profile

Use a simple 2-connected dyadic-free graph K of order \(v\le2N\), z sites of degree below three, and the [guarded uniform path estimate](radial_uniform_all.md#1-statement-and-order-convention) at \(0<\delta\le1/4\), \(p=1/(1-\delta)\). Use strict numerical comparisons below N. For an arbitrary nonempty set A and integer radius R write
\[
  B_i=B_i^K(A),\qquad S_i=\{x:d_K(x,A)=i\},\qquad m=|B_R|.
\]
Write \(c(i)\) for the maximum number of pairwise vertex-disjoint paths from \(B_i\) to \(S_R\), endpoints included in disjointness. Put \(s=\max(3,\lfloor R/(100\ln(2R))\rfloor)\). Let E consist of the low sites of K and sites with more than one incident class when two edges are joined at their common site by a cycle through both of cost at most s, taking transitive closure at that site. Use the actual local count \(e=1+|E\cap B_R|\). Then
\[
       \boxed{\displaystyle
          c(0)\ll {m\over R^p}+{m^{1-\delta}e^\delta\over R}.}  \tag{1}
\]
In particular this statement has no terminal assumption. The error term still depends on a **count of vertices**, not a count of incidences at a deleted hub.

For \(0\le i<j<R\) and \(j-i\ge2s+4\), take the same minimum cut \(D_j\) from \(B_j\) to \(S_R\) as in the cited proof, lying in the closed annulus from j to R. The induced graph F on its restoration and all vertices reachable from \(B_j-D_j\) after deletion contains \(B_j\), lies in \(B_R\), and has at most \(c(j)+e\) low sites. Indeed the cut may include its endpoints, and every other retained site has its whole K star. There is no use of expansion inside F.

Trim the \(c(i)\) paths at the first arrival at level \(j-s\). The portions are in \(B_{j-s}\) with total length at least \(c(i)(j-i)/2\). Delete their E sites, cutting the portions into at most \(c(i)+e\) disjoint paths. Omit segments with fewer than two edges. The total cost lost is at most \(c(i)+3e\) edges, including the edges at deleted sites.

Every surviving segment is in one genuine nonbridge block of F. The two successive incidences at each internal vertex are joined by a chain of short cycles through that vertex. Each such cycle lies inside \(B_j\); consecutive cycles share an edge, so the two steps lie in the same block. The argument passes to successive internal positions via their common edge. Different segments may use different blocks. Apply the uniform path estimate in **F** to all these segments at once. Including the omitted cost gives
\[
        c(i)(j-i)\ll m^{1-\delta}\big(c(j)+e\big)^\delta .       \tag{2}
\]
Indeed \(|F|/N\le2\), \(c(i)\le c(j)\), and \(c(i)+e\le 2m+1\) so the omitted cost is also paid on the right.

If \(c(\lfloor R/2\rfloor)\le e\), use (2) directly from zero to this middle index for the second term of (1). Otherwise from this index onward absorb e into \(c(j)\). Use
\(l=\lceil\log_{1/\delta}\ln(2R)\rceil\)
increments \(\lfloor R/2^{a+3}\rfloor,\ 0\le a<l\). Their sum is at most \(R/4\), and each exceeds \(2s+4\) eventually since \(2^l\le2\sqrt{\ln(2R)}\). Iterating (2) from the middle index gives
\[
       {c(0)\over m}
          \le {c(\lfloor R/2\rfloor)\over m}
          \ll \prod_{0\le a<l}
                       (C2^{a+4}/R)^{\delta^a}\ll R^{-p}.
\]
The last inequality uses \(R^{p\delta^l}\le e_{\rm nat}^{\,p}\) with \(e_{\rm nat}=\exp(1)\) and the convergent geometric first moment. Bounded R is immediate by increasing the constant. This proves (1) in both regimes.

## 2. Applying actual volume retention

Let \(t=1/\min(1,\alpha(K))\), \(k=v/t\), \(h=\lfloor k/16\rfloor\ge1\). Use [terminal selection](mass_terminals.md#1-integral-selection-with-a-prescribed-pool) in K with the whole pool to take a set Y of h sites. For every deletion of \(j\le h/3\) sites there is one component retaining at least \(h-j\) terminals and at least \(v-(1+t)j\) sites.

For **every** subset \(A\subseteq Y\) of cardinality l, at every integer R, put \(m=|B_R^K(A)|\). Then
\[
   \min\left(l,\frac{v-m}{t}\right)
                   \ll \frac{m}{R^p}+
                           \frac{m^{1-\delta}e^\delta}{R}.      \tag{3}
\]
Indeed take a minimum cut to the exact R layer. If it has at least \(h/3\) or at least l sites there is nothing further to check. Otherwise its terminal-rich component contains a surviving A site, so cannot leave the R ball. Thus \(v-m\le(1+t)c(0)\). This argument also handles an empty R layer. In particular
\[
 m\gtrsim
     \min\left(v,\ lR^p,\ {(lR)^p\over e^{p-1}}\right).           \tag{4}
\]
For the nontrivial branch \(m<v/2\) use \(l\le k/16\) in (3), then invert whichever term on the right pays. Every estimate uses the actual K metric and true K vertices. The argument allows A to consist entirely of original low vertices.

Suppose now \(z=O(k)\) and \(|E|=O(k)\) at this scale. It follows for **all** sublists simultaneously that
\[
    |B_R^K(A)|\gtrsim
             \min\left(v,\ k R^p(l/k)^p\right).                  \tag{5}
\]
In particular the whole list has at least \(c\min(v,kR^p)\) sites in its R-neighborhood, with no restriction \(R\le h^{1-\epsilon}\). For \(R\ge C\,t^{1/p}\), (3) yields the sharper
\[
                   v-|B_R^K(Y)|\ll v\,t^{1/p}/R .              \tag{6}
\]
Indeed each term on the right of (3) is then \(O(k\,t^{1/p}/R)\), below \(h/2\) at a sufficiently large coefficient. This last tail also follows by using the disjoint paths from Y directly in K when the lower bound on R holds.

These are physical volume conclusions. They require the **same component** to retain terminals and order after each deletion. The weaker terminal count alone does not give (3) at radii beyond the width comparison scale.

## 3. A ranked allocation and the intact case

At any one R with \(|E|=O(k)\) put \(T=\min(t,R^p)\). There is an assignment of distinct K vertices to terminals, within R of the assigned terminal, with the following simultaneous guarantee. In increasing order of the assigned counts \(m_1\le\cdots\le m_h\),
\[
                        m_j+1\gtrsim T(j/k)^{p-1}
                                  \quad(1\le j\le h).           \tag{7}
\]
In fact at any fixed \(0<\eta<1\) all but at most \(\eta h\) terminals receive at least \(c_\eta T\) sites, including bounded T by using the terminals themselves. This is a quantitative alternative to discarding all lists below a radius-dependent count.

Assign every available site of \(B_R^K(Y)\) to one eligible terminal, minimizing the sum of squares of the assigned counts. Draw an arrow from a terminal x to the owner of any site at distance at most R from x. Start with the j smallest counts and let A be all terminals reachable by following these arrows. No terminal in A has count above \(m_j+1\). Otherwise on a shortest such chain, move one site back along each arrow, with all moved sites different since their owners are different. The two changed counts decrease the sum of squares. Now all sites available to A have their owner in A, hence
\[
                  (m_j+1)|A|\ge |B_R^K(A)|
                              \gtrsim |A| T (|A|/k)^{p-1}
\]
by (5). This proves (7). At bounded T the same minimizing assignment can be required to give every terminal at least one site by the same reachability argument and \(|B_R(A)|\ge|A|\), or one can simply assign those sites separately.

If \(|E|=O(1)\), (4) gives \(|B_R(A)|\gtrsim T|A|\) at every nonempty sublist and the usual Hall argument supplies a common \(cT\) assignment **to every terminal**. Even with no retention assumption, (1) implies
\[
         S_R(\{x\})\ne\varnothing,\quad |B_R(x)\cap E|=O(1)
                      \quad\Longrightarrow\quad |B_R(x)|\gtrsim R^p
\]
at any actual x, using \(c(0)\ge1\).

For arbitrary degrees a minimizing assignment in (7) still counts each assigned site only once. It does not furnish vertex-disjoint paths to the sites. The rank j is by the final counts; no prescribed ordering is asserted.

## 4. Application in every large selected block, including all its damaged sites

Take [a nested lower block](nested_lower.md#1-physical-statement-and-the-returned-alternative) K with actual marks B, \(b=|B|\), order v. We have \(z\le b\le\sqrt v\) at the stated \(a>1/2\), and \(b\ll k\) by the retained expansion comparison. If \(k<16\), use one arbitrary terminal, replacing the use of retention by \(c(0)\ge1\) whenever the ball omits a site. Then (3)–(7) still hold with fixed adjustments of constants, by (1) and by the same disjoint path estimate.

Fix any \(\rho>0\). At **all** \(R\ge t^\rho\) we have \(|E|\ll_\rho k\), by [the local rank bound at the actual order](physical_terminal_growth.md#4-paying-the-exceptional-set-once). Indeed the fixed-power version gives
\[
                          |E|\ll_Q 1+z+v R^{-Q}
\]
with a fixed \(Q>1/\rho\), and \(v=kt\). Nothing about the degrees or the orders of *other* children enters this comparison. With the additional quantitative estimates, \(R\ge\exp(C\ln^{3/4}(2t))\) suffices instead, by increasing C there. Consequently (3)–(7) hold on that entire range with measurements in K. We may choose Y before specifying the scale.

At \(R\asymp t^{1/p}\), (7) gives each of all but an arbitrarily small fixed fraction of Y a disjoint allocation of \(\Omega(t)\) actual sites. The total order so accounted for is \(\Omega(v)\). One may require every allocated site to miss B. Indeed deleting all assigned B sites costs \(O(k)\) sites in all, affecting at most \(O(k/t)=o(h)\) of these lower bounds by more than a factor two. Here t grows because the child has vanishing expansion by the existing exclusion. For bounded h one can use the same argument once t is large. This allows **all the starting terminals themselves to be damaged** when selected. For any incomparable family of such children the unmarked allocations are physically disjoint even when boundary sites occur in many members of the family. We have not required the witnessing paths inside K to avoid B.

A more local version of (5) keeps the term \(e=1+|E\cap B_R^K(A)|\) in (4). When \(z=o(k)\) and \(R\ge t^\rho\), choose \(Q>1/\rho\); then \(|E|=o(k)\) for growing k. Lists of size at least \(|E|\) receive the full linear-in-list lower bound from (4). Thus all but \(O(|E|)\) of these terminals can have a common \(cT\) assigned at once, by [the maximal bad set proof](physical_terminal_growth.md#5-simultaneous-allocation-inside-each-neighborhood).

These volume and allocation bounds are consistent with \(v\asymp kt\) at the critical radius. The remaining issue is to transfer their volume to an induced subgraph with adequate expansion and actual internal degrees.

[Finite controls](expander_terminal_slab_checks.py) test 486 ranked reachable closures. [Receipt](expander_terminal_slab_checks.txt). The fixtures test the finite geometry and arithmetic only.
