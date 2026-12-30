# Closing short links at their actual power stations

30 December 2026 UTC. A physical forcing theorem for **nonpower** link lengths between distant positions. It combines the parent construction of [signed projection](SignedTripodSaving.md), [the negative progression](negative_turn_bank.md) and the two-end supply at [the stopping ratio](two_power_prefixes.md). Its two essential inputs are the actual price at an end, and the long separation in comparison with the scale used to build the links. Arbitrary orders at both ends are allowed. The proof needs no arithmetic change on any individual link, and the stations can have receivers on the original rail.

## 1. Statement

Let \(0<a<1\) be fixed and put
\[
          d=2^{(\log_2 m)^a},\qquad
          B=2^{(\log_2 d)^{.1}},\qquad F=2^{(\log_2 B)^{.01}},
               \qquad U=2^{(\log_2 d)^{.5}} .
\]
Use integer roundings. Take a physical dyadic-free graph below the one-defect minimum, an ordered rail with \(O(m)\) sites and a label set H of at most \(m/U\) actual vertices. Allow the rail to be broken at \(m^{1-\epsilon}\) places for fixed positive \(\epsilon\). All intact steps have physical length one. Count each location only once, using disjoint intact pieces. Cuts in the proof use the original rail positions. It suffices that every used rail interval is a contiguous physical path. An arbitrarily long omitted slot can just be a break.

Take a disjoint family of records on pairs \(x_i,t_i\) of rail sites at separation at least d (also allowing different intact pieces). They have the following properties.

* Each pair is linked by an actual proper path of price \(1\le p_i\le F\), internally off the rail and missing H. The tips are all distinct. At \(x_i\) there is an arm to an actual H label of power price \(c_i\le F\), allowing one. It can visit \(t_i\) and has no other rail visit except its endpoints. It has no other H visit. The two routes may overlap. Different records have joint supports private outside H. All the tips miss H.
* Write \(p_i=2^{b_i}u_i\) with \(u_i\) odd. Require
\[
                2^{b_i}\mid c_i,\qquad
         \operatorname{ord}_{u_i}(2)\le(\log_2 B)^{.1} .        \tag{1}
\]
Use period one at \(u_i=1\).

Then there are fewer than \(m/F\) records for all sufficiently large m. The conclusion includes every fixed odd price and every fixed even price with just one factor of two when \(c_i\ge2\). More generally the odd part can grow and can exceed every fixed logarithm power when its doubling period meets (1).

Here is the arithmetic that makes the range possible. Fix common p and c. Among powers large compared with \(p+c\) there is a power congruent to \(2c\bmod 2p\) in every multiplicative interval of ratio at least \(2^r\), where \(r=\operatorname{ord}_{u}(2)\). Indeed take exponents agreeing with that of \(2c\) modulo r. The two-part already divides \(2c\). We will put two actual station arms at the ends and charge a horizontal price divisible by \(2p\). The tested power reaches either a true dyadic cycle or a simple path between two different H sites. We never erase the price of a used connector by congruence.

## 2. Initial bins

Suppose at least \(m/F\) records exist. Divide the rail into bins of B sites, omitting incomplete bins and those meeting a label or break. At most \(O(B(1+m^{1-\epsilon}+m/U))\) records are lost. Contacts lie in distinct bins of each pair. Color bins independently with two colors, keeping at least one quarter with x in the first color I and t in the second J. Thin to one common p and c. For every bin retain contacts of one residue modulo \(2p\) in its own coordinate, losing at most a further factor \((2p)^2\) in expectation. There are still \(\Omega(m/F^5)\) records. In particular all available turns between contacts in one bin have length divisible by \(2p\). Write
\[
                    z=2^{(\log_2 B)^{.3}},\qquad h=B/z.
\]

## 3. Pairs of multiplicity at most h

Suppose at least half the retained records are on such bin pairs. Use just those pairs. With \(t=O(m/B)\) the number of bins, the record count exceeds \(t h z^{.999}\) for large m. Indeed \(\log F=o(\log z)\). No simple projection with a repeated record is used.

We specify the changes to the [long-parent and variable-step argument](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts). Its internal density calculation for links applies directly with n there equal to t, each link weighted \(1/h\), and maximum weighted degree at most z. The pair weights are at most one. No small-order reduction is needed because \(\log(2Bt)=z^{o(1)}\). The construction of disjoint parents in that proof uses only the physical link bound B. The parent cycles have lengths
\[
        D_0\le \ell\le D_1,\qquad
        D_0=\lfloor Bz^{.002}\rfloor,\qquad D_1=\lceil Bz^{.005}\rceil.
\]
They contain an even number of links since the original bin graph is bipartite. All turns between registered contacts have price zero modulo \(2p\), so each parent has length divisible by \(2p\).

Retain intervening contacts only from I bins. There are enough by alternation of I and J on each growing path. On the usual random choice of active parents, keep links from these contacts to passive J bins. As there we retain \(\Omega(t h z^{.998})\) links, and active-passive label pair multiplicity is at most \(m_0=2h\lceil z^{.004}\rceil\). An active label is a parent cycle. Use for active sectors its separate I turns in the original bin coordinates, and one sector per passive bin. Each sector has at most B sites and there are \(O(t)\) sectors. Each label has at most \(D_1\) registered contacts.

Use the [sector and class peeling](SignedTripodSaving.md#2-simultaneous-classes-and-end-lists) with threshold \(\tau=\lfloor h z^{.990}\rfloor\). For \(2\le W\le W_0=\lceil z^{.014}\rceil\), use classes of contact coordinate modulo W at each sector. The prescribed \(\tau/(10W_0^5)\) class threshold suffices, since all p and c are fixed. No end-list sampling is needed. After peeling the potential, number of surviving records less thresholds, is at least \(t h z^{.997}\). Put \(K=\lceil z^{.120}\rceil\). Avoiding old labels at a visit, including both unused passive bins planned for the endpoint arms, costs at most \(O(m_0(K+W_0))=o(\tau/W_0^5)\) choices.

### A chain that ends on labels directly

At an active label choose one registered contact of a surviving link for a station. Reserve its J bin for the possible t visit. Use that station arm only, followed at x by a short turn in its sector to a fresh outgoing link. Build the chain with K active labels alternating with J visits, ending on an active label. At internal active turns make the choices of [the adaptive progression](SignedTripodSaving.md#3-building-the-variable-progression). Indeed the possible exit differences on the more populous side have at least \(\tau/3\) elements and are bounded by \(B\le D_0/128\). That calculation with \(N_0=\lceil h z^{1.026}\rceil\) gives a step \(2\le W\le W_0\) progression of span \(W(N_0-1)\) within \(z^{.100}\) early turns. Use the subsequent switches in groups of at most W of summed increment divisible by W, leaving fewer than W fixed. Each group adds at most \(WD_1<W(N_0-1)\). Thus these groups extend the progression without gaps on that residue.

At the last active label choose a provisional station arm in the W class of the arriving contact, at a different link with a fresh J bin. The short sector turn is zero modulo W. Thus the chain with both endpoint arms has a known residue A modulo W. We may instead insert one or more two-link extensions of the last active label through a fresh J bin to a fresh active parent, always picking the outgoing contact in the coordinate class of arrival. A replacement endpoint is chosen by the same rule. Each extension adds exactly \(2p\bmod W\) to the progression residue. Up to W such extensions fit the exclusion budget. The first and final arms are never required on a link used for any other purpose.

Every fixed chain variant has price \(2c\bmod 2p\) on every choice. Indeed internal turns on active cycles are between two contacts in the same I sector and even the alternate arc has length divisible by \(2p\). There are an even number of links, with both terminal charges equal to c. In particular
\[
                         A\equiv 2c\bmod\gcd(W,2p).
\]
For **each** variant its whole progression window of that residue includes
\[
                       [K D_0/z^{.001},\ K D_0/2] .            \tag{2}
\]
For the lower bound on the available range, the first attained value costs \(O(z^{.100}D_1+KB+c)\), since every later short turn has length at most B. This is \(o(K D_0/z^{.001})\). At least \(K-2-z^{.100}-W_0\) later turns can each increase by at least \(D_0-2B\). These bounds include the additional short turns in the W extensions. Thus (2) holds.

By (1), \(2^r=o(z^{.001})\), so choose a power P in (2) congruent to \(2c\bmod 2p\). Choose \(0\le j<W\) with \(A+2jp\equiv P\bmod W\). The variant with j extensions gives P physically.

Each end arm can use its own t in its reserved J bin, since neither that bin nor its link was used on the chain. Its other parts are private even from the previous parent cycles in use, since its own link was not used to form any active parent. All internal visits to labels use distinct actual bins or disjoint active cycles. No H site occurs internally. Thus either the two real endpoints agree, closing a simple dyadic, or we get a proper H-to-H power opening.

Delete all used active and passive labels including the two reserved ones with their incident links. Each chain costs \(O(KD_1)\) in potential. Repeated deletion and peeling therefore give at least
\[
              \Omega(t h z^{.997}/(K D_1))=\Omega(t z^{-.128})
\]
private openings unless a dyadic already occurred. Under the assumed record count \(t\gtrsim m/(BF^5)\), so this is much larger than \(O((m/U)\log m)\). Fixed-power projection contradicts this count. In this test the actual powers are polynomially bounded in m by (2). Only H endpoints could be common between two different openings.

## 4. Larger multiplicities, in arbitrary order

We are left with \(\Omega(m/F^5)\) links on pairs of multiplicity greater than h. Take a maximal matching of such bin pairs. There are \(\Omega(m/(B F^5))\) selected pairs, since each chosen pair accounts for at most \(2B\) links. Keep five links per selected pair. The entire two bins and these five records form one private support, except at H. The I bin is called active, the J bin passive.

Take \(W=\lfloor\sqrt U\rfloor\). Within each intact rail run take disjoint pieces of W consecutive sites, ignoring final remainders. Discard active bins crossing a piece boundary or lying in a remainder, and discard those in a piece containing an H site. This costs
\[
              O(m/W+(1+m^{1-\epsilon}+|H|)W)=o(m/(BF^5)).
\]

Apply the same deletion to passive bins. Since \(W+2B<d\), the two bins of a pair lie in different pieces. This is why the initial span is much larger than the scales used to test the bank. By two-coloring the pieces keep a fixed fraction with active piece red and passive piece blue. In each active bin designate one x contact as its marker.

On an active bin use its straight passage or any detour through two of its five links with the passive interval between the two t tips. All gains over the active rail are
\[
                          2p+|t_j-t_i|-|x_j-x_i|
\]
or zero. Since the original contact coordinates in each bin agree modulo \(2p\), every gain is divisible by \(2p\). Among five links choose three in corresponding order up to reversal, using \(5>2^2\). Their two neighboring detour gains minus the extreme detour gain give \(2p\). Hence the gcd is exactly \(2p\). In particular some gain is nonzero, of either sign. Retain at least half the pairs with a common sign of one such gain. We still allow all changes, with the chosen signs used only for extending a progression.

There are \(\Omega(m/(W B^2))\) red pieces each with at least \(W/B^2\) retained markers. Indeed all other pieces together have \(O(m/B^2)\) markers, negligible against \(m/(B F^5)\). Work in any such piece, with markers \(x_1<\cdots<x_s\), using only their active coordinates. Thin to one residue modulo \(2p\) on that whole piece, leaving \(s\ge W/B^3\) after relabeling. For two endpoint markers i,j use their H arms, and the rail interval from \(x_i\) to \(x_j\). Any intermediate marked bin may install any of its options simultaneously. Its passive interval is completely off the red piece, and the endpoint t sites if used by the arms are in different unused passive bins. Thus the base cost is \(x_j-x_i+2c\) before adding any changes.

Write \(\sigma\in\{1,-1\}\) for the retained sign. At \(j-i\ge C_0 B^2\), for sufficiently large absolute \(C_0\), all costs
\[
                  x_j-x_i+2c+\sigma\,2p\,a',
       \qquad C_1 B^2\le a'\le(j-i)/4,\quad a'\in\mathbb Z          \tag{3}
\]
are available with another absolute \(C_1\). Indeed divide the signed changes by \(2p\), reversing the sign when needed. Use the first \(\lceil10^5 B\rceil\) intermediate pairs. The choices have gcd one, diameter at most \(10B\), and summed excess cardinality at least \(10^5 B\). By [uneven interpolation](uneven_sumsets.md) they supply an interval of width at least \(100B\), with endpoints of magnitude \(O(B^2)\). Each subsequent pair can add its positive normalized value between 1 and \(10B\) or zero. The interval extends by overlap. This proves (3).

### Choosing a power in the right class

Enclose the piece in a half-open dyadic interval of length between W and \(2W\). By the [entropy calculation](ordered_donor_turns.md#6-choosing-the-turns-without-a-price-regularity-assumption), there is a dyadic parent of length \(2R\) in \([W^{1/3},W^{2/3}]\), with
\[
                     R\equiv 2c\pmod {2p},
\]
having at least \(R/(8B^3)\) markers and relative distribution within \(1/1024\) of uniform in total variation across \(2^{\lceil10\log_2 B\rceil}\) equal child cells.

Indeed select parent levels at the allowed exponents modulo r, with successive level gaps at least \(\lceil10\log_2 B\rceil\) and at most this number plus r. Their number is \(\Omega(\log W/\log B)\gg\log B\). At each level at least half the marker mass is in bins of the stated density. If every one of these were discrepant, their weighted relative entropy increase under the indicated subdivision would be bounded below by a positive absolute constant. These increments are disjoint in depth. The total is at most \(O(\log B)\) by the initial density \(1/(2B^3)\) and integrality. This gives the desired parent. We use \(r=o(\log B)\) and the congruence of §1 here.

Put e equal to the child length. Choose one child in the first quarter and its translate by \(R-\sigma\,2e\), both occupied, possible since the empty fraction is at most \(1/1024\). For their two markers
\[
                 e<\sigma\big(R-(x_j-x_i)\big)<3e,
                      \qquad j-i\gtrsim R/B^3 .
\]
The rank bound follows by counting the full children between them, of aggregate relative length over one third. Since \(e\asymp R/B^{10}\gg B^4\), the correction \(\sigma(R-x_j+x_i-2c)/(2p)\) lies in (3) and is integral by both congruences. This gives R physically. Equal labels give a forbidden cycle. Across the red pieces all openings at different labels are private off H, since the auxiliary bins in blue are disjoint and the rail sections in red miss H. The number of pieces is much greater than \(|H|\log m\), again impossible by fixed-power projection. This proves §1.

## 5. Effect at the stopping rail

Take the matching at [the two-power selection](two_power_prefixes.md) and restrict to the records with exterior power choices at both ends. Use lower-case d of §1 here equal to \(V_{64}\) in that selection. Thus \(B=V_{65}\), \(F=V_{67}\), and \(U=o(V_{63})\). The cut of size \(O(m/V_{62})\) and all fixed-power damage fit. Use the original ordered rail and break at nonbare and protected steps. All opposite tips still in a single intact piece are at separation more than d. By [the price comparison](cheap_or_occupied.md) on these supports, with the updated scales in two-power selection, outside \(o(m/V_{73})\) losses each chosen power is at most \(3V_{68}\) and the original bare price is below \(2V_{68}\). Each power is at least two since it goes through open material. The current theorem allows the extra contact at the opposite tip.

Consequently, except for another \(o(m/V_{73})\) records, **no** proper passage between the two rail tips in these supports has length p such that
\[
  \operatorname{ord}_{\mathrm{odd}(p)}(2)\le(\log_2 V_{65})^{.1},
     \qquad 2^{\nu_2(p)}\le\max(c_x,c_t).                       \tag{4}
\]
Here \(\mathrm{odd}(p)\) is the odd part, and \(c_x,c_t\) are the chosen powers. Indeed any one qualifying passage and the higher-priced arm can be selected on each such record. Their contacts are the same ones, their open supports remain private across the records, and all costs are within F. This would cost less than \(m/V_{67}\) by §1. The placement of the label set elsewhere on the rail plays no role in the proof if the small actual power bounds have been obtained separately.

In particular in a residual bank of exterior records with a fixed cap on the original prices, both powers being at least two, the original prices must be multiples of four. **All** fixed odd and twice-odd prices are eliminated together. Neither an unrestricted order bound on the odd part nor availability of a sufficiently divisible station power at every even price is known. This is a separate obstruction from large powers to an occupied receiver.

The [finite checks](check_station_projection.py) and [receipt](check_station_projection.txt) test the residue intersection, adaptive extension arithmetic, short signed turns and orientation in the two bin tests. The asymptotic proof uses the written parent and entropy inputs.
