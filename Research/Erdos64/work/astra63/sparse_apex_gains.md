# A dense nested bank with few savings

29 December 2026 UTC. This auxiliary argument handles an issue in [the one-apex induction](one_apex_count.md) at very large proper prices. The ambient logarithmic bound L need not be comparable to the logarithm of the *current* longest path. Consequently a recursively obtained estimate for the diameter of the individual spectra might still be trivial at this scale. The following argument uses only the difference gcd and the scarcity of different two-term savings.

Take a longest x,y path P of length m, with nonnegative savings set K. Let \(D\to\infty\) and suppose
\[
           D\le m\le D^{1.01},\qquad |2K|\le D^{.01}.
\]
Take two vertex-disjoint intervals A and B on P of lengths at most \(D/128\), A first, A oriented as P and B against it. Use \(n\ge D^{.98}\) disjoint contact groups as in [the simple weave](apex_packet.md#a-simple-weave), in corresponding longitudinal orders, satisfying the following conditions.

* Each of the two oriented rung menus has maximum at most \(6D\) and difference gcd one or two. A **proper** passage of price between \(D/2\) and \(6D\) is available at each orientation, with open interior off P, so its individual saving is in K. Other choices may visit the other feet of that group on the two rails in the permitted intervals.
* For every group there is an end arm of signed cost at most \(2m+1\) with the support and price conventions of the weave. The two arms end at a single common apex outside P.

Then the augmented graph has a genuine dyadic circuit for all sufficiently large D.

## A large list of distinct gains

Use the three reserved endpoints and parity selection of the weave. Between the chosen endpoints there are at least \(n/2-2\) other groups, with no need to use the third reserve. Pair successive groups there, omitting any unused reserve. Each pair offers a detour on A as before. In their proper choices every gain over the old A segment lies in \([D/2,13D]\). Every genuine choice for one such pair has gain in \([-D,13D]\). Different pairs are independent, including when we later couple whether or not to use two far-apart pairs.

For an ordered pair \(i,j\), let \(x_i,x_j\) be the A tips of the two proper choices, and \(y_i,y_j\) their B tips in P coordinates. Write \(s_i,s_j\) for their two savings. Thus \(x_i<x_j<y_j<y_i\). Its proper gain equals
\[
     (y_i-x_i-s_i)+(y_j-x_j-s_j)+(y_i-y_j)-(x_j-x_i)
                             =2(y_i-x_j)-s_i-s_j.                  \tag{1}
\]
At a fixed sum of savings this is strictly decreasing in the ordered list, with even differences.

A first half of the available pairs contains at least \(2r\) of one such sum, \(r=\lceil D^{.95}\rceil\). Use two disjoint lists of r of these pairs, leaving the other half of all pairs for later.

## Filling an even progression

On the first list group adjacent gains in pairs of gains. Their positive differences have total at most \(13D\), so a positive fraction are at most \(100D^{.05}\). Some even difference h in that range occurs at least \(D^{.89}\) times. For those coupled choices take exactly one of the two detours. Relative to always taking the lower one, this supplies the progression
\[
                      0,h,2h,\ldots,W,\qquad W\ge D^{.89}.
\]
All unused pairs are left straight for now.

On the second list at least \(D^{.89}\) gains have one residue modulo h. Put them into consecutive numerical bins of size \(\lfloor D^{.85}\rfloor\), using \(O(D^{.15})\) bins. Inside each bin couple the smallest with the largest, the next smallest with the next largest, and so on. Each positive difference is a multiple of h of size at most W. Again use exactly one of each couple. In a bin of b gains their differences sum to at least \(\lfloor b^2/4\rfloor\) by distinctness. Cauchy-Schwarz gives total at least \(D^{1.6}\) for large D. Adding the choices \(0,\text{difference}\) extends the h progression by this total. Its offset is the sum of the selected lower gains in the two lists and lies between zero and \(26Dr\).

Next use h still untouched pairs from the other half, allowing each its whole menu of detour gains and also zero. Modulo h each such set generates a subgroup containing every even residue: varying just one of its rungs already gives differences of gcd one or two. Starting with zero, the accumulated residue set either contains all even residues or strictly grows upon adding this next set. Indeed equality of sizes implies invariance under all its translations, since zero is available. After h steps every even residue has a representative of cost between \(-hD\) and \(13hD\).

Ensure the offset is even. The two lists have the same sum in (1), so all their gains have the same parity. If necessary omit one first-list couple, leaving its passages straight. The starting width decreases by just h and is still larger than the second-list bin size. Measured from the even offset we now have every even gain between \(14hD\) and \(D^{1.6}-2hD\), rounding inward to even values. Choose a representative of the desired residue and fill the remaining nonnegative multiple of h from the long progression. The interval width exceeds \(30D\).

There are \(\Omega(n)\) untouched pairs. In groups of two pairs use one even proper gain if possible, otherwise the sum of the two odd proper gains. Each offers zero or an even gain between \(D/2\) and \(26D\). Adding them extends the even interval by \(\Omega(nD)\). The initial cost including A and all mandatory lower choices was \(O(D(r+h+1))=o(nD)\), and \(m=o(nD)\) also. Consequently before adding the two arms the upper price exceeds twice the lower price by at least \(4m+2\). The parity and interval argument of the weave now gives a power on a simple cycle through the original apex.

All two-list choices use disjoint sections, and the gaps between the sections are the fixed A track. Formula (1) is used to count different gains. No apex is visited at an intermediate group.
