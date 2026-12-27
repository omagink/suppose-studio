"""cbenv python gen.py [s1:3:seed ...]  -> sN/art/NN.png vertical stills; args redo given shots with a new seed"""
import sys, os, time, gc, torch
from scripts import S
from diffusers import AutoPipelineForText2Image
ST1="3d animated cartoon movie still, one cute stylized cartoon character with big round eyes, "
ST2="3d animated cartoon movie still, stylized, "
STP=", smooth cartoon shapes, cinematic lighting"
STO=", smooth stylized shapes, cinematic lighting, vibrant colors"
import re
PER=re.compile(r"boy|astronaut|explorer|man |girl|doctor|engineer")
torch.set_num_threads(2); jobs=[]
if len(sys.argv)>1:
    for a in sys.argv[1:]:
        k,i,sd=a.split(':'); jobs.append((k,int(i),int(sd)))
else:
    for k in S:
        for i in range(len(S[k]['L'])):
            if not os.path.exists(f'{k}/art/{i:02d}.png'): jobs.append((k,i,int(k[1])*100+i*7+5))
pipe=AutoPipelineForText2Image.from_pretrained("stabilityai/sdxl-turbo",torch_dtype=torch.float16,variant="fp16",low_cpu_mem_usage=True)
pipe.set_progress_bar_config(disable=True); emb=[]
pipe.text_encoder.float(); pipe.text_encoder_2.float()
with torch.no_grad():
    for k,i,sd in jobs:
        a,_,b,_=pipe.encode_prompt((ST1+S[k]['L'][i][1]+STP if PER.search(S[k]['L'][i][1]) else ST2+S[k]['L'][i][1]+STO),device="cpu",num_images_per_prompt=1,do_classifier_free_guidance=False); emb.append((a.clone(),b.clone()))
pipe.vae.float(); pipe.vae.config.force_upcast=False
import torch.nn as nn, torch.nn.functional as F, types, ctypes
f_=lambda p: None if p is None else p.float()
for m_ in pipe.unet.modules():
    if isinstance(m_,nn.Linear): m_.forward=types.MethodType(lambda s,x:F.linear(x.float(),f_(s.weight),f_(s.bias)),m_)
    elif isinstance(m_,nn.Conv2d): m_.forward=types.MethodType(lambda s,x:F.conv2d(x.float(),f_(s.weight),f_(s.bias),s.stride,s.padding,s.dilation,s.groups),m_)
for n_,m_ in pipe.unet.named_modules():
    if 'norm' in n_ or isinstance(m_,(torch.nn.GroupNorm,torch.nn.LayerNorm)): m_.float()
print('encoded',flush=True)
pipe.text_encoder=None; pipe.text_encoder_2=None; gc.collect(); ctypes.CDLL('libc.so.6').malloc_trim(0)
for (k,i,sd),(a,b) in zip(jobs,emb):
    t0=time.time(); os.makedirs(f'{k}/art',exist_ok=True)
    im=pipe(prompt_embeds=a,pooled_prompt_embeds=b,num_inference_steps=2,guidance_scale=0.0,width=512,height=912,generator=torch.Generator().manual_seed(sd)).images[0]
    im.save(f'{k}/art/tmp.png'); os.replace(f'{k}/art/tmp.png',f'{k}/art/{i:02d}.png' if len(sys.argv)<2 else f'{k}/art/{i:02d}_s{sd}.png'); print(k,i,round(time.time()-t0,1),flush=True)
print('GEN DONE',flush=True)
