# Adversarial review of the transfer estimate

**27 December 2026.** I found no gap in [Clean](../parity/Clean.md) or [Transfer](../parity/Transfer.md), in particular the simultaneous deletions and exceptional-double estimates in Sections 3 and 5. The result $6(501n-268e)\ge379\rho+2622\varepsilon$ concerns an unrestricted counterexample minimizing order first, then size. It gives no contradiction at cubic density.

## Paths and contacts

In the divisible-by-three charge-zero companion path, the two holes must have positions $i,i+1$ with $i=0\bmod3$. The full tiling first forces outer positions of distinct triples. If the first is congruent to one put it outside a triple, otherwise in the middle. Reverse the prescription at the second. When both are middles and the prescribed triples are disjoint, the three intervals left all have remainder one, so the two prescribed triples and the remainder tilings give $k-1$. Both omissions leave a single spare site, and one omission with one middle leaves two. The only overlap for two prescribed middle triples is at the adjacent pair in question. The two fully marked intervals then each have remainder two. The proof's two-position protection works there, since splitting after a position one modulo three gives two positive remainders. A nonadjacent pair with no such split must start at two modulo three and have gap two. Such a pair of owner contacts would already give a physical square.

If both owner contacts are outer sites of the original tiling, the remaining adjacent pair $i,i+1$ in a marked interval starting at the left edge must have $i=0\bmod3$. When they are the last possible such pair, the holes are at $i+3,i+4$, hence the site $i+5$ used in the displayed path in Clean exists. Its route to $P_1$ has the six interior edges through $i+4,i+3,i+2,i+1$ and the owner. The other two pairs on those three proposed free contacts also have six edges between the sites. Two common free contacts would make an octagon. Different choices of the same label may share interiors here. This argument and the charge-one argument need no disjointness between their four-edge tilings and their eight-edge choices.

I also checked the single-path case distinctions, including the caps on the number of complete marked runs required for the finite search. The binary configurations use an incidence per free outer site, even when the same high terminal could occur at different sites. A simultaneous state has disjoint seven-vertex interiors, so common high endpoints of different routes cause no interior conflict. A repeated endpoint pair in one state itself yields a forbidden length-sixteen cycle.

## Low-owner deletions

The protected positions and deletions in Transfer Section 3 have three places where conflicts could arise.

1. A remaining AAVVA candidate has two external $L_2$ contacts by the preliminary two-edge count and no external $L_1$ contact. Its own first triple loses at most one high incidence. Each of the other seven low words has a full packing avoiding its owner's internal $L_1$ contacts. In particular the two triples on VAAVVAAV start at sites 1 and 6.
2. A request is relevant only at an exterior $L_1$ contact, necessarily an X in its own group. Outside the exceptional set all X occur on remainder-two paths. The seven low words other than AAVVA need at most one such request. Since a target contains at most two X, and each requester has just one request, the conflicts between requests at a common target are a matching. The adjacency and requester-to-owner edges together charge distinct external contacts. In every induced subgraph on $z$ candidates this gives at most $2z+\lfloor z/2\rfloor$ edges and hence a vertex of degree at most five. A single color class leaves every request compatible with the owners' own packing choices.
3. A needed $L_2$ site loses both terminals only when both contacts are deleted. Two candidate deletions are excluded by the actual two-edge adjacency. Different doubles cannot share a site. For a double and a candidate the obstructing site counts in $p_i$ whenever its loss matters, including the added spoke. The charge-zero extra deletions have only dual owner contacts in $L_2$ and no exterior contacts. Endpoints may be switched at multiple sites independently, since equal high ends on any selected length-four pair would be a physical square. Distinct labels retain disjoint interiors.

The low owners discarded via $E_x$ can simply remain available in the four-edge calculation. Each color class uses a separate four-edge comparison and each such comparison preserves the same baseline double savings. Thus the multiplier six applies to $E_y-j$, and the $E_x$ and $\sum p_i$ costs occur only once. The projection in the restoration step of Section 4 is also independent. At its three H words the far triple, when needed at order eleven, is disjoint from the dual-end triple. The unique X means gains at different incoming arrows occur at distinct target groups. The promoted sources are distinct from those targets in a given realization, and their own marked tilings use no interiors in the targets.

## Exceptional doubles

For a clean double the exposure bound gives $T\ge5D-3+d$. At $D=0$ the charge-one case has $r=3,X=0,T=0$. The remainder argument also works with a clean cycle, as cyclic protection is by rotation and a cycle has no $L_2$ sites. At $T=2,D\ge1$ the bound forces $D=1,d=0$, at which the improved marked loss saves three units in $X$. Thus no charged clean double contributes at $T=1,2$.

For a double meeting the zero layer, the relaxed score with two mixed components is already at least $21+30\delta-24$ on the right of the $3T$ inequality. For a mixed and a clean component, the corresponding expression is at least $21+30\delta-10r-R_m-R_c$. With $\delta>0$ and $T\le2$ this admits only $\delta=1,r=2,d\ge1$. At $T=1$ equality is required in $3\ge21+30-20-12-16$. This forces $d=1,R_m=12,R_c=16$, the fully marked clean component, $A\le4$ and $C=l=0$. The dual root on a mixed component would save three. A clean dual site on a path of order at least five would allow the improved leg packing. Thus the dual site lies on the two-site clean component, where both contacts meet the owner. This forces $\delta_x=0$. With two $L_2$ contacts in total, the one possible blocker is the nondual end of the added spoke. With three, there is no spoke and both sites of the two-site path go unused, so only the extra $L_2$ contact can obstruct deletion. This proves $p_i\le1$ even when the mixed component has positive rank.

The other delicate case at $T=1$ has $\delta=0,r=1$. A positive clean excess can attain the lower bound only at $d=1,n_c=1,R_m=12$ and then the two components have at most eight blanks together. When $d=2$ the clean excess is zero, the mixed part has at most four blanks and $C=0$. These are exactly the small assumptions needed by the conditional Lean arithmetic.

## Replay

I ran the clean certificate with undefined-behavior checking and reproduced the Lean arithmetic receipt. The additional [Python test](check_transfer.py) checks the printed low-word choices, every possible target X and the two-position packing rules through $k=33$. That last cutoff provides an indexing test only.

~~~sh
python3 -B check_transfer.py | diff -u check_transfer.txt -
cd ../parity
g++ -O3 -std=c++20 -Wall -Wextra -pedantic -fsanitize=undefined clean_candidates.cpp -o /tmp/eastern_clean_review
/tmp/eastern_clean_review | python3 -B check_clean.py | diff -u check_clean.log -
cd ../Lean
lean ../parity/Transfer.lean | diff -u ../parity/Transfer.log -
~~~
