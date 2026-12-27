# kword.py carpeta palabra : cuadro final donde se dice esa palabra
import json,subprocess,sys
d,p=sys.argv[1:3];B=f'/tmp/claude-0/s/179303607406/scratchpad/{d}/';j=json.load(open(B+'tl.json'));tl=j if isinstance(j,list) else j['tl']
t=[w[1]+.2 for l in tl for w in l['w'] if p in w[0].lower()][:3]
for i,x in enumerate(t):subprocess.run(['ffmpeg','-v','error','-y','-ss',str(x),'-i',B+'salida.mp4','-frames:v','1','-vf','scale=300:-1',B+f'k{i}.png'])
subprocess.run(f'cd {B};ffmpeg -v error -y -i k%d.png -vf tile={len(t)}x1 -frames:v 1 k.jpg;rm k[0-9].png',shell=True)
