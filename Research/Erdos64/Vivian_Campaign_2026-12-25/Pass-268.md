# Pass 268 — verified chorded-hexagon menus, sharper finite box, two-defect factor census, and physical seam cycles

**Status: unrestricted Erdős #64 remains OPEN.** Principal head [65a0034](https://github.com/EvanDashRust/Conjecture-Killers/commit/65a00348c4b2b3defaa0f2c7d78372bf2ad4429c) states a major conditional-on-factor theorem: every nonempty simple cubic graph with a spanning six-cycle factor has a dyadic cycle, including arbitrary internal chords. It uses an intricate computer-assisted finite local certificate with neutral rescaling and end changes. I inspected the proof's scope, price arithmetic, and later path/circuit cases. I did not run its repository programs or independently certify all the fan/end classifications. The result does not establish a six-cycle factor at an arbitrary minimum counterexample. Clarence remained at [2ebffb5](https://github.com/EvanDashRust/Conjecture-Killers/commit/2ebffb514a71912485ee2108b76322b8cc8817c2), with the previous Lean package scope.

## 1. Independent local menus and Lean interval verification

The independent [local menu program](Lean268/HexMenu268.py) tests all disjoint internal non-rim matching chord sets on a hexagon. Exactly the empty chord set and the six single distance-two chords avoid squares. It computes actual internal simple paths between all available seam sockets. Price includes one extra seam, as in the principal's [chorded hexagon proof](https://github.com/EvanDashRust/Conjecture-Killers/blob/65a00348c4b2b3defaa0f2c7d78372bf2ad4429c/Research/Erdos64/work/astra63/chorded_hexagons.md).

| Site | Menu | Prices |
|---|---|---|
| plain hexagon | H1 | 2,6 |
| plain hexagon | H2 | 3,5 |
| plain hexagon | H3 | 4 |
| chorded hexagon | r | 3,4,5,6 |
| chorded hexagon | a | 2,5,6 |
| chorded hexagon | s | 4,5 |
| chorded hexagon | w | 3,4,5 |

All 21 socket-pair menus agree with the principal. All adjacent price gaps are at most four.

In Lean, `SumMenu` is an existential **exact** sum, not a convex hull. A width-three filled interval absorbs any price set with no gaps exceeding four. Proof: if target x is at least the sum of minima, choose the largest allowed menu value no more than x minus the first minimum (or use its maximum when the target is above it). The short gap bound and width-three interval supply the needed exact first summand. This gives a full interval after any neutral r turn, in any position and with arbitrary other turns. A separate arithmetic theorem proves that a full interval [L,U] with L>=2 and U>=2L-2 contains a power of two. With L>=4 this is a valid dyadic cycle price, assuming physically independent realization.

Three a turns give the entire integer interval [12,18] directly (for example 12=2+5+5, 13=2+5+6, ...). Extra turns extend a filled interval, so a circuit with at least three a turns and total slack at least ten hits. The Lean proof explicitly constructs all seven prices, then applies the general interval lemma.

For H-only segments with n1 distance-one and n2 distance-two turns, n2>=1, the arithmetic gives every integer of the correct parity from 2*n1+3*n2 to 6*n1+5*n2. Choose i of the four-unit increments and j of the two-unit increments. Any integer between zero and 2*n1+n2 is 2i+j with i<=n1 and j<=n2. This is checked in Lean using actual chosen summands.

Add any one of r,a,s,w to such a parity interval. The result contains the entire inner interval [L+3,U-3]. The proof chooses a physical R menu price of the required parity with bottom/top losses at most three. At menu a the even choice 2 is valid at the upper edge because the relevant difference has even parity; no fictitious central price is introduced. When this inner interval has width at least three, adding the remaining menus preserves the three-unit loss at each end, so slack seven suffices. These are precisely the interval claims that underlie the principal's mixed-turn bound.

### Sharper mixed-miss arithmetic

For k>=5 H turns in a paired segment with imbalance at most two, at least one distance-two turn is present and the parity interval has width at least 10. Thus the preceding mixed-turn inner-interval lemma already applies at k>=5, not just at very large k. Under the principal's single-test estimate (twice the slack)

    k - 30 + 4a <= 2*sl,

a mixed miss with k>=5 necessarily has sl<7, hence **k+4a<=43**. A miss with a>=3 has sl<10, hence k+4a<=49. In particular the principal's safe rectangular k<=59,a<=12 bound can be sharpened to **k<=43,a<=12**, with these triangular restrictions, for the mixed single tests. The numerical implication and the physical-menu preconditions on the H/R counts are both checked in Lean. This is a more economical search box, not a re-execution of the full fan certificate. The original larger box is not invalid.

## 2. New independent complete finite factor census, including two defects

The independently written C++ search begins with one hexagon and recursively adds the perfect-matching seams or single optional internal chords. It checks a new physical edge against **every simple path of length 3,7,15,...** between its endpoints, before adding it, so the first forbidden cycle is detected as soon as completed. A fresh untouched hexagon is interchangeable and rotatable: the first contact can be taken to socket zero of the next fresh site without losing an isomorphism class. At each step a chosen free socket is exhausted over every available old socket, every fresh-site possibility, and the defect alternative when allowed. A connected component completes when all live sockets are resolved. The MRV pivot changes order, not coverage.

* Full dyadic tests: complete zero-witness search through **nine hexagons (54 vertices)** for the zero-defect cubic class, all internal chords allowed. At cap nine: 16,954 recursion nodes, 4,649,406 rejected edge tests. The cap-ten run timed out, not closed.
* A separate truncated-cycle variant tests only 4,8,16. Zero full candidates still remain through nine hexagons (27,845 nodes at cap nine). Thus for those finite orders even the stronger short-cycle assertion holds. It is not a claim about orders beyond the exhausted bounds.
* **New two-defect class:** allow exactly two bivalent sockets, all others cubic. By rooting at one defect (rotate it to socket zero), the otherwise same complete search with only 4/8/16 exclusions exhausts the class through **eight hexagons (48 vertices)**. At cap eight: 157,299 recursion nodes, 26,082,598 rejected edge tests, no complete candidate. Cap nine timed out. Thus any dyadic-free subcubic graph of minimum degree two with at most two bivalents and a spanning hexagon factor has at least **54 vertices**. Defect count is even by degree sum on a multiple-of-six order. If disconnected, either a zero-defect component or the sole two-defect component is itself covered by the exhaustive smaller connected search. This is a lower bound for the **hexagon-factor restricted** two-defect class, not a bound for the general M or M3.

Alternate independent Python fixed-pivot enumerator confirms zero complete candidates through four hexagons for each defect count; its node counts differ because it uses a different pivot strategy. Full sources and receipts: [all dyadic C++](Lean268/HexFactorSearch268.cpp), [full receipt](Lean268/HexFactorSearch268.log), [extended receipt](Lean268/HexFactorExtended268.log), [4/8/16 variant](Lean268/HexFactorShort268.cpp), [receipt](Lean268/HexFactorShort268.log), [rooted defect variant](Lean268/HexFactorPinned268.cpp), [receipt](Lean268/HexFactorPinned268.log), [alternate Python](Lean268/HexFactorReplay268.py), [receipt](Lean268/HexFactorReplay268.log). Timed-out and interrupted rows are explicitly not closed. The alternative cheap-MRV pilot also had bounded successes in exhausting small prefixes and no new bound; source and partial receipt are retained separately.

## 3. Actual seam-cycle assembly, not just adding prices

We also extend Pass 267's seam analysis in Lean. Four actual paths P,R,Q,L forming a closed chain have a simple physical cycle whenever the four support tails are pairwise disjoint and total length>=3. The support tail of a zero-edge connector is empty: a shared seam vertex needs no fictional positive-length connector. The cycle length is exactly the sum of the path lengths. This uses Mathlib's walk and simple-cycle definitions.

In particular equal power-minus-one prices on the two side paths give a physical dyadic cycle when the two connector lengths total two. The Lean theorem explicitly takes actual paths and all six tail-disjointness tests; it does not assume arbitrary simultaneous routing. This is a reusable exact cycle certificate for Pass 267's separator caps.

For offered prices p=2^i,q=2^j >=4 (i<=j), and total connector length c between 0 and 4, the specific power-minus-one paths yield total length p+q+c-2. It is dyadic **only if i=j and c=2**; the numerical rigidity is also proved in Lean. If i<j it is strictly between q and 2q, and if i=j it is strictly between q and 4q, where only 2q can hit. The small price 2 (adjacent ports) is excluded from this rigidity statement. Thus one cannot close c=0,1,4 merely by selecting the two previously guaranteed large prices: one needs a different actual path-length choice. This identifies the precise outstanding seam obstruction.

## 4. Verification boundary

The principal's arbitrary-order chorded-factor proof remains a written finite-coverage argument and local checker, not independently certified here as a full Lean theorem. The new Lean menu results and physical cycle assembly, and the independent bounded matching searches, verify separate components and improve the conditional search limits. In particular the restricted two-defect search through order 48 cannot be substituted for an unrestricted order-48 search.

Lean 4.38.0-rc1/mathlib 59eeb892: [menu source](Lean268/VivianHexMenus268.lean), [physical seam source](Lean268/VivianSeamCycles268.lean), [build](Lean268/build-receipt.log), [fresh kernel replay](Lean268/vivian-kernel-replay268.log), [hashes](Lean268/SHA256SUMS). The 26-root replay checks 4,595 transitive declarations including proof bodies, only propext, Classical.choice and Quot.sound, no sorry/unsafe/partial. [Fast pivot pilot source](Lean268/HexFactorFast268.cpp), [partial receipt](Lean268/HexFactorFast268.log). The exact-cycle lemma accepts genuine support-tail disjointness as a premise. Future work should establish that premise automatically from every Pass 267 separator cap and use constrained price menus beyond the two guaranteed prices.
