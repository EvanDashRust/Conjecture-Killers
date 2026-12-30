# Local switch paths with occupied receivers at every span

30 December 2026 UTC. Written consequence of [quantitative clock entropy](clock_entropy.md), [the mixed maximizing score](mixed_score_ladders.md), [the ordered links](sharp_even_word.md) and [the occupied gap tests](occupied_bypass.md). No lower bound on span as a fraction of M is used. The geometric point is to charge the motion of the second rail **once across many dyadic classes**, although the arithmetic tests still use one class at a time.

## 1. Statement

Take a qualified rigid opening in a growing sequence below the [one-defect minimum](terminal_comparison.md) N, with the data of [mixed rim access](mixed_rim_access.md#1-the-escape). Work at a maximum-score simple circuit C with cutoff \(T=M\), so
\[
                w_e=b+\min(p_e,M)
\]
for fixed b as in [mixed score ladders](mixed_score_ladders.md#1-mixed-score-and-statement) and true slot maxima \(p_e\). Then \(m=|C|=\Theta(M)\), \(w(C)=O(M)\), and the sum of true maxima on C after at most J exceptions is \(O(M)\), by [clipping](clipped_routes.md#1-scope). The score of every logical simple circuit is \(O(M)\). In particular a proper C-ear has score at most **both** score distances between its tips.

The upper cutoff choice is convenient, and available in the preceding mixed rim arguments. Indeed the initial total-score comparison uses \(C_0M+JT\le(C_0+J)M\). The losses \(O(1+M/T)\) for bin cuts and \(O((1+M/T)^2)\) for expensive slot exclusions can only decrease. The uses of slowly growing thresholds bounded by T can still choose the same old thresholds. This does not assert that a circuit chosen to maximize a different score maximizes this one.

Consider a collection of arms from distinct contacts \(x_i\) on an oriented arc of C, possibly C opened at one step, to actual receiving sites \(y_i\) anywhere on C. The origins and the receiving set are disjoint. Arms are proper logical C-ears, with open interiors disjoint, using their entire independent physical slot choices. They can meet only at common receiving sites. Let \(p_i\) be the true maximum of arm i and \(g_i\) its logical length.

Use the following local switching data at the contacts, with fixed \(A_0,A_1\ge1\) and nonnegative integer r.

* The contacts in arc order have strictly increasing integer coordinates \(u_i\), and \(u_j-u_i\le A_0\) times the forward **logical** distance on the arc for \(i<j\). Give them phase bits \(\pi_i\).
* For each \(i<j\), writing \(d=u_j-u_i\), we have simple physical passages of all integer prices in
\[
                 |b'-d|\le d/A_1,\qquad b'\equiv\pi_i+\pi_j\pmod2 .
\]
  These passages miss the two used arms' open supports and edges. Their contacts with C lie entirely within the old forward rim segment from \(x_i\) to \(x_j\), extended by at most r logical sites on each side. This last condition concerns all the choices used at these two contacts.

For example these are regular positions on a physical path of independent two-unit switches replacing successive intervals of the given rim arc, where each switch is local in the stated sense. We do not assume the new passages are longest. We also do not require disjointness of the choices in **different** pair tests. Only a single true cycle is tested at a time.

**Claim.** Fix \(\epsilon>0\). Contacts with
\[
                  p_i\to\infty\text{ uniformly},\qquad
                  g_i\le p_i^{1-\epsilon}
\]
have number \(o(M)\). Thus the high-price conclusion in particular covers every fixed bound on logical arm lengths, with arbitrary occupied labels. If the receiving set is \(o(M)\) and the switching data come from an actual [occupied switch path](occupied_switch_hubs.md) with its support and regularity assumptions, the bounded-price contacts already number \(o(M)\) by that result. This gives a bound on **all** contacts for fixed logical arm lengths in that setting.

The growth restriction on \(g_i\) is used in two places: the unit-edge bill at an arm and the useful donor price scales in [clock entropy](clock_entropy.md). The latter cannot simply be inferred for \(g_i\) a fixed fraction of \(p_i\).

## 2. Price classes within a band

Use base-two logarithms. Sort by dyadic floors \(D=2^j\) of \(\min(p_i,M)\). Work only with large j. The top class includes all larger prices, and on this class
\[
                      p_i\le D(\log D)^{C_1}
\]
for an absolute constant after enlargement, by [near-linear pricing](nearly_linear_prices.md) and [clipping on any path](clipped_routes.md#1-scope). Indeed each edge lies on a circuit and the constant exceptions on one arm have these individual bounds. At every class the **score** of an arm is at least D, and \(g_i\le D^{1-\epsilon/2}\) for sufficiently large D. These estimates are uniform over all classes.

Group the j into bands
\[
            k\le j< k+\lfloor k^{.94}\rfloor,\qquad P=2^k ,
\]
using the right endpoint as the next k, from any sufficiently large integer. In this band every arm has score at least P and
\[
                          1\le D/P\le 2^{k^{.94}} .
\]
The two gaps of exponents in \(.94<.98<1\) will pay for the many fine cuts. Treat every class separately until the stretch estimate of §5.

In a class, cut C into disjoint vertex bins of internal score and summed true maxima at most \(\eta D\), with \(\eta>0\) a fixed sufficiently small constant, below \(1/1000\). Cut first at the J exceptions and at the boundaries of the source arc, reading that arc without wraparound. Greedy subdivision at the joint bill of score and price gives \(O(M/D)\) bins. A single step larger than the target is simply a cut, and singleton bins are allowed. Trim contacts within \(r+1\) sites of a bin end on the source arc, losing \(O_r(M/D)\) records. All endpoints of a record now belong to different bins. In a bin pair fix the majority orientation, retaining at least half its records. Call the source bin X and the other bin Y. In all subsequent counts one may work with these retained records, multiplying by two at the end.

There are \(O(M/D)\) occupied bin pairs. For the top class this is immediate since the number of bins is bounded. Otherwise take one record per pair and test any simple projected cycle, joining its two incident tips in each distinct bin by that bin's actual rail. A repeated destination needs just the zero turn there. The lift is a simple circuit: open arms miss all bins, and repetitions of labels could occur only at one visited bin and then only at its two contacts. If there are s projected steps, bare cost is at most \(s(\eta D+D^{1-\epsilon/2})\), and nonbare maxima sum to at least \(s(D-D^{1-\epsilon/2})\), all slots costing at most \(2D\). By [the ordinary slot margin and cardinality](donor_forest.md#3-a-direct-access-bound-at-each-price-scale), each nonbare slot has excess of its maximum over twice minimum at least \(\gamma\) times its maximum, a unit step, and ordinary cardinality minus one at least \(\delta\) times maximum. Use \(\eta<\gamma/10\). For s exceeding a fixed constant the [uneven sumset estimate](uneven_sumsets.md#an-uneven-sumset-test) fills the summed hull except for endpoint losses \(O_\delta(D)\), giving a dyadic after the bare translation. Hence the simple projection has bounded circumference and bounded degeneracy. This proves the count.

### First, a weak stretch test on each original bin pair

For each remaining oriented bin pair, the Y endpoints occur in reverse order around C, allowing ties. Indeed two arms with distinct Y labels in the wrong order can replace the two short gaps with an intervening reversal and improve C. Fix physical realizations of all bins at maximum prices. In order of the contacts along X use coordinates \(v_i\) for the corresponding positions on Y, measured from its other end in that physical realization. They are nondecreasing.

Within this pair remove contacts contained in any closed interval
\[
                      [u_i,u_j],\qquad
                    v_j-v_i> k^3(u_j-u_i).
\]
Their number is \(O(D/k^3)\): take disjoint such intervals greedily by nonincreasing length, counting all covered integer positions by threefold enlargements, and charge the selected lengths to disjoint Y motion divided by \(k^3\). Summed over all original pairs this costs \(O(M/k^3)\) **in the class**. This first, much weaker stretch cutoff can be paid separately for every class.

On the survivors use the coordinates \(z_i=u_i+v_i\) and phase bits \(\pi_i'=\pi_i+v_i\bmod 2\). For each \(i<j\), the switching path in the hypothesis, both full arms and the fixed Y turn give a simple physical cycle. Indeed the X passage can only meet C inside X by trimming near bin ends, and accessing an interior slot site of the Y turn would require a visit to its pole. A tie on Y gives a trivial turn. Thus the pair condition of [clock entropy](clock_entropy.md#1-clock-hypothesis-and-estimates) holds with \(U=A_1(1+k^3)\), since
\[
                         z_j-z_i\le (1+k^3)(u_j-u_i).
\]
The combined coordinates lie in an interval of \(O(D)\) integer sites. Remove every remaining arm whose **minimum** price is below
\[
                           H_0=D\exp(-k^{.1}) .
\]
This costs only \(O(D\exp(-c k^{.1}/\log(2k)))\) contacts in this pair for some fixed \(c>0\). To verify it, use [the tiny-minimum argument](clock_entropy.md#2-few-tiny-minima) with this H instead of a density-dependent choice. Split by the sum modulo two of \(\pi_i'\) and the chosen minimum. Pad the \(O(D)\) range to a dyadic interval of length between \(C_2D\) and \(2C_2D\), with fixed \(C_2\) sufficiently large. At parent length \(2R\ge 32U(H_0+1)\), divide into B equal children with B a power of two between \(64U\) and \(128U\). Opposite children in a phase class cannot both be occupied, since subtracting the two minima from R would give an admissible price of the required parity in the pair test. There are \(\Omega(k^{.1}/\log(2k))\) such subdivisions before the cutoff, all with integer child lengths. The halving of occupied children gives the bound. Summing costs \(O(M\exp(-c k^{.1}/\log(2k)))\) per class.

The point is that from now on every arm already has minimum at least \(H_0\), even inside a later much shorter list. We do not need to obtain this lower cutoff anew at the scale of that list.

## 3. The price of discarding a rank

Within each bin pair the orders **around C** are reversed, with ties allowed at y. Otherwise the two arms at distinct y sites would replace two small gaps with an intervening reversal and increase the score of a single simple circuit. Thus the origins belonging to one y form a consecutive group among this pair's origins. Give one rank to the entire group. Set
\[
                              t_D=D\exp(-k^{.98}).
\]
Discard every group of size at least \(t_D\). This costs only
\[
                            O(M\exp(-k^{.004}))                 \tag{1}
\]
in each class.

To see this take the \(u_i\) coordinates of the group in their own hull of L integer positions. We have \(L=O(D)\) by the forward-distance condition and \(L\ge n\ge t_D\) with n the group size. The single-label clock of [quantitative donor entropy](clock_entropy.md#1-clock-hypothesis-and-estimates) holds with \(U=A_1\). Indeed the switching terms plus a pair of arms form a physical simple cycle, since the label in Y is outside the used X section including its allowed extra positions. At the growing comparison orders the required fixed donor is available and \(N=\infty\) along a denial sequence. Put \(g=\max g_i\) and \(p=\max p_i\) within the group. Then
\[
          \log_2(2+L/(g+1))\gtrsim_\epsilon k,\qquad
          \log_2(2+p/L)=O(k^{.98}).
\]
If \(n>L\exp(-k^{.004})\), then \(\rho=\log_2(4L/n)=O(k^{.004})\), contradicting inequality (2) of that theorem. The disjoint hulls in a bin pair have total L at most \(O(D)\). Summing over \(O(M/D)\) pairs gives (1).

All other ranks in this class therefore have fewer than \(t_D\) origins apiece. We can afford to discard \(O(M/P)\) whole ranks, including ranks discarded for ordering, at cost
\[
               O((M/P)t_D)=O(M\exp(-k^{.98}/2))               \tag{2}
\]
per class for sufficiently large k. This uses the width of the exponent band, not the number of classes at lower scales.

Discard bin pairs with fewer than eight ranks. Trim the first and last two ranks of every remaining list. Then **both rail hulls are disjoint over all pairs in this class**, taking the entire closed hull of the origins on one side and of the labels on the other. This is the [heavy-pair order](mixed_score_ladders.md#2-the-one-scale-input) with distinct ranks in place of rungs.

For detail, if a bin I sees two partners J,K in that cyclic order after I, all retained contacts to K in I must precede all retained contacts to J there. Otherwise two older J contacts in I precede two later K contacts in I, by choosing distinct original ranks beyond the offending retained ones. Even equality of the offending sites allows these strict choices since there were two ranks trimmed on each side, and different ranks have distinct tips on both sides. In I the two chosen J tips are strictly before the two chosen K tips. All eight selected sites are different. In the cyclic order the matches are \(16,25,38,47\), so replacing the four short gaps by these four arms gains on one simple circuit. This is impossible. The argument also covers a bin used as a source for one pair and destination for another.

## 4. Cleaning the gaps against the entire band

Retain one representative per remaining rank in this class. Thus the rungs form a matching in disjoint ordered pairs of rail intervals. The representative y site is the common y of that rank. Cut these lists at every successive gap on either rail of score above \(P/100\). By disjointness the number of cuts and resulting runs is \(O(M/P)\). Drop runs shorter than 100 ranks. The numbers in this paragraph and the next two are **numbers of ranks**, paid by (2).

Test as links **all** original arms from the entire band, including other classes and all previous discards. We want the following property for points on the destination rail of a run. For every such y hit by **any** arm of the band, its origin must lie on the source rail of the run, allowing the whole original bin X. This property will hold at every site of each retained closed destination interval after further splitting.

Here is the count of exceptions. Give the two rails of a run their common increasing rank coordinates, interpolating strictly along each gap. Avoid the first and last 30 positions. A failure is witnessed by an arm from a destination site to a site outside the run or at rank distance at least ten. Indeed an origin on the destination rail at smaller rank distance would give an arm of score at least P between sites at score distance at most \(11P/100\). Thus it cannot occur. A representative itself cannot be a failure.

Count a failure once per open destination gap and once per destination rung site, allowing a site and its two adjacent gaps to be counted separately. Choose one failing arm per such position and thin at constant loss to rank spacing 30 along each run. The chosen arms are disjoint, since their y sites are different. Their only possible touch with any representative is at their own y, where there is at most one such rung. Delete these touched representatives temporarily for the link test. After renumbering and trimming the source margins and pairwise spacing are at least six. A destination still on the same ladder is at least five ranks away, because the first ten ranks toward it could lose only the source rung. Use the [ordered-link theorem](sharp_even_word.md#an-ordered-ladder-application) with \(O(M/D)\) rungs traversable on one circuit by score. The number of failing positions was \(O(M/P+M/D)\). It matters here that each independent test uses just one possible link at a busy destination.

Return to the lists before these temporary deletions. Drop end portions, cut at each failing gap, and drop each failing site together with its rank, splitting the run there. All such costs fit (2). The surviving destination intervals are the closed hulls of the consecutive remaining rank lists. Every point in one of these intervals has the claimed property. Indeed the rank test was against the **old** run, whose source rail was entirely in X. Thus a band arm ending in any one of these destination intervals has its origin in X, even if that arm is ultimately tested in a different class. We only need that membership in X. The old representative order need not be realized simultaneously with the new arm.

Keep all original records of the ranks surviving those cuts. For a fixed such record with its two tips in X,Y, **any** arm in the band ending within its surviving destination interval obeys reverse order relative to it whenever the y sites are distinct. Both origins are in X by the preceding rule and both destinations in Y. In a proposed violation the two short gaps would cost at most \(2\eta D\), whereas this fixed record alone has score at least D. The two arms are disjoint when the destinations differ. This comparison is the reason the lower-priced arm need only have score P in the gap test.

## 5. One stretch charge per band

For every class in the band use the **same** realization of C at true slot maxima. No tested bin crosses the J exceptional steps, so disjoint closed arc intervals within bins have total physical length \(O(M)\). Within a surviving rank list write the contacts in increasing source order and put \(v_i\) equal to physical distance along Y in the opposite direction, increasing weakly as i increases. Ties on Y have zero distance. Every class uses the same orientation around C for its sources and the reverse orientation for these coordinates, cutting all bins at the common opening of the source arc.

Here is the key compatibility. Take any two pairs of records, each pair in one surviving list of its own class. If the closed source coordinate intervals of the two pairs are disjoint, their two Y intervals cannot overlap in a positive length, **even in different classes of the same band**. Indeed assume the first pair is earlier in source order, and write its destination interval in the reversed orientation. If an endpoint of the later pair lies strictly inside this interval, its source lies in the first pair's original X bin, and its destination precedes the destination of the later of the two first-pair records. This violates the reverse-order rule of §4. If an endpoint of the earlier pair lies strictly inside the later interval, compare it instead to the first member of that later pair. If two positive-length intervals coincide use the two distinct outer tips in reverse order for the same contradiction. Endpoints alone may coincide. The common cut of C avoids any ambiguity of interval order. Singleton destination intervals are harmless.

Call \([u_i,u_j]\) bad if i,j belong to one surviving list and
\[
                       v_j-v_i> k^{.1}(u_j-u_i).
\]
Select disjoint closed bad intervals greedily in decreasing source length, over **all** classes of the band together. The number of integer sites covered by any bad intervals is at most four times the sum of the selected lengths, since one kept interval pays for all intersecting intervals of no greater length in its threefold enlargement. By compatibility the selected Y intervals have disjoint interiors, so their lengths sum to \(O(M)\). Delete all contacts of this band with source positions in any bad interval. The number of contacts deleted is at most
\[
                             O(M/k^{.1})                         \tag{3}
\]
**for the entire band**. Individual contact coordinates are different integers. Charging (3) separately for every dyadic D would not suffice.

## 6. Arithmetic on the remaining pairs

In each surviving list put \(z_i=u_i+v_i\). The \(z_i\) are strictly increasing in an interval of \(O(D)\) integer positions. For \(i<j\), the switch on the first rail, the prescribed turn on the second, and both full arms give a genuine simple cycle for each switched price and each pair of arm choices. The switching passage misses the second bin by the source trims and locality. No interior of a second-bin slot can be reached without a visit to one of its ends. If the y tips agree, the turn has length zero and the common site is used just once.

Thus the pair condition of [clock entropy](clock_entropy.md#1-clock-hypothesis-and-estimates) holds at
\[
                  U=A_1(1+k^{.1}),\qquad
                         \pi_i'=\pi_i+v_i\pmod2 .
\]
Indeed the displacement \(z_j-z_i\) is at most \((1+k^{.1})(u_j-u_i)\) by §5. The available price radius on the first rail alone therefore suffices. In each list with \(n\ge D\exp(-k^{.98})\) remaining contacts, set L to the actual integer size of their combined coordinate hull. Then
\[
                          n\le L\exp(-k^{.1}) .                 \tag{4}
\]
Here we must use the retained arm minima from §2. A separate D-length allowance for every list would be too expensive, since the number of lists may be as large as \(O(M/P)\).

For detail, suppose (4) fails. Then \(\rho=\log_2(4L/n)=O(k^{.1})\). Set \(g=\max g_i\) and \(p=\max p_i\) on the list. We have
\[
                     \log_2(L/(g+1))\gtrsim_\epsilon k .
\]
Use [the donor colors and sparse potential](clock_entropy.md#3-colors-at-increasing-scales) directly on this list without any further removal of small minima. The dyadic prices Q in that construction are in \([H_0,p+vL]\), where v is the order of the fixed donor. Indeed all arm prices are at least \(H_0\), and the largest scale in the construction is at most L. Every arm has a nonbare term since \(H_0>g\). Thus the total number of colors including parity is
\[
        q=O\left(1+\log_2((p+vL)/H_0)\right)=O(k^{.1}),
\]
even for the top price class and even when \(L\ll D\).

For clarity about the inequality being used, let B be the power-of-two subdivision factor of order \(O_v(U)\) in that argument. For each contact and scale
\(s_j=B^j\max(g,3)\le L\) use a donor offer \(Q-r'\) with \(s_j\le r'\le v s_j\). The comparison joins the raw terms of the particular arm and \(s_j\) fresh donor copies with the actual unit bill clipped to that arm's raw count before adding the donor joins. It uses \((u-\#\text{raw})_+\le g\) for the arm, with u its unit bill. At least three terms and the full star requirement hold. The exponent \(.1\) is not being used as a cap for that comparison.

Each contact uses a new color at most q times. For every color c let its occupied positions at scale j be those admitting a discount of that color between zero and \(s_j/(16U)\), with color parity computed from the actual price and \(\pi_i'\). These sets increase. A nonnew choice forces an empty child in the cell of length \(4(v+1)s_j\) containing the site, by the displacement and parity check of clock entropy. The summed sparse potential per color is \(O_v(n\rho)\), and each such nonnew site charges at least \(1/B\) in the total potential increase by the entropy loss of an empty child. Therefore
\[
         n\,\left\lfloor \log_B(L/\max(g,3))\right\rfloor
                           \le qn+O_v(Bqn\rho).
\]
The left side is at least a constant times \(nk/\log(2k)\), and the right side is \(O(n k^{.3})\). This proves (4).

Within one original bin pair, the **sum** of L over the cleaned lists is \(O(D)\). Their source hulls are disjoint, the corresponding destination hulls are disjoint, and the extra one per integer interval is bounded by the number of original contacts. The estimate (4) therefore charges \(O(M\exp(-k^{.1}))\) records per dyadic class. Smaller lists are paid for as in (2), at their number \(O(M/P)\) times \(D\exp(-k^{.98})\).

## 7. Summation

All losses except (3), as fractions of M, are summable directly over the dyadic exponents j. In particular \(j\sim k\) and every fixed positive power of k in a negative exponential dominates any logarithmic factor. For (3) pay **one** charge per exponent band. With \(k^+=k+\lfloor k^{.94}\rfloor\), one has
\[
                   k^{-.1}\le C\int_k^{k^+} t^{-1.04}\,dt
\]
for large k. The band costs are summable as well. By taking a growing lower threshold on arm maximum, the first dyadic exponent and hence its starting band tend to infinity. This proves the claim.

The two distinct stretch cutoffs are essential for this proof. The weak one, tested before any fine cuts, locates usable high minima by a bound depending logarithmically on the allowed stretch. The stronger one uses common ranking across a whole band. Only after both do we use donor arithmetic on individual short lists. No part of the argument assumes disjoint arms occurring together in one horizontal path through their already occupied labels. The actual pair tests close across the reversed destination rail, including the case of a repeated point.

This is a written argument with the indicated earlier dependencies. The hypothesis about the switching passage's additional rim contacts is separate from the local price radius. A remote visit of a switch to the second rail could invalidate the physical cycle test.

## 8. The arm bill and a weaker growth requirement

The conclusion still holds with the following replacement assumptions at each tested contact. Let \(a_i\) count the **bare logical edges** of the arm. Unpack all remaining slots into genuine raw terms and unit joins and leads. Let \(r_i\) be the number of raw terms and \(e_i\) the total number of all unit steps, including the bare edges. For some sufficiently small fixed c depending only on the margin and some fixed \(\alpha>1/2\), require
\[
 a_i\le c p_i,\qquad
                 (e_i-r_i)_+\le p_i\exp(-(\log_2 p_i)^\alpha).
                                                               \tag{5}
\]
The full ordered terms have to be available, not just one particular price of a detour through a logical arm. In particular (5) allows linear logical lengths in a class where enough identifications pay for the ordinary units. A simpler sufficient condition is that the logical length itself satisfy the second bound, since \((e_i-r_i)_+\le g_i\).

To verify the extension, in any nontop class the bin argument of §2 pays at most \(s(\eta D+2cD)\) bare edges and gains at least \(\gamma s(D-2cD)\) before interval loss. In the top class no projection is needed. All tested arms contain raw terms. Use \(g=\max(1,\max_i(e_i-r_i)_+)\) in the donor offer calculation. This is the only place where a small step-count bound is needed after the bin calculation. In particular at \(s\ge\max(3,g)\) the ring comparison subtracts only \((e_i-r_i)_+\) from its donor cost. The angular calculation in §2 uses an upper threshold for the selected minima and the available radii, with no arm length test.

Here are compatible exponents. Decrease \(\alpha\) if necessary to be less than one. Choose
\[
          1-\alpha<\beta<\theta<\alpha,\qquad
          1-\beta<\omega<\alpha,\qquad
          0<\delta<\min((\alpha-\theta)/2,(\alpha-\omega)/4).
\]
Use band width \(k^\beta\) and rank threshold \(D\exp(-k^\theta)\). In (5), through the top class and its polylogarithm, \(g\le D\exp(-c'k^\alpha)\) for some \(c'>0\) at large k. In §2 take \(H_0=D\exp(-k^\delta)\). The angular losses still sum. In §3 a large rank has \(\log(L/(g+1))\gtrsim k^\alpha\), and \(q_0=O(k^\theta)\). With \(\rho=O(k^\delta)\) the clock bound would contradict this. Hence its density is at most \(\exp(-k^\delta)\). The discarded-rank cost remains summable since \(\beta<\theta\).

Use the stronger stretch cutoff \(k^\omega\) in §5. The band loss is summable since \(\omega+\beta>1\). In §6 one would have \(q=O(k^\delta),\ \rho=O(k^\delta)\) if (4) failed with exponent \(\delta\). The color charge is \(O(n k^{\omega+2\delta})\) against a lower bound of order \(nk^\alpha/\log k\). Thus (4) holds with exponent \(\delta\), and the rest of the argument applies. One may use the direct donor potential calculation also in §3, with the same conclusion and the already retained minimum cutoff. This version leaves the case where the **unpaid** arm units are a fixed fraction of the whole price.

The [finite controls](check_local_switch_arms.py) and [receipt](check_local_switch_arms.txt) check endpoint contacts including ties, cross-class overlap, the angular and interval charges and choices of the weak-bill exponents. These are separate from the written graph-theoretic and probabilistic arguments.

## 9. Switches available near contacts, without an initial regular clock

A finite extraction is often enough to obtain the regularity of §1. Work with the same rim and arm hypotheses, including either arm growth test above, at uniformly diverging maxima. Suppose at each of a positive fraction of m distinct starts one has a logical rim interval of at most r steps within r rim steps of the start, with two simple physical substitutions of prices differing by one or two and both at most a fixed B. Each substitution connects the ends of its own interval, avoiding C outside it and avoiding open interiors of any rim slots outside the interval. Assume these supports are private off C between records, or that the number of supports using each such physical site or edge is bounded. The supports need **not** avoid their own start or arm. Then these data are impossible.

Indeed thin at constant loss to one difference and to starts separated by \(10r+10\) rim steps. Include their short neighborhoods when protecting horizontal positions, so that all associated intervals are disjoint and appear in order. For a conflict between two supports off C, each support has boundedly many vertices and edges and each has bounded overlap there. For any meeting of a switch with the open arm support or an arm edge of another record, direct a conflict from the switch to that other record. The outgoing degree is bounded by the switch size, since different arm supports are disjoint off the receiving sites, and even their possible coincident receiving sites share no arm edges. No conflict is imposed for meeting a receiving site alone. The conflicts together admit a bounded coloring by the same bound in every induced subsystem. Retain a positive fraction with no conflicts.

Open C at the J exceptions of clipping, with one more cut if needed, discarding boundedly many nearby records. Keep one remaining arc containing \(\Omega(M)\) records. Reserve every third record as an arm origin. Between consecutive reserved records the two intervening switches supply choices of difference two. For a unit difference use both, and for difference two use just one. Keep the intervening rim slots at their true maxima and the switches at the cheaper options for the baseline. Each section between successive reserved contacts therefore has two paths of prices \(d_j,d_j+2\). They are simple, and choices in different sections are disjoint except at consecutive end contacts. An arm reserved at its contact is never used as a switch. The radius condition on possible extra rim visits in §1 now holds, since all replacement intervals are between their respective reserved contacts.

Put \(u_i=\sum_{j<i}(d_j+1)\) over these reserved contacts, and use phase \(\sum_{j<i}d_j\bmod 2\). Their final midpoint length is \(O(M)\) by clipping and the fixed switch costs. Delete all contact ranks covered by any interval \([i,j]\) with
\[
                           u_j-u_i>K(j-i).
\]
The greedy disjoint longest-interval count of §5 on the **rank** axis costs \(O(M/K)\) contacts. Choose fixed K sufficiently large. A positive fraction remain. Between retained contacts there are still all the intervening choices of the original sections, including across discarded ranks. Their price radius \(j-i\) is at least \((u_j-u_i)/K\), and the forward rim distance is at least \(j-i\). Thus §1 applies at \(A_0=A_1=K\), the desired contradiction.

For example any fixed positive-density coincidence of such arm starts with a bounded-distance **nonbare rim edge of bounded maximum** supplies these switches, by retaining only one copy of the edge. In fact the bounded-maximum qualification can be removed. For a contrary fixed density first discard a sufficiently small fixed fraction near the costliest rim edges, using that the number above a fixed large cutoff J′ is \(O(1+M/J')\) by clipping. The same argument applies to any matching of bounded-span proper C-ears with bounded switch prices near the starts. With a fixed price making a difference of one or two from an old bounded-cost rim segment, the segment itself can serve as the second option.

### Finite menus rather than a specified step

The same conclusion holds when each local interval instead offers a bounded menu of actual positive prices up to B, with **difference gcd one or two**. Use the same support conditions for the union of its choices. A bounded collection of such permissions at the same site can first be extended to a common larger interval, on retaining actual simultaneous fixed rail flanks of bounded cost, so it is enough that the resulting union on one interval has this gcd. No claim is made from the gcd of options that cannot all be extended separately to the indicated interval.

Keep one common price set R by pigeonhole. By Bézout, some fixed number t of copies of R offers two sums differing by two. Indeed express two as an integer combination of differences of prices in R. For each coefficient use its absolute number of separate copies and orient the two alternatives according to the sign. In §9 reserve every \((t+1)\)-st position and use the t intervening substitution intervals for this pair of totals. The order, bounded-cost and conflict checks then carry over. Density loss is bounded since B is fixed.

Here is a local consequence stated without a probabilistic degree assumption. Assign to the expensive starts any family of bounded-radius test intervals and bounded physical passages with the preceding privacy or bounded-overlap property. Then at all but \(o(M)\) tested starts there is either no change or all the differences in the test are divisible by a common integer greater than two, allowed to depend on the site. In a stationary line limit admitting these tests at every fixed radius, with probability one on seeing such a start there is no finite test giving gcd one or two. When the test differences are nested with radius and any nonzero one occurs, the gcd can decrease only finitely often. This last wording requires the stated small-neighborhood and privacy conditions to justify finite transfer.
