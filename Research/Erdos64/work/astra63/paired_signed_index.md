# Signed growth and ordered physical sections

This checkpoint concerns [the minimum two-path configuration](matched_rectangle.md) forced by [a large physical price gap](uniform_gap_ears.md). It needs the actual four outside returns and [the sparse mutual linkage](rectangle_rank.md). Its deductions are written, including the earlier analytic and computer-assisted inputs. There is no transfer to a single finite order without further work.

## The usable output

Use the parameter choices of [the ordered sections](rail_windows.md). Put \(L=\log_2(2B)\), where B bounds the physical prices of projected circuits. For sufficiently small fixed \(a>0\), take the rectangle exponent still smaller as there. Put \(k=\lfloor B^a\rfloor\), \(d\ge cB^{1-a/100}\) the length of the longer rail A and \(h=d/k\). The opposite rail is J, oriented in the common through direction.

The proof gives disjoint sections on A with successive ordered **closed** windows on J. A window can be a singleton. Denote by \(E_i\) the physical total prices of the two disjoint through traversals of the section and its window, in either matching. For a singleton take the price of a single section traversal avoiding the shared site, with no added price on J. Count both the actual physical length on A and the length on J in the straight price \(w_i\). Then
\[
         w_i=\min E_i,\qquad \sum_i\max E_i\le B.
\]
Indeed a cheaper choice in one section would reduce the original matched pair. All the maxima are simultaneous by [composition](rail_windows.md#compatibility), using the unused portions straight. They complete with the original P tails and outside return to a physical cycle. The individual choices in an \(E_i\) are genuine pairs. Maxima on two intersecting paths would not suffice.

Each \(E_i\) has, for fixed \(r=2+\lceil2/\delta_0\rceil\),
\[
                         |rE_i-rE_i|\gtrsim h/L^{202}.                   \tag{1}
\]
This is [the paired estimate](paired_section.md), or the [single-label estimate](off_returned_arms.md) at a singleton. The latter signed set with fewer summands embeds by padding. The physical minimum of the A-only traversal is the straight A length by unchanged J. It is \((1+o(1))h\). Even all marks together and the union of actual label sets have order \(o(h/L^{202})\), and the simple logical path and actual terminal bounds permit a logarithm \(O(L)\). All estimates apply uniformly by taking any contrary sequence of selected sections.

In particular \(E_i\) need not have prescribed residues for this estimate. Obtaining an actual interval from (1) requires using different, compatible \(E_i\)'s plus control of their lattice steps and closing prices.

## Which incidence arguments are used

* [The signed descent with slots](slot_signed.md) describes the physical stops, the cuts and the local tests. Its first theorem alone has an extra condition. [The small controls](slot_signed_controls.md) show why elementary offset tests do not remove it.
* In the actual application we use [the two-label calculation](paired_two_label_count.md). The available pair prices control the number of attachments with two old exits. Two crossings and an option replacing just the J section cancel an arbitrarily long access. A fixed signed order corrects unequal costs in the final slots. A four-arm comparison needs the stated order condition, since otherwise it can detach a cycle.
* [The off-path charge](off_returned_arms.md) treats the **new** labels formed during descent. They lie inside the original section and off the returned path. They can be used in ordinary substitutions. This is a different reason for charging them.
* [The window calculation](window_gcd.md) deals with the free choices left after these two payments. In this use the tested interior sites of the selected left connections have only direct old decorations. The analysis needs bounded left advances and positive right advances. The common-fold order bound at these connections uses [first leaves](interval_first_leaf.md) and [bounded spares](adaptive_slots.md). The more general isolated problem in [three types of decorations](constant_w2.md) is not assumed solved.
* The [independent audit](paired_section_audit.md) records the scope of the signed sets, simultaneous returns and restored labels. These arguments give signed cardinalities only. Independent menus remain necessary when spending them.

## Replays

Use Python 3 with assertions enabled in this directory. Each script has a same-stem expected text file.

| Script | What it tests |
|---|---|
| [check_paired_two_label.py](check_paired_two_label.py) | Four-arm reconnection, price identities, bisection |
| [check_slot_signed.py](check_slot_signed.py) | Conditional local rules and relaxed controls |
| [check_window_gcd.py](check_window_gcd.py) | Movement differences, subgroup arithmetic and reflections |
| [check_off_returned_arms.py](check_off_returned_arms.py) | Arbitrary hub prices and trimming nested intervals |
| [check_paired_section.py](check_paired_section.py) | Contact geometry and joint turning identities |

No one of these scripts checks the asymptotic theorem or a candidate counterexample.
