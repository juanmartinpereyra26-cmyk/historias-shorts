import json
from pathlib import Path
from graphify.detect import detect
from graphify.extract import extract
from graphify.build import build_from_json
from graphify.cluster import cluster,score_all
from graphify.analyze import god_nodes,surprising_connections,suggest_questions
from graphify.report import generate
from graphify.export import to_json
from graphify.diagnostics import diagnose_extraction,format_diagnostic_report
R=Path('/home/user/historias-shorts/programa');O=Path('graphify-out')
d=detect(R)
for k in d['files']:
    if k!='code': d['files'][k]=[]
d['total_files']=len(d['files']['code'])
x=extract([Path(f) for f in d['files']['code']],cache_root=Path('/home/user'),root=R)
x.setdefault('hyperedges',[]);x['input_tokens']=x['output_tokens']=0
G=build_from_json(x,root=str(R),directed=False)
assert G.number_of_nodes()
c=cluster(G);co=score_all(G,c);L={i:f'Community {i}' for i in c}
g=god_nodes(G);s=surprising_connections(G,c);q=suggest_questions(G,c,L)
print('wrote',to_json(G,c,'graphify-out/graph.json',force=False))
(O/'GRAPH_REPORT.md').write_text(generate(G,c,co,L,g,s,d,{'input':0,'output':0},str(R),suggested_questions=q))
(O/'.graphify_extract.json').write_text(json.dumps(x));(O/'.graphify_detect.json').write_text(json.dumps(d))
(O/'.graphify_analysis.json').write_text(json.dumps({'communities':c,'cohesion':co,'gods':g,'surprises':s,'questions':q}))
print(d['total_files'],G.number_of_nodes(),G.number_of_edges(),len(c))
print(format_diagnostic_report(diagnose_extraction(x,directed=False,root=str(R)))[:1300])
for i,ns in list(c.items())[:45]:
    print(i,len(ns),round(co[i],2),sorted({(G.nodes[n].get('source_file')or'?')for n in ns})[:3],[G.nodes[n].get('label')for n in ns][:5])
