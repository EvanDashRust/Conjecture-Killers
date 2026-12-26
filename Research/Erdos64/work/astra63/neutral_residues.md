# Two changes that need only be nonzero modulo three or four

Use the [nearly neutral ranks](neutral_extra.md#statement) with the same packing and order assumptions, the same shortfall \(3P/L^{1000}\), \(L=\log_2(2P)\), and the same large modules with access from either end. Suppose the main change f is **three or four**. Name the tips x,w, either one as x. In place of the extra run require just two prices \(b_i,b_i'\) from x to d with
\[
       0<b_i<b_i'\le C P,\qquad b_i'-b_i\not\equiv0\pmod f
\]
for a fixed C. There is no bound on the absolute difference other than the price cap. The site d can be w itself. Otherwise d sites are separate from all main tips. The same upper bound of fewer than \(m/L^7\) records eventually holds.

Allow also the following convention for an extra endpoint outside A. Append one fixed reference path from that endpoint to a site d of A private to that endpoint. Count the reference in the price cap. Require the reference supports disjoint from each other and from all other parts used, except for their own prescribed joins. Thus all extended arms to the same such d have an identical final part. Apart from sharing this part they are private as before. They are allowed to meet the packing only at x,d. We will always drop a doubled reference when two arms through that endpoint are paired directly.

This is a written extension with the same dependencies as [the extra-run test](neutral_extra.md).

## A grid in a fixed residue

On a matched ladder orient x before w, reversing the path if necessary. Use the same connector parameters as [the bounded-gap argument](neutral_extra.md#a-connector-with-bounded-gaps), namely \(r=\lfloor P/L^{80}\rfloor\), \(H=\lceil P^2/L^{90}\rceil\). Thin first to common residues modulo f of both tip coordinates and of the lower main price. The gain at the lower choices of any consecutive pair is then a constant modulo f by [the mixed span identity](neutral_weave.md#an-interval-on-one-parity). The same holds on the opposite rail.

Use the previous construction with the number of initially switched pairs, the number v in the moving selection and the number of later additional pairs all multiples of f. This requires rounding the first two counts by at most f and using the later pairs in batches of f. The initial grid still has width at least half the previous width for large P. Keep the same grid for every moving selection. The baselines remain in one residue, the moving jumps remain \(o(uf)\) or at most \(u/10\) with u the number of initial switched rungs, and the width after movement is \(\gg P\). The later jumps are \(O(fP)\). Thus the connector covers every price of the **straight rail residue** modulo f from H to \(C_* H\) for any fixed \(C_*>1\). One can take \(8r\) intervening rungs **after** thinning, which is all we use.

Use two extra arms from distinct records. Thin in advance so the positive differences are equal modulo f and the bits \(b_i+x_i+d_i\) agree. Coordinates are local to each path, in consistent directions. For f four only the bit is needed of the coordinates at a possible external d. The bits are unchanged by reversing the sign of all coordinates, using signed coordinates without changing origin. Two choices on each arm give increments
\[
                    0,\quad \Delta_i,\quad \Delta_i+\Delta_j ,
                    \qquad \Delta_i=b_i'-b_i .
\]
For f three these cover every residue. For f four they cover zero and two, preserving the baseline parity on the choices we need. All additional prices are \(O(P)=o(H)\). Consequently a connector plus the two arms and any \(O(P)\) fixed lengths covers \([2H,(C_*-1)H]\) in all residues for three, or in the combined baseline parity for four. This is an addition of independent alternatives at different ranks. It works even when the two changes differ greatly in magnitude.

## Local arms and the two comparison ends

Suppose a violation. Use exactly the matching of bins and the three cases of [the extra-run proof](neutral_extra.md#preparing-the-lists-and-the-two-expensive-ends), now starting from **x** as the active rail. In case 1 the extra destination lies in the opposite w bin. In case 2 it lies within \(T=P/L^{35}\) of x on one path and outside the opposite bin. Case 3 is the remainder. The colorings and extra residue thinnings cost fixed factors. In particular the bounds \(m/L^8\) before power grouping and \(m/L^{12}\) in the two local cases after grouping hold for large P. All comparisons use different record supports. A comparison of a main rung with a different extra arm needs just the one reference of the latter, if any.

In cases 1 and 2 use the cap comparison at the two extreme ranks j,k of each group of \(\lfloor P/L^{22}\rfloor\) ranks. As there, first thin to a common power Q and also a common bit of \(t_i-e_i+x_i\), where \(Q-t_i\) is the chosen module price, \(5H\le t_i\le C_0 H\), and \(e_i\) is the access cost from x. Both end accesses will start on X. Thus the required connector price
\[
                         t_j+t_k-e_j-e_k
\]
has the straight X parity and lies between \(2H\) and \(2C_0H\). Use \(C_*>2C_0+2\).

Take the two correction ranks i,h at one third and two thirds of the group, rounding to nearest. Use the first quarter strictly after j for the variable pairs of the X connector.

* In case 1 the d of either correction is strictly between the adjacent w tips in the retained group. This is automatic when d is the record's w. Otherwise compare with the two neighboring main rungs by reversal. The two d sites are distinct. Use the connector from \(x_j\) to \(x_i\), the extra path to \(d_i\), the opposite rail to \(d_h\), the other extra path back to \(x_h\), and the straight X turn to \(x_k\). The opposite rail turn misses all those used by the connector. At the baseline prices the parity change from the original X segment is the sum modulo two of the two identical bits \(b+x+d\), hence zero.
* In case 2 the intervals between each correcting x and its d are disjoint, internal to this group and clear of the first quarter because \(T=o(P/L^{22})\). Use the connector to the earlier site of the first such interval, use the extra route in each interval in the appropriate direction and the straight X parts in the remaining gaps. Again the d's are distinct and the same bit sum proves the required parity.

Thus in either case the two references, if present, are different. The grid calculation gives the exact required connector price, hence \(2Q\) between different module labels. The \(O(m/P)\) label count and projection contradict the group count as in the earlier proof.

## Remote arms

In case 3 leave the opposite w bins whole and split the other bins to \(T/4\) sites as in [the different-bin construction](neutral_extra.md#a-correction-in-a-different-bin). Color to separate the extra destinations from the two work bins of each retained record, using the x subbin as one work bin. There are again at least \(mL^{55}/P\) disjoint groups of \(\lfloor P/L^{65}\rfloor\) ranks, versus \(O(mL^{35}/P)\) bins. A group can use its two extreme x sites with their extra arms and the X connector between, making an edge between the associated d bins. A cycle of these edges, allowing loops and parallel edges, is closed by the turns within the d bins.

There is one additional check for a shared reference. Each d bin on a cycle is visited once. If the two sites in it are the same d and there is a reference, join the extra arms at their off-A endpoint, omitting the doubled reference and zero turn. This gives a simple connection independent of the chosen prices of the two arms. Its cost correction is twice the fixed reference length, hence even. No other occurrence on the cycle can use that reference. Otherwise use the original physical turn including the necessary references. The full cycle is simple in each case.

For f four, each group before these omissions supplies every price of the parity \(d_j+d_k\) between \(2H\) and \(6H\), using \(C_*=8\) and writing j,k for its extreme ranks. This follows from the bits of the two arms and the straight X parity. The d turns cancel the sum of these parities, also when some references were omitted. The entire cycle therefore supplies every even price in an interval of ratio greater than two, since all turns and corrections cost \(O(P)\) per edge. For f three the whole integer interval works in the same way. This contradicts dyadic exclusion, forcing a forest on the d bins. Their number is insufficient, as required.

This argument uses exactly two independent price differences at the correction. When f is four, even translating a connector of step four by two independent changes can leave one parity unattained. The cancellation checks on the actual turns and on the two comparison ends are essential. [Finite tests](check_small_gate.py) · [receipt](check_small_gate.txt) · [integer proof with two corrections](NeutralResidues.lean) · [pinned axiom report](neutral_residues_lean.txt). The Lean theorem presumes a grid of the stated residue and the availability of independent adjustments. It does not verify their construction.
