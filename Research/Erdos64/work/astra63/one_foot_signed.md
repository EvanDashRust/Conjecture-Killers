# The signed tripod test needs only one foot of bounded pair multiplicity

30 December 2026 UTC. Written extension of [signed tripod saving](SignedTripodSaving.md). The number of bins can be any fixed power of the price scale and the other two feet can be in the **same** bin. There is no upper multiplicity condition on the pair of those other bins.

## 1. Statement

Use t disjoint physical paths called bins of at most B vertices each. A record has three distinct contacts I,J,K on these paths, different also across all records. The bin of I differs from those of J and K. A record offers one actual simple path of positive price at most B for each contact pair, with open interiors disjoint from all bins, including the unused contact. Supports of different records are disjoint off the contacts. Use only one pair per record in a cycle. Write \(a,b,c\) for prices IJ,IK,JK. Assume at least one of
\[
                       a+b-c,\qquad a+c-b,\qquad b+c-a
\]
is up to sign a positive power of two. This holds for an ordinary tripod with one power-length leg, whether that leg goes to I or either other contact.

Suppose any fixed bin of I and any given other bin occur in those roles together on at most h records, counting either other role, \(1\le h\le B\). Write \(z=B/h\). If
\[
                            \log_2(2Bt)\le z^{.0001},
\]
a dyadic-free union has
\[
                            O(tB z^{-.001})                      \tag{1}
\]
records.

Here is the proof, retaining the progression construction and the final simple end graph of the cited proof. We specify every change to its multiplicity uses. It suffices to work along \(z\to\infty\), where all rounding costs below are harmless. Separate records with equal passive bins from those with distinct passive bins. For the first kind impose J before K by naming. For the second kind use independent three-coloring of bins and keep records in colors I,J,K respectively. For equal passive bins use two colors, with I in the first. These operations cost at most a constant factor. Thus throughout a given proof bins have fixed roles, and in the second, shared-bin calculation **every** record has its J and K in one bin. Suppose after thinning we still have at least \(t h z^{.999}\) records.

## 2. Active labels and peeling

Use just the IJ pair with weight \(1/h\) of each record. Apply [the parent construction](SignedTripodSaving.md#1-producing-long-cycles-with-many-genuinely-free-contacts) directly with \(n=t\). No large-core reduction is needed since the imposed logarithm bound gives \(\log^3(2t)=o(T)\) at \(T=\lceil z^{.004}\rceil\). Indeed the projected pair mass per bin is at most z and the mass on each pair at most one. Until \(t z^{-.001}/100\) bins have been used, the remaining mass exceeds \(t z^{.999}/8\). Thus the same least-order density test gives minimum weighted degree above \(z^{.999}/16\), expansion \(\gtrsim1/\log^2(2t)\), and diameter \(O(\log^3(2t))\) even after \(T+1\) deletions. All estimates concern just the IJ graph.

Take paths of T edges as there, closing by a short fresh connection and using at each internal bin a turn with at least \(h z^{.999}/100\) intermediate registered contacts. Record those contacts **only on the I side**, retaining a positive fraction by alternation. Exclude records meeting another bin of the same parent at J or K. This costs at most \(2Th\) per I bin by hypothesis. The active-parent sampling still keeps \(\Omega(t h z^{.998})\) records, each with one active I and passive J,K. A record used to form an active parent cannot survive this test because both its I and J would be on active parents.

The active labels are these parent cycles of lengths between \(D=\lfloor B z^{.002}\rfloor\) and \(U=\lceil Bz^{.005}\rceil\). The passive labels are the individual remaining bins. Every active-passive label pair is in at most
\[
                              m_0=2Th
\]
records. This is the only multiplicity bound after forming parents. A label has at most U contacts. Split each active label into sectors of at most \(\lfloor D/128\rfloor\) sites, choosing a cyclic origin. Use each passive bin as a separate sector. There are \(O(t)\) sectors by the total-length bound there.

Set
\[
 W_0=\lceil z^{.014}\rceil,\quad \tau=\lfloor h z^{.990}\rfloor,\quad
 \pi=z^{-1/4},\quad t_0=\lfloor h z^{.65}\rfloor,\quad
 L=\lceil z^{.120}\rceil .
\]
Use sector threshold \(\tau\). For every integer \(2\le W\le W_0\) take the classes in each sector by role, contact coordinate and price vector \((a,b,c)\) modulo W. In the shared passive bin take **both** coordinates modulo W in the passive class. A sector then has \(O(W_0^6)\) classes, and an active one still only \(O(W_0^5)\). Count records at each sector and class. Use class threshold \(\tau/(20W_0^6)=\Omega(h z^{.906})\).

For distinct passive roles there is one more peeling rule. Call a passive pair heavy here if originally, after active-parent selection, it occurred on more than \(H=\lceil h z^{.4}\rceil\) records. For each such pair require threshold two per nonempty class with the two passive coordinates and price vector modulo W, for every W. There are at most \(tB/H=O(t z^{.6})\) heavy pairs. Their entire threshold sum is \(O(t z^{.684})\).

Also impose the threshold \(2H(4L+10W_0)\) on the subset from the originally light pairs of every passive J class. This costs \(O(t W_0^5 H L)=O(t h z^{.590})\) in total. Both extra rules concern distinct passive bin systems only.

As in [the simultaneous class proof](SignedTripodSaving.md#2-simultaneous-classes-and-end-lists), use the potential equal to surviving record count minus all still imposed thresholds. Delete a deficient label sector or class in full with its incident records, dropping that constraint. This does not decrease the potential. This applies equally to both extra rules. The initial threshold sum is \(O(t h z^{.990})\), so the potential is at least \(t h z^{.997}\) eventually.

Sample passive labels independently with probability \(\pi\), seeking \(t_0\) links to sampled J roles at each surviving active class. The mean is \(\Omega(h z^{.656})\), and the variance is at most \(m_0\) times the mean since the I-to-J multiplicity suffices. The same two-count argument gives \(O(t z^{-.25})\) sampled labels and \(O(t z^{.070-.652})\) failing active classes. Save a list of \(t_0\) such links at each successful active class. Remove from interior consideration all sampled labels and all active sectors with a failing class, including incident records at **any** role. The loss is \(o(t h z^{.997})\) by the contact cap U. All saved lists on surviving sectors are for actual IJ routes only. An unused K is not visited even when it lies on that same sampled bin. Peel again whenever necessary.

## 3. Chains and the three corrections

The [variable progression argument](SignedTripodSaving.md#3-building-the-variable-progression) uses a chain of L active labels, alternating with passive visits, starting and ending active. Use **only** IJ links on this main chain. At every departure from an active label choose a record whose two passive labels have not been encountered, reserving even unused passive labels from earlier records if desired. At each return to an active label avoid all active labels encountered. For an ordinary passive departure using JI this latter restriction suffices, since K is not visited. Thus any required exclusion on these steps costs \(O(m_0(L+W_0))=o(\tau/W_0^6)\) candidates by the active-passive bound alone. At active labels we still have at least \(\tau/3\) possible outgoing coordinate differences on one side. Each is a single real contact leading to a new label.

Use exactly the same adaptive step with \(F=\tau\), \(C_0=W_0\), \(N_0=\lceil h z^{1.026}\rceil\), obtaining by \(z^{.100}\) active turns a progression with step \(2\le W\le W_0\) and span \(W(N_0-1)\). The growth estimates there use only the number of possible differences and the parent length bounds. Group all subsequent internal turns in packets of at most W increments divisible in sum by W, leaving fewer than W ungrouped. Each packet can be added without a gap since \(WU<W(N_0-1)\). Include one provisional link from each of the two terminal lists, in the now known modulus W and the class of the incident record. The two added turns can be taken linear in their sectors and zero modulo W. The initial residue modulo the odd part u of W is known independently of the final list entries.

At the last active label extend using the arriving price vector modulo W and at each intervening visit match the coordinate of the incoming role modulo W. On reaching a new last active label replace the provisional list by its corresponding list whose link price has the same residue. The additions
\[
                    2a,\qquad 2b,\qquad a+c+b \pmod W           \tag{2}
\]
use the routes I,J,I and I,K,I and I,J,K,I respectively, with a different record at every arrow. The first two work by the same active-passive exclusions. We verify the third.

* **Distinct passive bins.** From the active class choose a record r with both J and K labels fresh, using IJ. If its passive pair is heavy, the extra threshold ensures a different record s on this same pair matching both coordinates and the vector. If light, stay at its J in the passive class and choose a different s with a fresh K. Use the extra light-subset threshold of §2. It leaves at least \(2H(4L+10W_0)\) light records in this class, and each previously encountered K label costs at most H among them. Take JK at s, then use a third record in the K class to leave via KI to a fresh active label. The middle record s can have its **unused** I anywhere. Its J was fresh before the first arrow, so it was not used earlier, and the last choice can exclude both current records.

* **Shared passive bin.** Name the two coordinates \(j<k\) for each record. Pick the fresh passive label by the chosen active departure record r, provisionally leaving open whether to use IJ or IK. In the joint passive class of r choose at least four other records avoiding old active labels, by the active-passive cap. Among them two have one of these three properties together:
  1. \(j>j_r\).
  2. \(k<k_r\).
  3. \(j<j_r<k_r<k\).

  In cases 1 and 3 choose their order s,t so \(k_s<k_t\). Use IJ at r, JK at s and KI at t, joining \(j_r\) to \(j_s\) and \(k_s\) to \(k_t\) inside the passive bin. The two closed intervals are disjoint since \(\max(j_r,j_s)<k_s\). In case 2 reflect the bin and interchange J,K in this construction. This only changes the order of the three summands in (2). Each passive turn costs zero modulo W, and the final active label is fresh. The first and last links never visit the other passive foot of their own record. Thus this apparent double visit to one bin is physically simple.

The increments (2) generate all residues modulo u, since their integer combinations include the three signed expressions of §1. At most \(u-1\) nonnegative additions achieve residue 1 there. During these additions, count all labels of every already chosen record when avoiding earlier labels on a new active departure. This costs only \(O(m_0(L+W_0))\). On the middle light step above there are at most \(4L+10W_0\) previously encountered passive labels. The turn counts allow the extra passive turn inside a shared bin, since each increment uses at most three links.

Every resulting chain still has the full progression of its residue between \(LD/16\) and \(3LD/4\) in the sense of [the chain estimate](SignedTripodSaving.md#4-the-adjustment-on-fresh-records). Indeed the early turns cost \(O(z^{.100} U)=o(LD)\), later short turns cost at most \((2L+3W_0)D/128\), and each link costs at most \(B=o(D)\). At least \(L-2-z^{.100}-W_0\) active turns can contribute at least \(127D/128\) on their long choices.

## 4. Closing the contradiction

Delete each used interior label and all incident records, and repeat after peeling. Each chain costs \(O(LU)\) in potential, so we get \(\Omega(t z^{-.128})\) chains with disjoint interior labels. The [simple end graph argument](SignedTripodSaving.md#5-extracting-a-simple-end-graph) now applies unchanged. In particular, one choice per end list independently has loop probability at most \(m_0/t_0\), and expected pair collisions per chain at most \(2Um_0/t_0^2=O(z^{-.291})\). These use only active-to-sampled multiplicity and the U contact cap, including in the shared-bin case.

After retaining a simple graph, thin to one W and initial residue modulo W, and impose one contact residue modulo W chosen independently per sampled bin. There are still \(\Omega(t z^{-.184})\) edges on \(O(t z^{-.25})\) vertices, so the consecutive-even-length argument there finds a dyadic in the common window. In this final cycle every sampled bin has just one turn. Every interior segment uses only its own labels, with the sole repeated passive visits already checked to be disjoint. Every record used at any step contributes one actual route. This proves (1).

## 5. A longest-rail consequence, even at disparate prices

Use a maximizing rail A of [far bare returns](far_bare_returns.md#1-result-and-placement), including the level-zero version with f protected. More generally use a physically measured path of total score \(M\ge2\), with at most a fixed number of protected steps. Away from those steps the score is the true length of the chosen realization. Assume all the following comparisons: a replacement omitting only unprotected gaps by the supplied private bare passages, still giving a simple path between the rail ends and retaining every protected step, cannot increase the score. In particular we will use single-gap comparisons and the two- and four-ear rethreadings below. The scores outside omitted gaps cancel exactly even if large or protected terms are traversed backwards.

Take a disjoint family of genuine bare tripods with distinct feet on A, missing A otherwise. Suppose at least one leg of each tripod has power length and the maximum of the three pair lengths is at least \(R\ge2\). For a cheapest pair assume **either** its own price is at least R **or** its two tips are at least R apart along A. Measure this latter separation on unprotected intervals. It is enough to assume the condition when the two tips are not separated by a protected step. Along the polynomial regime \(R\ge M^\alpha\) for fixed \(\alpha>0\), suppose all individual prices are \(O(M)\). Then the family has size
\[
                           O\big(M R^{-.0005}\log(2M)\big).    \tag{3}
\]
For the far-return domain the simple-path score bound there allows the \(O(M)\) cap with M taken to be the ambient score bound, increasing it from the rail length if needed. An equally valid convention is to bound the total rail score and the individual prices by one common M.

Take each doubling class of maximum pair price in \([D,2D)\) separately. Call the cheapest pair xy and remaining foot z. Both xz and yz have price at least \(D/2\) since the three lengths obey triangle inequalities. Take consecutive bins of at most \(D/128\) actual sites, splitting at protected steps, with \(O(1+M/D)\) bins. One may use the full physical realization between logical sites, cutting also inside unprotected slots. A gap in a bin is always a physical difference of the fixed realization. The z bin is distinct from those of x and y by the single-gap comparison. Set \(B=2D\), \(h=\lfloor B/\sqrt R\rfloor\). Call a pair of **different** bins heavy if it occurs together on more than h records, counting any pair of roles.

Records admitting a foot I separate from the other two bins and with neither pair at I heavy cost \(O(M R^{-.0005})\) by (1), with \(B/h\ge\sqrt R\). This includes the case where x,y share a bin and z is incident to no heavy pair. The logarithm condition follows from the polynomial regime.

Call a bin pair long-heavy if it is used by at least five different records **on one of their two long pairs** xz or yz. These edges form a noncrossing graph. Indeed any two long ears using the same bin pair have opposite orders, or replacing the two small within-bin gaps by the interlaced ears and reversing the intervening part improves A. For two alternating long-heavy pairs take two witnesses for each, all four records distinct. The eight tips are paired in order \(16,25,38,47\), and the rethreading
\[
                             1,6,7,4,5,2,3,8
\]
omits only the four gaps \(12,34,56,78\), giving an improvement. This is the [four-ear argument](fan_scales.md#separating-close-tips) without a parity restriction.

There is a minor role-count convention needed here. A bin pair may be heavy through almost exclusively **short** occurrences. If a heavy pair is not long-heavy, discard its at most four long occurrences. There are \(O(t B/h)\) heavy pairs on t bins, since the contacts are distinct and each site participates in at most two comparisons of a record. This costs \(O(M/h)\) records. In the remaining records every *used long pair that was heavy* belongs to the noncrossing graph. Every bin has at most \(2B/h\) incident heavy pairs, including those heavy only for short occurrences.

Among records left, if x and y share a bin their pair with z must be long-heavy. Otherwise at least two pairs are heavy, since a triangle with only one heavy edge has an eligible isolated foot I. Thus there is a long-heavy pair and either a repeated bin or an adjacent heavy pair. There are \(O(t B/h)\) possible triples of bins: the long-heavy graph has \(O(t)\) edges by outerplanarity, and at either end there are at most \(2B/h\) heavy partners. The constant role permutations do not matter.

At fixed bins for x,y,z the orders of x and y are the same relative to each other because both are reversed from z. There are two possibilities.

* **Three different bins.** There are at most two records. Indeed name x,y so that the bins are in cyclic order X,Y,Z, and number three records by increasing x and y coordinates. Use the xz ear of record 3, the yz ear of record 1 and the xy ear of record 2. Reading the selected tips from X gives \(x_2,x_3,y_1,y_2,z_3,z_1\), paired \(14,25,36\). This antipodal matching is unchanged by cyclic rotation, so in actual rail order we can rethread \(1,4,5,2,3,6\), omitting only the three unprotected gaps \(12,34,56\). The two long prices alone more than pay for those gaps.
* **The x and y bins agree.** The entire intervals between x and y are disjoint for different records. Indeed comparing the xz or yz ear of one record with either long ear of another forces reverse order, whichever of their two near tips we use. Each interval has length at least R by hypothesis and the single-gap comparison. Thus at most \(O(B/R)\) records occur.

The nonprojection cost per doubling class is therefore
\[
                  O(M/h+t(B/h)(B/R))=O(M/\sqrt R).
\]
This proves (3) on summation. In particular the high-rank output of [the first inner site test](first_bare_rung.md) with at least one polynomially long leg and near-linear cardinality must allow a subfamily of that order with the other two tips close on A and joined at low cost. Having just a polynomial span on the original return need not imply a lower bound on its cost.

The [finite checks](check_one_foot_signed.py) and [receipt](check_one_foot_signed.txt) exercise the shared-bin corrections for every order of five ordered endpoint pairs, the three odd-part corrections for bounded prices, the bin-edge patterns and the antipodal rethreading. The asymptotic proof is a written argument, without formal certification.
