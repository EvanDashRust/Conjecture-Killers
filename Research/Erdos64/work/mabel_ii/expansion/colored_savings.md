# Hitting one integer with large windows and forbidden repeated labels

2 January 2027 UTC. We use [three batches of choices](expander_label_batches.md) for residues, then a separate three batches for the **integer**. A different pair of labels may be available at every price. No label may be used twice in a final realization. This version needs only a large set of sums of three differences and a unit, even if the list of individual savings is sparse.

## 1. An arithmetic statement

Use a real scale \(P\to\infty\), positive integral targets T, and an integral cap W with \(\ln W=O(\ln P)\). Assume
\[
                    P^{100}<T/W<P^{110000}.
\]
At each step permit integer savings in \([0,W]\), including zero with no label. Each offer uses a set of at most two labels, distinct when there are two. Repetition across the chosen steps is forbidden. For **every** deletion of at most \(P^{300000}\) different labels and at **each** step, let V be the set of savings still available there. Suppose
\[
                 1\in V-V,\qquad |3(V-V)|\ge W P^{-8} .         \tag{1}
\]
Here \(3S=S+S+S\). There can be many offers of one value. The total number of steps needed is at most
\[
                         \lceil (T/W)P^{13}\rceil.               \tag{2}
\]
Given that many such steps one can attain T exactly, with no repeated label. The constants allow a convenient fixed hierarchy of scales.

## 2. The modular reserve

For any \(1\le m\le W\) the reduction modulo m of \(3(V-V)\) has size at least \(\kappa m\), \(\kappa=P^{-9}\), since in \([-3W,3W]\) a residue occurs at most \(7W/m\) times. Use \(\alpha=\kappa/2000\) and \(k=\lceil 10\ln(2W)/\alpha\rceil\). In k steps we can attain at least \(0.95m\) residues even with any preassigned \(P^{250000}\) labels excluded.

Indeed let S be the current set, initially zero only, and fix a realization for each member. In the next step also exclude all labels on more than \(\alpha |S|\) of those realizations. There are at most \(2k/\alpha\) such labels. For each remaining value fix an offer, which is compatible with all but at most \(2\alpha |S|\) old choices. Let U be the new attainable set under the preassigned exclusions, so \(S\subseteq U\). For each \(d\in V-V\) we have
\[
                        |U\cap(U+d)|\ge(1-4\alpha)|S| .
\]
Use both offers separately from a common old choice. Thus if \(|U|\le (1+\alpha)|S|\), each such translation misses at most \(5\alpha|U|\) points of U and each member of \(3(V-V)\) misses at most \(15\alpha|U|\), by subadditivity. This symmetric generating set contains one and has Cayley diameter at most \(3/\kappa\). Indeed along any shortest path its translates at every third vertex are disjoint. Consequently all translations miss at most \(45\alpha|U|/\kappa\) points. Averaging over the cyclic group gives \(|U|\ge0.95m\). Without such a step the size would exceed m by the end.

Use three blocks of k steps, always respecting a common prescribed list of at most \(P^{240000}\) exclusions. At each completed block fix one realization per attained residue and bar in later blocks each label occurring on more than \(m/(100k)\) of those realizations. This costs at most \(200 k^2\) labels per block. For any prescribed sum modulo m, at least \(0.85m^2\) triples remain after accounting for missing residues. For a pair of blocks in order, the realization of any later value conflicts with at most \(2k\cdot m/(100k)\) earlier ones. Thus conflicts at that pair remove at most \(m^2/50\) triples since the third value is fixed. Some triple is legal. The argument includes \(m=1\), which also follows by taking only zero.

Hence \(3k\le P^{10}\) steps give simultaneous surjectivity in the following sense. The set of all their legal integer sums, under the common exclusions, covers every residue modulo **each** \(m\le W\). Different witnesses are allowed for different moduli and different target residues.

## 3. The integer batches

Reserve \(3k\) steps. On successive additional steps choose one fixed positive saving \(a_i\ge W P^{-9}\) until their sum A first reaches T. Bar all labels already chosen. This is possible from (1) because \(6\max V+1\ge W P^{-8}\) and \(\max V\ge1\). In addition we can bar a list of at most \(P^{230000}\) arbitrary earlier labels. Including the reserve this takes at most \(3k+\lceil(T/W)P^9\rceil\) steps, hence at most
\[
                  J=\lceil (T/W)P^{11}\rceil
\]
steps, with \(J<P^{110012}\). Bar all these binary choices' labels on the reserve, as well as the earlier list, and take **all** its legal sums. They are in \([0,3kW]\), cover every residue for every \(a_i\), and coexist with any choice of a subset of the fixed \(a_i\).

Add the binary choices one at a time. At step i the largest representative of each residue modulo \(a_i\) translated up by \(a_i\) gives a different new integer, as in [uneven filling](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). Thus the final set has at least \(1+A\) elements in \([0,A+3kW]\), missing at most \(3kW=o(T)\) in \([0,T]\).

Do this on three disjoint batches of J steps. Fix a realization for each attained value in \([0,T]\) in a completed batch and bar from subsequent batches every label used in more than \(T/(100J)\) of these realizations. The lists together have order \(O(J^2)<P^{230000}\). There are \(\binom{T+2}2\) ordered triples of nonnegative integers summing to T. Missing values cost \(o(T^2)\) triples. Each of the three batch pairs loses at most \((T+1)2J\cdot T/(100J)\) triples from repeated labels, by the same fixed-sum argument as in §2. Some legal triple remains. This proves (2) since \(3J\le (T/W)P^{13}\) eventually. Translations in §2 and residue representatives in §3 were counts of possible sums, with no need to realize any difference physically.

## 4. Obtaining the offers from interior occurrences

Consider an oriented window of W edges on a physical cycle. Use short arms from distinct interior sites to labels off the cycle, with a unit price pair through R on each, \(R=P^{o(1)}\). Their entire supports are disjoint except for shared labels and miss the cycle outside their own starting sites. Split the window into subintervals, with one subinterval containing at least \(W P^{-6}\) **middle** occurrences, even after the label deletion in §1. Middle means that this label has an arm in both an earlier and a later subinterval of the window. Require \(W\ge P^{20}\).

Take V consisting of zero and all nonnegative savings on the window using one turn at a label or the reversal through two different labels in [the alternating-contact identity](crossed_stars.md#4-alternating-turns-among-middle-occurrences). Each turn uses two actual arms. We check (1).

Discard positions within \(10R+10\) of the subinterval ends. Take its leftmost remaining middle occurrence j and the remaining ones k to its right with \(k-j>10R\). For each with the same label, the turn from j to k saves \(k-j-p_j-p_k\) at fixed arm prices. Its unit variation also gives positive savings. Any one such number occurs at most \(2R+1\) times. For a different label use an earlier occurrence i of k's label and a later occurrence l of j's. We have \(i<j<k<l\). Each of the two single turns, and the reversal going from i to k via the first label, backwards to j, then via the second label to l, has positive saving. Their savings are
\[
       k-i-p_i-p_k,\quad l-j-p_j-p_l,\quad
                j-i+l-k-p_i-p_j-p_k-p_l .
\]
All are actual alternatives. Adding the first two and subtracting the third gives \(2(k-j)\), different at every k. Also varying one arm gives a unit in \(V-V\). Thus one of the two counts gives \(|3(V-V)|\ge W P^{-8}\). This uses at most two labels per choice and never uses a label twice in any one path.

[Controls](colored_savings_check.py) and [receipt](colored_savings_check.txt) check the two distinct-label stages and the signed identity on physical options.
