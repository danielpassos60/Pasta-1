import json,sys,wave
import numpy as np
from faster_whisper import WhisperModel
arq,out,mod=sys.argv[1:4]
m=WhisperModel(mod,device='cpu',compute_type='int8',cpu_threads=4)
seg,_=m.transcribe(np.frombuffer(wave.open(arq).readframes(10**9),np.int16).astype(np.float32)/32768,language='pt',word_timestamps=True,beam_size=5,condition_on_previous_text=False,initial_prompt='Fama Turismo, Monte Sua Mala, ChatGPT, WhatsApp, Google Drive, crachás, reels, stories.')
W=[]
for s in seg:
    print(f'{s.start:7.2f} {s.end:7.2f} {s.text}',flush=True)
    W+=[[round(w.start,2),round(w.end,2),w.word.strip()] for w in s.words]
json.dump(W,open(out,'w'),ensure_ascii=False)
