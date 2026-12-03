import Std

namespace WidthThree

/-- The vertices are numbered in introduction order. Each row is a list of
neighbors in the current prefix. The boundary lists the vertices allowed
to receive edges when later vertices are introduced. -/
structure Prefix where
  rows : List (List Nat)
  boundary : List Nat
  deriving DecidableEq, Repr

def subsets {α : Type} : List α → List (List α)
  | [] => [[]]
  | a :: rest =>
    let s := subsets rest
    s ++ s.map (a :: ·)

def next (p : Prefix) : List Prefix :=
  let x := p.rows.length
  (subsets p.boundary).flatMap fun attach =>
    let rows := (p.rows.zipIdx.map fun (row,i) =>
      if attach.contains i then x :: row else row) ++ [attach]
    let available := p.boundary ++ [x]
    let required := available.filter fun i => (rows[i]?.getD []).length < 3
    ((subsets available).filter (fun kept => kept.length ≤ 3 &&
      required.all kept.contains)).map fun kept => ⟨rows,kept⟩

def smallCycle (adj : Nat → Nat → Bool) (xs : List Nat) : Bool :=
  (xs.length == 4 || xs.length == 8) && decide xs.Nodup &&
    (xs.zip (xs.drop 1 ++ xs.take 1)).all (fun (a,b) => adj a b)

def edge (rows : List (List Nat)) (a b : Nat) : Bool :=
  (rows[a]?.getD []).contains b

private def cycleHint (k : Nat) : List Nat :=
  (if k < 9079596123321 then (if k < 10772809999 then (if k < 37265717 then (if k < 6266 then (if k < 630 then (if k < 378 then (if k < 238 then (if k < 61 then (if k < 55 then (if k < 47 then if k == 31 then [0,2,1,3] else [] else if k == 47 then [0,1,2,3] else []) else (if k < 59 then if k == 55 then [0,1,3,2] else [] else if k == 59 then [0,1,3,2] else [])) else (if k < 63 then (if k < 62 then if k == 61 then [0,1,2,3] else [] else if k == 62 then [0,2,1,3] else []) else (if k < 231 then if k == 63 then [0,1,2,3] else [] else if k == 231 then [0,2,1,4] else []))) else (if k < 252 then (if k < 249 then (if k < 246 then if k == 238 then [0,2,1,4] else [] else if k == 246 then [0,2,1,4] else []) else (if k < 250 then if k == 249 then [0,3,1,4] else [] else if k == 250 then [0,3,1,4] else [])) else (if k < 349 then (if k < 343 then if k == 252 then [0,3,1,4] else [] else if k == 343 then [0,1,2,4] else []) else (if k < 373 then if k == 349 then [0,1,2,4] else [] else (if k < 377 then if k == 373 then [0,1,2,4] else [] else if k == 377 then [0,3,2,4] else []))))) else (if k < 504 then (if k < 427 then (if k < 399 then (if k < 380 then if k == 378 then [0,3,2,4] else [] else if k == 380 then [0,3,2,4] else []) else (if k < 411 then if k == 399 then [0,1,4,2] else [] else if k == 411 then [0,1,4,2] else [])) else (if k < 442 then (if k < 441 then if k == 427 then [0,1,4,2] else [] else if k == 441 then [1,3,2,4] else []) else (if k < 444 then if k == 442 then [1,3,2,4] else [] else if k == 444 then [1,3,2,4] else []))) else (if k < 599 then (if k < 506 then (if k < 505 then if k == 504 then [0,3,1,4] else [] else if k == 505 then [0,3,1,4] else []) else (if k < 508 then if k == 506 then [0,3,1,4] else [] else if k == 508 then [0,3,1,4] else [])) else (if k < 615 then (if k < 605 then if k == 599 then [0,1,3,4] else [] else if k == 605 then [0,1,3,4] else []) else (if k < 622 then if k == 615 then [0,2,3,4] else [] else (if k < 629 then if k == 622 then [0,2,3,4] else [] else if k == 629 then [0,1,3,4] else [])))))) else (if k < 853 then (if k < 743 then (if k < 683 then (if k < 667 then (if k < 655 then if k == 630 then [0,2,3,4] else [] else if k == 655 then [0,1,4,3] else []) else (if k < 679 then if k == 667 then [0,1,4,3] else [] else if k == 679 then [1,2,3,4] else [])) else (if k < 694 then (if k < 686 then if k == 683 then [0,1,4,3] else [] else if k == 686 then [1,2,3,4] else []) else (if k < 742 then if k == 694 then [1,2,3,4] else [] else if k == 742 then [0,2,1,4] else []))) else (if k < 791 then (if k < 758 then (if k < 750 then if k == 743 then [0,2,1,4] else [] else if k == 750 then [0,2,1,4] else []) else (if k < 783 then if k == 758 then [0,2,1,4] else [] else if k == 783 then [0,2,4,3] else [])) else (if k < 797 then (if k < 795 then if k == 791 then [1,2,4,3] else [] else if k == 795 then [0,2,4,3] else []) else (if k < 811 then if k == 797 then [1,2,4,3] else [] else (if k < 821 then if k == 811 then [0,2,4,3] else [] else if k == 821 then [1,2,4,3] else []))))) else (if k < 3386 then (if k < 907 then (if k < 861 then (if k < 855 then if k == 853 then [0,1,2,4] else [] else if k == 855 then [0,1,2,4] else []) else (if k < 885 then if k == 861 then [0,1,2,4] else [] else if k == 885 then [0,1,2,4] else [])) else (if k < 923 then (if k < 911 then if k == 907 then [0,1,4,2] else [] else if k == 911 then [0,1,4,2] else []) else (if k < 939 then if k == 923 then [0,1,4,2] else [] else if k == 939 then [0,1,4,2] else []))) else (if k < 5305 then (if k < 3630 then (if k < 3388 then if k == 3386 then [0,3,1,5] else [] else if k == 3388 then [0,3,1,5] else []) else (if k < 3638 then if k == 3630 then [0,2,1,5] else [] else if k == 3638 then [0,2,1,5] else [])) else (if k < 5661 then (if k < 5308 then if k == 5305 then [0,3,2,5] else [] else if k == 5308 then [0,3,2,5] else []) else (if k < 5685 then if k == 5661 then [0,1,2,5] else [] else (if k < 6265 then if k == 5685 then [0,1,2,5] else [] else if k == 6265 then [1,3,2,5] else []))))))) else (if k < 20668 then (if k < 17687 then (if k < 10350 then (if k < 9398 then (if k < 6699 then (if k < 6683 then if k == 6266 then [1,3,2,5] else [] else if k == 6683 then [0,1,5,2] else []) else (if k < 9383 then if k == 6699 then [0,1,5,2] else [] else if k == 9383 then [0,2,3,5] else [])) else (if k < 9525 then (if k < 9495 then if k == 9398 then [0,2,3,5] else [] else if k == 9495 then [0,1,3,5] else []) else (if k < 10343 then if k == 9525 then [0,1,3,5] else [] else if k == 10343 then [1,2,3,5] else []))) else (if k < 12381 then (if k < 10539 then (if k < 10511 then if k == 10350 then [1,2,3,5] else [] else if k == 10511 then [0,1,5,3] else []) else (if k < 12375 then if k == 10539 then [0,1,5,3] else [] else if k == 12375 then [1,2,5,3] else [])) else (if k < 12443 then (if k < 12431 then if k == 12381 then [1,2,5,3] else [] else if k == 12431 then [0,2,5,3] else []) else (if k < 17575 then if k == 12443 then [0,2,5,3] else [] else (if k < 17593 then if k == 17575 then [0,1,4,5] else [] else if k == 17593 then [0,1,4,5] else []))))) else (if k < 18971 then (if k < 18535 then (if k < 17949 then (if k < 17722 then if k == 17687 then [0,2,4,5] else [] else if k == 17722 then [0,2,4,5] else []) else (if k < 17966 then if k == 17949 then [0,3,4,5] else [] else if k == 17966 then [0,3,4,5] else [])) else (if k < 18703 then (if k < 18553 then if k == 18535 then [0,1,5,4] else [] else if k == 18553 then [0,1,5,4] else []) else (if k < 18748 then if k == 18703 then [1,2,4,5] else [] else if k == 18748 then [1,2,4,5] else []))) else (if k < 20014 then (if k < 19770 then (if k < 18998 then if k == 18971 then [1,3,4,5] else [] else if k == 18998 then [1,3,4,5] else []) else (if k < 19772 then if k == 19770 then [0,2,4,5] else [] else if k == 19772 then [0,3,1,5] else [])) else (if k < 20567 then (if k < 20022 then if k == 20014 then [0,2,1,5] else [] else if k == 20022 then [0,2,1,5] else []) else (if k < 20602 then if k == 20567 then [0,2,5,4] else [] else (if k < 20623 then if k == 20602 then [0,2,5,4] else [] else if k == 20623 then [1,2,5,4] else [])))))) else (if k < 25767 then (if k < 22650 then (if k < 21692 then (if k < 21045 then (if k < 21035 then if k == 20668 then [1,2,5,4] else [] else if k == 21035 then [2,3,4,5] else []) else (if k < 21689 then if k == 21045 then [2,3,4,5] else [] else if k == 21689 then [0,1,4,5] else [])) else (if k < 22069 then (if k < 22045 then if k == 21692 then [0,3,2,5] else [] else if k == 22045 then [0,1,2,5] else []) else (if k < 22649 then if k == 22069 then [0,1,2,5] else [] else if k == 22649 then [0,1,5,4] else []))) else (if k < 24686 then (if k < 23083 then (if k < 23067 then if k == 22650 then [0,2,5,4] else [] else if k == 23067 then [0,1,5,2] else []) else (if k < 24669 then if k == 23083 then [0,1,5,2] else [] else if k == 24669 then [0,3,5,4] else [])) else (if k < 24758 then (if k < 24731 then if k == 24686 then [0,3,5,4] else [] else if k == 24731 then [1,3,5,4] else []) else (if k < 24875 then if k == 24758 then [1,3,5,4] else [] else (if k < 24885 then if k == 24875 then [2,3,5,4] else [] else if k == 24885 then [2,3,5,4] else []))))) else (if k < 28759 then (if k < 26727 then (if k < 25879 then (if k < 25782 then if k == 25767 then [0,1,4,5] else [] else if k == 25782 then [0,2,3,5] else []) else (if k < 25909 then if k == 25879 then [0,1,3,5] else [] else if k == 25909 then [0,1,3,5] else [])) else (if k < 26895 then (if k < 26734 then if k == 26727 then [0,1,5,4] else [] else if k == 26734 then [0,3,5,4] else []) else (if k < 26923 then if k == 26895 then [0,1,5,3] else [] else if k == 26923 then [0,1,5,3] else []))) else (if k < 37259580 then (if k < 28815 then (if k < 28765 then if k == 28759 then [0,2,5,4] else [] else if k == 28765 then [0,3,5,4] else []) else (if k < 28827 then if k == 28815 then [0,2,5,3] else [] else if k == 28827 then [0,2,5,3] else [])) else (if k < 37261500 then (if k < 37259830 then if k == 37259580 then [0,6,4,7] else [] else if k == 37259830 then [0,6,4,7] else []) else (if k < 37261877 then if k == 37261500 then [0,6,4,7] else [] else (if k < 37265590 then if k == 37261877 then [0,6,4,7] else [] else if k == 37265590 then [0,6,4,7] else [])))))))) else (if k < 104368694 then (if k < 77203995 then (if k < 52170839 then (if k < 43648541 then (if k < 39391787 then (if k < 39388718 then (if k < 39388474 then if k == 37265717 then [0,6,4,7] else [] else if k == 39388474 then [1,6,4,7] else []) else (if k < 39391354 then if k == 39388718 then [1,6,4,7] else [] else if k == 39391354 then [1,6,4,7] else [])) else (if k < 39395627 then (if k < 39395438 then if k == 39391787 then [1,6,4,7] else [] else if k == 39395438 then [1,6,4,7] else []) else (if k < 43648185 then if k == 39395627 then [1,6,4,7] else [] else if k == 43648185 then [2,6,4,7] else []))) else (if k < 43655323 then (if k < 43649563 then (if k < 43649145 then if k == 43648541 then [2,6,4,7] else [] else if k == 43649145 then [2,6,4,7] else []) else (if k < 43655261 then if k == 43649563 then [2,6,4,7] else [] else if k == 43655261 then [2,6,4,7] else [])) else (if k < 52167959 then (if k < 52167847 then if k == 43655323 then [2,6,4,7] else [] else if k == 52167847 then [3,6,4,7] else []) else (if k < 52168807 then if k == 52167959 then [3,6,4,7] else [] else (if k < 52168975 then if k == 52168807 then [3,6,4,7] else [] else if k == 52168975 then [3,6,4,7] else []))))) else (if k < 72942906 then (if k < 70815932 then (if k < 70814012 then (if k < 52170895 then if k == 52170839 then [3,6,4,7] else [] else if k == 52170895 then [3,6,4,7] else []) else (if k < 70814262 then if k == 70814012 then [0,6,5,7] else [] else if k == 70814262 then [0,6,5,7] else [])) else (if k < 70820022 then (if k < 70816309 then if k == 70815932 then [0,6,5,7] else [] else if k == 70816309 then [0,6,5,7] else []) else (if k < 70820149 then if k == 70820022 then [0,6,5,7] else [] else if k == 70820149 then [0,6,5,7] else []))) else (if k < 72949870 then (if k < 72945786 then (if k < 72943150 then if k == 72942906 then [1,6,5,7] else [] else if k == 72943150 then [1,6,5,7] else []) else (if k < 72946219 then if k == 72945786 then [1,6,5,7] else [] else if k == 72946219 then [1,6,5,7] else [])) else (if k < 77202617 then (if k < 72950059 then if k == 72949870 then [1,6,5,7] else [] else if k == 72950059 then [1,6,5,7] else []) else (if k < 77202973 then if k == 77202617 then [2,6,5,7] else [] else (if k < 77203577 then if k == 77202973 then [2,6,5,7] else [] else if k == 77203577 then [2,6,5,7] else [])))))) else (if k < 102305914 then (if k < 85725327 then (if k < 85722391 then (if k < 77209755 then (if k < 77209693 then if k == 77203995 then [2,6,5,7] else [] else if k == 77209693 then [2,6,5,7] else []) else (if k < 85722279 then if k == 77209755 then [2,6,5,7] else [] else if k == 85722279 then [3,6,5,7] else [])) else (if k < 85723407 then (if k < 85723239 then if k == 85722391 then [3,6,5,7] else [] else if k == 85723239 then [3,6,5,7] else []) else (if k < 85725271 then if k == 85723407 then [3,6,5,7] else [] else if k == 85725271 then [3,6,5,7] else []))) else (if k < 102273589 then (if k < 102271542 then (if k < 102271292 then if k == 85725327 then [3,6,5,7] else [] else if k == 102271292 then [4,6,5,7] else []) else (if k < 102273212 then if k == 102271542 then [4,6,5,7] else [] else if k == 102273212 then [4,6,5,7] else [])) else (if k < 102277429 then (if k < 102277302 then if k == 102273589 then [4,6,5,7] else [] else if k == 102277302 then [4,6,5,7] else []) else (if k < 102303034 then if k == 102277429 then [4,6,5,7] else [] else (if k < 102303278 then if k == 102303034 then [4,6,5,7] else [] else if k == 102303278 then [4,6,5,7] else []))))) else (if k < 102375517 then (if k < 102368441 then (if k < 102309998 then (if k < 102306347 then if k == 102305914 then [4,6,5,7] else [] else if k == 102306347 then [4,6,5,7] else []) else (if k < 102310187 then if k == 102309998 then [4,6,5,7] else [] else if k == 102310187 then [4,6,5,7] else [])) else (if k < 102369401 then (if k < 102368797 then if k == 102368441 then [4,6,5,7] else [] else if k == 102368797 then [4,6,5,7] else []) else (if k < 102369819 then if k == 102369401 then [4,6,5,7] else [] else if k == 102369819 then [4,6,5,7] else []))) else (if k < 102500455 then (if k < 102499495 then (if k < 102375579 then if k == 102375517 then [4,6,5,7] else [] else if k == 102375579 then [4,6,5,7] else []) else (if k < 102499607 then if k == 102499495 then [4,6,5,7] else [] else if k == 102499607 then [4,6,5,7] else [])) else (if k < 102502487 then (if k < 102500623 then if k == 102500455 then [4,6,5,7] else [] else if k == 102500623 then [4,6,5,7] else []) else (if k < 102502543 then if k == 102502487 then [4,6,5,7] else [] else (if k < 104368444 then if k == 102502543 then [4,6,5,7] else [] else if k == 104368444 then [0,6,4,7] else []))))))) else (if k < 4900593963 then (if k < 119276711 then (if k < 106500651 then (if k < 104374581 then (if k < 104370741 then (if k < 104370364 then if k == 104368694 then [0,6,4,7] else [] else if k == 104370364 then [0,6,4,7] else []) else (if k < 104374454 then if k == 104370741 then [0,6,4,7] else [] else if k == 104374454 then [0,6,4,7] else [])) else (if k < 106497582 then (if k < 106497338 then if k == 104374581 then [0,6,4,7] else [] else if k == 106497338 then [1,6,4,7] else []) else (if k < 106500218 then if k == 106497582 then [1,6,4,7] else [] else if k == 106500218 then [1,6,4,7] else []))) else (if k < 110757405 then (if k < 106504491 then (if k < 106504302 then if k == 106500651 then [1,6,4,7] else [] else if k == 106504302 then [1,6,4,7] else []) else (if k < 110757049 then if k == 106504491 then [1,6,4,7] else [] else if k == 110757049 then [2,6,4,7] else [])) else (if k < 110758427 then (if k < 110758009 then if k == 110757405 then [2,6,4,7] else [] else if k == 110758009 then [2,6,4,7] else []) else (if k < 110764125 then if k == 110758427 then [2,6,4,7] else [] else (if k < 110764187 then if k == 110764125 then [2,6,4,7] else [] else if k == 110764187 then [2,6,4,7] else []))))) else (if k < 4632121532 then (if k < 119279703 then (if k < 119277671 then (if k < 119276823 then if k == 119276711 then [3,6,4,7] else [] else if k == 119276823 then [3,6,4,7] else []) else (if k < 119277839 then if k == 119277671 then [3,6,4,7] else [] else if k == 119277839 then [3,6,4,7] else [])) else (if k < 4632119612 then (if k < 119279759 then if k == 119279703 then [3,6,4,7] else [] else if k == 119279759 then [3,6,4,7] else []) else (if k < 4632119862 then if k == 4632119612 then [0,6,4,8] else [] else if k == 4632119862 then [0,6,4,8] else []))) else (if k < 4900586810 then (if k < 4632125622 then (if k < 4632121909 then if k == 4632121532 then [0,6,4,8] else [] else if k == 4632121909 then [0,6,4,8] else []) else (if k < 4632125749 then if k == 4632125622 then [0,6,4,8] else [] else if k == 4632125749 then [0,6,4,8] else [])) else (if k < 4900589690 then (if k < 4900587054 then if k == 4900586810 then [1,6,4,8] else [] else if k == 4900587054 then [1,6,4,8] else []) else (if k < 4900590123 then if k == 4900589690 then [1,6,4,8] else [] else (if k < 4900593774 then if k == 4900590123 then [1,6,4,8] else [] else if k == 4900593774 then [1,6,4,8] else [])))))) else (if k < 8893538486 then (if k < 6511396119 then (if k < 5437524507 then (if k < 5437523485 then (if k < 5437523129 then if k == 4900593963 then [1,6,4,8] else [] else if k == 5437523129 then [2,6,4,8] else []) else (if k < 5437524089 then if k == 5437523485 then [2,6,4,8] else [] else if k == 5437524089 then [2,6,4,8] else [])) else (if k < 5437530267 then (if k < 5437530205 then if k == 5437524507 then [2,6,4,8] else [] else if k == 5437530205 then [2,6,4,8] else []) else (if k < 6511396007 then if k == 5437530267 then [2,6,4,8] else [] else if k == 6511396007 then [3,6,4,8] else []))) else (if k < 6511399055 then (if k < 6511397135 then (if k < 6511396967 then if k == 6511396119 then [3,6,4,8] else [] else if k == 6511396967 then [3,6,4,8] else []) else (if k < 6511398999 then if k == 6511397135 then [3,6,4,8] else [] else if k == 6511398999 then [3,6,4,8] else [])) else (if k < 8893532726 then (if k < 8893532476 then if k == 6511399055 then [3,6,4,8] else [] else if k == 8893532476 then [0,6,5,8] else []) else (if k < 8893534396 then if k == 8893532726 then [0,6,5,8] else [] else (if k < 8893534773 then if k == 8893534396 then [0,6,5,8] else [] else if k == 8893534773 then [0,6,5,8] else []))))) else (if k < 9698935993 then (if k < 9162002554 then (if k < 9161999674 then (if k < 8893538613 then if k == 8893538486 then [0,6,5,8] else [] else if k == 8893538613 then [0,6,5,8] else []) else (if k < 9161999918 then if k == 9161999674 then [1,6,5,8] else [] else if k == 9161999918 then [1,6,5,8] else [])) else (if k < 9162006638 then (if k < 9162002987 then if k == 9162002554 then [1,6,5,8] else [] else if k == 9162002987 then [1,6,5,8] else []) else (if k < 9162006827 then if k == 9162006638 then [1,6,5,8] else [] else if k == 9162006827 then [1,6,5,8] else []))) else (if k < 9698943069 then (if k < 9698936953 then (if k < 9698936349 then if k == 9698935993 then [2,6,5,8] else [] else if k == 9698936349 then [2,6,5,8] else []) else (if k < 9698937371 then if k == 9698936953 then [2,6,5,8] else [] else if k == 9698937371 then [2,6,5,8] else [])) else (if k < 10772808871 then (if k < 9698943131 then if k == 9698943069 then [2,6,5,8] else [] else if k == 9698943131 then [2,6,5,8] else []) else (if k < 10772808983 then if k == 10772808871 then [3,6,5,8] else [] else (if k < 10772809831 then if k == 10772808983 then [3,6,5,8] else [] else if k == 10772809831 then [3,6,5,8] else []))))))))) else (if k < 39797261853 then (if k < 36542615695 then (if k < 34696890934 then (if k < 12894996601 then (if k < 12888613173 then (if k < 12888607286 then (if k < 10772811919 then (if k < 10772811863 then if k == 10772809999 then [3,6,5,8] else [] else if k == 10772811863 then [3,6,5,8] else []) else (if k < 12888607036 then if k == 10772811919 then [3,6,5,8] else [] else if k == 12888607036 then [4,6,5,8] else [])) else (if k < 12888609333 then (if k < 12888608956 then if k == 12888607286 then [4,6,5,8] else [] else if k == 12888608956 then [4,6,5,8] else []) else (if k < 12888613046 then if k == 12888609333 then [4,6,5,8] else [] else if k == 12888613046 then [4,6,5,8] else []))) else (if k < 12890739243 then (if k < 12890736174 then (if k < 12890735930 then if k == 12888613173 then [4,6,5,8] else [] else if k == 12890735930 then [4,6,5,8] else []) else (if k < 12890738810 then if k == 12890736174 then [4,6,5,8] else [] else if k == 12890738810 then [4,6,5,8] else [])) else (if k < 12890743083 then (if k < 12890742894 then if k == 12890739243 then [4,6,5,8] else [] else if k == 12890742894 then [4,6,5,8] else []) else (if k < 12894995641 then if k == 12890743083 then [4,6,5,8] else [] else (if k < 12894995997 then if k == 12894995641 then [4,6,5,8] else [] else if k == 12894995997 then [4,6,5,8] else []))))) else (if k < 12903518295 then (if k < 12903515303 then (if k < 12895002717 then (if k < 12894997019 then if k == 12894996601 then [4,6,5,8] else [] else if k == 12894997019 then [4,6,5,8] else []) else (if k < 12895002779 then if k == 12895002717 then [4,6,5,8] else [] else if k == 12895002779 then [4,6,5,8] else [])) else (if k < 12903516263 then (if k < 12903515415 then if k == 12903515303 then [4,6,5,8] else [] else if k == 12903515415 then [4,6,5,8] else []) else (if k < 12903516431 then if k == 12903516263 then [4,6,5,8] else [] else if k == 12903516431 then [4,6,5,8] else []))) else (if k < 34663338172 then (if k < 34663336252 then (if k < 12903518351 then if k == 12903518295 then [4,6,5,8] else [] else if k == 12903518351 then [4,6,5,8] else []) else (if k < 34663336502 then if k == 34663336252 then [0,3,1,5,6,4,7,8] else [] else if k == 34663336502 then [0,2,1,5,6,4,7,8] else [])) else (if k < 34663342262 then (if k < 34663338549 then if k == 34663338172 then [0,3,2,5,6,4,7,8] else [] else if k == 34663338549 then [0,1,2,5,6,4,7,8] else []) else (if k < 34663342389 then if k == 34663342262 then [0,2,3,5,6,4,7,8] else [] else (if k < 34696890684 then if k == 34663342389 then [0,1,3,5,6,4,7,8] else [] else if k == 34696890684 then [0,3,2,4,6,5,7,8] else [])))))) else (if k < 35468739769 then (if k < 34931806763 then (if k < 34696896821 then (if k < 34696892981 then (if k < 34696892604 then if k == 34696890934 then [0,2,3,4,6,5,7,8] else [] else if k == 34696892604 then [0,3,1,4,6,5,7,8] else []) else (if k < 34696896694 then if k == 34696892981 then [0,1,3,4,6,5,7,8] else [] else if k == 34696896694 then [0,2,1,4,6,5,7,8] else [])) else (if k < 34931803694 then (if k < 34931803450 then if k == 34696896821 then [0,1,2,4,6,5,7,8] else [] else if k == 34931803450 then [0,2,4,7,8,1,6,5] else []) else (if k < 34931806330 then if k == 34931803694 then [0,2,1,8,7,4,6,5] else [] else if k == 34931806330 then [0,2,5,6,1,8,7,4] else []))) else (if k < 34965358126 then (if k < 34931810603 then (if k < 34931810414 then if k == 34931806763 then [0,1,8,7,4,6,5,2] else [] else if k == 34931810414 then [0,3,5,6,1,8,7,4] else []) else (if k < 34965357882 then if k == 34931810603 then [0,1,8,7,4,6,5,3] else [] else if k == 34965357882 then [0,2,4,6,1,8,7,5] else [])) else (if k < 34965361195 then (if k < 34965360762 then if k == 34965358126 then [0,3,4,6,1,8,7,5] else [] else if k == 34965360762 then [0,2,5,7,8,1,6,4] else []) else (if k < 34965364846 then if k == 34965361195 then [0,1,8,7,5,6,4,3] else [] else (if k < 34965365035 then if k == 34965364846 then [0,2,1,8,7,5,6,4] else [] else if k == 34965365035 then [0,1,8,7,5,6,4,2] else []))))) else (if k < 35502295161 then (if k < 35468746845 then (if k < 35468740729 then (if k < 35468740125 then if k == 35468739769 then [0,1,4,7,8,2,6,5] else [] else if k == 35468740125 then [0,1,2,8,7,4,6,5] else []) else (if k < 35468741147 then if k == 35468740729 then [0,1,5,6,2,8,7,4] else [] else if k == 35468741147 then [0,1,5,6,4,7,8,2] else [])) else (if k < 35502294201 then (if k < 35468746907 then if k == 35468746845 then [0,3,5,6,2,8,7,4] else [] else if k == 35468746907 then [0,2,8,7,4,6,5,3] else []) else (if k < 35502294557 then if k == 35502294201 then [0,1,4,6,2,8,7,5] else [] else if k == 35502294557 then [0,3,4,6,2,8,7,5] else []))) else (if k < 36542612647 then (if k < 35502301277 then (if k < 35502295579 then if k == 35502295161 then [0,1,5,7,8,2,6,4] else [] else if k == 35502295579 then [0,2,8,7,5,6,4,3] else []) else (if k < 35502301339 then if k == 35502301277 then [0,1,2,8,7,5,6,4] else [] else if k == 35502301339 then [0,1,4,6,5,7,8,2] else [])) else (if k < 36542613607 then (if k < 36542612759 then if k == 36542612647 then [0,1,4,7,8,3,6,5] else [] else if k == 36542612759 then [0,1,3,8,7,4,6,5] else []) else (if k < 36542613775 then if k == 36542613607 then [0,1,5,6,3,8,7,4] else [] else (if k < 36542615639 then if k == 36542613775 then [0,1,5,6,4,7,8,3] else [] else if k == 36542615639 then [0,2,5,6,3,8,7,4] else []))))))) else (if k < 38723424821 then (if k < 38660546670 then (if k < 38658411062 then (if k < 36576168207 then (if k < 36576167191 then (if k < 36576167079 then if k == 36542615695 then [0,2,5,6,4,7,8,3] else [] else if k == 36576167079 then [0,1,4,6,3,8,7,5] else []) else (if k < 36576168039 then if k == 36576167191 then [0,2,4,6,3,8,7,5] else [] else if k == 36576168039 then [0,1,5,7,8,3,6,4] else [])) else (if k < 36576170127 then (if k < 36576170071 then if k == 36576168207 then [0,2,4,6,5,7,8,3] else [] else if k == 36576170071 then [0,1,3,8,7,5,6,4] else []) else (if k < 38658410812 then if k == 36576170127 then [0,1,4,6,5,7,8,3] else [] else if k == 38658410812 then [0,3,1,5,6,4,8,7] else []))) else (if k < 38658416949 then (if k < 38658413109 then (if k < 38658412732 then if k == 38658411062 then [0,2,1,5,6,4,8,7] else [] else if k == 38658412732 then [0,3,2,5,6,4,8,7] else []) else (if k < 38658416822 then if k == 38658413109 then [0,1,2,5,6,4,8,7] else [] else if k == 38658416822 then [0,2,3,5,6,4,8,7] else [])) else (if k < 38660539950 then (if k < 38660539706 then if k == 38658416949 then [0,1,3,5,6,4,8,7] else [] else if k == 38660539706 then [0,2,4,8,7,1,6,5] else []) else (if k < 38660542586 then if k == 38660539950 then [0,2,1,7,8,4,6,5] else [] else (if k < 38660543019 then if k == 38660542586 then [0,2,5,6,1,7,8,4] else [] else if k == 38660543019 then [0,1,7,8,4,6,5,2] else []))))) else (if k < 38673319079 then (if k < 38664800377 then (if k < 38664799417 then (if k < 38660546859 then if k == 38660546670 then [0,3,5,6,1,7,8,4] else [] else if k == 38660546859 then [0,1,7,8,4,6,5,3] else []) else (if k < 38664799773 then if k == 38664799417 then [0,1,4,8,7,2,6,5] else [] else if k == 38664799773 then [0,1,2,7,8,4,6,5] else [])) else (if k < 38664806493 then (if k < 38664800795 then if k == 38664800377 then [0,1,5,6,2,7,8,4] else [] else if k == 38664800795 then [0,1,5,6,4,8,7,2] else []) else (if k < 38664806555 then if k == 38664806493 then [0,3,5,6,2,7,8,4] else [] else if k == 38664806555 then [0,2,7,8,4,6,5,3] else []))) else (if k < 38673322071 then (if k < 38673320039 then (if k < 38673319191 then if k == 38673319079 then [0,1,4,8,7,3,6,5] else [] else if k == 38673319191 then [0,1,3,7,8,4,6,5] else []) else (if k < 38673320207 then if k == 38673320039 then [0,1,5,6,3,7,8,4] else [] else if k == 38673320207 then [0,1,5,6,4,8,7,3] else [])) else (if k < 38723422524 then (if k < 38673322127 then if k == 38673322071 then [0,2,5,6,3,7,8,4] else [] else if k == 38673322127 then [0,2,5,6,4,8,7,3] else []) else (if k < 38723422774 then if k == 38723422524 then [0,3,1,5,7,8,4,6] else [] else (if k < 38723424444 then if k == 38723422774 then [0,2,1,5,7,8,4,6] else [] else if k == 38723424444 then [0,3,1,4,8,7,5,6] else [])))))) else (if k < 38723651687 then (if k < 38723461419 then (if k < 38723454510 then (if k < 38723428661 then (if k < 38723428534 then if k == 38723424821 then [0,1,2,5,7,8,4,6] else [] else if k == 38723428534 then [0,2,1,4,8,7,5,6] else []) else (if k < 38723454266 then if k == 38723428661 then [0,1,2,4,8,7,5,6] else [] else if k == 38723454266 then [0,3,1,6,4,8,7,5] else [])) else (if k < 38723457579 then (if k < 38723457146 then if k == 38723454510 then [0,2,1,6,4,8,7,5] else [] else if k == 38723457146 then [0,3,1,6,5,7,8,4] else []) else (if k < 38723461230 then if k == 38723457579 then [0,1,6,4,8,7,5,2] else [] else if k == 38723461230 then [0,2,1,6,5,7,8,4] else []))) else (if k < 38723521051 then (if k < 38723520029 then (if k < 38723519673 then if k == 38723461419 then [0,1,6,4,8,7,5,3] else [] else if k == 38723519673 then [0,3,2,6,4,8,7,5] else []) else (if k < 38723520633 then if k == 38723520029 then [0,1,2,6,4,8,7,5] else [] else if k == 38723520633 then [0,3,2,6,5,7,8,4] else [])) else (if k < 38723526811 then (if k < 38723526749 then if k == 38723521051 then [0,1,5,7,8,4,6,2] else [] else if k == 38723526749 then [0,1,2,6,5,7,8,4] else []) else (if k < 38723650727 then if k == 38723526811 then [0,1,4,8,7,5,6,2] else [] else (if k < 38723650839 then if k == 38723650727 then [0,2,3,6,4,8,7,5] else [] else if k == 38723650839 then [0,1,3,6,4,8,7,5] else []))))) else (if k < 38991863990 then (if k < 38991857980 then (if k < 38723653719 then (if k < 38723651855 then if k == 38723651687 then [0,2,3,6,5,7,8,4] else [] else if k == 38723651855 then [0,1,5,7,8,4,6,3] else []) else (if k < 38723653775 then if k == 38723653719 then [0,1,3,6,5,7,8,4] else [] else if k == 38723653775 then [0,1,4,8,7,5,6,3] else [])) else (if k < 38991859900 then (if k < 38991858230 then if k == 38991857980 then [0,6,4,8] else [] else if k == 38991858230 then [0,6,4,8] else []) else (if k < 38991860277 then if k == 38991859900 then [0,6,4,8] else [] else if k == 38991860277 then [0,6,4,8] else []))) else (if k < 39260328058 then (if k < 39260325178 then (if k < 38991864117 then if k == 38991863990 then [0,6,4,8] else [] else if k == 38991864117 then [0,6,4,8] else []) else (if k < 39260325422 then if k == 39260325178 then [1,6,4,8] else [] else if k == 39260325422 then [1,6,4,8] else [])) else (if k < 39260332142 then (if k < 39260328491 then if k == 39260328058 then [1,6,4,8] else [] else if k == 39260328491 then [1,6,4,8] else []) else (if k < 39260332331 then if k == 39260332142 then [1,6,4,8] else [] else (if k < 39797261497 then if k == 39260332331 then [1,6,4,8] else [] else if k == 39797261497 then [2,6,4,8] else [])))))))) else (if k < 43521741355 then (if k < 42968289423 then (if k < 42955507002 then (if k < 40871135503 then (if k < 39797268635 then (if k < 39797262875 then (if k < 39797262457 then if k == 39797261853 then [2,6,4,8] else [] else if k == 39797262457 then [2,6,4,8] else []) else (if k < 39797268573 then if k == 39797262875 then [2,6,4,8] else [] else if k == 39797268573 then [2,6,4,8] else [])) else (if k < 40871134487 then (if k < 40871134375 then if k == 39797268635 then [2,6,4,8] else [] else if k == 40871134375 then [3,6,4,8] else []) else (if k < 40871135335 then if k == 40871134487 then [3,6,4,8] else [] else if k == 40871135335 then [3,6,4,8] else []))) else (if k < 42953378358 then (if k < 40871137423 then (if k < 40871137367 then if k == 40871135503 then [3,6,4,8] else [] else if k == 40871137367 then [3,6,4,8] else []) else (if k < 42953378108 then if k == 40871137423 then [3,6,4,8] else [] else if k == 42953378108 then [0,3,2,4,6,5,8,7] else [])) else (if k < 42953380405 then (if k < 42953380028 then if k == 42953378358 then [0,2,3,4,6,5,8,7] else [] else if k == 42953380028 then [0,3,1,4,6,5,8,7] else []) else (if k < 42953384118 then if k == 42953380405 then [0,1,3,4,6,5,8,7] else [] else (if k < 42953384245 then if k == 42953384118 then [0,2,1,4,6,5,8,7] else [] else if k == 42953384245 then [0,1,2,4,6,5,8,7] else []))))) else (if k < 42959767673 then (if k < 42955513966 then (if k < 42955509882 then (if k < 42955507246 then if k == 42955507002 then [0,2,4,6,1,7,8,5] else [] else if k == 42955507246 then [0,3,4,6,1,7,8,5] else []) else (if k < 42955510315 then if k == 42955509882 then [0,2,5,8,7,1,6,4] else [] else if k == 42955510315 then [0,1,7,8,5,6,4,3] else [])) else (if k < 42959766713 then (if k < 42955514155 then if k == 42955513966 then [0,2,1,7,8,5,6,4] else [] else if k == 42955514155 then [0,1,7,8,5,6,4,2] else []) else (if k < 42959767069 then if k == 42959766713 then [0,1,4,6,2,7,8,5] else [] else if k == 42959767069 then [0,3,4,6,2,7,8,5] else []))) else (if k < 42968286375 then (if k < 42959773789 then (if k < 42959768091 then if k == 42959767673 then [0,1,5,8,7,2,6,4] else [] else if k == 42959768091 then [0,2,7,8,5,6,4,3] else []) else (if k < 42959773851 then if k == 42959773789 then [0,1,2,7,8,5,6,4] else [] else if k == 42959773851 then [0,1,4,6,5,8,7,2] else [])) else (if k < 42968287335 then (if k < 42968286487 then if k == 42968286375 then [0,1,4,6,3,7,8,5] else [] else if k == 42968286487 then [0,2,4,6,3,7,8,5] else []) else (if k < 42968287503 then if k == 42968287335 then [0,1,5,8,7,3,6,4] else [] else (if k < 42968289367 then if k == 42968287503 then [0,2,4,6,5,8,7,3] else [] else if k == 42968289367 then [0,1,3,7,8,5,6,4] else [])))))) else (if k < 42984939613 then (if k < 42984867374 then (if k < 42984837685 then (if k < 42984835638 then (if k < 42984835388 then if k == 42968289423 then [0,1,4,6,5,8,7,3] else [] else if k == 42984835388 then [0,3,1,5,8,7,4,6] else []) else (if k < 42984837308 then if k == 42984835638 then [0,2,1,5,8,7,4,6] else [] else if k == 42984837308 then [0,3,1,4,7,8,5,6] else [])) else (if k < 42984841525 then (if k < 42984841398 then if k == 42984837685 then [0,1,2,5,8,7,4,6] else [] else if k == 42984841398 then [0,2,1,4,7,8,5,6] else []) else (if k < 42984867130 then if k == 42984841525 then [0,1,2,4,7,8,5,6] else [] else if k == 42984867130 then [0,3,1,6,4,7,8,5] else []))) else (if k < 42984874283 then (if k < 42984870443 then (if k < 42984870010 then if k == 42984867374 then [0,2,1,6,4,7,8,5] else [] else if k == 42984870010 then [0,3,1,6,5,8,7,4] else []) else (if k < 42984874094 then if k == 42984870443 then [0,1,6,4,7,8,5,2] else [] else if k == 42984874094 then [0,2,1,6,5,8,7,4] else [])) else (if k < 42984932893 then (if k < 42984932537 then if k == 42984874283 then [0,1,6,4,7,8,5,3] else [] else if k == 42984932537 then [0,3,2,6,4,7,8,5] else []) else (if k < 42984933497 then if k == 42984932893 then [0,1,2,6,4,7,8,5] else [] else (if k < 42984933915 then if k == 42984933497 then [0,3,2,6,5,8,7,4] else [] else if k == 42984933915 then [0,1,5,8,7,4,6,2] else []))))) else (if k < 43253270844 then (if k < 42985064551 then (if k < 42985063591 then (if k < 42984939675 then if k == 42984939613 then [0,1,2,6,5,8,7,4] else [] else if k == 42984939675 then [0,1,4,7,8,5,6,2] else []) else (if k < 42985063703 then if k == 42985063591 then [0,2,3,6,4,7,8,5] else [] else if k == 42985063703 then [0,1,3,6,4,7,8,5] else [])) else (if k < 42985066583 then (if k < 42985064719 then if k == 42985064551 then [0,2,3,6,5,8,7,4] else [] else if k == 42985064719 then [0,1,5,8,7,4,6,3] else []) else (if k < 42985066639 then if k == 42985066583 then [0,1,3,6,5,8,7,4] else [] else if k == 42985066639 then [0,1,4,7,8,5,6,3] else []))) else (if k < 43253276854 then (if k < 43253272764 then (if k < 43253271094 then if k == 43253270844 then [0,6,5,8] else [] else if k == 43253271094 then [0,6,5,8] else []) else (if k < 43253273141 then if k == 43253272764 then [0,6,5,8] else [] else if k == 43253273141 then [0,6,5,8] else [])) else (if k < 43521738042 then (if k < 43253276981 then if k == 43253276854 then [0,6,5,8] else [] else if k == 43253276981 then [0,6,5,8] else []) else (if k < 43521738286 then if k == 43521738042 then [1,6,5,8] else [] else (if k < 43521740922 then if k == 43521738286 then [1,6,5,8] else [] else if k == 43521740922 then [1,6,5,8] else []))))))) else (if k < 47263253783 then (if k < 47248347324 then (if k < 44058681499 then (if k < 44058674717 then (if k < 43521745195 then (if k < 43521745006 then if k == 43521741355 then [1,6,5,8] else [] else if k == 43521745006 then [1,6,5,8] else []) else (if k < 44058674361 then if k == 43521745195 then [1,6,5,8] else [] else if k == 44058674361 then [2,6,5,8] else [])) else (if k < 44058675739 then (if k < 44058675321 then if k == 44058674717 then [2,6,5,8] else [] else if k == 44058675321 then [2,6,5,8] else []) else (if k < 44058681437 then if k == 44058675739 then [2,6,5,8] else [] else if k == 44058681437 then [2,6,5,8] else []))) else (if k < 45132548367 then (if k < 45132547351 then (if k < 45132547239 then if k == 44058681499 then [2,6,5,8] else [] else if k == 45132547239 then [3,6,5,8] else []) else (if k < 45132548199 then if k == 45132547351 then [3,6,5,8] else [] else if k == 45132548199 then [3,6,5,8] else [])) else (if k < 45132550287 then (if k < 45132550231 then if k == 45132548367 then [3,6,5,8] else [] else if k == 45132550231 then [3,6,5,8] else []) else (if k < 47248345404 then if k == 45132550287 then [3,6,5,8] else [] else (if k < 47248345654 then if k == 47248345404 then [4,6,5,8] else [] else if k == 47248345654 then [4,6,5,8] else []))))) else (if k < 47250481262 then (if k < 47250474298 then (if k < 47248351414 then (if k < 47248347701 then if k == 47248347324 then [4,6,5,8] else [] else if k == 47248347701 then [4,6,5,8] else []) else (if k < 47248351541 then if k == 47248351414 then [4,6,5,8] else [] else if k == 47248351541 then [4,6,5,8] else [])) else (if k < 47250477178 then (if k < 47250474542 then if k == 47250474298 then [4,6,5,8] else [] else if k == 47250474542 then [4,6,5,8] else []) else (if k < 47250477611 then if k == 47250477178 then [4,6,5,8] else [] else if k == 47250477611 then [4,6,5,8] else []))) else (if k < 47254734969 then (if k < 47254734009 then (if k < 47250481451 then if k == 47250481262 then [4,6,5,8] else [] else if k == 47250481451 then [4,6,5,8] else []) else (if k < 47254734365 then if k == 47254734009 then [4,6,5,8] else [] else if k == 47254734365 then [4,6,5,8] else [])) else (if k < 47254741085 then (if k < 47254735387 then if k == 47254734969 then [4,6,5,8] else [] else if k == 47254735387 then [4,6,5,8] else []) else (if k < 47254741147 then if k == 47254741085 then [4,6,5,8] else [] else (if k < 47263253671 then if k == 47254741147 then [4,6,5,8] else [] else if k == 47263253671 then [4,6,5,8] else [])))))) else (if k < 8937895691578 then (if k < 8869176185397 then (if k < 47263256719 then (if k < 47263254799 then (if k < 47263254631 then if k == 47263253783 then [4,6,5,8] else [] else if k == 47263254631 then [4,6,5,8] else []) else (if k < 47263256663 then if k == 47263254799 then [4,6,5,8] else [] else if k == 47263256663 then [4,6,5,8] else [])) else (if k < 8869176183350 then (if k < 8869176183100 then if k == 47263256719 then [4,6,5,8] else [] else if k == 8869176183100 then [0,3,2,4,6,5,7,9] else []) else (if k < 8869176185020 then if k == 8869176183350 then [0,2,3,4,6,5,7,9] else [] else if k == 8869176185020 then [0,3,1,4,6,5,7,9] else []))) else (if k < 8873437596214 then (if k < 8869176189237 then (if k < 8869176189110 then if k == 8869176185397 then [0,1,3,4,6,5,7,9] else [] else if k == 8869176189110 then [0,2,1,4,6,5,7,9] else []) else (if k < 8873437595964 then if k == 8869176189237 then [0,1,2,4,6,5,7,9] else [] else if k == 8873437595964 then [0,3,1,5,6,4,7,9] else [])) else (if k < 8873437598261 then (if k < 8873437597884 then if k == 8873437596214 then [0,2,1,5,6,4,7,9] else [] else if k == 8873437597884 then [0,3,2,5,6,4,7,9] else []) else (if k < 8873437601974 then if k == 8873437598261 then [0,1,2,5,6,4,7,9] else [] else (if k < 8873437602101 then if k == 8873437601974 then [0,2,3,5,6,4,7,9] else [] else if k == 8873437602101 then [0,1,3,5,6,4,7,9] else []))))) else (if k < 8942157107755 then (if k < 8937895698542 then (if k < 8937895694458 then (if k < 8937895691822 then if k == 8937895691578 then [0,2,4,6,1,9,7,5] else [] else if k == 8937895691822 then [0,3,4,6,1,9,7,5] else []) else (if k < 8937895694891 then if k == 8937895694458 then [0,2,5,7,9,1,6,4] else [] else if k == 8937895694891 then [0,1,9,7,5,6,4,3] else [])) else (if k < 8942157104442 then (if k < 8937895698731 then if k == 8937895698542 then [0,2,1,9,7,5,6,4] else [] else if k == 8937895698731 then [0,1,9,7,5,6,4,2] else []) else (if k < 8942157104686 then if k == 8942157104442 then [0,2,4,7,9,1,6,5] else [] else (if k < 8942157107322 then if k == 8942157104686 then [0,2,1,9,7,4,6,5] else [] else if k == 8942157107322 then [0,2,5,6,1,9,7,4] else [])))) else (if k < 9075334710813 then (if k < 8942157111595 then (if k < 8942157111406 then if k == 8942157107755 then [0,1,9,7,4,6,5,2] else [] else if k == 8942157111406 then [0,3,5,6,1,9,7,4] else []) else (if k < 9075334710457 then if k == 8942157111595 then [0,1,9,7,4,6,5,3] else [] else if k == 9075334710457 then [0,1,4,6,2,9,7,5] else [])) else (if k < 9075334711835 then (if k < 9075334711417 then if k == 9075334710813 then [0,3,4,6,2,9,7,5] else [] else if k == 9075334711417 then [0,1,5,7,9,2,6,4] else []) else (if k < 9075334717533 then if k == 9075334711835 then [0,2,9,7,5,6,4,3] else [] else (if k < 9075334717595 then if k == 9075334717533 then [0,1,2,9,7,5,6,4] else [] else if k == 9075334717595 then [0,1,4,6,5,7,9,2] else [])))))))))) else (if k < 26530081739307 then (if k < 17738250133614 then (if k < 10995419877564 then (if k < 9896747212893 then (if k < 9354474164367 then (if k < 9350212749415 then (if k < 9079596130397 then (if k < 9079596124281 then (if k < 9079596123677 then if k == 9079596123321 then [0,1,4,7,9,2,6,5] else [] else if k == 9079596123677 then [0,1,2,9,7,4,6,5] else []) else (if k < 9079596124699 then if k == 9079596124281 then [0,1,5,6,2,9,7,4] else [] else if k == 9079596124699 then [0,1,5,6,4,7,9,2] else [])) else (if k < 9350212748455 then (if k < 9079596130459 then if k == 9079596130397 then [0,3,5,6,2,9,7,4] else [] else if k == 9079596130459 then [0,2,9,7,4,6,5,3] else []) else (if k < 9350212748567 then if k == 9350212748455 then [0,1,4,6,3,9,7,5] else [] else if k == 9350212748567 then [0,2,4,6,3,9,7,5] else []))) else (if k < 9354474161319 then (if k < 9350212751447 then (if k < 9350212749583 then if k == 9350212749415 then [0,1,5,7,9,3,6,4] else [] else if k == 9350212749583 then [0,2,4,6,5,7,9,3] else []) else (if k < 9350212751503 then if k == 9350212751447 then [0,1,3,9,7,5,6,4] else [] else if k == 9350212751503 then [0,1,4,6,5,7,9,3] else [])) else (if k < 9354474162279 then (if k < 9354474161431 then if k == 9354474161319 then [0,1,4,7,9,3,6,5] else [] else if k == 9354474161431 then [0,1,3,9,7,4,6,5] else []) else (if k < 9354474162447 then if k == 9354474162279 then [0,1,5,6,3,9,7,4] else [] else (if k < 9354474164311 then if k == 9354474162447 then [0,1,5,6,4,7,9,3] else [] else if k == 9354474164311 then [0,2,5,6,3,9,7,4] else []))))) else (if k < 9896210269742 then (if k < 9895941804597 then (if k < 9895941802550 then (if k < 9895941802300 then if k == 9354474164367 then [0,2,5,6,4,7,9,3] else [] else if k == 9895941802300 then [0,3,1,5,7,9,4,6] else []) else (if k < 9895941804220 then if k == 9895941802550 then [0,2,1,5,7,9,4,6] else [] else if k == 9895941804220 then [0,3,1,4,9,7,5,6] else [])) else (if k < 9895941808437 then (if k < 9895941808310 then if k == 9895941804597 then [0,1,2,5,7,9,4,6] else [] else if k == 9895941808310 then [0,2,1,4,9,7,5,6] else []) else (if k < 9896210269498 then if k == 9895941808437 then [0,1,2,4,9,7,5,6] else [] else if k == 9896210269498 then [0,3,1,6,4,9,7,5] else []))) else (if k < 9896210276651 then (if k < 9896210272811 then (if k < 9896210272378 then if k == 9896210269742 then [0,2,1,6,4,9,7,5] else [] else if k == 9896210272378 then [0,3,1,6,5,7,9,4] else []) else (if k < 9896210276462 then if k == 9896210272811 then [0,1,6,4,9,7,5,2] else [] else if k == 9896210276462 then [0,2,1,6,5,7,9,4] else [])) else (if k < 9896747206173 then (if k < 9896747205817 then if k == 9896210276651 then [0,1,6,4,9,7,5,3] else [] else if k == 9896747205817 then [0,3,2,6,4,9,7,5] else []) else (if k < 9896747206777 then if k == 9896747206173 then [0,1,2,6,4,9,7,5] else [] else (if k < 9896747207195 then if k == 9896747206777 then [0,3,2,6,5,7,9,4] else [] else if k == 9896747207195 then [0,1,5,7,9,4,6,2] else [])))))) else (if k < 9904200421931 then (if k < 9904198289724 then (if k < 9897821079655 then (if k < 9897821078695 then (if k < 9896747212955 then if k == 9896747212893 then [0,1,2,6,5,7,9,4] else [] else if k == 9896747212955 then [0,1,4,9,7,5,6,2] else []) else (if k < 9897821078807 then if k == 9897821078695 then [0,2,3,6,4,9,7,5] else [] else if k == 9897821078807 then [0,1,3,6,4,9,7,5] else [])) else (if k < 9897821081687 then (if k < 9897821079823 then if k == 9897821079655 then [0,2,3,6,5,7,9,4] else [] else if k == 9897821079823 then [0,1,5,7,9,4,6,3] else []) else (if k < 9897821081743 then if k == 9897821081687 then [0,1,3,6,5,7,9,4] else [] else if k == 9897821081743 then [0,1,4,9,7,5,6,3] else []))) else (if k < 9904198295734 then (if k < 9904198291644 then (if k < 9904198289974 then if k == 9904198289724 then [0,3,1,5,6,4,9,7] else [] else if k == 9904198289974 then [0,2,1,5,6,4,9,7] else []) else (if k < 9904198292021 then if k == 9904198291644 then [0,3,2,5,6,4,9,7] else [] else if k == 9904198292021 then [0,1,2,5,6,4,9,7] else [])) else (if k < 9904200418618 then (if k < 9904198295861 then if k == 9904198295734 then [0,2,3,5,6,4,9,7] else [] else if k == 9904198295861 then [0,1,3,5,6,4,9,7] else []) else (if k < 9904200418862 then if k == 9904200418618 then [0,2,4,9,7,1,6,5] else [] else (if k < 9904200421498 then if k == 9904200418862 then [0,2,1,7,9,4,6,5] else [] else if k == 9904200421498 then [0,2,5,6,1,7,9,4] else []))))) else (if k < 9904204685467 then (if k < 9904204678685 then (if k < 9904200425771 then (if k < 9904200425582 then if k == 9904200421931 then [0,1,7,9,4,6,5,2] else [] else if k == 9904200425582 then [0,3,5,6,1,7,9,4] else []) else (if k < 9904204678329 then if k == 9904200425771 then [0,1,7,9,4,6,5,3] else [] else if k == 9904204678329 then [0,1,4,9,7,2,6,5] else [])) else (if k < 9904204679707 then (if k < 9904204679289 then if k == 9904204678685 then [0,1,2,7,9,4,6,5] else [] else if k == 9904204679289 then [0,1,5,6,2,7,9,4] else []) else (if k < 9904204685405 then if k == 9904204679707 then [0,1,5,6,4,9,7,2] else [] else if k == 9904204685405 then [0,3,5,6,2,7,9,4] else []))) else (if k < 9904213199119 then (if k < 9904213198103 then (if k < 9904213197991 then if k == 9904204685467 then [0,2,7,9,4,6,5,3] else [] else if k == 9904213197991 then [0,1,4,9,7,3,6,5] else []) else (if k < 9904213198951 then if k == 9904213198103 then [0,1,3,7,9,4,6,5] else [] else if k == 9904213198951 then [0,1,5,6,3,7,9,4] else [])) else (if k < 9904213201039 then (if k < 9904213200983 then if k == 9904213199119 then [0,1,5,6,4,9,7,3] else [] else if k == 9904213200983 then [0,2,5,6,3,7,9,4] else []) else (if k < 10995419875644 then if k == 9904213201039 then [0,2,5,6,4,9,7,3] else [] else (if k < 10995419875894 then if k == 10995419875644 then [0,3,1,5,9,7,4,6] else [] else if k == 10995419875894 then [0,2,1,5,9,7,4,6] else []))))))) else (if k < 10999421338809 then (if k < 10997299152151 then (if k < 10995688349806 then (if k < 10995688342842 then (if k < 10995419881654 then (if k < 10995419877941 then if k == 10995419877564 then [0,3,1,4,7,9,5,6] else [] else if k == 10995419877941 then [0,1,2,5,9,7,4,6] else []) else (if k < 10995419881781 then if k == 10995419881654 then [0,2,1,4,7,9,5,6] else [] else if k == 10995419881781 then [0,1,2,4,7,9,5,6] else [])) else (if k < 10995688345722 then (if k < 10995688343086 then if k == 10995688342842 then [0,3,1,6,4,7,9,5] else [] else if k == 10995688343086 then [0,2,1,6,4,7,9,5] else []) else (if k < 10995688346155 then if k == 10995688345722 then [0,3,1,6,5,9,7,4] else [] else if k == 10995688346155 then [0,1,6,4,7,9,5,2] else []))) else (if k < 10996225280121 then (if k < 10996225279161 then (if k < 10995688349995 then if k == 10995688349806 then [0,2,1,6,5,9,7,4] else [] else if k == 10995688349995 then [0,1,6,4,7,9,5,3] else []) else (if k < 10996225279517 then if k == 10996225279161 then [0,3,2,6,4,7,9,5] else [] else if k == 10996225279517 then [0,1,2,6,4,7,9,5] else [])) else (if k < 10996225286237 then (if k < 10996225280539 then if k == 10996225280121 then [0,3,2,6,5,9,7,4] else [] else if k == 10996225280539 then [0,1,5,9,7,4,6,2] else []) else (if k < 10996225286299 then if k == 10996225286237 then [0,1,2,6,5,9,7,4] else [] else (if k < 10997299152039 then if k == 10996225286299 then [0,1,4,7,9,5,6,2] else [] else if k == 10997299152039 then [0,2,3,6,4,7,9,5] else []))))) else (if k < 10999414952501 then (if k < 10997299155087 then (if k < 10997299153167 then (if k < 10997299152999 then if k == 10997299152151 then [0,1,3,6,4,7,9,5] else [] else if k == 10997299152999 then [0,2,3,6,5,9,7,4] else []) else (if k < 10997299155031 then if k == 10997299153167 then [0,1,5,9,7,4,6,3] else [] else if k == 10997299155031 then [0,1,3,6,5,9,7,4] else [])) else (if k < 10999414950454 then (if k < 10999414950204 then if k == 10997299155087 then [0,1,4,7,9,5,6,3] else [] else if k == 10999414950204 then [0,3,2,4,6,5,9,7] else []) else (if k < 10999414952124 then if k == 10999414950454 then [0,2,3,4,6,5,9,7] else [] else if k == 10999414952124 then [0,3,1,4,6,5,9,7] else []))) else (if k < 10999417079342 then (if k < 10999414956341 then (if k < 10999414956214 then if k == 10999414952501 then [0,1,3,4,6,5,9,7] else [] else if k == 10999414956214 then [0,2,1,4,6,5,9,7] else []) else (if k < 10999417079098 then if k == 10999414956341 then [0,1,2,4,6,5,9,7] else [] else if k == 10999417079098 then [0,2,4,6,1,7,9,5] else [])) else (if k < 10999417082411 then (if k < 10999417081978 then if k == 10999417079342 then [0,3,4,6,1,7,9,5] else [] else if k == 10999417081978 then [0,2,5,9,7,1,6,4] else []) else (if k < 10999417086062 then if k == 10999417082411 then [0,1,7,9,5,6,4,3] else [] else (if k < 10999417086251 then if k == 10999417086062 then [0,2,1,7,9,5,6,4] else [] else if k == 10999417086251 then [0,1,7,9,5,6,4,2] else [])))))) else (if k < 17665269211445 then (if k < 10999429859431 then (if k < 10999421345885 then (if k < 10999421339769 then (if k < 10999421339165 then if k == 10999421338809 then [0,1,4,6,2,7,9,5] else [] else if k == 10999421339165 then [0,3,4,6,2,7,9,5] else []) else (if k < 10999421340187 then if k == 10999421339769 then [0,1,5,9,7,2,6,4] else [] else if k == 10999421340187 then [0,2,7,9,5,6,4,3] else [])) else (if k < 10999429858471 then (if k < 10999421345947 then if k == 10999421345885 then [0,1,2,7,9,5,6,4] else [] else if k == 10999421345947 then [0,1,4,6,5,9,7,2] else []) else (if k < 10999429858583 then if k == 10999429858471 then [0,1,4,6,3,7,9,5] else [] else if k == 10999429858583 then [0,2,4,6,3,7,9,5] else []))) else (if k < 17665269205308 then (if k < 10999429861463 then (if k < 10999429859599 then if k == 10999429859431 then [0,1,5,9,7,3,6,4] else [] else if k == 10999429859599 then [0,2,4,6,5,9,7,3] else []) else (if k < 10999429861519 then if k == 10999429861463 then [0,1,3,7,9,5,6,4] else [] else if k == 10999429861519 then [0,1,4,6,5,9,7,3] else [])) else (if k < 17665269207228 then (if k < 17665269205558 then if k == 17665269205308 then [0,3,1,5,6,4,8,9] else [] else if k == 17665269205558 then [0,2,1,5,6,4,8,9] else []) else (if k < 17665269207605 then if k == 17665269207228 then [0,3,2,5,6,4,8,9] else [] else (if k < 17665269211318 then if k == 17665269207605 then [0,1,2,5,6,4,8,9] else [] else if k == 17665269211318 then [0,2,3,5,6,4,8,9] else []))))) else (if k < 17733988714030 then (if k < 17669530620469 then (if k < 17669530618422 then (if k < 17669530618172 then if k == 17665269211445 then [0,1,3,5,6,4,8,9] else [] else if k == 17669530618172 then [0,3,2,4,6,5,8,9] else []) else (if k < 17669530620092 then if k == 17669530618422 then [0,2,3,4,6,5,8,9] else [] else if k == 17669530620092 then [0,3,1,4,6,5,8,9] else [])) else (if k < 17669530624309 then (if k < 17669530624182 then if k == 17669530620469 then [0,1,3,4,6,5,8,9] else [] else if k == 17669530624182 then [0,2,1,4,6,5,8,9] else []) else (if k < 17733988713786 then if k == 17669530624309 then [0,1,2,4,6,5,8,9] else [] else if k == 17733988713786 then [0,2,4,8,9,1,6,5] else []))) else (if k < 17733988720939 then (if k < 17733988717099 then (if k < 17733988716666 then if k == 17733988714030 then [0,2,1,9,8,4,6,5] else [] else if k == 17733988716666 then [0,2,5,6,1,9,8,4] else []) else (if k < 17733988720750 then if k == 17733988717099 then [0,1,9,8,4,6,5,2] else [] else if k == 17733988720750 then [0,3,5,6,1,9,8,4] else [])) else (if k < 17738250126894 then (if k < 17738250126650 then if k == 17733988720939 then [0,1,9,8,4,6,5,3] else [] else if k == 17738250126650 then [0,2,4,6,1,9,8,5] else []) else (if k < 17738250129530 then if k == 17738250126894 then [0,3,4,6,1,9,8,5] else [] else (if k < 17738250129963 then if k == 17738250129530 then [0,2,5,8,9,1,6,4] else [] else if k == 17738250129963 then [0,1,9,8,5,6,4,3] else [])))))))) else (if k < 18700306220199 then (if k < 18692303294586 then (if k < 18146305771791 then (if k < 17875689145529 then (if k < 17871427733625 then (if k < 17871427732665 then (if k < 17738250133803 then if k == 17738250133614 then [0,2,1,9,8,5,6,4] else [] else if k == 17738250133803 then [0,1,9,8,5,6,4,2] else []) else (if k < 17871427733021 then if k == 17871427732665 then [0,1,4,8,9,2,6,5] else [] else if k == 17871427733021 then [0,1,2,9,8,4,6,5] else [])) else (if k < 17871427739741 then (if k < 17871427734043 then if k == 17871427733625 then [0,1,5,6,2,9,8,4] else [] else if k == 17871427734043 then [0,1,5,6,4,8,9,2] else []) else (if k < 17871427739803 then if k == 17871427739741 then [0,3,5,6,2,9,8,4] else [] else if k == 17871427739803 then [0,2,9,8,4,6,5,3] else []))) else (if k < 17875689152605 then (if k < 17875689146489 then (if k < 17875689145885 then if k == 17875689145529 then [0,1,4,6,2,9,8,5] else [] else if k == 17875689145885 then [0,3,4,6,2,9,8,5] else []) else (if k < 17875689146907 then if k == 17875689146489 then [0,1,5,8,9,2,6,4] else [] else if k == 17875689146907 then [0,2,9,8,5,6,4,3] else [])) else (if k < 18146305770663 then (if k < 17875689152667 then if k == 17875689152605 then [0,1,2,9,8,5,6,4] else [] else if k == 17875689152667 then [0,1,4,6,5,8,9,2] else []) else (if k < 18146305770775 then if k == 18146305770663 then [0,1,4,8,9,3,6,5] else [] else (if k < 18146305771623 then if k == 18146305770775 then [0,1,3,9,8,4,6,5] else [] else if k == 18146305771623 then [0,1,5,6,3,9,8,4] else []))))) else (if k < 18150567186575 then (if k < 18150567183639 then (if k < 18146305773711 then (if k < 18146305773655 then if k == 18146305771791 then [0,1,5,6,4,8,9,3] else [] else if k == 18146305773655 then [0,2,5,6,3,9,8,4] else []) else (if k < 18150567183527 then if k == 18146305773711 then [0,2,5,6,4,8,9,3] else [] else if k == 18150567183527 then [0,1,4,6,3,9,8,5] else [])) else (if k < 18150567184655 then (if k < 18150567184487 then if k == 18150567183639 then [0,2,4,6,3,9,8,5] else [] else if k == 18150567184487 then [0,1,5,8,9,3,6,4] else []) else (if k < 18150567186519 then if k == 18150567184655 then [0,2,4,6,5,8,9,3] else [] else if k == 18150567186519 then [0,1,3,9,8,5,6,4] else []))) else (if k < 18692034826805 then (if k < 18692034824758 then (if k < 18692034824508 then if k == 18150567186575 then [0,1,4,6,5,8,9,3] else [] else if k == 18692034824508 then [0,3,1,5,6,4,9,8] else []) else (if k < 18692034826428 then if k == 18692034824758 then [0,2,1,5,6,4,9,8] else [] else if k == 18692034826428 then [0,3,2,5,6,4,9,8] else [])) else (if k < 18692034830645 then (if k < 18692034830518 then if k == 18692034826805 then [0,1,2,5,6,4,9,8] else [] else if k == 18692034830518 then [0,2,3,5,6,4,9,8] else []) else (if k < 18692303291706 then if k == 18692034830645 then [0,1,3,5,6,4,9,8] else [] else (if k < 18692303291950 then if k == 18692303291706 then [0,2,4,9,8,1,6,5] else [] else if k == 18692303291950 then [0,2,1,8,9,4,6,5] else [])))))) else (if k < 18700291312182 then (if k < 18692840235101 then (if k < 18692840228025 then (if k < 18692303298670 then (if k < 18692303295019 then if k == 18692303294586 then [0,2,5,6,1,8,9,4] else [] else if k == 18692303295019 then [0,1,8,9,4,6,5,2] else []) else (if k < 18692303298859 then if k == 18692303298670 then [0,3,5,6,1,8,9,4] else [] else if k == 18692303298859 then [0,1,8,9,4,6,5,3] else [])) else (if k < 18692840228985 then (if k < 18692840228381 then if k == 18692840228025 then [0,1,4,9,8,2,6,5] else [] else if k == 18692840228381 then [0,1,2,8,9,4,6,5] else []) else (if k < 18692840229403 then if k == 18692840228985 then [0,1,5,6,2,8,9,4] else [] else if k == 18692840229403 then [0,1,5,6,4,9,8,2] else []))) else (if k < 18693914101863 then (if k < 18693914100903 then (if k < 18692840235163 then if k == 18692840235101 then [0,3,5,6,2,8,9,4] else [] else if k == 18692840235163 then [0,2,8,9,4,6,5,3] else []) else (if k < 18693914101015 then if k == 18693914100903 then [0,1,4,9,8,3,6,5] else [] else if k == 18693914101015 then [0,1,3,8,9,4,6,5] else [])) else (if k < 18693914103895 then (if k < 18693914102031 then if k == 18693914101863 then [0,1,5,6,3,8,9,4] else [] else if k == 18693914102031 then [0,1,5,6,4,9,8,3] else []) else (if k < 18693914103951 then if k == 18693914103895 then [0,2,5,6,3,8,9,4] else [] else (if k < 18700291311932 then if k == 18693914103951 then [0,2,5,6,4,9,8,3] else [] else if k == 18700291311932 then [0,3,1,5,8,9,4,6] else []))))) else (if k < 18700293444139 then (if k < 18700291318069 then (if k < 18700291314229 then (if k < 18700291313852 then if k == 18700291312182 then [0,2,1,5,8,9,4,6] else [] else if k == 18700291313852 then [0,3,1,4,9,8,5,6] else []) else (if k < 18700291317942 then if k == 18700291314229 then [0,1,2,5,8,9,4,6] else [] else if k == 18700291317942 then [0,2,1,4,9,8,5,6] else [])) else (if k < 18700293441070 then (if k < 18700293440826 then if k == 18700291318069 then [0,1,2,4,9,8,5,6] else [] else if k == 18700293440826 then [0,3,1,6,4,9,8,5] else []) else (if k < 18700293443706 then if k == 18700293441070 then [0,2,1,6,4,9,8,5] else [] else if k == 18700293443706 then [0,3,1,6,5,8,9,4] else []))) else (if k < 18700297700893 then (if k < 18700293447979 then (if k < 18700293447790 then if k == 18700293444139 then [0,1,6,4,9,8,5,2] else [] else if k == 18700293447790 then [0,2,1,6,5,8,9,4] else []) else (if k < 18700297700537 then if k == 18700293447979 then [0,1,6,4,9,8,5,3] else [] else if k == 18700297700537 then [0,3,2,6,4,9,8,5] else [])) else (if k < 18700297701915 then (if k < 18700297701497 then if k == 18700297700893 then [0,1,2,6,4,9,8,5] else [] else if k == 18700297701497 then [0,3,2,6,5,8,9,4] else []) else (if k < 18700297707613 then if k == 18700297701915 then [0,1,5,8,9,4,6,2] else [] else (if k < 18700297707675 then if k == 18700297707613 then [0,1,2,6,5,8,9,4] else [] else if k == 18700297707675 then [0,1,4,9,8,5,6,2] else []))))))) else (if k < 19795507978422 then (if k < 19791781372203 then (if k < 19791512899772 then (if k < 18700306223191 then (if k < 18700306221159 then (if k < 18700306220311 then if k == 18700306220199 then [0,2,3,6,4,9,8,5] else [] else if k == 18700306220311 then [0,1,3,6,4,9,8,5] else []) else (if k < 18700306221327 then if k == 18700306221159 then [0,2,3,6,5,8,9,4] else [] else if k == 18700306221327 then [0,1,5,8,9,4,6,3] else [])) else (if k < 19791512897852 then (if k < 18700306223247 then if k == 18700306223191 then [0,1,3,6,5,8,9,4] else [] else if k == 18700306223247 then [0,1,4,9,8,5,6,3] else []) else (if k < 19791512898102 then if k == 19791512897852 then [0,3,2,4,6,5,9,8] else [] else if k == 19791512898102 then [0,2,3,4,6,5,9,8] else []))) else (if k < 19791781365050 then (if k < 19791512903862 then (if k < 19791512900149 then if k == 19791512899772 then [0,3,1,4,6,5,9,8] else [] else if k == 19791512900149 then [0,1,3,4,6,5,9,8] else []) else (if k < 19791512903989 then if k == 19791512903862 then [0,2,1,4,6,5,9,8] else [] else if k == 19791512903989 then [0,1,2,4,6,5,9,8] else [])) else (if k < 19791781367930 then (if k < 19791781365294 then if k == 19791781365050 then [0,2,4,6,1,8,9,5] else [] else if k == 19791781365294 then [0,3,4,6,1,8,9,5] else []) else (if k < 19791781368363 then if k == 19791781367930 then [0,2,5,9,8,1,6,4] else [] else (if k < 19791781372014 then if k == 19791781368363 then [0,1,8,9,5,6,4,3] else [] else if k == 19791781372014 then [0,2,1,8,9,5,6,4] else []))))) else (if k < 19793392174359 then (if k < 19792318302747 then (if k < 19792318301725 then (if k < 19792318301369 then if k == 19791781372203 then [0,1,8,9,5,6,4,2] else [] else if k == 19792318301369 then [0,1,4,6,2,8,9,5] else []) else (if k < 19792318302329 then if k == 19792318301725 then [0,3,4,6,2,8,9,5] else [] else if k == 19792318302329 then [0,1,5,9,8,2,6,4] else [])) else (if k < 19792318308507 then (if k < 19792318308445 then if k == 19792318302747 then [0,2,8,9,5,6,4,3] else [] else if k == 19792318308445 then [0,1,2,8,9,5,6,4] else []) else (if k < 19793392174247 then if k == 19792318308507 then [0,1,4,6,5,9,8,2] else [] else if k == 19793392174247 then [0,1,4,6,3,8,9,5] else []))) else (if k < 19793392177295 then (if k < 19793392175375 then (if k < 19793392175207 then if k == 19793392174359 then [0,2,4,6,3,8,9,5] else [] else if k == 19793392175207 then [0,1,5,9,8,3,6,4] else []) else (if k < 19793392177239 then if k == 19793392175375 then [0,2,4,6,5,9,8,3] else [] else if k == 19793392177239 then [0,1,3,8,9,5,6,4] else [])) else (if k < 19795507972662 then (if k < 19795507972412 then if k == 19793392177295 then [0,1,4,6,5,9,8,3] else [] else if k == 19795507972412 then [0,3,1,5,9,8,4,6] else []) else (if k < 19795507974332 then if k == 19795507972662 then [0,2,1,5,9,8,4,6] else [] else (if k < 19795507974709 then if k == 19795507974332 then [0,3,1,4,8,9,5,6] else [] else if k == 19795507974709 then [0,1,2,5,9,8,4,6] else [])))))) else (if k < 19795522881807 then (if k < 19795514361017 then (if k < 19795510104186 then (if k < 19795510101306 then (if k < 19795507978549 then if k == 19795507978422 then [0,2,1,4,8,9,5,6] else [] else if k == 19795507978549 then [0,1,2,4,8,9,5,6] else []) else (if k < 19795510101550 then if k == 19795510101306 then [0,3,1,6,4,8,9,5] else [] else if k == 19795510101550 then [0,2,1,6,4,8,9,5] else [])) else (if k < 19795510108270 then (if k < 19795510104619 then if k == 19795510104186 then [0,3,1,6,5,9,8,4] else [] else if k == 19795510104619 then [0,1,6,4,8,9,5,2] else []) else (if k < 19795510108459 then if k == 19795510108270 then [0,2,1,6,5,9,8,4] else [] else if k == 19795510108459 then [0,1,6,4,8,9,5,3] else []))) else (if k < 19795514368093 then (if k < 19795514361977 then (if k < 19795514361373 then if k == 19795514361017 then [0,3,2,6,4,8,9,5] else [] else if k == 19795514361373 then [0,1,2,6,4,8,9,5] else []) else (if k < 19795514362395 then if k == 19795514361977 then [0,3,2,6,5,9,8,4] else [] else if k == 19795514362395 then [0,1,5,9,8,4,6,2] else [])) else (if k < 19795522880679 then (if k < 19795514368155 then if k == 19795514368093 then [0,1,2,6,5,9,8,4] else [] else if k == 19795514368155 then [0,1,4,8,9,5,6,2] else []) else (if k < 19795522880791 then if k == 19795522880679 then [0,2,3,6,4,8,9,5] else [] else (if k < 19795522881639 then if k == 19795522880791 then [0,1,3,6,4,8,9,5] else [] else if k == 19795522881639 then [0,2,3,6,5,9,8,4] else []))))) else (if k < 26465623640380 then (if k < 26461362227766 then (if k < 19795522883727 then (if k < 19795522883671 then if k == 19795522881807 then [0,1,5,9,8,4,6,3] else [] else if k == 19795522883671 then [0,1,3,6,5,9,8,4] else []) else (if k < 26461362227516 then if k == 19795522883727 then [0,1,4,8,9,5,6,3] else [] else if k == 26461362227516 then [0,3,1,5,6,4,8,9] else [])) else (if k < 26461362229813 then (if k < 26461362229436 then if k == 26461362227766 then [0,2,1,5,6,4,8,9] else [] else if k == 26461362229436 then [0,3,1,4,6,5,7,9] else []) else (if k < 26461362233526 then if k == 26461362229813 then [0,1,2,5,6,4,8,9] else [] else (if k < 26461362233653 then if k == 26461362233526 then [0,2,1,4,6,5,7,9] else [] else if k == 26461362233653 then [0,1,2,4,6,5,7,9] else [])))) else (if k < 26465623646390 then (if k < 26465623642300 then (if k < 26465623640630 then if k == 26465623640380 then [0,3,1,5,6,4,7,9] else [] else if k == 26465623640630 then [0,2,1,5,6,4,7,9] else []) else (if k < 26465623642677 then if k == 26465623642300 then [0,3,1,4,6,5,8,9] else [] else if k == 26465623642677 then [0,1,2,5,6,4,7,9] else [])) else (if k < 26530081735994 then (if k < 26465623646517 then if k == 26465623646390 then [0,2,1,4,6,5,8,9] else [] else if k == 26465623646517 then [0,1,2,4,6,5,8,9] else []) else (if k < 26530081736238 then if k == 26530081735994 then [0,2,4,8,9,1,6,5] else [] else (if k < 26530081738874 then if k == 26530081736238 then [0,2,1,9,8,4,6,5] else [] else if k == 26530081738874 then [0,2,5,6,1,9,8,4] else []))))))))) else (if k < 31525274736167478 then (if k < 27496386470187 then (if k < 27488127846966 then (if k < 26671782168697 then (if k < 26534343156011 then (if k < 26534343149102 then (if k < 26530081743147 then (if k < 26530081742958 then if k == 26530081739307 then [0,1,9,8,4,6,5,2] else [] else if k == 26530081742958 then [0,2,1,9,7,5,6,4] else []) else (if k < 26534343148858 then if k == 26530081743147 then [0,1,9,8,4,6,5,3] else [] else if k == 26534343148858 then [0,2,4,6,1,9,8,5] else [])) else (if k < 26534343152171 then (if k < 26534343151738 then if k == 26534343149102 then [0,2,1,9,7,4,6,5] else [] else if k == 26534343151738 then [0,2,5,8,9,1,6,4] else []) else (if k < 26534343155822 then if k == 26534343152171 then [0,1,9,8,5,6,4,3] else [] else if k == 26534343155822 then [0,2,1,9,8,5,6,4] else []))) else (if k < 26667520756251 then (if k < 26667520755229 then (if k < 26667520754873 then if k == 26534343156011 then [0,1,9,8,5,6,4,2] else [] else if k == 26667520754873 then [0,1,4,8,9,2,6,5] else []) else (if k < 26667520755833 then if k == 26667520755229 then [0,1,2,9,8,4,6,5] else [] else if k == 26667520755833 then [0,1,5,6,2,9,8,4] else [])) else (if k < 26667520762011 then (if k < 26667520761949 then if k == 26667520756251 then [0,1,5,6,4,8,9,2] else [] else if k == 26667520761949 then [0,1,2,9,7,5,6,4] else []) else (if k < 26671782167737 then if k == 26667520762011 then [0,1,4,8,9,7,5,3] else [] else (if k < 26671782168093 then if k == 26671782167737 then [0,1,4,6,2,9,8,5] else [] else if k == 26671782168093 then [0,1,2,9,7,4,6,5] else []))))) else (if k < 26942398795863 then (if k < 26942398792871 then (if k < 26671782174813 then (if k < 26671782169115 then if k == 26671782168697 then [0,1,5,8,9,2,6,4] else [] else if k == 26671782169115 then [0,1,5,8,9,7,4,3] else []) else (if k < 26671782174875 then if k == 26671782174813 then [0,1,2,9,8,5,6,4] else [] else if k == 26671782174875 then [0,1,4,6,5,8,9,2] else [])) else (if k < 26942398793831 then (if k < 26942398792983 then if k == 26942398792871 then [0,1,4,8,9,3,6,5] else [] else if k == 26942398792983 then [0,1,2,4,8,9,7,5] else []) else (if k < 26942398793999 then if k == 26942398793831 then [0,1,5,6,3,9,8,4] else [] else if k == 26942398793999 then [0,1,5,6,4,8,9,3] else []))) else (if k < 26946660206695 then (if k < 26946660205735 then (if k < 26942398795919 then if k == 26942398795863 then [0,1,2,5,7,9,8,4] else [] else if k == 26942398795919 then [0,1,4,8,9,7,5,2] else []) else (if k < 26946660205847 then if k == 26946660205735 then [0,1,4,6,3,9,8,5] else [] else if k == 26946660205847 then [0,1,2,4,7,9,8,5] else [])) else (if k < 26946660208727 then (if k < 26946660206863 then if k == 26946660206695 then [0,1,5,8,9,3,6,4] else [] else if k == 26946660206863 then [0,1,5,8,9,7,4,2] else []) else (if k < 26946660208783 then if k == 26946660208727 then [0,1,2,5,8,9,7,4] else [] else (if k < 27488127846716 then if k == 26946660208783 then [0,1,4,6,5,8,9,3] else [] else if k == 27488127846716 then [0,3,1,5,6,4,9,8] else [])))))) else (if k < 27490007123111 then (if k < 27488396317227 then (if k < 27488127852853 then (if k < 27488127849013 then (if k < 27488127848636 then if k == 27488127846966 then [0,2,1,5,6,4,9,8] else [] else if k == 27488127848636 then [0,3,1,2,5,7,9,8] else []) else (if k < 27488127852726 then if k == 27488127849013 then [0,1,2,5,6,4,9,8] else [] else if k == 27488127852726 then [0,2,1,3,5,7,9,8] else [])) else (if k < 27488396314158 then (if k < 27488396313914 then if k == 27488127852853 then [0,1,2,3,5,7,9,8] else [] else if k == 27488396313914 then [0,2,3,1,8,9,7,5] else []) else (if k < 27488396316794 then if k == 27488396314158 then [0,2,1,8,9,4,6,5] else [] else if k == 27488396316794 then [0,2,5,6,1,8,9,4] else []))) else (if k < 27488933250589 then (if k < 27488396321067 then (if k < 27488396320878 then if k == 27488396317227 then [0,1,8,9,4,6,5,2] else [] else if k == 27488396320878 then [0,2,1,8,9,7,5,3] else []) else (if k < 27488933250233 then if k == 27488396321067 then [0,1,8,9,4,6,5,3] else [] else if k == 27488933250233 then [0,1,3,2,8,9,7,5] else [])) else (if k < 27488933251611 then (if k < 27488933251193 then if k == 27488933250589 then [0,1,2,8,9,4,6,5] else [] else if k == 27488933251193 then [0,1,5,6,2,8,9,4] else []) else (if k < 27488933257309 then if k == 27488933251611 then [0,1,5,6,4,9,8,2] else [] else (if k < 27488933257371 then if k == 27488933257309 then [0,1,2,8,9,7,5,3] else [] else if k == 27488933257371 then [0,1,3,5,7,9,8,2] else []))))) else (if k < 27496384336060 then (if k < 27490007126103 then (if k < 27490007124071 then (if k < 27490007123223 then if k == 27490007123111 then [0,1,2,3,8,9,7,5] else [] else if k == 27490007123223 then [0,1,3,8,9,4,6,5] else []) else (if k < 27490007124239 then if k == 27490007124071 then [0,1,5,6,3,8,9,4] else [] else if k == 27490007124239 then [0,1,5,6,4,9,8,3] else [])) else (if k < 27496384334140 then (if k < 27490007126159 then if k == 27490007126103 then [0,1,3,8,9,7,5,2] else [] else if k == 27490007126159 then [0,1,2,5,7,9,8,3] else []) else (if k < 27496384334390 then if k == 27496384334140 then [0,3,1,5,8,9,4,6] else [] else if k == 27496384334390 then [0,2,1,5,8,9,4,6] else []))) else (if k < 27496386463034 then (if k < 27496384340150 then (if k < 27496384336437 then if k == 27496384336060 then [0,3,1,2,5,8,9,7] else [] else if k == 27496384336437 then [0,1,2,5,8,9,4,6] else []) else (if k < 27496384340277 then if k == 27496384340150 then [0,2,1,3,5,8,9,7] else [] else if k == 27496384340277 then [0,1,2,3,5,8,9,7] else [])) else (if k < 27496386465914 then (if k < 27496386463278 then if k == 27496386463034 then [0,2,3,1,7,9,8,5] else [] else if k == 27496386463278 then [0,2,1,6,4,9,8,5] else []) else (if k < 27496386466347 then if k == 27496386465914 then [0,2,5,8,9,7,1,3] else [] else (if k < 27496386469998 then if k == 27496386466347 then [0,1,6,4,9,8,5,2] else [] else if k == 27496386469998 then [0,2,1,6,5,8,9,4] else []))))))) else (if k < 28589485197583 then (if k < 28587605926070 then (if k < 27496399242519 then (if k < 27496390724123 then (if k < 27496390723101 then (if k < 27496390722745 then if k == 27496386470187 then [0,1,6,4,9,8,5,3] else [] else if k == 27496390722745 then [0,1,3,2,7,9,8,5] else []) else (if k < 27496390723705 then if k == 27496390723101 then [0,1,2,6,4,9,8,5] else [] else if k == 27496390723705 then [0,1,5,8,9,7,2,3] else [])) else (if k < 27496390729883 then (if k < 27496390729821 then if k == 27496390724123 then [0,1,5,8,9,4,6,2] else [] else if k == 27496390729821 then [0,1,2,6,5,8,9,4] else []) else (if k < 27496399242407 then if k == 27496390729883 then [0,1,3,5,8,9,7,2] else [] else if k == 27496399242407 then [0,1,2,3,7,9,8,5] else []))) else (if k < 27496399245455 then (if k < 27496399243535 then (if k < 27496399243367 then if k == 27496399242519 then [0,1,3,6,4,9,8,5] else [] else if k == 27496399243367 then [0,1,5,8,9,7,3,2] else []) else (if k < 27496399245399 then if k == 27496399243535 then [0,1,5,8,9,4,6,3] else [] else if k == 27496399245399 then [0,1,3,6,5,8,9,4] else [])) else (if k < 28587605920310 then (if k < 28587605920060 then if k == 27496399245455 then [0,1,2,5,8,9,7,3] else [] else if k == 28587605920060 then [0,3,1,2,4,7,9,8] else []) else (if k < 28587605921980 then if k == 28587605920310 then [0,2,1,3,4,7,9,8] else [] else (if k < 28587605922357 then if k == 28587605921980 then [0,3,1,4,6,5,9,8] else [] else if k == 28587605922357 then [0,1,2,3,4,7,9,8] else []))))) else (if k < 28588411323577 then (if k < 28587874390138 then (if k < 28587874387258 then (if k < 28587605926197 then if k == 28587605926070 then [0,2,1,4,6,5,9,8] else [] else if k == 28587605926197 then [0,1,2,4,6,5,9,8] else []) else (if k < 28587874387502 then if k == 28587874387258 then [0,2,4,6,1,8,9,5] else [] else if k == 28587874387502 then [0,2,1,8,9,7,4,3] else [])) else (if k < 28587874394222 then (if k < 28587874390571 then if k == 28587874390138 then [0,2,3,1,8,9,7,4] else [] else if k == 28587874390571 then [0,1,8,9,5,6,4,3] else []) else (if k < 28587874394411 then if k == 28587874394222 then [0,2,1,8,9,5,6,4] else [] else if k == 28587874394411 then [0,1,8,9,5,6,4,2] else []))) else (if k < 28588411330653 then (if k < 28588411324537 then (if k < 28588411323933 then if k == 28588411323577 then [0,1,4,6,2,8,9,5] else [] else if k == 28588411323933 then [0,1,2,8,9,7,4,3] else []) else (if k < 28588411324955 then if k == 28588411324537 then [0,1,3,2,8,9,7,4] else [] else if k == 28588411324955 then [0,1,3,4,7,9,8,2] else [])) else (if k < 28589485196455 then (if k < 28588411330715 then if k == 28588411330653 then [0,1,2,8,9,5,6,4] else [] else if k == 28588411330715 then [0,1,4,6,5,9,8,2] else []) else (if k < 28589485196567 then if k == 28589485196455 then [0,1,4,6,3,8,9,5] else [] else (if k < 28589485197415 then if k == 28589485196567 then [0,1,3,8,9,7,4,2] else [] else if k == 28589485197415 then [0,1,2,3,8,9,7,4] else [])))))) else (if k < 28591607384185 then (if k < 28591601000757 then (if k < 28591600994870 then (if k < 28589485199503 then (if k < 28589485199447 then if k == 28589485197583 then [0,1,2,4,7,9,8,3] else [] else if k == 28589485199447 then [0,1,3,8,9,5,6,4] else []) else (if k < 28591600994620 then if k == 28589485199503 then [0,1,4,6,5,9,8,3] else [] else if k == 28591600994620 then [0,3,1,2,4,8,9,7] else [])) else (if k < 28591600996917 then (if k < 28591600996540 then if k == 28591600994870 then [0,2,1,3,4,8,9,7] else [] else if k == 28591600996540 then [0,3,1,4,8,9,5,6] else []) else (if k < 28591601000630 then if k == 28591600996917 then [0,1,2,3,4,8,9,7] else [] else if k == 28591601000630 then [0,2,1,4,8,9,5,6] else []))) else (if k < 28591603126827 then (if k < 28591603123758 then (if k < 28591603123514 then if k == 28591601000757 then [0,1,2,4,8,9,5,6] else [] else if k == 28591603123514 then [0,2,4,8,9,7,1,3] else []) else (if k < 28591603126394 then if k == 28591603123758 then [0,2,1,6,4,8,9,5] else [] else if k == 28591603126394 then [0,2,3,1,7,9,8,4] else [])) else (if k < 28591603130667 then (if k < 28591603130478 then if k == 28591603126827 then [0,1,6,4,8,9,5,2] else [] else if k == 28591603130478 then [0,2,1,6,5,9,8,4] else []) else (if k < 28591607383225 then if k == 28591603130667 then [0,1,6,4,8,9,5,3] else [] else (if k < 28591607383581 then if k == 28591607383225 then [0,1,4,8,9,7,2,3] else [] else if k == 28591607383581 then [0,1,2,6,4,8,9,5] else []))))) else (if k < 28591615905879 then (if k < 28591615902887 then (if k < 28591607390301 then (if k < 28591607384603 then if k == 28591607384185 then [0,1,3,2,7,9,8,4] else [] else if k == 28591607384603 then [0,1,3,4,8,9,7,2] else []) else (if k < 28591607390363 then if k == 28591607390301 then [0,1,2,6,5,9,8,4] else [] else if k == 28591607390363 then [0,1,4,8,9,5,6,2] else [])) else (if k < 28591615903847 then (if k < 28591615902999 then if k == 28591615902887 then [0,1,4,8,9,7,3,2] else [] else if k == 28591615902999 then [0,1,3,6,4,8,9,5] else []) else (if k < 28591615904015 then if k == 28591615903847 then [0,1,2,3,7,9,8,4] else [] else if k == 28591615904015 then [0,1,2,4,8,9,7,3] else []))) else (if k < 31525270474756284 then (if k < 31525270474754364 then (if k < 28591615905935 then if k == 28591615905879 then [0,1,3,6,5,9,8,4] else [] else if k == 28591615905935 then [0,1,4,8,9,5,6,3] else []) else (if k < 31525270474754614 then if k == 31525270474754364 then [0,3,1,2,4,8,10,9] else [] else if k == 31525270474754614 then [0,2,1,3,4,8,10,9] else [])) else (if k < 31525270474760374 then (if k < 31525270474756661 then if k == 31525270474756284 then [0,3,1,2,5,7,10,9] else [] else if k == 31525270474756661 then [0,1,2,3,4,8,10,9] else []) else (if k < 31525270474760501 then if k == 31525270474760374 then [0,2,1,3,5,7,10,9] else [] else (if k < 31525274736167228 then if k == 31525270474760501 then [0,1,2,3,5,7,10,9] else [] else if k == 31525274736167228 then [0,3,1,2,4,7,10,9] else [])))))))) else (if k < 31526305496863285 then (if k < 31525751511322767 then (if k < 31525476633281721 then (if k < 31525339194266155 then (if k < 31525274736173365 then (if k < 31525274736169525 then (if k < 31525274736169148 then if k == 31525274736167478 then [0,2,1,3,4,7,10,9] else [] else if k == 31525274736169148 then [0,3,1,2,5,8,10,9] else []) else (if k < 31525274736173238 then if k == 31525274736169525 then [0,1,2,3,4,7,10,9] else [] else if k == 31525274736173238 then [0,2,1,3,5,8,10,9] else [])) else (if k < 31525339194263086 then (if k < 31525339194262842 then if k == 31525274736173365 then [0,1,2,3,5,8,10,9] else [] else if k == 31525339194262842 then [0,2,3,1,9,10,7,5] else []) else (if k < 31525339194265722 then if k == 31525339194263086 then [0,2,1,9,10,8,4,3] else [] else if k == 31525339194265722 then [0,2,3,1,9,10,8,4] else []))) else (if k < 31525343455675950 then (if k < 31525339194269995 then (if k < 31525339194269806 then if k == 31525339194266155 then [0,1,9,10,8,4,3,2] else [] else if k == 31525339194269806 then [0,2,1,9,10,7,5,3] else []) else (if k < 31525343455675706 then if k == 31525339194269995 then [0,1,9,10,8,4,2,3] else [] else if k == 31525343455675706 then [0,2,3,1,9,10,8,5] else [])) else (if k < 31525343455679019 then (if k < 31525343455678586 then if k == 31525343455675950 then [0,2,1,9,10,7,4,3] else [] else if k == 31525343455678586 then [0,2,3,1,9,10,7,4] else []) else (if k < 31525343455682670 then if k == 31525343455679019 then [0,1,9,10,8,5,2,3] else [] else (if k < 31525343455682859 then if k == 31525343455682670 then [0,2,1,9,10,8,5,3] else [] else if k == 31525343455682859 then [0,1,9,10,8,5,3,2] else []))))) else (if k < 31525480894695545 then (if k < 31525476633288797 then (if k < 31525476633282681 then (if k < 31525476633282077 then if k == 31525476633281721 then [0,1,3,2,9,10,7,5] else [] else if k == 31525476633282077 then [0,1,2,9,10,8,4,3] else []) else (if k < 31525476633283099 then if k == 31525476633282681 then [0,1,3,2,9,10,8,4] else [] else if k == 31525476633283099 then [0,1,3,4,8,10,9,2] else [])) else (if k < 31525480894694585 then (if k < 31525476633288859 then if k == 31525476633288797 then [0,1,2,9,10,7,5,3] else [] else if k == 31525476633288859 then [0,1,3,5,7,10,9,2] else []) else (if k < 31525480894694941 then if k == 31525480894694585 then [0,1,3,2,9,10,8,5] else [] else if k == 31525480894694941 then [0,1,2,9,10,7,4,3] else []))) else (if k < 31525751511319719 then (if k < 31525480894701661 then (if k < 31525480894695963 then if k == 31525480894695545 then [0,1,3,2,9,10,7,4] else [] else if k == 31525480894695963 then [0,1,3,4,7,10,9,2] else []) else (if k < 31525480894701723 then if k == 31525480894701661 then [0,1,2,9,10,8,5,3] else [] else if k == 31525480894701723 then [0,1,3,5,8,10,9,2] else [])) else (if k < 31525751511320679 then (if k < 31525751511319831 then if k == 31525751511319719 then [0,1,2,3,9,10,7,5] else [] else if k == 31525751511319831 then [0,1,2,4,8,10,7,5] else []) else (if k < 31525751511320847 then if k == 31525751511320679 then [0,1,2,3,9,10,8,4] else [] else (if k < 31525751511322711 then if k == 31525751511320847 then [0,1,2,4,8,10,9,3] else [] else if k == 31525751511322711 then [0,1,2,5,7,10,8,4] else [])))))) else (if k < 31526297508847726 then (if k < 31526297240373814 then (if k < 31525755772733711 then (if k < 31525755772732695 then (if k < 31525755772732583 then if k == 31525751511322767 then [0,1,2,5,7,10,9,3] else [] else if k == 31525755772732583 then [0,1,2,3,9,10,8,5] else []) else (if k < 31525755772733543 then if k == 31525755772732695 then [0,1,2,4,7,10,8,5] else [] else if k == 31525755772733543 then [0,1,2,3,9,10,7,4] else [])) else (if k < 31525755772735631 then (if k < 31525755772735575 then if k == 31525755772733711 then [0,1,2,4,7,10,9,3] else [] else if k == 31525755772735575 then [0,1,2,5,8,10,7,4] else []) else (if k < 31526297240373564 then if k == 31525755772735631 then [0,1,2,5,8,10,9,3] else [] else if k == 31526297240373564 then [0,3,1,2,4,9,10,8] else []))) else (if k < 31526297240379701 then (if k < 31526297240375861 then (if k < 31526297240375484 then if k == 31526297240373814 then [0,2,1,3,4,9,10,8] else [] else if k == 31526297240375484 then [0,3,1,2,5,7,10,8] else []) else (if k < 31526297240379574 then if k == 31526297240375861 then [0,1,2,3,4,9,10,8] else [] else if k == 31526297240379574 then [0,2,1,3,5,7,10,8] else [])) else (if k < 31526297508841006 then (if k < 31526297508840762 then if k == 31526297240379701 then [0,1,2,3,5,7,10,8] else [] else if k == 31526297508840762 then [0,2,3,1,8,10,7,5] else []) else (if k < 31526297508843642 then if k == 31526297508841006 then [0,2,1,8,10,9,4,3] else [] else (if k < 31526297508844075 then if k == 31526297508843642 then [0,2,3,1,8,10,9,4] else [] else if k == 31526297508844075 then [0,1,8,10,9,4,3,2] else []))))) else (if k < 31526299119649959 then (if k < 31526298045778041 then (if k < 31526298045777081 then (if k < 31526297508847915 then if k == 31526297508847726 then [0,2,1,8,10,7,5,3] else [] else if k == 31526297508847915 then [0,1,8,10,9,4,2,3] else []) else (if k < 31526298045777437 then if k == 31526298045777081 then [0,1,3,2,8,10,7,5] else [] else if k == 31526298045777437 then [0,1,2,8,10,9,4,3] else [])) else (if k < 31526298045784157 then (if k < 31526298045778459 then if k == 31526298045778041 then [0,1,3,2,8,10,9,4] else [] else if k == 31526298045778459 then [0,1,3,4,9,10,8,2] else []) else (if k < 31526298045784219 then if k == 31526298045784157 then [0,1,2,8,10,7,5,3] else [] else if k == 31526298045784219 then [0,1,3,5,7,10,8,2] else []))) else (if k < 31526299119652951 then (if k < 31526299119650919 then (if k < 31526299119650071 then if k == 31526299119649959 then [0,1,2,3,8,10,7,5] else [] else if k == 31526299119650071 then [0,1,2,4,9,10,7,5] else []) else (if k < 31526299119651087 then if k == 31526299119650919 then [0,1,2,3,8,10,9,4] else [] else if k == 31526299119651087 then [0,1,2,4,9,10,8,3] else [])) else (if k < 31526305496860988 then (if k < 31526299119653007 then if k == 31526299119652951 then [0,1,2,5,7,10,9,4] else [] else if k == 31526299119653007 then [0,1,2,5,7,10,8,3] else []) else (if k < 31526305496861238 then if k == 31526305496860988 then [0,3,1,2,4,9,10,7] else [] else (if k < 31526305496862908 then if k == 31526305496861238 then [0,2,1,3,4,9,10,7] else [] else if k == 31526305496862908 then [0,3,1,2,5,8,10,7] else []))))))) else (if k < 31527397523850781 then (if k < 31526305511770215 then (if k < 31526305498997035 then (if k < 31526305498990126 then (if k < 31526305496867125 then (if k < 31526305496866998 then if k == 31526305496863285 then [0,1,2,3,4,9,10,7] else [] else if k == 31526305496866998 then [0,2,1,3,5,8,10,7] else []) else (if k < 31526305498989882 then if k == 31526305496867125 then [0,1,2,3,5,8,10,7] else [] else if k == 31526305498989882 then [0,2,3,1,7,10,8,5] else [])) else (if k < 31526305498993195 then (if k < 31526305498992762 then if k == 31526305498990126 then [0,2,1,7,10,9,4,3] else [] else if k == 31526305498992762 then [0,2,3,1,7,10,9,4] else []) else (if k < 31526305498996846 then if k == 31526305498993195 then [0,1,7,10,8,5,2,3] else [] else if k == 31526305498996846 then [0,2,1,7,10,8,5,3] else []))) else (if k < 31526305503250971 then (if k < 31526305503249949 then (if k < 31526305503249593 then if k == 31526305498997035 then [0,1,7,10,8,5,3,2] else [] else if k == 31526305503249593 then [0,1,3,2,7,10,8,5] else []) else (if k < 31526305503250553 then if k == 31526305503249949 then [0,1,2,7,10,9,4,3] else [] else if k == 31526305503250553 then [0,1,3,2,7,10,9,4] else [])) else (if k < 31526305503256731 then (if k < 31526305503256669 then if k == 31526305503250971 then [0,1,3,4,9,10,7,2] else [] else if k == 31526305503256669 then [0,1,2,7,10,8,5,3] else []) else (if k < 31526305511769255 then if k == 31526305503256731 then [0,1,3,5,8,10,7,2] else [] else (if k < 31526305511769367 then if k == 31526305511769255 then [0,1,2,3,7,10,8,5] else [] else if k == 31526305511769367 then [0,1,2,4,9,10,8,5] else []))))) else (if k < 31527396718452918 then (if k < 31527396718446908 then (if k < 31526305511772247 then (if k < 31526305511770383 then if k == 31526305511770215 then [0,1,2,3,7,10,9,4] else [] else if k == 31526305511770383 then [0,1,2,4,9,10,7,3] else []) else (if k < 31526305511772303 then if k == 31526305511772247 then [0,1,2,5,8,10,9,4] else [] else if k == 31526305511772303 then [0,1,2,5,8,10,7,3] else [])) else (if k < 31527396718448828 then (if k < 31527396718447158 then if k == 31527396718446908 then [0,3,1,2,4,7,10,8] else [] else if k == 31527396718447158 then [0,2,1,3,4,7,10,8] else []) else (if k < 31527396718449205 then if k == 31527396718448828 then [0,3,1,2,5,9,10,8] else [] else if k == 31527396718449205 then [0,1,2,3,4,7,10,8] else []))) else (if k < 31527396986916986 then (if k < 31527396986914106 then (if k < 31527396718453045 then if k == 31527396718452918 then [0,2,1,3,5,9,10,8] else [] else if k == 31527396718453045 then [0,1,2,3,5,9,10,8] else []) else (if k < 31527396986914350 then if k == 31527396986914106 then [0,2,3,1,8,10,9,5] else [] else if k == 31527396986914350 then [0,2,1,8,10,7,4,3] else [])) else (if k < 31527396986921070 then (if k < 31527396986917419 then if k == 31527396986916986 then [0,2,3,1,8,10,7,4] else [] else if k == 31527396986917419 then [0,1,8,10,9,5,2,3] else []) else (if k < 31527396986921259 then if k == 31527396986921070 then [0,2,1,8,10,9,5,3] else [] else (if k < 31527397523850425 then if k == 31527396986921259 then [0,1,8,10,9,5,3,2] else [] else if k == 31527397523850425 then [0,1,3,2,8,10,9,5] else [])))))) else (if k < 31527400715650362 then (if k < 31527398597724431 then (if k < 31527397523857563 then (if k < 31527397523851803 then (if k < 31527397523851385 then if k == 31527397523850781 then [0,1,2,8,10,7,4,3] else [] else if k == 31527397523851385 then [0,1,3,2,8,10,7,4] else []) else (if k < 31527397523857501 then if k == 31527397523851803 then [0,1,3,4,7,10,8,2] else [] else if k == 31527397523857501 then [0,1,2,8,10,9,5,3] else [])) else (if k < 31527398597723415 then (if k < 31527398597723303 then if k == 31527397523857563 then [0,1,3,5,9,10,8,2] else [] else if k == 31527398597723303 then [0,1,2,3,8,10,9,5] else []) else (if k < 31527398597724263 then if k == 31527398597723415 then [0,1,2,4,7,10,9,5] else [] else if k == 31527398597724263 then [0,1,2,3,8,10,7,4] else []))) else (if k < 31527400713521718 then (if k < 31527398597726351 then (if k < 31527398597726295 then if k == 31527398597724431 then [0,1,2,4,7,10,8,3] else [] else if k == 31527398597726295 then [0,1,2,5,9,10,7,4] else []) else (if k < 31527400713521468 then if k == 31527398597726351 then [0,1,2,5,9,10,8,3] else [] else if k == 31527400713521468 then [0,3,1,2,4,8,10,7] else [])) else (if k < 31527400713523765 then (if k < 31527400713523388 then if k == 31527400713521718 then [0,2,1,3,4,8,10,7] else [] else if k == 31527400713523388 then [0,3,1,2,5,9,10,7] else []) else (if k < 31527400713527478 then if k == 31527400713523765 then [0,1,2,3,4,8,10,7] else [] else (if k < 31527400713527605 then if k == 31527400713527478 then [0,2,1,3,5,9,10,7] else [] else if k == 31527400713527605 then [0,1,2,3,5,9,10,7] else []))))) else (if k < 31527400719911451 then (if k < 31527400715657326 then (if k < 31527400715653242 then (if k < 31527400715650606 then if k == 31527400715650362 then [0,2,3,1,7,10,9,5] else [] else if k == 31527400715650606 then [0,2,1,7,10,8,4,3] else []) else (if k < 31527400715653675 then if k == 31527400715653242 then [0,2,3,1,7,10,8,4] else [] else if k == 31527400715653675 then [0,1,7,10,8,4,3,2] else [])) else (if k < 31527400719910073 then (if k < 31527400715657515 then if k == 31527400715657326 then [0,2,1,7,10,9,5,3] else [] else if k == 31527400715657515 then [0,1,7,10,8,4,2,3] else []) else (if k < 31527400719910429 then if k == 31527400719910073 then [0,1,3,2,7,10,9,5] else [] else (if k < 31527400719911033 then if k == 31527400719910429 then [0,1,2,7,10,8,4,3] else [] else if k == 31527400719911033 then [0,1,3,2,7,10,8,4] else [])))) else (if k < 31527400728429847 then (if k < 31527400719917211 then (if k < 31527400719917149 then if k == 31527400719911451 then [0,1,3,4,8,10,7,2] else [] else if k == 31527400719917149 then [0,1,2,7,10,9,5,3] else []) else (if k < 31527400728429735 then if k == 31527400719917211 then [0,1,3,5,9,10,7,2] else [] else if k == 31527400728429735 then [0,1,2,3,7,10,9,5] else [])) else (if k < 31527400728430863 then (if k < 31527400728430695 then if k == 31527400728429847 then [0,1,2,4,8,10,9,5] else [] else if k == 31527400728430695 then [0,1,2,3,7,10,8,4] else []) else (if k < 31527400728432727 then if k == 31527400728430863 then [0,1,2,4,8,10,7,3] else [] else (if k < 31527400728432783 then if k == 31527400728432727 then [0,1,2,5,9,10,8,4] else [] else if k == 31527400728432783 then [0,1,2,5,9,10,7,3] else [])))))))))))

private def rowCode (rows : List (List Nat)) : Nat :=
  rows.zipIdx.foldl (fun sofar q =>
    q.1.foldl (fun code u =>
      if u < q.2 then code + (1 <<< (q.2 * (q.2-1) / 2 + u)) else code) sofar) 0

def clean (p : Prefix) : Bool :=
  !smallCycle (edge p.rows) (cycleHint (rowCode p.rows))

def layer : Nat → List Prefix
  | 0 => [⟨[],[]⟩]
  | n+1 => ((layer n).flatMap next).filter clean

/-- An ordering in which at most three previously seen vertices are allowed
to have later neighbors. The degree test in next enforces minimum degree
three on forgetting. Every edge introduced by the ordering is an edge of
the host relation. -/
inductive BuildsIn (host : Nat → Nat → Bool) : Nat → Prefix → Prop
  | empty : BuildsIn host 0 ⟨[],[]⟩
  | add {n : Nat} {p q : Prefix} : BuildsIn host n p → q ∈ next p →
      (∀ a b, edge q.rows a b = true → host a b = true) → BuildsIn host (n+1) q

private theorem monotoneCycle {a b : Nat → Nat → Bool} {xs : List Nat}
    (inc : ∀ x y, a x y = true → b x y = true)
    (h : smallCycle a xs = true) : smallCycle b xs = true := by
  unfold smallCycle at *
  simp only [Bool.and_eq_true] at *
  refine ⟨h.1, List.all_eq_true.mpr ?_⟩
  intro e he
  exact inc e.1 e.2 (List.all_eq_true.mp h.2 e he)

private theorem inLayer {host : Nat → Nat → Bool}
    (noCycle : ∀ xs, smallCycle host xs ≠ true) {n p}
    (history : BuildsIn host n p) : p ∈ layer n := by
  induction history with
  | empty => simp [layer]
  | @add n p q prior legal inc ih =>
    apply List.mem_filter.mpr
    refine ⟨List.mem_flatMap.mpr ⟨p,ih,legal⟩, ?_⟩
    unfold clean
    rw [Bool.not_eq_true', Bool.eq_false_iff]
    intro found
    exact noCycle _ (monotoneCycle inc found)

set_option maxRecDepth 20000
set_option linter.unusedSimpArgs false
private def p0 : Prefix := ⟨[],[]⟩
private def p1 : Prefix := ⟨[[]],[0]⟩
private def p2 : Prefix := ⟨[[],[]],[0,1]⟩
private def p3 : Prefix := ⟨[[1],[0]],[0,1]⟩
private def p4 : Prefix := ⟨[[],[],[]],[0,1,2]⟩
private def p5 : Prefix := ⟨[[],[2],[1]],[0,1,2]⟩
private def p6 : Prefix := ⟨[[2],[],[0]],[0,1,2]⟩
private def p7 : Prefix := ⟨[[2],[2],[0,1]],[0,1,2]⟩
private def p8 : Prefix := ⟨[[1],[0],[]],[0,1,2]⟩
private def p9 : Prefix := ⟨[[1],[2,0],[1]],[0,1,2]⟩
private def p10 : Prefix := ⟨[[2,1],[0],[0]],[0,1,2]⟩
private def p11 : Prefix := ⟨[[2,1],[2,0],[0,1]],[0,1,2]⟩
private def p12 : Prefix := ⟨[[3],[3],[3],[0,1,2]],[0,1,2]⟩
private def p13 : Prefix := ⟨[[3],[3,2],[3,1],[0,1,2]],[0,1,2]⟩
private def p14 : Prefix := ⟨[[3,2],[3],[3,0],[0,1,2]],[0,1,2]⟩
private def p15 : Prefix := ⟨[[2],[2],[3,0,1],[2]],[0,1,3]⟩
private def p16 : Prefix := ⟨[[2],[3,2],[3,0,1],[1,2]],[0,1,3]⟩
private def p17 : Prefix := ⟨[[3,2],[2],[3,0,1],[0,2]],[0,1,3]⟩
private def p18 : Prefix := ⟨[[3,1],[3,0],[3],[0,1,2]],[0,1,2]⟩
private def p19 : Prefix := ⟨[[1],[3,2,0],[1],[1]],[0,2,3]⟩
private def p20 : Prefix := ⟨[[1],[3,2,0],[3,1],[1,2]],[0,2,3]⟩
private def p21 : Prefix := ⟨[[3,1],[3,2,0],[1],[0,1]],[0,2,3]⟩
private def p22 : Prefix := ⟨[[3,2,1],[0],[0],[0]],[1,2,3]⟩
private def p23 : Prefix := ⟨[[3,2,1],[0],[3,0],[0,2]],[1,2,3]⟩
private def p24 : Prefix := ⟨[[3,2,1],[3,0],[0],[0,1]],[1,2,3]⟩
private def p25 : Prefix := ⟨[[2,1],[2,0],[3,0,1],[2]],[0,1,3]⟩
private def p26 : Prefix := ⟨[[2,1],[3,2,0],[0,1],[1]],[0,2,3]⟩
private def p27 : Prefix := ⟨[[3,2,1],[2,0],[0,1],[0]],[1,2,3]⟩
private def p28 : Prefix := ⟨[[3],[3,2],[4,3,1],[0,1,2],[2]],[0,1,4]⟩
private def p29 : Prefix := ⟨[[3],[4,3,2],[3,1],[0,1,2],[1]],[0,2,4]⟩
private def p30 : Prefix := ⟨[[3,2],[3],[4,3,0],[0,1,2],[2]],[0,1,4]⟩
private def p31 : Prefix := ⟨[[4,3,2],[3],[3,0],[0,1,2],[0]],[1,2,4]⟩
private def p32 : Prefix := ⟨[[2],[3,2],[3,0,1],[4,1,2],[3]],[0,1,4]⟩
private def p33 : Prefix := ⟨[[2],[4,3,2],[3,0,1],[1,2],[1]],[0,3,4]⟩
private def p34 : Prefix := ⟨[[3,2],[2],[3,0,1],[4,0,2],[3]],[0,1,4]⟩
private def p35 : Prefix := ⟨[[4,3,2],[2],[3,0,1],[0,2],[0]],[1,3,4]⟩
private def p36 : Prefix := ⟨[[3,1],[4,3,0],[3],[0,1,2],[1]],[0,2,4]⟩
private def p37 : Prefix := ⟨[[4,3,1],[3,0],[3],[0,1,2],[0]],[1,2,4]⟩
private def p38 : Prefix := ⟨[[1],[3,2,0],[3,1],[4,1,2],[3]],[0,2,4]⟩
private def p39 : Prefix := ⟨[[1],[3,2,0],[4,3,1],[1,2],[2]],[0,3,4]⟩
private def p40 : Prefix := ⟨[[3,1],[3,2,0],[1],[4,0,1],[3]],[0,2,4]⟩
private def p41 : Prefix := ⟨[[4,3,1],[3,2,0],[1],[0,1],[0]],[2,3,4]⟩
private def p42 : Prefix := ⟨[[3,2,1],[0],[3,0],[4,0,2],[3]],[1,2,4]⟩
private def p43 : Prefix := ⟨[[3,2,1],[0],[4,3,0],[0,2],[2]],[1,3,4]⟩
private def p44 : Prefix := ⟨[[3,2,1],[3,0],[0],[4,0,1],[3]],[1,2,4]⟩
private def p45 : Prefix := ⟨[[3,2,1],[4,3,0],[0],[0,1],[1]],[2,3,4]⟩
private def p46 : Prefix := ⟨[[2,1],[4,2,0],[3,0,1],[2],[1]],[0,3,4]⟩
private def p47 : Prefix := ⟨[[4,2,1],[2,0],[3,0,1],[2],[0]],[1,3,4]⟩
private def p48 : Prefix := ⟨[[2,1],[3,2,0],[4,0,1],[1],[2]],[0,3,4]⟩
private def p49 : Prefix := ⟨[[4,2,1],[3,2,0],[0,1],[1],[0]],[2,3,4]⟩
private def p50 : Prefix := ⟨[[3,2,1],[2,0],[4,0,1],[0],[2]],[1,3,4]⟩
private def p51 : Prefix := ⟨[[3,2,1],[4,2,0],[0,1],[0],[1]],[2,3,4]⟩
private def p52 : Prefix := ⟨[[3],[5,3,2],[4,3,1],[0,1,2],[2],[1]],[0,4,5]⟩
private def p53 : Prefix := ⟨[[3],[4,3,2],[5,3,1],[0,1,2],[1],[2]],[0,4,5]⟩
private def p54 : Prefix := ⟨[[5,3,2],[3],[4,3,0],[0,1,2],[2],[0]],[1,4,5]⟩
private def p55 : Prefix := ⟨[[4,3,2],[3],[5,3,0],[0,1,2],[0],[2]],[1,4,5]⟩
private def p56 : Prefix := ⟨[[2],[5,3,2],[3,0,1],[4,1,2],[3],[1]],[0,4,5]⟩
private def p57 : Prefix := ⟨[[2],[4,3,2],[3,0,1],[5,1,2],[1],[3]],[0,4,5]⟩
private def p58 : Prefix := ⟨[[5,3,2],[2],[3,0,1],[4,0,2],[3],[0]],[1,4,5]⟩
private def p59 : Prefix := ⟨[[4,3,2],[2],[3,0,1],[5,0,2],[0],[3]],[1,4,5]⟩
private def p60 : Prefix := ⟨[[5,3,1],[4,3,0],[3],[0,1,2],[1],[0]],[2,4,5]⟩
private def p61 : Prefix := ⟨[[4,3,1],[5,3,0],[3],[0,1,2],[0],[1]],[2,4,5]⟩
private def p62 : Prefix := ⟨[[1],[3,2,0],[5,3,1],[4,1,2],[3],[2]],[0,4,5]⟩
private def p63 : Prefix := ⟨[[1],[3,2,0],[4,3,1],[5,1,2],[2],[3]],[0,4,5]⟩
private def p64 : Prefix := ⟨[[5,3,1],[3,2,0],[1],[4,0,1],[3],[0]],[2,4,5]⟩
private def p65 : Prefix := ⟨[[4,3,1],[3,2,0],[1],[5,0,1],[0],[3]],[2,4,5]⟩
private def p66 : Prefix := ⟨[[3,2,1],[0],[5,3,0],[4,0,2],[3],[2]],[1,4,5]⟩
private def p67 : Prefix := ⟨[[3,2,1],[0],[4,3,0],[5,0,2],[2],[3]],[1,4,5]⟩
private def p68 : Prefix := ⟨[[3,2,1],[5,3,0],[0],[4,0,1],[3],[1]],[2,4,5]⟩
private def p69 : Prefix := ⟨[[3,2,1],[4,3,0],[0],[5,0,1],[1],[3]],[2,4,5]⟩
private def p70 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[2],[1],[0]],[3,4,5]⟩
private def p71 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[2],[0],[1]],[3,4,5]⟩
private def p72 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[1],[2],[0]],[3,4,5]⟩
private def p73 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[1],[0],[2]],[3,4,5]⟩
private def p74 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[0],[2],[1]],[3,4,5]⟩
private def p75 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[0],[1],[2]],[3,4,5]⟩
private def p76 : Prefix := ⟨[[6,3],[5,3,2],[4,3,1],[0,1,2],[6,2],[6,1],[0,4,5]],[0,4,5]⟩
private def p77 : Prefix := ⟨[[6,3],[4,3,2],[5,3,1],[0,1,2],[6,1],[6,2],[0,4,5]],[0,4,5]⟩
private def p78 : Prefix := ⟨[[5,3,2],[6,3],[4,3,0],[0,1,2],[6,2],[6,0],[1,4,5]],[1,4,5]⟩
private def p79 : Prefix := ⟨[[4,3,2],[6,3],[5,3,0],[0,1,2],[6,0],[6,2],[1,4,5]],[1,4,5]⟩
private def p80 : Prefix := ⟨[[6,2],[5,3,2],[3,0,1],[4,1,2],[6,3],[6,1],[0,4,5]],[0,4,5]⟩
private def p81 : Prefix := ⟨[[6,2],[4,3,2],[3,0,1],[5,1,2],[6,1],[6,3],[0,4,5]],[0,4,5]⟩
private def p82 : Prefix := ⟨[[5,3,2],[6,2],[3,0,1],[4,0,2],[6,3],[6,0],[1,4,5]],[1,4,5]⟩
private def p83 : Prefix := ⟨[[4,3,2],[6,2],[3,0,1],[5,0,2],[6,0],[6,3],[1,4,5]],[1,4,5]⟩
private def p84 : Prefix := ⟨[[5,3,1],[4,3,0],[6,3],[0,1,2],[6,1],[6,0],[2,4,5]],[2,4,5]⟩
private def p85 : Prefix := ⟨[[4,3,1],[5,3,0],[6,3],[0,1,2],[6,0],[6,1],[2,4,5]],[2,4,5]⟩
private def p86 : Prefix := ⟨[[6,1],[3,2,0],[5,3,1],[4,1,2],[6,3],[6,2],[0,4,5]],[0,4,5]⟩
private def p87 : Prefix := ⟨[[6,1],[3,2,0],[4,3,1],[5,1,2],[6,2],[6,3],[0,4,5]],[0,4,5]⟩
private def p88 : Prefix := ⟨[[5,3,1],[3,2,0],[6,1],[4,0,1],[6,3],[6,0],[2,4,5]],[2,4,5]⟩
private def p89 : Prefix := ⟨[[4,3,1],[3,2,0],[6,1],[5,0,1],[6,0],[6,3],[2,4,5]],[2,4,5]⟩
private def p90 : Prefix := ⟨[[3,2,1],[6,0],[5,3,0],[4,0,2],[6,3],[6,2],[1,4,5]],[1,4,5]⟩
private def p91 : Prefix := ⟨[[3,2,1],[6,0],[4,3,0],[5,0,2],[6,2],[6,3],[1,4,5]],[1,4,5]⟩
private def p92 : Prefix := ⟨[[3,2,1],[5,3,0],[6,0],[4,0,1],[6,3],[6,1],[2,4,5]],[2,4,5]⟩
private def p93 : Prefix := ⟨[[3,2,1],[4,3,0],[6,0],[5,0,1],[6,1],[6,3],[2,4,5]],[2,4,5]⟩
private def p94 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[6,2],[6,1],[6,0],[3,4,5]],[3,4,5]⟩
private def p95 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[6,2],[6,0],[6,1],[3,4,5]],[3,4,5]⟩
private def p96 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[6,1],[6,2],[6,0],[3,4,5]],[3,4,5]⟩
private def p97 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[6,1],[6,0],[6,2],[3,4,5]],[3,4,5]⟩
private def p98 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[6,0],[6,2],[6,1],[3,4,5]],[3,4,5]⟩
private def p99 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[6,0],[6,1],[6,2],[3,4,5]],[3,4,5]⟩
private def p100 : Prefix := ⟨[[6,3],[5,3,2],[4,3,1],[0,1,2],[6,2],[7,6,1],[0,4,5],[5]],[0,4,7]⟩
private def p101 : Prefix := ⟨[[6,3],[5,3,2],[4,3,1],[0,1,2],[7,6,2],[6,1],[0,4,5],[4]],[0,5,7]⟩
private def p102 : Prefix := ⟨[[7,6,3],[5,3,2],[4,3,1],[0,1,2],[6,2],[6,1],[0,4,5],[0]],[4,5,7]⟩
private def p103 : Prefix := ⟨[[6,3],[4,3,2],[5,3,1],[0,1,2],[6,1],[7,6,2],[0,4,5],[5]],[0,4,7]⟩
private def p104 : Prefix := ⟨[[6,3],[4,3,2],[5,3,1],[0,1,2],[7,6,1],[6,2],[0,4,5],[4]],[0,5,7]⟩
private def p105 : Prefix := ⟨[[7,6,3],[4,3,2],[5,3,1],[0,1,2],[6,1],[6,2],[0,4,5],[0]],[4,5,7]⟩
private def p106 : Prefix := ⟨[[5,3,2],[6,3],[4,3,0],[0,1,2],[6,2],[7,6,0],[1,4,5],[5]],[1,4,7]⟩
private def p107 : Prefix := ⟨[[5,3,2],[6,3],[4,3,0],[0,1,2],[7,6,2],[6,0],[1,4,5],[4]],[1,5,7]⟩
private def p108 : Prefix := ⟨[[5,3,2],[7,6,3],[4,3,0],[0,1,2],[6,2],[6,0],[1,4,5],[1]],[4,5,7]⟩
private def p109 : Prefix := ⟨[[4,3,2],[6,3],[5,3,0],[0,1,2],[6,0],[7,6,2],[1,4,5],[5]],[1,4,7]⟩
private def p110 : Prefix := ⟨[[4,3,2],[6,3],[5,3,0],[0,1,2],[7,6,0],[6,2],[1,4,5],[4]],[1,5,7]⟩
private def p111 : Prefix := ⟨[[4,3,2],[7,6,3],[5,3,0],[0,1,2],[6,0],[6,2],[1,4,5],[1]],[4,5,7]⟩
private def p112 : Prefix := ⟨[[6,2],[5,3,2],[3,0,1],[4,1,2],[6,3],[7,6,1],[0,4,5],[5]],[0,4,7]⟩
private def p113 : Prefix := ⟨[[6,2],[5,3,2],[3,0,1],[4,1,2],[7,6,3],[6,1],[0,4,5],[4]],[0,5,7]⟩
private def p114 : Prefix := ⟨[[7,6,2],[5,3,2],[3,0,1],[4,1,2],[6,3],[6,1],[0,4,5],[0]],[4,5,7]⟩
private def p115 : Prefix := ⟨[[6,2],[4,3,2],[3,0,1],[5,1,2],[6,1],[7,6,3],[0,4,5],[5]],[0,4,7]⟩
private def p116 : Prefix := ⟨[[6,2],[4,3,2],[3,0,1],[5,1,2],[7,6,1],[6,3],[0,4,5],[4]],[0,5,7]⟩
private def p117 : Prefix := ⟨[[7,6,2],[4,3,2],[3,0,1],[5,1,2],[6,1],[6,3],[0,4,5],[0]],[4,5,7]⟩
private def p118 : Prefix := ⟨[[5,3,2],[6,2],[3,0,1],[4,0,2],[6,3],[7,6,0],[1,4,5],[5]],[1,4,7]⟩
private def p119 : Prefix := ⟨[[5,3,2],[6,2],[3,0,1],[4,0,2],[7,6,3],[6,0],[1,4,5],[4]],[1,5,7]⟩
private def p120 : Prefix := ⟨[[5,3,2],[7,6,2],[3,0,1],[4,0,2],[6,3],[6,0],[1,4,5],[1]],[4,5,7]⟩
private def p121 : Prefix := ⟨[[4,3,2],[6,2],[3,0,1],[5,0,2],[6,0],[7,6,3],[1,4,5],[5]],[1,4,7]⟩
private def p122 : Prefix := ⟨[[4,3,2],[6,2],[3,0,1],[5,0,2],[7,6,0],[6,3],[1,4,5],[4]],[1,5,7]⟩
private def p123 : Prefix := ⟨[[4,3,2],[7,6,2],[3,0,1],[5,0,2],[6,0],[6,3],[1,4,5],[1]],[4,5,7]⟩
private def p124 : Prefix := ⟨[[5,3,1],[4,3,0],[6,3],[0,1,2],[6,1],[7,6,0],[2,4,5],[5]],[2,4,7]⟩
private def p125 : Prefix := ⟨[[5,3,1],[4,3,0],[6,3],[0,1,2],[7,6,1],[6,0],[2,4,5],[4]],[2,5,7]⟩
private def p126 : Prefix := ⟨[[5,3,1],[4,3,0],[7,6,3],[0,1,2],[6,1],[6,0],[2,4,5],[2]],[4,5,7]⟩
private def p127 : Prefix := ⟨[[4,3,1],[5,3,0],[6,3],[0,1,2],[6,0],[7,6,1],[2,4,5],[5]],[2,4,7]⟩
private def p128 : Prefix := ⟨[[4,3,1],[5,3,0],[6,3],[0,1,2],[7,6,0],[6,1],[2,4,5],[4]],[2,5,7]⟩
private def p129 : Prefix := ⟨[[4,3,1],[5,3,0],[7,6,3],[0,1,2],[6,0],[6,1],[2,4,5],[2]],[4,5,7]⟩
private def p130 : Prefix := ⟨[[6,1],[3,2,0],[5,3,1],[4,1,2],[6,3],[7,6,2],[0,4,5],[5]],[0,4,7]⟩
private def p131 : Prefix := ⟨[[6,1],[3,2,0],[5,3,1],[4,1,2],[7,6,3],[6,2],[0,4,5],[4]],[0,5,7]⟩
private def p132 : Prefix := ⟨[[7,6,1],[3,2,0],[5,3,1],[4,1,2],[6,3],[6,2],[0,4,5],[0]],[4,5,7]⟩
private def p133 : Prefix := ⟨[[6,1],[3,2,0],[4,3,1],[5,1,2],[6,2],[7,6,3],[0,4,5],[5]],[0,4,7]⟩
private def p134 : Prefix := ⟨[[6,1],[3,2,0],[4,3,1],[5,1,2],[7,6,2],[6,3],[0,4,5],[4]],[0,5,7]⟩
private def p135 : Prefix := ⟨[[7,6,1],[3,2,0],[4,3,1],[5,1,2],[6,2],[6,3],[0,4,5],[0]],[4,5,7]⟩
private def p136 : Prefix := ⟨[[5,3,1],[3,2,0],[6,1],[4,0,1],[6,3],[7,6,0],[2,4,5],[5]],[2,4,7]⟩
private def p137 : Prefix := ⟨[[5,3,1],[3,2,0],[6,1],[4,0,1],[7,6,3],[6,0],[2,4,5],[4]],[2,5,7]⟩
private def p138 : Prefix := ⟨[[5,3,1],[3,2,0],[7,6,1],[4,0,1],[6,3],[6,0],[2,4,5],[2]],[4,5,7]⟩
private def p139 : Prefix := ⟨[[4,3,1],[3,2,0],[6,1],[5,0,1],[6,0],[7,6,3],[2,4,5],[5]],[2,4,7]⟩
private def p140 : Prefix := ⟨[[4,3,1],[3,2,0],[6,1],[5,0,1],[7,6,0],[6,3],[2,4,5],[4]],[2,5,7]⟩
private def p141 : Prefix := ⟨[[4,3,1],[3,2,0],[7,6,1],[5,0,1],[6,0],[6,3],[2,4,5],[2]],[4,5,7]⟩
private def p142 : Prefix := ⟨[[3,2,1],[6,0],[5,3,0],[4,0,2],[6,3],[7,6,2],[1,4,5],[5]],[1,4,7]⟩
private def p143 : Prefix := ⟨[[3,2,1],[6,0],[5,3,0],[4,0,2],[7,6,3],[6,2],[1,4,5],[4]],[1,5,7]⟩
private def p144 : Prefix := ⟨[[3,2,1],[7,6,0],[5,3,0],[4,0,2],[6,3],[6,2],[1,4,5],[1]],[4,5,7]⟩
private def p145 : Prefix := ⟨[[3,2,1],[6,0],[4,3,0],[5,0,2],[6,2],[7,6,3],[1,4,5],[5]],[1,4,7]⟩
private def p146 : Prefix := ⟨[[3,2,1],[6,0],[4,3,0],[5,0,2],[7,6,2],[6,3],[1,4,5],[4]],[1,5,7]⟩
private def p147 : Prefix := ⟨[[3,2,1],[7,6,0],[4,3,0],[5,0,2],[6,2],[6,3],[1,4,5],[1]],[4,5,7]⟩
private def p148 : Prefix := ⟨[[3,2,1],[5,3,0],[6,0],[4,0,1],[6,3],[7,6,1],[2,4,5],[5]],[2,4,7]⟩
private def p149 : Prefix := ⟨[[3,2,1],[5,3,0],[6,0],[4,0,1],[7,6,3],[6,1],[2,4,5],[4]],[2,5,7]⟩
private def p150 : Prefix := ⟨[[3,2,1],[5,3,0],[7,6,0],[4,0,1],[6,3],[6,1],[2,4,5],[2]],[4,5,7]⟩
private def p151 : Prefix := ⟨[[3,2,1],[4,3,0],[6,0],[5,0,1],[6,1],[7,6,3],[2,4,5],[5]],[2,4,7]⟩
private def p152 : Prefix := ⟨[[3,2,1],[4,3,0],[6,0],[5,0,1],[7,6,1],[6,3],[2,4,5],[4]],[2,5,7]⟩
private def p153 : Prefix := ⟨[[3,2,1],[4,3,0],[7,6,0],[5,0,1],[6,1],[6,3],[2,4,5],[2]],[4,5,7]⟩
private def p154 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[6,2],[6,1],[7,6,0],[3,4,5],[5]],[3,4,7]⟩
private def p155 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[6,2],[7,6,1],[6,0],[3,4,5],[4]],[3,5,7]⟩
private def p156 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[7,6,2],[6,1],[6,0],[3,4,5],[3]],[4,5,7]⟩
private def p157 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[6,2],[6,0],[7,6,1],[3,4,5],[5]],[3,4,7]⟩
private def p158 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[6,2],[7,6,0],[6,1],[3,4,5],[4]],[3,5,7]⟩
private def p159 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[7,6,2],[6,0],[6,1],[3,4,5],[3]],[4,5,7]⟩
private def p160 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[6,1],[6,2],[7,6,0],[3,4,5],[5]],[3,4,7]⟩
private def p161 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[6,1],[7,6,2],[6,0],[3,4,5],[4]],[3,5,7]⟩
private def p162 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[7,6,1],[6,2],[6,0],[3,4,5],[3]],[4,5,7]⟩
private def p163 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[6,1],[6,0],[7,6,2],[3,4,5],[5]],[3,4,7]⟩
private def p164 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[6,1],[7,6,0],[6,2],[3,4,5],[4]],[3,5,7]⟩
private def p165 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[7,6,1],[6,0],[6,2],[3,4,5],[3]],[4,5,7]⟩
private def p166 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[6,0],[6,2],[7,6,1],[3,4,5],[5]],[3,4,7]⟩
private def p167 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[6,0],[7,6,2],[6,1],[3,4,5],[4]],[3,5,7]⟩
private def p168 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[7,6,0],[6,2],[6,1],[3,4,5],[3]],[4,5,7]⟩
private def p169 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[6,0],[6,1],[7,6,2],[3,4,5],[5]],[3,4,7]⟩
private def p170 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[6,0],[7,6,1],[6,2],[3,4,5],[4]],[3,5,7]⟩
private def p171 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[7,6,0],[6,1],[6,2],[3,4,5],[3]],[4,5,7]⟩
private def p172 : Prefix := ⟨[[6,3],[5,3,2],[4,3,1],[0,1,2],[8,6,2],[7,6,1],[0,4,5],[5],[4]],[0,7,8]⟩
private def p173 : Prefix := ⟨[[8,6,3],[5,3,2],[4,3,1],[0,1,2],[6,2],[7,6,1],[0,4,5],[5],[0]],[4,7,8]⟩
private def p174 : Prefix := ⟨[[6,3],[5,3,2],[4,3,1],[0,1,2],[7,6,2],[8,6,1],[0,4,5],[4],[5]],[0,7,8]⟩
private def p175 : Prefix := ⟨[[8,6,3],[5,3,2],[4,3,1],[0,1,2],[7,6,2],[6,1],[0,4,5],[4],[0]],[5,7,8]⟩
private def p176 : Prefix := ⟨[[7,6,3],[5,3,2],[4,3,1],[0,1,2],[6,2],[8,6,1],[0,4,5],[0],[5]],[4,7,8]⟩
private def p177 : Prefix := ⟨[[7,6,3],[5,3,2],[4,3,1],[0,1,2],[8,6,2],[6,1],[0,4,5],[0],[4]],[5,7,8]⟩
private def p178 : Prefix := ⟨[[6,3],[4,3,2],[5,3,1],[0,1,2],[8,6,1],[7,6,2],[0,4,5],[5],[4]],[0,7,8]⟩
private def p179 : Prefix := ⟨[[8,6,3],[4,3,2],[5,3,1],[0,1,2],[6,1],[7,6,2],[0,4,5],[5],[0]],[4,7,8]⟩
private def p180 : Prefix := ⟨[[6,3],[4,3,2],[5,3,1],[0,1,2],[7,6,1],[8,6,2],[0,4,5],[4],[5]],[0,7,8]⟩
private def p181 : Prefix := ⟨[[8,6,3],[4,3,2],[5,3,1],[0,1,2],[7,6,1],[6,2],[0,4,5],[4],[0]],[5,7,8]⟩
private def p182 : Prefix := ⟨[[7,6,3],[4,3,2],[5,3,1],[0,1,2],[6,1],[8,6,2],[0,4,5],[0],[5]],[4,7,8]⟩
private def p183 : Prefix := ⟨[[7,6,3],[4,3,2],[5,3,1],[0,1,2],[8,6,1],[6,2],[0,4,5],[0],[4]],[5,7,8]⟩
private def p184 : Prefix := ⟨[[5,3,2],[6,3],[4,3,0],[0,1,2],[8,6,2],[7,6,0],[1,4,5],[5],[4]],[1,7,8]⟩
private def p185 : Prefix := ⟨[[5,3,2],[8,6,3],[4,3,0],[0,1,2],[6,2],[7,6,0],[1,4,5],[5],[1]],[4,7,8]⟩
private def p186 : Prefix := ⟨[[5,3,2],[6,3],[4,3,0],[0,1,2],[7,6,2],[8,6,0],[1,4,5],[4],[5]],[1,7,8]⟩
private def p187 : Prefix := ⟨[[5,3,2],[8,6,3],[4,3,0],[0,1,2],[7,6,2],[6,0],[1,4,5],[4],[1]],[5,7,8]⟩
private def p188 : Prefix := ⟨[[5,3,2],[7,6,3],[4,3,0],[0,1,2],[6,2],[8,6,0],[1,4,5],[1],[5]],[4,7,8]⟩
private def p189 : Prefix := ⟨[[5,3,2],[7,6,3],[4,3,0],[0,1,2],[8,6,2],[6,0],[1,4,5],[1],[4]],[5,7,8]⟩
private def p190 : Prefix := ⟨[[4,3,2],[6,3],[5,3,0],[0,1,2],[8,6,0],[7,6,2],[1,4,5],[5],[4]],[1,7,8]⟩
private def p191 : Prefix := ⟨[[4,3,2],[8,6,3],[5,3,0],[0,1,2],[6,0],[7,6,2],[1,4,5],[5],[1]],[4,7,8]⟩
private def p192 : Prefix := ⟨[[4,3,2],[6,3],[5,3,0],[0,1,2],[7,6,0],[8,6,2],[1,4,5],[4],[5]],[1,7,8]⟩
private def p193 : Prefix := ⟨[[4,3,2],[8,6,3],[5,3,0],[0,1,2],[7,6,0],[6,2],[1,4,5],[4],[1]],[5,7,8]⟩
private def p194 : Prefix := ⟨[[4,3,2],[7,6,3],[5,3,0],[0,1,2],[6,0],[8,6,2],[1,4,5],[1],[5]],[4,7,8]⟩
private def p195 : Prefix := ⟨[[4,3,2],[7,6,3],[5,3,0],[0,1,2],[8,6,0],[6,2],[1,4,5],[1],[4]],[5,7,8]⟩
private def p196 : Prefix := ⟨[[6,2],[5,3,2],[3,0,1],[4,1,2],[8,6,3],[7,6,1],[0,4,5],[5],[4]],[0,7,8]⟩
private def p197 : Prefix := ⟨[[8,6,2],[5,3,2],[3,0,1],[4,1,2],[6,3],[7,6,1],[0,4,5],[5],[0]],[4,7,8]⟩
private def p198 : Prefix := ⟨[[6,2],[5,3,2],[3,0,1],[4,1,2],[7,6,3],[8,6,1],[0,4,5],[4],[5]],[0,7,8]⟩
private def p199 : Prefix := ⟨[[8,6,2],[5,3,2],[3,0,1],[4,1,2],[7,6,3],[6,1],[0,4,5],[4],[0]],[5,7,8]⟩
private def p200 : Prefix := ⟨[[7,6,2],[5,3,2],[3,0,1],[4,1,2],[6,3],[8,6,1],[0,4,5],[0],[5]],[4,7,8]⟩
private def p201 : Prefix := ⟨[[7,6,2],[5,3,2],[3,0,1],[4,1,2],[8,6,3],[6,1],[0,4,5],[0],[4]],[5,7,8]⟩
private def p202 : Prefix := ⟨[[6,2],[4,3,2],[3,0,1],[5,1,2],[8,6,1],[7,6,3],[0,4,5],[5],[4]],[0,7,8]⟩
private def p203 : Prefix := ⟨[[8,6,2],[4,3,2],[3,0,1],[5,1,2],[6,1],[7,6,3],[0,4,5],[5],[0]],[4,7,8]⟩
private def p204 : Prefix := ⟨[[6,2],[4,3,2],[3,0,1],[5,1,2],[7,6,1],[8,6,3],[0,4,5],[4],[5]],[0,7,8]⟩
private def p205 : Prefix := ⟨[[8,6,2],[4,3,2],[3,0,1],[5,1,2],[7,6,1],[6,3],[0,4,5],[4],[0]],[5,7,8]⟩
private def p206 : Prefix := ⟨[[7,6,2],[4,3,2],[3,0,1],[5,1,2],[6,1],[8,6,3],[0,4,5],[0],[5]],[4,7,8]⟩
private def p207 : Prefix := ⟨[[7,6,2],[4,3,2],[3,0,1],[5,1,2],[8,6,1],[6,3],[0,4,5],[0],[4]],[5,7,8]⟩
private def p208 : Prefix := ⟨[[5,3,2],[6,2],[3,0,1],[4,0,2],[8,6,3],[7,6,0],[1,4,5],[5],[4]],[1,7,8]⟩
private def p209 : Prefix := ⟨[[5,3,2],[8,6,2],[3,0,1],[4,0,2],[6,3],[7,6,0],[1,4,5],[5],[1]],[4,7,8]⟩
private def p210 : Prefix := ⟨[[5,3,2],[6,2],[3,0,1],[4,0,2],[7,6,3],[8,6,0],[1,4,5],[4],[5]],[1,7,8]⟩
private def p211 : Prefix := ⟨[[5,3,2],[8,6,2],[3,0,1],[4,0,2],[7,6,3],[6,0],[1,4,5],[4],[1]],[5,7,8]⟩
private def p212 : Prefix := ⟨[[5,3,2],[7,6,2],[3,0,1],[4,0,2],[6,3],[8,6,0],[1,4,5],[1],[5]],[4,7,8]⟩
private def p213 : Prefix := ⟨[[5,3,2],[7,6,2],[3,0,1],[4,0,2],[8,6,3],[6,0],[1,4,5],[1],[4]],[5,7,8]⟩
private def p214 : Prefix := ⟨[[4,3,2],[6,2],[3,0,1],[5,0,2],[8,6,0],[7,6,3],[1,4,5],[5],[4]],[1,7,8]⟩
private def p215 : Prefix := ⟨[[4,3,2],[8,6,2],[3,0,1],[5,0,2],[6,0],[7,6,3],[1,4,5],[5],[1]],[4,7,8]⟩
private def p216 : Prefix := ⟨[[4,3,2],[6,2],[3,0,1],[5,0,2],[7,6,0],[8,6,3],[1,4,5],[4],[5]],[1,7,8]⟩
private def p217 : Prefix := ⟨[[4,3,2],[8,6,2],[3,0,1],[5,0,2],[7,6,0],[6,3],[1,4,5],[4],[1]],[5,7,8]⟩
private def p218 : Prefix := ⟨[[4,3,2],[7,6,2],[3,0,1],[5,0,2],[6,0],[8,6,3],[1,4,5],[1],[5]],[4,7,8]⟩
private def p219 : Prefix := ⟨[[4,3,2],[7,6,2],[3,0,1],[5,0,2],[8,6,0],[6,3],[1,4,5],[1],[4]],[5,7,8]⟩
private def p220 : Prefix := ⟨[[5,3,1],[4,3,0],[6,3],[0,1,2],[8,6,1],[7,6,0],[2,4,5],[5],[4]],[2,7,8]⟩
private def p221 : Prefix := ⟨[[5,3,1],[4,3,0],[8,6,3],[0,1,2],[6,1],[7,6,0],[2,4,5],[5],[2]],[4,7,8]⟩
private def p222 : Prefix := ⟨[[5,3,1],[4,3,0],[6,3],[0,1,2],[7,6,1],[8,6,0],[2,4,5],[4],[5]],[2,7,8]⟩
private def p223 : Prefix := ⟨[[5,3,1],[4,3,0],[8,6,3],[0,1,2],[7,6,1],[6,0],[2,4,5],[4],[2]],[5,7,8]⟩
private def p224 : Prefix := ⟨[[5,3,1],[4,3,0],[7,6,3],[0,1,2],[6,1],[8,6,0],[2,4,5],[2],[5]],[4,7,8]⟩
private def p225 : Prefix := ⟨[[5,3,1],[4,3,0],[7,6,3],[0,1,2],[8,6,1],[6,0],[2,4,5],[2],[4]],[5,7,8]⟩
private def p226 : Prefix := ⟨[[4,3,1],[5,3,0],[6,3],[0,1,2],[8,6,0],[7,6,1],[2,4,5],[5],[4]],[2,7,8]⟩
private def p227 : Prefix := ⟨[[4,3,1],[5,3,0],[8,6,3],[0,1,2],[6,0],[7,6,1],[2,4,5],[5],[2]],[4,7,8]⟩
private def p228 : Prefix := ⟨[[4,3,1],[5,3,0],[6,3],[0,1,2],[7,6,0],[8,6,1],[2,4,5],[4],[5]],[2,7,8]⟩
private def p229 : Prefix := ⟨[[4,3,1],[5,3,0],[8,6,3],[0,1,2],[7,6,0],[6,1],[2,4,5],[4],[2]],[5,7,8]⟩
private def p230 : Prefix := ⟨[[4,3,1],[5,3,0],[7,6,3],[0,1,2],[6,0],[8,6,1],[2,4,5],[2],[5]],[4,7,8]⟩
private def p231 : Prefix := ⟨[[4,3,1],[5,3,0],[7,6,3],[0,1,2],[8,6,0],[6,1],[2,4,5],[2],[4]],[5,7,8]⟩
private def p232 : Prefix := ⟨[[6,1],[3,2,0],[5,3,1],[4,1,2],[8,6,3],[7,6,2],[0,4,5],[5],[4]],[0,7,8]⟩
private def p233 : Prefix := ⟨[[8,6,1],[3,2,0],[5,3,1],[4,1,2],[6,3],[7,6,2],[0,4,5],[5],[0]],[4,7,8]⟩
private def p234 : Prefix := ⟨[[6,1],[3,2,0],[5,3,1],[4,1,2],[7,6,3],[8,6,2],[0,4,5],[4],[5]],[0,7,8]⟩
private def p235 : Prefix := ⟨[[8,6,1],[3,2,0],[5,3,1],[4,1,2],[7,6,3],[6,2],[0,4,5],[4],[0]],[5,7,8]⟩
private def p236 : Prefix := ⟨[[7,6,1],[3,2,0],[5,3,1],[4,1,2],[6,3],[8,6,2],[0,4,5],[0],[5]],[4,7,8]⟩
private def p237 : Prefix := ⟨[[7,6,1],[3,2,0],[5,3,1],[4,1,2],[8,6,3],[6,2],[0,4,5],[0],[4]],[5,7,8]⟩
private def p238 : Prefix := ⟨[[6,1],[3,2,0],[4,3,1],[5,1,2],[8,6,2],[7,6,3],[0,4,5],[5],[4]],[0,7,8]⟩
private def p239 : Prefix := ⟨[[8,6,1],[3,2,0],[4,3,1],[5,1,2],[6,2],[7,6,3],[0,4,5],[5],[0]],[4,7,8]⟩
private def p240 : Prefix := ⟨[[6,1],[3,2,0],[4,3,1],[5,1,2],[7,6,2],[8,6,3],[0,4,5],[4],[5]],[0,7,8]⟩
private def p241 : Prefix := ⟨[[8,6,1],[3,2,0],[4,3,1],[5,1,2],[7,6,2],[6,3],[0,4,5],[4],[0]],[5,7,8]⟩
private def p242 : Prefix := ⟨[[7,6,1],[3,2,0],[4,3,1],[5,1,2],[6,2],[8,6,3],[0,4,5],[0],[5]],[4,7,8]⟩
private def p243 : Prefix := ⟨[[7,6,1],[3,2,0],[4,3,1],[5,1,2],[8,6,2],[6,3],[0,4,5],[0],[4]],[5,7,8]⟩
private def p244 : Prefix := ⟨[[5,3,1],[3,2,0],[6,1],[4,0,1],[8,6,3],[7,6,0],[2,4,5],[5],[4]],[2,7,8]⟩
private def p245 : Prefix := ⟨[[5,3,1],[3,2,0],[8,6,1],[4,0,1],[6,3],[7,6,0],[2,4,5],[5],[2]],[4,7,8]⟩
private def p246 : Prefix := ⟨[[5,3,1],[3,2,0],[6,1],[4,0,1],[7,6,3],[8,6,0],[2,4,5],[4],[5]],[2,7,8]⟩
private def p247 : Prefix := ⟨[[5,3,1],[3,2,0],[8,6,1],[4,0,1],[7,6,3],[6,0],[2,4,5],[4],[2]],[5,7,8]⟩
private def p248 : Prefix := ⟨[[5,3,1],[3,2,0],[7,6,1],[4,0,1],[6,3],[8,6,0],[2,4,5],[2],[5]],[4,7,8]⟩
private def p249 : Prefix := ⟨[[5,3,1],[3,2,0],[7,6,1],[4,0,1],[8,6,3],[6,0],[2,4,5],[2],[4]],[5,7,8]⟩
private def p250 : Prefix := ⟨[[4,3,1],[3,2,0],[6,1],[5,0,1],[8,6,0],[7,6,3],[2,4,5],[5],[4]],[2,7,8]⟩
private def p251 : Prefix := ⟨[[4,3,1],[3,2,0],[8,6,1],[5,0,1],[6,0],[7,6,3],[2,4,5],[5],[2]],[4,7,8]⟩
private def p252 : Prefix := ⟨[[4,3,1],[3,2,0],[6,1],[5,0,1],[7,6,0],[8,6,3],[2,4,5],[4],[5]],[2,7,8]⟩
private def p253 : Prefix := ⟨[[4,3,1],[3,2,0],[8,6,1],[5,0,1],[7,6,0],[6,3],[2,4,5],[4],[2]],[5,7,8]⟩
private def p254 : Prefix := ⟨[[4,3,1],[3,2,0],[7,6,1],[5,0,1],[6,0],[8,6,3],[2,4,5],[2],[5]],[4,7,8]⟩
private def p255 : Prefix := ⟨[[4,3,1],[3,2,0],[7,6,1],[5,0,1],[8,6,0],[6,3],[2,4,5],[2],[4]],[5,7,8]⟩
private def p256 : Prefix := ⟨[[3,2,1],[6,0],[5,3,0],[4,0,2],[8,6,3],[7,6,2],[1,4,5],[5],[4]],[1,7,8]⟩
private def p257 : Prefix := ⟨[[3,2,1],[8,6,0],[5,3,0],[4,0,2],[6,3],[7,6,2],[1,4,5],[5],[1]],[4,7,8]⟩
private def p258 : Prefix := ⟨[[3,2,1],[6,0],[5,3,0],[4,0,2],[7,6,3],[8,6,2],[1,4,5],[4],[5]],[1,7,8]⟩
private def p259 : Prefix := ⟨[[3,2,1],[8,6,0],[5,3,0],[4,0,2],[7,6,3],[6,2],[1,4,5],[4],[1]],[5,7,8]⟩
private def p260 : Prefix := ⟨[[3,2,1],[7,6,0],[5,3,0],[4,0,2],[6,3],[8,6,2],[1,4,5],[1],[5]],[4,7,8]⟩
private def p261 : Prefix := ⟨[[3,2,1],[7,6,0],[5,3,0],[4,0,2],[8,6,3],[6,2],[1,4,5],[1],[4]],[5,7,8]⟩
private def p262 : Prefix := ⟨[[3,2,1],[6,0],[4,3,0],[5,0,2],[8,6,2],[7,6,3],[1,4,5],[5],[4]],[1,7,8]⟩
private def p263 : Prefix := ⟨[[3,2,1],[8,6,0],[4,3,0],[5,0,2],[6,2],[7,6,3],[1,4,5],[5],[1]],[4,7,8]⟩
private def p264 : Prefix := ⟨[[3,2,1],[6,0],[4,3,0],[5,0,2],[7,6,2],[8,6,3],[1,4,5],[4],[5]],[1,7,8]⟩
private def p265 : Prefix := ⟨[[3,2,1],[8,6,0],[4,3,0],[5,0,2],[7,6,2],[6,3],[1,4,5],[4],[1]],[5,7,8]⟩
private def p266 : Prefix := ⟨[[3,2,1],[7,6,0],[4,3,0],[5,0,2],[6,2],[8,6,3],[1,4,5],[1],[5]],[4,7,8]⟩
private def p267 : Prefix := ⟨[[3,2,1],[7,6,0],[4,3,0],[5,0,2],[8,6,2],[6,3],[1,4,5],[1],[4]],[5,7,8]⟩
private def p268 : Prefix := ⟨[[3,2,1],[5,3,0],[6,0],[4,0,1],[8,6,3],[7,6,1],[2,4,5],[5],[4]],[2,7,8]⟩
private def p269 : Prefix := ⟨[[3,2,1],[5,3,0],[8,6,0],[4,0,1],[6,3],[7,6,1],[2,4,5],[5],[2]],[4,7,8]⟩
private def p270 : Prefix := ⟨[[3,2,1],[5,3,0],[6,0],[4,0,1],[7,6,3],[8,6,1],[2,4,5],[4],[5]],[2,7,8]⟩
private def p271 : Prefix := ⟨[[3,2,1],[5,3,0],[8,6,0],[4,0,1],[7,6,3],[6,1],[2,4,5],[4],[2]],[5,7,8]⟩
private def p272 : Prefix := ⟨[[3,2,1],[5,3,0],[7,6,0],[4,0,1],[6,3],[8,6,1],[2,4,5],[2],[5]],[4,7,8]⟩
private def p273 : Prefix := ⟨[[3,2,1],[5,3,0],[7,6,0],[4,0,1],[8,6,3],[6,1],[2,4,5],[2],[4]],[5,7,8]⟩
private def p274 : Prefix := ⟨[[3,2,1],[4,3,0],[6,0],[5,0,1],[8,6,1],[7,6,3],[2,4,5],[5],[4]],[2,7,8]⟩
private def p275 : Prefix := ⟨[[3,2,1],[4,3,0],[8,6,0],[5,0,1],[6,1],[7,6,3],[2,4,5],[5],[2]],[4,7,8]⟩
private def p276 : Prefix := ⟨[[3,2,1],[4,3,0],[6,0],[5,0,1],[7,6,1],[8,6,3],[2,4,5],[4],[5]],[2,7,8]⟩
private def p277 : Prefix := ⟨[[3,2,1],[4,3,0],[8,6,0],[5,0,1],[7,6,1],[6,3],[2,4,5],[4],[2]],[5,7,8]⟩
private def p278 : Prefix := ⟨[[3,2,1],[4,3,0],[7,6,0],[5,0,1],[6,1],[8,6,3],[2,4,5],[2],[5]],[4,7,8]⟩
private def p279 : Prefix := ⟨[[3,2,1],[4,3,0],[7,6,0],[5,0,1],[8,6,1],[6,3],[2,4,5],[2],[4]],[5,7,8]⟩
private def p280 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[6,2],[8,6,1],[7,6,0],[3,4,5],[5],[4]],[3,7,8]⟩
private def p281 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[8,6,2],[6,1],[7,6,0],[3,4,5],[5],[3]],[4,7,8]⟩
private def p282 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[6,2],[7,6,1],[8,6,0],[3,4,5],[4],[5]],[3,7,8]⟩
private def p283 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[8,6,2],[7,6,1],[6,0],[3,4,5],[4],[3]],[5,7,8]⟩
private def p284 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[7,6,2],[6,1],[8,6,0],[3,4,5],[3],[5]],[4,7,8]⟩
private def p285 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[7,6,2],[8,6,1],[6,0],[3,4,5],[3],[4]],[5,7,8]⟩
private def p286 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[6,2],[8,6,0],[7,6,1],[3,4,5],[5],[4]],[3,7,8]⟩
private def p287 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[8,6,2],[6,0],[7,6,1],[3,4,5],[5],[3]],[4,7,8]⟩
private def p288 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[6,2],[7,6,0],[8,6,1],[3,4,5],[4],[5]],[3,7,8]⟩
private def p289 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[8,6,2],[7,6,0],[6,1],[3,4,5],[4],[3]],[5,7,8]⟩
private def p290 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[7,6,2],[6,0],[8,6,1],[3,4,5],[3],[5]],[4,7,8]⟩
private def p291 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[7,6,2],[8,6,0],[6,1],[3,4,5],[3],[4]],[5,7,8]⟩
private def p292 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[6,1],[8,6,2],[7,6,0],[3,4,5],[5],[4]],[3,7,8]⟩
private def p293 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[8,6,1],[6,2],[7,6,0],[3,4,5],[5],[3]],[4,7,8]⟩
private def p294 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[6,1],[7,6,2],[8,6,0],[3,4,5],[4],[5]],[3,7,8]⟩
private def p295 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[8,6,1],[7,6,2],[6,0],[3,4,5],[4],[3]],[5,7,8]⟩
private def p296 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[7,6,1],[6,2],[8,6,0],[3,4,5],[3],[5]],[4,7,8]⟩
private def p297 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[7,6,1],[8,6,2],[6,0],[3,4,5],[3],[4]],[5,7,8]⟩
private def p298 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[6,1],[8,6,0],[7,6,2],[3,4,5],[5],[4]],[3,7,8]⟩
private def p299 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[8,6,1],[6,0],[7,6,2],[3,4,5],[5],[3]],[4,7,8]⟩
private def p300 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[6,1],[7,6,0],[8,6,2],[3,4,5],[4],[5]],[3,7,8]⟩
private def p301 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[8,6,1],[7,6,0],[6,2],[3,4,5],[4],[3]],[5,7,8]⟩
private def p302 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[7,6,1],[6,0],[8,6,2],[3,4,5],[3],[5]],[4,7,8]⟩
private def p303 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[7,6,1],[8,6,0],[6,2],[3,4,5],[3],[4]],[5,7,8]⟩
private def p304 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[6,0],[8,6,2],[7,6,1],[3,4,5],[5],[4]],[3,7,8]⟩
private def p305 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[8,6,0],[6,2],[7,6,1],[3,4,5],[5],[3]],[4,7,8]⟩
private def p306 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[6,0],[7,6,2],[8,6,1],[3,4,5],[4],[5]],[3,7,8]⟩
private def p307 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[8,6,0],[7,6,2],[6,1],[3,4,5],[4],[3]],[5,7,8]⟩
private def p308 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[7,6,0],[6,2],[8,6,1],[3,4,5],[3],[5]],[4,7,8]⟩
private def p309 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[7,6,0],[8,6,2],[6,1],[3,4,5],[3],[4]],[5,7,8]⟩
private def p310 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[6,0],[8,6,1],[7,6,2],[3,4,5],[5],[4]],[3,7,8]⟩
private def p311 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[8,6,0],[6,1],[7,6,2],[3,4,5],[5],[3]],[4,7,8]⟩
private def p312 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[6,0],[7,6,1],[8,6,2],[3,4,5],[4],[5]],[3,7,8]⟩
private def p313 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[8,6,0],[7,6,1],[6,2],[3,4,5],[4],[3]],[5,7,8]⟩
private def p314 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[7,6,0],[6,1],[8,6,2],[3,4,5],[3],[5]],[4,7,8]⟩
private def p315 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[7,6,0],[8,6,1],[6,2],[3,4,5],[3],[4]],[5,7,8]⟩
private def p316 : Prefix := ⟨[[9,6,3],[5,3,2],[4,3,1],[0,1,2],[8,6,2],[7,6,1],[0,4,5],[5],[4],[0]],[7,8,9]⟩
private def p317 : Prefix := ⟨[[8,6,3],[5,3,2],[4,3,1],[0,1,2],[9,6,2],[7,6,1],[0,4,5],[5],[0],[4]],[7,8,9]⟩
private def p318 : Prefix := ⟨[[9,6,3],[5,3,2],[4,3,1],[0,1,2],[7,6,2],[8,6,1],[0,4,5],[4],[5],[0]],[7,8,9]⟩
private def p319 : Prefix := ⟨[[8,6,3],[5,3,2],[4,3,1],[0,1,2],[7,6,2],[9,6,1],[0,4,5],[4],[0],[5]],[7,8,9]⟩
private def p320 : Prefix := ⟨[[7,6,3],[5,3,2],[4,3,1],[0,1,2],[9,6,2],[8,6,1],[0,4,5],[0],[5],[4]],[7,8,9]⟩
private def p321 : Prefix := ⟨[[7,6,3],[5,3,2],[4,3,1],[0,1,2],[8,6,2],[9,6,1],[0,4,5],[0],[4],[5]],[7,8,9]⟩
private def p322 : Prefix := ⟨[[9,6,3],[4,3,2],[5,3,1],[0,1,2],[8,6,1],[7,6,2],[0,4,5],[5],[4],[0]],[7,8,9]⟩
private def p323 : Prefix := ⟨[[8,6,3],[4,3,2],[5,3,1],[0,1,2],[9,6,1],[7,6,2],[0,4,5],[5],[0],[4]],[7,8,9]⟩
private def p324 : Prefix := ⟨[[9,6,3],[4,3,2],[5,3,1],[0,1,2],[7,6,1],[8,6,2],[0,4,5],[4],[5],[0]],[7,8,9]⟩
private def p325 : Prefix := ⟨[[8,6,3],[4,3,2],[5,3,1],[0,1,2],[7,6,1],[9,6,2],[0,4,5],[4],[0],[5]],[7,8,9]⟩
private def p326 : Prefix := ⟨[[7,6,3],[4,3,2],[5,3,1],[0,1,2],[9,6,1],[8,6,2],[0,4,5],[0],[5],[4]],[7,8,9]⟩
private def p327 : Prefix := ⟨[[7,6,3],[4,3,2],[5,3,1],[0,1,2],[8,6,1],[9,6,2],[0,4,5],[0],[4],[5]],[7,8,9]⟩
private def p328 : Prefix := ⟨[[5,3,2],[9,6,3],[4,3,0],[0,1,2],[8,6,2],[7,6,0],[1,4,5],[5],[4],[1]],[7,8,9]⟩
private def p329 : Prefix := ⟨[[5,3,2],[8,6,3],[4,3,0],[0,1,2],[9,6,2],[7,6,0],[1,4,5],[5],[1],[4]],[7,8,9]⟩
private def p330 : Prefix := ⟨[[5,3,2],[9,6,3],[4,3,0],[0,1,2],[7,6,2],[8,6,0],[1,4,5],[4],[5],[1]],[7,8,9]⟩
private def p331 : Prefix := ⟨[[5,3,2],[8,6,3],[4,3,0],[0,1,2],[7,6,2],[9,6,0],[1,4,5],[4],[1],[5]],[7,8,9]⟩
private def p332 : Prefix := ⟨[[5,3,2],[7,6,3],[4,3,0],[0,1,2],[9,6,2],[8,6,0],[1,4,5],[1],[5],[4]],[7,8,9]⟩
private def p333 : Prefix := ⟨[[5,3,2],[7,6,3],[4,3,0],[0,1,2],[8,6,2],[9,6,0],[1,4,5],[1],[4],[5]],[7,8,9]⟩
private def p334 : Prefix := ⟨[[4,3,2],[9,6,3],[5,3,0],[0,1,2],[8,6,0],[7,6,2],[1,4,5],[5],[4],[1]],[7,8,9]⟩
private def p335 : Prefix := ⟨[[4,3,2],[8,6,3],[5,3,0],[0,1,2],[9,6,0],[7,6,2],[1,4,5],[5],[1],[4]],[7,8,9]⟩
private def p336 : Prefix := ⟨[[4,3,2],[9,6,3],[5,3,0],[0,1,2],[7,6,0],[8,6,2],[1,4,5],[4],[5],[1]],[7,8,9]⟩
private def p337 : Prefix := ⟨[[4,3,2],[8,6,3],[5,3,0],[0,1,2],[7,6,0],[9,6,2],[1,4,5],[4],[1],[5]],[7,8,9]⟩
private def p338 : Prefix := ⟨[[4,3,2],[7,6,3],[5,3,0],[0,1,2],[9,6,0],[8,6,2],[1,4,5],[1],[5],[4]],[7,8,9]⟩
private def p339 : Prefix := ⟨[[4,3,2],[7,6,3],[5,3,0],[0,1,2],[8,6,0],[9,6,2],[1,4,5],[1],[4],[5]],[7,8,9]⟩
private def p340 : Prefix := ⟨[[9,6,2],[5,3,2],[3,0,1],[4,1,2],[8,6,3],[7,6,1],[0,4,5],[5],[4],[0]],[7,8,9]⟩
private def p341 : Prefix := ⟨[[8,6,2],[5,3,2],[3,0,1],[4,1,2],[9,6,3],[7,6,1],[0,4,5],[5],[0],[4]],[7,8,9]⟩
private def p342 : Prefix := ⟨[[9,6,2],[5,3,2],[3,0,1],[4,1,2],[7,6,3],[8,6,1],[0,4,5],[4],[5],[0]],[7,8,9]⟩
private def p343 : Prefix := ⟨[[8,6,2],[5,3,2],[3,0,1],[4,1,2],[7,6,3],[9,6,1],[0,4,5],[4],[0],[5]],[7,8,9]⟩
private def p344 : Prefix := ⟨[[7,6,2],[5,3,2],[3,0,1],[4,1,2],[9,6,3],[8,6,1],[0,4,5],[0],[5],[4]],[7,8,9]⟩
private def p345 : Prefix := ⟨[[7,6,2],[5,3,2],[3,0,1],[4,1,2],[8,6,3],[9,6,1],[0,4,5],[0],[4],[5]],[7,8,9]⟩
private def p346 : Prefix := ⟨[[9,6,2],[4,3,2],[3,0,1],[5,1,2],[8,6,1],[7,6,3],[0,4,5],[5],[4],[0]],[7,8,9]⟩
private def p347 : Prefix := ⟨[[8,6,2],[4,3,2],[3,0,1],[5,1,2],[9,6,1],[7,6,3],[0,4,5],[5],[0],[4]],[7,8,9]⟩
private def p348 : Prefix := ⟨[[9,6,2],[4,3,2],[3,0,1],[5,1,2],[7,6,1],[8,6,3],[0,4,5],[4],[5],[0]],[7,8,9]⟩
private def p349 : Prefix := ⟨[[8,6,2],[4,3,2],[3,0,1],[5,1,2],[7,6,1],[9,6,3],[0,4,5],[4],[0],[5]],[7,8,9]⟩
private def p350 : Prefix := ⟨[[7,6,2],[4,3,2],[3,0,1],[5,1,2],[9,6,1],[8,6,3],[0,4,5],[0],[5],[4]],[7,8,9]⟩
private def p351 : Prefix := ⟨[[7,6,2],[4,3,2],[3,0,1],[5,1,2],[8,6,1],[9,6,3],[0,4,5],[0],[4],[5]],[7,8,9]⟩
private def p352 : Prefix := ⟨[[5,3,2],[9,6,2],[3,0,1],[4,0,2],[8,6,3],[7,6,0],[1,4,5],[5],[4],[1]],[7,8,9]⟩
private def p353 : Prefix := ⟨[[5,3,2],[8,6,2],[3,0,1],[4,0,2],[9,6,3],[7,6,0],[1,4,5],[5],[1],[4]],[7,8,9]⟩
private def p354 : Prefix := ⟨[[5,3,2],[9,6,2],[3,0,1],[4,0,2],[7,6,3],[8,6,0],[1,4,5],[4],[5],[1]],[7,8,9]⟩
private def p355 : Prefix := ⟨[[5,3,2],[8,6,2],[3,0,1],[4,0,2],[7,6,3],[9,6,0],[1,4,5],[4],[1],[5]],[7,8,9]⟩
private def p356 : Prefix := ⟨[[5,3,2],[7,6,2],[3,0,1],[4,0,2],[9,6,3],[8,6,0],[1,4,5],[1],[5],[4]],[7,8,9]⟩
private def p357 : Prefix := ⟨[[5,3,2],[7,6,2],[3,0,1],[4,0,2],[8,6,3],[9,6,0],[1,4,5],[1],[4],[5]],[7,8,9]⟩
private def p358 : Prefix := ⟨[[4,3,2],[9,6,2],[3,0,1],[5,0,2],[8,6,0],[7,6,3],[1,4,5],[5],[4],[1]],[7,8,9]⟩
private def p359 : Prefix := ⟨[[4,3,2],[8,6,2],[3,0,1],[5,0,2],[9,6,0],[7,6,3],[1,4,5],[5],[1],[4]],[7,8,9]⟩
private def p360 : Prefix := ⟨[[4,3,2],[9,6,2],[3,0,1],[5,0,2],[7,6,0],[8,6,3],[1,4,5],[4],[5],[1]],[7,8,9]⟩
private def p361 : Prefix := ⟨[[4,3,2],[8,6,2],[3,0,1],[5,0,2],[7,6,0],[9,6,3],[1,4,5],[4],[1],[5]],[7,8,9]⟩
private def p362 : Prefix := ⟨[[4,3,2],[7,6,2],[3,0,1],[5,0,2],[9,6,0],[8,6,3],[1,4,5],[1],[5],[4]],[7,8,9]⟩
private def p363 : Prefix := ⟨[[4,3,2],[7,6,2],[3,0,1],[5,0,2],[8,6,0],[9,6,3],[1,4,5],[1],[4],[5]],[7,8,9]⟩
private def p364 : Prefix := ⟨[[5,3,1],[4,3,0],[9,6,3],[0,1,2],[8,6,1],[7,6,0],[2,4,5],[5],[4],[2]],[7,8,9]⟩
private def p365 : Prefix := ⟨[[5,3,1],[4,3,0],[8,6,3],[0,1,2],[9,6,1],[7,6,0],[2,4,5],[5],[2],[4]],[7,8,9]⟩
private def p366 : Prefix := ⟨[[5,3,1],[4,3,0],[9,6,3],[0,1,2],[7,6,1],[8,6,0],[2,4,5],[4],[5],[2]],[7,8,9]⟩
private def p367 : Prefix := ⟨[[5,3,1],[4,3,0],[8,6,3],[0,1,2],[7,6,1],[9,6,0],[2,4,5],[4],[2],[5]],[7,8,9]⟩
private def p368 : Prefix := ⟨[[5,3,1],[4,3,0],[7,6,3],[0,1,2],[9,6,1],[8,6,0],[2,4,5],[2],[5],[4]],[7,8,9]⟩
private def p369 : Prefix := ⟨[[5,3,1],[4,3,0],[7,6,3],[0,1,2],[8,6,1],[9,6,0],[2,4,5],[2],[4],[5]],[7,8,9]⟩
private def p370 : Prefix := ⟨[[4,3,1],[5,3,0],[9,6,3],[0,1,2],[8,6,0],[7,6,1],[2,4,5],[5],[4],[2]],[7,8,9]⟩
private def p371 : Prefix := ⟨[[4,3,1],[5,3,0],[8,6,3],[0,1,2],[9,6,0],[7,6,1],[2,4,5],[5],[2],[4]],[7,8,9]⟩
private def p372 : Prefix := ⟨[[4,3,1],[5,3,0],[9,6,3],[0,1,2],[7,6,0],[8,6,1],[2,4,5],[4],[5],[2]],[7,8,9]⟩
private def p373 : Prefix := ⟨[[4,3,1],[5,3,0],[8,6,3],[0,1,2],[7,6,0],[9,6,1],[2,4,5],[4],[2],[5]],[7,8,9]⟩
private def p374 : Prefix := ⟨[[4,3,1],[5,3,0],[7,6,3],[0,1,2],[9,6,0],[8,6,1],[2,4,5],[2],[5],[4]],[7,8,9]⟩
private def p375 : Prefix := ⟨[[4,3,1],[5,3,0],[7,6,3],[0,1,2],[8,6,0],[9,6,1],[2,4,5],[2],[4],[5]],[7,8,9]⟩
private def p376 : Prefix := ⟨[[9,6,1],[3,2,0],[5,3,1],[4,1,2],[8,6,3],[7,6,2],[0,4,5],[5],[4],[0]],[7,8,9]⟩
private def p377 : Prefix := ⟨[[8,6,1],[3,2,0],[5,3,1],[4,1,2],[9,6,3],[7,6,2],[0,4,5],[5],[0],[4]],[7,8,9]⟩
private def p378 : Prefix := ⟨[[9,6,1],[3,2,0],[5,3,1],[4,1,2],[7,6,3],[8,6,2],[0,4,5],[4],[5],[0]],[7,8,9]⟩
private def p379 : Prefix := ⟨[[8,6,1],[3,2,0],[5,3,1],[4,1,2],[7,6,3],[9,6,2],[0,4,5],[4],[0],[5]],[7,8,9]⟩
private def p380 : Prefix := ⟨[[7,6,1],[3,2,0],[5,3,1],[4,1,2],[9,6,3],[8,6,2],[0,4,5],[0],[5],[4]],[7,8,9]⟩
private def p381 : Prefix := ⟨[[7,6,1],[3,2,0],[5,3,1],[4,1,2],[8,6,3],[9,6,2],[0,4,5],[0],[4],[5]],[7,8,9]⟩
private def p382 : Prefix := ⟨[[9,6,1],[3,2,0],[4,3,1],[5,1,2],[8,6,2],[7,6,3],[0,4,5],[5],[4],[0]],[7,8,9]⟩
private def p383 : Prefix := ⟨[[8,6,1],[3,2,0],[4,3,1],[5,1,2],[9,6,2],[7,6,3],[0,4,5],[5],[0],[4]],[7,8,9]⟩
private def p384 : Prefix := ⟨[[9,6,1],[3,2,0],[4,3,1],[5,1,2],[7,6,2],[8,6,3],[0,4,5],[4],[5],[0]],[7,8,9]⟩
private def p385 : Prefix := ⟨[[8,6,1],[3,2,0],[4,3,1],[5,1,2],[7,6,2],[9,6,3],[0,4,5],[4],[0],[5]],[7,8,9]⟩
private def p386 : Prefix := ⟨[[7,6,1],[3,2,0],[4,3,1],[5,1,2],[9,6,2],[8,6,3],[0,4,5],[0],[5],[4]],[7,8,9]⟩
private def p387 : Prefix := ⟨[[7,6,1],[3,2,0],[4,3,1],[5,1,2],[8,6,2],[9,6,3],[0,4,5],[0],[4],[5]],[7,8,9]⟩
private def p388 : Prefix := ⟨[[5,3,1],[3,2,0],[9,6,1],[4,0,1],[8,6,3],[7,6,0],[2,4,5],[5],[4],[2]],[7,8,9]⟩
private def p389 : Prefix := ⟨[[5,3,1],[3,2,0],[8,6,1],[4,0,1],[9,6,3],[7,6,0],[2,4,5],[5],[2],[4]],[7,8,9]⟩
private def p390 : Prefix := ⟨[[5,3,1],[3,2,0],[9,6,1],[4,0,1],[7,6,3],[8,6,0],[2,4,5],[4],[5],[2]],[7,8,9]⟩
private def p391 : Prefix := ⟨[[5,3,1],[3,2,0],[8,6,1],[4,0,1],[7,6,3],[9,6,0],[2,4,5],[4],[2],[5]],[7,8,9]⟩
private def p392 : Prefix := ⟨[[5,3,1],[3,2,0],[7,6,1],[4,0,1],[9,6,3],[8,6,0],[2,4,5],[2],[5],[4]],[7,8,9]⟩
private def p393 : Prefix := ⟨[[5,3,1],[3,2,0],[7,6,1],[4,0,1],[8,6,3],[9,6,0],[2,4,5],[2],[4],[5]],[7,8,9]⟩
private def p394 : Prefix := ⟨[[4,3,1],[3,2,0],[9,6,1],[5,0,1],[8,6,0],[7,6,3],[2,4,5],[5],[4],[2]],[7,8,9]⟩
private def p395 : Prefix := ⟨[[4,3,1],[3,2,0],[8,6,1],[5,0,1],[9,6,0],[7,6,3],[2,4,5],[5],[2],[4]],[7,8,9]⟩
private def p396 : Prefix := ⟨[[4,3,1],[3,2,0],[9,6,1],[5,0,1],[7,6,0],[8,6,3],[2,4,5],[4],[5],[2]],[7,8,9]⟩
private def p397 : Prefix := ⟨[[4,3,1],[3,2,0],[8,6,1],[5,0,1],[7,6,0],[9,6,3],[2,4,5],[4],[2],[5]],[7,8,9]⟩
private def p398 : Prefix := ⟨[[4,3,1],[3,2,0],[7,6,1],[5,0,1],[9,6,0],[8,6,3],[2,4,5],[2],[5],[4]],[7,8,9]⟩
private def p399 : Prefix := ⟨[[4,3,1],[3,2,0],[7,6,1],[5,0,1],[8,6,0],[9,6,3],[2,4,5],[2],[4],[5]],[7,8,9]⟩
private def p400 : Prefix := ⟨[[3,2,1],[9,6,0],[5,3,0],[4,0,2],[8,6,3],[7,6,2],[1,4,5],[5],[4],[1]],[7,8,9]⟩
private def p401 : Prefix := ⟨[[3,2,1],[8,6,0],[5,3,0],[4,0,2],[9,6,3],[7,6,2],[1,4,5],[5],[1],[4]],[7,8,9]⟩
private def p402 : Prefix := ⟨[[3,2,1],[9,6,0],[5,3,0],[4,0,2],[7,6,3],[8,6,2],[1,4,5],[4],[5],[1]],[7,8,9]⟩
private def p403 : Prefix := ⟨[[3,2,1],[8,6,0],[5,3,0],[4,0,2],[7,6,3],[9,6,2],[1,4,5],[4],[1],[5]],[7,8,9]⟩
private def p404 : Prefix := ⟨[[3,2,1],[7,6,0],[5,3,0],[4,0,2],[9,6,3],[8,6,2],[1,4,5],[1],[5],[4]],[7,8,9]⟩
private def p405 : Prefix := ⟨[[3,2,1],[7,6,0],[5,3,0],[4,0,2],[8,6,3],[9,6,2],[1,4,5],[1],[4],[5]],[7,8,9]⟩
private def p406 : Prefix := ⟨[[3,2,1],[9,6,0],[4,3,0],[5,0,2],[8,6,2],[7,6,3],[1,4,5],[5],[4],[1]],[7,8,9]⟩
private def p407 : Prefix := ⟨[[3,2,1],[8,6,0],[4,3,0],[5,0,2],[9,6,2],[7,6,3],[1,4,5],[5],[1],[4]],[7,8,9]⟩
private def p408 : Prefix := ⟨[[3,2,1],[9,6,0],[4,3,0],[5,0,2],[7,6,2],[8,6,3],[1,4,5],[4],[5],[1]],[7,8,9]⟩
private def p409 : Prefix := ⟨[[3,2,1],[8,6,0],[4,3,0],[5,0,2],[7,6,2],[9,6,3],[1,4,5],[4],[1],[5]],[7,8,9]⟩
private def p410 : Prefix := ⟨[[3,2,1],[7,6,0],[4,3,0],[5,0,2],[9,6,2],[8,6,3],[1,4,5],[1],[5],[4]],[7,8,9]⟩
private def p411 : Prefix := ⟨[[3,2,1],[7,6,0],[4,3,0],[5,0,2],[8,6,2],[9,6,3],[1,4,5],[1],[4],[5]],[7,8,9]⟩
private def p412 : Prefix := ⟨[[3,2,1],[5,3,0],[9,6,0],[4,0,1],[8,6,3],[7,6,1],[2,4,5],[5],[4],[2]],[7,8,9]⟩
private def p413 : Prefix := ⟨[[3,2,1],[5,3,0],[8,6,0],[4,0,1],[9,6,3],[7,6,1],[2,4,5],[5],[2],[4]],[7,8,9]⟩
private def p414 : Prefix := ⟨[[3,2,1],[5,3,0],[9,6,0],[4,0,1],[7,6,3],[8,6,1],[2,4,5],[4],[5],[2]],[7,8,9]⟩
private def p415 : Prefix := ⟨[[3,2,1],[5,3,0],[8,6,0],[4,0,1],[7,6,3],[9,6,1],[2,4,5],[4],[2],[5]],[7,8,9]⟩
private def p416 : Prefix := ⟨[[3,2,1],[5,3,0],[7,6,0],[4,0,1],[9,6,3],[8,6,1],[2,4,5],[2],[5],[4]],[7,8,9]⟩
private def p417 : Prefix := ⟨[[3,2,1],[5,3,0],[7,6,0],[4,0,1],[8,6,3],[9,6,1],[2,4,5],[2],[4],[5]],[7,8,9]⟩
private def p418 : Prefix := ⟨[[3,2,1],[4,3,0],[9,6,0],[5,0,1],[8,6,1],[7,6,3],[2,4,5],[5],[4],[2]],[7,8,9]⟩
private def p419 : Prefix := ⟨[[3,2,1],[4,3,0],[8,6,0],[5,0,1],[9,6,1],[7,6,3],[2,4,5],[5],[2],[4]],[7,8,9]⟩
private def p420 : Prefix := ⟨[[3,2,1],[4,3,0],[9,6,0],[5,0,1],[7,6,1],[8,6,3],[2,4,5],[4],[5],[2]],[7,8,9]⟩
private def p421 : Prefix := ⟨[[3,2,1],[4,3,0],[8,6,0],[5,0,1],[7,6,1],[9,6,3],[2,4,5],[4],[2],[5]],[7,8,9]⟩
private def p422 : Prefix := ⟨[[3,2,1],[4,3,0],[7,6,0],[5,0,1],[9,6,1],[8,6,3],[2,4,5],[2],[5],[4]],[7,8,9]⟩
private def p423 : Prefix := ⟨[[3,2,1],[4,3,0],[7,6,0],[5,0,1],[8,6,1],[9,6,3],[2,4,5],[2],[4],[5]],[7,8,9]⟩
private def p424 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[9,6,2],[8,6,1],[7,6,0],[3,4,5],[5],[4],[3]],[7,8,9]⟩
private def p425 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[8,6,2],[9,6,1],[7,6,0],[3,4,5],[5],[3],[4]],[7,8,9]⟩
private def p426 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[9,6,2],[7,6,1],[8,6,0],[3,4,5],[4],[5],[3]],[7,8,9]⟩
private def p427 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[8,6,2],[7,6,1],[9,6,0],[3,4,5],[4],[3],[5]],[7,8,9]⟩
private def p428 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[7,6,2],[9,6,1],[8,6,0],[3,4,5],[3],[5],[4]],[7,8,9]⟩
private def p429 : Prefix := ⟨[[5,2,1],[4,2,0],[3,0,1],[7,6,2],[8,6,1],[9,6,0],[3,4,5],[3],[4],[5]],[7,8,9]⟩
private def p430 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[9,6,2],[8,6,0],[7,6,1],[3,4,5],[5],[4],[3]],[7,8,9]⟩
private def p431 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[8,6,2],[9,6,0],[7,6,1],[3,4,5],[5],[3],[4]],[7,8,9]⟩
private def p432 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[9,6,2],[7,6,0],[8,6,1],[3,4,5],[4],[5],[3]],[7,8,9]⟩
private def p433 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[8,6,2],[7,6,0],[9,6,1],[3,4,5],[4],[3],[5]],[7,8,9]⟩
private def p434 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[7,6,2],[9,6,0],[8,6,1],[3,4,5],[3],[5],[4]],[7,8,9]⟩
private def p435 : Prefix := ⟨[[4,2,1],[5,2,0],[3,0,1],[7,6,2],[8,6,0],[9,6,1],[3,4,5],[3],[4],[5]],[7,8,9]⟩
private def p436 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[9,6,1],[8,6,2],[7,6,0],[3,4,5],[5],[4],[3]],[7,8,9]⟩
private def p437 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[8,6,1],[9,6,2],[7,6,0],[3,4,5],[5],[3],[4]],[7,8,9]⟩
private def p438 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[9,6,1],[7,6,2],[8,6,0],[3,4,5],[4],[5],[3]],[7,8,9]⟩
private def p439 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[8,6,1],[7,6,2],[9,6,0],[3,4,5],[4],[3],[5]],[7,8,9]⟩
private def p440 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[7,6,1],[9,6,2],[8,6,0],[3,4,5],[3],[5],[4]],[7,8,9]⟩
private def p441 : Prefix := ⟨[[5,2,1],[3,2,0],[4,0,1],[7,6,1],[8,6,2],[9,6,0],[3,4,5],[3],[4],[5]],[7,8,9]⟩
private def p442 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[9,6,1],[8,6,0],[7,6,2],[3,4,5],[5],[4],[3]],[7,8,9]⟩
private def p443 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[8,6,1],[9,6,0],[7,6,2],[3,4,5],[5],[3],[4]],[7,8,9]⟩
private def p444 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[9,6,1],[7,6,0],[8,6,2],[3,4,5],[4],[5],[3]],[7,8,9]⟩
private def p445 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[8,6,1],[7,6,0],[9,6,2],[3,4,5],[4],[3],[5]],[7,8,9]⟩
private def p446 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[7,6,1],[9,6,0],[8,6,2],[3,4,5],[3],[5],[4]],[7,8,9]⟩
private def p447 : Prefix := ⟨[[4,2,1],[3,2,0],[5,0,1],[7,6,1],[8,6,0],[9,6,2],[3,4,5],[3],[4],[5]],[7,8,9]⟩
private def p448 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[9,6,0],[8,6,2],[7,6,1],[3,4,5],[5],[4],[3]],[7,8,9]⟩
private def p449 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[8,6,0],[9,6,2],[7,6,1],[3,4,5],[5],[3],[4]],[7,8,9]⟩
private def p450 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[9,6,0],[7,6,2],[8,6,1],[3,4,5],[4],[5],[3]],[7,8,9]⟩
private def p451 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[8,6,0],[7,6,2],[9,6,1],[3,4,5],[4],[3],[5]],[7,8,9]⟩
private def p452 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[7,6,0],[9,6,2],[8,6,1],[3,4,5],[3],[5],[4]],[7,8,9]⟩
private def p453 : Prefix := ⟨[[3,2,1],[5,2,0],[4,0,1],[7,6,0],[8,6,2],[9,6,1],[3,4,5],[3],[4],[5]],[7,8,9]⟩
private def p454 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[9,6,0],[8,6,1],[7,6,2],[3,4,5],[5],[4],[3]],[7,8,9]⟩
private def p455 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[8,6,0],[9,6,1],[7,6,2],[3,4,5],[5],[3],[4]],[7,8,9]⟩
private def p456 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[9,6,0],[7,6,1],[8,6,2],[3,4,5],[4],[5],[3]],[7,8,9]⟩
private def p457 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[8,6,0],[7,6,1],[9,6,2],[3,4,5],[4],[3],[5]],[7,8,9]⟩
private def p458 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[7,6,0],[9,6,1],[8,6,2],[3,4,5],[3],[5],[4]],[7,8,9]⟩
private def p459 : Prefix := ⟨[[3,2,1],[4,2,0],[5,0,1],[7,6,0],[8,6,1],[9,6,2],[3,4,5],[3],[4],[5]],[7,8,9]⟩
private theorem c0 : (next p0).filter clean = [p1] := by decide +kernel
private theorem c1 : (next p1).filter clean = [p2,p3] := by decide +kernel
private theorem c2 : (next p2).filter clean = [p4,p5,p6,p7] := by decide +kernel
private theorem c3 : (next p3).filter clean = [p8,p9,p10,p11] := by decide +kernel
private theorem c4 : (next p4).filter clean = [p12] := by decide +kernel
private theorem c5 : (next p5).filter clean = [p13] := by decide +kernel
private theorem c6 : (next p6).filter clean = [p14] := by decide +kernel
private theorem c7 : (next p7).filter clean = [p15,p16,p17] := by decide +kernel
private theorem c8 : (next p8).filter clean = [p18] := by decide +kernel
private theorem c9 : (next p9).filter clean = [p19,p20,p21] := by decide +kernel
private theorem c10 : (next p10).filter clean = [p22,p23,p24] := by decide +kernel
private theorem c11 : (next p11).filter clean = [p25,p26,p27] := by decide +kernel
private theorem c12 : (next p12).filter clean = [] := by decide +kernel
private theorem c13 : (next p13).filter clean = [p28,p29] := by decide +kernel
private theorem c14 : (next p14).filter clean = [p30,p31] := by decide +kernel
private theorem c15 : (next p15).filter clean = [] := by decide +kernel
private theorem c16 : (next p16).filter clean = [p32,p33] := by decide +kernel
private theorem c17 : (next p17).filter clean = [p34,p35] := by decide +kernel
private theorem c18 : (next p18).filter clean = [p36,p37] := by decide +kernel
private theorem c19 : (next p19).filter clean = [] := by decide +kernel
private theorem c20 : (next p20).filter clean = [p38,p39] := by decide +kernel
private theorem c21 : (next p21).filter clean = [p40,p41] := by decide +kernel
private theorem c22 : (next p22).filter clean = [] := by decide +kernel
private theorem c23 : (next p23).filter clean = [p42,p43] := by decide +kernel
private theorem c24 : (next p24).filter clean = [p44,p45] := by decide +kernel
private theorem c25 : (next p25).filter clean = [p46,p47] := by decide +kernel
private theorem c26 : (next p26).filter clean = [p48,p49] := by decide +kernel
private theorem c27 : (next p27).filter clean = [p50,p51] := by decide +kernel
private theorem c28 : (next p28).filter clean = [p52] := by decide +kernel
private theorem c29 : (next p29).filter clean = [p53] := by decide +kernel
private theorem c30 : (next p30).filter clean = [p54] := by decide +kernel
private theorem c31 : (next p31).filter clean = [p55] := by decide +kernel
private theorem c32 : (next p32).filter clean = [p56] := by decide +kernel
private theorem c33 : (next p33).filter clean = [p57] := by decide +kernel
private theorem c34 : (next p34).filter clean = [p58] := by decide +kernel
private theorem c35 : (next p35).filter clean = [p59] := by decide +kernel
private theorem c36 : (next p36).filter clean = [p60] := by decide +kernel
private theorem c37 : (next p37).filter clean = [p61] := by decide +kernel
private theorem c38 : (next p38).filter clean = [p62] := by decide +kernel
private theorem c39 : (next p39).filter clean = [p63] := by decide +kernel
private theorem c40 : (next p40).filter clean = [p64] := by decide +kernel
private theorem c41 : (next p41).filter clean = [p65] := by decide +kernel
private theorem c42 : (next p42).filter clean = [p66] := by decide +kernel
private theorem c43 : (next p43).filter clean = [p67] := by decide +kernel
private theorem c44 : (next p44).filter clean = [p68] := by decide +kernel
private theorem c45 : (next p45).filter clean = [p69] := by decide +kernel
private theorem c46 : (next p46).filter clean = [p70] := by decide +kernel
private theorem c47 : (next p47).filter clean = [p71] := by decide +kernel
private theorem c48 : (next p48).filter clean = [p72] := by decide +kernel
private theorem c49 : (next p49).filter clean = [p73] := by decide +kernel
private theorem c50 : (next p50).filter clean = [p74] := by decide +kernel
private theorem c51 : (next p51).filter clean = [p75] := by decide +kernel
private theorem c52 : (next p52).filter clean = [p76] := by decide +kernel
private theorem c53 : (next p53).filter clean = [p77] := by decide +kernel
private theorem c54 : (next p54).filter clean = [p78] := by decide +kernel
private theorem c55 : (next p55).filter clean = [p79] := by decide +kernel
private theorem c56 : (next p56).filter clean = [p80] := by decide +kernel
private theorem c57 : (next p57).filter clean = [p81] := by decide +kernel
private theorem c58 : (next p58).filter clean = [p82] := by decide +kernel
private theorem c59 : (next p59).filter clean = [p83] := by decide +kernel
private theorem c60 : (next p60).filter clean = [p84] := by decide +kernel
private theorem c61 : (next p61).filter clean = [p85] := by decide +kernel
private theorem c62 : (next p62).filter clean = [p86] := by decide +kernel
private theorem c63 : (next p63).filter clean = [p87] := by decide +kernel
private theorem c64 : (next p64).filter clean = [p88] := by decide +kernel
private theorem c65 : (next p65).filter clean = [p89] := by decide +kernel
private theorem c66 : (next p66).filter clean = [p90] := by decide +kernel
private theorem c67 : (next p67).filter clean = [p91] := by decide +kernel
private theorem c68 : (next p68).filter clean = [p92] := by decide +kernel
private theorem c69 : (next p69).filter clean = [p93] := by decide +kernel
private theorem c70 : (next p70).filter clean = [p94] := by decide +kernel
private theorem c71 : (next p71).filter clean = [p95] := by decide +kernel
private theorem c72 : (next p72).filter clean = [p96] := by decide +kernel
private theorem c73 : (next p73).filter clean = [p97] := by decide +kernel
private theorem c74 : (next p74).filter clean = [p98] := by decide +kernel
private theorem c75 : (next p75).filter clean = [p99] := by decide +kernel
private theorem c76 : (next p76).filter clean = [p100,p101,p102] := by decide +kernel
private theorem c77 : (next p77).filter clean = [p103,p104,p105] := by decide +kernel
private theorem c78 : (next p78).filter clean = [p106,p107,p108] := by decide +kernel
private theorem c79 : (next p79).filter clean = [p109,p110,p111] := by decide +kernel
private theorem c80 : (next p80).filter clean = [p112,p113,p114] := by decide +kernel
private theorem c81 : (next p81).filter clean = [p115,p116,p117] := by decide +kernel
private theorem c82 : (next p82).filter clean = [p118,p119,p120] := by decide +kernel
private theorem c83 : (next p83).filter clean = [p121,p122,p123] := by decide +kernel
private theorem c84 : (next p84).filter clean = [p124,p125,p126] := by decide +kernel
private theorem c85 : (next p85).filter clean = [p127,p128,p129] := by decide +kernel
private theorem c86 : (next p86).filter clean = [p130,p131,p132] := by decide +kernel
private theorem c87 : (next p87).filter clean = [p133,p134,p135] := by decide +kernel
private theorem c88 : (next p88).filter clean = [p136,p137,p138] := by decide +kernel
private theorem c89 : (next p89).filter clean = [p139,p140,p141] := by decide +kernel
private theorem c90 : (next p90).filter clean = [p142,p143,p144] := by decide +kernel
private theorem c91 : (next p91).filter clean = [p145,p146,p147] := by decide +kernel
private theorem c92 : (next p92).filter clean = [p148,p149,p150] := by decide +kernel
private theorem c93 : (next p93).filter clean = [p151,p152,p153] := by decide +kernel
private theorem c94 : (next p94).filter clean = [p154,p155,p156] := by decide +kernel
private theorem c95 : (next p95).filter clean = [p157,p158,p159] := by decide +kernel
private theorem c96 : (next p96).filter clean = [p160,p161,p162] := by decide +kernel
private theorem c97 : (next p97).filter clean = [p163,p164,p165] := by decide +kernel
private theorem c98 : (next p98).filter clean = [p166,p167,p168] := by decide +kernel
private theorem c99 : (next p99).filter clean = [p169,p170,p171] := by decide +kernel
private theorem c100 : (next p100).filter clean = [p172,p173] := by decide +kernel
private theorem c101 : (next p101).filter clean = [p174,p175] := by decide +kernel
private theorem c102 : (next p102).filter clean = [p176,p177] := by decide +kernel
private theorem c103 : (next p103).filter clean = [p178,p179] := by decide +kernel
private theorem c104 : (next p104).filter clean = [p180,p181] := by decide +kernel
private theorem c105 : (next p105).filter clean = [p182,p183] := by decide +kernel
private theorem c106 : (next p106).filter clean = [p184,p185] := by decide +kernel
private theorem c107 : (next p107).filter clean = [p186,p187] := by decide +kernel
private theorem c108 : (next p108).filter clean = [p188,p189] := by decide +kernel
private theorem c109 : (next p109).filter clean = [p190,p191] := by decide +kernel
private theorem c110 : (next p110).filter clean = [p192,p193] := by decide +kernel
private theorem c111 : (next p111).filter clean = [p194,p195] := by decide +kernel
private theorem c112 : (next p112).filter clean = [p196,p197] := by decide +kernel
private theorem c113 : (next p113).filter clean = [p198,p199] := by decide +kernel
private theorem c114 : (next p114).filter clean = [p200,p201] := by decide +kernel
private theorem c115 : (next p115).filter clean = [p202,p203] := by decide +kernel
private theorem c116 : (next p116).filter clean = [p204,p205] := by decide +kernel
private theorem c117 : (next p117).filter clean = [p206,p207] := by decide +kernel
private theorem c118 : (next p118).filter clean = [p208,p209] := by decide +kernel
private theorem c119 : (next p119).filter clean = [p210,p211] := by decide +kernel
private theorem c120 : (next p120).filter clean = [p212,p213] := by decide +kernel
private theorem c121 : (next p121).filter clean = [p214,p215] := by decide +kernel
private theorem c122 : (next p122).filter clean = [p216,p217] := by decide +kernel
private theorem c123 : (next p123).filter clean = [p218,p219] := by decide +kernel
private theorem c124 : (next p124).filter clean = [p220,p221] := by decide +kernel
private theorem c125 : (next p125).filter clean = [p222,p223] := by decide +kernel
private theorem c126 : (next p126).filter clean = [p224,p225] := by decide +kernel
private theorem c127 : (next p127).filter clean = [p226,p227] := by decide +kernel
private theorem c128 : (next p128).filter clean = [p228,p229] := by decide +kernel
private theorem c129 : (next p129).filter clean = [p230,p231] := by decide +kernel
private theorem c130 : (next p130).filter clean = [p232,p233] := by decide +kernel
private theorem c131 : (next p131).filter clean = [p234,p235] := by decide +kernel
private theorem c132 : (next p132).filter clean = [p236,p237] := by decide +kernel
private theorem c133 : (next p133).filter clean = [p238,p239] := by decide +kernel
private theorem c134 : (next p134).filter clean = [p240,p241] := by decide +kernel
private theorem c135 : (next p135).filter clean = [p242,p243] := by decide +kernel
private theorem c136 : (next p136).filter clean = [p244,p245] := by decide +kernel
private theorem c137 : (next p137).filter clean = [p246,p247] := by decide +kernel
private theorem c138 : (next p138).filter clean = [p248,p249] := by decide +kernel
private theorem c139 : (next p139).filter clean = [p250,p251] := by decide +kernel
private theorem c140 : (next p140).filter clean = [p252,p253] := by decide +kernel
private theorem c141 : (next p141).filter clean = [p254,p255] := by decide +kernel
private theorem c142 : (next p142).filter clean = [p256,p257] := by decide +kernel
private theorem c143 : (next p143).filter clean = [p258,p259] := by decide +kernel
private theorem c144 : (next p144).filter clean = [p260,p261] := by decide +kernel
private theorem c145 : (next p145).filter clean = [p262,p263] := by decide +kernel
private theorem c146 : (next p146).filter clean = [p264,p265] := by decide +kernel
private theorem c147 : (next p147).filter clean = [p266,p267] := by decide +kernel
private theorem c148 : (next p148).filter clean = [p268,p269] := by decide +kernel
private theorem c149 : (next p149).filter clean = [p270,p271] := by decide +kernel
private theorem c150 : (next p150).filter clean = [p272,p273] := by decide +kernel
private theorem c151 : (next p151).filter clean = [p274,p275] := by decide +kernel
private theorem c152 : (next p152).filter clean = [p276,p277] := by decide +kernel
private theorem c153 : (next p153).filter clean = [p278,p279] := by decide +kernel
private theorem c154 : (next p154).filter clean = [p280,p281] := by decide +kernel
private theorem c155 : (next p155).filter clean = [p282,p283] := by decide +kernel
private theorem c156 : (next p156).filter clean = [p284,p285] := by decide +kernel
private theorem c157 : (next p157).filter clean = [p286,p287] := by decide +kernel
private theorem c158 : (next p158).filter clean = [p288,p289] := by decide +kernel
private theorem c159 : (next p159).filter clean = [p290,p291] := by decide +kernel
private theorem c160 : (next p160).filter clean = [p292,p293] := by decide +kernel
private theorem c161 : (next p161).filter clean = [p294,p295] := by decide +kernel
private theorem c162 : (next p162).filter clean = [p296,p297] := by decide +kernel
private theorem c163 : (next p163).filter clean = [p298,p299] := by decide +kernel
private theorem c164 : (next p164).filter clean = [p300,p301] := by decide +kernel
private theorem c165 : (next p165).filter clean = [p302,p303] := by decide +kernel
private theorem c166 : (next p166).filter clean = [p304,p305] := by decide +kernel
private theorem c167 : (next p167).filter clean = [p306,p307] := by decide +kernel
private theorem c168 : (next p168).filter clean = [p308,p309] := by decide +kernel
private theorem c169 : (next p169).filter clean = [p310,p311] := by decide +kernel
private theorem c170 : (next p170).filter clean = [p312,p313] := by decide +kernel
private theorem c171 : (next p171).filter clean = [p314,p315] := by decide +kernel
private theorem c172 : (next p172).filter clean = [p316] := by decide +kernel
private theorem c173 : (next p173).filter clean = [p317] := by decide +kernel
private theorem c174 : (next p174).filter clean = [p318] := by decide +kernel
private theorem c175 : (next p175).filter clean = [p319] := by decide +kernel
private theorem c176 : (next p176).filter clean = [p320] := by decide +kernel
private theorem c177 : (next p177).filter clean = [p321] := by decide +kernel
private theorem c178 : (next p178).filter clean = [p322] := by decide +kernel
private theorem c179 : (next p179).filter clean = [p323] := by decide +kernel
private theorem c180 : (next p180).filter clean = [p324] := by decide +kernel
private theorem c181 : (next p181).filter clean = [p325] := by decide +kernel
private theorem c182 : (next p182).filter clean = [p326] := by decide +kernel
private theorem c183 : (next p183).filter clean = [p327] := by decide +kernel
private theorem c184 : (next p184).filter clean = [p328] := by decide +kernel
private theorem c185 : (next p185).filter clean = [p329] := by decide +kernel
private theorem c186 : (next p186).filter clean = [p330] := by decide +kernel
private theorem c187 : (next p187).filter clean = [p331] := by decide +kernel
private theorem c188 : (next p188).filter clean = [p332] := by decide +kernel
private theorem c189 : (next p189).filter clean = [p333] := by decide +kernel
private theorem c190 : (next p190).filter clean = [p334] := by decide +kernel
private theorem c191 : (next p191).filter clean = [p335] := by decide +kernel
private theorem c192 : (next p192).filter clean = [p336] := by decide +kernel
private theorem c193 : (next p193).filter clean = [p337] := by decide +kernel
private theorem c194 : (next p194).filter clean = [p338] := by decide +kernel
private theorem c195 : (next p195).filter clean = [p339] := by decide +kernel
private theorem c196 : (next p196).filter clean = [p340] := by decide +kernel
private theorem c197 : (next p197).filter clean = [p341] := by decide +kernel
private theorem c198 : (next p198).filter clean = [p342] := by decide +kernel
private theorem c199 : (next p199).filter clean = [p343] := by decide +kernel
private theorem c200 : (next p200).filter clean = [p344] := by decide +kernel
private theorem c201 : (next p201).filter clean = [p345] := by decide +kernel
private theorem c202 : (next p202).filter clean = [p346] := by decide +kernel
private theorem c203 : (next p203).filter clean = [p347] := by decide +kernel
private theorem c204 : (next p204).filter clean = [p348] := by decide +kernel
private theorem c205 : (next p205).filter clean = [p349] := by decide +kernel
private theorem c206 : (next p206).filter clean = [p350] := by decide +kernel
private theorem c207 : (next p207).filter clean = [p351] := by decide +kernel
private theorem c208 : (next p208).filter clean = [p352] := by decide +kernel
private theorem c209 : (next p209).filter clean = [p353] := by decide +kernel
private theorem c210 : (next p210).filter clean = [p354] := by decide +kernel
private theorem c211 : (next p211).filter clean = [p355] := by decide +kernel
private theorem c212 : (next p212).filter clean = [p356] := by decide +kernel
private theorem c213 : (next p213).filter clean = [p357] := by decide +kernel
private theorem c214 : (next p214).filter clean = [p358] := by decide +kernel
private theorem c215 : (next p215).filter clean = [p359] := by decide +kernel
private theorem c216 : (next p216).filter clean = [p360] := by decide +kernel
private theorem c217 : (next p217).filter clean = [p361] := by decide +kernel
private theorem c218 : (next p218).filter clean = [p362] := by decide +kernel
private theorem c219 : (next p219).filter clean = [p363] := by decide +kernel
private theorem c220 : (next p220).filter clean = [p364] := by decide +kernel
private theorem c221 : (next p221).filter clean = [p365] := by decide +kernel
private theorem c222 : (next p222).filter clean = [p366] := by decide +kernel
private theorem c223 : (next p223).filter clean = [p367] := by decide +kernel
private theorem c224 : (next p224).filter clean = [p368] := by decide +kernel
private theorem c225 : (next p225).filter clean = [p369] := by decide +kernel
private theorem c226 : (next p226).filter clean = [p370] := by decide +kernel
private theorem c227 : (next p227).filter clean = [p371] := by decide +kernel
private theorem c228 : (next p228).filter clean = [p372] := by decide +kernel
private theorem c229 : (next p229).filter clean = [p373] := by decide +kernel
private theorem c230 : (next p230).filter clean = [p374] := by decide +kernel
private theorem c231 : (next p231).filter clean = [p375] := by decide +kernel
private theorem c232 : (next p232).filter clean = [p376] := by decide +kernel
private theorem c233 : (next p233).filter clean = [p377] := by decide +kernel
private theorem c234 : (next p234).filter clean = [p378] := by decide +kernel
private theorem c235 : (next p235).filter clean = [p379] := by decide +kernel
private theorem c236 : (next p236).filter clean = [p380] := by decide +kernel
private theorem c237 : (next p237).filter clean = [p381] := by decide +kernel
private theorem c238 : (next p238).filter clean = [p382] := by decide +kernel
private theorem c239 : (next p239).filter clean = [p383] := by decide +kernel
private theorem c240 : (next p240).filter clean = [p384] := by decide +kernel
private theorem c241 : (next p241).filter clean = [p385] := by decide +kernel
private theorem c242 : (next p242).filter clean = [p386] := by decide +kernel
private theorem c243 : (next p243).filter clean = [p387] := by decide +kernel
private theorem c244 : (next p244).filter clean = [p388] := by decide +kernel
private theorem c245 : (next p245).filter clean = [p389] := by decide +kernel
private theorem c246 : (next p246).filter clean = [p390] := by decide +kernel
private theorem c247 : (next p247).filter clean = [p391] := by decide +kernel
private theorem c248 : (next p248).filter clean = [p392] := by decide +kernel
private theorem c249 : (next p249).filter clean = [p393] := by decide +kernel
private theorem c250 : (next p250).filter clean = [p394] := by decide +kernel
private theorem c251 : (next p251).filter clean = [p395] := by decide +kernel
private theorem c252 : (next p252).filter clean = [p396] := by decide +kernel
private theorem c253 : (next p253).filter clean = [p397] := by decide +kernel
private theorem c254 : (next p254).filter clean = [p398] := by decide +kernel
private theorem c255 : (next p255).filter clean = [p399] := by decide +kernel
private theorem c256 : (next p256).filter clean = [p400] := by decide +kernel
private theorem c257 : (next p257).filter clean = [p401] := by decide +kernel
private theorem c258 : (next p258).filter clean = [p402] := by decide +kernel
private theorem c259 : (next p259).filter clean = [p403] := by decide +kernel
private theorem c260 : (next p260).filter clean = [p404] := by decide +kernel
private theorem c261 : (next p261).filter clean = [p405] := by decide +kernel
private theorem c262 : (next p262).filter clean = [p406] := by decide +kernel
private theorem c263 : (next p263).filter clean = [p407] := by decide +kernel
private theorem c264 : (next p264).filter clean = [p408] := by decide +kernel
private theorem c265 : (next p265).filter clean = [p409] := by decide +kernel
private theorem c266 : (next p266).filter clean = [p410] := by decide +kernel
private theorem c267 : (next p267).filter clean = [p411] := by decide +kernel
private theorem c268 : (next p268).filter clean = [p412] := by decide +kernel
private theorem c269 : (next p269).filter clean = [p413] := by decide +kernel
private theorem c270 : (next p270).filter clean = [p414] := by decide +kernel
private theorem c271 : (next p271).filter clean = [p415] := by decide +kernel
private theorem c272 : (next p272).filter clean = [p416] := by decide +kernel
private theorem c273 : (next p273).filter clean = [p417] := by decide +kernel
private theorem c274 : (next p274).filter clean = [p418] := by decide +kernel
private theorem c275 : (next p275).filter clean = [p419] := by decide +kernel
private theorem c276 : (next p276).filter clean = [p420] := by decide +kernel
private theorem c277 : (next p277).filter clean = [p421] := by decide +kernel
private theorem c278 : (next p278).filter clean = [p422] := by decide +kernel
private theorem c279 : (next p279).filter clean = [p423] := by decide +kernel
private theorem c280 : (next p280).filter clean = [p424] := by decide +kernel
private theorem c281 : (next p281).filter clean = [p425] := by decide +kernel
private theorem c282 : (next p282).filter clean = [p426] := by decide +kernel
private theorem c283 : (next p283).filter clean = [p427] := by decide +kernel
private theorem c284 : (next p284).filter clean = [p428] := by decide +kernel
private theorem c285 : (next p285).filter clean = [p429] := by decide +kernel
private theorem c286 : (next p286).filter clean = [p430] := by decide +kernel
private theorem c287 : (next p287).filter clean = [p431] := by decide +kernel
private theorem c288 : (next p288).filter clean = [p432] := by decide +kernel
private theorem c289 : (next p289).filter clean = [p433] := by decide +kernel
private theorem c290 : (next p290).filter clean = [p434] := by decide +kernel
private theorem c291 : (next p291).filter clean = [p435] := by decide +kernel
private theorem c292 : (next p292).filter clean = [p436] := by decide +kernel
private theorem c293 : (next p293).filter clean = [p437] := by decide +kernel
private theorem c294 : (next p294).filter clean = [p438] := by decide +kernel
private theorem c295 : (next p295).filter clean = [p439] := by decide +kernel
private theorem c296 : (next p296).filter clean = [p440] := by decide +kernel
private theorem c297 : (next p297).filter clean = [p441] := by decide +kernel
private theorem c298 : (next p298).filter clean = [p442] := by decide +kernel
private theorem c299 : (next p299).filter clean = [p443] := by decide +kernel
private theorem c300 : (next p300).filter clean = [p444] := by decide +kernel
private theorem c301 : (next p301).filter clean = [p445] := by decide +kernel
private theorem c302 : (next p302).filter clean = [p446] := by decide +kernel
private theorem c303 : (next p303).filter clean = [p447] := by decide +kernel
private theorem c304 : (next p304).filter clean = [p448] := by decide +kernel
private theorem c305 : (next p305).filter clean = [p449] := by decide +kernel
private theorem c306 : (next p306).filter clean = [p450] := by decide +kernel
private theorem c307 : (next p307).filter clean = [p451] := by decide +kernel
private theorem c308 : (next p308).filter clean = [p452] := by decide +kernel
private theorem c309 : (next p309).filter clean = [p453] := by decide +kernel
private theorem c310 : (next p310).filter clean = [p454] := by decide +kernel
private theorem c311 : (next p311).filter clean = [p455] := by decide +kernel
private theorem c312 : (next p312).filter clean = [p456] := by decide +kernel
private theorem c313 : (next p313).filter clean = [p457] := by decide +kernel
private theorem c314 : (next p314).filter clean = [p458] := by decide +kernel
private theorem c315 : (next p315).filter clean = [p459] := by decide +kernel
private theorem c316 : (next p316).filter clean = [] := by decide +kernel
private theorem c317 : (next p317).filter clean = [] := by decide +kernel
private theorem c318 : (next p318).filter clean = [] := by decide +kernel
private theorem c319 : (next p319).filter clean = [] := by decide +kernel
private theorem c320 : (next p320).filter clean = [] := by decide +kernel
private theorem c321 : (next p321).filter clean = [] := by decide +kernel
private theorem c322 : (next p322).filter clean = [] := by decide +kernel
private theorem c323 : (next p323).filter clean = [] := by decide +kernel
private theorem c324 : (next p324).filter clean = [] := by decide +kernel
private theorem c325 : (next p325).filter clean = [] := by decide +kernel
private theorem c326 : (next p326).filter clean = [] := by decide +kernel
private theorem c327 : (next p327).filter clean = [] := by decide +kernel
private theorem c328 : (next p328).filter clean = [] := by decide +kernel
private theorem c329 : (next p329).filter clean = [] := by decide +kernel
private theorem c330 : (next p330).filter clean = [] := by decide +kernel
private theorem c331 : (next p331).filter clean = [] := by decide +kernel
private theorem c332 : (next p332).filter clean = [] := by decide +kernel
private theorem c333 : (next p333).filter clean = [] := by decide +kernel
private theorem c334 : (next p334).filter clean = [] := by decide +kernel
private theorem c335 : (next p335).filter clean = [] := by decide +kernel
private theorem c336 : (next p336).filter clean = [] := by decide +kernel
private theorem c337 : (next p337).filter clean = [] := by decide +kernel
private theorem c338 : (next p338).filter clean = [] := by decide +kernel
private theorem c339 : (next p339).filter clean = [] := by decide +kernel
private theorem c340 : (next p340).filter clean = [] := by decide +kernel
private theorem c341 : (next p341).filter clean = [] := by decide +kernel
private theorem c342 : (next p342).filter clean = [] := by decide +kernel
private theorem c343 : (next p343).filter clean = [] := by decide +kernel
private theorem c344 : (next p344).filter clean = [] := by decide +kernel
private theorem c345 : (next p345).filter clean = [] := by decide +kernel
private theorem c346 : (next p346).filter clean = [] := by decide +kernel
private theorem c347 : (next p347).filter clean = [] := by decide +kernel
private theorem c348 : (next p348).filter clean = [] := by decide +kernel
private theorem c349 : (next p349).filter clean = [] := by decide +kernel
private theorem c350 : (next p350).filter clean = [] := by decide +kernel
private theorem c351 : (next p351).filter clean = [] := by decide +kernel
private theorem c352 : (next p352).filter clean = [] := by decide +kernel
private theorem c353 : (next p353).filter clean = [] := by decide +kernel
private theorem c354 : (next p354).filter clean = [] := by decide +kernel
private theorem c355 : (next p355).filter clean = [] := by decide +kernel
private theorem c356 : (next p356).filter clean = [] := by decide +kernel
private theorem c357 : (next p357).filter clean = [] := by decide +kernel
private theorem c358 : (next p358).filter clean = [] := by decide +kernel
private theorem c359 : (next p359).filter clean = [] := by decide +kernel
private theorem c360 : (next p360).filter clean = [] := by decide +kernel
private theorem c361 : (next p361).filter clean = [] := by decide +kernel
private theorem c362 : (next p362).filter clean = [] := by decide +kernel
private theorem c363 : (next p363).filter clean = [] := by decide +kernel
private theorem c364 : (next p364).filter clean = [] := by decide +kernel
private theorem c365 : (next p365).filter clean = [] := by decide +kernel
private theorem c366 : (next p366).filter clean = [] := by decide +kernel
private theorem c367 : (next p367).filter clean = [] := by decide +kernel
private theorem c368 : (next p368).filter clean = [] := by decide +kernel
private theorem c369 : (next p369).filter clean = [] := by decide +kernel
private theorem c370 : (next p370).filter clean = [] := by decide +kernel
private theorem c371 : (next p371).filter clean = [] := by decide +kernel
private theorem c372 : (next p372).filter clean = [] := by decide +kernel
private theorem c373 : (next p373).filter clean = [] := by decide +kernel
private theorem c374 : (next p374).filter clean = [] := by decide +kernel
private theorem c375 : (next p375).filter clean = [] := by decide +kernel
private theorem c376 : (next p376).filter clean = [] := by decide +kernel
private theorem c377 : (next p377).filter clean = [] := by decide +kernel
private theorem c378 : (next p378).filter clean = [] := by decide +kernel
private theorem c379 : (next p379).filter clean = [] := by decide +kernel
private theorem c380 : (next p380).filter clean = [] := by decide +kernel
private theorem c381 : (next p381).filter clean = [] := by decide +kernel
private theorem c382 : (next p382).filter clean = [] := by decide +kernel
private theorem c383 : (next p383).filter clean = [] := by decide +kernel
private theorem c384 : (next p384).filter clean = [] := by decide +kernel
private theorem c385 : (next p385).filter clean = [] := by decide +kernel
private theorem c386 : (next p386).filter clean = [] := by decide +kernel
private theorem c387 : (next p387).filter clean = [] := by decide +kernel
private theorem c388 : (next p388).filter clean = [] := by decide +kernel
private theorem c389 : (next p389).filter clean = [] := by decide +kernel
private theorem c390 : (next p390).filter clean = [] := by decide +kernel
private theorem c391 : (next p391).filter clean = [] := by decide +kernel
private theorem c392 : (next p392).filter clean = [] := by decide +kernel
private theorem c393 : (next p393).filter clean = [] := by decide +kernel
private theorem c394 : (next p394).filter clean = [] := by decide +kernel
private theorem c395 : (next p395).filter clean = [] := by decide +kernel
private theorem c396 : (next p396).filter clean = [] := by decide +kernel
private theorem c397 : (next p397).filter clean = [] := by decide +kernel
private theorem c398 : (next p398).filter clean = [] := by decide +kernel
private theorem c399 : (next p399).filter clean = [] := by decide +kernel
private theorem c400 : (next p400).filter clean = [] := by decide +kernel
private theorem c401 : (next p401).filter clean = [] := by decide +kernel
private theorem c402 : (next p402).filter clean = [] := by decide +kernel
private theorem c403 : (next p403).filter clean = [] := by decide +kernel
private theorem c404 : (next p404).filter clean = [] := by decide +kernel
private theorem c405 : (next p405).filter clean = [] := by decide +kernel
private theorem c406 : (next p406).filter clean = [] := by decide +kernel
private theorem c407 : (next p407).filter clean = [] := by decide +kernel
private theorem c408 : (next p408).filter clean = [] := by decide +kernel
private theorem c409 : (next p409).filter clean = [] := by decide +kernel
private theorem c410 : (next p410).filter clean = [] := by decide +kernel
private theorem c411 : (next p411).filter clean = [] := by decide +kernel
private theorem c412 : (next p412).filter clean = [] := by decide +kernel
private theorem c413 : (next p413).filter clean = [] := by decide +kernel
private theorem c414 : (next p414).filter clean = [] := by decide +kernel
private theorem c415 : (next p415).filter clean = [] := by decide +kernel
private theorem c416 : (next p416).filter clean = [] := by decide +kernel
private theorem c417 : (next p417).filter clean = [] := by decide +kernel
private theorem c418 : (next p418).filter clean = [] := by decide +kernel
private theorem c419 : (next p419).filter clean = [] := by decide +kernel
private theorem c420 : (next p420).filter clean = [] := by decide +kernel
private theorem c421 : (next p421).filter clean = [] := by decide +kernel
private theorem c422 : (next p422).filter clean = [] := by decide +kernel
private theorem c423 : (next p423).filter clean = [] := by decide +kernel
private theorem c424 : (next p424).filter clean = [] := by decide +kernel
private theorem c425 : (next p425).filter clean = [] := by decide +kernel
private theorem c426 : (next p426).filter clean = [] := by decide +kernel
private theorem c427 : (next p427).filter clean = [] := by decide +kernel
private theorem c428 : (next p428).filter clean = [] := by decide +kernel
private theorem c429 : (next p429).filter clean = [] := by decide +kernel
private theorem c430 : (next p430).filter clean = [] := by decide +kernel
private theorem c431 : (next p431).filter clean = [] := by decide +kernel
private theorem c432 : (next p432).filter clean = [] := by decide +kernel
private theorem c433 : (next p433).filter clean = [] := by decide +kernel
private theorem c434 : (next p434).filter clean = [] := by decide +kernel
private theorem c435 : (next p435).filter clean = [] := by decide +kernel
private theorem c436 : (next p436).filter clean = [] := by decide +kernel
private theorem c437 : (next p437).filter clean = [] := by decide +kernel
private theorem c438 : (next p438).filter clean = [] := by decide +kernel
private theorem c439 : (next p439).filter clean = [] := by decide +kernel
private theorem c440 : (next p440).filter clean = [] := by decide +kernel
private theorem c441 : (next p441).filter clean = [] := by decide +kernel
private theorem c442 : (next p442).filter clean = [] := by decide +kernel
private theorem c443 : (next p443).filter clean = [] := by decide +kernel
private theorem c444 : (next p444).filter clean = [] := by decide +kernel
private theorem c445 : (next p445).filter clean = [] := by decide +kernel
private theorem c446 : (next p446).filter clean = [] := by decide +kernel
private theorem c447 : (next p447).filter clean = [] := by decide +kernel
private theorem c448 : (next p448).filter clean = [] := by decide +kernel
private theorem c449 : (next p449).filter clean = [] := by decide +kernel
private theorem c450 : (next p450).filter clean = [] := by decide +kernel
private theorem c451 : (next p451).filter clean = [] := by decide +kernel
private theorem c452 : (next p452).filter clean = [] := by decide +kernel
private theorem c453 : (next p453).filter clean = [] := by decide +kernel
private theorem c454 : (next p454).filter clean = [] := by decide +kernel
private theorem c455 : (next p455).filter clean = [] := by decide +kernel
private theorem c456 : (next p456).filter clean = [] := by decide +kernel
private theorem c457 : (next p457).filter clean = [] := by decide +kernel
private theorem c458 : (next p458).filter clean = [] := by decide +kernel
private theorem c459 : (next p459).filter clean = [] := by decide +kernel
private theorem a0 : layer 0 = [p0] := rfl
private theorem a1 : layer 1 = [p1] := by
  rw [show 1 = 0+1 from rfl, layer, a0, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c0, List.nil_append, List.cons_append]
private theorem a2 : layer 2 = [p2,p3] := by
  rw [show 2 = 1+1 from rfl, layer, a1, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c1, List.nil_append, List.cons_append]
private theorem a3 : layer 3 = [p4,p5,p6,p7,p8,p9,p10,p11] := by
  rw [show 3 = 2+1 from rfl, layer, a2, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c2,c3, List.nil_append, List.cons_append]
private theorem a4 : layer 4 = [p12,p13,p14,p15,p16,p17,p18,p19,p20,p21,p22,p23,p24,p25,p26,p27] := by
  rw [show 4 = 3+1 from rfl, layer, a3, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c4,c5,c6,c7,c8,c9,c10,c11, List.nil_append, List.cons_append]
private theorem a5 : layer 5 = [p28,p29,p30,p31,p32,p33,p34,p35,p36,p37,p38,p39,p40,p41,p42,p43,p44,p45,p46,p47,p48,p49,p50,p51] := by
  rw [show 5 = 4+1 from rfl, layer, a4, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c12,c13,c14,c15,c16,c17,c18,c19,c20,c21,c22,c23,c24,c25,c26,c27, List.nil_append, List.cons_append]
private theorem a6 : layer 6 = [p52,p53,p54,p55,p56,p57,p58,p59,p60,p61,p62,p63,p64,p65,p66,p67,p68,p69,p70,p71,p72,p73,p74,p75] := by
  rw [show 6 = 5+1 from rfl, layer, a5, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c28,c29,c30,c31,c32,c33,c34,c35,c36,c37,c38,c39,c40,c41,c42,c43,c44,c45,c46,c47,c48,c49,c50,c51, List.nil_append, List.cons_append]
private theorem a7 : layer 7 = [p76,p77,p78,p79,p80,p81,p82,p83,p84,p85,p86,p87,p88,p89,p90,p91,p92,p93,p94,p95,p96,p97,p98,p99] := by
  rw [show 7 = 6+1 from rfl, layer, a6, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c52,c53,c54,c55,c56,c57,c58,c59,c60,c61,c62,c63,c64,c65,c66,c67,c68,c69,c70,c71,c72,c73,c74,c75, List.nil_append, List.cons_append]
private theorem a8 : layer 8 = [p100,p101,p102,p103,p104,p105,p106,p107,p108,p109,p110,p111,p112,p113,p114,p115,p116,p117,p118,p119,p120,p121,p122,p123,p124,p125,p126,p127,p128,p129,p130,p131,p132,p133,p134,p135,p136,p137,p138,p139,p140,p141,p142,p143,p144,p145,p146,p147,p148,p149,p150,p151,p152,p153,p154,p155,p156,p157,p158,p159,p160,p161,p162,p163,p164,p165,p166,p167,p168,p169,p170,p171] := by
  rw [show 8 = 7+1 from rfl, layer, a7, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c76,c77,c78,c79,c80,c81,c82,c83,c84,c85,c86,c87,c88,c89,c90,c91,c92,c93,c94,c95,c96,c97,c98,c99, List.nil_append, List.cons_append]
private theorem a9 : layer 9 = [p172,p173,p174,p175,p176,p177,p178,p179,p180,p181,p182,p183,p184,p185,p186,p187,p188,p189,p190,p191,p192,p193,p194,p195,p196,p197,p198,p199,p200,p201,p202,p203,p204,p205,p206,p207,p208,p209,p210,p211,p212,p213,p214,p215,p216,p217,p218,p219,p220,p221,p222,p223,p224,p225,p226,p227,p228,p229,p230,p231,p232,p233,p234,p235,p236,p237,p238,p239,p240,p241,p242,p243,p244,p245,p246,p247,p248,p249,p250,p251,p252,p253,p254,p255,p256,p257,p258,p259,p260,p261,p262,p263,p264,p265,p266,p267,p268,p269,p270,p271,p272,p273,p274,p275,p276,p277,p278,p279,p280,p281,p282,p283,p284,p285,p286,p287,p288,p289,p290,p291,p292,p293,p294,p295,p296,p297,p298,p299,p300,p301,p302,p303,p304,p305,p306,p307,p308,p309,p310,p311,p312,p313,p314,p315] := by
  rw [show 9 = 8+1 from rfl, layer, a8, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c100,c101,c102,c103,c104,c105,c106,c107,c108,c109,c110,c111,c112,c113,c114,c115,c116,c117,c118,c119,c120,c121,c122,c123,c124,c125,c126,c127,c128,c129,c130,c131,c132,c133,c134,c135,c136,c137,c138,c139,c140,c141,c142,c143,c144,c145,c146,c147,c148,c149,c150,c151,c152,c153,c154,c155,c156,c157,c158,c159,c160,c161,c162,c163,c164,c165,c166,c167,c168,c169,c170,c171, List.nil_append, List.cons_append]
private theorem a10 : layer 10 = [p316,p317,p318,p319,p320,p321,p322,p323,p324,p325,p326,p327,p328,p329,p330,p331,p332,p333,p334,p335,p336,p337,p338,p339,p340,p341,p342,p343,p344,p345,p346,p347,p348,p349,p350,p351,p352,p353,p354,p355,p356,p357,p358,p359,p360,p361,p362,p363,p364,p365,p366,p367,p368,p369,p370,p371,p372,p373,p374,p375,p376,p377,p378,p379,p380,p381,p382,p383,p384,p385,p386,p387,p388,p389,p390,p391,p392,p393,p394,p395,p396,p397,p398,p399,p400,p401,p402,p403,p404,p405,p406,p407,p408,p409,p410,p411,p412,p413,p414,p415,p416,p417,p418,p419,p420,p421,p422,p423,p424,p425,p426,p427,p428,p429,p430,p431,p432,p433,p434,p435,p436,p437,p438,p439,p440,p441,p442,p443,p444,p445,p446,p447,p448,p449,p450,p451,p452,p453,p454,p455,p456,p457,p458,p459] := by
  rw [show 10 = 9+1 from rfl, layer, a9, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c172,c173,c174,c175,c176,c177,c178,c179,c180,c181,c182,c183,c184,c185,c186,c187,c188,c189,c190,c191,c192,c193,c194,c195,c196,c197,c198,c199,c200,c201,c202,c203,c204,c205,c206,c207,c208,c209,c210,c211,c212,c213,c214,c215,c216,c217,c218,c219,c220,c221,c222,c223,c224,c225,c226,c227,c228,c229,c230,c231,c232,c233,c234,c235,c236,c237,c238,c239,c240,c241,c242,c243,c244,c245,c246,c247,c248,c249,c250,c251,c252,c253,c254,c255,c256,c257,c258,c259,c260,c261,c262,c263,c264,c265,c266,c267,c268,c269,c270,c271,c272,c273,c274,c275,c276,c277,c278,c279,c280,c281,c282,c283,c284,c285,c286,c287,c288,c289,c290,c291,c292,c293,c294,c295,c296,c297,c298,c299,c300,c301,c302,c303,c304,c305,c306,c307,c308,c309,c310,c311,c312,c313,c314,c315, List.nil_append, List.cons_append]
private theorem a11 : layer 11 = [] := by
  rw [show 11 = 10+1 from rfl, layer, a10, List.filter_flatMap]
  simp only [List.flatMap_cons, List.flatMap_nil, c316,c317,c318,c319,c320,c321,c322,c323,c324,c325,c326,c327,c328,c329,c330,c331,c332,c333,c334,c335,c336,c337,c338,c339,c340,c341,c342,c343,c344,c345,c346,c347,c348,c349,c350,c351,c352,c353,c354,c355,c356,c357,c358,c359,c360,c361,c362,c363,c364,c365,c366,c367,c368,c369,c370,c371,c372,c373,c374,c375,c376,c377,c378,c379,c380,c381,c382,c383,c384,c385,c386,c387,c388,c389,c390,c391,c392,c393,c394,c395,c396,c397,c398,c399,c400,c401,c402,c403,c404,c405,c406,c407,c408,c409,c410,c411,c412,c413,c414,c415,c416,c417,c418,c419,c420,c421,c422,c423,c424,c425,c426,c427,c428,c429,c430,c431,c432,c433,c434,c435,c436,c437,c438,c439,c440,c441,c442,c443,c444,c445,c446,c447,c448,c449,c450,c451,c452,c453,c454,c455,c456,c457,c458,c459, List.nil_append, List.cons_append]
private theorem stops : layer 11 = [] := a11
private theorem open1 : (layer 1).all (fun p => !p.boundary.isEmpty) = true := by rw [a1]; decide +kernel
private theorem open2 : (layer 2).all (fun p => !p.boundary.isEmpty) = true := by rw [a2]; decide +kernel
private theorem open3 : (layer 3).all (fun p => !p.boundary.isEmpty) = true := by rw [a3]; decide +kernel
private theorem open4 : (layer 4).all (fun p => !p.boundary.isEmpty) = true := by rw [a4]; decide +kernel
private theorem open5 : (layer 5).all (fun p => !p.boundary.isEmpty) = true := by rw [a5]; decide +kernel
private theorem open6 : (layer 6).all (fun p => !p.boundary.isEmpty) = true := by rw [a6]; decide +kernel
private theorem open7 : (layer 7).all (fun p => !p.boundary.isEmpty) = true := by rw [a7]; decide +kernel
private theorem open8 : (layer 8).all (fun p => !p.boundary.isEmpty) = true := by rw [a8]; decide +kernel
private theorem open9 : (layer 9).all (fun p => !p.boundary.isEmpty) = true := by rw [a9]; decide +kernel
private theorem open10 : (layer 10).all (fun p => !p.boundary.isEmpty) = true := by rw [a10]; decide +kernel
private theorem unfinished : ∀ i : Fin 11, 0 < i.val →
    (layer i.val).all (fun p => !p.boundary.isEmpty) = true := by
  intro i hi
  have h := i.isLt
  have cases : i.val = 1 ∨ i.val = 2 ∨ i.val = 3 ∨ i.val = 4 ∨ i.val = 5 ∨ i.val = 6 ∨ i.val = 7 ∨ i.val = 8 ∨ i.val = 9 ∨ i.val = 10 := by omega
  rcases cases with h1 | h2 | h3 | h4 | h5 | h6 | h7 | h8 | h9 | h10
  · rw [h1]; exact open1
  · rw [h2]; exact open2
  · rw [h3]; exact open3
  · rw [h4]; exact open4
  · rw [h5]; exact open5
  · rw [h6]; exact open6
  · rw [h7]; exact open7
  · rw [h8]; exact open8
  · rw [h9]; exact open9
  · rw [h10]; exact open10
private theorem stopsAfter (r : Nat) : layer (11+r) = [] := by
  induction r with
  | zero => exact stops
  | succ r ih => simp [layer,ih]

/-- A nonempty finished width-three construction, or even its first eleven
vertices, already witnesses a cycle of length four or eight in the host. -/
theorem four_or_eight {host : Nat → Nat → Bool} {n : Nat} {p : Prefix}
    (history : BuildsIn host n p) (nonempty : 0 < n)
    (doneOrLong : p.boundary = [] ∨ 11 ≤ n) :
    ∃ xs : List Nat, smallCycle host xs = true := by
  apply Classical.byContradiction
  intro hn
  have hmem := inLayer (fun xs h => hn ⟨xs,h⟩) history
  by_cases long : 11 ≤ n
  · have hn' : n = 11+(n-11) := by omega
    rw [hn',stopsAfter] at hmem
    exact List.not_mem_nil hmem
  · have e : p.boundary = [] := doneOrLong.resolve_right long
    have h := List.all_eq_true.mp (unfinished ⟨n,by omega⟩ nonempty) p hmem
    simp [e] at h

end WidthThree
