import json
from collections import Counter
from pathlib import Path
from datetime import datetime,timezone
from graphify.build import build_from_json
from graphify.analyze import suggest_questions
from graphify.report import generate
from graphify.export import to_json
from graphify.detect import save_manifest
R='/home/user/historias-shorts/programa';O=Path('graphify-out')
J=lambda n:json.loads((O/n).read_text())
x=J('.graphify_extract.json');d=J('.graphify_detect.json');a=J('.graphify_analysis.json')
G=build_from_json(x,root=R,directed=False)
c={int(k):v for k,v in a['communities'].items()};co={int(k):v for k,v in a['cohesion'].items()}
P=dict(corea='Corea',seal='Navy SEAL',napo='Napoleón',alca='Alcatraz',cherno='Chernóbil',hiro='Hiroshima',dinov='Dinosaurios vivos',pompe='Pompeya',peste='Peste',trinch='Trincheras',apolo='Apolo 13',ever='Everest',papa='Papa',papa2='Papa historia',hanoi='Ratas',camp='Ataúd',cb='Voz Chatterbox',kit='Kit común',voz='Voz')
F={'escenas':'escenas','planos':'planos','nuevo':'dibujos nuevos','extra2':'dibujos extra','mejoras':'mejoras','mix':'mezcla de audio','src':'motor','A':'motor','kit':'kit de dibujo','cues':'sonidos','mkcues':'sonidos','r':'render','package':'dependencias','arma':'armado','voz':'voz','gen':'generar voz'}
L={};seen=Counter()
for i,ns in c.items():
    s=Counter(G.nodes[n].get('source_file') for n in ns if G.nodes[n].get('source_file')).most_common(1)
    if s:
        p=Path(s[0][0]).parts; proj=p[-2] if len(p)>1 else ''
        n=(P.get(proj,proj.capitalize())+': '+F.get(Path(p[-1]).stem,Path(p[-1]).stem)).strip(': ')
    else: n='Librerías externas'
    seen[n]+=1; L[i]=n+(f' {seen[n]}' if seen[n]>1 else '')
q=suggest_questions(G,c,L)
(O/'GRAPH_REPORT.md').write_text(generate(G,c,co,L,a['gods'],a['surprises'],d,{'input':0,'output':0},R,suggested_questions=q))
(O/'.graphify_labels.json').write_text(json.dumps({str(k):v for k,v in L.items()},ensure_ascii=False))
print(to_json(G,c,'graphify-out/graph.json',community_labels=L))
save_manifest(d['files'],root=R,scan_corpus=set(d['files']['code']))
(O/'cost.json').write_text(json.dumps({'runs':[{'date':datetime.now(timezone.utc).isoformat(),'input_tokens':0,'output_tokens':0,'files':246}],'total_input_tokens':0,'total_output_tokens':0}))
