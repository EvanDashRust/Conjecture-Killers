# A physical obstruction to the last inference from reattachment

This checks the reachability and incidence conclusions of [fold reattachment](fold_reattachment.md). The ambient graph and the fold are both simple, 2-connected and dyadic-free. Their additional bivalents are essential to the scope. In particular this is **not a witness at either order minimum**. Its purpose is to test the inference from the stated price data and terminal interactions, even allowing a proportional interval at each label.

## Construction

Use the seven-site three-port graph with ports 0,1,2 and edges
\[
                 05,06,13,16,24,25,34,36,45.
\]
From 0 to 1 and from 0 to 2 the length sets are \([2,6]\). Within it the cycle lengths are 3,5,6,7.

Form R from this graph with \(q=1,w=0\). At 2 add two exterior leads of lengths 23 and 7, respectively. At the end of each lead take four internally disjoint parallel three-edge paths to a single new endpoint, respectively y,z. Use fresh interiors throughout. Both q and w are bivalent in R. Its terminal menus include
\[
       P_{qw}=[2,6],\qquad P_{wy}=[28,32],\qquad P_{wz}=[12,16].
\]
In particular the two label rows have normal power, predecessor and two-below hits individually.

The other side starts with two independent three-edge paths from v to h. Write p for the first internal site of one of them. From h to k put a chain of 62 disjoint copies of the seven-site graph between ports 0 and 1, then two triangles using any two of their corners. Use ordinary joins and one ordinary edge at each end, and subdivide one join 31 additional times. All lengths in the chain's \([222,472]\) are possible by independent addition, since the fixed charge is \(65+31\), the copied ranges are \([2,6]\) and the triangles give \([1,2]\).

From k take a path \(k,f,l,y\), and a separate path of length 18 to g with an additional edge gz. Join p to f by a path of length \(3\cdot1024\) and l to g by one of length \(3\cdot8192\). The original host adds the single edge wv between the two described pieces, using the two actual labels y,z. They now have degree five. The entry v and the site w are cubic. To obtain the fold, keep this second piece without wv and identify y and z to a fresh terminal r.

Both the block before the exits and the fold are 2-connected. At the level of incidences there is even an eight-site simple 3-connected cubic cap on adding a virtual vr and suppressing the three elementary bivalent sites on the initial two paths. This refers only to the logical graph with the h,k chain represented by an edge and the other long links by their endpoints. It does not assert that those links have full interior stars.

## Exact tests and their failure to close

Among the v,r prices with prescribed final label we have
\[
               L_y\supseteq[228,478],\qquad
               L_z\supseteq[244,494].
\]
All other prices in these two sets exceed 3000. Both intervals have positive excess above twice their lower endpoints, 22 and 6 respectively. Even using the global maximum cost 27673 for the fold, the excess of each is at least that maximum divided by 5000. The label menus each contain the three consecutive prices 254,255,256. They have 36 prices apiece outside the other menu.

The original single crossings along the short choices are all in \([257,511]\), since
\[
         [28,32]+1+[228,478]=[12,16]+1+[244,494]=[257,511].
\]
The two **incompatible** witnesses include \(28+1+483=512\) at y and \(12+1+243=256\) at z. Every site of R different from either chosen start q or w can be reached from that start with a price complementing \(L=L_y\cup L_z\) at each charge \(j=0,1,2\). The checker uses just a shortest R path per target. Moreover every one of the sixteen choices prescribing both end incidences of both the q,w path in R and the v,r path in F works for **each** charge separately. In fact the middle interval of the selected v,r path is available with either choice of its first edge, and the q,w paths with any two prescribed incidences have lengths at most six. Adding the selected charge still permits 256.

For cycle verification one may work on the small graph carrying only the indicated lengths. Each weighted edge expands privately. An internally confined cycle lies in one of the seven-site graphs or triangles, or the explicitly accounted-for short parallel routes. Every other simple cycle projects simply since using a series string twice would repeat an end. The checker enumerates the crossing cycles as intervals using the exact h,k menu. No interval contains a dyadic in either the host or the folded graph. In particular there is no desired path of length \(D-2\) between q's neighbors after deleting q.

Run `python -B check_fold_reattachment.py` in this directory. The [receipt](check_fold_reattachment.txt) has 324 shifted root-to-target tests and 48 four-incidence tests. These are comparisons at the level of the exact prices in the real marked exterior R. The control makes no assertion of saturation at all sites of the host, including its long auxiliary strings. In particular the failure does not establish that the comparison hypotheses at a genuine minimum are compatible with these prices.
