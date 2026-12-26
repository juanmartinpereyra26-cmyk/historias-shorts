import sys;W=int(sys.argv[1]);sys.argv=['x','[]','2']
import torch,soundfile as sf,time
exec(open('gen.py').read().split("if __name__")[0])
L=dict(hook='¡Esta ciudad pagaba por matar ratas! Y la gente... ¡empezó a criarlas!',
ciudad='Hanói, mil novecientos dos. Los franceses gobiernan Vietnam, ¡y estrenan alcantarillas modernas!',
hotel='Pero para las ratas, ¡eso era un hotel de lujo!',
peste='Y las ratas podían traer algo mucho peor... ¡la peste!',
caza='Así que mandaron cazadores a las cloacas. En un solo día, ¡mataron más de veinte mil!',
oferta='Pero no alcanzaba. Entonces le ofrecieron dinero a todo el mundo: ¡un centavo por cada cola de rata!',
exito='Solo había que entregar la cola. ¡Y llegaron montones!',
raro='El plan parecía perfecto... Hasta que alguien vio ratas vivas, ¡sin cola!',
truco='¿Por qué? Porque les cortaban la cola y las soltaban, ¡para que tuvieran más crías!',
granja='Y en las afueras encontraron algo peor: ¡criaderos de ratas!',
fin='El gobierno canceló el premio. Moraleja: si pagas por un problema... ¡te van a fabricar más!')
m=load();m.prepare_conditionals('../papa/m_2_grave_misterio.wav',exaggeration=.85);print('listo',flush=True)
for i,(k,n) in enumerate([(k,n) for n in (0,1) for k in L]):
    if i%2!=W:continue
    torch.manual_seed(30+n);t=time.time();a=m.generate(L[k],'es',exaggeration=(.9,1.05)[n],cfg_weight=(.4,.35)[n])[0].numpy()
    sf.write(f'h/{k}_{n}.wav',a,m.sr);print('OK',k,n,round(len(a)/m.sr,1),round(time.time()-t),flush=True)
print('FIN',flush=True)
