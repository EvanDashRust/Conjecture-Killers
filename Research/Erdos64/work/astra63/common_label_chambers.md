# The common-label obstruction disappears after a sparse cut

This uses the physical [one-apex count](one_apex_count.md), its [packet theorem](apex_packet.md), [price trimming](route_trim.md) and the [shared-arm window test](shared_ladder.md#disjoint-small-windows). No multiplicative detour margin is required **after** deleting the folded apex. The argument is a written implication with these earlier dependencies.

## Statement

Use a genuine logical opening G in a least ordinary (W) failure, with largest logical circumference M over the whole derivation. Write
\[
 L=\lceil\log_2(2M)\rceil,\quad
 B=\lceil2^{(\log_2 L)^{100}}\rceil,\quad
 V=\lceil2^{(\log_2 L)^{10}}\rceil,\quad
 K=\lceil2^{(\log_2 L)^4}\rceil .
\]
On a single actual simple logical cycle C take at most \(M/B\) ladder windows. Each has two disjoint subpaths of C as rails, and off-C direct rungs whose tips lie in corresponding order after orienting the rails. All the rails in the system are vertex-disjoint. Rung tips have the same integer coordinate, numbered consecutively, with strictly increasing intermediate coordinates along each rail. No common orientation of the different windows is required.

Take starts on the rails spaced at least 128 coordinates apart in each window, counting the two rails together. Each start admits a simple path with no C edge, open interior off C, to a different C site either outside the two rails of that window or at longitudinal distance at least five inside it. Call such a passage distant. Suppose that a set Z of at most \(M/V\) actual logical sites hits **all** distant passages from the indicated starts. Endpoints can belong to the hitting set. Then for every fixed \(b\ge1\), as \(M\to\infty\), the number of starts is
\[
                                  o(M/L^b).
\]
The conclusion is unchanged with a fixed constant factor in either of the bounds \(M/B,M/V\). This is a statement after an actual cut, without an upper bound on passage lengths or on the number of windows using the same label.

## Private chambers and complete physical folds

Suppose a positive multiple of \(M/L^b\) starts exists. Add the missing marker ends to Z. Drop starts within 20 coordinates of a window end or any Z site on its rails. The losses are \(O(M/B+|Z|)=o(M/L^b)\). From each remaining start follow one distant path to its first Z hit. A direct step supplies an actual unit or weak-interval arm to Z. Otherwise let E be the component entered in \(G-(V(C)\cup Z)\). All its contacts T on \(C-Z\) are in the same window within five positions of the start. Indeed another contact could be reached through E by a far passage without a Z hit. This applies also when the original target is a label on C. The groups E and their T sets are therefore disjoint across the starts. Drop groups with \(|T|>L^{b+2}\), losing at most \(M/L^{b+2}\) starts.

For one remaining E keep all logical edges incident to E, with their **complete** actual slots. Keep no other edges. In particular no edges between T sites are included. Identify the Z ends of these incidences to one fresh apex v. Denote the resulting physical graph by \(U^+\). Its order is strictly smaller than the containing ordinary body since the other C sites are omitted and at most one vertex is added. A duplicate physical edge gives a two-step passage between different labels. A new dyadic cycle through v opens between two different actual labels, since a cycle closing at the same old label would have been physical before identification. These tests include every true slot price, even one outside its weak interval. Their supports are private off Z, including the possible T visits. A departure back through just one slot would be an old cycle.

The number of failed folds is \(O(|Z|L)\) by [fixed-power projection](core_rims.md#closing-at-the-same-reference). Every opened path of price a power of two has at least two edges, and at one price the projection on Z is simple, since parallel paths would close at twice their price. A projected dyadic would lift with a common power multiplier. Its order is below the one-defect minimum N so its edge count is at most \(2|Z|\). There are only \(O(L)\) prices by [absolute pricing](absolute_prices.md) and the physical path bound below. This argument will also pay for the two further families of disjoint openings.

In a successful fold put \(U=U^+-v\). It is a physical subgraph of the original body. Its vertices outside T have full degree in \(U^+\). Indeed all E stars and nonanchor stars are retained, and the two marker ends were put in Z. Furthermore \(U-T\) is connected. The E sites themselves are connected by complete slots. In every slot from E to a T site or to the apex, deleting the external end leaves every remaining part connected to the E end by the ordinary block-chain geometry. The apex sees E or its private slot interiors since the original path reaches Z. Thus all hypotheses of [the physical one-apex theorem](one_apex_count.md#statement-and-comparison) hold with at most \(d=|T|\) exceptions, once two distinct T roots are specified. Use \(L'=1000L\) there. Every physical path in U has length at most \(4P^2\) with \(P=2^{139}M^{76}\), because the ordinary root body is 2-connected and has terminal maximum at most P. Indeed a cycle links from the two terminals at distinct hits, hence has length at most \(2P\), and the [elementary path bound](exceptional_price_bound.md#a-low-realization-on-every-slot) applies. These constants suffice also for paths ending at a new apex by one further edge. All smaller-order ordinary comparisons are licensed by the root minimum.

## Proper passages and the distinction between the two orientations

Call a simple path in U between two distinct T sites **proper** if it misses T internally. If there are at least two feet let p be the maximum length of a proper passage. The second [return-core argument](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core) supplies a true interval arm from **each** T site to v with open support in \(U-T\) and signed cost at most \(2p+1\). Its actual final label in Z can vary with the price. This is applied to physical vertices with the connected interior \(U-T\). If \(|T|=1\) use the one-joint arm there, giving signed cost at most one without any passage bound. We will need only one access at a time from any group.

Every proper same-rail passage in all but \(o(M/L^b)\) groups has length at most
\[
                               H=L^{b+6}.
\]
Otherwise take one maximizing same-rail passage per offending group. They can all replace their corresponding arcs of C simultaneously. The open supports are off C, disjoint across groups, and the arcs lie in disjoint local intervals. A passage cannot enter the dead part of a slot to the deleted apex and leave through the same anchor. Thus each passage projects to whole logical steps and the resulting simple circuit has at most M edges. By [price trimming](route_trim.md) the chosen physical lengths total \(O(M)\) outside at most \(O(L^2)\) passages hit by an exceptional edge. This proves the assertion.

We split at \(p=K\). For the groups with \(p\le K\), those with a single foot and those with a direct step, keep an arm from the original start of signed cost at most \(2K+1\). These groups will be handled at the end. In every other group the maximum proper passage is between opposite rails. Its high cost need not occur at a specified pair of tips. Write \(T_A,T_B\) for the two nonempty groups of sites in rail order.

For **any** prescribed opposite feet there is a proper passage of length at least \(p-2H\). To change the first foot, join the desired new foot in the same group to the old passage at its first interior hit, using \(U-T\). The new link and the discarded prefix make a proper same-rail passage of length at most H. Repeat at the second end.

For the upper estimate one must account for **all** the other T sites, which may be visited internally in a full menu. The following observation keeps the factor constant.

> Two vertex-disjoint proper opposite-rail passages have total length at most \(2H\).

Join interior sites of the two passages by a connecting path in \(U-T\) whose interior misses both. Both passages have nonempty interior because there is no direct edge between feet. Join the two A ends by the corresponding two portions and the connector. Do the same for the two B ends. These are two separate proper same-side tests. Their total length is the sum of the two opposite passages plus twice the connector cost. This proves the observation without any simultaneous use of the connector.

Now split a simple through path at all its T visits. Two nonconsecutive proper subpassages are vertex-disjoint. Thus at most two of the opposite subpassages can have length greater than \(2H\), since three would include two nonconsecutive ones. There are at most \(|T|-1\) subpassages in all. Both oriented full menus R of the [weave](apex_packet.md#a-simple-weave) consequently satisfy
\[
                p-2H\le \max R\le 2p+2H |T| .
\]
If \(D\le p<2D\) is its dyadic class, then \(D>K/2\), so both maxima lie in \([D/2,6D]\). This is the point at which an accumulation of \(|T|\) long crossings would have caused a problem.

## Weaving the large groups

Suppose a positive multiple of \(M/L^b\) groups have \(p>K\). At a common dyadic class D there are at least order \(M/L^{b+1}\) groups. Write \(R\) separately for each of the two oriented through menus in a group. The [one-apex count](one_apex_count.md) at \(L'\) gives
\[
                    |3R-R|\ \ge\ \max R /\Phi(\max R)-d ,
                     \qquad d\le L^{b+2}.
\]
Uniformly here \(\Phi(\max R)\le 2^{O((\log L)^2)}\), since all path prices are polynomial in M. Hence for
\[
               F=\lceil 2^{(\log_2 L)^{5/2}}\rceil,\qquad
               s=\lceil 2^{(\log_2 L)^3}\rceil
\]
the signed size is at least \(D/(2F)\) for sufficiently large M. The [difference rule](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core) gives gcd one or two, since \(\max R\gg d+1\). The end arms have signed cost at most \(2p+1\le4D+1\). In particular the packet needs no estimate of \(\max R-2\min R\).

Split each pair of rails at every Z site on either rail, dropping the neighboring contact range if needed. Also split at any price exceptions on C from [trimming](route_trim.md). A whole window need not be discarded for one such break. Divide the ordered lists at these positions, taking one simultaneous subdivision across both rails. There are \(O(M/B+|Z|+L^2)\) lists and at most this many lost records by the disjoint local ranges. Take disjoint consecutive packets of s records in each. Incomplete packets cost at most \(O(s(M/B+|Z|+L^2))=o(M/L^{b+1})\) records.

On every packet take the two rail portions between the outermost hull sites of its records at actual chosen low realizations. They are mutually disjoint across the packets. The aggregate rail length is \(O(M)\), so at most \(O(M/D)\) packets can have either rail longer than D, losing \(O(sM/D)=o(M/L^{b+1})\) records. The remaining packets satisfy the exact two-rail geometry. Every through choice in U is independent of both exterior rails except at its own contact intervals. Using first A to last B, and first B to last A in the same longitudinal order, all additional T visits remain inside those skipped intervals. The endpoint arms come from unused groups. Both support checks hold on the original physical graphs without any merged label internally.

We have \(s\gg F\log^2(2D)+1+(4D+1)/D\). Thus [the one-apex packet theorem](apex_packet.md#forcing-a-power-between-two-end-arms) gives a dyadic circuit or a power opening in each packet. All openings are private off Z. Their number is at least order \(M/(sL^{b+1})\), much greater than \(|Z|L\), impossible.

## The remaining arms

Now a positive multiple of \(M/L^b\) starts have true arms of signed cost at most \(2K+1\), with disjoint supports off Z and no other C contact before the final label. Apply the [shared-contact block test](shared_ladder.md#disjoint-small-windows) within these windows. For clarity take
\[
               Q=\lceil2^{(\log_2 L)^9}\rceil,\qquad
               P=K^{10(b+3)} .
\]
Cut at Z, rail price exceptions and window boundaries as in the large case, keeping one of the two rails for the starts in each window. The end losses cost \(O((M/B+|Z|+L^2)Q)=o(M/L^b)\). Hence there are \(\Omega(M/(Q L^b))\) intact Q-record blocks after discarding those with combined rail bill above QP, since the latter discard at most \(O(M/P)\) records.

In a block without a power hit the four-position comparison uses \(2K+1\le P^2\), giving the same \(O(Q/P+P^2)=o(Q)\) exceptional accesses and closing rungs. The private triples of rungs then give \(\Omega(Q/\log P)\) step-two sections with total baseline \(O(QP^4)\). The final dyadic selection applies because \(\log Q\) dominates \((\log P)^2\). The chosen access label may depend on its price. Only two actual accesses are used in each test. The resulting disjoint openings again outnumber \(O(|Z|L)\) since \(Q L^{b+1}=o(V)\). This proves the statement.

## Scope

The proof uses the full physical comparison for a fold. It does not identify all the labels at once in a final circuit, nor assume that long orthogonal passages can each be paid by an independent layout of the original global cycle. The common-label obstruction is excluded under the indicated cut and ladder hypotheses. A general numerical ceiling or a check of all finite minima does not follow here.
