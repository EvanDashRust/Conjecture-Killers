# Pass 945 — Leviathan: recover a high omitted station by its cheap actual access classes

Pass944's uncovered-station descent had a single potentially high-degree damaged label j. We can retain all its incidences whose actual ordinary feet have short access to one side of the new cut, without introducing an artificial split vertex or a short transverse path. If this repair fails in either orientation, it forces either many genuinely remote ordinary feet or two distinct, physically separated cheap hulls. The construction uses no quantitative signed comparison.

## 1. Actual neighbor classification and one-sided restoration

Use the actual component Z and its transverse A,B labels from Pass944, with all proper A-to-B prices at least h. The neutral j was a true station of the old shortest rail and its incidences to Z were omitted. For every actual neighbor v in Z of j let a(v),b(v) be the shortest prices from v to A,B respectively, with interiors in Z and no other exterior labels. Both exist since Z is connected and sees both classes.

For any v, concatenate the two shortest routes at v and erase loops between the distinct A and B labels. The result is one simple old proper transverse path missing j, so
```
                       a(v)+b(v)>=h .
```
Choose an integer cutoff r with 2r+1<h. Let V_A={v:a(v)<=r}, V_B={v:b(v)<=r}, and V_far all remaining neighbors of j. They are disjoint. Form the actual short-access hull H_A by choosing **one** shortest ordinary route to an actual A label for each v∈V_A (include its open part only), and similarly H_B. The two hulls are disjoint and nonadjacent: any common ordinary site or joining edge would concatenate two short access prefixes to an A-to-B proper path of price at most 2r or 2r+1, respectively, contrary to h. No within-color path disjointness is asserted.

Now retain the one actual label j, assigning it to A and keeping exactly its incidences to V_A (omit j if this subset is empty). Do not identify or duplicate it. Any proper path from j to a B label with retained initial edge jv has remaining ordinary path price p-1 if its total price is p. Join this suffix in Z to the chosen short A access from v and erase loops. It yields an actual original transverse passage missing j of price at most p-1+r, so p>=h-r+1. All other transverse paths already cost at least h. Thus the restored cut minimum is at least h-r+1. Alternatively assign j to B and retain its V_B incidences with exactly the same argument. Both tests are literal subgraphs of the physical H and retain the strict-order guard of Pass944. No artificial cycle in a split graph is being treated as an original one.

The exterior bank stays valid for all cross pairs including j. If j is on the near side, use the actual J prefix from j backwards to w and the old exterior bank to r0 plus the old suffix to the far b, or directly to a far R label. If j is on the far side, use the prefix from a to w and the bank to r0 plus the J suffix back to j. All fixed J segments before/after the cut are disjoint, and are outside Z. The same full interval [l,u] is translated by shifts in [-sigma,t+sigma], as in Pass944. There is still strict decrease of ordinary rank; the restored j is a label, not a newly ordinary site.

## 2. Exact damage and surviving geometry

Let M_j be the actual set of previously full ordinary neighbors in Z that become low when the incidence to j is omitted. Dropping all j edges incurred |M_j| in Pass944. The two restored cuts have actual additional low count respectively
```
                 m_A=|M_j minus V_A|,
                 m_B=|M_j minus V_B|.
```
This is an exact site count. Incidences to already low sites do not count twice in the additional loss. In an edge-slack-reduced host a high j has low-degree neighbors, but the formula does not rely on this unless we want to classify those neighbors as true cubic sites.

Fix a tolerance eta>0. If either m_A or m_B is <=eta*h, then the problematic high-station omission has been repaired at the cost of losing at most r-1 in the new minimum, preserving a single genuine exterior bank width and the ordinary-rank descent. If both exceed eta*h, then one of:
```
 |M_j intersect V_far| > eta*h/2;
 or both |M_j intersect V_A| > eta*h/2
       and |M_j intersect V_B| > eta*h/2
```
is necessary (if the remote set has at most eta*h/2, each opposite cheap cohort pays the balance of the corresponding damage). In the first alternative the original high station sees linearly many genuinely remote ordinary feet, each at price >r from either old color. In the second it sees linearly many actual neighbors in each of two physically disjoint, nonadjacent low-access hulls. Those counts are genuine distinct ordinary sites, not nominal exterior labels; in the second alternative the very same actual station j has separate cheap accesses to both true colors through independent hulls, while every A-to-B passage avoiding it still has price >=h. It may be substantial new geometry to exploit, but no claim that there are many disjoint routes *within* either hull is made.

This strengthens the Pass944 uncovered-station descent for arbitrary degree, and can be used after the wide-bank linear fan cost obstruction of Pass943. The remaining remote and dual-cheap-hull cases are explicit, rather than an uncontrolled high-degree loss. A bounded next detour ratio with small actual damage can be compared using Pass920 only under its stated guarded inputs. No unrestricted series-class ceiling or full proof yet.

[Controls](check_pass945.js) and [receipt](check_pass945.txt) check actual shortest access sets, cross-hull separation, one-sided proper price lower bounds and exact damage accounting in connected physical control regions.
