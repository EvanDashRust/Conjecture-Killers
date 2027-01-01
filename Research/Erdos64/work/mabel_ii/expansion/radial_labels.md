# An explicit matching of edges outside all triangles and pentagons

1 January 2027 UTC. This makes [the distinct-label conclusion](radial_free_edges.md#5-distinct-labels) effective without using the finite boundary program or any one-defect threshold. In particular, the statement below has **no exceptional small orders**. It uses [the analytic pentagon decomposition](radial_five.md#2-the-shared-paths), [the marked argument](radial_marked.md), its [finite table](radial_marked_check.py), and the [additional boundary checks](radial_labels_check.py).

## 1. Result at any region

Let G attain the minimum order of a finite simple graph of minimum degree at least three avoiding all dyadic cycle lengths \(4,8,16,\ldots\), with fewest edges second. Its high sites (degree at least four) are independent. Let F consist of all edges lying in **no triangle or pentagon of G**. For any vertex set U write \(B=\partial_G U\), and take any vertex cover J of the F edges with both ends in U. Then
\[
 \boxed{|U|\le C\,(|B|+|J|),\qquad C=3\,000\,000\cdot115^9.}    \tag{1}
\]
Thus when \(|B|\le |U|/(2C)\), every maximal matching of the indicated edges has at least \(|U|/(4C)\) members. In particular on the whole graph one gets \(n/(2C)\). No bound on incidence multiplicity is assumed, even for labels in both B and short cycles. The power nine in this proof is a fixed number of actual label enlargements.

## 2. A supported version of the marked theorem

In §§2–6 let G be a finite simple dyadic-free graph of order **at most** the ordinary minimum, with infinity allowed. Let H be a subgraph with independent high sites, without isolates, and with every edge in a triangle or pentagon of H. Let \(Z\subseteq V(G)\) be arbitrary. For all but at most q bivalents v of H, suppose there is a chosen edge \(v z_v\) of G **outside H**, with \(z_v\in Z\). The conclusion is
\[
                 |H|\le 2\,247\,180\left(q+115^9|Z|\right).        \tag{2}
\]
In particular Z may have sites of arbitrarily high degree in H. The mark hypothesis of [the earlier theorem](radial_marked.md#1-statement) required all tested paths to avoid four specified lengths. A path through a chosen label might fail that hypothesis, and the true contact sites cannot simply be removed from the short pieces. We keep them in H.

### Enlarging the label set

For an arbitrary \(Y\subseteq V(G)\) and a fixed \(D\in\{2,4,8,16,32\}\), a family of D-edge paths with distinct ends per path in Y and disjoint interiors outside Y has size at most \(2|Y|\). Indeed a repeated pair would close to a \(2D\)-cycle and any dyadic in the simple projection would lift to a physical dyadic with multiplier D. Any nonempty family omits some actual site from Y, so the projection is smaller than the ordinary minimum. It is therefore 2-degenerate, giving the stated bound.

Put \(Z_0=Z\). In round i, for each of these five lengths independently take a maximal such family at \(Y=Z_i\), and adjoin all the open paths to \(Z_i\) to obtain \(Z_{i+1}\). Then
\[
                |Z_{i+1}|\le115|Z_i|,\qquad 0\le i\le8 ,
\]
since \(1+2(1+3+7+15+31)=115\). A path of one of these lengths between different \(Z_i\) sites **cannot** have all internal sites outside \(Z_{i+1}\). A return to the same label with no other repetitions at a length of at least four would itself be a forbidden simple cycle. A length-two return along two different edges is impossible by simplicity.

Call a bivalent a mark if its chosen edge exists and it lies off \(Z_9\). There are at most \(q+|Z_9|\) other bivalents. There is no path entirely in \(H-Z_1\) between different marks of length \(2,6,14,30\). Appending their two chosen edges would contradict the first round. At a site \(s\in Z_i\), a path from s to a mark, off \(Z_{i+1}\) except for s and of length \(1,3,7,15,31\), is likewise impossible for \(0\le i\le8\). The chosen edge at the mark cannot be its last H edge.

## 3. Removing a bounded number of local exceptions

Use the same pieces K, seams and shared sites S as in [the marked proof](radial_marked.md#2-local-pieces-and-the-finite-table). Distinct K intersect only at high sites of H. Pay for every K containing an unmarked bivalent. Their summed orders are at most \(13(q+|Z_9|)\). To verify the local count in the presence of \(Z_1\), recall that two bivalent marks at a common neighbor are impossible. If that neighbor lies off \(Z_1\), use the first-round prohibition on two steps. If it lies in \(Z_1\), even a single incident mark gives the prohibited one-step approach in the next round. Thus all counts for the unbounded templates in [the marked reduction](radial_marked.md#2-local-pieces-and-the-finite-table) apply. In particular no unpaid piece comes from a triangle class, from three or more returns at one shared path, or from two shared paths.

All remaining K have order at most nine. Pay for those with a site of \(Z_9\) that belongs to no other K. This costs at most \(|Z_9|\) pieces. We next pay for those containing at least two shared sites from \(Z_9\). The following estimate is necessary here because different K can meet even outside \(Z_9\).

In every one of the remaining three templates any two shared high sites have an actual K path of length two or four. This finite assertion is checked **without any mark path restrictions**, using the [raw rows](radial_labels_check.py). For each K meeting \(Z_9\) at two such sites choose one pair and one such path. On the chosen two-step paths the middles are adjacent to high sites and therefore private. They lie off \(Z_9\) by the previous payment. Thus these count at most \(2|Z_9|\). On the four-step paths the first and last internal sites are likewise private and off \(Z_9\). Select one path for each distinct middle site outside \(Z_9\). This gives at most \(2|Z_9|\) such different middles by projection at four. Now use the two halves of **every** four-step path at once, as two-step paths on the enlarged set of \(Z_9\) and all those middles. Their interiors are private even relative to the new labels, by disjointness within each path and by uniqueness of the first and last open sites to that piece. Thus the number of four-step paths is at most \(3|Z_9|\). This bounds by \(5|Z_9|\) the number of pieces paid in this step.

The total order of paid pieces is therefore at most
\[
                     A=67(q+|Z_9|).
\]
Every unpaid piece meets \(Z_9\) in at most one site, and that site must be a high shared label. No graph is changed at this step. Paid pieces and all their contact sites remain present in H.

## 4. Boundary pieces and the other two types

Divide unpaid pieces as follows.

* Ordinary clean pieces have no site in \(Z_1\) and no marks.
* Ordinary marked pieces have no site in \(Z_1\) and at least one mark.
* A boundary piece contains a site \(s\in Z_1\), its unique site of \(Z_9\).

For the ordinary pieces [the entire finite table](radial_marked.md#2-local-pieces-and-the-finite-table) holds by the first round. In a boundary piece use just the prohibited mark paths **avoiding s**, and prohibit approaches from s to a mark of lengths \(1,3,7,15,31\) by the next round. These tests exhaust the needed local data.

The [boundary verification](radial_labels_check.py) starts with the [same three templates](radial_marked.md#replaying-the-table), enumerating the short-edge positions, triangle roles and shared high sites before any tests on mark paths. There are 1,002 raw rows. In the check of §3 every pair among the indicated high contacts has a two- or four-step passage (942 tests). For a boundary piece choose any one of its shared high sites as s. After the two tests just described there are 61 rows, 57 with no marks. The four others all have, up to relabeling, the graph consisting of \(012,0342,0562\) as paths, with one triangular seam at edge 34, center \(s=4\), contacts 1,4,5 and mark 6. For this graph the full approach mask to s is \(245\). In particular this piece also satisfies the ordinary table on the **inside of the one piece**. The extra case does not require the two-arm test through s for marks of different pieces.

Consequently each boundary piece has three shared labels, and between any two it has a menu of maximum at least twice its minimum. Two distinct unpaid pieces can have at most one common site. For two ordinary pieces use the original proof. With a boundary piece and just two common sites, the two menus sum to a set containing four or eight, without any use of mark tests through s. With three, the original three-contact test only used actual dyadic cycles. All boundary menus and ordinary transit menus have minimum 2 or 3, maximum at least 3 and successive gaps at most two.

Write A' for the menu in a boundary piece from s to another shared label. These particular menus are
\[
              234,\quad2345,\quad23456,\quad3456,
                             \quad2356,\quad346
\]
in the digit notation of [the local table](radial_marked.md#2-local-pieces-and-the-finite-table). For a direct passage to a marked neighbor at that second label, A' plus its mark-approach mask plus one always contains a dyadic of at most 32. This is a six-by-seventeen finite addition test in the verifier. We specify next how all of these paths avoid the required labels while being used.

## 5. Testing through ordinary clean pieces

Retain the incidence forest of **ordinary clean pieces** and their shared high sites, denoted by F'. The proof of [the ring test](radial_marked.md#3-forbidden-rings-and-distances) applies. In particular a ring made of ordinary clean pieces and either one or two consecutive attachments is impossible, where attachments may be ordinary marked pieces or boundary pieces. The slack bound for two adjacent ordinary marked pieces still holds, since their union avoids \(Z_1\). A boundary piece has nonnegative slack for every turn, so even with a marked neighbor the combined slack is at least \(-2\). There is a clean interval to absorb all gaps whenever the ring has at least three pieces. Two-piece intersections have already been ruled out. This justifies all the nonintersection assertions in that ring proof for the new attachments.

Consider a path in the incidence forest between different labels with attachments at the two ends. As there, its chosen K passages, including those in both attachments, are private from one another except for the indicated consecutive labels. Also consider the case of two different attachments meeting at just one label, with no clean piece in between. We use this latter case at a boundary piece only at one of its two labels **different from s**.

### A root-label test on up to seven further pieces

Suppose the first attachment is a boundary piece \(K_0\) with label s. The next \(k\le6\) pieces \(K_1,\ldots,K_k\) are ordinary clean and the final \(K_{k+1}\) is another attachment. Then
\[
                 K_j\cap Z_{9-j}=\varnothing,\qquad
                                   1\le j\le k+1.                 \tag{3}
\]
Indeed suppose \(t\in K_j\cap Z_{9-j}\) at the first failure. It must be a shared label by §3 and cannot be the incoming label there. For \(j=1\) this uses \(K_0\cap Z_9=\{s\}\), and for later j it follows from the previous successes. Traverse \(K_0\) from s to the first junction, all preceding ordinary clean pieces and finally \(K_j\) from its incoming label to t. The path is physically simple by the ring test. If \(j=1\), the two price sets hit 4 or 8 by the boundary test. Otherwise there is at least one intervening clean interval, the gap bounds apply and at most the last piece has negative slack, at worst \(-2\). Thus a dyadic is attained. The minimum is at most \(3(j+1)\le24\), so one can take a dyadic at most 32. All internal sites are outside \(Z_{10-j}\) by first failure and the one-label rule in §3. The ends are in \(Z_{9-j}\), contradicting the corresponding projection round. This proves (3).

In particular the last attachment cannot be a boundary piece. For an ordinary marked final attachment use its actual approach to a mark and append the chosen edge to \(Z_0\). By (3) the resulting connection from s to that label avoids \(Z_2\) internally, since \(9-j\ge2\) up through the last piece. The end may be s, in which case there is a simple physical cycle. If \(k=0\), the direct menu test in §4 hits a dyadic. For \(k=2,3,6\) the intervening intervals absorb all gaps, and the total minimum is at most \(3k+7\), the maximum at least \(4k+8\). These ranges hit 16 at \(k=2,3\) and 32 at \(k=6\). This again contradicts a real cycle exclusion or the round from \(Z_1\) to \(Z_2\). Thus none of these cases occurs. In particular **no** ordinary marked or second boundary piece can meet the first at a label other than s.

With \(k=1\), consider an isolated ordinary clean piece all three of whose labels have attachments. If one is a boundary piece, the other two attachments must be ordinary marked by (3). With the fixed A' at the first attachment, at least one of the two outgoing clean turns hits a dyadic with every possible final mark mask and its extra edge. This is the one-clean-piece test of the [verifier](radial_labels_check.py). For detail, the only arithmetic failures of a single such transit are A' equal to \(234\) with clean menu \(3456\), or A' equal to \(3456\) or \(346\) with clean menu \(234\), all with final mark mask \(34\). At a given clean piece neither of the two required exceptional clean menus occurs twice. This proves that no boundary attachment occurs in the fully supported isolated case.

## 6. Completing the count

Call a leaf label of F' paid if it meets a paid piece. There are at most A such labels. Every other leaf has one of the two attachments. When they are both ordinary marked, the prohibitions in [the marked distances](radial_marked.md#3-forbidden-rings-and-distances) are unchanged, since the paths between marks avoid \(Z_1\). If at least one is a boundary piece the tests of §5 give the same prohibitions, even at every three-step choice of clean turns. Thus [the tree count](radial_marked.md#4-counting-every-nonsingleton-component-of-f) applies to all nonsingleton components. Also pay for every isolated ordinary clean piece with a paid leaf. The total number of paid ordinary clean pieces is at most \(110A\).

Let Y consist of all shared labels at the original paid K or these paid clean pieces, so \(|Y|\le331A\). By §5 every remaining isolated clean piece uses only ordinary marked attachments. Its table and disjointness argument are exactly [those at isolated clean pieces](radial_marked.md#5-the-isolated-clean-nodes). A label here cannot receive a further boundary attachment. Every boundary piece needs another piece at either of its two shared labels different from s. The last assertion of the root-label test leaves only paid pieces or ordinary clean pieces at such a label, and the isolated case excludes all unpaid clean ones. These labels therefore belong to Y. No two boundary pieces can use the same one, so there are at most \(|Y|\) boundary pieces.

At a label outside Y touched by an ordinary marked piece, all other pieces are now ordinary marked or unpaid isolated clean. Indeed any site in a boundary piece not already covered by the preceding payment is its s, which lies in \(Z_1\). Hence [the balance at high sites](radial_marked.md#6-balancing-at-high-sites) applies unchanged. It bounds the total number of ordinary marked and unpaid isolated clean pieces by \(10|Y|\). Here and at paid labels, the maximum of two ordinary marked pieces per label is valid since their entire K sets avoid \(Z_1\). Summing orders gives
\[
 |H|\le A+7\cdot110A+9\cdot11|Y|
        \le33540A
        =2\,247\,180(q+|Z_9|).
\]
This proves (2).

## 7. Returning to U and its actual exterior

Let G,U,B,J be as in §1, choosing \(J\subseteq U\), and set \(Z=B\cup J\). Use H equal to the union of every triangle and pentagon in G containing an internal edge of U. Keep just the incident vertices. Every H edge has a covering short cycle **in H**. As in [the actual-cut proof](radial_free_edges.md#4-the-actual-cut), every vertex of H outside \(U\cup B\) has two B neighbors. The total of these and the U sites with at least two B neighbors is at most \(2|B|\), using the two-step projection.

For every site \(v\in U-J\) with at most one B neighbor, every edge at v lying on a triangle or pentagon in G is in H. This holds even for an edge to B since a covering cycle must use another edge at v with both ends in U. If v is bivalent in H, it therefore has an unused G edge in F. Its other end is in Z by the vertex cover or the actual boundary. This is the required chosen edge. There are at most \(q=3|B|+|J|\) other bivalents, counting all exceptional sites and exterior labels.

Finally any omitted site in \(U-J\) either has two B neighbors or has all its edges in F. In either case it has two Z neighbors. At most \(2|Z|\) omitted sites of this kind occur by projection. Hence
\[
 |U|\le |H|+3|Z|
       \le\big(2\,247\,180(3+115^9)+3\big)|Z|
       \le C|Z| .
\]
This includes \(H=\varnothing\). The proof on the whole graph includes \(Z=\varnothing\) if the claimed cover is empty.

[The local boundary receipt](radial_labels_check.txt) and [the marked receipt](radial_marked_check.txt) verify the template and menu implications, including the new s-label tests. The label enlargements only charge actual physical path systems to distinct names, never multiplying a degree bound by the number of cut sites. This result enforces many edges outside triangles and pentagons. It does not force such edges to avoid longer cycles or give a lower bound on their jump at a prescribed root.
