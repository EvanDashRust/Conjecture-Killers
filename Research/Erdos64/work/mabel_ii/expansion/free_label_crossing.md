# A proper passage at twice the separation, with constant loss

2 January 2027 UTC. For a **free pair** of different boundary labels the logarithmic payment in [weighted crossing](../../astra63/weighted_crossing.md#application-to-proper-crossings) can be removed. The open part may be very large and the number of labels arbitrary. The price is that the pair, and even its bipartition, cannot be stipulated by this argument. We use the earlier finite site-deficit and arm-composition results with their computational dependencies.

## 1. The statement

Take a nonempty connected simple graph Z with a finite set L of at least two distinct exterior labels realized as actual sites. Include all the indicated incidence edges, at least one at each label, no edges between labels. Suppose this graph is simple, dyadic-free, and of order strictly below the numerical one-defect cutoff N. Write z for the number of sites of Z below degree three, counting their label edges. A proper path has two **different** labels as ends and nonempty open part entirely in Z. If D and P are the minimum and maximum lengths over all such paths, then
\[
                        \boxed{P\ge 2D-8-3z .}                  \tag{1}
\]
All prices in this proof concern a single actual passage at a time. In particular paths in a graph formed by coalescing labels are used only with their last edge restored to its actual preimage. A cycle using the artificial vertex need not lift.

## 2. A minimal set of labels, with room for one root

We can assume no internal site sees two labels. Otherwise \(D=2\) and the result holds. Set \(Z_0=z+1\). Among connected nonempty subgraphs of Z with any retained label incidences, require at least two different labels and at most \(Z_0\) low sites among the retained ordinary vertices, measured in this smaller test. Choose one with the **fewest different labels**, say k. The original instance qualifies. Every proper price in any such test is an original proper price. Its minimum is no less than D and its maximum no greater than P.

In the chosen test retain one label s as an ordinary end and merge all the other labels to t. The resulting graph F is simple by the one-neighbor assumption. Its deletion of t is physical and dyadic-free. Its deletion of s,t is connected. The order is below N. Its s,t paths give genuine proper prices. When k is two the graph itself is physical.

Here is the point of the extra allowance. Consider a one-sided branch leading from a root v in Z to t, with the open vertices in Z and no occurrence of s. Say it is mixed if the edges into t use at least two original labels. Suppose its ordinary part including v is connected. If mixed, it has **at least \(Z_0\) low sites off its two ends**. Otherwise restore the actual labels of the t-incidences and count v as one possible new low site. This gives an admissible smaller label test with at most \(Z_0\) losses using at most \(k-1\) different labels, a contradiction. A single-label branch is already dyadic-free by restoring that label. A one-edge arm always has one label.

## 3. The inductive estimate

For a connected two-terminal graph of minimum d and maximum b write \(E=2d-b\). For any **physical** connected subgraph in these comparisons with r low sites off its two ends, the [site-deficit bound](../../astra63/site_deficit.md) gives
\[
                               E\le2+3r .                      \tag{2}
\]
Indeed each nonterminal costs at most two units and each terminal at most one. The empty prefix has charge zero.

Prove \(E\le C=5+3Z_0\) for F and for the recursive one-sided arms below. For a recursive arm the start is a site in Z, s is absent, the only nonphysical vertex is t and every t-edge retains its original label. Each comparison has at most \(Z_0\) low sites off its two ends. Induct on order. If t uses just one label, (2) already suffices.

As in [the one-sided block proof](../../astra63/weighted_exit.md#logarithmic-cost-of-recursion), trim to the chain of blocks joining the ends. A newly deficient internal chain site requires a low vertex off the chain in its own hanging part. Otherwise restoring the one joint and pruning it in the leaf case would give a strictly smaller one-defect example. These parts avoid t since it is on the chain. Thus the number of low sites off the ends does not increase. Parts hanging at an end make no difference to this claim. All terminal paths are preserved.

Let J be the block incident with t in the trimmed chain and a its entrance. The prefix up to a misses t and is physical. Denote its internal low count by \(z_p\), and that of J off a,t by \(z_J\). We have \(z_p+z_J\le Z_0\). The prefix contributes at most \(2+3z_p\) to E, since the two path choices concatenate at a. If the edge at from a to t exists, the J contribution is at most one. This includes a final bridge.

If \(J-\{a,t\}\) is disconnected, choose a side with at most \(\lfloor Z_0/2\rfloor\) interior low sites, keeping a,t and all incidences into this side. Every side supplies a path, and stays connected to a after removing t, by 2-connectivity of J. All interior degrees are inherited. Here a is a site in Z. Indeed the only other possibility is the initial comparison with \(a=s\). In that case J contains both terminals of F, and removing the two terminals from J leaves it connected: the paths connecting remaining sites in the connected \(F-\{s,t\}\) cannot use a part attached at one joint of J. Thus §2 applies to the chosen side. It uses a single label since \(\lfloor Z_0/2\rfloor<Z_0\). By (2) its charge is at most \(2+3z_J\). The minimum in all of J is no larger, and the maximum no smaller. This gives at most \(4+3Z_0\) including the prefix.

It remains that J is nonbridge, has no edge between its terminals, and its deletion of a,t is connected. At zero weights use exactly [the one-sided composition inequality (2)](../../astra63/weighted_exit.md#the-composition-estimate), **before** its logarithmic induction. It applies because \(J-t\) is dyadic-free, J is simple and every graph order under comparison is strictly below N. With j ranging over the t-arms put \(c_j=(E_j-1)_+\). For two different arms i,j maximizing \(c_i+c_j\) the estimate gives
\[
                  E_J\le2+3z_0+(c_i+c_j)/2,                  \tag{3}
\]
where \(z_0\) counts low sites off a,t outside all t-arm interiors. Each arm has a real root in Z. Its ordinary part stays connected after deleting t, by the [arm construction](../../astra63/core_detour.md#core-and-arms): start with a single incidence and bundle connected pieces and their arms at a physical root. Open sites retain all their J incidences, the open parts are disjoint and a is not in any t-arm. Writing \(z_i,z_j\) for the internal low counts,
\[
                      z_p+z_0+z_i+z_j\le Z_0 .                  \tag{4}
\]

If both are single-label arms, (2) gives \(c_i+c_j\le2+3(z_i+z_j)\). Equations (3)–(4) and the prefix give \(E\le5+3Z_0\). If one arm is mixed, it must cost at least \(Z_0\) interior losses by §2. Thus **only one** can be mixed, and the prefix, \(z_0\) and the other arm's internal loss all cost zero in (4). The other arm has \(c_j\le1\). The mixed arm is a strict smaller-order instance of the one-sided induction, giving \(c_i\le C-1\). Consequently
\[
                             E\le 4+C/2\le C
\]
since \(Z_0\ge1\). This proves the induction. Every comparison in a mixed arm is about paths to its folded final site, with no need to treat F as dyadic-free. In the initial graph \(d\ge D\) and \(b\le P\), so \(5+3Z_0=8+3z\) proves (1).

The arm observation used **all** labels as initially available choices for the desired two ends. The proof cannot require all paths counted in (1) to start at one predetermined label, since the minimum-label choice in §2 might discard it.

## 4. A low predecessor in a terminal receiver

Let X be simple, 2-connected and dyadic-free of order strictly below N with distinct terminals s,t, and at most e low sites other than the two terminals. Suppose a,b are consecutive attained simple terminal lengths, \(b\ge3a+2\), and \(P_X\) the maximum. Let F be the union of all terminal paths of price at most a. At least one site does not belong to F by the [middle-site argument](gap_direction.md#1-finite-statement). Every open component Z off F has at least two actual labels in F. Keep the edges of Z and all incidences to these labels. It passes the hypotheses of (1) with \(z\le e\).

For each pair u,v of different labels there are disjoint approaches to s,t, in some pairing, lying in F and costing **at most a together**. Indeed if one low path contains both, take its end segments. Otherwise take one witness path per label. From each label send half a unit in each direction on its witnessing path to the two terminals. Each ordinary site carries at most one unit since each of the two simple paths carries at most half there except at its source, and neither source is on the other path. Both terminal loads are one. The sum of edge costs at unit lengths is at most a. Integral minimum-cost flow in the vertex-split graph with unit gates therefore gives two disjoint paths of total cost at most a. This is a choice for one pair, not a simultaneous routing among all labels.

A proper passage through Z extended by these two approaches uses an edge outside F. Its total price is at least b, so its cost within Z with the two incidence edges is at least \(b-a\). A longest such passage can likewise be extended, and (1) gives the finite estimate
\[
                 \boxed{P_X\ge 2(b-a)-8-3e,\qquad
                        P_X-b\ge b-2a-8-3e.}                    \tag{5}
\]
This works **for each** open component and imposes no bound on its number of contacts. The first inequality for \(P_X\) holds also whenever such a component exists without the condition \(b\ge3a+2\). In particular at a vanishing relative predecessor \(a=o(b)\) the entire remaining tail is at least \(b-o(b)\). The passage used in (1) may come from a different pair of labels than the one attaining the shortest price.
