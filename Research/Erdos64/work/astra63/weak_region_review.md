# Independent check of [weak region cutoff](weak_region_cutoff.md)

I found no substantive failure in the finite extraction under its stated logical hypotheses. The checks below use the existing bare extraction as an input. The numerical coefficient in a balanced-subdivision theorem is indeed unnecessary here.

The extraction statement now distinguishes the input mark fraction from the larger output allowance. Only the full remaining stars and neighbor test have to persist.

## Extraction

For a branch at the centroid, the original stars of all unmarked sites are intact. A branch with no mark would have only its attachment as outside neighbor in J and at least three sites outside, a contradiction. Adjoining that attachment costs at most one mark. The charge inequality after summing rearranges to
\[
                 n(1-2SH/L)\le q(1+H/S).
\]
Here \(2SH/L<1/2\), \(H=8\log_2L\le L^{1/8}\), so the two bounds on q and \(f(n)\le\theta q\) follow. Each attachment costs at most one additional mark, so \(z_0+\#\text{branches}\le4\theta q\). Removing at most \(\theta q\) selected edges gives at most \(6\theta q<q/s^3\). All stars outside the resulting marks still agree with J, including after the bare extraction when the new losses are also counted.

## Witnesses

After forbidding u sites, pruning further lost sites Y counts each surviving boundary edge at its deletion step, with at most \(\Delta u\) extra edges into the forbidden set. At the first crossing of half size, \(|Y|\le q/2+2\Delta u/\rho\), which leaves a complement too large for that upper boundary bound. The next centroid loses at most \(3L^7u+12\Delta^2L^{13}u<L^{17}u\) for positive u, and zero for u zero. Every removed branch needs a lost neighbor by original 2-connectivity of C.

For the pair of subdivided edges, after any vertex deletion the edge-expansion estimate follows by splitting at smaller shore size \(16\Delta/\rho\). Above it subtract at most \(\Delta\) from the previous cut count. Below it connectivity suffices. Ball growth at \(1+1/(16L^8)\) gives diameter below \(L^{10}\), even after deletion. The short path and one reroute per internal site have at most \(L^{20}\) edges together. No internal vertex separates the two new nonadjacent ends. The two paths therefore produce a valid simple cycle on undoing both subdivisions.

Every assigned witness avoids all previously saturated sites. The total number of saturated sites is at most \(\Delta qL^{22-65}\le q/L^{42}\), and every site occurs at most \(L^{65}\) times. Intersections are thus bounded by \(L^{87}\) with multiplicities. Old witnesses can leave the final block since all surviving trees and the entire restoration still lie in C.

## Clique and lift

The tree deletion and shore deletion both preserve the absence of edges from D to U. Boundary payments are cumulative and at most \(\epsilon |D|\). A first crossing has \(|D|\le |D_{\rm old}|+(b-|D_{\rm old}|)/2\le2b/3\) for a shore, or adds at most \(1+hr\) for a tree. Tree mass is at most \(2L^{4012}\), below \(\epsilon b\) since \(b\ge2^{L-3}/L\). The bound \(2\Delta\epsilon b<\rho b/12\) contradicts expansion of the final block at this crossing. With no sparse shore, ball growth in U gives diameter at most \(4L^{11}+2<r\), allowing the stated breadth-first construction.

The exponents \(23,24,48,97,292,585\) are valid at the stated lower bound on L. Expected sample violations are at most
\[
 \binom v2 (L^{22}+L^{87})(v-2)/(h-2)\le 2L^{-158}<1 .
\]
Conditioning on one retained pair costs at most one further inclusion probability even if a conflicting pair shares an endpoint. A chosen internal witness may hit its own two internal trees multiple times. The arc between consecutive path hits carrying a selected edge has open interior disjoint from the path, other used trees and all other replacements. Only one internal crossing per four-step link needs replacement. Hence each resulting link has at least one selected edge, and each clique cycle lifts simply with the actual tree turns. The [polynomial active](polynomial_active.md) arithmetic gives \(k_0p/4>5(8Mp)\) and \(b_1p/4>4k_0(8Mp)\) at \(p=4\). These strict inequalities support the last dyadic crossing without any control of individual selected prices.
