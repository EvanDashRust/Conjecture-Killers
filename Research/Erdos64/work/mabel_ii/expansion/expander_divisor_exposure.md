# A weighted threshold for exposure at a compact support

2 January 2027 UTC. In [the local release proof](expander_local_reuse.md), it is possible to release members of the earlier explicit lists as well as the zero positions. This has two uses. We can charge all the stages to the **actual** divisors, and continue well past a logarithmic number of stages when the boundary is larger. The remaining alternative is a small stabilized divisor in a true physical support.

## 1. Alternative at arbitrary exposure

Work under the short matching, numerical, geometric and price hypotheses of [that proof §1](expander_local_reuse.md#1-input-and-statement), without the bound \(b=O(h)\). All matching demands are inside G and all its missing-star sites count in b. At fixed k and sufficiently large h, either

1. a G site receives the \(\Omega_k(h/L^3)\) internal activated arms of that proof, or
2. for some set F of at most \(c h/4\) actual sites in G, there is a matching support U in \(G-F\) and a corresponding stopped stabilization with
\[
              \boxed{\qquad s\longrightarrow\infty,\qquad
                            s\ll_k 1+b/h .\qquad}                \tag{1}
\]
The divergence assertion is along every growing sequence in this second alternative. The graph U still contains \(3h/4\) of A, has intrinsic diameter \(O(dL^3)\) and order \(O(hdL^2)\). The divisor is for the **ambient X** short path offers relative to the physical support. Its two-flank constraints and the tested dyadic range are unchanged.

There is a further statement in case 2. For a fixed sufficiently large constant \(C_0\), we may require
\[
             g=s/\gcd(s,2)\le C_0(1+b/h)
\]
in a family of records of [§4 there](expander_local_reuse.md#4-either-a-successful-fan-or-a-payment) whose **total through length** is \(\omega(h)\). The records use fresh supports and do not assert simultaneous realizability.

## 2. A common active list for all blockers

Keep a single active list F, initially empty. At a failure stage use its [costly record and separating set](expander_local_reuse.md#5-protecting-the-paid-sites) with Q the zero positions, Z the current explicit list, and S the large set of accessible terminals. Let \(V_*\) be **all** of the recorded \(D_i\) together, even sites that appeared in an earlier explicit list. Let m denote the total recorded \(\ell_i\) at this stage. We have
\[
            |V_*|\ge c_3 m,\qquad
            |Q|+|Z|\le 2m/g+O(h/L^7)\le 3m/g                 \tag{2}
\]
for a fixed \(c_3>0\), since \(m/g\gtrsim h/L^2\). The sets \(V_*\) and \(Q\cup Z\) are disjoint. Every member of \(V_*\) lies in the active F or is a true exposed site.

Release \(V_*\cap F\), record \(V_*-F\) as boundary payments, and put
\[
               F_{\rm new}=(F\setminus V_*)\cup Q\cup(Z\cap V(G)).
\]
Allow the last union to include earlier payments or retirements. Save \(V_*,Q,Z,S\) as before.

At any subsequent stage no earlier \(V_*\) can be reached within R from the new support U off the active F. Again take the records in reverse order. For a given record, every member of \(Q\cup(Z\cap V(G))\) absent from the current F was released in some **strictly later** record, even if it was inserted more than once. Thus the present U and the entire proposed short approach miss that member by the backwards assertion for the later record. They also miss F. Use the intersection with S and the intrinsic diameter of U to contradict [the distance bound](expander_local_reuse.md#5-protecting-the-paid-sites).

A site may now be released more than once after further insertions, but a boundary payment can never repeat. Its approach avoids all of F including its endpoint, by the first-hit convention. Thus a new payment was not in any earlier \(V_*\). In particular the number of payments is still bounded by b. The potential given by the number of distinct boundary payments minus \(|F|\) increases by at least
\[
                           c_3 m-3m/g\ge c_3 m/2 ,
\]
using the uniform divergence of g. This estimate takes reinsertions into account at full cost.

## 3. Summed costs

In the absence of case 1, continue through the first stage for which the **new** active list exceeds \(c h/4\). Such a stage exists. Otherwise the integer potential increases indefinitely, yet is bounded by b. Every attempted stage before and including that one starts in budget. Index these paying records by j. Then
\[
                 \sum_j m_j\le 2b/c_3,\qquad
                 \sum_j m_j/g_j>c h/12 ,
\]
the second by charging each insertion from (2). Indices with \(g_j>C_0(1+b/h)\) cost at most \(2h/(c_3 C_0)\) in the second sum. Thus for sufficiently large fixed \(C_0\) the complementary indices contribute at least \(c h/24\) to it. This proves (1) and the actual total-length assertion by uniform divergence of the \(g_j\).

For instance at \(b=O(h^{1+\lambda-\delta})\), with \(0<\delta<\lambda\), failure of an internal fan forces \(s=O(h^{\lambda-\delta})\) in case 2. This is a small-divisor alternative, not a proof of the same internal fan at the larger boundary. Ruling out this alternative for arbitrary **subgraphs** would require a genuine restriction on the original short matching supports. Indeed their edge unions have maximum degree at most twice the number of matching rounds even if X has unbounded degree. Their orders can themselves be at most the larger exposure threshold.
