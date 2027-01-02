# Why an even set of reconnections can fail

2 January 2027 UTC. This tests a combinatorial shortcut to the square-root loss in [MeshCover](MeshCover.md). It is an exact physical routing obstruction, with no original-minimum claim.

Take a path divided into successive bins of sites. Between bins give a matching of privately realized extra paths with endpoints on the old path and otherwise missing it. Each tip has just one extra edge. Try to change some links while retaining all the portions between bins and omitting just intervals inside bins.

For any selection, every bin must meet an even number of chosen tips. Read all chosen tips in order, putting the same letter at the two ends of a chosen link. The omitted arcs within each bin join the first to the second, the third to the fourth, and so on. Indeed the retained old path has to end when it reaches a selected tip and resume at the next one. Conversely these omissions give degree two at all used sites after adding a temporary closing edge between the original terminals. It remains to check **connectivity**. Contracting each extra path to its name, one gets the adjacency multigraph on the letters with edges from tip 2 to 3, 4 to 5 and so on, ending with the last to the first. This is connected exactly when the result is a single simple path before the closure. Arbitrarily long spacing between tips and between bins can be used.

With four bins and one link on every bin pair, name the links 0 through 5 in lexicographic order on pairs. Use the following within-bin words.

```
0 1 2      0 4 3      3 1 5      5 4 2
```

Every nonempty even selection is one of the four triangles or three quadrilaterals. All seven fail connectivity. The [program](check_chord_orders.py) checks each selection on both the contracted word and the explicit graph before counting it. Of the \(6^4=1296\) orders, 43 have no successful nonempty selection. The [receipt](check_chord_orders.txt) includes the complete histogram.

Thus even having a simple complete graph on four bins, with arbitrary separation and private connectors, cannot replace the **order information** in MeshCover. This example also allows choosing sufficiently long original middle arcs so that every positive undirected omission below a desired cap must retain those arcs. It does not rule out a sparse bound on the number of distinct participating bin pairs for large bin counts or the possibility that full-degree, dyadic and puncture tests obstruct the bad orders.
