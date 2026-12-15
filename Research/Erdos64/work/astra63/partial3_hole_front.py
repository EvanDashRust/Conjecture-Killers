"""Write one-hole width-three transfer matrices and seed records for independent reach calculations."""
from pathlib import Path
import sys
import partial3_defect_pole as h
import separator3_language as g
if __name__=="__main__":
    D=int(sys.argv[1]);h.D=g.D=D
    opts,seeds,mats,proof=h.families()
    text=[]
    for same,degs,ban,mat in sorted(mats):
        flat=[int(same),*degs,*ban,*(z for row in mat for z in row)]
        text.append(" ".join(map(str,flat)))
    Path(sys.argv[2]).write_text("\n".join(text)+"\n")
    print(len(mats),"physical transfer templates")
