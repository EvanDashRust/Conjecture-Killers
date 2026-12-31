# A finite set of odd parts suffices for every uniform low-degree bound

31 December 2026 UTC. Written application of [the marked expansion argument](window_vertex_transfer.md#3-expansion-and-a-bounded-palette). It uses no minimum order or witness computation. The palette sizes and density constants are not evaluated.

## 1. Compactness in the forbidden odd parts

Write \(\operatorname{odd}(l)=l/2^{v_2(l)}\). Let \(\Gamma\) be **any** set of positive odd integers containing 1. Call a finite simple graph \(\Gamma\)-free if none of its simple cycles has length with odd part in \(\Gamma\). Write d for the number of sites of degree below three.

Suppose every \(\Gamma\)-free graph has order at most \(C d\) for some finite constant C. Then there exists a finite \(\Gamma_0\subseteq\Gamma\), containing 1, for which every \(\Gamma_0\)-free graph has order at most \(C' d\), with \(C'\) finite.

This is a statement about positive linear loss, not just existence of some forbidden cycle in an exact cubic graph. A useful preliminary observation is that the hypothesis excludes every nonempty \(\Gamma\)-free graph of minimum degree two with at most **two** bivalent vertices. With one bivalent, identify the two exceptional vertices in disjoint copies, giving full minimum degree. With two bivalents, join copies in series by single new edges from the second terminal of one to the first of the next; if necessary start with a connected component having two bivalents. All these new edges are bridges. This leaves two bivalents at arbitrarily large order, impossible. With no bivalents the lower bound on d itself suffices.

## 2. Proof, including a marked variant

In fact there is a finite cutoff L and a positive \(\epsilon\) for the following marked statement. Let F be nonempty, simple and dyadic-free, with no cycle at **any** length j having \(\operatorname{odd}(j)\in\Gamma\cap[1,L]\). Let A mark any subset of its sites. Suppose no two different A sites have a simple path in F of length \(j-2\), at any \(3\le j\le L\) with \(\operatorname{odd}(j)\in\Gamma\). Then
\[
                        |\{v:d_F(v)+{\bf1}_{v\in A}<3\}|
                                      >\epsilon |F|.                \tag{1}
\]
Applying this with no marks and \(\Gamma_0=\Gamma\cap[1,L]\) proves §1.

Suppose contrary cutoffs tend to infinity and the left side of (1) is \(o(|F|)\). Use the same least H of order m and exposure b of [the vertex transfer](window_vertex_transfer.md#2-the-marked-formulation-and-the-bounded-alternative) with \(0<\beta<1/(8\max(1,C))\). If m stays bounded, adjoin the one new apex z at the A sites in H. The resulting graph is \(\Gamma\)-free eventually by the two finite tests. The number of low sites is at most \(b(H)+1\). If \(b(H)>0\) this contradicts \(m+1\le2C m f(m)\). If \(b(H)=0\), either there are at least two marks and this graph violates the preliminary observation, or H itself does. This proves \(m\to\infty\).

Use [§§3–4 of the transfer](window_vertex_transfer.md#3-expansion-and-a-bounded-palette) exactly as written, including the choices of S and \(\alpha\), except that \(A_0\) may be replaced by
\[
                           2+(C_2+1)(S+2).
\]
The pruning, common **odd prime** on robust links and charge on dirty sides use just dyadic exclusion in F, without any assumption on \(\Gamma\) other than this. In particular the common odd prime need not belong to \(\Gamma\). The exceptional count is \(o(r)\) by volume, r the robust count. The pole conflicts, clean sides and other terms in the count are checked as follows.

Apply [the simultaneous marks proof](window_vertex_transfer.md#5-simultaneous-marks-inside-a-small-side) at **all** lengths \(2\le p\le S+2\) with \(\operatorname{odd}(p)\in\Gamma\), using two also for a duplicate. Only a fixed list is needed. When two true labels occur, equal labels are impossible, as they would close the claimed p-cycle or duplicate a true incidence. A repetition on a pair of different labels would lift to a \(2p\)-cycle. A dyadic cycle in a simple projection at price p would lift to length p times that dyadic. Both lifted lengths have odd part in \(\Gamma\). This is where the all-multiples cycle restriction in (1) matters. A lifted cycle need not have length below L, but it has a forbidden odd part below L.

Thus every one-price projection is dyadic-free and has the same linear edge bound. At a mixed pair (a label in H and a formal A end), doubling uses an A-to-A path of length \(2p-2\), prohibited eventually since its price \(2p\) has the same odd part. This gives the common-apex test on clean interiors for the whole class \(\Gamma\). In the one-site or two-bad-site count, if a fold is simple and \(\Gamma\)-free, prune the new apex if a leaf. A one-defect graph would result, impossible by the preliminary observation. These are exactly the exclusions and counts in that paragraph with the enlarged \(A_0\).

On a through piece with at least one good pole, a hanging component U behind an interior joint v is impossible. Indeed retain U and v, with all edges touching U in the piece. With at least two marks in U, include the fresh apex at these marks, and prune v if a leaf. The result is \(\Gamma\)-free by the test inside the clean side. All sites of U were full before this possible pruning, the new apex has degree at least two, and the loss at v costs at most one further bivalent. With at most one mark omit the fresh apex and prune leaves as in [the through proof](window_vertex_transfer.md#6-through-pieces-at-the-good-poles). At most two bivalents remain. Both cases contradict the preliminary observation. Now use the unchanged single-bad-pole argument there. It needs only the two-step restriction and exclusion of squares and octagons. The remaining paths of length three cost at most one at each good pole. [The same comparison of counts](window_vertex_transfer.md#7-the-contradiction-and-the-transfer) gives the contradiction. This proves (1) with its stated all-multiples cycle restriction and hence the unmarked compactness result.

## 3. Sharpening the mandatory window

Take
\[
                  \Gamma=\{1\}\cup
                   \{j>1\text{ odd}: j/D(j)<2/3\}
\]
where \(D(j)\) is the least power of two at least j. By [the all-length linear bound](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere) the hypothesis of §1 holds. Thus for one **fixed finite list** of odd integers \(j>1\) with \(1/2<j/D(j)<2/3\), every dyadic-free graph avoiding all lengths \(j2^k\) from that list has linearly many low sites. We may include 5 in that list. In particular every dyadic-free graph of minimum degree at least two with at most two bivalents contains a cycle of one of these lengths, by the same series argument.

This gives a fixed \(c<2/3\) in the strict window \(D/2<\ell<cD\) (take c strictly greater than the maximum ratio on the list). One may include the three-bivalent case apart from the triangle, in the connected class. Any exception to the list already has order at most \(3C'\). By the finite three-bivalent theorem itself it has some length in the original strict window. Include all odd parts of such lengths up to \(3C'\) in the fixed list before choosing c. None has ratio equal to \(2/3\).

The finite list is a restriction on the **odd parts**. The exponents k can be arbitrarily large in this argument. In particular it is not enough to know that a graph misses just the unscaled odd lengths on that list. No elimination of the list down to \(\{1\}\) is proved.
