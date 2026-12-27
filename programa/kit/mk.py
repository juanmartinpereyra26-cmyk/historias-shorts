# arma kit/base (una vez) a partir de los motores viejos
import re
g=open('../papa2/gen.py').read().replace("open('../papa/src.js')","open('../papa/src.js')")
i=g.index("N=open('escenas.js')");j=g.index("KEYS=");ex=g[:i]+g[i:j].split('\n',1)[1]
exec(ex)
def R(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:60]);return s.replace(a,b)
A=R(A,"const E={};const env=(n,bg,fog,f)=>{const s=new T.Scene();s.background=new T.Color(bg);if(fog)s.fog=new T.Fog(bg,...fog);f(s);s.updateMatrixWorld();E[n]=s};",
"const EF={},E=new Proxy({},{get:(o,n)=>o[n]||(EF[n]?(EF[n](o),o[n]):undefined)});const env=(n,bg,fog,f)=>{EF[n]=o=>{const s=new T.Scene();s.background=new T.Color(bg);if(fog)s.fog=new T.Fog(bg,...fog);f(s);s.updateMatrixWorld();o[n]=s}};")
P=open('../papa2/escenas.js').read();P=R(P,"function cript(c,t,o,ch=[]){","function cript(c,t,o,ch=[]){E.cripta;")
C=open('../camp/escenas.js').read();C=re.sub(r"\nconst dark=.*","",C);C=R(C,"const ring=(a)=>bells.forEach(b=>b.rotation.z=a);","");C=R(C,"const bells=[];","const bells=[];let RGA=0;const ring=a=>{RGA=a;bells.forEach(b=>b.rotation.z=a)};");C=R(C,"G.add(b);bells.push(b)","G.add(b);b.rotation.z=RGA;bells.push(b)")
q=open('../camp/planos.js').read().split('\n');C+='\n'+'\n'.join(l for l in q if l.startswith(('const mv','function cama','function conta')))
Hn=open('../hanoi/escenas.js').read().split('\n');Hn='\n'.join(l for l in Hn if not l.startswith(('const brass','function waves','const linterna','const dark')))
A=R(A,"if(c.hat=='cap'){","if(HATS[c.hat])HATS[c.hat](c);if(c.hat=='cap'){") if "c.hat=='cap'" in A else A
P=R(P,"if(c.hat=='cap'){","if(HATS[c.hat])HATS[c.hat](c);if(c.hat=='cap'){") if "c.hat=='cap'" in P else P
open('A.js','w').write('\n'.join([A,"const Y='#ffd23f',RR='#ff5a55',AZ='#7fdcff';",P,C,Hn]));open('B.js','w').write(B)
