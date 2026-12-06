# Exceptional-child repairs at orders sixteen and seventeen

In the capped-width-eight ordinary and one-defect induction, a light part has at most seven sockets. It is normal if a physical carving of the *same* sites and socket incidences has width at most seven. A heavy part has eight sockets. For a heavy parent, a usable alternative top partition puts each heavy child at width at most eight and each light child at width at most seven.

The order-$k$ input consists of every physical part of smaller order from the fifteen-site ancestor bank. Light children are compared with the unrestricted width-seven bank at their own order. The generation of exceptional light children of order $k-1$ requires completed heavy banks only through $k-2$. Thus the tests below through $k=17$ include every possible exceptional light child, even when the order-sixteen heavy bank has not been generated. At $k=17$, the *other* child in the exceptional-child split has order at most five. Heavy children inside an alternative top partition may have order sixteen. Their smaller order permits induction and the test independently checks the required layout.

For each candidate, literal vertex subsets satisfy cut$(U)=\sum_{v\in U}\deg(v)-2|E(U)|$, counting full degrees with exterior sockets. For $w=7,8$, a nonempty set has a width-$w$ layout precisely when its cut is at most $w$ and it is a singleton or splits into two smaller sets each having such a layout. Compute this recurrence in increasing cardinality and test every top split. No join links have been contracted. Full physical DFS during candidate generation excludes forbidden new cycles.

| Order | Ordinary candidates with an exceptional light child | One-defect candidates with an exceptional light child | Candidates with no alternative |
| --- | ---: | ---: | ---: |
| 15 | 0 | 149 | 0 |
| 16 | 22 | 482 | 0 |
| 17 | 17 | 3,442 | 0 |

Every repaired top partition in the recorded tables can have a smaller side of size one or two. For the 3,442 one-defect order-seventeen types, 214 admit size one and the other 3,228 require size two. This is a heavy-generation result. The separate capped-fifteen closure in [the ordinary theorem](OrdinaryFifteenSiteAncestors.md) includes exceptional children explicitly.

**A layout-independent mechanism and its obstruction.** For a proposed peeled side X of a part H, write c for the number of edges from X to the physical complement and e for the number of exterior sockets at X. If c=e, its complement has the same boundary as H. If every Y contained in X sends at most half of its total cut to the physical complement of X, deleting X from *any* carving of H cannot increase a surviving cut. Indeed for any old inward part U, with Y its intersection with X and S its difference from X, cut$(S)=\mathrm{cut}(U)-\mathrm{cut}(Y)+2|E(Y,S)|$. A width-seven X with these properties is a sufficient high-to-high top repair. For sites with one or two vertices every requirement is directly checked by `balanced_peel.py`. All 22 ordinary exceptional-child candidates at order sixteen and all 17 at order seventeen **lack** such a one- or two-vertex side, despite admitting the true two-vertex repairs. The first explicit failures, with true adjacency and socket list, are in `balanced_peel.log`. This separates the local degree-balance shortcut from a layout-specific rebracketing.

**Replay** from this directory in PowerShell, after creation of the ordinary and one-defect fifteen-site banks. Use the same solver and labelg as in the ordinary theorem, and the width-seven banks through order sixteen (higher orders in the files are ignored). The unrestricted light controls use `--cap 0 --allow-high-high` on both sorts.

```powershell
$split = Join-Path $env:TEMP 'erdos64_vivian_top.exe'
& "$env:WINDIR/Microsoft.NET/Framework64/v4.0.30319/csc.exe" /nologo /optimize+ "/out:$split" (Resolve-Path AlternativeTop.cs).Path
$work = Join-Path $env:TEMP 'erdos64_vivian_peel'
New-Item -ItemType Directory -Force $work | Out-Null
foreach ($k in @(15,16,17)) {
    python alternative_top.py $solver $labelg $split $k ordinary15/bank.rows ordinary7/bank.rows defect15/bank.rows defect7/bank.rows $work
}
python balanced_peel.py (Get-ChildItem $work/candidates*.rows).FullName ordinary15/bank.rows
```

The first line of each failure record gives the physical order, ordered socket list with repeated host IDs as appropriate, and every internal edge. These are open parts. The test neither asserts universality of the two-site repair beyond the tested orders nor classifies the ancestors of all these new heavy parts.
