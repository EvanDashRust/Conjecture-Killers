# Audit of the logical common-hub ladder transfer

I found no fatal obstruction under the stated privacy and marked-path hypotheses. The count can still be \(O(n/\log R_0)\) for a family with minimum logical long length \(R_0\to\infty\), with constants depending on the fixed menu data. The unweighted proof's **fixed numerical constants for bounding long gains** must be replaced after pruning. There is also a useful way to keep a single coordinate convention even when a rung spans a discarded edge.

## Hypotheses actually used

The reference P is a simple logical path between distinct terminals, maximizing logical length over **all** such pairs. It also suffices to be longest for its own ends and dominate all marked-to-marked paths. Each support has two distinct tips on P. Its long traversal and all adjustment traversals are simple between those same two tips and have open interior off P, each of logical length at most its maximum b. The access from one tip to a terminal is simple, of logical length at most b, avoids **every other** P site, and can be trivial at a terminal tip. The supports, including tips, named terminal and access, are disjoint between indices, except for the added common apex. Within one support choose only one traversal or one access on any occasion. In particular the two accesses of a weave reach distinct terminals. The marked-path exclusion must apply even if that path passes other terminals internally. When the access is used, its chosen apex price and all indicated B-edge prices are independently available. No weighted longestness is assumed.

For a fixed finite translated list split the count by its normalized menu T. In the active case use the single given x,y route at all chosen lows, with an independent increment of one on any selected slot. Thus \(T=\{0,1\}\) in this class. There is no need to adjust the b-traversal.

## Coordinates and the first ladder

Fix \(D\le b<2D,\ L=\log_2 D\) and suppose more than \(n/L^2\) records survive. Write E and C for the constants in (1) of [arm chain bound](arm_chain_bound.md). Apply it to P including its two terminal arms with \(t=1\). Cut at the at most E omitted edges. Inside each remaining stretch the physical coordinates count chosen lower prices. For convenience assign each omitted edge a virtual weight one and let X be these cumulative coordinates from the start of P, so that their whole range is \(O_{R,\gamma}(n)\). This keeps them strictly increasing with integer steps and each step at least its logical length. Any difference **used as an actual cost** must be within a stretch. Alternatively retain the actual low prices even on omitted edges and translate each final clean stretch independently.

Partition each stretch into successive bins of lower length at most \(D/128\). A rejected edge pays for the preceding bin, so there are \(O(n/D)+O(E)=O(n/D)\) bins. Each also has logical length at most \(D/128\). The two tips of every support lie in different bins by logical longestness. In the heavy-pair reversal and four-ear replacements compare the **logical** b's with the removed logical bin gaps, never prices. In the light-pair count the active route is covered by [weak bins](weak_bins.md), with logical bound \(2D\). For a bare T route no further split at separated tips is necessary for these bins since the lower physical bin costs are already at most \(D/128\), and the bare option lengths are at most \(2D\). Replace each bin edge by a private path at its low for that projection only. Keeping the actual bare options, a simple cycle using bin segments projects to a genuine allowed test. A cycle internal to a bare support is already excluded.

One first dense ladder exists before any price filtering if the initial count is large. Its two extreme access paths and an even number of intermediate logical b-traversals form a simple terminal-to-terminal path after omitting the apex. No parity condition is needed in this test. Consequently \(n\ge D^2/L^4\) eventually. This argument may be used before choosing any charge bound on the two exterior accesses.

## Filtering and bits

Take \(Z_0=\lfloor D^{3/2}/4\rfloor,\ t=2D+1\). Each tip-to-apex access offers a summed interval of signed cost at most t. Use just the four-point window proof of [signed arm access](signed_arm_access.md) on the \(E+1\) or fewer residual stretches. There is one common apex, so a successful pair is impossible in every window. No separate label-graph or order bound is needed. The number with chosen lower price \(q_i>D^{3/2}\) is
\[
 O_{R,\gamma}((t+Z_0/t)(n/Z_0+E+1))
       = O_{R,\gamma}(n/\sqrt D+D)=o(n/L^2).
\]
Rebuild the heavy pairs if needed after this deletion. Orient P globally so that the left tip x supplies the access in a constant fraction of the records.

For each dense ladder of k records use the two extreme accesses and the **same even subset** of the intermediate rungs, omitting at most one. Test it first with all long routes, then separately with all adjusting baseline routes. Each resulting terminal-to-terminal path has at most \(2Dk+O(D)\) logical edges: the two rail turns together cost at most \(2D/128\) and the approaches at most \(4D\) in logical length. All path edges use their full independent menus for (1); even if a particular rung has a translated bare option, its route edges are included at their actual bare lengths. Only the two terminal arms need be counted as additional end intervals with \(t=1\). Discard endpoint records, an untested rung, and any rung containing an exceptional edge of either application, at cost at most \(3+2E\) per ladder. The remaining two sums of chosen rung prices are each \(O_{R,\gamma}(kD)\). By increasing a fixed constant J one retains at least half of each large ladder with
\[
        D\le B_i\le JD,\qquad 1\le p_i\le JD .
\]
Here \(B_i\) is the physical chosen-low price of the long traversal and \(p_i\) that of the adjusting route. Neither inequality \(B_i\ge p_i\) nor \(p_i\le X(y_i)-X(x_i)\) is needed. The physical long lower bound follows simply by positivity of each step.

Keep a common triple of bits
\[
   p_i+X(x_i)+X(y_i),\quad
   B_i+X(x_i)+X(y_i),\quad q_i+X(x_i)\pmod 2 .
\]
The second bit uses \(B_i\), **not b**. One global class suffices, discarding any remaining bin pair below the desired population. To absorb all constant losses, first build ladders with threshold a fixed large multiple of \(D/L^3\) or \(D/L^{5/2}\), losing \(o(n/L^2)\), and after filtering retain threshold \(D/L^3\). The matching count still gives at least \(N_0=n/(D L^6)\) disjoint-bin ladders. Endpoint positions in a single rail bin are distinct; disjointness of the two endpoint supports of a ladder is retained on using its new first and last records.

## Dispersion, unary spans and leaves

Use \(s_i=X(y_i)-X(x_i)-p_i\), of possibly either sign. In one ladder the spans decrease in steps of at least two and their total range is at most \(2D/128\), even if there are omitted edges **between** its two bins. All parity computations in the ladder weave use even numbers of each kind of rung and within-bin differences only. Thus the virtual weight of any intervening omitted edge cancels. The range of the s's is at most \((J+1)D\). Neither their absolute size nor positivity is used for the dispersion calculation. A narrow savings cluster still forces a large price decrease across the selected pairs because \(p_i=\text{span}_i-s_i\). The variation estimates use the two within-cluster rail widths; the long-rung additions cost \(O_J(D)\). The initial adjusting total is at most \(2D^{3/2}+O_J(D(r+f)+D)\) in the notation of the original dispersion argument, still \(o(D^2/L^3)\). The final long contributions alone give \(\Omega(D^2/L^3)\). Both dispersion consequences survive, increasing the harmless constant in the number of subintervals of the range.

For a complete unary group either its representative x-span crosses an omitted step, or it has its true physical cost in the X-clock. The spans of complete groups are pairwise disjoint, so at most E groups are lost. The internal y-turns need only their own bins to be intact. Each pair inserted at the **long** choices gains at least \(2D-D/128>D\) and at most \((2J+1)D\). The original fixed reserve of \(10D\) pairs is not justified for an arbitrary J. Instead use \(\lceil(2J+4)D\rceil\) adjusting pairs, giving grid width at least twice that number minus a fixed loss. The initial cost is \(O_J(D^2)\) and the remaining \(\Omega(L^2D)\) pairs give \(\Omega(L^2D^2)\). Hence all clean complete groups have x-span \(>D^2/L\). Their total physical cost is \(O(n)\), so at \(H=\lceil L^5\rceil\) the complete groups cost at most \(H(E+O(nL/D^2))=o(N_0)\) nodes.

Remove at most E disjoint leaf hulls touching an omitted edge and keep one clean stretch with at least a constant fraction of all remaining leaves. This still gives at least \(n/(D L^{12})\) leaves eventually by the previous logarithm of slack. Use alternating candidates and adjusting blocks there. Rebase the first coordinate at the start of the clean stretch. For every adjusting block g let \(c_g\) be the midpoint of the extreme savings. The adjusted length
\[
    \text{old hull length}-c_g
\]
is the mean of two positive feasible block lengths, hence at least half their difference. Thus the transformed candidate coordinates increase by at least \(D/(2L^{12})\) between candidates. A negative midpoint increases a coordinate by at most \(JD\), since a rung replaces a nonnegative span and costs at most \(JD\). There are at most \(n/D\) disjoint hulls, each having logical span at least D. The entire transformed range therefore fits \([0,M]\) for \(M=C' n\) with fixed \(C'\ge1\), even with negative savings. There is no need to bound each transformed gap above or assume \(M=n\).

Run the original dyadic difference selection with M replacing the length of the containing interval. The number of discarded candidates is \(O(M(1+(\log L)^3)/(D L^{16}))\), still negligible. The number of available candidates is \(\Omega(n/(D L^{12}))\). The common candidate bit uses actual \(q_i\), X and the parities of all intervening adjusting blocks. It gives the same even baseline. Now \(U\ge M2^{-(\log_2 L)^3}\) and \(r\ge\lfloor U/(D L^{16})\rfloor=D^{1-o(1)}\) as a lower bound. The constant \(3D\) for an extreme toggle becomes \((J+1)D\). The error from small-block reservations, access prices and the distance test is still
\[
 O_J(Dr_0)+2D^{3/2}+U/L^{40}=o(rD/L^{12}).
\]
The final even grid hits U. The physical closure uses a genuine terminal-to-terminal path and two selected private arms, so no artificial clock edge is ever used in a cycle.

The proof excludes the offending density at each sufficiently large dyadic scale. Summing the \(n/L^2\) bounds proves the asserted sparse conclusion. It does not price arbitrary unused choices above the selected options or allow unrestricted long access stems.
