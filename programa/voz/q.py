import torch,time,os
torch.set_num_threads(4)
from torch.ao.quantization import quantize_dynamic,per_channel_dynamic_qconfig as Q
from voxcpm import VoxCPM
def load(dit=True,lm=True):
    m=VoxCPM.from_pretrained('/tmp/claude-0/s/179303607406/scratchpad/voz/m2',load_denoiser=False,optimize=False,device='cpu');T=m.tts_model
    if lm:
        for n in('base_lm','residual_lm'):quantize_dynamic(getattr(T,n),{torch.nn.Linear:Q},inplace=True)
    if dit:quantize_dynamic(T.feat_decoder,{torch.nn.Linear:Q},inplace=True)
    if lm:quantize_dynamic(T.feat_encoder,{torch.nn.Linear:Q},inplace=True)
    return m
