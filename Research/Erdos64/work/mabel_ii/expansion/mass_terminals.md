# Selecting terminals in the component that keeps the volume

2 January 2027 UTC. This is a lower certificate. It selects a physical set of terminals on which *every* small cut is witnessed with the full required order. Merely selecting some well-linked terminals in a large graph can leave them together on a tiny side. Here the retained component also contains almost all the original mass. The consequence for [the minor test](minor_lower.md) uses the [terminal-majority argument](expander_terminal_majority.md). No bounded contact count, compact-expander packing theorem or upper girth assumption is necessary.

## 1. Integral selection with a prescribed pool

Let F be any connected graph of order m with outside vertex expansion at least \(\theta\), \(0<\theta\le1\). Let \(L\subseteq V(F)\) be any pool, and suppose
\[
                        1\le h\le\theta |L|/16 .
\]
There exist h distinct sites \(Y\subseteq L\) such that for every deletion D of \(j\le h/3\) vertices the **same** component of \(F-D\) contains at least
\[
                h-j\quad\text{members of Y and}\quad
                             m-(1+1/\theta)j\quad\text{sites}.   \tag{1}
\]
In particular at \(j=o(h)\) it contains all but \(o(|L|)\) pool sites. The pool can be highly concentrated. The constant 16 is for convenience.

Use the actual inside boundary
\[
                    b(U)=|\{v\in U:N_F(v)\not\subseteq U\}|.
\]
This is a submodular function of U. Subtract from \(|U|\) the sum of the indicators that a specified closed star is contained in U. Each such indicator is supermodular. For \(|U|\le m/2\), the sites of U off that inside boundary have exterior of size at most \(b(U)\), so
\[
                             |U|\le(1+1/\theta)b(U).            \tag{2}
\]
Choose an inclusion-maximal \(Y'\subseteq L\) with
\[
                      |Y'\cap U|\le b(U)
                                \qquad(|U|\le m/2).
\]
Suppose \(|Y'|<h\). By maximality and integrality each omitted site of L belongs to a **tight** U with equality. The chosen sites, too, each belong to a tight singleton. By (2) every tight set has size below \(|L|/8\). Two such sets have union of size at most \(m/2\), so the union and intersection are still eligible for the inequalities. By submodularity both are tight. Iterating this pairwise union, still with the same size bound at every step, covers L by a tight set of size below \(|L|/8\), impossible. Thus take any h of the selected sites.

After the stated deletion a component of order above \(m/2\) exists. Otherwise a union between \(m/4\) and \(m/2\) contradicts expansion since \(j<\theta m/4\) and enough sites remain. The complement of the unique large component, **including the deleted sites**, has inside boundary contained in D. Apply the selection inequality and (2) to that complement to obtain (1). This is the only use of outside expansion in deriving the cut guarantee beyond the size comparison.

## 2. Lift through an actual block

Let X be simple, dyadic-free and of order \(m\le2N\) in the numerical one-defect convention. Suppose it has a 2-connected block K of order at least \(\lambda m\) at fixed \(\lambda>0\), expansion at least \(\theta\le1\) and \(d\) actual sites below degree three in X. Take
\[
                   h=\lfloor\theta\lambda m/16\rfloor .
\]
Use §1 on X with \(L=V(K)\). The graph X is connected by expansion. After deleting j sites of K, the surviving K sites of the large X component in (1) lie together **inside K**. Every component off K attaches at only one joint, so no simple X-path between two K sites can leave K. The resulting component in K has at least
\[
                    h-j\text{ terminals and }
                      |K|-(1+1/\theta)j\text{ sites}.          \tag{3}
\]
K has at most \(d+4\) low sites. Every newly low joint charges an omitted hanging part at that joint containing an X-low site, or of order at least \(N-1\), by the [one-joint argument](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound). The disjoint large charges cost at most four under the actual comparison guard.

Use the hypotheses of [terminal majority](expander_terminal_majority.md#1-the-concentration-alternative). Specifically, take
\[
    0<\delta\le1/4,\quad e=(\delta/4)^2/10^5,\quad
                 \eta=e/8,\qquad A=1-1/(2+\eta).
\]
This step uses the guarded path exponent, the powered apex step, short trials and the damaged service and fixed-modulus lift there. Fix \(c>0\). On any growing sequence of these graphs with \(d=o(m)\) and \(\theta\ge c m^{-A}\), one has
\[
                           \boxed{d/(\theta m)\to\infty .}       \tag{4}
\]
Indeed suppose on a subsequence \(d=O(\theta m)\). The [explicit finite bound](expander_finite.md#1-the-finite-result) implies \(\theta\to0\). Thus \(h\to\infty,\ h=o(m),\ d+4=O(h)\) and \(m=O(h^{2+\eta})\). Apply terminal majority to K with these h actual sites. Its retention requirement is met by (3), choosing its fixed coefficient large enough for the volume and damage bounds. It gives a deletion of \(o(h)\) retaining a majority in a component of order \(O(h)\), whereas (3) puts that very majority in a component of order \(|K|-o(m)\). This contradiction proves (4).

The distinction between sizes is essential. Terminal majority alone is compatible with a compact core containing many of the original low sites. The extra selection in §1 is what prevents those terminals from surviving only inside such a core.

## 3. Opposing lower criteria

The exponent in (4) is slightly larger than the earlier \(a_*=1/(2-\eta/4)\), since \((1+\eta)(2-\eta/4)>2+\eta\) at \(0<\eta<1\). It improves which **lower** witnesses suffice without assuming a compact test in a much larger ambient graph. For example, starting with the [standalone descent](shared_tree_descent.md) at \(a=A\), its returned large block has fixed fraction \(1/R\) and the required bounded defect ratio, contrary to (4). Thus the strengthened bag estimate (2) of [the minor criterion](minor_lower.md#2-paying-for-all-intersections-with-adjacent-bags) holds with **every fixed \(1<p<2+\eta\)**. It applies at either true minimum with the numerical guard \(n\le2N\). Its proof counts even the sum of all repeated neighboring intersections at each bag. The descent is applied to the original graph only.

Consequently for all its simple minors, including ones omitting original sites and of arbitrarily uneven branch set orders, we have the following.

* For \(M\) vertices at mean budget \(t=n/M\), the removal and boundary cost through group size k is \(O_p(M(t/k^{p-1})^{1/p})\). The [all-scales sum](minor_lower.md#4-a-simultaneous-opposition-test-with-reuse-across-scales) holds with the same p.
* At any fixed \(b>1/(1+\eta)\), the cost at \(k=\lceil t^b\rceil\) is \(o(M)\) as t grows. Choose \(1+1/b<p<2+\eta\). If minimum degree is at least three, the same [density and repeated-removal proof](minor_lower.md#3-a-dense-piece-with-few-true-losses-in-the-minor) forces \(\Omega_\epsilon(M/\log(2t))\) edge-disjoint minor cycles of length at most \((2/(1+\eta)+\epsilon)\log_2(2t)+O_\epsilon(1)\) for every fixed \(\epsilon>0\).
* The [fixed-slope selector](opposing_blocks.md#3-a-fixed-slope-for-a-bounded-ratio) now uses A in its upper scale with the appropriate partition. In terms of T there, the limiting gap between the two powers at vanishing fixed slope is \(1/(1+\eta)\). This remains strictly positive.

For clarity, the full-star partition at \(a=A\) used in the last point follows directly from [the large-node argument](expander_steeper_partition.md#2-threshold-depending-on-the-inherited-marks). Use (4) in place of its older block exclusion. In the expanding case \(t=\lceil\min(m^A,Jm/b)\rceil=o(m)\), \(1/t\ge m^{-A}/2\), \(b=o(m)\) and \(b=O_J(m/t)\), where b counts marks containing the true low sites. Thus the central block has order below \(m/R\) at each fixed fanout R, and each omitted group still contains an old mark since \(t+1<N\). The coarse case \(b\ge m^{3/4}\) uses [the earlier independent coarse split](expander_power_partition.md#2-a-large-node-with-many-marks) with \(\epsilon/2<1/3\). The same potential applies at \(0<\epsilon<\min(A,1/2)\), using just \(0<A-\epsilon<1\). For groups through size s the cost is \(O_\epsilon(m s^{-A}+b(m/s)^\epsilon)\).

This supersedes the asymptotic minor conclusion in [the special partition argument](quotient_core.md) with a better removal count and far fewer hypotheses on cells. That argument still contains a finite degree sum lemma and a short route using the common set of expanding witnesses. It is not a prerequisite for (4).

## 4. A remaining obstruction at the actual scale

Equation (4) also rules out **any** growing induced X with \(d=o(m^{1-A})\) and \(\alpha\ge c m^{-A}\), without a separate block requirement. Indeed on any such sequence \(\alpha\to0\) by the explicit rate; put \(t=\lceil1/\alpha\rceil\). The central block argument leaves at most \(td=o(m)\) vertices outside it. Each single-joint group has order at most t and must contain a low site. In particular at either physical minimum the expansion is \(o(m^{-A})\). For a prescribed lower threshold \(\alpha\ge c m^{-a}\), \(a<A\), the same argument applies with \(d=o(m^{1-a})\) and the block test directly with \(\theta=cm^{-a}\).

The new lower-side test needs either enough volume retained after small deletions, or a violation of the aggregate minor condition. The terminal choice does not establish that either must occur at the required ratio. No absolute order ceiling follows.
