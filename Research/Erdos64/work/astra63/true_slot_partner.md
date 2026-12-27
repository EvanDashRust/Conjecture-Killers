# A quantitative partner for a specified exit of a successful side

This adapts the partner step of [physical intervals](physical_intervals.md) to the fixed true-slot hypotheses of [nested success](nested_success.md) and the price theorem [paired gap rate](paired_gap_rate.md). It is conditional on those written inputs. No route control inside a smaller folded body is assumed. All graph comparisons are made in the same growing-order regime.

## The actual path and records

Let X be the opened simple logical skeleton after the two omissions of [nested success](nested_success.md). Use its original 3-connected host and the complete private physical slots at fixed \(J_0,\delta_0\). Write \(L_0=J_0(1+1/\delta_0)\). The expansion is simple, dyadic-free and below the one-defect minimum. Use a **fixed-end longest physical path** P, obtained by opening a longest projecting cycle at a least-price slot. Let m count physical path sites and A its logical sites. In this note all bins and spans measure actual physical edges on P. Every complete slot on P is used at maximum. No additive weight or bonus is used.

Use the growing regime with m tending to infinity. Take a set C of \(o(m)\) logical sites containing all ends of the omitted edges. Use private records from distinct \(a\in A-C\) to entries v through fixed simple approaches avoiding C and otherwise off P. Each has a connected logical side off P and C, attached only at v and C with all its original stars retained. Its contacts to C come from the open side, never from v. Require that folding the C ends to one fresh vertex is simple and dyadic-free. Every record and all its options are disjoint from the others off C. An approach meets its own side only at v. We require both of its actual exit labels on P for the location counts, but only the specified one for the price comparison. An entry v on P must be the source itself with trivial access.

There are exactly two label slots to distinct labels by host connectivity and the one-defect test, pruning v if a leaf. There are at most two physical incidences at v. For a chosen label z let \(U_z\) retain the whole side except for the other exit slot and its exterior end. Its terminals are v and z. Write b,d for its largest and smallest actual terminal prices, f for the cost of the fixed approach and D for the dyadic floor of \(f+b\). We assume \(D\to\infty\) and \(f\le D^{1-\epsilon}\) for fixed \(\epsilon>0\). In particular the approach uses at most that many logical steps. A record with many possible accesses fixes one for this comparison.


## The terminal subgraph includes both leads

The shape check of [weighted failed descent](weighted_failed_descent.md) uses only the logical star assumption. A nonbridge initial block has no child. A child at w would have to use both labels, so the other sites of the block would be trapped behind v,w in the host. At an initial bridge the far end u can have at most one child. If there is one, it uses both labels, so a second bridge would leave u of logical degree two. Thus there is a central nonbridge block B with entry u, possibly after one full leading logical bridge, or just one leading bridge and a single site u with two exits. In the nonbridge case the two inward exit sites are different from u and each other. Otherwise at most two vertices separate the remaining open sites. The check uses distinct old labels and the many outside sites of the growing system.

Let c be the circumference of the **physical expansion of the central block**, and set \(c=1\) in the single-site case. The expansion is 2-connected by the slot-chain description. A deletion within one slot leaves its remaining parts attached to its ends, and the ends connect around that slot. After a logical-site deletion each incident slot stays attached to its other end. For the entry-to-exit maximum within that central block, two disjoint links to a longest cycle give at least \(c/2\) and the vine bound gives \(O(c^2)\). For a singleton the internal price is zero.

Both actual exit-slot maxima are \(O_{J_0,\delta_0}(c+1)\). Indeed in the successful fold join their two bases by a short central path of length at most c. In the singleton case use the common site. The two exit choices and this path give independent cycle prices. If a slot maximum is large, its given interval contributes excess at least \(\delta_0\) times that maximum. A small maximum costs at most \(J_0\). Together with the fixed central path these bound the sum of maxima, since otherwise a dyadic occurs. In the singleton case simplicity of the successful fold forbids a duplicate direct edge, so these are still cycles of length at least three.

If t is the maximum of the optional leading bridge slot, or zero in its absence, either exit maximum therefore satisfies
\[
       b\gtrsim t+c,\qquad b=O(t+c^2).
\]
In particular each exit maximum is at least a constant times the square root of the larger one. A large t is counted in **both** maxima. It is not made into an unpaid access.


Use \(U_z\) including the full optional leading bridge and the **entire specified final slot**. It has at most a constant number of logical sites with lost host incidence, among the terminals and the inward site of the omitted exit. Its physical expansion has a bounded number of sites below degree three as well. Any simple logical circuit in \(U_z\) has maximum price \(O(D)\), since it is in the central block. All actual v,z prices add independently through the series pieces. With a nonbridge center the pair inside that center has at most one extra bivalent and therefore a unit change by [spare unit](spare_unit.md). A nonbare lead or exit also gives a unit change. In particular the whole spectrum has difference gcd one for growing D.

By [damaged margin](damaged_margin.md) the full connected physical graph \(U_z\), including the possible leaf ends, has
\[
                    b-2d\ge \eta b-O(1)
\]
for some fixed \(\eta>0\). Alternatively apply that estimate inside the center and the true-slot margin separately on the two single slots. In particular \(f+b-2(f+d)\ge\eta D/2\) eventually. This is a uniform margin, before any conclusion about the smallness of the actual minimum.

## Partners and price gaps

Partition P into bins of width \(D/J\) with J a sufficiently large fixed power of two, at least 128 and large relative to \(1/\eta\). Write \(L=\log_2(2D)\). The source and target bins differ by fixed-end longestness. The number of ordered pairs of bins occupied at this scale is \(O(mL/D)\).

Indeed use one representative per undirected bin pair. A simple circuit of k bins lifts to k independent physical arms and short turns on P, including a zero turn when the contacts agree. The slots on the arms are private and the bin intervals miss their interiors. The translated arm widths are at most \(2D\); [logarithmic amplification](logarithmic_amplification.md) applied to the **physical** \(U_z\)'s gives an integer interval with total endpoint loss \(O(DL)\). The fixed approaches translate it. The combined excess before that loss is at least \(k(\eta D/2-D/J)\). Thus all circuits have \(O(L)\) edges. The longest-path endpoint bound in each subgraph gives degeneracy \(O(L)\), proving the claim since \(D<m\).


Subdivide each bin into subintervals of at most \(D^{9/10}\) consecutive sites, up to integer rounding. Omit records alone in their ordered pair of refined bins, at cost \(O(m L D^{-4/5})\). Give each remaining record any partner in that pair. The following comparison is **separate for each pair**.

Retain just the two \(U_z\)'s, the two logical access paths and the two P segments between the corresponding tips, the target segment being trivial for a repeated actual label. Keep **every slot on each of these logical subgraphs whole**. Call this logical ambient graph \(X'\). It is a subgraph in the original host. Its expansion is simple and dyadic-free. The unchanged \(U_z\) has a genuine outside v,z return in \(X'\), using the reversed access, source segment, partner access and arm, and target segment. The arms meet only at a possible common target. The source and target segments lie in separate bins and have logical endpoints. Other label edges of the original records are not retained.

The marked-site cost of \(X'\) is \(O(D^{9/10}+D^{1-\epsilon})\), including the accesses and both segments. There is no charge for every incidence of the two missing or repeated labels. The circuit bound in \(X'\) is \(O(D)\) for the **maximum lift** of every simple logical circuit. For a circuit inside one \(U_z\) this was checked above. In a crossing circuit a passage through each \(U_z\) uses only its two terminals and has logical length at most \(2D\). With the two prescribed accesses and the short P segments the circuit has \(O(D)\) logical steps. The true-slot circuit mean \(L_0\) gives the required bound. In particular, even if a prescribed access used a low-priced realization of one slot, the comparison did not discard its other realizations.

Apply [paired gap rate](paired_gap_rate.md) with \(W=U_z\), \(X=X'\), no further deletion, scale \(B=C D\) and any fixed damage exponent below \(\min(\epsilon,1/10)\). The ordinary price gaps from zero are \(O(D^{1-\xi})\) for a fixed \(\xi>0\); decrease it below \(\epsilon\) to include the actual fixed access in the first-price bound. Uniformity follows by taking a failing sequence of individual records and partners if needed. No equality of the two labels, no parity-gap theorem and no coverage of all orders by a numerical calculation is used.


## Transfer of the two target counts

For either prescribed exit z the other label has P span from a at least a constant times \(\sqrt D\) by the two maxima and longestness. To apply the short-arm extension at the main scale D, reach the main maximum from the other label by its exit slot followed, if necessary, by a central arc between the two exit sockets avoiding u. Stop at first hit. A common site needs no arc. This costs \(O(c+1)=O(D)\). The hit is internal, and following the two halves separately gives a-to-other-label and z-to-other-label prices of sum at least the main price and each \(O(D)\). Neither uses the third P tip internally. The single-site case uses u off P. The main passage has the unit menu proved above.

Consequently both counts of [adjacent weak](adjacent_weak.md) hold with this access and either prescribed label. In particular:
* A subfamily with multiplicity \(O(L^j)\) at each \(D,z\), j fixed, has \(o(m)\) records.
* The number of distinct quadruples (D, source bin, target bin, actual target z) over all records is \(o(m)\).

For the first count use the fixed-end check in [two path targets](two_path_targets.md). At D color the labels to separate the other label from the chosen private labels and partition in \(O(L^j)\) classes with z private. The coloring may be one common random coloring across D. The outer three-tip bound can have any fixed logarithmic exponent; the light and fine-bin errors are summable with the stated polynomial separation. The individual-site overlay charges \(O(|C|)\) only once through the union of the heavy bin labels, because a is globally private. For the second count select one representative per \(D,z\) first, then apply the overlapping-middle argument of [adjacent weak](adjacent_weak.md) to the ordered lists in each bin pair. Besides the first charge it costs \(O(mL/D)\) per scale by the bin bound above. The reversal and four-ear comparisons preserve the two fixed ends. At smaller fixed bins the light-pair bounds change only by constants. Equivalently split each original \(D/128\) bin into a bounded number of smaller bins for the second count.

The closing rule in [physical intervals](physical_intervals.md) now applies with the ordinary gaps just proved. The required parity is obtained from the bit of each minimum price and the two physical tip coordinates. All intervening adjustments are real paths, not complete subgraphs for another comparison. The partner graph is needed only for the price theorem and need not remain unused at the final closure.


## Scope controls

* A power saving at the original global scale M gives no bound of the form \(o(D/\log^c D)\) when \(D\ll M^{1-\xi}\). Even the two scales in a bare graph can differ without limit. Take bare cycles of lengths \(2^n+1\) and \(2^{n^2}+1\) sharing just one vertex, with a terminal arc on the smaller cycle. They are dyadic-free and the terminal arc has a return. This is only a scale control, with many degree losses. The partner construction supplies new damage and circuit estimates at the **same** smaller scale.
* Deleting one connected site does not justify counting only one missing star. In a wheel host take a rim of length \(16n+1\), leaving spokes only at \(0,16,\ldots,16(n-1)\). The remaining graph is dyadic-free: a two-spoke cycle has length 2 modulo 16 or is odd. Deleting the hub newly damages n previously full rim vertices. This is a control of incidence accounting, not a claimed sparse-damage obstruction at circumference scale.
* Adding the missing marker at a successful full two-pole is especially unsafe. If the new edge is simple, it repairs both bivalent ports, so the very one-defect comparison forces a dyadic in the enlarged graph. The proof never inserts it in the price ambient.
* Replacing a slot by one chosen traversal is valid in a final price calculation. That operation need not preserve the logical-host hypothesis or full stars of the physical interior for a new gap test. Conversely a full slot outside a terminal core is not cheap merely because some one chosen route across it is cheap. The inclusion of the two possible leads in \(U_z\) avoids requiring either conclusion.
