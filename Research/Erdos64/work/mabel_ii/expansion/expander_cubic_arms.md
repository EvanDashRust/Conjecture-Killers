# A supercubic order bill at every compact expanding subgraph

1 January 2027 UTC. This upgrades [the long-arm argument](expander_outside_arms.md). The ambient graph itself need not be an expander, and the expanding subgraph may have any number of bivalents or sites with missing exterior incidences. The former difficulty was a private component with a long simple path but no large distance between its contacts. Here a short-residue test in the **entire folded region** resolves that case.

## 1. The lower bound

Let G be 2-connected, simple and dyadic-free, with at most one vertex below degree three and \(n\le2N\). Use a numerical one-defect cutoff N, allowing infinity. Assume [robust support](expander_covered_exits.md#1-robust-support-after-a-covered-edge-deletion) with
\[
                1/2<\beta,\qquad Q=1/(1-\beta),
\]
and [the cheap fixed residue lemma](expander_cheap_residues.md#1-statement) with the fixed-modulus local input there and the uniform exponent
\[
                  p=1/(1-\delta),\qquad q=1+p>Q .
\]
For example take the exponent \(\beta=1/2+(\delta/4)^2/10^5\) of [the signed comparison](signed_power.md#1-result) under its indicated uniform inputs. The strict comparison and fixed-modulus hypotheses are separate from the geometric compact-graph argument.

If **any** physical subgraph X of order h has vertex expansion at least \(\epsilon_0>0\) internally, then
\[
              \boxed{n\gtrsim_{\epsilon_0}
                        h^{1+Q}/\ln^{203Q}(2h).}                \tag{1}
\]
In particular \(1+Q>3\). A subgraph can be replaced by the graph induced on its sites since expansion cannot decrease. For a 2-connected minimum the result applies directly. At an ordinary cutvertex one may apply it within either true one-defect lobe.

There is also an additive conclusion. Define \(L=\lceil\log_2(2h)\rceil,\ r=\lfloor h/L^{200}\rfloor\), \(R=\lfloor r/L^3\rfloor\). For t such subgraphs of common order h in G with their ambient \((2D+10)r\)-neighborhoods **pairwise disjoint**, one has
\[
                               n\gtrsim_{\epsilon_0} t h R^Q      \tag{2}
\]
provided \(\ln n=O(L)\) with a fixed coefficient. In particular at polynomially related scales a family of \(\Omega(n/h^3)\) compact expanding supports at this separation is impossible. Large exterior regions may be shared outside the indicated neighborhoods; we do not assume they are disjoint.

## 2. The reference opening and all simultaneous costs

First prove (1) on a sequence with \(n=o(h R^Q)\), so \(\ln n=O(L)\). For the family version use \(n=o(t h R^Q)\) and the stated logarithmic assumption instead. Use [the compact outside-passage rules](expander_compact_offers.md#1-statement) independently on each X. The constants c,D there are uniform. Retain its graph P, exceptional sites Z, bounded s with an odd factor, potential \(\phi\) and skeleton T of bag size \(\Omega_{\epsilon_0}(h)\). Use the notation of [the enlarged openings](expander_outside_arms.md#2-the-long-paths-and-the-remaining-openings). In particular \(P^*\) is P without the first groups at anchors, \(O_f\) is the opening of a link f with poles a,b, and W ranges over components off \(P^*\cup Z\). Retain the entire enlarged \(J_f\), **without** removing the links that have long simple private paths. Opening size \(|O_f|\) is bounded by the constant \(m_0\) there.

The following exclusions cost \(o(h)\) links in the single test or \(o(th)\) over the family.

1. A nonprivate approach from an \(O_f\) site to a contact outside \(O_f\cup\{a,b\}\) fails the distance test at R, as in [the covered exit test §2](expander_covered_exits.md#2-choosing-just-the-useful-incidences). At a remaining f **each** such incidence has a continuation of price at most R. In the single case the bound there gives \(o(h)\) immediately.
2. Some private W has two contact incidences to \(P^*\cup Z\) whose internal ends have W-distance at least R. Keep one such W per f. Use [the covered private test](expander_covered_exits.md#3-a-private-opening-at-large-contact-diameter), including the possible omission of at most \(|Z|=o(h)\) bridges.
3. The size of \(J_f\) exceeds \(h^{q'}\) for \(q'=(Q+q)/2>Q\), or reaches \(N/4\), or its opening contains an original G-low site. For the single test these cost \(o(h)\) by privacy and order.

For a single X go directly to §3. For the additive form (2), the same three bounds require care: a large private W in one test could pass through another test, and the rank comparison at many labels has to be taken just once. The precise valid disjointness condition and proof are given in §5.

## 3. Fold every private region before asking for a short price

In each \(J_f\) restore all actual incidences from its opening to Z at a single folded site z, omitting z if there are none. Take no label incidence at a pole. A duplicate or new dyadic opens to a path between different real Z sites of power length, including two. On a matching of failed links the open parts are private and avoid Z. At any fixed price the projection gives a simple dyadic-free graph on Z by doubling and true lifting, with at most \(2|Z|\) edges by the strict comparison. There are \(O(\log n)=O(L)\) powers, **even when the length of a witness is much larger than r**. Thus both ends of a maximal failed matching cost only \(O(|Z|L)=o(h)\) anchors per compact test. Ignore edges meeting this cover.

The resulting graph F on the retained region, including z if present, is simple, connected and dyadic-free, of order \(v\le\min(h^{q'}+1,N/4+1)<N\) for sufficiently large h. It has \(O_{\epsilon_0}(1)\) low sites. Indeed every private W site has all its incidences in F, up to the successful single-label identification. The two poles, \(O_f\) and z together have bounded order; even nonprivate contacts there require no star assumption. Take the specified terminals
\[
                         T_f=\{a,b\}\cup\{z\ \text{if present}\}.
\]
They have a connected spanning subgraph of cost \(O_{\epsilon_0}(1+R)\). The two poles are joined in P. Each restored Z incidence is either right at a site of \(O_f\), or lies in a W with an incidence to this opening. In the latter case a path inside W from its selected Z neighbor to the end of that opening incidence has length below R by §2. In both cases one can reach either pole from the opening in P at bounded cost **without passing through the other pole**, since each component of the opening sees both ends. This proves the assertion and also gives a short approach to any prescribed last label edge.

Let C be the union of all simple proper \(T_f\)-paths in F. If its order exceeds the constant threshold in [the cheap-residue lemma](expander_cheap_residues.md#1-statement), that lemma gives some pair with all residues modulo s, on fixed terminal incidences and at prices bounded by
\[
       O_{\epsilon_0}\big(1+R+h^{q'/q} L^{1+p/q}\big)=o(r).       \tag{4}
\]
The modulus s belongs to a fixed finite set, so the constants can be taken uniformly. If the pair is a,b these are genuine through paths in \(J_f\) avoiding all labels by propriety. This contradicts rule 1 of [the compact interval proof](expander_compact_offers.md#1-statement). Otherwise one end is a pole and the other z. Restore the actual same last label site \(v_f\in Z\) on the whole list.

Two different such f using the same \(v_f\) are impossible. Keep the rich starting pole prescribed by the first list. At the second opening either pole can be used with the **same** \(v_f\), by the short approach just checked. Some choice gives two different usable starts, since at most one of the four pairs is inadmissible. The open supports are private, including any first groups used inside private W. The joined path has length \(o(r)\), its only Z site is \(v_f\), and by varying the first passage its corrected price can meet any recurring large power residue. This contradicts rule 2. Consequently at most \(|Z|=o(h)\) such remaining links occur per compact test.

We have proved that all the other C have **bounded order**, with no requirement that \(J_f\) itself have bounded order. The fixed-incidence part of the cheap-residue test was essential to this argument.

## 4. The last bounded through cores

Use the [flag and power-spoke proof](expander_outside_arms.md#3-which-vertices-can-see-a-different-opening) on the remaining links. We verify all changes in the price hypotheses.

* Every a,b transit in \(J_f\) is in C and has bounded cost. The through core K and all its prices therefore satisfy the same congruence modulo s by the first outside-passage rule.
* A flag still means an internal K site incident with a nonprivate component, or an internal K site with a hanging part containing such an incidence. The relevant incidence leaves from a site in \(O_f\). A hanging approach to it can be taken at bounded cost even if the hanging part was large: from this site follow its P connection to a pole and stop upon first reaching K. That site of K must be the unique joint. The approach in K to a flag uses at most the bounded order of C as well. The nonprivate approach costs at most R by §2, with the same bounded first-group correction at a third anchor. Consequently both sign tests fit the former price cutoff. Every exposed position is zero modulo g.
* A spoke to z meeting the through passage just at its internal position, when prefixed by either indicated part of that passage, is a proper pole-to-z path in F. Thus its entire price is bounded by the order of C. The folded decorations used at unflagged bivalents are real subgraphs of F and meet the same strict tests as before.

All hypotheses of [the zero-position spoke lemma](expander_zero_spoke.md) therefore hold. The [opposite-sign signature count](expander_outside_arms.md#4-the-remaining-power-spokes-and-the-one-site-exception) at price qualification \(2^{\nu_2(s)}\mid2w\) pays at most \(O_{\epsilon_0}(|Z|)\) further links per test. This uses actual flags and actual last incidences. As the end list of all excluded links and pole covers is \(o(h)\) in the single case, it would cover a skeleton of bag size \(\Omega(h)\), impossible. For the family, the same argument requires \(\Omega(th)\) covering cost in total, impossible if §2 costs \(o(th)\). This proves (1).

## 5. Accounting for the simultaneous tests

Assume the stated disjoint neighborhoods, one per compact test i. We may require \(P_i^*\cup Z_i\) to lie entirely within distance \(D r\) of \(X_i\). In fact X losses are in X; members of the auxiliary forbidden set farther away cannot occur on the tested short paths and need not be included. Let \(B_i\) be the closed \((2D+10)r\)-neighborhood. It is connected. Write \(S_i=P_i^*\cup Z_i\), \(S=\bigcup_i S_i\), so \(|S|=O(th)\).

**Private components.** The number of pairs \((i,W)\) where a component W of \(G-S_i\) meets a different \(B_j\) is at most \(2t\). To see it, contract the disjoint connected \(B_i\) in G, take a spanning tree, and retain its minimal subtree on the t contracted sites. For each i the number of the indicated components is at most the degree of its contracted site in the retained tree. Deleting \(B_i\) instead of \(S_i\) can only split the sets of other neighborhoods lying in one component, and the tree paths not using the ith node are actual connections after that deletion. The sum of degrees at the t specified sites is at most \(2t\) since every other node of this minimal subtree has degree at least two. In particular we may discard all links using one of these W as a **private** component, costing \(O(t)\) links in total.

All remaining used private components in different tests are disjoint. If one met another, a path from that meeting through the first to its own opening would miss the second test's \(S_j\), forcing the second W to meet the first \(B_i\). This is excluded. They are also whole components off S. Consequently their total volume, including all the open regions of the corresponding \(J_f\) but not their poles, is at most n. This proves the volume and original-low exclusions in §2, since \(Q<q'\), \(n=o(t h R^Q)\) and \(n\le2N\). The private contact-distance estimate of [the covered-incidence proof §3](expander_covered_exits.md#3-a-private-opening-at-large-contact-diameter) now uses t contracted \(P_i^*\) names and the different Z sites as further names. At most \(t+\sum |Z_i|=o(th)\) bridges need be ignored. Each other chosen W forces R cyclic edges inside itself in the common quotient representative. Thus their total count j satisfies
\[
                           jR\ll1+n^{1-\beta}(th)^\beta=o(thR).
\]

**Nonprivate components.** For every failed continuation at one chosen incidence per link f keep this incidence and let the original outside passage continue just to its first next S site. This retains at least R steps: a first contact from the same test was the original outside contact, and a hit from another test is farther than R by disjointness. In the components off S keep all these selected incidences. If any resulting component used only one such incidence, keep also its indicated next incidence. In each component with two or more selected incidences no additional edges are needed. Every other retained incidence in that component is at distance at least \(R-2\) inside the component from the W end of a selected one. For a pair of selected starts from the same test, they are from different openings and so give eligible outside targets for each other. For different tests use separation. For the added incidence of a single-start component use the original failed continuation or the same separation.

Keep the internal graphs of the different \(P_i^*\), deleting other unneeded edges at S. The edge deletion is covered by S. Consider the incidence multigraph between the t \(P_i^*\) names together with the Z sites on one side and the participating components on the other, using the actual retained incidences. Each component node has degree at least two. The number of bridges is at most twice the number of names: in a spanning forest remove any component node that is a leaf in that forest, since its one forest edge cannot be a bridge of the multigraph if its degree there is at least two. Indeed if its forest edge were a bridge, the side away from it containing that node would include another neighbor and the path in the tree to this neighbor would not use the bridge. This contradicts the leaf property. Now all remaining component nodes still have degree at least two and the elementary tree degree sum gives the claim.

The selected list has size \(O(th)\) by sparsity in the disjoint compact graphs. Whenever necessary restrict to a sublist of at most n having at least a fixed fraction of those coordinates for the rank test. A nonbridge selected incidence belongs to a simple multigraph circuit. Lift one such circuit using internal connecting paths at its different names and components. At a repeated contact of a turn take a trivial passage. Even in a parallel pair with coincident contact at a name the two distinct long-separated ends in the component give a genuine simple cycle. Thus each selected nonbridge coordinate is nonzero on the actual cycle space. Its witnesses must spend at least \(\lfloor R/3\rfloor\) edges inside its component near the selected incidence, with disjoint initial parts by the distance comparison. The same covered support estimate as above gives \(o(th)\) such choices. Together with the bridges this proves the nonprivate exclusion across the family. This finishes (2).

## 6. Consequence for a physical width witness

Assume additionally the [terminal-majority inputs](expander_terminal_majority.md). Suppose a genuine 2-connected physical subgraph F of G has bag size at least h, measured low count \(O(h)\), and order \(O(h^{2+\eta})\) for the \(\eta\) in that test. Its incidences to the ambient graph outside F need not be full. Take a robust terminal list of size \(\lfloor h/3\rfloor\) inside F by [the width criterion](expander_width_carrier.md#1-a-width-lower-test-always-gives-terminals). The [compact extraction](expander_width_carrier.md#6-a-constant-expansion-region-in-the-concentrated-case) gives an expanding graph of order \(\Theta(h)\) inside F. Inducing on its sites in G preserves the lower bound on expansion. Applying (1) gives \(n\gtrsim h^{1+Q}/\ln^{203Q}(2h)\), without any ambient ball premise. This pressure remains valid even when the compact part has a positive fraction of actual degree losses in F. The same width consequence at a non-2-connected candidate follows by selecting a block of maximal treewidth and paying any exposed joint against an original low site or an omitted part of at least \(N-1\) sites.

The conclusion still depends on a measured order of the carrier F. A large well-linked list spread across a much larger induced region need not yet have such a small carrier with \(O(h)\) damage. Also n in (1) is the order of the original host, not the order of the compact part.

## 7. Finite controls and proof order

Run `python -B expander_cubic_checks.py` with NetworkX. The [script](expander_cubic_checks.py) checks short overlapping generators from 4,408 rooted tests with 27,304 marker moves, the bridge and overlap counts on 775 tree and incidence fixtures each, and the separation of Q and q at 400 rational parameters. [Receipt](expander_cubic_checks.txt). For the contact and modular controls also see [the zero-flag tests](expander_compact_checks.txt).

The restart order is [compact offers](expander_compact_offers.md), [the zero-position test](expander_zero_spoke.md), [ordinary outside arms](expander_outside_arms.md), [covered exits](expander_covered_exits.md), [the fixed-residue lemma](expander_cheap_residues.md), then §§2–5 here. The first three give (1) there at exponent \(1+p\) independently of the later robust support and fixed-modulus inputs. The finite scripts test separate combinatorial inequalities, not the entire analytic implication.
