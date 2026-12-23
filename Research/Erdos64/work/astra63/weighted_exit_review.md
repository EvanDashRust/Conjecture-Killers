# Weighted terminal audit

Take the nonbridge terminal block with ends \(s,t\), no \(st\), and connected remainder on deleting the ends. Assume all physical subgraphs off \(t\) have order below \(N\) and are dyadic-free. Count bivalent exceptions after restricting to the block chain. Off both chain ends every vertex of a nonbridge block keeps its chain degree. Let \(z_0\) count the exceptions outside the interiors of the pruned \(t\)-arms. Use minima with \(+\lambda\), maxima with \(+2\lambda\), on the unique \(t\)-incidence of each path through that terminal, including prefixes from \(t\). Suppose each pruned \(t\)-arm has weighted surplus \(\tau_j=B_j-2b_j+1\ge-c_j\). Then the proposed estimate holds, even with
\[
 2(b-2d)\ge-4-C(z_0)-D_t,\qquad
 C(i)=\lfloor3i/2\rfloor,\qquad D_t=\max_{j\ne k}(c_j+c_k).
\]
One may round \(c_j\) down first by integrality. This audit assumes the pruned arm comparisons. It does not deduce them for a bundle with several different final prices from comparisons on its individual edges.

## Substitution for T3

Use the pruning and geometry of marked_detour.md without deleting arms, or imposing any mark degree. The relevant physical pieces retain every interior incidence in the terminal block. They omit \(t\). In a private two-contact chain the nonbridge blocks with \(j\) bivalents off their two chain ends have maximum minus twice minimum at least \(3,0,-1-\lfloor3j/4\rfloor\) for \(j=0,1,\ge2\), respectively, by full_third.md, spare_detour.md and two_spare_detour.md. Each bound is at least \(1-C(j)\). With \(p\) nonbridge blocks and \(h\) junctions of consecutive bridges there are at most \(p+1+h\) bridges. Charge those \(h\) bivalents separately. Superadditivity gives \(\sigma=B-2m+1\ge-C(i)\) on \(i\) interior exceptions. At \(i=0\) a nonbare piece has \(p\ge1\) and \(\sigma\ge2p\), in particular \(B>m\).

The sentence in marked_transport_review.md declaring every zero-debit contact an edge must be replaced. At zero debit use unprotected_input.md itself. The preceding strict variation for a nonbare contact supplies its exact hypothesis. In the equality case all \(a,d,b,c\) traversals are tight in all three channels. Its last-block construction allows the two contacts at \(j,h\) to vary separately, so both must be edges, giving the same square \(a,j,b,h,a\). This square is entirely off \(t\). With positive debit the first-block sum already contradicts failure using \(1+T-2k\ge-C\). The matching comparison with multiple debits is exactly that of two_spare_detour.md. Three-contact recursion uses only the two-contact estimate and disjoint smaller interiors, so superadditivity suffices. Active overlaps and disjoint steps give \(O'\ge I-C\), whole private rail runs \(I'\ge O-C\) using \(2B-2m\ge\sigma\), and a rung gives \(O'\ge I\). No weighted edge occurs in an internal interval. Prefix extensions add the same physical lengths to either type of datum.

## Reduction and end checks

Put \(c=b-2d+2\) and \(D=C(z_0)+D_t\). Under failure \(2c+D<0\). For a physical core path of length \(h\) from \(i\) on the left to \(j\) on the right,
\[
 z_{ij}=d-a_i-b_j\le h\le2z_{ij}+c-\sigma_i-\tau_j .
\]
The opposite orientations at two common marks, two orders at one common mark, and complementary chart comparisons each use two distinct arms on each side. At a common site its left and right arms are separate. Thus each upper sum uses at most \(D\) debit and the contradictions of marked_detour.md hold verbatim with \(2c+D<0\). The remaining geometry uses 2-connectivity and the ordered separator chain.

Use \(E=C(i)\) on the physical interiors charged at an end, adding \(D_t\) once at the weighted end. For any distinct local arms \(u,v\) with surpluses summing to \(S\), one has \(E+S\ge0\), also \(E+S+\eta\ge0\) for a disjoint physical contact of surplus \(\eta\) within the same budget. These are the only end debit tests.

* Two raw arms give \(I\ge-1-E\) before the first step. Both exits marked in a larger end give \(\Phi\ge h-2-E,\ \Psi\ge2h-2-E\) via a route of length \(h\ge2\) across them, using the opposite arm to the one giving the smaller clean maximum.
* For just one marked exit \(a\), the two bounds for \(U_w+F_a-2Z,\ U_w+F_w-2Z\) are \(-1+S+\eta,\ 2q-3+S+2\eta\). Both are at least \(-1-E\) since \(\eta\ge1-q\). This gives \(O\ge-2-E\).
* For disjoint exits the charts give \(\Psi\ge-E\). If \(\Phi\le-3-E\), extending the reversed first order by \(B_c\) and adding \(F_x\ge B_d+S_d\) gives \(S_d\le z_c-1-E-S-e\), and the second order gives \(S_c\le p_d-1-E-S-e'\) in the notation of marked_detour.md. Individual legs are bounded below using the corresponding short arm, so \(e,e'\ge0\) with the weighted minima. Single-block and two-away-leaf contradictions need only \(E+S\ge0\). In the final two-leaf case the opposite contact gives \(e'\ge Q-q\) and \(S_c\ge t_{\rm len}+1+p_c-q\), where \(t_{\rm len}\) is the physical length to the opposite junction. The two bounds on \(a_c-a_d\) and its negative are \(-1-E-S\) and \(-1-E-S-t_{\rm len}-\eta\), both negative. The contact interior contains no arm and avoids the artificial terminal.

The join adds clean shortest prefixes to bound \(Z_L+Z_R\ge2d\) and separately adds unrestricted and clean maxima to bound \(2(b-2d)\ge I_L+O_R\). Every joined path sees exactly one weighted edge. The end charge \(D_t\) occurs once, even if different pairs realize different inequalities. Physical interiors are disjoint across the steps, so summing gives the claimed estimate.
