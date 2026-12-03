import H7BMethods

set_option maxHeartbeats 0
set_option maxRecDepth 20000
namespace AbelianVoltage.H7B

def row000 : Row := row (-1) 0 (-1)

def row001 : Row := row (-1) 0 0

def row002 : Row := row (-1) 0 1

def row003 : Row := row (-1) 1 (-1)

def row004 : Row := row (-1) 1 0

def row005 : Row := row 0 (-1) (-1)

def row006 : Row := row 0 (-1) 0

def row007 : Row := row 0 (-1) 1

def row008 : Row := row 0 0 (-1)

def row009 : Row := row 0 0 0

def row010 : Row := row 0 0 1

def row011 : Row := row 0 1 (-1)

def row012 : Row := row 0 1 0

def row013 : Row := row 0 1 1

def row014 : Row := row 1 (-1) 0

def row015 : Row := row 1 0 0

def row016 : Row := row 1 0 1

def row017 : Row := row 1 1 0

def row018 : Row := row 2 (-1) 1

def basis0 : List Row := [row015, row012, row010]

def basis1 : List Row := [row016, row012]

def basis2 : List Row := [row015, row010]

def basis3 : List Row := [row015, row012]

def basis4 : List Row := [row015, row011]

def basis5 : List Row := [row014, row010]

def basis6 : List Row := [row012, row010]

def basis7 : List Row := []

def basis8 : List Row := [row016]

def basis9 : List Row := [row016, row013]

def basis10 : List Row := [row015]

def basis11 : List Row := [row010]

def gaps0 : List Row := [row001, row004, row006]

def gaps1 : List Row := [row000, row001, row008]

def gaps2 : List Row := [row003]

def gaps3 : List Row := [row006, row007, row008]

def kind0 : Pattern := ⟨(0, 3), row017, 0⟩

def kind1 : Pattern := ⟨(1, 4), row002, 0⟩

def kind2 : Pattern := ⟨(2, 5), row005, 1⟩

def kind3 : Pattern := ⟨(3, 4), row015, 0⟩

def kind4 : Pattern := ⟨(3, 5), row012, 1⟩

def kind5 : Pattern := ⟨(4, 5), row010, 2⟩

def coedges : List Pattern := [kind0, kind1, kind2, kind3, kind4, kind5]

theorem all_pivots : coedges.all (fun p => decide (p.weights p.pivot * p.weights p.pivot = 1)) = true := by decide +kernel

end AbelianVoltage.H7B
