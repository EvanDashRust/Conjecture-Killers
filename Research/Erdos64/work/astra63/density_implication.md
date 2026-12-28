# Reconstructing the proposed 1553 implication

This is an independent derivation from the Eastern Front's **written** inputs at 55ced8d, including their graph, arithmetic and finite-search dependencies. I could not locate the named Erdos64-density-audit.md at the supplied heads or in the working files. This checks the proposed implication, without attributing an argument to that file. It does not independently certify every upstream tree computation.

Suppose an unrestricted minimum by order and then size has \(d=15e-28n>0\). Put \(q=2n-e\), so \(2n=15q+d\) and \(d,q\) have equal parity. Use [the notation for the accounts](charged_owners.md#the-four-accounts), with the particular assignment tie-breaks of [ProtectedSupply](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/parity/ProtectedSupply.md). Necessarily \(h>0\).

## Two ordinary graphs

Write \(f=h-p\) for the **merged** free count and \(t=f+\sum w_i\) for the initial free count. The two assignments need not have the same owners. By [WitnessMerging](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/incidence/WitnessMerging.md) and [MergedMarks (2)](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/projection/MergedMarks.md),
\[
                   10f> q+2x+6\rho+44
\]
using \(q=h+f+\rho\). In particular \(8f>45\) since \(h\ge f+1\). Thus \(t\ge f\ge6\).

As in the owner accounts, \(E_x\) and \(U\) separately bound from above the deficits \(2m-e'\) of **ordinary** two-edge projections having \(m\ge t\). They retain all original free vertices. They are 2-degenerate and avoid squares and octagons. No analogous assertion about every label of arity three is used.

A graph with those properties and at least six vertices has deficit at least five. Delete vertices of degree at most two down to six, which cannot increase deficit. With a vertex of maximum degree \(j\ge3\) its neighbors induce a matching and each of the other \(5-j\) vertices sees at most one neighbor of that vertex. The bound \(j+\lfloor j/2\rfloor+(5-j)+\binom{5-j}2\) is at most seven. Smaller maximum degree is easier.

On at least eleven vertices the deficit is at least seven. Again it suffices to check the threshold. [The checker](check_projection_tail.py) adds vertices with zero to two earlier neighbors, a complete reverse degeneracy construction. A two-neighbor extension is legal exactly when the existing graph has no simple path of length two or six joining those neighbors. Prefix deficits never fall. Only deficit at most six need be kept. Isomorphism reduction compares actual relabeled adjacency tuples, so even failure to recognize some isomorphisms would only increase the work. The [receipt](check_projection_tail.txt) has fourteen classes on ten vertices of deficit six and no extension to eleven. Run with Python and assertions enabled.

## Retaining the unsimplified coefficients

Use [WeightedMenus, §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/55ced8de339b97fe1ba9069918c8357455269cb4/Research/Erdos64/work/eastern_front/review/WeightedMenus.md). In the notation of that source, subtract the displayed upper bound on \(42\Lambda\) from 41 times the identity for \(2\Gamma\). Before replacing all five slacks by their lower bounds this gives
\[
\begin{aligned}
20q-102d=2(1448n-775e)\ge{}&
 210\rho+258j+236E_x+32E_y+230U\\
 &+106F+232B-5L-D_*.
\end{aligned}
\]
Use the source's \(E_y\ge2,\ F\ge2+L,\ B\ge2+D_*\), since \(t>0\). Thus for a common ordinary deficit lower bound \(r\),
\[
                           20q-102d\ge466r+740 .
\]
First \(r=5\) forces \(q\ge159\), whence the merged bound forces \(f\ge21\) (indeed at least 22 using \(x\ge5\)). Now \(r=7\) gives \(20q-102d\ge4002\). If \(d=1\), \(q\ge206\) and parity gives \(q\ge207\), hence \(n\ge1553\). If \(d\ge2\), already \(q\ge211\).

This is a floor conditional on **violating a density inequality** at this particular minimum. It supplies no upper bound on the order of a host, a core, or a defect minimum.
