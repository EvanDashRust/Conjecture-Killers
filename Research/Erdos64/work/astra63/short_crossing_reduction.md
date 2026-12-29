# Reducing short crossings to direct, adjustable or small tripod supports

Use an actual opening G on the longest logical rim C from [all long ears](all_long_ears.md), with \(M=|C|,\ L=\lceil\log_2(2M)\rceil,\ \lambda=\log_2 L\). Take at least \(M/f\) vertex-disjoint ears of cyclic span at least a and logical length at most f. Include the tips in disjointness. Assume
\[
              f\ge 2^{\lambda^8},\qquad \log f=o(\log a).
\]
The [three-scale and length bounds](all_long_ears.md#scale-consequence) supply this hypothesis. All conclusions are for sufficiently large M.

## Alternatives

Fix any constant \(c\ge100\). For some \(F=f^g,\ 2\le g\le 200c^2\), one of the following families has at least \(M/F\) records. A record has two contacts on C of span at least \(a/2\), or three contacts \(t,u,v\) with t and u of span at least a. Contact sets are disjoint. Every indicated pair route avoids the rest of C internally, including an unused third contact, and has logical length at most \(F^{10}\). All indicated pair supports are disjoint.

1. A bare direct chord or a two-contact path using a nonbare slot.
2. A true bare tripod with arm length one or two to t.
3. A bare path \(t,x_1,x_2,u\) of length three and span at least a, or a true bare tripod with arm \(t,x_1,x_2,x_3\) of length three and center \(x_3\). Each of \(x_1,x_2\) has a bare unit edge to H. Thus from t we have a price two or three to a genuine label in H.
4. A bare two-contact support of span at least a, with a genuine through menu of difference gcd one or two, or a bare path \(t,x,u\) of length two and span at least a. Both contacts have actual interval accesses to H with signed cost at most \(3 F^{10}\) and low at most \(4 F^{20}\). In the length-two case x itself has a unit or weak arm to H and both accesses use it.

In alternatives 3 and 4, H consists of at most \(M/F^c\) actual sites disjoint from all the displayed pair supports. A label may lie on C and may vary with the price of its access. Each access avoids all other C sites and H until its end. The supports of **different** records, including all accesses, are disjoint outside H. A record contributes just one route in any one comparison, either an access or a through route.

A common subtype suffices. A tripod with arm j at t satisfies \(p_{tu}+p_{tv}-p_{uv}=2j\). At \(j=3\) the right side is six, so a signed-power calculation must be modified. The additional approaches in this case will be useful. In particular no unassisted bare power above one, or unassisted bare menu, is asserted as an alternative.

## Rank test at a specified position on the original ears

Trim to \(k=\lceil M/f\rceil\) ears. If a tenth contain a nonbare slot or are direct, take one such class at \(F=f^2\). Otherwise keep the remaining bare ears of length at least two, ordered individually from \(t_i\) to \(u_i\), and call them \(P_i\). Start a cut H with both marker ends. Whenever a new cut touches an original ear, include the **whole path** and remove that ear from the list. This costs at most \(f+1\) sites per cut vertex.

Take any designated subfamily of ears with more than j edges, \(j\in\{1,2,3\}\). Let \(y_i\) be the j-th site after \(t_i\) and \(P_i[t_i,y_i)\) its prefix excluding \(y_i\). In \(G-H\) call two paths from \(y_i\), disjoint except there, avoiding the prefix, an opportunity if they end at distinct sites in
\[
               \{u_i\}\cup(C-P_i)\cup\bigcup_{\ell\ne i}V(P_\ell),
\]
where only surviving ears are listed. For every positive integer r, one of the following holds.

* We have \(r/(1000(f+1)^2)\) or more private tripods at distinct designated \(y_i\)'s. Their first arms are the indicated j steps from \(t_i\), second arms reach \(u_i\), and third arms reach a different C site. No bound on the two other lengths is needed yet.
* A further cut of \(O((f+1)Lr)\) sites kills every opportunity at a surviving designated index, with the whole-ear convention.

Color the original ears red or blue. There is a family of \(O(L)\) colorings putting any prescribed i on red and any one or two other specified names on blue, by independent sampling and a union bound. Also require a coloring putting i on red when no other name is specified. For a coloring delete the prefixes of the designated red indices. As targets use all remaining C sites and all blue ear sites. For a designated red i, ask to link two members of \(N[y_i]\) to distinct targets, with disjoint paths and trivial paths permitted. All neighborhoods are taken after these deletions.

Maximize the number of chosen indices with simultaneous linkages. If fewer than r are possible, the [two-start cut](all_long_ears.md#the-two-start-cut) applied to the old starts costs \(O(r)\) and leaves each unchosen neighborhood with linkage at most one. Indeed two additional links while retaining all old starts would enlarge the selection, by ordinary source augmentation. Delete also the centers of the chosen indices. If this happens in every coloring, combine their cuts and apply the whole-ear convention. An opportunity still present could be trimmed at its first contacts with the listed targets other than its own path, or at \(u_i\). Put i red and any one or two other ear names hit first on blue. The two trimmed paths have distinct ends, and use no deleted red prefix because reaching such a prefix would have been an earlier contact. Their first neighbors give the forbidden two links.

Otherwise at least r indices link at once. Trim each link at first target hit. At each chosen center if one of its two links passes through it, start that one at the center. Join all other starting neighbors of that center by their incident edges. A center can lie on a link of another index, but each center points to at most one such index. Every subfamily has at most as many conflicts as indices, so at least a third survive with no conflict. Now we have disjoint pairs of outward paths, missing all deleted prefixes.

Attach the prescribed prefixes. For each index restore the second terminal \(u_i\) as follows. From \(u_i\) follow its old tail toward \(y_i\) to first hit of one of the two outward paths, possibly at \(y_i\). Use this segment and the part of the hit path up to \(y_i\). The other outward path is untouched and cannot end at \(u_i\), since otherwise that would have been the first hit. To make the changes simultaneously, thin for conflicts between any one index's full original ear and another's outward pair. Each index points to at most \(f+1\) others by disjointness. A factor of \(2(f+1)+1\) suffices. No red prefix outside its own was visited.

The remaining third arm either reaches C itself or first hits a blue ear internally. When it hits a blue ear, extend along that ear to one of its C tips. Keep at most one use of any blue ear including direct arrivals at its tips, a loss of at most \(f+1\) by disjointness of arrivals. These blue extensions are disjoint from all retained red paths, since the other outward arms stop at first target and the \(u_i\) extensions used only red ears. This proves the first alternative of the rank test.

## Private sides of a surviving ear

For a fixed cut H, retain all original ears still untouched, even those not under consideration for a particular count. In
\[
                   G-\left(H\cup C\cup\bigcup_i V(P_i)\right)
\]
look at the connected components. Their contacts are their neighboring sites on the surviving C and the original ears. To \(P_i\) add every component with nonempty contact set contained in \(V(P_i)\), with all its incidences to \(P_i\). Include also all edges between sites on \(P_i\). This gives a private graph \(W_i\) off H, meeting C just at \(t_i,u_i\). Its edges are all off C since the ends are far apart. The graphs are disjoint including their sites on C.

Call an internal \(P_i\) site a portal if an incidence in \(G-H\) is not in \(W_i\). Each such site has a path to another ear or another C site with no internal site on any original ear or C, and open interior outside \(W_i\). It is either a direct edge or comes through a component having another contact outside \(P_i\). All other sites of \(W_i\) except the poles have their full stars, counting incidences into H.

Suppose first there is a portal. Write t,u for \(t_i,u_i\), and x for the first site after t on \(P_i\). In \(W_i-t\) use the portals together with u as targets. On the \(x,u\) part of the original ear let y be the **last** site belonging to every path from x to the target set, including x as a possibility. This site occurs no later than the first portal, so \(y\ne u\).

If \(y\ne x\), let D be the component of \(W_i-\{t,y\}\) containing x. It meets no target. If \(y=x\) use \(D=\varnothing\). Outside D and t there are two paths from y to u and to a portal, disjoint except at y, allowing the portal hit to be trivial. Indeed this is immediate if y is a portal. Otherwise rank one to the target set would give a further compulsory site, since a simple path after reaching y cannot enter D and get out without y or t. For rank at least two one can include u by starting with the \(y,u\) part of the original path and augmenting once, retaining the sink arc from u. Targets here may be traversed internally, and the augmentation need not retain the original route. The fan conclusion uses just one distinct other target. The original \(y,u\) tail misses D by simplicity and the definition of D.

Consider D and its incidences to t and y, adding \(ty\) if present, or just the step \(tx\) if \(y=x\). If there is **no** portal, take \(y=u\) and D the component of \(W_i-\{t,u\}\) containing the original interior, with its incidences to t,u and any direct edge \(tu\). We call the resulting graph the prefix side. It contains the original prefix to y. Its through paths extend by the original suffix to \(t,u\) paths. Every interior site has its full degree counting H, since no interior site is a portal. When D is nonempty it is connected, meets both poles and has an incidence to H by the three-neighbor property in the completion. The missing marker ends lie in H and the rest of C supplies enough external sites.

Use only the prefix side for classification. In particular an alternative \(t,u\) path elsewhere in \(W_i\) has no bearing on this test. If some prefix passage uses a nonbare slot, extend by the bare original suffix, giving type 1. Otherwise all its through paths are bare.

Restore the physical side completely with all incidences from its interior to H, merging their label ends to one fresh apex. For \(y=x\) no comparison is needed. The side omits all but at most two sites of C. A duplicate or a new dyadic costs a genuine power opening by the [complete fold test](common_label_chambers.md#private-chambers-and-complete-physical-folds). At most \(O(|H|L)\) such tests fail at this cut, since the sides are private.

### Paid accesses even in the adjustable case

For each success delete the apex for the through test. The union of simple through paths is the actual bare through core. A slot whose label end was deleted cannot be traversed in a through path. Let p be the maximum prefix passage length in this core. There is an interior core site z with a direct incidence or a hanging arm to the merged vertex. Indeed D meets H, and any component off the through core inside the side attaches at just one joint. This joint is internal since D is connected, or one can use [the proper-passage arm proof](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core). Entire stars in a hanging component give a unit or weak-interval access at z by that same proof.

Take a through path visiting z and use either half up to z, followed by its arm, in separate tests. On the y side first approach y from u along the original suffix, possibly trivial. We obtain a true access from t to H and another from u to H, each of signed cost at most \(p+f+1\), with no other C contact before the label. In the adjustable case the prefix menu plus the fixed suffix gives a bare \(t,u\) menu of the same difference gcd. Thus if that gcd is one or two, the record gives type 4. In particular every such record has genuine accesses, independently of the prices in the through menu.

### The rigid prefix

Otherwise all through lengths agree modulo some integer above two. Every internal bivalent has a unit or weak arm to the apex, again by the hanging arm calculation. No two of these bivalents have a common neighbor. The core is 2-connected after adding the pole edge, or a single edge. By the **zero-exception** [clean strands](clean_strands.md#decomposition-and-clean-pieces) it is a path of at most three edges. Only the square, octagon and two-step exclusions are needed here, as noted in [paired clean strands](paired_clean_strands.md).

In length three the two internal sites are adjacent bivalents, so both arms are direct units. A weak arm combined with the intervening edge and the other arm would give a dyadic in the successful fold. Thus they have real unit edges to H. This supplies the stated prices two and three from t. A no-portal ear therefore gives type 3 in this case or type 4 in length two. In length two the unique internal site itself has the unit or weak arm. If there is a portal, then y lies at position one, two or three on the original ear. Append the exterior path of the reached portal to the second branch of the fan. It is disjoint from the rest of \(W_i\) after that portal. This gives an opportunity at y, with either a one- or two-step prefix or the three-step prefix carrying both approaches to H.

## Using three rank tests only

Apply the rank test at positions one and two in turn on all surviving candidates with
\[
                           r=\lceil M/f^{100c^2}\rceil .
\]
A successful packing gives enough tripods for \(g=200c^2\), using the final thinning below. Otherwise after the two cuts
\[
                             |H|\le M/f^{90c^2}
\]
eventually, and none of the surviving ears admits either opportunity. Deletions cannot restore an opportunity, since they remove entire hit ears. Use the private-side comparisons at this cut.

If at least \(k/10\) records offer type 1 or 4, retain one of its classes at \(F=f^2\). If at least \(k/10\) are no-portal length-three records, use type 3 at \(F=f^2\). The failed folds are \(o(k)\). Otherwise at least \(k/2\) records have opportunities at position three, and their first three steps carry the two approaches to this H. Use the rank test at position three on these indices with
\[
                             r=\lceil M/f^{10c}\rceil .
\]
A successful packing gives the tripods with \(g=20c\). The H size from the previous two tests is then at most \(M/F^c\), and none of the new tripods meets H. The \(t_i\) prefixes are the prescribed ones, so both arms are still available as separate options.

In the cut outcome enlarge H. Its size is now at most \(M/f^{8c}\). Recompute the private sides on those designated indices which survive, keeping all other surviving ears as background. There are no opportunities at any of the three positions on these indices. The \(o(k)\) failed folds cost little once more. Hence either type 1, type 4 or the no-portal length-three alternative holds on a fixed fraction of k. Use \(F=f^2\). This argument neither iterates a cutoff once per site of a long ear nor requires the private components to be identical before and after a deletion.

### Final thinning

At each indicated exponent there are many more than \(M/F\) records before thinning, by the displayed bounds and \(f\gg L^j\) for each fixed j. If any selected tripod uses a nonbare edge, one of its three pair paths containing a nonbare edge has span at least \(a/2\), by the cyclic triangle inequality and the \(t_i,u_i\) separation. Extract these paths as type 1 if this occurs at a fixed positive fraction. In the other case keep the entirely bare tripods. On a type 1 support use one actual path with a nonbare edge or one direct path. In type 4 test the full indicated bare menu.

Whenever a record has an indicated path longer than \(F^{10}\), choose such a path. They are a disjoint matching of C ears because the whole supports were already separate. Equation (1) of [the long-ear theorem](all_long_ears.md) discards at most
\[
                     O(M F^{-20/9} L^{12})=o(M/F)
\]
records. This establishes the claimed alternatives. It gives no direct upper price bound on an individual nonbare slot. Physical powers and actual route choices in the auxiliary comparisons above used the full slots.

In alternative 4 we can therefore take \(p\le F^{10}\), since the maximizing prefix extends to a full \(t,u\) passage. This gives the signed estimate \(p+f+1\le3 F^{10}\). To bound access lows, cut C at H sites and its \(O(L^2)\) [price exceptions](route_trim.md), fixing the remaining chosen lower prices of total \(O(M)\). For the t contacts use [the four-position test](signed_arm_access.md#four-positions-in-a-window) at window size \(\lceil F^{20}\rceil\) and bin width \(\lceil F^{12}\rceil\). The same proof works with the last label varying by price, since four positions force one true power opening, and \(O(|H|L)\) disjoint openings suffice for contradiction. Consequently at most
\[
    O\left((M/F^{20}+|H|+L^2)(F^{12}+F^8)+|H|L F^{20}\right)
                                       =o(M/F)
\]
starts have low above \(4F^{20}\) (take integral f and F, rounding them up if needed). Apply this separately at the u contacts. This proves the claimed price threshold.

## A larger separation for the paid alternatives

If \(w=\log_2 f\) and \(w^{100000}=o(\log_2 a)\), we can also require
\[
    \log_2 F\le w^{30000},\qquad
    |H|\le M/2^{(\log_2 F)^{100}}
               \quad\text{in alternatives 3 and 4}.              \tag{1}
\]
In these two alternatives \(\log_2 F\le w^{180}\) suffices. F may exceed every fixed power of f. Keep \(F=f^2\) for the banks of size \(\Omega(k)\). At the first two positions use \(r=\lceil M/2^{w^{25000}}\rceil\) and \(F=\lceil2^{w^{27000}}\rceil\) for their successful packings. The cuts together have size at most \(M/2^{w^{24000}}\). At position three take \(r=\lceil M/2^{w^{130}}\rceil\) and \(F=\lceil2^{w^{150}}\rceil\) for a successful packing. The previous cut then meets (1), because \(150\cdot100<24000\). On a further cut the final label count is at most \(M/2^{w^{120}}\), sufficient for \(F=f^2\). These substitutions have the same strict margins for the rank losses, failed folds and length cutoff. The third alternative with (1) is studied separately in [the paid terminal calculation](paid_six.md).
