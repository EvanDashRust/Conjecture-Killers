# Width versus light distance

Use the notation and both graph classes of [wide exterior](wide_exterior.md), with $C$ its constant. For the unit components let $\Delta$ be their maximum ordinary diameter, zero for singletons. Write $d$ for the largest **shortest** distance between link incidences in a common unit component, taking zero if there is no such pair.

Both conclusions of that note hold with $Ch$ replaced by $6C\Delta$. They also hold with $6Cd$ if all induced cycles in $L$ have length less than $W+4$, where $W$ is the minimum link width. In particular, for a real opened rigid atom and any nonempty choice of the interval slots,
\[
               W<6C\Delta,\qquad
               W<6Cd\quad\text{or $L$ has an induced cycle of length at least }W+4 .
\]
Distances are measured inside the actual physical unit components.

## A forest tailored to a parity join

For any even link set $A$ of the projection $Q$, let $J$ minimize the number of unit edges such that $A\cup J$ is even in $G$, as in [band prices](band_prices.md). Then $J$ is a forest. There is a spanning forest of $L$ containing $J$ in which **all** terminal turns have cost at most $6d$. With the full diameter parameter, all vertex pairs in a common tree have distance at most $6\Delta$.

Indeed assign each unit edge sign $-1$ on $J$, $+1$ elsewhere. Every even subgraph of $L$ has nonnegative signed cost, since toggling it preserves feasibility. In each component with contacts choose one contact as root. Contract the trees of $J$ and take a breadth-first spanning tree from the root image, choosing one realizing edge for each tree edge. Lift with all of $J$. For the root path $P$ to any other contact, let $R$ be an original shortest path between these sites. The number $k$ of edges of $P$ off $J$ is at most $|R|$ by the breadth-first construction. Also
\[
         0\le \operatorname{sign}(P\triangle R)
          \le \operatorname{sign}(P)+|R|,
\]
since toggling one edge changes the signed sum by one in absolute value. Therefore
\[
                         |P|\le2k+|R|\le3|R|\le3d .
\]
This proves the assertion by way of the root. For all vertex pairs take any root in a component without contacts and use $\Delta$ in the same proof.

## Prices on lower tests

In what follows use $d_0=d$ for the induced-cycle version and $d_0=\Delta$ for the diameter version. If $d_0=0$, all contact pairs in each component are at coincident sites, so $h=0$ and [wide exterior](wide_exterior.md) applies directly. Assume $d_0>0$ and $W\ge6Cd_0$.

Before deleting any links, keep only a spanning forest of the preceding type in $L$, for instance the one with $A$ empty. This has the same $Q$. Its simple circuits after adding the links are actual circuits of the original graph. The shallow-minor comparison of [wide exterior](wide_exterior.md) therefore applies, since that step uses only the independent interval test, the tree paths and the turn bound. Perform the same [weighted deletion](shallow_deletion.md) of links in the **original** graph, retaining all of $L$ and marking the new damage. We now have the same bound $b$ on simple quotient path orders.

Work in any remaining connected component having links. For a simple quotient circuit $D$, every lift with all individual turns at most $6d_0$ has the same lower power. Indeed $D$ has at most $b$ links, loops and parallel pairs included. The power minus the sum of the lower link prices is strictly between zero and $6bd_0$ by (4) of [band prices](band_prices.md), and the power is a multiple of the least dyadic at least $W+2$, which exceeds $6bd_0$. This uses $C\ge C_b>b$.

Apply [short quotient](short_quotient.md) with a spanning forest in place of $L$, first using the empty join. It assigns coefficients $p_e$ with the correct power on every simple circuit of this restricted graph, including repeated component visits. Put $r_e=p_e-\ell_e$. For an arbitrary nonempty even projected set $A$, apply the same lemma with the **different** forest tailored to its minimum join $J$. The new coefficients have the same sum on each simple quotient circuit by the preceding paragraph, since both forests lift it. Hence they sum to $p(A)$ also on $A$, by decomposition into simple quotient circuits. No agreement on individual coefficients is required.

Decompose $A\cup J$ into edge-disjoint simple circuits of the second restricted graph. No circuit can be wholly in the light forest. Summing the lower-end tests gives
\[
                               |J|\ge r(A)+1 .
\]
For any physical simple circuit with projected set $A$, its own light edges are a feasible join. Thus (1) of [damaged offsets](damaged_offsets.md) holds strictly on every required circuit. This handles repeated visits without assuming that maximum light lengths are small or that all long lifts of a simple quotient circuit occupy one band.

## Upper tests and induced cycles

For a simple quotient circuit start with shortest turns, so the lower power is $p(D)$ as just proved. While changing its turns, an increase of less than $W+2$ in total light length cannot change the band. Indeed for a fixed link set the next available band starts at least the total link width plus two above the preceding available band, as in [band prices](band_prices.md). The same holds for decreases of that size.

If every induced cycle of $L$ has length less than $W+4$, each shortest turn can be carried to a longest one by a sequence of such changes, by the [induced-cycle flip argument](connected_exterior.md#an-induced-cycle-or-a-large-distance). Change one turn at a time. All lifts are simple since different turns use different components. This gives (2) of [damaged offsets](damaged_offsets.md) with full maxima and proves the induced-cycle version by the same final calculation as in [wide exterior](wide_exterior.md).

## A bounded first passage

For the diameter version we use just the lengths needed for the upper estimates. In any graph of diameter at most $\Delta$, suppose two sites have a simple path of length at least an integer $\tau\ge1$. They have one of length between $\tau$ and $2\tau+2\Delta+1$.

To prove it, take a shortest qualifying path $v_0,\ldots,v_n$. For an excursion from $v_i$ to $v_j$, $i<j$, internally off the path, with length $c<j-i$, replacement would shorten the path. Thus $i+c+n-j<\tau$. Both endpoints have value zero for the potential
\[
                      \phi(i)=\max(0,\min(i,n-i)-\tau).
\]
Longer excursions also satisfy $|\phi(i)-\phi(j)|\le c$, since $\phi$ changes by at most one per index. Split a shortest path from $v_0$ to $v_{\lfloor n/2\rfloor}$ at successive visits to the qualifying path. The potential difference is at most $\Delta$, giving the assertion. This bounds the first path above a specified threshold. It does not bound all successive path-length gaps by a multiple of diameter.

## The upper tests actually needed in a block

Use the connected reduction of [damaged offsets](damaged_offsets.md#connected-regions). For the moment consider a nonbridge block $U$ of the remaining graph with at least one link. Any simple path between sites of $U$ stays in $U$, since an exterior branch attaches at only one site. Thus the light components inside $U$ stay distinct in the full unit graph and each has diameter at most $\Delta$. Their simple projected circuits are still simple quotient circuits globally. The same diameter assertion holds for every nonbridge block $K$ of a light component. All lower tests in $U$ already hold.

Take the exits of $K$ as in [the component proof](component_offsets.md#loads-in-the-light-blocks), within $U$, and take the marks projected to $U$. A turn visits the blocks on its chain independently. Use the single light edge at each bridge. For a nonbridge $K$ and distinct visited exits $i,j$, let $d_{ij}$ be their ordinary distance in $K$. Set the threshold
\[
 \tau_{ij}=
 \begin{cases}
  \displaystyle\max_z(d_{iz}+d_{zj}) & \text{at least three exits, maximum over exits},\\
  \displaystyle\max(d_{ij},2d_{ij}+1-\lfloor3g_K/2\rfloor)
       & \text{two exits,}
 \end{cases}
\]
where $g_K$ counts projected marks in $K$ off the exits. In the first case a path through $z$ exists by 2-connectivity. In the second case apply [site deficit](site_deficit.md) exactly as for (7) of the component proof. It suffices here that every bivalent of $U$ is marked. This will be checked in the connected reduction below.

The threshold is at most $2\Delta+1$. Choose one qualifying simple path in $K$ of length at most $6\Delta+3$ by the first-passage argument. Starting with shortest turns on a simple projected circuit, upgrade one block at a time to the chosen paths. Each change is less than $W+2$, since $W\ge6C\Delta$ and $C\ge24$. The changes may accumulate without bound. The power remains $p(D)$ at each step, giving
\[
                2r(D)\ge \widetilde b(D)+|E(D)|+1 ,
\]
where $\widetilde b(D)$ is the sum of the chosen path lengths on that lift. We have never required a common choice of incompatible routes for two visits to the same component.

Here is precisely how to substitute this inequality for the comparison with longest lifts.

* In the dual account use $\widetilde b$ in $B=\sum_D x_D\widetilde b(D)$. The frequency of each pair of exits depends only on the projected circuits. For at least three exits, (6) of the component proof uses only $\widetilde b_{ij}\ge d_{iz}+d_{zj}$ for every exit $z$. The first threshold gives this simultaneously.
* For two exits the second threshold gives (7), including a **surplus of one** at $g_K=0$, no loss at $g_K=1$, and a possible deficit of two at $g_K=2$. For larger $g_K$ the same bound gives at most $3g_K/2$ loss. Thus the intervening full blocks in the two-mark case and the unmarked parts in the many-mark proof retain their full unit credits. With just the two original marker sites these are exactly the estimates used for the marker.
* No later step for a 2-connected block uses an actual maximum, except for the special exclusion of one link with at most two marks. In that case $U$ minus the link is connected. For its two link ends let $d'$ be their shortest light distance. Site deficit gives a path of length at least $2d'-2$. Apply first passage to $\max(d',2d'-2)$ in this light graph. Replacing the shortest path in one step again preserves the band and yields $2r_e\ge(2d'-2)+2$, contrary to the strict lower test $r_e<d'$.

## Return to the full graph

In the leaf-block argument, a hypothetical leaf without any marks away from its attachment can first mark that attachment. The unit-only case still contradicts $N$. In the case with links, the leaf now has all bivalents marked and the preceding comparisons apply. No cut separating link ends has size at most two there, so the same dual contradiction applies. Thus every articulation is covered by projection of a genuine mark from a hanging branch. In a component consisting of just one nonbridge block, its bivalents were already marked. These observations license the thresholds in every block used above, including the two-mark exclusion. The remaining partition and bridge counts in [damaged offsets](damaged_offsets.md) use no upper path lengths.

We therefore obtain exactly the same $m-j\le596(z+2j)$ after deletion of $j\le m/2400$ links as in [wide exterior](wide_exterior.md). It again gives $m\le1192z$, and if $z\le2$ then $j=0$. For a 2-connected original $G$ and $z\le2$ the two-mark exclusion gives the contradiction. All orders compared with $N$ are still those of actual light subgraphs. No comparison uses the artificially thinned forests.

## Finite controls

Run `python -B check_metric_exterior.py` and compare the [receipt](check_metric_exterior.txt). On the 771 labelled connected simple graphs of orders two through five it enumerates all minimum joins over all vertex parities and tests two contracted breadth-first lifts per root. It also checks every qualifying threshold between all pairs. A factor of three on root distances does occur for some choices.

The two additional controls show limitations of intermediate steps. Adjacent contacts of a bare 31-cycle have distance one but the first path length above one is 30. Thus the first-passage proof cannot substitute terminal distance directly for diameter. For a theta take one unit arm of length five, one link of prices $[4,9]$ with a unit tail of length one, and one link of prices $[8,17]$ with a unit tail of length four. The three summed intervals are $[10,15],[17,26],[17,31]$. Their lower powers are $8,16,16$. Both links project to loops in one component, so even though all three circuits pass, their lower powers are not additive. The width hypothesis fails. Neither control is a full-degree physical body.
