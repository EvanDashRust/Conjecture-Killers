# A bounded choice inside a real small block, with four terminal pairs

2 January 2027 UTC. We record the local use of [Astra's interior perturbation](../../astra63/strip_perturbations.md). There is no global price cap. We use a cap only in an actual block of strict order below the one-defect comparison, paying all discrepancies in its own degrees. For all other blocks we will either omit a small number of them or use a separate extremal deficit.

## 1. Four local tests

Take a simple 2-connected dyadic-free graph K of order **strictly below N**, with strict numerical one-defect comparison. Let A and B be disjoint real rails, each with a first and a last site in their two indicated longitudinal orders. Put
\[
                           m=|E(A)|+|E(B)|\longrightarrow\infty .
\]
Assume each length is \(\Omega(m)\). A rung is a path between the rails otherwise missing them. Use these hypotheses.

* Any path between sites of the same rail otherwise missing both rails costs at least their coordinate separation. For any pair of rungs in strict opposite order in the two coordinates, the sum of their coordinate separations is at most the sum of their prices. These tests are over **all** the indicated paths in K.
* At most \(o(m)\) sites of K have degree below three. There are actual corner rungs of price \(o(m)\) joining the first sites and joining the last sites. A simple path in K of cost \(o(m)\) connects a site within \(o(m)\) steps of a first site on its own rail to one within \(o(m)\) steps of a last site on its own rail.
* For each of the four choices, one first site and one last site, **all** simple paths in K with this pair of ends cost at most m.

With the graph inputs of [distant strip rank](../../astra63/distant_strip_rank.md) and [external distance](../../astra63/external_distance.md), some one of these four pairs has a path of cost \(m-o(m)\).

## 2. Scope of the cap

Use m for the price unit p of [the strip argument](../../astra63/strip_perturbations.md#2-the-guide-and-its-length-account). Work from its traversal step onward. There is no need to isolate a new region by its initial rank argument. For A let F be the component of \(K-B\) containing A, with every actual edge to B available as a specified incidence. Counting these incidences, every F star is unchanged, and the number of low sites is \(o(m)\). Repeat with the two rails interchanged.

Here are the cap checks in this use of the earlier proofs.

1. The entire A rail is itself one layout. Replacing disjoint closed spans by private paths meeting A only there gives a genuine first-to-last path at the A poles, hence costs at most m. This allows any visits to B consistent with simplicity. The same holds on B. A single proper rung by itself extends from the first A pole to the last B pole. Thus it costs at most m. Every simple cycle in K costs at most \(2m\), by the disjoint approaches from the two A ends to distinct sites on that cycle and use of its longer arc. The approaches exist by 2-connectivity, allowing coincidence of an A pole with its own cycle contact.
2. In [guided activations](../../astra63/guided_activations.md), the paired-rung, matching and moving-scale charges use precisely these layout bounds, with no fixed exterior to avoid. In [the long same-rail estimate](../../astra63/long_same_rail.md) every collection is installed on one such rail. In [the interior exit estimate](../../astra63/internal_exit_count.md) a leftover woven passage individually starts at the least of its A contacts and ends on B at its only B visit. Use the first A pole and the last B pole. Thus even this individual bound is preserved.
3. In [high arm failures](../../astra63/high_arm_failures.md), the prescribed rung and A- and B-return charges again fit these two actual layouts. The projection to a simple dyadic-price graph and the one-label folds of [distant strip rank](../../astra63/distant_strip_rank.md) stay within the strict comparison at every use. Indeed the price graph uses only actual sites, and a fold retains just its piece plus one joint and one label in place of one or more old labels. No repeated copies of K are needed. Every alternative used in the order and length tests lies in K.
4. In [the final summation](../../astra63/strip_perturbations.md#4-a-large-collection-of-bad-bands-gives-a-large-rank) the maxima on subgraphs with disjoint hulls install simultaneously on A itself, regardless of their other A contacts within the hulls. The ambient graph in the distance comparison is K.

**Uniformity of the two analytic inputs.** In every invocation of the connected signed theorem in the older arguments use the strict-order derivation [equation (2) of the label comparison](label_detour.md#1-statement-and-price-input), with [the guarded ordinary margin](radial_uniform_logical.md#1-a-hereditary-class-with-no-minimum-order-parameter) and its inputs. In the put-aside blocks of external distance use [the guarded arbitrary-terminal inequality](radial_uniform_detour.md#4-the-two-deletions-and-the-actual-distance). The two estimates have exactly the fixed-tolerance errors \(\epsilon p+C_\epsilon(1+z)\) needed there. This includes the successful folded pieces with one final incidence retained: their test graphs are actual subgraphs with that incidence restored to its physical endpoint. All these graphs have order at most that of K, strictly below N. Hence the finite donor, fold and one-defect comparisons on their stated domains apply. The use of \(o(m)\) in the sparse rank count is on physical supports of this bounded local price and strict order. It does not invoke any absorption based on an unknown value of N.

## 3. Getting one passage

Use the supplied simple short route in K, replacing same-rail motions for bookkeeping by their coordinate displacements. The two actual corner rungs serve as the extra guides of [the length account](../../astra63/strip_perturbations.md#2-the-guide-and-its-length-account). The bounded guide multiplicity follows from simplicity, with at most two more uses at a corner. The ordering, clamping and deletion of descents cost \(o(m)\) altogether. For the retained portions the same short walk between stops exists inside K. Neither that walk nor its two extra guides need be disjoint from the eventual passage.

At a fixed fractional tolerance, if the unpaid bands on A lacking the required interior perturbation have total length \(\Omega(m)\), the sparse-access cut costs \(o(m)\) sites by the cited rank theorem. Retain the components meeting the distant set and restore this cut. The [distance summation](../../astra63/strip_perturbations.md#4-a-large-collection-of-bad-bands-gives-a-large-rank) gives disjoint extreme intervals of summed length \(\Omega(m)\), with total ambient endpoint distance \(o(m)\) by taking the access tolerance slowly down to zero. Interior low counts plus the number of intervals sum to \(o(m)\) and the maxima sum to at most m by §2. Thus [external distance](../../astra63/external_distance.md) contradicts the same-rail lower bound for the minima. Repeat on B.

The [forward conversion](../../astra63/corridor_conversion.md#3-removing-interference-without-a-scale-ratio-condition) now yields a single simple first-to-last passage using all but \(o(m)\) rail edges. Use just its free-end conclusion. There is no need to prescribe its rail choices or to avoid the two unused corner sites. When installed below, the cell is strictly inside larger rail portions and the connectors approach the two chosen endpoints from outside the entire cell.

This is a reduction to the cited comparison and finite graph inputs. It does not prove that a clipped graph always keeps all required stars. The [cell construction](expander_mesh_cells.md) supplies that separate check.
