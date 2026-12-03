"""Check the local-ring, barbell and theta certificates against the given Mathlib checkout."""
import os, pathlib,subprocess, sys
here=pathlib.Path(__file__).resolve().parent
math=pathlib.Path(sys.argv[1]).resolve()
lean=os.environ.get('LEAN','lean')
lake=os.environ.get('LAKE','lake')
query=subprocess.check_output([lake,'env',sys.executable,'-c','import os;print(os.environ["LEAN_PATH"])'],cwd=math,text=True)
paths=[str((math/p).resolve()) for p in query.strip().split(os.pathsep)]
env=dict(os.environ,LEAN_PATH=os.pathsep.join([str(here),*paths]))
for name in sys.argv[2:] or ['H7LocalRings','VoltageBarbell','VoltageTheta']:
 subprocess.run([lean,'-o',name+'.olean',name+'.lean'],cwd=here,env=env,check=True)
