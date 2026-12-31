# A single allowed separation at every pair of a dense numerical star

31 December 2026 UTC. The [periodic example](high_fan_price_barrier.md) has an important weakness. At a large multiple of its period, a proposed rim closure can preserve all the pair tests. This construction removes that weakness, still with a largest price \(n^{1+o(1)}\). It is a **control on price sets only**, without any claimed realization by genuine logical slots.

## 1. Result

Fix \(k\ge2\). For all sufficiently large n there exist integer menus \(A_i\subset[1,P]\) at the consecutive sites \(1\le i\le n\) of a path leading to one outside label, with
\[
             r=\lfloor(\log_2 n)^{1/10}\rfloor,\qquad
             P=n\,2^{O_k(r^4)},\qquad P/n\to\infty .
\]
The following properties hold simultaneously.

* For all \(i,j\) (repetition permitted) and integers \(-n\le d\le n\),
\[
   (A_i+A_j+d)\cap\{4,8,16,\ldots\}=\varnothing
                    \quad\Longleftrightarrow\quad
                      i\ne j\ \text{ and }\ d=|i-j|.             \tag{1}
\]
In particular **every** real two-spoke cycle price in the model avoids dyadics. Every change to any one of the distances in this range permits a dyadic. A test with a repeated index uses independent copies of a menu.
* Every interval of \(\lceil C_k r^2\log_2(2n)\rceil\) integers inside \([1,P]\) meets each menu in a positive fixed fraction of the interval, and contains r consecutive members of that menu. The constants may depend on k. Each menu also contains every price in \(D+[-r,r]\) for a power \(D>10n\) that can depend on the position.
* Put \(Z=\bigcup_i((A_i+i)\cup(A_i-i))\). All the positive sums of one to k entries of Z together miss a residue modulo an integer of order \(O_k(r)\). This bounds their consecutive interval width. Either sign of each **position** is allowed.

## 2. Preliminary sets

Use q a power of two, h a power of three, \(Q=qh\), the translated residue sets \(E_q,E_h\) and the intervals \(I_i,J_i\) of length \(400r\) from [the small-modulus construction](high_fan_price_barrier.md#2-two-small-moduli). In particular q and h are \(\Theta_k(r)\), both exceed \(1000r\), and \(t\in I_i\) implies \(t\pm i\bmod q\in E_q\), likewise for \(J_i,E_h\). No sum of one through k entries of either E is zero in its respective modulus. The cited construction uses [the Haight–Ruzsa difference basis](https://arxiv.org/pdf/1604.03015#page=9).

Use **just** the single-class events of [the periodic example §3](high_fan_price_barrier.md#3-special-offers). For each of the Q classes c of i modulo Q, choose one power \(D_c\) in increasing order, beginning above \(n2^{r+20}\), increasing by at least \(2^{12}\) at each event. Its residue modulo h is in the middle third of \(J_c\), possible with at most h additional exponent steps per event. Thus \(\log_2 D_{\max}=\log_2 n+O_k(r^3)\). Put \(D_c+[-r,r]\) in the preliminary menu at every site of that class, calling these prices special.

Take a new large dyadic modulus
\[
              N_0=2^{12}D_{\max},\qquad P=32N_0h\,2^h .
\]
The large modulus here is an integer unrelated to the one-defect order. At each i take all ordinary prices in \([q,P]\) belonging modulo h to \(J_i\). On prices **below** \(N_0\) also require membership modulo q in \(I_i\), and delete the conflict windows of [the periodic example §4](high_fan_price_barrier.md#4-ordinary-offers-and-the-only-deletions) for the single-class events only.

Precisely, in \([D'-D_c-2n,D'-D_c+2n]\) for a power \(D'>D_c\), delete only those ordinary prices below \(N_0\) congruent to
\[
                    \pm(i-c)+[-r,r]\pmod q .
\]
These windows have gaps much larger than n by distinct valuations of the centers across different c and dyadic spacing for one c. No special price is removed. Every two-spoke test at the original distance using two prices below \(N_0\) is now safe, by [the same comparison](high_fan_price_barrier.md#4-ordinary-offers-and-the-only-deletions). The last assertion in §1 already holds with modulus h by the \(J_i\) restriction, including the special prices.

## 3. A random threshold per large residue

For every residue t modulo \(N_0\) let \(\theta(t)\) take values in \(\{0,1,\ldots,n+1\}\). Keep a preliminary price a at i only when
\[
                       \theta(a-i)\le i,\qquad
                       \theta(-a-i)\ge i.                      \tag{2}
\]
To preserve all special offers first **fix** both threshold values at i for each such a. These requirements are consistent. For a fixed event and sign, positions in the class differ by at least \(Q>2r\), so only the same position can request one residue twice. Opposite signs, or distinct events, use separate intervals modulo \(N_0\) by the large spacing and \(N_0>4D_{\max}+4n\).

If \(i<j\) and \(a+b+j-i\) is a power at least \(N_0\), then \(a-i\equiv-b-j\pmod{N_0}\), violating (2). Thus all actual separations in (1) are safe, since smaller powers only require the work below \(N_0\).

To choose all unfixed thresholds, partition the residues in their cyclic order into blocks of size \(2^{\lfloor\log_2 r\rfloor}\), between \(r/2\) and r. Use independent choices in the blocks, never changing a fixed residue.

* With probability \(1/4\) set every free entry of the block to 0.
* With probability \(1/4\) set every free entry to \(n+1\).
* Otherwise take independent entries in the block, each 0 or \(n+1\) with probability \(1/4\) each, and with the remaining probability uniform from 1 to n.

The first two cases provide the long runs. The last provides sharp comparisons even when two adjacent positions must be distinguished.

## 4. Hitting every other displacement

Fix \(i\le j\) and d in the tested range. Exclude \(d=j-i\); the case \(i=j,d=0\) already works by a special offer added to itself. Choose \(x\in J_i,\ y\in J_j\) so that \(x+y+d\) is coprime to 3. The powers of two cover all units modulo h as in [the small-modulus proof](high_fan_price_barrier.md#2-two-small-moduli). Take D at least \(8N_0h\) and at most \(16N_0h\,2^h\) with precisely this residue. For every residue t modulo \(N_0\), take a in \([2N_0,2N_0+N_0h)\) congruent to t modulo \(N_0\) and x modulo h. Put \(b=D-d-a\). Both prices are in \([N_0,P]\), and b belongs to \(J_j\) modulo h.

For these prices to be retained the only tests are
\[
 \theta(t-i)\le i,\quad \theta(-t-i)\ge i,\quad
 \theta(-d-t-j)\le j,\quad \theta(d+t-j)\ge j.                \tag{3}
\]
Omit t when any of these four residues was fixed. At most \(O(nr)=o(N_0)\) trials are lost. Omit also collisions between opposite slopes in t. Each such equality excludes at most two residues by the modulus.

The first and fourth residues cannot coincide since \(d\ne j-i\). The second and third can coincide, exactly for \(d=i-j\). In that case a single threshold in \([i,j]\) suffices there. In all cases the trial succeeds with probability at least \(c/n\) for an absolute c, by requiring all involved blocks to take the independent-entry case. All other distinct entries can take the appropriate extreme.

One t involves at most four blocks, each involved by at most \(4r\) trials. Greedily retain disjoint block sets to get \(\Omega(N_0/r)\) independent trials for this triple. The chance of no success is at most
\[
                        \exp(-c'N_0/(nr)).
\]
Since \(N_0/n\ge 2^r\) and \(r=\lfloor(\log_2 n)^{1/10}\rfloor\), this is \(o(n^{-4})\). Union over all the triples proves the required hits simultaneously with probability tending to one.

## 5. Retaining positive density and runs everywhere

Write \(L_0=\lceil Q\log^2(2n)\rceil\) temporarily. Consider any one interval of length \(\Lambda=\lceil C Q\log_2(2n)\rceil\) in \([1,P]\), with fixed \(C>0\). For large n this length is at most \(L_0=o(n)\). There is a subinterval of length at least \(\Lambda/4\) above q on one side of \(N_0\) and with one fixed deletion rule or none. This follows from the spacing of the deletion windows. Fix an index i. A positive fraction of all possible starting positions in that subinterval support r consecutive **preliminary ordinary** prices at i. Indeed per whole period Q there are at least \(300r\) possible starting residues modulo h, and at least \(300r\) modulo q, even after avoiding the deleted residues for all r entries. Use the Chinese remainder theorem and drop incomplete periods at the ends.

For a candidate run at a, the required threshold locations are the two lists
\[
                   a-i+[0,r-1],\qquad -a-i-[0,r-1].
\]
Drop candidates meeting a fixed residue. Over a range of length \(O(\Lambda)\) either list can encounter fixed intervals from at most one event and one sign. Their centers are separated by Q within that event and sign. Even enlarging each by r in both directions therefore costs \(O(r(1+\Lambda/Q))=o(\Lambda)\) candidate starts. Drop also runs for which a block meets both lists, costing \(O(r)\) further starts by the condition that \(2a\) be within \(3r\) of a multiple of \(N_0\).

Each remaining candidate uses at most six blocks. It is fully retained with probability at least \(4^{-6}\), by assigning 0 to the first list's blocks and \(n+1\) to the others. One block meets only \(O(r)\) trial lists since each list moves one step per candidate start and the range has length below \(N_0/2\). Thus we can retain \(\Omega_k(\Lambda/r)\) trials with disjoint block sets. Their ordinary price runs themselves are disjoint. Independence and the binomial lower-tail bound give \(\Omega_k(\Lambda/r)\) successful runs except with probability \(\exp(-\Omega_k(\Lambda/r))\). This is \(o(n^{-4})\), since \(Q/r\to\infty\). Union over at most \(nP\) choices of location and i proves the density and run assertion simultaneously with §4. Increase \(C_k\) once for the conversion from Q to \(r^2\).

## 6. Consequence for numerical replacements

An attempted rim on three or more spoke positions using unit edges and at most n sites necessarily offers two different lengths between some pair of positions. For at least one of those lengths (1) permits a dyadic using the two spokes. The same applies to any substrate where a pair of spokes can be joined along two routes of different lengths at most n, with those pair choices and the hub closure all permitted.

Even on a tree of unit edges of diameter at most n, a safe assignment would have to use distinct indices at distinct sites, one spoke at most at any site, and exactly the original line distances. Indeed d zero also forces a power for any pair. With one incidence per spoke at its assigned site, a nontrivial tree would still leave both of at least two leaves below degree three. This rules out a universal argument on this numerical information alone that repairs one bivalent by these changes of the substrate.

The construction is not an Erdős–Gyárfás counterexample. It provides no physical full-star branches, no calculation under arbitrary new degree restorations, and no smallest obstruction. In particular it leaves open whether genuine private arms can have this pattern of power hits.

The [threshold control](check_all_offsets_star.py) and [receipt](check_all_offsets_star.txt) scan all candidate residues in the five finite threshold tests for original separations, and search for witnesses at the other separations. The earlier [periodic control](check_high_fan_price_barrier.py) checks separate arithmetic for the preliminary masks. Neither check certifies the existence theorem by enumeration.
