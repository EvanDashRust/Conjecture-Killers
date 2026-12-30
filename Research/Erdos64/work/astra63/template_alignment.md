# The arithmetic chain can pass all fixed-offset template tests

30 December 2026 UTC. This strengthens the numerical example in [positive-offset comparisons](offset_alignment.md). It concerns price sets, not actual ordinary bodies.

Use the [template convention](no_raw_fan.md). A raw edge contributes two incidences at each end, a bare unit edge one. The bare edges form a simple graph. Let m tend to infinity. The modified example still has every property of the numerical chain in [Section 2](offset_alignment.md#2-the-extended-numerical-test), including:

* all genuine forward pair exclusions with the choices 1 and 3 at every interruption, \(o(n)\) exceptional sites, total interruption charge \(o(n)\), maximum price \(o(n)\);
* one power and one power plus one per menu, a unit step, positive absolute density and vanishing relative maximum gap;
* all the listed one-, two- and three-site comparisons.

At the same time give raw label i the menu \(A_i-2\). **Every** nonempty finite template with all counted degrees at least three except possibly one degree two, and at most m bare edges on each simple circuit, has a dyadic hit unless there is already a bare one-defect counterexample through its order. Arbitrarily many occurrences of each label are allowed. Thus even the whole collection of tests with any fixed bare-offset bound does not yield a uniform contradiction from these numerical data. The m used here grows extremely slowly relative to n. No half-density condition or test at arbitrary offsets depending on n is claimed.

## 1. A useful word

There is a fixed power of two \(J\ge16\) and a binary word w on \(\mathbb Z/J\), with \(w_{i+J/2}=1-w_i\), satisfying the following condition. For any six constants \(a_i,b_i\in\mathbb Z/J,\ 1\le i\le3\), and any six prescribed bits, there are residues p,q such that w gives these bits, in order, at
\[
               a_1+p,\ b_1-p,\quad a_2+q,\ b_2-q,\quad
                         a_3-p-q,\ b_3+p+q.                     \tag{1}
\]

Choose the first half of w independently and uniformly. Among the \(J^2\) pairs p,q, at most \(60J\) have two of the six indices equal modulo \(J/2\). Indeed their difference has at least one nonzero coefficient of magnitude at most two. For any fixed value of the other variable, at most four residues solve the equation. Greedily retain pairs with disjoint sets of six half-word coordinates across all retained pairs. A retained pair blocks at most \(72J\) pairs by the same calculation with one coefficient of magnitude one. Thus for large J we obtain \(J/100\) independent trials, each with success probability \(1/64\). The failure probability summed over the \(64J^6\) requests is less than one for J sufficiently large. Fix any such word.

## 2. The changed cells

Use the construction in [Sections 3–6](offset_alignment.md#3-tags-and-two-bands), with the following constant changes. Choose m sufficiently large relative to J. The period \(L=4P\) now has J cells of even width \(h=L/J\). Replace the 16-cell word by w. There are at most \(Jm\) switches in the list. Use \(10Jm\) for the bound on low-residue shifts in that proof and \(20Jm\) for the corresponding end discard. Impose a cell buffer of \(10Jm\) on both signs of all bulk prices, and as before discard all sites within \(100\cdot2^{R_2}\) of an unshifted cell boundary. Take \(P>m^2 J 2^{R_2+10}\). In particular every cell covers a whole number of the complete binary ranges. These adjustments affect no checksum estimate beyond constant factors depending on J. We use the same definition
\[
          U=\{t\in\mathbb Z:t\bmod2=w_{\lfloor(t-P)/h\rfloor}\},
                      \qquad V=\mathbb Z\setminus U .
\]
Here w is read periodically. The fixed and bulk prices obey \(x_i+a\in U,\ x_i-a\in V\) with their buffers. The fixed prices have this property by the half-word complementation and the cell trims, precisely as for the old word. Every nonvariable pair would need a power divisible by L. Its two endpoint residues would coincide after an even shift of at most \(2Jm\), impossible.

At a site x, a bulk residue \(r\bmod L\) is eligible if \(x+r\in U,\ x-r\in V\), both at distance at least \(10Jm\) from every cell boundary. Offer it in **every** period \([Lv,L(v+1))\) for \(1\le v\le\ell=\lfloor\sqrt m\rfloor\). If any offered price of this residue would permit a forward collision with a variable price, remove the residue at x in all periods. By [the sparse sign estimate](offset_alignment.md#5-forward-exclusions), this removes only \(o(P)\) residues per site, uniformly. All the previous forward exclusions and reverse tests continue to hold.

## 3. Three sums

For any three sites \(x_1,x_2,x_3\), allowing repetitions, and any residue \(C\bmod L\), the three eligible sets have at least \(\Omega_J(P^2)\) triples summing to C. Choose integers \(u,v\in[0,h)\). Before the choices of full cells, take offsets
\[
                     u,\qquad v,\qquad C-u-v .
\]
For a given choice, the three plus and three minus positions already determine their parities and their residues within their cells, because h is even. Exclude a choice if any position is within \(10Jm\) of a cell boundary. Each position is uniform modulo h for uniform u,v, so at least \(h^2/2\) pairs remain. Now add to the offsets
\[
                        ph,\qquad qh,\qquad -(p+q)h .
\]
The indices of the cells read in U and V shift exactly as in (1). Prescribe the parity of each plus position and the opposite parity of each minus position. Property (1) gives a suitable p,q. Different u,v produce different triples modulo L. This proves the claim. Deleting \(o(P)\) residues per site removes only \(o(P^2)\) triples for a fixed C, since after one residue is fixed there are at most L choices of the others. In particular each site still has \(\Omega_J(P)\) bulk residues in every period. This also proves the required positive density and the \(O(P)\) absolute mesh bound for the individual menus.

Every triple sum of the full \(A_i\) now contains
\[
                           [6L,\ 3\ell L] .
\]
For an integer in that interval choose the three retained residues in \([0,L)\) with the prescribed residue sum. Subtracting them leaves a multiple of L with quotient between 3 and \(3\ell\), a sum of three integers in \([1,\ell]\). Partition any k terms with \(k\ge3\) into j triples and at most two leftover terms. Set each leftover term to P. For any \(0\le t\le m\), the resulting interval in the raw sum shifted by t starts at most at \(6jL+2P+m\) and ends at least at \(3j\ell L-2k\). Its lower endpoint is positive and its upper endpoint exceeds twice its lower endpoint for m sufficiently large, uniformly in k. It contains a dyadic.

## 4. Template reduction

For a single raw label i, the shifts 0,1,2 hit by the variable offsets 2,1 and the power P respectively. The other shifts through m hit by the negative variable offsets. For two raw labels the shifts 0 through 4 hit by the four fixed reverse spacers and \(P+P\). For any remaining missed shift \(t\le m\), the two labels necessarily lie in the same absolute cell and
\[
            t=4+\big|\,2(y_i\bmod T_2)-2(y_j\bmod T_2)\,\big| .
\]
Indeed the congruence from [the pair test](offset_alignment.md#6-reverse-hits) for \(t-4\) has no wrapping alternative since both residues were trimmed at the two ends. The pair cannot have equal residues.

Suppose a template has no hit. In any nonbridge block, every two distinct raw edges belong to a common circuit. By the three-sum result it contains exactly those two raw edges. Thus every raw label in that block can be renamed \(2(y_i\bmod T_2)\). These integers are distinct in the block, and every missed pair shift has the required form \(4+|i-j|\) in the new names. A raw loop is already impossible by the single-label test. The [block proof for the fan](linear_fan_geometry.md) therefore applies block by block, since all single shifts hit, all sums of at least three raw labels hit, and the only remaining pair misses have precisely its required form. It gives a bare one-defect comparison through the template order or a failure of the template degree condition. This is exactly the stated implication.

No realization as disjoint two-terminal graphs is part of the construction.

## 5. Two further allowances

**Density.** For any fixed \(\varepsilon>0\) the menu densities can be at least \(1/4-\varepsilon\). In Section 1 require also that every discrete reflection \(i\mapsto b-i\) of the word disagrees on at least \((1/2-\varepsilon)J\) indices. To see this is compatible, work modulo \(J/2\). After omitting at most two fixed coordinates of an involution, the remaining orbits have size two. Each contributes either zero or four disagreements in the whole word, independently and with probabilities \(1/2,1/2\). The fourth centered moment of the sum is \(O(J^2)\), by expansion since no index can occur just once in a nonzero term. Thus at fixed \(\varepsilon\) the failure probability is \(O_\varepsilon(J^{-2})\) per reflection. Take the union bound along with the requests of Section 1.

For any x, the real measure of disagreement between the two letters at \(x+a-P,x-a-P\), over one period in a, is at least \((1/2-\varepsilon)L\) by linear interpolation between two discrete reflections, as in the [earlier example](checksum_alignment.md#extension-with-large-menus). On each constant-letter interval with disagreement, one parity of a works. Rounding and buffers cost only \(O_J(m+1)\) and the final deletions \(o(P)\) per period. The first period and the last partial period cost a vanishing fraction of the total length range. This proves the stated density after enlarging m.

**Actual bounded thin-step menus in the arithmetic test.** Fix any constant \(C\ge3\). At every interruption one can instead allow any nonempty set of odd positive advances at most C. Give it any upper and lower endpoint prices in \([1,C]\), even all of them. In addition to plain pairs, impose the [nested cap test](general_pole_geometry.md#bounded-advance-positions-on-a-clock) with one or both endpoints interruptions. The lower endpoint at the earlier step starts after that step's own advance and the upper endpoint at the later step ends before its advance. For a plain endpoint use the same cap at its stated coordinate, as before. This too can be met.

Choose a common odd \(C'\ge C\) and at most \(C+2\), use this for the coordinate drift per switch and allow every positive odd advance up to \(C'\). Everywhere replace \(3k-2l\) by \(C'k-2l\), with \(0\le l\le(C'-1)k/2\). In (1) of [the tag construction](offset_alignment.md#3-tags-and-two-bands) use the same range. Multiply all buffers proportional to \(Jm\) by \(10C'\). All estimates are unchanged apart from fixed constants. The unshifted position of an interruption is on the grid \(h\mathbb Z\), where h is a power of two.

* Between two interruptions, the charge is a **positive** multiple of h plus a strictly positive amount \(O_C(Jm)\). This cannot be a power, since every power larger than h is divisible by h.
* At a fixed or bulk plain price and an interruption, any target power is at least P and hence divisible by h. After allowing all endpoint and drift adjustments, the relevant \(x_i\pm a\) would be too close to the grid by the fixed and bulk buffers.
* At a variable price the distance from its site to the interruption is at least \(100\cdot2^{R_2}\) in unshifted coordinates. The target power is therefore divisible by \(2T_1\). The grid and \(2q\) are also divisible by \(2T_1\), leaving \(\pm2y_i\) plus a shift of size \(O_C(Jm)\). The low-residue trim rules this out.

The first-band tag recovery for distinct cells still works with that larger constant drift. The parity of the coordinate in each cell is unchanged, and the count of possible reductions is still \(O_C(Jm)\). No assumption is made on consistency of arbitrary numerical connector choices with the internal geometry of a marked graph. Only the indicated forward tests of such connector choices have been included.

[Finite controls](check_offset_alignment.py) and [receipt](check_offset_alignment.txt) test the carry rule, short tag arithmetic, example word and probability calculations. They do not certify the limiting argument or any graph assertion.
