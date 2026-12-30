# Pass 529 — Excluding a concentrated bank of three- and five-step sectors

30 December 2026 UTC. This targets the **concentrated-degree / bounded-sector branch** of Mabel's [degree split](https://github.com/EvanDashRust/Conjecture-Killers/blob/568ca6b0e83a87266525f06e3281103fd36679f2/Research/Erdos64/work/astra63/degree_regimes.md). The goal is a local contradiction even if most occupied paths have bounded length and the free labels have enormous degree. We prove a fixed-radius forcing lemma for a mixture of three- and five-edge sectors, with no degree bound in the local proof. A separate capacity inequality controls the number of three-edge sectors in any bank of bounded or unbounded sector lengths. The general short-sector branch with longer sectors remains open.

## 1. Actual power returns to the labels

Let G be finite simple dyadic-free with order at most the one-defect minimum N. Take an actual nonempty label set H of h vertices, containing the deficient sites (all sites of ambient degree below three). Assume the physical ordinary part is nonempty. An H,H-sector of length e is an actual path of e edges between two H labels with nonempty open interior disjoint from H. Equal endpoints are permitted only as an actual simple cycle visiting that H site once. The interiors of the selected sectors are vertex-disjoint, and the sector edges are distinct. These hypotheses hold for the bivalent H,H sectors of the even optimizer: their actual interiors have degree two in F, not necessarily in G. Extra physical edges outside F are retained in G.

Use actual returns between H labels, with open interiors outside H. A loop return is the simple cycle just described. Fix the power set \(\{2,4,8,16\}\). Choose an inclusion-maximal bank of **mutually disjoint open interiors** of such returns of these four lengths. In a fixed length class Q, a loop at a label is impossible since it is a physical Q-cycle (at Q=2 a simple graph has no such loop). Two paths of that same length connecting the same unordered pair of labels form a simple cycle of length 2Q, also impossible. A simple dyadic circuit of the projected graph on H lifts to a physical dyadic by the common multiplier Q. As \(h<N\), the projected simple graph must be 2-degenerate: any nonempty subgraph of minimum degree at least three would be a strictly smaller dyadic-free graph in the one-defect comparison class. Hence the class has at most 2h members.

The union X of the bank's open interiors therefore satisfies
\[
                        |X|\le 2h(1+3+7+15)=52h.               \tag{1}
\]
By maximality, no further return of the specified lengths has open interior wholly outside X and H.

Call an ordinary site outside X **marked** if it has an edge to H. In the physical residual graph \(J=G-(H\cup X)\):

* every marked site has exactly one neighbor in H; two distinct neighbors would give a new two-edge return;
* no two distinct marked vertices are joined in J by a simple path of length 2, 6 or 14; adjoining their two H incidences gives a new return of length 4, 8 or 16, or an actual forbidden cycle if the H labels agree.

Neither statement is a restriction on arbitrary walk length: the paths must be simple. In particular the subgraph of edges between marks has maximum degree one, and every vertex of J has **at most one marked neighbor**. All physical four-cycles are already ruled out independently of the maximal bank. These elementary constraints suffice for the main local theorem; no tree structure of J is assumed.

## 2. Fixed-radius obstruction to pure three/five sectors

Suppose \(\mathcal S\) is any bank of actual H,H-sectors of lengths **3 or 5**. We call these good sectors. Let \(B_0\) be all ordinary vertices of G not in their interiors. After choosing X in §1, discard every good sector meeting X, placing its entire open interior in a set B along with \(B_0\cup X\). Thus
\[
                    |B|\le |B_0|+4|X|\le |B_0|+208h.           \tag{2}
\]
Indeed X outside the good sectors was already counted in \(B_0\); a touched good sector has at most four open vertices. B is disjoint from H. Work with graph distances in \(G-H\), **not** paths that shortcut through H.

**Theorem.** Every vertex of \(G-H\) lies at distance at most seven from B. In particular if G has maximum degree at most \(\Delta\) on its ordinary vertices, then
\[
                   |V(G)-H|\le \left(\sum_{i=0}^{7}\Delta^i\right)
                                   (|B_0|+208h).               \tag{3}
\]
No assumption that the sector bank covers all ordinary sites or that the sectors are all in a single even graph is used. The term \(B_0\) explicitly charges the uncovered and longer-sector sites. The local fixed-radius conclusion will also apply with uniformly integrable degrees instead of a maximum degree bound.

### Three-edge sector

A surviving three-edge sector has ordinary sites a,b, both marked and adjacent. Since a has full degree at least three, it has an additional neighbor beyond b and its sector H incidence. That neighbor cannot be in H (the two-edge-return test). It cannot be another surviving marked site, since b and that site would have a length-two connecting path through a. If it lies in another good sector unmarked, that vertex has an adjacent mark from its own sector (verified for five-edge sectors below), again giving a length-two mark path. It cannot be an unmarked site of its own three-edge sector since there is none.

Thus a has a neighbor in B. The same argument applies at b. We only need the weaker conclusion that every three-edge sector is close to B. The argument does not require a spare matching: any number of extra edges at a site is allowed, provided at least one exists.

### Five-edge sector: forced spares in a pure neighborhood

Number a surviving five-edge sector's four interior sites in order \(a,u,v,b\), where a,b are marked. The interior sites u,v **cannot** be marked: an additional H incidence at u would give marks u,b joined by the two-edge path \(u,v,b\). The v case is the reverse. Thus u has exactly the one marked neighbor a within the sector and v has b.

We prove there is no such sector all of whose sites have distance greater than four from B. In its ordinary radius-four neighborhood every vertex belongs to some intact good sector, as no B site can occur there. At any five-sector mark within distance three of the original sector, there is a physical spare incidence. It must lead to a different five-sector mark: H would give a second H contact; a three-sector mark already has its marked neighbor; an unmarked good site already has a distinct marked neighbor. If the spare is the opposite mark of its own five-sector it creates a four-cycle using the three-edge interior segment. No neighbor in B is possible at this distance. Its unique spare mark partner is denoted M(a), M(b), etc. Uniqueness and reciprocity follow from the maximum-degree-one constraint among marks; a shared mark partner is itself forbidden. This reasoning does not assume that marks have degree three in advance.

An unmarked own-sector site u or v requires a further incidence beyond its own two sector edges. Its extra neighbor must be an unmarked site of a different five-sector, because it already sees its own mark, cannot be adjacent to H (as proved), and cannot attach to B in the tested neighborhood. Simplicity forbids reusing the internal edge uv.

Take a spare edge \(u w\), where w is one of the two inner sites of another sector. Write that sector in order \(c,w,w',d\), with c adjacent to w. All four marks \(a,b,c,d\) are distinct. Their spare mark partners exist as above; c,d are within three ordinary steps of the original sector and their spare endpoints within four. If \(M(a)\ne d\), then the real path
\[
                   M(a),\,a,\,u,\,w,\,w',\,d,\,M(d)
\]
has length six and distinct marked ends. Its five internal sites are all distinct. The unmarked interior sites lie in two different sectors, \(M(a)\) and \(M(d)\) cannot coincide since the mark partner is a matching, and neither can repeat a or d unless \(M(a)=d\). Thus it is a forbidden mark-path. We conclude
\[
                            M(a)=d .
\]
Reverse the roles of the two sectors across uw. The same test gives \(M(c)=b\).

Now take the required spare edge from v to some other five-sector inner site w2. Its sector in the orientation starting at the inner contact w2 has far mark e. By the same forced-pair test at v and w2, \(M(b)=e\). But \(M(b)=c\) from the preceding edge uw. Therefore w2 lies in the sector \(c,w,w',d\), and must be its inner site \(w'\), since c is the far mark from that contact. The four actual edges
\[
                         u v,\quad v w',\quad w'w,\quad w u
\]
form a square. Contradiction.

Thus no surviving five-sector is at distance greater than four from B. Its interior diameter is three even when the two H labels agree, so every site of it is within seven steps of B in \(G-H\). Three-edge sectors also satisfy this; all other ordinary sites belong to B. This proves the theorem. Equation (3) is the elementary radius-seven neighborhood bound; it needs a bound on degrees off H only.

There is no assertion here that all short-cycle cell types from Pass 526 are covered by these sectors. They are actual trails of lengths exactly three and five between the high labels, and this proof uses their internal path positions, not a quotient cycle enumeration.

## 3. Consequence in Mabel's concentrated-degree regime

Use a growing embedded graph sequence in degree_regimes.md, with original defects included in H, \(h=o(n)\), and degrees uniformly integrable on the ordinary part \(G-H\). This is the concentrated case after the ambient-degree truncation, with optimizer mass \(m=\Theta(n)\). In this case an \(o(n)\)-set of ordinary sites has total degree \(o(n)\), and its fixed-radius ordinary neighborhoods have order \(o(n)\) by iteration. If all but \(o(n)\) ordinary vertices lay in a bank of actual three- or five-edge H,H sectors, (2) would give \(|B|=o(n)\). The theorem would imply \(|G-H|=o(n)\), a contradiction. So **three- and five-edge sectors cannot exhaust the concentrated source**, despite unrestricted degrees and repeated visits at H and even if the mixed promotion cost from Pass 528 is unaffordable.

More quantitatively the same fixed-radius argument forces a positive fraction, along any proposed sequence with concentrated H as above, of ordinary vertices outside three/five sectors: otherwise a subsequence with their missing fraction tending to zero would contradict it. The positive fraction can depend on the degree-integrability profile. The statement includes nonoccupied vertices in the exterior fraction. It does not prove that all longer sectors are rare. Also sectors whose length is a power in the test set are negligible as a bank by §1, so the remaining configurations must use longer nonpower sectors, other occupied structures or a substantial exterior not covered by short sectors. This is a strict exclusion of a short-sector branch, not an absolute order ceiling for the actual original graph.

## 4. A capacity bound for three-edge sectors in a general sector bank

Now allow the selected sector bank \(\mathcal T\) to use arbitrary lengths. Keep the same maximal path bank X from §1; place all ordinary sites outside this bank of sectors, and all sites in every sector meeting X, in a bad set \(B^*\supseteq X\) disjoint from H. A loop sector still has a well-defined linear interior listing, by choosing either of its two orientations at the repeated H endpoint. Only sectors wholly avoiding X are used for the geometric count.

For each surviving three-edge sector choose one of its two marked sites a, let b be its marked mate, and choose a spare physical edge at a. If the spare edge meets \(B^*\) charge it to the chosen a, which is in the ordinary neighborhood of \(B^*\). Otherwise its other end u cannot be in H, cannot be marked, and lies in the interior of a different retained sector (the other internal vertex of its own sector is already its neighbor). Distinct chosen three-sectors give distinct a and distinct u: if two had the same u, the two marked a's would give a length-two path in the residual graph. Since a is adjacent to b, a H-to-u approach using the new spare edge can have either length two or length three; use its own H label at a, or approach through the H label at b and then the a b edge. If the two H labels coincide these are still separately valid choices. The new path avoids other H sites internally.

Let the receiving sector have length e and let the ordinary site u have position \(j\in\{1,\ldots,e-1\}\) counted from the first H label. Its two H tails cost j and e-j. Real paths using either tail and either approach have lengths
\[
                         j+2,\ j+3,\ e-j+2,\ e-j+3 .
\]
All are simple paths with interiors off H and X, because the donor cell and receiving cell are disjoint and the chosen spare edge is their only required join. If the ends agree they are simple cycles. None can be one of 2,4,8,16. Thus the allowed positions are
\[
        A_e=\{1\le j<e:\{j+2,j+3,e-j+2,e-j+3\}
                                      \cap\{2,4,8,16\}=\varnothing\}.
\]

Furthermore two such chosen contacts at positions i<j on the same receiving sector come from **different** three-sectors, since only one spare edge was chosen per donor. Join their two approaches by the intervening receiving rail of length \(j-i\). Either choice of either external approach is independent, giving real lengths \(j-i+4,j-i+5,j-i+6\). All their open supports avoid H and X. The positions therefore cannot differ by any of
\[
                             \{2,3,4,10,11,12\}.
\]
(Identical positions were already excluded.) This is a finite one-dimensional capacity problem, independent of ambient degrees and arbitrary sharing of the physical labels H. It does not assign multiple occurrences of any one H site in a cycle: the constructed path has just its two labels as endpoints.

Let \(a_e\) be the largest size of a subset of \(A_e\) avoiding those differences. A finite DP with the previous twelve occupied/unoccupied positions as bits computes \(a_e\) exactly. A simple bound valid for all e is \(a_e\le (e-1)/3+2\): from the forbidden distances 2,3,4, a cluster of consecutive positions has at most two, and successive clusters must have gaps at least five between their nearest members. The additional excluded distances and tail restrictions improve the exact cap.

We obtain the global inequality
\[
 \#\{\text{surviving 3-sectors}\}
      \ \le\ |N_{G-H}(B^*)|+
                 \sum_{S\in\mathcal T,\ S\text{ survives}} a_{|E(S)|}.    \tag{4}
\]
Here \(N\) is the ordinary open neighborhood; the first term counts distinct chosen marks adjacent to a bad vertex, regardless of degree at that bad vertex. No demand is counted twice. The sum includes no receiving capacity for lengths with \(a_e=0\), in particular e=2,3,4,5,9. The exact values for lengths 6 through 16 are \(1,2,1,0,1,2,3,4,4,4,2\) respectively. This strengthens the bare requirement that a three-sector must connect somewhere else: the receiver has a specific sparse set of allowed positions. It is applicable even when the remaining sector lengths are not all comparable and when many sectors have the same external labels. It is a necessary contact condition, not sufficient to rule out all dyadic-free assemblies.

## 5. Current scope and latest complementary work

This pass deliberately addresses the concentrated short-sector obstruction left outside the growing ordinary-rail result. The finite proof excludes full three/five concentration and gives a capacity ledger for mixed lengths. Extending the fixed-radius contradiction to all bounded sector lengths or coupling (4) to an independent restriction on the lengths of receiving sectors is the missing step on this branch.

Separately, Mabel's new commit 02beb90 has substantial progress toward the price bounds: the [folded T3 theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/02beb9056c72bea116f36bcdf6235a46655e11a2/Research/Erdos64/work/astra63/folded_t3_count.md) proves \(m\le C L^{200}(|3K-K|-1+d+1)\) for its embedded dyadic-free folded-apex comparison without raw intervals. [Unmerged T3](https://github.com/EvanDashRust/Conjecture-Killers/blob/02beb9056c72bea116f36bcdf6235a46655e11a2/Research/Erdos64/work/astra63/unmerged_t3_count.md) extends it with \(m\le L^{250}(|3K-K|-1+d+h+1)\) for h actual deleted labels, without assuming their joint identification is safe. The [batch-gain lemma](https://github.com/EvanDashRust/Conjecture-Killers/blob/02beb9056c72bea116f36bcdf6235a46655e11a2/Research/Erdos64/work/astra63/batch_gains.md) yields wide even progressions from many distinct ladder gains; [ancestral signatures](https://github.com/EvanDashRust/Conjecture-Killers/blob/02beb9056c72bea116f36bcdf6235a46655e11a2/Research/Erdos64/work/astra63/ancestral_signatures.md) and [ancestor progression](https://github.com/EvanDashRust/Conjecture-Killers/blob/02beb9056c72bea116f36bcdf6235a46655e11a2/Research/Erdos64/work/astra63/ancestor_progression.md) control some of the fees and widths when transporting these gains through actual nested comparisons. These are Mabel's written new results, not independently Lean verified here. They are potentially important for the next use of Pass 527 local target regions where multiple real boundary labels cannot safely be folded together.

[Controls](Pass-529-controls.js) and [receipt](Pass-529-controls.txt) verify the local forced matching pattern, test 4,000 synthetic full cubic three/five-sector fixtures and compare the finite contact-capacity DP against exact enumeration through e=20. None of the fixtures is claimed to be a dyadic-free minimum. The fixed-radius theorem has a direct written proof above; it does not depend on statistical enumeration. No unrestricted proof, counterexample, vertex ceiling or end-to-end Lean closure is claimed.
