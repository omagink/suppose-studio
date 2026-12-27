import glob,os,torch,sys
from transformers import pipeline
from PIL import Image
torch.set_num_threads(2); d=pipeline('depth-estimation',model='depth-anything/Depth-Anything-V2-Small-hf')
for f in sorted(glob.glob('s?/art/[0-9][0-9].png')):
    o=f[:-4]+'_d.jpg'
    if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(f): continue
    d(Image.open(f).convert('RGB'))['depth'].save(o,quality=95)
print('depth ok')
