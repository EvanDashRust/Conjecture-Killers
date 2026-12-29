# A three-scale alternative for disjoint crossings of a longest rim

Work in the actual opening G with a simple logical cycle C of length \(M\), maximum over the derivation of a least ordinary weak-singleton failure. The [station parameters](station_apertures.md) are
\[
     L=\lceil\log_2(2M)\rceil,\quad \lambda=\log_2 L,\qquad
     W=\lceil2^{\lambda^8}\rceil .
\]
A proper ear joins distinct sites of C with open interior off C and uses no C edge. Include direct chords. Its span is the shorter cyclic distance in **logical steps** on C. Let \(p(a)\) be the largest number of vertex-disjoint ears of span at least a, with tips disjoint as well.

**Claim.** Take integers \(d_0=1\le d_1\le d_2\le d_3\le M/W\) with \(d_2\ge W\). For all sufficiently large M it is impossible to have three vertex sets \(S_i\) with
\[
        |S_i|\le M/(d_{i-1}W),\qquad
        \text{every ear in }G-S_i\text{ has span }<d_i
                    \qquad (1\le i\le 3).                     \tag{1}
\]
No degree bound is imposed, including on the cuts or their neighborhoods.

Consequently, for positive integers \(a_1\le a_2\le a_3\), \(a_2\ge W,\ 2a_3\le M/W\), there is an absolute \(c>0\) with
\[
      \boxed{\max\{p(a_1),\ a_1p(a_2),\ a_2p(a_3)\}
                                 \ge c M/(WL).}                \tag{2}
\]
For example take \(a_i=\lceil2^{\lambda^{e_i}}\rceil\) for **any** fixed \(8<e_1<e_2<e_3\), such as \(120,130,150\). At one of the three scales there are
\[
                             M/a_i^{o(1)}
\]
vertex-disjoint crossings of at least that span. The successful scale may depend on the graph. This removes the full scale factor in [the one-scale vertex cut](vertex_tile_cut.md) at the cost of this alternative and the longest-rim hypothesis.

## A count of long adjustable approaches to off-rim labels

We first record a logical form of the heavily repeated case of [private arms to bottlenecks](ui_scales.md). Suppose we have approaches from distinct C sites to a set Y of sites outside C. The supports are disjoint except at their final labels and miss C after the starting tip. Each offers a simple logical path with at least R steps and a possibly different simple path with a nonbare slot, where \(R\ge W\). Their number is
\[
                    O\left(|Y|L+M R^{-2/9} L^7\right).            \tag{3}
\]
All tests use only weak intervals and actual bare edges.

Drop labels occurring just once. For two approaches to one label, concatenate to get an ear. Its length is at most the shorter cyclic distance between its tips by maximality of C. Each maximum offered logical length is therefore at most M. Use a dyadic class \([D,2D)\) of these maxima. Discard the labels having fewer than 16 approaches in the class, charging \(O(|Y|)\) per scale. Divide C into \(O(M/D)\) consecutive bins of at most \(D/128\) logical steps each, with disjoint vertex sets. Each label occurs in different bins at this scale.

When two labels both occur on a pair of bins, the order of their contacts in the two bins is reversed in cyclic order. Otherwise the two chosen ears interlace. Using them and reversing the middle arc produces a longer cycle, dropping only the two short gaps in the bins. Thus two labels cannot share three bins. Call a bin pair heavy if at least four labels occur on both bins. The graph of heavy pairs is noncrossing. If two pairs interlace, take two labels for each pair, all four distinct. In cyclic order on the eight tips, the ears are \(16,25,38,47\) by reversal. Dropping the short gaps \(12,34,56,78\) and adding those ears makes a single longer cycle in order \(1,6,7,4,5,2,3,8\). These operations use distinct supports, one concatenation per chosen label. Thus every k bins span at most \(2k\) heavy pairs, by the elementary noncrossing-chord bound.

For each dyadic t at least 16 consider labels of multiplicity in \([t,2t)\) at that scale. Independently select bins with probability \(1/(2t)\). Each such label has probability bounded below of occurring on exactly two selected bins with a nonheavy pair. Indeed for k occurrences the probability is at least
\[
             \left(\binom{k}{2}-2k\right)(2t)^{-2}
                         (1-1/(2t))^{k-2}.
\]
Retain one successful label per pair, losing a factor at most three. Its two approaches concatenate to an adjustable ear of logical length at most \(4D\), using a nonbare path on one side. Distinct selected pairs now give private ears, including distinct tips. Hence [weak bins](weak_bins.md) bounds their number by
\[
               O\left(N_{\rm selected}D^{7/9}\log^{14/3}(2D)\right).
\]
Take expectations, then multiply by \(2t\) to count approaches. The bound is \(O(M D^{-2/9}\log^{14/3}(2D))\) for this t. There are at most L multiplicity classes and L length classes. Summing gives (3). No price bound on a nonbare slot is used here.

## The two smaller cuts

Suppose (1). Enlarge the sets to be nested \(S_3\subseteq S_2\subseteq S_1\), adding the two marker ends to all three. This incurs only fixed factors in the size bounds. All tests in (1) persist.

Apply [the station estimate](station_apertures.md) twice, with \((d,H,Z)=(d_1,S_1,S_2)\) and \((d_2,S_2,S_3)\). In each test there are only \(o(M)\) starting sites for the indicated interval accesses of signed cost at most \(10d\). We will use those sites as charges in the large tiles. In particular either an actual path of at most \(10d\) logical edges or any specified interval of signed cost at most \(10d\) suffices, with the prescribed support and labels. For the path use all its weak intervals and bare steps.

For each component E of \(G-(C\cup S_1)\) with nonempty surviving contact set \(T\subseteq C-S_1\), retain E, T and the incidences between them for the following analysis. There are no edges among T in this auxiliary graph. When \(|T|\ge2\), take the union R of all proper T passages with interior in E. All incidences to T lie in R because E is connected. Every component of \(E-R\) attaches at one joint x of R. Indeed the union of terminal passages is the subtree of blocks and bridges joining the terminals, retaining full blocks on that subtree. Equivalently add a vertex adjacent to all terminals and use the block containing those incidences. When \(|T|=1\), use just the sole contact as R and regard E itself as hanging there.

Every proper T passage has at most \(d_1\) logical edges by (1) and maximality of C. Thus from **any** \(t\in T\) to any joint \(x\in R-T\) there is a path in R of at most \(2d_1\) steps meeting no other T site. Take a proper passage through x. From t take a first-hit link inside E to its interior, using the passage itself if t is an end. The initial link costs at most \(d_1\) since it extends to a proper T passage. The rest to x costs at most \(d_1\). For a sole contact use the trivial approach to its joint. If \(R-T\) itself has an edge to \(S_3\), all T contacts therefore count among the first station charges. The same is true for any direct noncycle incidence from \(C-S_1\) to \(S_3\).

## Two exits of a hanging component

For each hanging component A with an incidence to \(S_3\), restore the full physical slots on all its edges and incidences, including to its joint x and to \(S_1\). Merge the label ends at \(S_1\) to a single fresh apex. This is a complete [single-joint fold](common_label_chambers.md#private-chambers-and-complete-physical-folds) omitting almost all of C. A duplicate or a new dyadic gives a real power opening at two different labels. Taking one failed test per distinct joint uses private supports outside \(S_1\), since hanging interiors are separate and no joint is inside another tested hanging interior. The total number of joints with such a failure is \(O(|S_1|L)=o(M)\).

In a successful fold the apex has degree at most two. Otherwise x is the sole possible defect and a leaf x, if present, can be pruned to give the one-defect contradiction. All interior stars are full. In the original logical graph A has at least three exterior neighbors by the 3-connected completion, since it misses the marker ends and almost all C sites are outside. Hence A has **exactly two** different labels besides x, one logical incidence to each. Call them \(z\in S_3\) and h.

If \(h\in S_2\), the [single-joint comparison](apex_packet.md#the-one-apex-setting-and-two-uses-of-a-return-core) gives a true \([a,2a+1]\) arm from x to the merged label. At any chosen price its actual end lies in \(S_2\). Prepend the \(2d_1\) approach at any T contact for the first station test. The open support lies in E. This charges all of T to the first estimate, without prescribing which of the two labels is used.

Otherwise \(h\in S_1-S_2\). Keep the logical subgraph J formed by A, x, h and the incidences from A to x and h. Put
\[
              p=\max\{\,|P|:P\text{ a simple }x,h
                                        \text{ path in }J\,\}.
\]
Every vertex and edge of J lies on some such traversal. Indeed J becomes 2-connected on adding \(xh\) for this purely topological test. The deletion of x or h leaves a connected graph. After deletion of any one site of A, a component not meeting x or h would be isolated from C by deleting that site and z in the original completion, impossible. Use a cycle through the auxiliary edge and any designated edge in this 2-connected graph. In particular the inward socket of z belongs to an \(x,h\) traversal. Stop there and use the slot to z instead. This gives a logical \(x,z\) path of at most p steps entirely through A.

If h lies on C, any \(x,h\) traversal prefixed by our approach from \(t\in T\) is an ear in \(G-S_2\). Its tips are distinct since \(t\notin S_1\). Thus \(p\le d_2\) by maximality and (1). Whenever \(p\le d_2\), regardless of whether h lies on C, use the \(x,z\) passage just constructed. The total logical price in steps from any T contact is at most \(2d_1+d_2\). This is an access in the second station estimate, since it meets no \(S_2\) site before z and the open logical path is in one component off \(C\cup S_2\). Hence again all of T is charged.

### The exceptional long exits

The remaining successful type has \(h\notin C\) and \(p>d_2\). Every such J admits an \(x,h\) traversal using a nonbare slot, for sufficiently large M. If J were all bare, it would be a real dyadic-free graph below N. The only marked sites needed for [bare embedded loss](embedded_loss.md) are x, h and the inward socket of z. All other sites have full stars in the completed host, since A avoids the marker ends. This gives \(|J|=O(1)\), contrary to \(p>d_2\ge W\). The assertion now follows from the traversal property of J.

Select one such long component per joint that has one, and mark those joints. In the union of the R graphs, with equal C contacts identified and no C edges, consider vertex-disjoint paths from \(C-S_1\) to the marked joints. A joint on C allows a trivial path. Trim at the last C visit, so every nontrivial approach stays in its own R. Append the full indicated \(x,h\) options to each approach. These are genuine approaches to targets in \(S_1-C\), disjoint including their starting tips except for possible target repetitions, since all internally visited R sites avoid \(S_1\), and the hanging interiors miss the whole R union. The maximum option has more than \(d_2\) logical steps. Another option supplies a nonbare slot. Therefore (3) bounds the number of paths by
\[
                       O(|S_1|L+M d_2^{-2/9}L^7)=o(M).
\]
Vertex Menger with deletable terminals gives a set K of \(o(M)\) sites in this R union cutting all access from \(C-S_1\) to the marked joints. The set K will be counted at its own sites. We have no bound on their degrees.

## Restoring the intermediate sites inside the large tiles

Partition C into consecutive arcs of at most \(B=\lceil d_3\sqrt W\rceil\) steps, keeping every rim edge in one arc. Use the following connected pieces, permitting a final restriction to the component containing the arc. We specify their edges in the logical graph and use full original slots throughout.

Keep all chords with ends outside \(S_3\) on one arc, assigning shared-endpoint ties only once. Each component F of \(G-(C\cup S_3)\) having surviving C contacts all in one arc is assigned to that arc, again breaking ties once. Include no other F. Any incidence omitted at a C site outside \(S_3\) on this account is within \(d_3\) of an arc end, since all contacts of F have pairwise span less than \(d_3\). The same holds for omitted chords away from \(S_3\).

For an assigned F, restore its sites in \(S_1-S_3\) as needed, including their direct incidences to \(C-S_3\), declaring each of the restored sites in F charged. These are sites of only this one F. Its remaining components are precisely the E's in F. Ignore an E without contacts in \(C-S_1\). Omit also an entire E if all its contacts have been charged to one of the two station estimates, or to their union. The only costs of these omissions are at those contacts and the sites in \(S_1\). Since the charges on C count sites, arbitrarily many such E's at one contact are harmless.

For any other E, no site in \(R-T\) has a direct incidence to \(S_3\). Each hanging component touching \(S_3\) has either a failed fold or an exceptional long exit. Retain the parts of \(R-K\) reachable from \(T-K\) in this graph, together with their adjacent K sites and incidences. Keep edges between retained core sites. At the retained joints outside K restore every hanging component **not** touching \(S_3\). No exceptional long joint can be reachable, by construction of K. Every omitted hanging component touching \(S_3\) at a reachable joint therefore costs one of the already counted failed joints. Include all incidences from retained interior sites to \(S_1-S_3\), with the appropriate charged endpoints restored in F or on the assigned arc. Every such endpoint on C belongs to that arc by the assignment of F using contacts on \(C-S_3\). A joint in K is charged directly. If the sole contact of E lies on C the same rule treats E itself as a hanging component there. All direct incidences at C to \(S_3\) have either charged starts from the first estimate or starts in \(S_1\), apart from the retained rim edges.

Thus every uncharged retained interior site keeps all its stars. In particular at a high site of K or \(S_1-S_3\) the omission of a whole direction does not damage its retained neighbors. We keep their edges to that site. Restricting finally to the connected piece containing the arc cannot cause any additional loss at a retained site. The open off-C parts lie in assigned F's, each on just one arc. The pieces are disjoint apart from the allowed consecutive arc ends, and edge-disjoint even there.

For the [circuit tile inequality](circuit_tile_cut.md#the-cut-inequality) the total site charge is now
\[
    O\left((d_3+1)\lceil M/B\rceil+|S_1|+|K|+
            \#\text{failed joints}+\#\text{station starts}\right)=o(M).
\]
There are no uncovered rim edges, and \(B L^2=o(M)\). This contradicts that inequality and proves (1).

## Packing conclusion

For any a in (2), the [color and Menger step](vertex_tile_cut.md#from-the-cut-to-disjoint-crossings) gives a vertex set of size at most \(C L p(a)\) hitting all ears of span at least \(2a\), for an absolute C. This uses only the coloring of a-site bins and Menger on the original graph. In particular no single-scale loss estimate is used at \(2a\). If (2) fails for a sufficiently small c then these three sets meet (1) at \(d_i=2a_i\). This proves (2).

The estimates are written deductions with the stated dependencies, including the bare and price inputs. They supply neither an order on the private crossings nor a bound on the actual prices inside them.

## Finite controls

Run `python -B check_three_scale_cut.py`. The [control](check_three_scale_cut.py) exhausts the indicated one- and two-incidence joint graphs on up to five interior sites, checks the small reversal orders, and exercises the incidence restoration on random graphs with arbitrary status assignments for the three possible charges. Its [receipt](check_three_scale_cut.txt) also records the aggregate loss and exponent comparisons. The [earlier rounding control](check_vertex_tile_cut.py) covers the scaled interpolation in the station estimate. These tests check specific finite assertions and bookkeeping, and make no claim of formal verification.
