# Charging exposed sites and releasing previously blocked zero positions

2 January 2027 UTC. We localize the compact fan from [the two moving ends](expander_double_renewal.md) to a real subgraph with as many exposed vertices as its width, up to any fixed constant. An active charge can be a site that was itself used to block an earlier passage. At the moment that charge is made, the old site is released from the deletion list. The proof that it cannot be used again works backwards through the earlier passages. No count on the degree of an exposed vertex is assumed.

## 1. Input and statement

Take X as in [the physical comparison](timed_width.md#1-result), with the inputs of [the matching construction](expander_wired_support.md) and [the two-ended fan proof](expander_double_renewal.md). Use X for all numerical, ambient price and wave comparisons. Work in an arbitrary real subgraph G, allowing missing edges as well as missing vertices. Write
\[
           B_*=\{x\in V(G):\text{some X incidence at x is missing in G}\},
                       \qquad b=|B_*|.
\]
Suppose A consists of h terminals in G with \(h\ge n^\beta\), \(\beta>0\) fixed, and \(b\le C h\) for fixed C. Use \(L=\lceil\log_2(2h)\rceil\). Assume for every two disjoint subsets of A of size at least \(10^{-6}h\) that there are at least \(c h\) vertex-disjoint paths in G between them, of individual price at most d with \(d\le h^\omega\), \(0<\omega<1/2\), for a fixed \(c>0\).

For any fixed k at large n, **one true vertex of G** receives at least
\[
                             \boxed{\ \Omega_k(h/L^3)\ }         \tag{1}
\]
short activated arms in G, from different sites there, disjoint off the receiver even with all their alternatives. The paths have subpower price, and each has k independent unit changes in a bounded private network. The estimates allow constants depending on the fixed input parameters.
In particular under [the timed test inside a subgraph](timed_inside.md#1-a-linkage-in-any-physical-subgraph), the localized application where \(b=O(1+\operatorname{tw}(G))\) can keep both outcomes **in G**, as detailed in §7. There is no requirement \(b=o(h/L^3)\). The proof uses the matching hypothesis again after deleting small physical lists, not a width bound on an arbitrary cover by cells.

## 2. A stage and its possible charges

In a stage take any current forbidden set of \(o(h)\) sites of G. The balanced demand still gives at least \(ch/2\) paths avoiding it, by disjointness in each original answer. One can leave excluded names in A with zero matching incidences when using [the balanced test](expander_balanced_paths.md#1-statement). All isolated names disappear under [the endpoint pruning](expander_wired_support.md#1-a-connected-physical-graph-with-specified-paths). Thus the support U is a subgraph of G off the forbidden set, contains at least \(3h/4\) sites of A, and has intrinsic diameter \(O(d L^3)\) by the short endpoint lifts and the expansion of the endpoint graph. The induced closures of the construction may be taken **relative to G**. In particular U itself has the diameter bound even if many of its sites later drop out of a cleaned trial.

Use the [two-ended ranks](expander_double_renewal.md#1-the-short-support-and-the-changed-inequalities), with \(r=\lceil h^e\rceil\), \(\omega<e<1/2\). Run the stabilization on U in the full X. Write P for its fixed cleaned graph, B for the central block, Z for its explicit list in X, s for the stabilized divisor and \(g=s/\gcd(2,s)\). These symbols refer to the present stage. Recall
\[
          Z\cap P=\varnothing,\qquad |Z|=O(h/L^7),\qquad
                              g\longrightarrow\infty .            \tag{2}
\]
Here a bounded stabilized divisor on any subsequence is excluded by the [single-block wave](width_wave.md#3-a-bounded-private-change-cannot-be-reached) in X. Thus the divergence holds uniformly over stages that can be formed.

In each [preliminary optional trial](radial_terminal_fan.md#4-later-trials-and-actual-availability-of-the-arms) there is a matching of \(\gtrsim h/L^2\) current links on one cycle, after the prescribed occupancy discards, by [the linked-cycle count](expander_wired_fan.md#2-working-graphs-geometric-trials-and-terminal-counts). Retain just
\[
                            N_0=\lfloor c_1 h/L^2\rfloor
\]
of them, for a sufficiently small fixed \(c_1>0\) to be specified in §5. On each choose one whole old transit \(C_i\) as in the fan proof. These have mutually disjoint poles, since they are on disjoint portions of the same cycle. They are in different old links of B and have lengths \(\ell_i\le r+1\), positive multiples of g. Their zero positions are the multiples of g along the transit, including the poles. Every other position is nonzero.

Use the following [confinement rule](radial_terminal_fan.md#2-confinement-at-the-original-block). A path in X of cost at most \(20r\) from a nonzero position, avoiding Z and after its start avoiding \(C_i\), cannot meet B outside the open link of \(C_i\). This is the two-flank argument there: at a first forbidden B hit extend to an eligible ending pole if necessary, then compare the choices of the two starting flanks. The resulting costs are at most \(22r+2<rL^2\). The same comparison forbids a unit replacement in \(C_i\) by two short paths with the same ends avoiding Z and internally off \(C_i\), provided their B visits are confined to that link. In particular a visit through a bounded private network with open set off Z crossing \(C_i\) as in that proof is impossible.

Take \(R=\lceil C_k s_0\ln(2n)\rceil\), where \(s_0=n^{o(1)}\) bounds ambient generator lengths and \(C_k\) is large enough for the unit-service wave and the bounded changes. Thus \(R^2=o(r)\). Let F be the current forbidden set used in forming U. For each selected transit i let \(D_i\) be the subset of
\[
                          (B_*\cup F)-Z
\]
reachable by a G path of length at most R from a nonzero site of \(C_i\), missing Z and meeting the selected transits only at its start. Include length zero. Require no earlier hit of \(B_*\cup F\), counting the start if the path is nontrivial. All these are genuine accessible sites. The \(D_i\) are disjoint: for a common site join the two approaches, trim at a meeting and contradict confinement at one start. This definition counts the **first** hit even when a known path to another target is longer or would pass through it.

## 3. Internal service before reaching an exposure

In one trial call a position served if it has the [old fan arm](radial_terminal_fan.md#3-service-on-any-list-of-old-passages) to \(Z\cap V(G)\) at price at most R, with the whole chosen k-adjustable support in G. In particular the arm is from a nonzero site, avoids \(C_i\) and Z internally, and has the actual same end and bounded private open set across its alternatives. Merely having such an arm in X is insufficient.

There are fixed \(c_k'>0,C_k'>0\) such that for any sublist of transits each with fewer than \(c'_k\ell_i\) such served positions,
\[
               \sum_i\ell_i\ \le\
                       C'_k(1+|Z|+\sum_i|D_i|).                  \tag{3}
\]
Only the selected sublist is summed. Here are details of the extra stop in the service proof.
Write \(m_0=\sum_i\ell_i\). Seed with the transit edges in the sublist. Stop at every transit vertex, Z, and every reached member of \(B_*\cup F\). Block the zero positions, served sites, and exposed starts. Nonzero unserved starts in G off the exposure list have their full X stars. An exposed nonzero start was counted by the zero-length case in \(D_i\).

For each off-transit \(v\in\bigcup_i D_i\), consider all approaching paths in its definition. If there is just one possible starting vertex, block it. Otherwise use the [first common site](shared_anchor_portal.md#2-one-replacement-for-each-site-of-a-proposed-cut) \(c_v\) off the transits, common to every such route, with a fan to two different possible starts of cost through \(R(R+1)\). More explicitly, take a reference path and a path avoiding each of its avoidable vertices. Stop those paths at the first common site in order along the reference path. No site other than that common one hits all prefixes, so Menger gives the fan in the union. It is wholly in G and off Z and all transits internally. Both starting tips lie on the same original transit by confinement. Make \(c_v\) also a terminal of the wave.

No short approach from an allowed start to \(c_v\) with a private unit change off the stop list is possible. The fan and this approach first force the incoming start to lie on the same transit as the two fan tips, by confinement, trimming at a first meeting if necessary. Now [the fan splice](timed_linkage.md#4-converting-the-hitting-set-to-a-cut-for-the-local-wave) gives a genuine adjustable connection between two different original positions. Indeed if the joined fan path meets the private open set it traverses it from end to end. Otherwise use the portion of the incoming path between consecutive fan hits containing that traversal, or its prefix to a first fan hit and continue to a different tip. The two prices are at most \(4R^2\), and all B visits are confined by the rule of §2 from a nonzero tip. It is a forbidden unit replacement. The fan tips can have been blocked later, since their positions remain nonzero.

Use [the original mixed-turn wave](radial_terminal_fan.md#3-service-on-any-list-of-old-passages). At an unblocked start or ordinary reached site with a missing incidence, grow on an ambient short mixed cycle until a terminal or a first other visit on the witness of the old edge. When needed replace between the two visits. Every added edge thus has a witness from an allowed start to another terminal with open part missing all terminals, of cost at most the round count times \(s_0\). No extension starts at a missing-star site of G, since those have been blocked or stopped upon arrival. Thus every edge added is real in G. A first hit at an off-transit exposure outside Z lies in the \(D_i\) of its starting transit; a prior visit to the compulsory point was already a stop. A different selected transit cannot be reached by confinement.

By [frontier rank](expander_front_rank.md#1-lower-bound-for-any-edge-wave), at b' missing-star sites in the current physical wave the gain is at least
\[
               b'/4-O\left(1+m_0/g+c'_k m_0+
                                  |Z|+\sum_i|D_i|\right).
\]
The seed has at most \(m_0/g\) components. All ineligible reached sites are covered by the error, including the blocked starts, actual exposures and the additional fan terminals. Mark these sites, all original lows and the missing stars. Since the reached order is at least \(m_0\), for sufficiently small \(c'_k\), large \(C'_k\) and growing g, failure of (3) forces either the [bounded private test](finite_private.md#1-local-lemma) or multiplicative edge growth by a fixed fraction, using the hereditary edge count as before. Choose \(C_k\) for this number of rounds and final substitutions. The constants in the growth alternative do not depend on \(C_k\), since the additional stops were counted one per exposed site.

The bounded private open set meeting a transit would give its forbidden unit replacement. Otherwise any witnessing path using an open edge traverses the private set. An end on a transit is excluded, as is an end at the fan terminal by the splice just proved. An end at an exposure off Z would force its single blocked start or a previous compulsory terminal, including the possibility that the terminal itself is the exposure. At an end in Z all used sites and incidences are in G, with actual private choices inside the wave. This would serve a start chosen unserved. These contradictions prove (3).

## 4. Either a successful fan or a payment

Call a selected transit costly if
\[
                          |D_i|\ge \ell_i/(2 C'_k).
\]
At a trial with at least \(N_0/2\) costly transits, keep those transits as a record and end the stage, dropping all trial commitments. Write \(m_*=\sum\ell_i\) on this record. Then
\[
               m_*\ge g N_0/2,\qquad
                       \left|\bigcup_i D_i\right|\ge m_* /(2C'_k). \tag{4}
\]
No choices in distinct trials have been used simultaneously.

Otherwise discard the costly transits. By (3), among the remaining transits the sum of the lengths failing to have \(c'_k\ell_i\) served positions is \(O_k(1+|Z|)=o(N_0)\). Hence \(\Omega(N_0)\) different matching links are still available, each with its selected transit carrying a positive fraction of true internal arms to Z. Their availability at the held contacts, separation from earlier commitments and both sign choices are precisely as in [the fan proof §§4–5](radial_terminal_fan.md#4-later-trials-and-actual-availability-of-the-arms). The additional restriction on the arms only makes them paths in G. It does not require a provisional closure in G.

If the payment (4) is never encountered, use the [stopping and batch argument](radial_terminal_fan.md#5-a-logarithmic-number-of-labels) on this supply. At each trial its cardinality and served fractions have fixed positive lower bounds on the required scales. At the stop a list of \(O_k(\ln(2s))\) real labels receives arms at a positive fraction of the positions on each of \(\Omega(N_0)\) different disjoint old transits. All those arms are in G. A common end and one arm per contributing link prove (1). If no stop or payment occurs, the correction and closing proof gives a simple dyadic cycle in X. Thus in the absence of (1) every stage must end with (4).

## 5. Protecting the paid sites

For one record let Q consist of all zero positions on its retained transits. Thus
\[
                         |Q|\le 2m_*/g.
\]
For each of the selected old links mark its whole open part in B and its two poles, including the first removed groups at all these sites. They meet at most \(O(L^2)\) **active terminals** per link, by the two-round bound with (2) of [the working supports](expander_wired_support.md#2-losses-in-a-history). Before making these marks, at least \(3h/4-o(h)\) members of A are active in P. Choose \(c_1\) small enough in §2 that at least \(h/2\) members of A remain active and unmarked. Call this set S. Every member of S is on B off all selected closed links or can go to such a site within \(r+1\) edges, inside P off all selected transits. Indeed any first-round group has a unique attachment and the cleaning bounds its paths to that attachment.

For **every** \(v\in \bigcup_iD_i\) we have
\[
                     d_{G-(Q\cup Z)}(v,S)>5r .                 \tag{5}
\]
Take its stored approach of length at most R, free of Q and Z. If there were a path in the indicated deletion to S of price at most \(5r\), concatenate it with the stored approach and with the short access from S to B. This walk starts on the transit \(C_i\) at a nonzero position and ends on B outside the closed link of \(C_i\). Every subsequent visit to that transit still has a nonzero position since its zeros have been deleted. From the last such visit simplify the rest. This gives the forbidden connection in §2 within \(R+6r+1<20r\).

## 6. Releasing a barrier on a later payment

At first make the forbidden list empty. Permanently keep in this list every earlier Z intersected with G. Additionally keep **active** zero sites. At a paying stage take
\[
                      V_*=\left(\bigcup_i D_i\right)
                            -\left(\bigcup_{\rm earlier} Z\right).
\]
Each such v is either an active zero site or a site of \(B_*\). If active, retire that zero site and remove it from the active list. Otherwise record a payment to that site of \(B_*\). Save \(V_*,Q,Z,S\) with the record. Add the new \(Z\cap V(G)\) permanently and all the current Q as active zero sites. There is no need to remove members of the active list merely because they also become permanent. The estimate will charge Q in full.

Here is the precise non-reuse assertion. At any later stage with its own forbidden list F and support U, **no site of any previous saved \(V_*\)** can be reached in G from U by a path of length through R avoiding F, including length zero. In particular it cannot be paid again or used as a new zero position.

For the given later stage prove the assertion backwards through earlier records, newest first. Suppose such an approach reaches v for the record under consideration. The whole of U and the whole approach miss its Z and all its still active zero sites by the current exclusions. Any of its zero sites retired subsequently is itself in a later saved \(V_*\), so it too is missed by U and by every prefix of this approach, by the backward induction. Thus the whole of U and the approach miss **all** Q and Z for this record. U contains at least \(3h/4\) sites of A and therefore meets this record's S. Its diameter in its own edges is \(O(d L^3)=o(r)\). Together with the approach this contradicts (5). No length was added per generation. This proves the non-reuse assertion.

In applying this at successive stages, a previous payment never occurs at a current Q by the length-zero case. Nor can it occur at a new \(V_*\). A previous payment in the permanent list was removed when defining the new \(V_*\). Otherwise it cannot be an active zero, by the corresponding length-zero cases at all intervening stages. A path first reaching it in the new \(V_*\) would therefore miss F throughout. These statements also apply to earlier retirements. In particular each count made to a physical site in \(B_*\) is unambiguous even when a zero position is itself in that boundary.

Write \(\Pi\) for the number of distinct boundary payments **minus** the size of the active list. It is at most b. A retirement increases it by one, as does a new payment. Adding Q costs at most \(2m_*/g\). For the first \(\lceil L^2\rceil\) stages the total permanent list has order \(O(h/L^5)\), negligible against \(N_0\). By (2), (4) and the non-reuse result, every paying stage increases \(\Pi\) by at least \(m_* /(4C'_k)\) at large order.

For the budget induction it suffices to allow any stage starting with a forbidden list of size at most \(c h/4\); this still leaves the required \(ch/2\) paths. All estimates including \(g\to\infty\) are uniform on this larger class. As long as stages have been formed, the increases from initial value zero and \(\Pi\le b\) imply
\[
                    \sum_{\rm records}m_*\le4C'_k b=O(h).
\]
Consequently **all** Q insertions together have size at most \(\sum 2m_*/g=o(h)\). With the permanent lists this permits every next stage through the stated horizon. Yet \(\lceil L^2\rceil\) paying stages would have \(\sum m_*\gg h\) with a factor tending to infinity by \(m_*\ge gN_0/2\). This contradiction proves (1).

## 7. Local width consequence

Let \(w=1+\operatorname{tw}(G)\ge n^\beta\) for fixed \(\beta>0\), with \(b=O(w)\). At any fixed \(0<\lambda<1/2,\ 0<\tau<\lambda/3\), use [the two localized tests](timed_inside.md#3-a-width-witness-with-all-its-charges-internal), with their stated arithmetic and geometric inputs. The first alternative there already lies in G. In the other case **all** balanced demands on the same \(h\asymp w\) metric-bag terminals are feasible in G with the fixed positive fraction at price through \(w^\lambda\). Choose fixed \(\lambda<\omega<1/2\). Then \(d=w^\lambda\le h^\omega\) for sufficiently large order, so (1) gives \(\gtrsim w/\ln^3(2w)\) short activated arms **wholly in G**, including the common receiving site. There is no additional small-fraction assumption on b.

Thus, uniformly for any fixed \(b/w\) upper bound,
\[
                         w\le (1+\Delta(G))^6 n^{o(1)} .         \tag{6}
\]
Indeed a violation with a fixed power excess gives polynomial w and permits choosing \(\tau\) below \(1/6\) but above the forced degree exponent, as in [the two-ended comparison](expander_double_renewal.md#4-return-and-consequences). In particular (6) applies to a [nested physical child](nested_lower.md#1-physical-statement-and-the-returned-alternative) with \(b\le C\alpha(G)|G|\), since \(\alpha(G)|G|\le8w\) by the centroid test. This locates the high charges in each such child as a real graph. The proof does not require the children to be vertex-disjoint or their exterior sites to be different. A cell with small width or a high genuine star remains possible.
[Finite checks](expander_local_reuse_check.py) and [receipt](expander_local_reuse_check.txt) exercise release across nested cuts, permanent exceptions and the cumulative payment inequalities. The geometric wave, arm construction and stabilization are mathematical dependencies outside those finite ledger checks.
