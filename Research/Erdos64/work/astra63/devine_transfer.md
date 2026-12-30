# What the circumference screen changes in the order-71 transfer

30 December 2026 UTC. Source audit of [Devine's paper and Lean supplement, December 25 edition](https://doi.org/10.5281/zenodo.25637305), combined with the [two-defect circumference screen](paid_extended.md) and [incidence fibre inequalities](projection_fibres.md). The numbered archive of search trees in [the separate certificate release](https://github.com/MichaelDevine/mathematics/releases/tag/EG-71) has not been replayed here.

## 1. The finite obligations

The incidence deficit of a graph is the sum of \((3-\deg v)_+\) over all vertices. In Proposition 2 of [the paper](https://zenodo.org/records/25637305/files/Erdos-Gyarfas-through-71.pdf?download=1), D is a cutoff **through** which graphs of deficit at most two are excluded. The second parameter, called n here, is the cutoff of a separate ordinary search. The conclusion through \(\min(n,2D-1)\) requires both inputs. The generic result in the Lean supplement is in the transfer module, and the order-71 specialization also takes a reduced-case closure as a hypothesis. This audit read the statements and checked the downloaded paper and supplement against the repository metadata. It did not run a Lean proof or the outside finite checks.

Our circumference result gives \(D=40\). In fact every graph of order at most 40 has circumference at most 40. At deficit at most two, the only case missed by the minimum-degree-two condition is a single leaf among otherwise full vertices. Delete the leaf. Its neighbor loses one incidence, and a nonempty graph in the covered class remains. Thus \(M\ge41\) for the two-defect minimum and the separate auxiliary order test through 40 holds. The statement \(M\ge41\) does not supply \(D=41\).

Consequently a least ordinary counterexample of order at most **79**, with least size second, is 3-connected. If x vertices separate it, \(0\le x\le2\), take a smallest component on their deletion. Restore only the separating sites having at least two neighbors there. Each retained site costs at most one deficit and each omitted one loses at most one original incidence. This gives a forbidden graph of order at most \(\lfloor(79+x)/2\rfloor\le40\). At 80 this calculation no longer rules out a two-site separator. With the reported second computation through 71, the transfer still gives only 71 in the unrestricted class.

### Scope of the remaining computation

Any least ordinary counterexample has an independent high set and every cubic site has a cubic neighbor, by deleting a high-high edge or a cubic site with all neighbors high. At cap 79 it would have circumference \(41\le c\le79\), \(c\ne64\). The bare-rim case of Devine §5 is impossible: if there is neither a rim chord nor a length-two ear, the c rim sites require different neighbors off the rim, costing \(2c>79\) sites. At the initial root selection there are 927 chord and 893 length-two types, checking every span s and both closures
\[
               d+s,\quad d+c-s,\qquad
          d\in\{1,2\},\quad2\le s\le\lfloor c/2\rfloor,\quad c+d-1\le79 .
\]
The 1,820 types are **not** closed trees. Even for \(c\le71\), increasing the cap can change admissible extensions. In particular the 19-high cutoff in that paper's Lemma 8 is proved there only at cap 71. Its proof uses numerical checks. The same caveat applies to the scope of the auxiliary three-deficit and opposite-shore checks. No unrestricted extension is inferred by counting these roots.

Every such graph through 79 must have at least four edges outside every bipartition by [the finite bipartite gap](finite_bipartite_gap.md). If it is cubic, the stronger bound below requires at least six.

## 2. The separate subcubic calculation

Let \(M_3\) be the least order of a subcubic dyadic-free graph of minimum degree at least two with at most two bivalents. Then \(M_3\ge42\). Indeed \(M_3\ge41\) by the circumference screen. With exactly two or zero bivalents order is even by the degree sum. With exactly one, deleting that vertex gives a smaller graph in the same comparison. These facts do not give \(M=M_3\).

The [four-deletion theorem](four_deletions.md) now gives \(n\ge3M_3-4\ge122\) for the subcubic comparison if at most four edge deletions suffice for bipartiteness. A cubic graph with exactly five deletions also satisfies this starting bound by deleting one edge from such a set first. The following sharper lower bounds apply at the **exact** number b of monochromatic edges in a maximum cut.

| b | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Two bivalents, others cubic | 168 | 166 | 158 | 148 | 136 | — |
| Cubic | 168 | impossible | 166 | 164 | 148 | 146 |

Use just the two coordinate inequalities (2) and the even-equality refinement from [projection fibres](projection_fibres.md#subcubic-incidence-fibres). The input \(m_0=42\) gives the required column distance 42 and at least 62 real rows used in a nontrivial difference. In each profile let \(u\le v\) be the side sizes, with \(\Delta=(v-u)/2\) an integer. With h original bivalents, \(h\in\{0,2\}\), the two deficits in the crossing graph sum to \(2b+h\) and differ by \(6\Delta\). Only the original bivalents can be crossing leaves by maximality of the cut. When \(h=0\) each side deficit is even, because each same-side edge costs two there. In particular \(b=1\) is impossible in the cubic case. Use both orientations and all permitted numbers of virtual rows. The [independent arithmetic replay](check_devine_transfer.py) gives the first possible profiles in the [receipt](check_devine_transfer.txt). These computations test necessary numerical inequalities and the initial root counts. They do not assert realizability of any surviving profile.

The new subcubic numbers do not apply to a general graph with arbitrary degrees. The order-71 result concerns the unrestricted minimum-degree-three class. The least one-defect and two-defect graphs should not be identified with either class.

## 3. The large-girth preprint

[Ma, Theorem 1.4 and Corollary 7.1](https://arxiv.org/pdf/2612.42014) give a short-cycle packing in the high-girth obstruction argument, with an explicit allowance for degree loss in the theorem. The fixed-girth version has a logarithm-of-logarithm loss in the packing size. The [existing bounded-interval result](bounded_interval_packing.md) already gives linear vertex-disjoint packing for the present order-qualified sequence, including at any fixed lower length threshold. Neither argument supplies a numerical upper bound below the finite search ranges above. No inference in Sections 1 or 2 relies on the preprint.
