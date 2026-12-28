# Distinct high-degree targets survive cuts

Use the actual ordinary derivations and full smaller-order comparison of [the label argument](fixed_labels_no_ratio.md). The additional comparisons include folded bodies, so the weaker license for private descendants alone would not suffice. Let M be the largest logical circumference over the derivation. Work in an opened atom G attaining M, and take **any** logical cycle C of length M.

For a set S, delete S in the logical graph. Form the induced return core \(D_S\) on \(A_S=V(C)-S\), keeping those sites and all sites of simple paths between different surviving sites. Degrees in the next display are measured **inside that core**. Write \(\lambda\) for maximum vertex-disjoint linkage, counting trivial paths if a site belongs to both sets. Ends are distinct, including on the target side.

## No relative gap bound

Fix \(\Delta\ge3\). Under the cited written inputs, for sufficiently large M, simultaneously for every S of size at most \(m=\lfloor M^{1/2000}\rfloor\),
\[
 \boxed{\quad
       \lambda_{D_S}\big(A_S,\{x:\deg_{D_S}x>\Delta\}\big)>m .
       \quad}                                                     \tag{1}
\]
This is a **noneffective** threshold assertion. A diagonal choice on a putative sequence with \(M\to\infty\) gives uniformly diverging actual logical degrees on the selected endpoints. The estimate is sublinear. It is independent of the rank of near-cycle vectors and does not follow just from a count of links to repeated endpoints.

Here is the tightening of the [growing-label theorem](growing_labels_no_ratio.md#consequence-at-the-largest-circumference) used in (1). Its contradiction only requires a fixed upper bound on degrees **in \(D_H\)** for the enlarged labels H that include the two incoming ends. There is no degree use outside this return core.

* Open components attached at a single site in that core are treated by the [full-arm test](fixed_labels_no_ratio.md#actual-terminal-arms). Their one-defect comparisons and the simple anchored-path projection use arbitrary degrees and the polynomial power count. Private paths and groups may be long. The only neighborhoods being padded around an exceptional site are in \(D_H\).
* Both separator arguments, the bounded patch supply, the marked vertex and line laws, and fixed-radius thinning are inside \(D_H\). The ladder counting uses disjointness and logical order, with no off-core ball estimate. The comparisons involving a physical menu of a retained edge use its genuine private realization.
* The final graph is a subgraph of that core with the missing C sites and edges restored. The restored C sites have only cycle incidences, and any old site gains at most two. The earlier bounded-degree comparison therefore still applies.

If (1) fails, take a minimum separator Y in \(D_S\), allowing either kind of endpoint in the separator, with \(|Y|\le m\) by vertex Menger. Put \(H=S\cup Y\cup\{s,t\}\) with s,t the incoming ends. Then \(|H|\le2M^{1/2000}+2\). Every site of \(D_H\) belongs to \(D_S-Y\) and can reach \(A_S-Y\) in that graph. This uses the actual surviving paths, including a trivial path at a surviving start. It cannot have degree above \(\Delta\) in \(D_S\), by the separator choice. Its degree in \(D_H\) is no larger. The strengthened growing-label contradiction proves (1). In particular the targets are also high in \(G-S\).

## A computable comparison under fixed relative gaps

Now add the fixed R hypothesis from [the finite folds](finite_apex_folds.md). For **any** opening G, of any degree, and **every** set U of its sites, let \(Y_\Delta=\{x:\deg_G x>\Delta\}\). Let
\[
               P_M=141+78\lceil\log_2 M\rceil .
\]
With A,k computed in the fold theorem, a direct consequence is
\[
  |U|\le A\Big(3+
        [1+2(P_M+\lceil\log_2 k\rceil)]\,\lambda_G(U,Y_\Delta)\Big).
                                                                    \tag{2}
\]
Indeed take a minimum separator H and keep it and every component of \(G-H\) meeting \(U-H\). The new graph contains U. All sites outside H have original logical degree at most \(\Delta\), because they reach U without H. All original stars away from H are retained. Mark also at most the two incoming ends. Restore every retained slot. This is a subgraph of the actual restoration, and its strictly smaller comparisons are available. Apply (1) and (2) of the fold theorem, using [absolute pricing](absolute_prices.md). Thus the numerator counts arbitrary starting sets, even with no packing or prescribed circumference.

A version on the return core itself is also effective. Fix S including the two incoming ends and let
\[
               \lambda=\lambda_{D_S}(A_S,\{x:\deg_{D_S}x>\Delta\}),
                 \qquad H=S\cup Y ,
\]
where Y is a minimum separator as above. Set \(e=|H|\le |S|+\lambda\), and compute K,L from [the one-apex round](apex_region_search.md#forward-use). Then
\[
 \begin{split}
 M\ \le\ & e+2(K+1)eP_M\\
         &+ L\big(3+2e+2eP_M+2\Delta(K+1)eP_M\big).                \tag{3}
 \end{split}
\]
For \(M-e<4\) this is automatic. Otherwise \(D_H\) has degree at most \(\Delta\) as above. Flag first and last vertices of each residual C path, or two different sites of an intact C. This costs at most \(2e+2\). Every set avoiding those flags but meeting the surviving cycle has at least two outside neighbors along that cycle, by the two distinct directions to the flags. Off the cycle use the return-core property.

Choose one real terminal arm at every lost incidence site of \(D_H\), flagging failures as in [the actual arm construction](fixed_labels_no_ratio.md#actual-terminal-arms). A failed test costs one private opening with endpoints in H, hence at most \(2eP_M\) failures by the fixed-power count. The same bound holds separately for a maximal disjoint family of violating paths on **at most K logical steps in the core** with two selected terminal arms. The count per price uses the original graph before any identification. The full passage is a simple logical path of at most \(M^2\) steps with genuine slot maxima at most \(2^{139}M^{76}\), so there are at most \(P_M\) possible powers even with the arms included. A same-label violation would already close a dyadic. The exponent 78 pays for the two additional powers of M in this path-length bound. For a failed group, a duplicate gives price two. Arm supports at distinct surviving sites are disjoint outside H. Ignore arms at the initially flagged sites when selecting the family.

Delete the core sites of those violating paths. A path on at most K steps uses at most \(K+1\) sites, giving a cost at most \(2(K+1)eP_M\). Mark all surviving neighbors of the deleted sites, at cost at most \(2\Delta(K+1)eP_M\). Now every short pair test holds, the two-neighbor condition is inherited and all unmarked nonterminals have full original stars. Apply [the local one-apex bound](apex_region_search.md#forward-use). Each component meets a mark by the two-neighbor test without a complement exception, or directly because an unmarked union off the rim cannot have zero boundary and the surviving rim directions must run into an endpoint flag or deletion. Adding back the costs proves (3), since at least \(M-e\) cycle sites belonged to the core.

The power count in (3) does not need a relative gap bound. Its use of the **computable L and K** does. The estimates in this note force genuinely distinct reachable targets. They do not supply a conflicting universal upper bound on their number.

## Checks and review

Read [the six-rung audit](six_rung_review.md), [the marked transfer audit](label_ceiling_review.md) and [the window and scale audit](growing_labels_review.md). These cover the analytic inputs to the return-core strengthening. The proof above spells out the additional Menger step.

Run the two finite controls from this directory with Python assertions enabled.

~~~sh
python -B check_six_rungs.py
python -B check_persistent_linkage.py
~~~

The [first control](check_six_rungs.py) and [receipt](check_six_rungs.txt) test interval arithmetic, rail trace simplicity, the power saving in the bin count and same-label splits. The [second](check_persistent_linkage.py) and [receipt](check_persistent_linkage.txt) compare cut enumeration with direct vertex-disjoint path packing, check every minimum separator in these finite cases and verify the retained-degree and star claims. They do not prove the asymptotics or the comparison inputs. No Lean proof is claimed.
