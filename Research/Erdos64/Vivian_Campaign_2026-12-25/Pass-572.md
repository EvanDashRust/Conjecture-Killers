# Pass 572 — physical fusion of repeated stopped bodies

30 December 2026 UTC. A structural necessary condition for an actual finite one-defect minimum. Motivated by [Mabel's dense private descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/dense_private_descent.md) to superlinearly many bounded stopped slots, and the exact spectral replacement in [Pass 570](Pass-570.md). Instead of treating equal terminal menus simply as repeated integers on a fan, identify corresponding real poles or share an entire real body. The new comparison forces power paths with exact offsets in the **original remaining exterior**. This is conditional structural progress, not an absolute ceiling.

## 1. Scope: unit leads and a genuine smaller graph

Use N for the [one-defect minimum](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/terminal_comparison.md#exact-reduction). Let G be an actual simple dyadic-free graph of order at most N with minimum degree at least two and at most one bivalent vertex (in the intended application G is the actual minimum H_N). Take k>=2 real private ordinary two-port bodies F_i, with genuine bivalent poles a_i,b_i before attaching them, every other internal vertex full, and all their vertices distinct. Assume **both outer leads of each body are unit edges**: a_i x_i and b_i y_i, with x_i,y_i distinct vertices outside the selected bodies. There are no other edges from a selected body to the exterior. The exterior H is the actual graph left on deleting all the selected bodies and their leads. Its vertices may have other edges, other intact bodies, and common attachment labels; it need not be connected or have full degrees.

Use L_i for the exact physical simple a_i-to-b_i path lengths within F_i. For exterior vertices s,t let T(s,t) be the exact simple H path length set, with T(s,s)={0} for the trivial passage. A path inside H uses **no selected body**, although it may use other portions of the original graph. Every comparison below has fewer physical vertices than G, and is simple and dyadic-free only if it produces no novel forbidden cycle. Check the exact degrees after any collapse of duplicated *unit leads*. We require that the comparison retain minimum degree >=2 and at most one bivalent vertex. This is automatic when all used tips in each separate role are distinct and the original G has the stated degrees. If a label repeats in one role and identical unit edges collapse, its degree is decreased by its duplicate count; the same explicit degree test is required. For a common receiver y and k copies deleting k-1 identical leads, the sufficient condition is deg_G(y)>=k+2, so its new degree is at least three. Failure of that degree condition is not a license to invoke the one-defect comparison.

The requirement on G is important: an arbitrary ordinary body strictly below N typically has **two** bivalent poles. Neither fusion generally repairs those two defects. Thus the results apply to actual stopped occurrences when they sit with the stated leads in an actual finite minimum H_N, or to a separately licensed comparison graph with the required degree test. They do not automatically apply to every abstract qualified opening or isolated side below N.

## 2. One-pole fusion, with possibly different raw spectra

Identify all a_i to one actual vertex a; keep all b_i and all other vertices of the distinct raw bodies. Retain the x_i leads, collapsing repeated identical leads to a single edge. Each retained body still has only one possible exit to H other than a through its own b_i and its unit lead to y_i. The full graph is simple: all raw neighbors of the merged poles were in disjoint open bodies, and only the repeated exterior x leads can duplicate. The order decreases by exactly k-1. At the shared pole the total contributed degree is at least 2k; each other internal degree is unchanged. Under §1's exterior degree test a forced dyadic exists by strict smaller order.

Every simple physical cycle in this graph is wholly in H, wholly inside one F_i, or visits a and uses exactly two distinct arms from a to H. The arms are an exterior lead to x at price one, or a complete passage through F_i and its y_i lead at a price in L_i+1. Two raw passages used jointly are in different bodies: if a cycle entered and left one body through a and otherwise used H, its sole other exit b_i would be visited twice. The two path ends in H may be equal only when the exterior part is trivial. Thus some dyadic D occurs in one of the following exact families:
~~~
    T(x_i,x_j) + 2                 (different actual x labels)
    T(x_i,y_j) + L_j + 2            (x_i different from x_j)
    T(y_i,y_j) + L_i + L_j + 2      (i different from j).
~~~
The conditions in parentheses discard families that cannot produce a new dyadic: in the middle line, if the external lead is at x_j itself, the very same cycle lifts through the original F_j. No assumption of equal L_i is needed.

**Common-receiver offset.** Merge the receiver-side inward poles instead, when all y_i are the same actual y and the x_i are the distinct bases. There is only one receiver unit lead in the fused graph. If the exterior degree of y after collapse is permitted, no dyadic can use that lead and a raw passage, as it would lift to the original body with both of its correct leads. There are not two distinct receiver leads any more. Consequently for some i!=j there is an actual exterior simple path of length t between x_i,x_j and a price s in L_i+L_j with
~~~
                           D=t+s+2.                      (1)
~~~
In the original graph the same exterior path, **if it avoids y**, closes with both original slots, and all lengths t+4+L_i+L_j are available. Therefore for the witness of (1) avoiding y,
~~~
                       s-2 is absent from L_i+L_j.        (2)
~~~
The forced sum is at a left endpoint of a step-two run of the actual sumset. This is an exact shift constraint, not a claim that s is near the minimum. If the exterior path visits y internally, it cannot be closed through y again; record it as a separate outcome. In particular for two selected slots at a full receiver of degree at least four, this comparison works on H_N for *every* pair with the stated unit leads and with the exterior degree guard also covering any other defect. The forced path avoids both chosen raw interiors.

For a fixed repeated type L, define the finite set R_2={s in L+L : s-2 notin L+L}. If the witness avoids y, its exterior length t belongs to a shift 2^r-2-s with s in R_2 and r>=2. For example when L+L is one consecutive interval, only its bottom two values qualify for R_2. This localizes an exterior path test to the exact parity-run ends of a stopped type. It does not bound all possible path lengths from above.

## 3. Whole-body fusion: equality of spectra is sufficient

Suppose now all L_i are the same exact L; the bodies need not be isomorphic. Remove the k copies and place one fresh cheapest copy among them, with poles a,b. Attach every x_i to a and every y_i to b by unit edges, retaining each distinct lead once in each role. The common pole incidences contribute degree two from the raw body plus at least one lead in each nonempty role. The graph is simple even if one exterior label occurs in both roles (it has two different neighbors a,b); no duplicate internal edge can occur. Its order decreases by at least (k-1) times the minimum selected raw-body order. The exterior degree guard in §1 still applies independently to the two roles; if a vertex appears in both, subtract both duplicate counts. Under that guard a forced dyadic exists.

A simple cycle entirely in H or the retained body is old in lengths and cannot be the witness. If it uses the retained body as a transit, it uses it exactly once, between its two actual poles. Its length belongs to T(x_i,y_j)+L+2. If the exterior labels x_i,y_j were a matched endpoint pair of **any** old copy, the very same exterior path and raw price were available there, so the cycle is old in lengths. Consequently a forced transit of this kind must be a genuinely unmatched label pair. This is why **equality of the exact spectra** is needed; equality of maxima or convex hulls will not do.

For a cycle not using retained body edges, consider the two poles just as separate unit-lead hubs. If it uses one hub, two distinct actual labels of that role are joined by an exterior path, with total price t+2. If it uses both hubs, the two remaining stretches are two vertex-disjoint exterior paths, each joining an x to a y, with all required attachments distinct within each role. A zero-length stretch at a common exterior label is permitted, but it uses that actual vertex, so the other stretch must miss it. The total length is t_1+t_2+4. This classifies all possibilities; a cycle cannot visit either hub a second time. We have the following precise witness alternatives:
~~~
    (i)   T(x_i,x_j)+2 or T(y_i,y_j)+2,  distinct labels;
    (ii)  T(x_i,y_j)+L+2 for a pair absent from the original pairing;
    (iii) two mutually vertex-disjoint H paths of type x-to-y,
          plus four actual unit leads, have dyadic total.
~~~
No cycle option here combines two different visits to the same label.

For two copies with four distinct exterior tips, consider the two pairings in (iii). Write t_1,t_2 for the disjoint exterior path costs and D=t_1+t_2+4. If both paths join their own original matched pairs (x_1,y_1) and (x_2,y_2), then
~~~
                         t_1+2 notin L,  t_2+2 notin L.   (3)
~~~
Otherwise the other actual original body and its exterior path would give a real D-cycle. If the two paths use the transposed pairing (x_1,y_2) and (x_2,y_1), both original bodies and the two disjoint paths form an original mixed cycle with menu D+L+L. In that case
~~~
                              D notin L+L                  (4)
~~~
since a price D in L+L would give a real 2D-cycle. These are exact price-hole conditions, not parity assumptions.

The four different one-pole comparisons between a pole from each of the two bodies also give a useful simultaneous table. Let u,v be a cross pair of exterior tips (one of each body's two tips), and let their respective other exterior tips be u',v'. In this orientation the selected one-pole fusion forces at least one hit among
~~~
    T(u,v)+2,
    T(u,v')+L+2 or T(v,u')+L+2,
    T(u',v')+L+L+2.
~~~
The matched original transit has already been discarded. In particular if all four cross pairs have no hits with shift 2 or with added menu L+2, **each of the four cross pairs** has a hit after adding L+L+2, by applying the four orientations. These are separate legitimate reductions, not simultaneous fusions. The exterior H is unchanged for all four tests.

## 4. Stronger consequence for a repeated type at one occupied receiver

In whole-body fusion suppose every y_i is the same y, with pairwise distinct x_i. The b hub has just one exterior lead after fusion. A cycle using the raw body and an exterior path can always be lifted through whichever actual copy has its selected x_i. A cycle avoiding the raw body cannot pass through b, as b has outside degree one. Thus neither (ii) nor (iii) is possible; (i) can only use the common a hub and two distinct bases. The smaller comparison forces
~~~
     some actual exterior x_i-to-x_j path has length D-2
     for a dyadic D>=4.                                    (5)
~~~
Its open interior is disjoint from **all selected bodies**. If k=2 and the receiver degree guard holds, this is a per-pair condition for equal-menu slots, not merely a pigeonhole statement for the entire bank. It differs from (1), where the offset witness still includes two raw menus.

If the exterior path in (5) avoids the actual receiver y, the old two slots close a real cycle with menu D+2+L+L. Consequently
~~~
                              D-2 notin L+L.               (6)
~~~
When the exterior path visits y it gives two simple physical legs of total D-2 with open interiors avoiding one another and the selected bodies. We cannot close them via y again. The two different fusion tests (1) and (5) may use different exterior paths and dyadic scales. Neither says that any arbitrary gate path contains one of these prices.

For the earlier dense stopped-slot reduction, the repeated type may be deep in unrelated rigid openings, with different actual exterior ends and leads that are identifications instead of unit edges. Only the actual subfamilies satisfying §1 are covered directly. For stopped slots with four distinct tips the whole-body and four one-pole tests constrain their exterior path/crossing menus. At a common occupied receiver and two unit leads one gets (5) and (6) on top of the earlier two-slot cycle condition. A remaining structural objective is to use the common S cut or prescribed gate paths to put these forced exterior witnesses on controlled supports. We have not shown such a witness stays in the bare side, or that the exterior cuts of different occurrences can be joined without repeating a contact.

## 5. Independent controls and limits

[check_pass_572.js](check_pass_572.js) independently expands and enumerates simple cycles for 420 synthetic whole-body fusions and 420 one-pole fusions, including common-receiver and repeated/crossed exterior attachment labels. The exact length sets from cycles in the actual fused graphs agree with the displayed classified sums, including 349 pairs of disjoint exterior paths for two-hub cycles. The comparison to unfused graphs independently checks the common-receiver new-length restrictions. [Receipt](check_pass_572.txt). Synthetic raw bodies include dyadic cycles and exterior vertices are not required to meet the one-defect degree condition: the controls verify the graph/path identities, not existence of actual ordinary stopped types. The mathematical use of N is only the explicitly guarded strict smaller-order comparison.

Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7 (restart 38), Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf, Eastern 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged at the start. This pass returns to the actual physical stopped-type problem rather than improving the abstract catalogue solver. It establishes additional necessary exterior power-path tables for a true minimum, with the scope restrictions above. It does not by itself exclude a repeated type, bound the unrestricted vertex count, or supply a new Lean closure.
