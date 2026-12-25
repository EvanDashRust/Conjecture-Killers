# Pass 142 addendum — High-port density along each actual quotient cycle

**Restricted consequence of the corrected triangle/parallel catalogue; not a general proof.**

The interval-seed calculation in Pass 142 gives more than a forest on high-port modules. Consider any simple cycle in the final q-free quotient using old catalogue types only. Let h be its number of high modules (degree 6,7,8,10), and let l₃,l₄,l₅ count its other modules by degree. Then the following condition is necessary in a dyadic-free physical host:
[
 5h-l_3-3l_4-l_5≤ 23.
]

Proof for h≥5: if at least two high modules have degree≥7, their exact pair sum has a contiguous run of width≥13 and surplus ≥−14. If at most one has degree≥7, at least four are degree6: pick a triple of degree6 menus. Either it has a width≥13 run of surplus ≥−7, or its exact sum-mask is one of four verified exceptional triples, in which case add a fourth degree6 menu and obtain a run of width≥13, surplus≥0. In all cases the seed uses k≤4 high modules, and remaining high menus have extrema surplus≥6 and maximum successive gap≤14, so adding all h−k preserves a full run and gives surplus at least 6h−26 (indeed 6h−25 or 6h−24 in the latter cases).

Every ordinary degree3 menu has extrema surplus≥0 and gap≤1; every degree5 menu has extrema surplus≥0 and gap≤6; degree4 has extrema surplus≥−2 and gap≤6. Add all these independent menus to the run (width already≥13); the resulting exact internal path-sum interval surplus ≥6h−26−2l₄. Add the genuine external connector count ℓ=h+l₃+l₄+l₅. The full lift margin U−2L is therefore at least 5h−l₃−3l₄−l₅−26. If the left side of the displayed necessary inequality exceeds23 (an integer ≥24), margin≥−2 and a dyadic occurs. If h<5, the inequality holds automatically since 5h≤20. This uses genuine contiguous run attainment with independent module paths, not interval hulls.

In particular a cycle containing a simple path of h consecutive high modules must return using low modules with weighted count at least 5h−23 (if other high modules also occur, the required low count rises). A high path with only degree3/5 vertices on its external return needs at least 5h−23 low vertices; any return needs at least ceil((5h−23)/3) low vertices. This is an actual cycle length obstruction, not a claim that such a return exists, and it suggests testing high-forest path structure against expansion/separator-based short return routes. New square-generated types remain outside the catalogue.
