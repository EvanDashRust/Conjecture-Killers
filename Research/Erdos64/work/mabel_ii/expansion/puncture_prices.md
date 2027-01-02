# A linear number of rail positions can test complete adverse slots

2 January 2027 UTC. Here the [bare core](puncture_rigid.md#6-choose-the-path-count-at-the-same-time-as-the-two-lengths) matters because its exterior size is small relative to the **number of sites on the rails**, even when the logical graph and the physical expansion are large. The exits can be taken through actual adverse slots, with **subpower** approaches. The power loss at the earlier cleanup does not multiply these approach prices.

## 1. Results and guards

Use the ordinary narrow occurrence of [the puncture test](puncture_rigid.md#1-statement), in the regime where deleting any subpower set leaves all originally close pairs at subpower distance when connected. Keep its notation \(T,D,R,J,P_i,q,m,Y,C,c\), with \(P_i\) the q paths at the chosen scale and \(|Y|\le mD^{-c}\). Nonbare links have a unit pair through R. All the tests use the genuine physical expansions of T away from its marker and the original strict order comparison.

There are at least \(\gamma m\) different surviving rail positions with the following exit data, for some fixed \(\gamma>0\).

* At each position a path leads to an actual vertex of Y, meeting the union of the surviving rails and Y just at its endpoints. All paths and options are disjoint off their final labels. One genuine **nonbare** link on that path can use every price in its original slot with the same other links and endpoints. The exterior cost on the arm excluding this link is \(n^{o(1)}\). In particular the arm has a unit pair of subpower price.
* In the version using [embedded loss](../../astra63/effective_embedded_loss.md#verification-of-the-returned-bound) alone as the loss input, the forced link is just nonbare. With [fixed partial-slot loss](../../astra63/marked_slot_loss.md) as additional input one can demand that this link has maximum above **any fixed J₀** and fails the fixed relative-interval test at any prescribed positive margin. With [donor replacement](../../astra63/relative_interval_slots.md#1-setting-and-result) and a donor available, one can demand failure of **all four** acceptance tests there at fixed parameters. In these versions \(\gamma\) may depend on the tests. No density uniform in the threshold \(J_0\) is asserted.
* All but \(o(m)\) of the selected positions can be grouped by their residual rail piece and their actual label, with at least \(D^{c/2}\) different positions per nonempty group. On retaining \(\Omega(m)\) of them we can even require a group size of at least the length of its rail piece times \(n^{-o(1)}\), with piece length at least \(D^{c/2}\). A group uses a single actual common vertex. Any two positions in it can choose their two full menus together on a simple physical cycle with the intervening rail segment.

The last assertion concerns pairwise tests. A list of many arms to one vertex is not a list of independent changes on a single cycle.

## 2. Every large region without the selected kind of exit expands

Call a link acceptable when bare for the first version, or when it passes the corresponding acceptance test in §1. For the fixed interval version use just the small-price and relative-interval conditions, taking \(J_0\ge1\). Call an exit object at \(v\in C\) either a direct link to Y or a whole attached logical component with all its links to v and Y as in [the exit calculation](puncture_rigid.md#7-the-genuine-bare-part). The object is adverse if it contains a link that is not acceptable. Let A be all C sites with an adverse object, and B the exceptional joints with any failed individual fold, so \(|B|=O(|Y|\ln(2n))=o(m)\).

For **every** \(S\subseteq V(C)-(A-B)\) we have
\[
            |S|\le C_0(1+|Y|+|B|+|\partial_C S|),               \tag{1}
\]
where the boundary is the set of distinct sites in \(C-S\) seeing S. To see this first take \(S'=S-B\). Its boundary in C costs at most \(|\partial_C S|+|B|\). Use \(S'\), its boundary in C, Y, and **all exit objects at \(S'\)**. Include each interior link at \(S'\) and every link to its C boundary. Keep all ordinary incidences on the included objects, without any extra edges between marked sites. Mark Y and the C boundary. Each unmarked logical site has all its T neighbors present. Every nonempty set outside the marks with at least three other retained sites therefore has at least three distinct exterior neighbors by 3-connectivity in T. The omitted marker has both ends in Y. No unmarked site loses its full degree, and all retained slots are acceptable. The expansion is a subgraph of the original strict-order opening. Thus the indicated loss theorem applies. In the first version the whole graph tested is literal bare. This proves (1), including the sites removed from S at the start.

## 3. Linear packing of short entrances

Let P be the union of the surviving rail sites, of size \((1-o(1))m\). We obtain \(\gtrsim m\) vertex-disjoint paths in C from P to \(A-B\), each of price \(O(\ln(2n))\), allowing a one-site path. We give the calculation as in [short disjoint approaches](expander_root_forest.md#2-short-disjoint-approaches).

If at least \(m/4\) sites are in \(P\cap(A-B)\), use them directly. Otherwise take \(P'=P-(A-B)\) of size at least \(m/2\). A cut Z between these two sets satisfies \(m/2-|Z|\le C_0(1+|Y|+|B|+|Z|)\) by (1) on the components meeting \(P'-Z\). Take a minimum total order linkage at rank \(j=\lfloor c_1 m\rfloor\) for a small fixed \(c_1>0\), feasible by Menger.

Use the cost-one [site gates](timed_linkage.md#2-time-intervals-rails-and-local-connections) in C. At marginal H let \(V_t\) be the sites with finish time through t, and \(E_t\) those started but not finished at t, \(0\le t<H\) integral. All \(P'\) sites start at zero, \(V_t\) contains no \(A-B\) site, and \(\partial_C V_t\subseteq E_t\). Thus
\[
         |V_t|+|E_t|\ge m/2,\qquad
         |V_t|\le C_0(1+|Y|+|B|+|E_t|).
\]
Consequently \(|E_t|\ge c_2(m+|V_t|)\) at fixed \(c_2>0\). Members not finishing at \(t+1\) total at most the gate delay sum \(jH\) over all t. Use \(c_1<c_2/4\). At least half the times gain at least \(c_2(m+|V_t|)/2\) sites, forcing \(H=O(\ln(2n))\). Every minimizing path has order through H. Trim to the last P site before continuing along an exit, keeping distinct starts.

## 4. An arbitrary specified adverse link can be placed cheaply

At each final site u take an adverse object and one adverse link f in it. If this is a direct link to Y we are done. Otherwise its logical component W off the core has, by success of the individual fold and 3-connectivity, exactly three different outside neighbors u,y,z, the last two in Y. Crucially the number of labels removed in this test is **three**, not \(|Y|\). W is a component of \(T-\{u,y,z\}\). All its finite distances after any further bounded deletion are subpower by [the skeleton comparison](puncture_local.md#4-projecting-to-a-physical-skeleton) and [the diameter of T](puncture_rigid.md#2-protecting-small-sets).

If f enters a last label, use an edge from u into W and a shortest route in W to its inward endpoint, followed by f. If f is incident to u, start with f and use a shortest route inside W to a last incidence. Suppose then \(f=ab\) is internal to W.

To impose the actual ends, use the following terminal graph. Restore u and a single sink t for y,z, with all their incidences to W. Every surviving component of W after deleting one W site has access to u or t. After deleting u or t, a,b can still reach the other since W is connected. Thus there are disjoint paths from a,b to u,t respectively in some order. All finite distances in this terminal graph after one deletion are subpower. Away from u,t the constituent distances are in W after that deletion, and a simple connection breaks into at most three such stretches. Consequently the small-union proof of the fixed-rank test gives these two paths at subpower cost. They avoid f since they use its ends separately. Join them by f and restore just the last real incidence, giving a genuine u-to-label path through f. This use of t asserts no dyadic-free property of the terminal graph.

Choose fixed minimum slot passages except on f. There are subpower many and each costs at most R. Every change on f preserves its last real label because the logical route is fixed. These lifted paths are private across the choices of different u since W is private, the prefixes of §3 are disjoint in C, and all slot interiors are private. This proves the price assertions of §1.

## 5. Repetition on individual rails

The surviving rail pieces, including single sites, number \(b\le q+|Y|\). Form the simple incidence graph between these b names and Y, using the offers of §4. It has fewer than \(6k(b+|Y|)\) edges. Otherwise a simple path of \(6k\) edges exists by pruning. Use its selected actual logical arms, connecting consecutive tips at each piece by an interval there. The path is simple since all pieces and labels on it are different, and the open arms miss them. Its length is at most \(6k(l+n^{o(1)})<J/2\), with l the old rail order. It has at least \(6k\) marked links, impossible by [the arbitrary-ends test](puncture_rigid.md#2-protecting-small-sets).

There is also a restriction **within** a rail piece carrying h different labels. In one orientation take the earliest repeated label, its two positions and their closed intervening interval. Continue after the interval, ignoring occurrences of all previously chosen labels. If \(6k\) such steps were possible, take the corresponding disjoint replacements through their different actual labels. The resulting single path has length at most \(l+12k n^{o(1)}<J/2\) and at least \(6k\) marks. Thus fewer steps occur. All but at most \(6k(h+1)\) arms there use the chosen list: in every skipped portion and the last suffix there is at most one occurrence per still unchosen label.

By the incidence bound the number lost in this last test over all pieces is
\[
                    O(k^2(b+|Y|))=o(m).
\]
Dropping every group of size below \(D^{c/2}\) costs at most \(6k b D^{c/2}=o(m)\). Dropping groups of size below their piece's order divided by \(k\ln(2n)\) loses at most \(6m/\ln(2n)\) other arms. This gives §1. In particular the mean occupancy estimate does not require a single y to have the high count on every piece.

[Checks](puncture_prices_check.py) and [receipt](puncture_prices_check.txt) cover the residual-label count, the two-terminal routing with a specified link and the flow estimate. The conclusion allows large variation of true slot maxima and does not force two uses of one label on a single cycle.
