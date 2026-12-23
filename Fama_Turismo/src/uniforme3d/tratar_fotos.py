from PIL import Image;import numpy as np,os
S='/tmp/claude-0/s/241449977807/scratchpad/u3/';D='/home/user/Pasta-1/Fama_Turismo/Identidade_08/07_Uniforme/Fotos/';os.makedirs(D,exist_ok=True);os.makedirs(S+'p',exist_ok=True)
for a,b in(('uso','1_Polo_com_cracha_e_cordao'),('polo','2_Polo_frente_e_costas'),('camiseta','3_Camiseta_frente_e_costas'),('cracha','4_Crachas_e_cordao')):
    if not os.path.exists(S+f'f/{a}.png'):print('falta',a);continue
    x=np.asarray(Image.open(S+f'f/{a}.png').convert('RGB'))/255;w=np.percentile(x.max(2),99.5);g=1.0 if a=='camiseta' else .92
    y=np.clip(x/max(w,.86),0,1)**g;i=Image.fromarray((y*255+.5).astype('uint8'));i.save(D+b+'.jpg',quality=93,subsampling=0);i.save(S+f'p/{a}.png')
