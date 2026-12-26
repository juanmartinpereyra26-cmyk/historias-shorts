import sys,time,torch,numpy as np,soundfile as sf,json,types
torch.set_num_threads(int(sys.argv[2]))
from safetensors.torch import load_file
import chatterbox.mtl_tts as M
from chatterbox.models.t3.modules.t3_config import T3Config
D='mod/'
def load():
    ve=M.VoiceEncoder();ve.load_state_dict(load_file(D+'ve.safetensors'));ve.eval()
    t3=M.T3(T3Config.multilingual());t3.load_state_dict(load_file(D+'t3.safetensors'));t3.eval()
    g=M.S3Gen();print('s3gen',g.load_state_dict(load_file(D+'s3gen.safetensors'),strict=False));g.eval()
    return M.ChatterboxMultilingualTTS(t3,g,ve,M.MTLTokenizer(D+'tok.json'),'cpu',conds=M.Conditionals.load(D+'conds.pt'))
if __name__=='__main__':
    m=load();X=['¿Por qué sentaron a un papa muerto en el banquillo? Su enemigo lo sacó de la tumba, lo vistió de papa, y le gritó preguntas.','¿El veredicto? ¡Culpable!']
    for j in json.loads(sys.argv[1]):
        t=time.time();o=[];torch.manual_seed(j.get('seed',1))
        for x in X:o+=[m.generate(x,'es',audio_prompt_path=j.get('ref'),exaggeration=j['ex'],cfg_weight=j['cfg'],temperature=j.get('temp',.8))[0].numpy(),np.zeros(3600)]
        a=np.concatenate(o);sf.write(f"o_{j['n']}.wav",a,m.sr);print(j['n'],f'{len(a)/m.sr:.1f}s audio en {time.time()-t:.0f}s',flush=True)
