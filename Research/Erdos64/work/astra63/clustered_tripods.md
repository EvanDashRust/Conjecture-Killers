# Flexible sites from tripods with two nearby contacts

29 December 2026 UTC. Written extension of [flexible sites](FlexibleSites.md) to the clustered-foot geometry of [short crossings](short_crossing_reduction.md). This treats all placements of the distinguished arm, including the placement **opposite** the nearby pair. It uses integer prices of actual paths.

## Local statement

Let \(h\to\infty\), let \(C\ge1\) be fixed, and use
\[
 H=2^{\lceil(\log_2 h)^{100}\rceil},\qquad
 b=2^{\lceil(\log_2 h)^{220}\rceil}.
\]
The proof works whenever \(\log h=o(\log H)\), \((\log H)^2=o(\log b)\) and \(\log b=h^{o(1)}\).

Two disjoint physical rails A and B of length at most \(b\) each have at least \(b/h^C\) private tripod records. Every record has two contacts \(s<c\) in physical order on A and a contact \(t\) on B. Their coordinate functions are denoted by \(x,y\) respectively. Write
\[
  p=|sTt|,\quad q=|cTt|,\quad r=|sTc|,\quad d=x(c)-x(s),
\]
where \(T\) is the tripod, and \(u,v,w\) for the three arm lengths at \(s,c,t\) respectively. Thus \(p=u+w,\ q=v+w,\ r=u+v\). Assume \(p,q,r,d\le h^C\). The closed intervals \([s,c]\) are disjoint on A and the \(t\)'s are distinct. The three paths of a record are alternatives off both rails, missing their unused contact, with all the private supports disjoint across records. Require actual dyadic avoidance.

Require \(g=\gcd(u,v,w,d)\in\{1,2\}\) on every record. This applies whenever **any** arm has length one or two. Use any fixed division of each rail into coordinate intervals of length \(H\) and at most two shorter end pieces. For large \(h\), with \(D=1000(C+1)\), one of the following holds.

1. There are at least \(b/(H h^D)\) pairs of these intervals, disjoint on both sides, each containing at least \(H/h^D\) records in monotone order of the A clusters and B contacts after choosing a direction on B. Both contacts of every A cluster are included.
2. There is a flexible site with the two subrails as its tracks, after trimming their ends to chosen contacts. Each of the three matchings has a layout of two disjoint paths on the specified four ports. **Each passage separately** has four choices of prices \(A_0,B_0,C_0,D_0\) of at most \(21b\) in units scaled by \(g\) and satisfying
\[
                      B_0-A_0+D_0-C_0=2 .                         \tag{1}
\]
Every pair of choices in the matching works simultaneously. Single passages may use restrictions of these layouts. The two baselines \(A_0,C_0\) have parity given by the sum of the same two port colors over all matchings.

The selected records can have common exact data \(p,q,r,d\) and common coordinate classes \(x(s),x(c),y(t)\) modulo four. In the second case the ports are at such A and B contacts. The colors come from the inherited coordinate parities after scaling, with a common offset on the second rail. For disjoint occurrences on longer rails only the scale, parity data and rail designations need to agree. We specify this combination below.

## Arithmetic of one triple

Thin by the four exact prices and three coordinate classes modulo four. There remain at least \(b/h^{6(C+1)}\) records of one type. Divide all lengths by the common \(g\). If \(g=2\), all A contacts have the same parity since \(d\) is even, and all B contacts have the same parity. Use integer coordinates on each rail by subtracting that rail's initial parity before dividing. Every tested gap between contacts on a rail has integral length after division. A dyadic total in the new units is still forbidden. In the rest of the proof \(u,v,w,p,q,r,d\) and local positions denote these scaled values. The four integers
\[
                            u,\ v,\ w,\ \delta=r-d
\]
now have gcd one.

Use the baseline coloring \(x\bmod 2\) on A and \(y+\sigma_s\bmod 2\) on B, where
\[
             \sigma_s=x(s)+y(t)+p\bmod2,\qquad
             \sigma_c=x(c)+y(t)+q\bmod2 .
\]
These are fixed over all records. A passage through the \(s,t\) pair has this parity. The offset between the two tip types satisfies \(\sigma_c-\sigma_s\equiv\delta\bmod2\). Reversing simultaneously the two local orders interchanges the names \(s,c\) for the local formulas if needed. The **global** parity convention may still use the old \(s\). If \(\delta\) is even the convention works for both, and if \(\delta\) is odd we will have a free correction.

### A single crossing

Take three records \(i,j,k\) increasing in both orders. All routes here go from A left to B right. Write \(F_i,F_j,F_k\) for single crossings and \(F_{ijk}\) for crossing at \(i\), returning at \(j\) and crossing again at \(k\), in order. Indicate a choice of \(s\) or \(c\) at the middle record in parentheses. Keep the same outer tip each time its record occurs in a particular identity.

The route \(F_k\) traverses the A interval \([s_j,c_j]\). In \(G_k\) replace just that interval by the local tripod path of length \(r\). Then \(G_k-F_k=\delta\). The identities are
\[
\begin{aligned}
 (G_k-F_k)+(F_{ijk}(s)-F_{ijk}(c))&=r+p-q=2u,\\
 (G_k-F_k)+(F_j(c)-F_j(s))&=r+q-p=2v,\\
 F_{ijk}(c)+F_j(s)-F_i-G_k&=p+q-r=2w,\\
 (G_k-F_k)+(G_k-F_k)&=2\delta.
\end{aligned}                                                     \tag{2}
\]
Indeed the two middle-tip changes in the first two lines are \(p-q+d\) and \(q-p+d\), while \(F_{ijk}(c)+F_j(s)-F_i-F_k=p+q-d\). The through replacement and middle crossing are on alternative layouts, never used simultaneously in the same record.

The two negative terms on each line have equal parity. On line one take \(i\) via \(c\), on line two take \(k\) via \(s\), and on line three take \(i\) via \(s\) and \(k\) via \(c\). Line four is immediate. The positive terms also have equal parity since each sum is even. Thus reversing either side of an identity to obtain its negative preserves the within-pair parity property. If \(\delta\) is even every choice agrees with the baseline coloring. If it is odd the two choices \(F_k,G_k\) have opposite parities.

These calculations apply inside a two-track swap whenever a pivot is earlier on A and later on B than the triple, or the other way around. Use one plain crossing at the pivot. The other track, disjoint from the first, has exactly the variable crossing just described in one of the two simultaneous orientations. Whole cluster intervals are ordered, so the detour inside \([s_j,c_j]\) does not meet the pivot path.

### Two through tracks with interchangeable matching

For three records \(i,j,k\) in A order and reversed B order use the two straight rails of price \(T_0\), their modification \(G=T_0+\delta\) by the same middle A detour, and the two-track switches \(T_{ij},T_{jk},T_{ik}\) using the indicated two crossings. Each switch removes exactly the two rail intervals between its selected tips and adds the two crossing prices. Thus
\[
\begin{aligned}
 (G-T_0)+(T_{ij}(s)-T_{ij}(c))&=2u,\\
 (G-T_0)+(T_{jk}(c)-T_{jk}(s))&=2v,\\
 T_{ij}(c)+T_{jk}(s)-T_{ik}-G&=2w,\\
 (G-T_0)+(G-T_0)&=2\delta .
\end{aligned}                                                     \tag{3}
\]
Again the parenthesized choices concern the middle record. The same outer tip choices as after (2) give equal parities within both pairs on each line. When \(\delta\) is odd \(G,T_0\) are opposite in parity. This construction varies the matching and will only be used between two outside caps, where either matching is acceptable.

### Combining the identities

Choose integers \(a_1,\ldots,a_4\) with
\[
                    a_1u+a_2v+a_3w+a_4\delta=1,\qquad
                  \sum|a_i|+1\le h^{4(C+1)} .
\]
For example, successively take the gcd of the first two entries, then of the result with the next entry. At each step the two Bézout coefficients can be bounded by \(1+h^C\) by the elementary Euclidean algorithm, including a zero last entry.

Use \(m_*= \lceil h^{4(C+1)}\rceil\) independent triples of the same kind. Take the indicated number of each identity or its negative. Sum first negative terms to get \(A_0\), second negative terms for \(C_0\), and similarly sum the two positive terms for \(B_0,D_0\). Use fixed choices for all remaining triples and add the fixed connecting lengths to each of the four prices. This realizes (1), and \(A_0,C_0\) have equal parity. If \(\delta\) is odd, the reserved spare triple permits the fixed choice to enforce either desired parity on these two prices together. If it is even, all layouts already obey the inherited coloring. This is an exact identity on four **realized** choices. In (3) the desired baseline parity is that of the original two straight rails, whereas in (2) it is the color difference of the endpoints of the passage.

## Pivot extraction

Set \(E=C+1\). We show that if the first alternative of the theorem fails, every subfamily of at least \(b/h^{40E}\) of the homogeneous records contains a pivot over an increasing triple, in either requested orientation of the two rails. Use the record order by whole A clusters, with no ordering ambiguity inside a cluster.

We use a simple subdivision observation. Suppose there are at most \(O(b/H)\) families of ordered records whose underlying rank intervals are disjoint on both rails, allowing up to four monotone types per family. If the total count is at least \(b/h^{45E}\), then the first alternative holds. Indeed keep the most numerous type in each family. Discard A clusters straddling the fixed \(H\) divisions, at most one per cut. The monotone order costs only the sum of the two counts of intersected rail bins per family, hence \(O(b/H)\) occupied family-bin pairs in all. This uses disjoint physical hulls of the families in each order. Discard counts below \(H/h^{46E}\) in each pair, losing a negligible fraction. Greedily keep pairs disjoint in both bins, each choice costing at most \(2(H+1)\) records. The desired conclusion follows.

On a pivot-free subfamily of size \(m\ge b/h^{40E}\), use the same rank numbers on both rails. At every common rank cut the number of records crossing each way is equal. If one way contains an increasing triple, any opposite crossing makes a pivot. Thus each crossing direction splits into at most two decreasing subsequences, by the longest increasing subsequence ending at each element.

Pad the common rank interval to the next power of two and successively bisect to length \(H\). Assign records whose ranks separate to the first bisecting cut that separates them. At each level the parent ranges are disjoint on both rails, and each parent supplies at most four decreasing subsequences by the **global** cut test, regardless of the relative counts inside that parent. There are \(O(m/H)\) parents per level and \(O(\log b)=h^{o(1)}\) levels. If at least \(m/4\) records separate, one level already suffices by the subdivision observation.

At least \(3m/4\) records therefore have both ranks in the same final cell. A positive fraction of the \(O(m/H)\) cells have at least \(H/4\) such records. If at least half these rich cells have no decreasing triple, they split individually into at most two increasing subsequences, again sufficient by subdivision.

Otherwise keep \(\Omega(m/H)\) cells with a decreasing triple. Their physical hulls on each side are disjoint. Discard the cells for which either hull costs more than \(H h^{50E}\), losing only \(O(b/(Hh^{50E}))\) of them. The surviving cells are ordered in the same direction on both rails. Use alternating cells for (3), reserving a plain \(s,t\) crossing in each intervening cell. Form successive groups of \(m_*\) variable cells between designated reserve crossings. Each group now provides (1) by (3), and unused cells just pass straight. There are
\[
                         \Omega(b/(H h^{45E}))
\]
group boundaries, after omitting incomplete ends.

Give each boundary a prefix coordinate along the two tracks from the first boundary. Charge the fixed connecting rail pieces and the group references \((A_0+C_0+1)/2\). The group options in this sum use only the variable triple hulls, leaving all longer intercell connections fixed. Their individual prices are bounded by \(D_*=H h^{56E}\). The prefix coordinates increase by at least one and their total span is \(O(b)\). Indeed the two rail bills total at most \(2b\), and the additional payments are \(O(h^C+1)\) per used variable cell with \(O(b/H)\) cells.

Between any two boundaries the two tracks close by the two designated reserve crossings, giving one simple cycle in either overall matching. Every simultaneous group choice works. The total straight baseline parity is even by the common \(s,t\) crossing color. Thus the [balanced pairing calculation](relative_trail_radius.md#independent-centered-prices-with-a-linear-visit-threshold) over \(l\ge512D_*\) consecutive groups gives all even prices within \(l/4\) of the prefix coordinate difference plus \(2p\). Apply [the one-dimensional case of the metric estimate](GeodesicContacts.md#a-metric-estimate) with other coordinate zero and error parameter \(1000D_*\). Use a dyadic containing interval of size comparable to \(b\). It gives
\[
                   \log b=O(\log D_*+\log^2(H h^{45E}))
                            =O(\log^2 H),
\]
a contradiction. This proves the pivot claim.

## Independent passages for all three matchings

Use the whole homogeneous family. Reserve outermost complete records on the two rails to locate the ports and remove any records touching ports, at a loss of at most four records. Let \(m\) denote the remaining count. Split each rank order into \(J=\lceil h^{12E}\rceil\) consecutive intervals of nearly equal size. At least half of the records lie in interval pairs with at least \(m/(2J^2)\) records, hence at least \(b/h^{40E}\). Greedily retain \(\Omega(J)\) rich pairs disjoint in both rank orders, losing at most \(2\lceil m/J\rceil\) records per choice. Their physical hulls are disjoint on each side. By the elementary monotone subsequence theorem there are \(\Omega(\sqrt J)\) such cells in common order after possibly reversing B.

Each of these cells gives a two-track swap with one entering track fixed and the other variable as in (2). Keep a sublist with the same entering rail for the variable track, still much longer than \(10m_*\). One can omit its outside cells to leave strict separation from ports. Any unselected portions just pass straight.

* For the straight matching take \(2m_*\) successive swaps. The original two input paths alternate as the variable passage, so each has \(m_*\) independent local triples to combine by (2). The fixed passage at every swap can use the baseline \(s\) tip. For the swapped matching append one more fixed swap. Any required extra common parity correction for each input path can be made at its own spare variable cell.
* For the two end caps take a middle plain cell. Use one crossing near its beginning and one near its end, with the contacts ordered the same way in this cell. Such a pair exists by pivot extraction. Join the two left inputs to one another by the early crossing and the two right inputs by the later crossing. Use \(m_*\) swaps in separate earlier cells and \(m_*\) in separate later cells. Each cap visits both tracks of its own swaps and hence sees one independently variable passage per cell. Equations (2) give (1) on each cap, with no shared variable cell between the two caps.

All simultaneous choices are disjoint on each of the two paths and from the other path. Every one of the four ports is used exactly once. The combined cost is at most the two rail bills and \(O(m_*h^C)=o(b)\) additional tripod edges, so the stated bound \(21b\) applies. Changing the orientation of B only permutes the three matchings. A prescribed single passage uses the family on its pair in the unique perfect matching containing that pair. This proves the second alternative.

## Applying the total-bill theorem

For disjoint such sites on a common pair of longer rails, use coordinates from those rails before any local order changes. Retain a common value of \(g\) and common coordinate parity in the original units on each rail if \(g=2\), and retain a common induced crossing bit in the scaled units. Also keep the same rail designations. This costs an absolute factor. Then all physical gaps between the retained sites, passing omitted windows straight, have integer price in units of \(g\). Assign the inherited scaled colors globally on each rail with the common bit offset. Internal edges of a scaled passage need not individually have even price. Its total scaled price and all selected intersite gap prices are integral, and the parity statement is on those totals.

Consequently if there are \(N\) such sites and the total intersite gap bill is at most \(NW\), where \(W\ge100b\), the [total flexible-pair theorem](total_flexible_pair.md) gives
\[
                          \log N=O(\log^{34}(2W)).
\]
This applies after trimming to the active subrails, with the actual gaps then incurred. Every forbidden scaled power would yield a physical power of two by multiplication by \(g\). No conclusion for a common odd divisor greater than one follows here.

## Verification

The [direct replay](check_clustered_tripods.py) builds paths from lists of actual vertices for arm and span parameters from one through six. It tests both orientations, disjointness, the four signed identities in each geometry, Bézout combinations and the spare parity adjustment. It also checks the common-cut implication for all permutations of orders three through eight. The [receipt](check_clustered_tripods.txt) records 5,112 combined packets and 46,230 permutations. These are finite controls of the written argument.
