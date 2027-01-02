# A log-free half-rail bound for powers and their price partners

2 January 2027 UTC. The [first hitting position argument](shared_label_half.md#3-whole-menus-with-the-same-rate-on-the-label-term) removes both logarithms of the power cap from [Vivian 843 §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/200ff6cb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-843.md). There is an additional application to the full folded menus at high-degree stations.

## 1. A count of distinct prices

Use a simple dyadic-free graph, a path Q of n vertices and a set Y of y actual labels as in [the label projection](shared_label_half.md#1-setting-and-finite-bounds). Arms start at rail vertices outside Y, end in Y, and their open parts avoid Q and Y. Different stations have disjoint open supports, with no independence assumed among the prices at one station. Let c bound the edge-to-vertex ratio of simple dyadic-free projections on Y. One can take \(c=2\) at strict order, or an absolute constant for actual orders through \(2N\).

At each station i count an actual positive price \(x\le M\) once if some available price \(b\le M\) at i has \(x+b\) a power of two, including two and allowing \(b=x\). The two may have different real labels. Write C for the total number of these pairs \((i,x)\) at all stations. For every integer \(M\ge1\),
\[
                       \boxed{\quad C\le n/2+(4+10c)y M .\quad} \tag{1}
\]
A distinct power price is always counted by taking itself as partner.

Take \(y>0\) and work separately on the at most \(y+1\) portions missing Y, with the hitting sets computed jointly. At each dyadic \(D\ge4\) use the known set \(T_D\) of at most \(cy\) rail sites meeting every closed interval of a hit at **distinct** stations of one portion. Recall that a hit uses prices \(b\) at i and \(x'\) at j with \(b+x'+|j-i|=D\). A disjoint family gives a simple dyadic-free projection on Y, by private interiors and the single common D. This justifies the hitting number by interval greediness. There is no hit of price two at distinct stations. Put \(T_2=\varnothing\).

Give every counted pair one witness \(D=x+b\). Take the least power \(S>2M\), so \(4\le S\le4M\). Write the two images
\[
                          i+x,\qquad i-x+S .
\]
For the first images in each portion keep just the last occurrence of each image. Any omitted occurrence \((i,x)\) has \(i+x=j+x'\) for some later j. Then \(b+x'+j-i=D\) and the first site u of \(T_D\) at or after i satisfies \(i\le u\le j\). Charge this record to u. We have \(u<i+x<u+D\). All records so charged to u at D with \(i<u\) have different first images, since a coincidence at two positions strictly before u would already have a hit at D between them. Those at \(i=u\) also have different images. Thus the cost at each u is below \(2D\). Across all D up to \(2M\), the count lost is at most
\[
                           2cy\sum_{D\le2M}D\le8cy M .
\]
For the second images keep the first occurrence and apply the reflected argument, losing at most the same number. This treats two separate lists, without requiring both copies of a given price to survive.

Each remaining mixed collision \(i+x=j-x'+S\) in a portion has \(i>j\) since \(S>2M\). It gives a hit at S. For any \(u\in T_S\) between j and i its common image lies strictly between u and \(u+S\). There are at most \(cy S\) such collisions since each retained list is injective within the portion. Over all portions the combined ranges inside which we count the two image lists have summed length at most \(n+(y+1)S\). Consequently
\[
                2C\le n+(y+1)S+16cyM+cyS
                          \le n+(8+20c)yM ,
\]
proving (1). Neither repeated payments at a site nor a mixture of dyadic target values in a projected cycle was allowed.

## 2. Arbitrary multiplicity of physical powered spokes

Now each chosen spoke is one real path of power length P in \([1,M]\). Allow repetitions at a start, assuming open interiors private **between all spokes**, and no repeated direct edge. Also assume the projection sparsity constant c is available on every subset of actual starts and labels together. This holds when the ambient order is at most \(2N\), with the same strict-order improvement. Write m for the number of selected spokes. Then
\[
       \boxed{\displaystyle
        m\le n/2+(4+10c)yM+c(c+1)y(1+\lfloor\log_2 M\rfloor).}     \tag{2}
\]
In particular at \(c=2\), \(m\le n/2+30 yM\). At every fixed positive excess over half the rail the required number of actual labels is \(\Omega(n/M)\).

For each P let \(V_P\) be the starts with at least two chosen spokes of this power. At every such start take one pair. This gives a real length-\(2P\) connector through that start. Its labels are different, since two distinct equal-price paths to the same label would give a forbidden cycle, or the same direct edge at price one. The selected connectors on different starts are internally disjoint and avoid Y. They give a simple dyadic-free projection on Y, exactly as for the interval hits, including at \(P=1\). Hence \(|V_P|\le cy\). Now project **all** P spokes on \(V_P\cup Y\), with the former set used only for starts. This gives a simple dyadic-free graph by the same physical lifting. Thus there are at most \(c(c+1)y\) spokes starting in \(V_P\) at this one P. Sum over P and use (1) for the distinct prices, proving (2). At \(c=2\) use \(1+\lfloor\log_2 M\rfloor\le M\).

Equivalently if the prices are unbounded along a sequence then
\[
           \#\{\text{selected spokes of price}\le T\}
                                  \le n/2+O_c(yT)
\]
at **every** positive integer T. With more than \((1/2+\epsilon)n\) selected spokes and \(y=o(n)\), at least \(\epsilon n/2\) are forced above a constant times \(\epsilon n/y\), lowering the constant if needed for rounding. This counts real supports and permits labels on Q. It still has a half-density threshold. In contrast [the prefix count](shared_label_half.md) requires only positive density, with stronger data on each menu.

## 3. Both label edges in a successful fold

On the [whole final decorations](shared_folded_half.md#2-the-physical-comparisons-being-used) omit only the temporary-price interval contributions. The remaining actual price sets \(B_i\) have cap \(M=m_{\rm old}\) in that notation and a bounded real label set off their rail. Formula (1) gives
\[
 \sum_i
 \#\{x\in B_i:\ \exists b\in B_i,\ x+b\text{ a power}\}
                                             \ll m_{\rm old}
\]
at all powers together. Thus after keeping any sufficiently large fixed fraction we can arrange a bounded number of partners per station even across **different** real labels. No fixed maximum degree or price-independent choice of last incidence is needed. This strengthens the logarithmic allowance used in that proof.

[Finite checks](shared_label_images_check.py) and [receipt](shared_label_images_check.txt) cover 120,348 interval hits, 38,130 same-sign losses and 8,844 mixed losses. The arbitrary finite price lists test the charging argument independent of any physical interpretation.
