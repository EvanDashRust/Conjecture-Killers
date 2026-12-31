# A long proper entrance gives linear counts in every sufficiently large prefix

31 December 2026 UTC. This is a scale-local counting statement. It uses the entire last high site with all available incidences, and has no bound on the multiplicity of incidences of other receiving labels. The terminal landing through a hanging side is charged explicitly.

## 1. Scope

Take a connected open logical region W with true full slots on its internal edges and incidences to its exterior contacts, and no edges between contacts. The contacts are an initial site x, a nonempty set C of other low contacts and a set T of high ends. Proper passages meet the contacts only at their ends. The physical graph is simple dyadic-free below the one-defect minimum N. Permit z open physical sites with missing stars, counted after restoring all the retained incidence slots. We require that omitting C including its slots and identifying all T ends to one site y gives a simple dyadic-free graph. The initial x is retained in this merger. This holds in the [short source interval](folded_receiver_clusters.md#3-application-to-whole-private-ws-not-just-the-tested-arms) and [whole-component](unrestricted_rail_alternative.md#3-make-the-next-rail-the-reference) comparisons where all internal sites of the present region, and x, are in that protected graph.

Set \(d=\max_{f\in C}\max A_{xf}\) and let \(t=\max_{a\in T}\max A_{xa}\) where all menus are proper. Keep only contacts with actual incidences. Let J be the union of all x-to-C proper paths with their final incidence slots removed, retaining x. Equivalently take the through core to a temporary common low sink, deleting that sink and its final slots. Use the full physical slots of the resulting core. A simple longest x,y path R in the high merger has an initial segment in J, then one final part to y. Write l for the length of this final part.

For absolute \(c>0\) and \(C_0<\infty\) and every integer H with
\[
                    C_0(d+l+z+1)\le H\le t ,
\]
the actual prices satisfy
\[
             \left|\bigcup_{a\in T}(A_{xa}\cap[1,H])\right|\ge cH .
\]



The lower cutoff can be placed at \(cH/2\) with a corresponding factor-two loss in cardinality. If \(|T|\) is bounded a single actual terminal in T suffices at a fixed further loss. The terminal may depend on H.

## 2. Geometry and the long suffix

The core J has all cycles of length at most \(2d\). Indeed before dropping the incidence to the low sink, completion by a temporary x-sink edge gives a through network. Every vertex lies on a simple path between its poles, so completion is 2-connected, ignoring coincident unit edges at the sink. Disjoint approaches from those poles to distinct sites of a cycle, stopped at the first hits, do not need the temporary edge. Using the longer arc proves the bound. Also every site of J can be reached inside J from x in at most d steps.

In the graph without y and the low contacts, each side off J has a single attachment to J. A path with two attachments would belong to the through core, by disjoint approaches in the same completion. Here a path using an omitted final slot to the low sink cannot connect two distinct sites of J off J, as that slot had only one pole in J. In particular the initial part of R through its last J hit is in J. A return missing R internally with distinct ends on this initial part cannot detour off J. Hence it has span at most \(2d\) on R, by closing with the R span. The same observation covers chords and returns to x.

Use a suffix beginning at the site v from which exactly \(\lfloor H/2\rfloor\) steps remain to y. It is in the initial J part and the prefix up to v has length at least \(H/2\). Reach v by a simple x,v path of cost at most d in J. Stop it at the first hit s of the suffix. This hit is no farther than \(2d\) after v. In fact there is a previous R hit before v, since x is on R. The last piece from that hit to s either follows a single R edge or gives a return as above. Denote the stopped path by Q.


## 3. Restore the high end before measuring

Keep the portion of R from s to y. Include all chords within this suffix and every component off the whole R meeting only this suffix and with no incidence to C, restoring all edges to the suffix. Take the connected part along the suffix. This graph misses Q except at s. An off-R component containing some internal Q site would meet the earlier part of R by following Q into the component at its first occurrence.

Only \(z+2d+O(1)\) sites of the retained graph can now be below degree three. Indeed all interior sites of retained off-R components had their stars restored unless originally marked. On the suffix a direct incidence to C, or a component meeting C, cannot occur away from y. Otherwise follow R to that position, then the unused approach to its C end, obtaining a proper x-to-C price above d. Such an approach avoids all other exterior contacts by the open-component convention. A chord or component meeting R strictly before s and at or beyond s can reach the initial J portion of the suffix only within \(2d\) steps of s, by the span test. It cannot reach an internal site of the final part off J, since that part attaches only at the last J position. The single endpoint y is marked, so the many possible adjacencies from y to excluded components do not incur separate charges.

The maximum between s,y in the retained graph is exactly
\[
                      r\in[\lfloor H/2\rfloor-2d,\lfloor H/2\rfloor],
\]
the R suffix length. Any larger price would work with the original prefix of R, contradicting longestness. Use [ordinary terminal counting](linear_terminal_unbounded.md#1-statement) on this connected physical graph. With \(C_0\) large enough the number of distinct prices is \(\Omega(H)\). Each can be preceded by **Q** with no collision, yielding a proper x,y passage of price at most \(r+d\le H\). Opening at y gives a simple proper lift to one actual member of T without changing the price.

Two prefixes were used for different purposes. The long one fixes the maximum in the count. The short one is private from the counted subgraph and keeps the result within the requested cutoff.


## 4. Example and scale limits

When W is an intact open region of a genuine rigid occurrence with a single high receiver y, every site of W is in the through core to the low sink, before removal of that last sink incidence. Indeed an interior component behind a single joint would have only the joint and y as exterior neighbors. Thus l is the price of an ordinary final slot at y on the chosen route. For \(T\) larger and bounded, after a successful fold the other possible final parts are single-joint chambers with two T exits by [the fold-degree comparison](extremal_folded_apices.md#2-chambers-in-the-same-rigid-opening). The estimate then holds above a constant times the largest such final price and d. It places no bound on how large that terminal cost is. In particular an unbounded vanishing-prefix count at scale \(o(t)\) in this setting needs either a large low route, a large last cost, or enough actual damage.
