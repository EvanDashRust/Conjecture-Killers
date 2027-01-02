# A terminal block at a growing modulus forces one high exterior vertex

2 January 2027 UTC. The two orientations of an internal position supply a difference even when the arm price is arbitrary. A short activated arm at a different opening supplies the other half of the visit at the **same real label**. The stopping count is logarithmic in the modulus. Here we only need paths of the original graph through two specified links or outside the old block.

## 1. Result and scales

Use a simple 2-connected dyadic-free graph G of order \(n\le2N\), with strict one-defect comparison. Let \(z\) count its sites below degree three. Use the data and inputs of [the stabilized terminal support](expander_terminal_congruence.md), including its [geometric hypotheses](expander_terminal_trials.md#1-input-and-working-domains), at
\[
        L=\lceil\log_2(2h)\rceil,\quad r=\lceil h^{1/2-\xi/2}\rceil,
       \qquad p\le h^{1+\xi/100},\quad 0<\xi<1/4 .
\]
Here p bounds the circumference of the support U. **No circumference bound on G** is assumed. Use [bounded private networks](finite_private.md#1-local-lemma), [frontier rank](expander_front_rank.md#1-lower-bound-for-any-edge-wave), and the [subset-sum argument](optional_batches.md#1-the-offer-lemma). At an integer \(d\ge3\) let \(\tau_d\) be the binary codimension of the span of G cycles of length at most d. Require
\[
          1+z+\tau_d=o(h/L^3),\qquad d\ln(2n)=o(r).              \tag{1}
\]
For instance at \(n=h^{O(1)}, z=o(h/L^3)\) use \(d=\lceil h^\epsilon\rceil\) with any small fixed \(\epsilon>0\) by [the fixed-power rank estimate](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start). At subpower z one may arrange \(d=h^{o(1)}\) by diagonal choice.

Use the final cleaned P, its central block B, the list Z outside P, and the integers \(s\mid H\) of the stabilization. We have \(|Z|=O(h/L^7)\), \(s\) with nontrivial odd part, and \(H\ll pL^3/h\). On any sequence with \(s\to\infty\), for **each fixed \(k\ge1\)** the following are necessary at large h.

* There is a set \(Y\subseteq Z\) of \(O_k(\ln(2s))\) actual sites. On at least \(c_k h/L^3\) **different links of B**, with a genuine passage chosen on each, at least a \(c_k\) fraction of all positions on that passage have short adjustable arms to Y. Every such arm has k independent unit changes in one bounded private network. Its length including all choices is at most \(R=C_k d\lceil\ln(2n)\rceil\). The open part misses the passage and Z. The starts are at nonzero positions as defined in §2.
* Arms on different indicated links are disjoint outside their final labels, even between alternatives. Starts on one link can have overlapping supports. One may take these links with disjoint poles. In particular **one** \(y\in Y\) receives such arms from at least \(c_k h/(L^3\ln(2s))\) links, so
\[
                  \boxed{\displaystyle
                 \deg_G y\gtrsim_k h/(L^3\ln(2s)).}              \tag{2}
\]
The open adjustable networks also lie off the corresponding passages and Z. There is no order bound on an entire private part.

For example, using [the short support](width_short_support.md) and [the bounded-modulus wave](width_wave.md#3-a-bounded-private-change-cannot-be-reached), at polynomial h and \(z\le1\) every such retained-width example must have a site of degree \(\Omega(h/L^4)\). Indeed bounded s is excluded by that wave using a fixed larger k, without needing \(p=O(h)\) once s is known to be bounded. In an edge-minimized one-defect minimum all neighbors of this high site are cubic except possibly its one bivalent, by edge deletion. No bounded-degree hypothesis is used for (2).

## 2. Confinement at the original block

Write \(g=s/\gcd(s,2)\). All anchor potentials here are reduced modulo s when needed. A selected passage C of an old link e between u,v has length \(\ell\le r+1\), with \(g\mid\ell\) and \(\ell\equiv\phi(u)+\phi(v)\bmod s\). A position i steps from u is nonzero if \(g\nmid i\). Its corrected coordinate is \(\phi(u)+i\). From the other end use its negative.

Consider a G path from a nonzero position, internally and finally off C and Z, of cost at most \(4R+4r+10\). It cannot meet B outside the open link e. Otherwise stop at the first such hit. A different anchor serves as the far end. At another opening take a passage there to the one pole usable with both old starting anchors after the two-link suppression, using [the common end choice](width_residue.md#3-a-common-exit-with-two-genuine-starts). Append either C flank at the start. These are genuine simple paths of price at most \(rL^2\) for large h, so the stabilized rule gives
\[
             2i-\ell\equiv\phi(u)-\phi(v)\pmod s ,
\]
impossible. The same assertion applies before a first hit of C or Z.

An arm here is a path from a nonzero position to Z through cost R with the open part missing C and Z. Different old links have disjoint such arms off Z. Indeed neither open arm can meet a passage of the other link by confinement. A first meeting outside Z would give a simple route between their starts by truncation at the meeting, and hence the same contradiction. Both statements apply to each alternative individually. In particular a used open site on a previously selected arm cannot block an arm on a different link. Arms from two different openings with a common label give a simple passage between eligible poles, by taking the corresponding flank at each end. All its B edges lie in just these openings.

No adjustable path with at least one unit change can run between two different sites of C from a nonzero start, internally off C and entirely off Z, with both lengths at most R. Both paths are confined to this opening at B. Replacing the interval on C between the two sites gives two simple permitted anchor transits missing Z and differing by one. This contradicts the first stabilized rule. Likewise C cannot traverse a bounded full private network with a unit change when that network has its open part off Z and the two poles, since then the unchanged C flanks permit both transits. Any site of B in such a private open set necessarily belongs to the same opening if the set meets C internally. We give the structural check for the private case. No anchor of B can lie in the bounded private interior, since deletion of its two contacts would separate that anchor from the terminal giant. Every internal B site lies on a real link passage through both contacts. Two different such links cannot share both contact sites. The same check will apply to a later retained opening.

## 3. Service on any list of old passages

Let a family of different old links have one fixed passage each, and put \(m=\sum\ell\). Different passages can share poles. Call a position served if it is nonzero and has an arm of §2 offering k changes with fixed ends in one bounded private open network disjoint from C and Z in its interior, and all offered prices through R. Provided
\[
                        1+z+\tau_d+|Z|=o(m),                    \tag{3}
\]
at least a \(c'_k\) fraction of all positions are served. Moreover any sublist of passages failing at a sufficiently small fixed fraction has summed length
\[
                           O_k(1+z+\tau_d+|Z|).                 \tag{4}
\]
Here and below constants can depend on the fixed geometric inputs.

We adapt [the local wave](shared_anchor_local.md#2-the-localized-wave), spelling out the stops so that the number of excluded B sites is not charged. Suppose a sublist has at most \(\epsilon_k m\) served positions and \(m>A_k(1+z+\tau_d+|Z|)\), for small fixed \(\epsilon_k\) and large fixed \(A_k\). Seed F by **all** its C edges. There are at most \(m/g\) components and at least \(m-m/g\) different internal sites. Block every zero position, at most \(2m/g\) sites including all poles, and every served position. Call all C sites and Z terminals. An added edge will have a witness from a nonblocked C position to a different terminal, with no terminal internally and of cost at most \(jd\) after j rounds. The original edges need no witness.

At any F site with a missing G incidence except Z and the blocked positions, use a d-short simple cycle making a mixed turn from a present edge through a missing edge, if available. From the site follow the new side to the first other terminal or, for an added old edge, also stop at any other site of its old witness. This happens before returning by the other old incidence. For an original edge at a nonblocked position the new portion is itself a witness. At an old witness hit use the replacement between the two hits. At a new terminal use the old approach from the nonblocked start and the new portion, or just the new portion when the current site is itself a nonblocked C position. The paths are simple, and in the replacement case the opposite end stays fixed even when a hit is at the original start. Add just these portions simultaneously, using previous-round witnesses. All added edges stay in components containing seed sites. By §2 any witness ending on C stays within the same chosen passage's link at B, since another C passage could only be met at a forbidden other opening or an already counted pole.

If b sites of F lack a G incidence, [frontier rank](expander_front_rank.md#1-lower-bound-for-any-edge-wave) gives edge gain at least
\[
                     b/4-O(m/g+\epsilon_k m+|Z|+\tau_d).
\]
When \(b\le\lambda_k |V(F)|\), mark those sites, all original lows, Z and blocked positions. The [bounded private lemma](finite_private.md#1-local-lemma) applies for sufficiently small fixed \(\lambda_k,\epsilon_k\), sufficiently large \(A_k\) and growing g. A network meeting a chosen passage on an open site is excluded by §2. Otherwise a witness at one of its open edges crosses it between its two contacts. The adjustments in that witness keep all its terminal restrictions. An end on C is excluded by the one-unit test, and an end in Z would serve a nonblocked start. This uses the original network stars in G, and the bounded extra cost fits R by the choice below.

Consequently until the private test the edge gain is at least a fixed fraction of the current order. Hereditary linear edge count for \(n\le2N\) gives multiplicative growth for at most \(O_k(\ln(2n))\) rounds. Choose \(C_k\) sufficiently large for all these rounds and a final bounded change. The contradiction proves (4), and (3) gives the positive fraction. An added edge does not itself have to miss the other, unselected, old passages. Confinement is exactly what allows it to stay in the test.

## 4. Later trials and actual availability of the arms

In the construction of [short terminal switches](expander_terminal_closing.md#3-short-exits-at-subsequent-switches), work after an initial genuine link query in P with its two contacts held. Before the standard residue and length phases we allow \(O_k(\ln(2s))\) further optional visits. At each of these steps the trial W is a fresh cleaned majority inside P off all held and new trees and all actual commitments, as in that construction. At these steps exclude **also** the supports of the earlier chosen visits, including any option still needed. The extra price and off-tree reservations from this phase are \(O_k(rL^3)=o(M_0)\). The whole set of held and new tree sites and commitments has size \(o(h/L^3)\) by [the scales](expander_terminal_trials.md#4-scales). All these estimates refer to the true occupied sites of P, and to individual paths off P.

The central block of W is contained in B. It is 2-connected and contains a cycle through \(\Omega(h/L^3)\) anchors by [the fresh cycle](expander_terminal_trials.md#3-a-fresh-cycle-and-a-short-tree-of-prescribed-capacity), whereas any old hanging part has at most \(16C_0L^3\) terminals and at most two deletions suffice to separate it from the majority. The [anchor inheritance](expander_terminal_trials.md#2-the-skeleton-and-short-connections) puts every W anchor among the old ones. Take a matching of \(\Omega(h/L^3)\) current links on this new cycle. Its chosen genuine through passages are portions of a simple physical cycle, with no pole shared between chosen links. Each consists of a string of **whole** old transits between successive old anchors. Distinct old transits on the cycle use distinct old links, since this cycle visits more than two old anchors. All old B sites in W's block in a used old opening belong to a single current link. Indeed a current passage through one of these old internal sites must use both old poles, and two different current links cannot meet in two sites.

We now discard \(o(h/L^3)\) current links to keep arm supports free. For every occupied P site, use the site itself in B or the sole B joint of its first-round group. Discard any current link of the list whose old transits include the old opening containing that site or joint, or whose old transits touch it as an old pole. Along the chosen cycle this costs at most two current links per occupied site. An arm from any remaining old transit cannot meet the occupied P sites. In B this follows directly from §2. For an occupied site off B in P, a first hit in its first-round group could be extended inside that group to its joint by a simple path of cost at most \(r+1\), by [cleaning](expander_terminal_trials.md#2-the-skeleton-and-short-connections). Trim at first group entry. The joint is neither on the chosen old transit nor inside its old opening, so this contradicts §2 as well.

Before this phase the initial query and all paths other than the optional visits are in P. At subsequent steps all previously occupied sites **outside P** are on the arms of the selected optional visits, including their final labels. Discard the current links using those previously chosen old openings, at most two per earlier visit. Other arms can meet those earlier arms only at the common label by §2. Thus any choice ending at a still fresh Z label, with the given k changes, is available off the occupied material. This argument does not require the candidate to avoid the unused earlier graphs.

A passage through a fresh repeated label between two such different current links qualifies as an optional step. To reach each actual station use either flank of the **current** chosen transit, so at its nonzero old station either sign of the old coordinate is still available. Indeed the old completed transits preceding it have the stated potential rule, with \(2\phi=0\). The two arms from different old openings are disjoint except at the label and miss all the other old transits on the two approaches. Current central-block visits are confined to the two indicated openings. Use [the enlarged hanging allowance](expander_terminal_closing.md#1-working-witnesses-and-free-joins) at every touched first-round joint as well. Even two versions of the passage together cost at most \(4(r+1)+4R\le rL^2\) for large h, so the allowed list suffices. No other opening is needed. At most one of the four starting pole pairs fails the eligibility test. The entire offered route has cost at most \(2(r+1)+2R\le rL^2\).

Install a selected route by the rank-two optional test, keeping the internal alternative and using both exits to protected trees. If two versions of this same external passage differing by one are required, keep both, with the same poles and final label. The two versions intersect the rest only at their ends, since the sampled suffixes can avoid their union and the ordinary parts avoid the same suppressed openings. The union still has order \(O(rL^2)\). The two versions are alternatives, never two successive visits. The exclusions and renewed trees at the subsequent steps use these actual costs.

## 5. A logarithmic number of labels

At each step let Y consist of the actual Z labels already selected in this phase, initially empty. On each current matching link choose **one** of its old transits as C, independently of station offers. Apart from \(o(h/L^3)\) links, each of these old transits has at least \(c'_k\ell\) served positions by (4) and (1). The \(|Z|\) term fits at every fresh trial because it is always the same original list. Drop any link on which some served position has a fresh offer whose label occurs on no other matching link in this remaining family. This costs at most \(|Z|\) links, since the chosen label is then confined to that one link. Keep potential partners on the original remaining family available for realizing a visit, even when a link was dropped for a different reason.

Work first modulo s. Let V be all corrected residues of single allowed visits through a fresh repeated label at this step, taking two served arms on different matching links, all their k-variable choices and all eligible orientations. Such visits need not avoid Z. If a served position i offers to a fresh repeated label, then
\[
                           2i\in V-V\pmod s .                    \tag{5}
\]
Indeed fix its partner, choose a common far pole working with both starting poles, and use either flank of the first current transit to the position. The difference of the two corrected residues is \(2(\phi(u)+i)=2i\), with no arithmetic requirement on either arm price. The same V contains consecutive residues if it is nonempty.

Choose a fixed \(0<\kappa<c'_k/8\). At a step with \(|V-V|<\kappa s\), on every surviving old transit at most
\[
                       (\ell/g)|V-V|\le 2\kappa\ell
\]
nonzero positions can have any fresh repeated offer. This uses the exact period g and \(g\mid\ell\). Thus at least \(c'_k\ell/2\) positions per transit have an actual k-adjustable arm to Y. It remains to prove that such a step occurs.

Otherwise use [the growth argument for optional batches](optional_batches.md#1-the-offer-lemma) with the following change. At the start of each batch install one permitted optional visit holding **both consecutive versions** and the disabled internal version. These residues include zero and two consecutive elements, so the subgroup generated by this batch is all of \(\mathbb Z/s\mathbb Z\). Until the batch attains at least \(\kappa s/2\) elements, the translate argument there gives a choice of one current v with growth factor at least \(5/4\), since \(|V-V|\ge\kappa s\). Install one genuine path and its internal alternative. This takes \(O(\ln(2s))\) steps per batch. With \(m_0=\lceil 2/\kappa\rceil\), add \(2m_0+2\) such batches. Each supplies a set of size at least \(s/m_0\) containing zero and generating the full group. By (3) of the batch proof addition either fills the group or adds at least \(s/(2m_0)\) new elements. Hence every residue modulo s is available. This argument does not require an individual v to generate the chosen target.

Now choose a dyadic \(M\in[2M_0,M_1/2]\). Take a selection of these visits giving its target residue modulo s, with the preliminary link query of residue zero. Keep the chosen prices fixed. In every provisional closure the corrected residues add because cutting at the chosen anchor ends leaves P paths with the original E rule modulo H. The stabilized subgroup can therefore supply the remaining multiple of s modulo H by [the stabilized selection](expander_terminal_congruence.md#4-actual-exterior-choices-and-cost-of-reservations). This step uses the stabilized **exterior offers** off every already committed option. The extra reservation cost in §4 fits the single operation budget. The [same final integer phase](expander_terminal_congruence.md#5-ordinary-prices-and-exact-finish) supplies one genuine cycle of length M. In its ordinary switches the divisibility check may disable all prior visits, including the present initial phase, as their internal choices are retained. Thus the physical contradiction forces the earlier stop, proving §1.

## 6. A density test on the actual residue sets

The concentrated case gives further restrictions without making other visits. Work at the stopped family, choose one receiving y for each served position assigned to Y, and take the strongly repeated label in §1 by counting one y per chosen link which occurs at at least \(c'_k\ell/(2|Y|)\) of its positions. There are at least \(c_k h/(L^3\ln(2s))\) such links at one y. The corresponding old passages have disjoint poles. At each such passage e let \(A_{ei}\) be **any sets** of actual arm prices to y through R satisfying the same open avoidance at each indicated i. They need not be the activated prices only. Put
\[
       S_e^+=\bigcup_i \big(A_{ei}+\phi(u_e)+i\big),\qquad
       S_e^-=\bigcup_i \big(A_{ei}-\phi(u_e)-i\big)
                         \quad\text{in }\mathbb Z/s\mathbb Z .
\]
Use the old anchors and the original stabilized P for this test. For each pair e,f at least three of the four sign combinations obey, simultaneously for every permitted dyadic M,
\[
           M\bmod s\notin S_e^\pm+S_f^\pm,\qquad
                  |S_e^\pm|+|S_f^\pm|\le s .                  \tag{6}
\]
Indeed each summand choice is a private arm with the genuine common label, and the appropriate old flanks extend them to the tested poles. Apply the original one-passage rule with Z allowed. Used labels in the *algorithmic history* do not constitute a prior reservation in this fresh test. The fixed sign exclusion gives the cardinality bound by reflection.

In particular, except for at most one link, at least one of its two signs has cardinality at most \(s/2\). And except for at most one link **no single arm position** can have more than \(s/2\) different residues, since that would enlarge both signs. A stronger count applies where both signs are small. For any one e take one i per different residue \(2i\bmod s\) among its indicated positions. Then
\[
                  \sum_{i\ \mathrm{selected}}
                         |A_{ei}\bmod s|\le |S_e^+|\,|S_e^-| . \tag{7}
\]
Each arm residue gives an ordered pair of the two signed values determining \(2i\) by subtraction and the residue by one coordinate. This is only counting, with no attempt to use both signs simultaneously.

The proof requires neither a power arm nor three independent passages through y. It leaves open the case of a high actual y satisfying all these simultaneous restrictions. The comparison uses only the order of G and its subgraphs at the original strict guards. The small-test constants are allowed to depend on k, which remains fixed independently of s.

## 7. At a power-scale modulus the multiplicity is at the stations

Assume additionally \(R=o(s)\). This holds, for example, at \(n=h^{O(1)}, z\le1,\ s\ge h^\lambda\) with any fixed \(\lambda>0\), using a sufficiently small fixed exponent in d. Then at the **same** Y we have
\[
                    \sum_{y\in Y}\deg_G y
                            \gtrsim_k s h/L^3,\qquad
                    \max_{y\in Y}\deg_G y
                            \gtrsim_k s h/(L^3\ln(2s)).         \tag{8}
\]

Here is the precise local restriction. Off one C and Z, no vertex w can be reached from three different nonzero C positions by approaches of length at most \(s/20\), each meeting C only at its start. Indeed take a tree of total length at most \(3s/20\) connecting the three starts in their union, with one incidence at each start. To ensure this last condition use just the three given paths and their first edges, connecting the interior neighbors to w off C. By §2 all their B visits stay in the old link, using \(s=o(r)\). For indices \(i<j<l\) the three tree pair lengths agree respectively with \(j-i,l-j,l-i\) modulo s by replacing the corresponding C section. The first two lengths minus the third equal twice the positive leg to the middle site j. This is a positive multiple of s but at most \(6s/20\), impossible. This argument needs no bound on \(\ell/s\) and does not assume that C is shortest.

Choose one arm and one realization at every selected station at the stop in §5. Its last incidence into Y is distinct across different links. Within a link each such incidence can be used at most twice by the preceding local restriction at its inward neighbor, counting a direct edge separately. This proves (8) since \(\ell\ge s/2\). In fact at least half the chosen arms may be taken with mutually disjoint open supports off Y, keeping one realization at each. If a chosen arm intersects arms from two other starts off C and Y, any one open site of the first can be reached from all three starts at price at most \(2R\le s/20\), impossible. Therefore intersections cost at most a matching, even on a single passage. For this version with all alternatives, use their unions meeting off C and Y. The distance from the first start to any site in the union is at most R, and two such sites in the union off C and Y can be joined off both ends at cost at most \(2R+O_k(1)\) on these particular armed paths, by the connected bounded open network and the common exterior. The possible intersections still cost a matching at \(R=o(s)\).

A further application is spatial separation. For one selected arm per start choose its first interior vertex off C and Z. Balls of radius \(\lfloor s/100\rfloor\) there in \(G-(V(C)\cup Z)\) on one passage have multiplicity at most two, and for different passages use the common deletion of the **union** of their C vertices. Then balls from different links are disjoint by §2. One can replace the first vertex by any interior site of the selected arm, using \(R=o(s)\). Only balls in the stated deletion are being compared. No assumption of full degree in those balls is made.

The [finite controls](radial_terminal_fan_check.py) and [receipt](radial_terminal_fan_check.txt) check oriented physical passages, losses in the pole test, adaptive batches, the residue injection, and the three-contact obstruction. They test these local operations independently of the asymptotic graph inputs.
