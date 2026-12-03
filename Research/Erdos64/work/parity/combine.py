from pathlib import Path
here=Path(__file__).resolve().parent
parts=[here/x for x in ['ParityDescent.lean','DoubleCycle.lean','PairGraph.lean','IncidenceDescent.lean','BridgeDouble.lean','FinishDescent.lean','BipartiteWrapper.lean']]
imports=[]
bodies=[]
for part in parts:
    lines=part.read_text(encoding='utf-8').splitlines()
    imports.extend(s for s in lines if s.startswith('import ') and s not in imports)
    bodies.append('\n'.join(s for s in lines if not s.startswith('import ')).strip())
(here/'Combined.lean').write_text('\n'.join(imports)+'\n\n'+'\n\n'.join(bodies)+'\n',encoding='utf-8')
