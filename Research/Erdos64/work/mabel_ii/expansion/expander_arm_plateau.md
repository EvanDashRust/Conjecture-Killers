# A local-geodesic alternative on every chosen common-power arm

2 January 2027 UTC. Use the [physical common-price menus](shared_same_power.md) and the [reflected-offset selection](shared_reflected.md#1-a-simultaneous-packing-in-one-dimension). The common-power path need not be longest. [The stronger span test](expander_arm_long.md) removes all variation assumptions for the linear-span conclusion. Either deviations in both directions are sparse at bounded lengths, or a linear threshold of shortening ears admits a transversal costing \(o(m)\) actual sites and chosen spans. The latter conclusion uses only a repeated bounded increment.

## 1. Setup

Use the selected density subset of stations in the reflected-offset proof at a common true hub q and common power \(P\asymp m\). At one such station keep the real contact graph E and its fixed exterior of price \(u=o(m)\) from [the common-power theorem](shared_same_power.md#1-statement). Its true menu \(A=u+\mathcal L(E)\) contains P, has maximum at most m, and only \(O(1)\) members possess a complementary price in A giving a power sum. The exterior of price u is kept in every price test.

Choose **any** path Q in E of cost \(d=P-u\), so \(d\asymp m\). A replacement is a simple path between two different Q sites with no visits to Q outside the closed interval between its ends. Its interior can use Q sites inside this interval. A special case is an ear with open interior off Q, possibly a single chord. Write a for its endpoint span along Q and b for its real length. A family is independent when the closed endpoint spans are disjoint and its open portions outside Q are disjoint. Every set of its substitutions can be made together on that same path in E.

For fixed positive integer h take \(F_h\) independent of m such that
\[
           \{h,2h,\ldots,F_hh\}\nsubseteq
                        \{P-t:t\in A,\ t<P\}.                  \tag{1}
\]
This follows at every selected station by [the simultaneous bound](shared_reflected.md#1-a-simultaneous-packing-in-one-dimension) at \(a=1,\ k=h\), since every positive decrement at this same true hub is a forbidden spacing. The constants are uniform at fixed station density.

## 2. A linear list of bounded increases

Suppose there are at least \(c m\) independent replacements with a common increase \(b-a=h>0\), where \(c>0,h\) are fixed. There are constants \(\xi>0\), K depending only on these data and (1) such that
\[
             |\mathcal F|\le K\quad
       \text{for every independent family of replacements with }
                           b<a\le\xi m.                         \tag{2}
\]
No bound on the spans of the increasing replacements is necessary here.

Set \(L=F_hh\), choosing K larger than \(h+\sum_{j=1}^{L-1}F_j\). Fewer than \(F_j\) independent replacements can each save exactly j, by (1). If (2) fails there are h different independent replacements saving at least L each. Some nonempty sublist has total saving w divisible by h, by prefix residues. Then
\[
                          L\le w\le h\xi m.
\]
From the increasing list discard every replacement incompatible with this sublist. At most \(h(2\xi m+2)\) are lost. Indeed each chosen shortener uses at most \(\xi m+1\) Q sites on its closed span and fewer than \(\xi m\) other sites. The increasing list was disjoint in both respects. Take \(\xi<c/(10h)\). At large m at least \(c m/2\) increasing replacements remain, enough to spend \(w/h\) increases if desired. Retaining the chosen shorteners and using any number of increases up to \(w/h-1\) now gives every decrement \(h,\ldots,F_hh\) in steps of h, contradicting (1).

## 3. A short support pays a much larger threshold

Consider any sequence of these tests as \(m\to\infty\) satisfying §2. Pass to a subsequence on which for every positive integer j the maximum count
\[
                \nu_j=\max\{|\mathcal F|:\quad
                 \mathcal F\text{ independent},\ b<a\le \xi m/j\}
\]
stabilizes, by (2). The limiting integers are nonincreasing and nonnegative, so from some fixed \(j_0\) on they equal a common k. Choose \(j=j(m)\to\infty\) slowly enough that all counts up to j agree with their limits. A maximum family at \(\xi m/j\) is therefore already maximum at the **fixed linear** threshold \(r=\xi m/j_0\). Delete all sites of its closed Q spans and its replacement interiors, a set D of \(o(m)\) sites, whose intersection with Q is a union of at most K intervals.

No remaining replacement with span at most r, missing D on its closed span and in its open interior, can shorten Q, or it would increase that maximum family. For any Q segment I of at most r edges avoiding D, I is geodesic in
\[
                        E-\big(D\cup(V(Q)-V(I))\big).
\]
Indeed split a proposed shorter alternative at its successive Q visits. Its costs would have to be at least their respective coordinate displacements. This includes paths returning to I in a nonmonotone order.

Divide the surviving at most \(K+1\) Q runs into segments of length at most r. For each fixed \(\epsilon>0\), after dropping at most another \(\epsilon m\) Q edges these may be taken to number \(O_{c,h,j_0,\epsilon}(1)\), each of length at least a fixed positive fraction of m. Split each run into comparable lengths at most r and omit very short runs. The order of E and the number of neighbors of D play no role. No conclusion is drawn for geodesics in the whole E.

## 4. The complementary possibility

For every sequence in §1 there is a subsequence satisfying §§2–3 or the following statement. Some \(T=T(m)\to\infty\) and \(D\subseteq V(E)\), \(|D|=o(m)\), have the property that every replacement with \(a,b\le T\) avoiding D on its closed span and in its open interior has **exact** price \(b=a\). If any one h has a linear-size increasing family on a subsequence, take that subsequence. Otherwise for each fixed T the maximum number of independent nonexact replacements with both lengths at most T is \(o(m)\): sum the increasing bounds over the finitely many h and the fixed shortening bounds (1). Delete the closed spans and open supports of a maximum such family and use a slow diagonal choice of T.

The exact-price branch does not control arbitrarily long excursions on a fixed span. The geodesic branch allows all increases. Both statements charge actual deleted sites and can have many lost incidences.

## 5. A linear payment on every genuine tiling

Use the [guarded connected signed bound](label_detour.md#1-statement-and-price-input) and its coefficient \(\gamma>0\). Suppose \(X_1,\ldots,X_l\) are vertex-disjoint connected subgraphs of E each meeting Q in exactly one consecutive segment of positive edge length \(a_j\), keeping that whole segment. They may contain other sites off Q. Let \(z_j\) count the sites below degree three **in \(X_j\)**. Let \(d_j,p_j\) be the least and greatest prices between the indicated ends in \(X_j\). Write
\[
                f=d-\sum_j a_j,\qquad
                \Delta=\sum_j(a_j-d_j).
\]
Then for every fixed \(\eta>0\),
\[
      \boxed{\displaystyle
       \gamma P\le (1+\gamma)(u+f)+\gamma\Delta
                      +\eta m+C_\eta\sum_j(1+z_j)+O(1).}         \tag{3}
\]
This holds for arbitrary tile lengths and with any number of uncovered Q edges.

Indeed the best interval excess of the full A is \(O(1)\). For any \([l_0,u_0]\subseteq A\) of positive excess \(e=u_0-2l_0\), the least power at least \(2l_0+e/2\) is at most \(4l_0+e=2u_0-e\). Reflection in half that power gives at least \(e/2-O(1)\) complementary members of A, contrary to the fixed count at large e. All the actual terminal routes in the disjoint tiles can be used together on one path in E. Hence \(\sum_j p_j\le m\). The signed bound at their true minima gives independent intervals of total excess at least
\[
               \gamma\sum_j d_j-\eta m-C_\eta\sum_j(1+z_j).
\]
The unchanged exterior costs \(u+f\) on the excess. Comparing with the bound on A and using \(\sum_j d_j=P-u-f-\Delta\) proves (3).

Suppose now all \(a_j\le T\). The positive drops \(a_j-d_j\) are independent decrements of P. By [the multiset estimate](shared_saving_density.md#1-the-multiset-estimate),
\[
                           \Delta\ll T^2\ln^{5/2}(2T).           \tag{4}
\]
The constant is uniform in T. Consequently there exist \(c,\sigma>0\) such that if
\[
            T\le \sigma \sqrt m/\ln^{5/4}(2m),\qquad
                         f+l\le \sigma m ,
\]
then necessarily
\[
                             \sum_j z_j\ge c m .                 \tag{5}
\]
Take \(\eta\) small in terms of \(\gamma\) and the positive lower ratio of P to m, then \(\sigma\) sufficiently small in terms of the constants in (3)–(4). At a fixed T one can use (1) at the finitely many positive savings instead of (4). At bounded width there is no invocation of the quantitative subset-sum estimate.

## 6. Many actual vertices have an ear reaching far along Q

A contact is a Q site with an edge into a component off Q. Call it long at L if some such component also meets a Q site of coordinate difference at least L. A chord of span at least L counts at both its tips too. The following holds without making either choice in §4. There are fixed \(c_1,c_2>0\) such that at least \(c_1 m\) actual Q sites are long at
\[
                           L=c_2\sqrt m/\ln^{5/4}(2m).           \tag{6}
\]
No degree bound is used. These statements count different **starts**, and a single component or target may be used again.

To see this, partition the Q sites in order into consecutive disjoint groups of \(T+1\) sites, allowing two short end groups. Choose the shift uniformly among \(T+1\) choices. Use \(T=\lfloor \sigma \sqrt m/\ln^{5/4}(2m)\rfloor\) from (5). For each full group take its induced graph with all components off Q whose entire nonempty contact set is in that group. It is connected. These are disjoint actual tiles of length T and \(f+l=O(T+m/T)=o(m)\), so (5) applies. Off Q all retained sites keep their E stars, and E has at most three low sites. Thus at least \(c m-O(1)\) sites of Q have a missing E incidence in their tile. The ends of the groups can account for only \(O(m/T)\) such sites.

For a site not long at L, every possible contact of any one of its incident components lies within L positions, and likewise every chord endpoint at the site. If that coordinate neighborhood is in the same full group, the site keeps its entire E star. Ignoring \(O(T)\) sites near the ends of Q, the probability this fails is at most \((2\lceil L\rceil+2)/(T+1)\), **without multiplying by the degree**. Choose \(L/T\) sufficiently small. On taking expectations the required linear number of long starts follows.

The same argument in the bounded-increase case of §3 gives linear span at a positive fraction of the sites, in the following qualified form. A deletion of \(o(m)\) sites can touch arbitrarily many off-path components, so one cannot simply use the remaining geodesic segments in (3). Instead take a small fixed \(\epsilon>0\), use consecutive groups of \(\lfloor\epsilon m\rfloor\) sites in the original E, omit every group touching a deleted Q span and the two short end groups. At most \(O((K+1)\epsilon m)+o(m)\) Q edges are lost. The additional issue of deleted off-path interiors does not arise on retained tiles: a component meeting such a deleted interior has a contact in a deleted Q span, by the very replacement used in the maximum family. Thus no such component was retained. Each tile has \(d_j=a_j\) by §3 when \(\epsilon<\xi/j_0\). Take \(\epsilon\) sufficiently small for (3) with \(\Delta=0\). We obtain (5) at this new width, and the same shift argument gives
\[
                 \Omega(m)\text{ long starts at scale }\Omega(m)
\]
on the indicated subsequence. The constants here may depend on that subsequence through \(j_0\).

## 7. All but a vanishing fraction in the exact-price branch

In the second case of §4, at **every fixed** L, all but \(o(m)\) internal Q sites have the following property: every incident chord has span at least L, and every incident component off Q has a contact at coordinate difference at least L from that site. Consequently almost every Q site has such a far connection, since the internal sites are full apart from at most one bivalent. The threshold may also be chosen to tend to infinity sufficiently slowly.

Fix a tile length \(T>4L+4\), independent of m, and take the tiles of §6. For any shift the sum of maxima is at most m. Outside \(o(m)\) exceptional groups, the maximum is at most the increasing tolerance of §4 and the tile misses the deleted set there. The first exception bound uses Markov's inequality and the second just disjointness. Thus every passage between the two ends of each remaining tile has cost **exactly** T by that case of §4. We can also omit the at most three tiles meeting a low site of E.

Such a tile has no chord and no attached component. Indeed any proper passage between two of its contacts must have price equal to their coordinate separation by direct substitution. Three contacts \(a<b<c\) of one connected component are impossible. Take an a-to-c passage and connect from b inside the component to its first open site on that passage. Using the two sides toward a and c gives prices whose sum exceeds the a-to-c price by twice the positive connecting cost, contrary to the two span identities. A component with just one contact contradicts strict comparison after restoration of that joint and possible leaf pruning. With two contacts and all internal stars full there is a unit pair by the [ordinary block-chain argument](shared_mark_groups.md#2-one-component-and-its-true-two-contact-sets) and [the unit theorem](../../astra63/spare_unit.md), again a contradiction.

Use all the finitely many shifts at this fixed T. Away from \(O(T)\) end sites, every Q site has an entire L-neighborhood inside a full group of some shift. A chord or component localized to that neighborhood would be present in one such group, so at most \(o(m)\) sites can be exceptions. This proves the claim. It gives no independence among the many distant ears.
