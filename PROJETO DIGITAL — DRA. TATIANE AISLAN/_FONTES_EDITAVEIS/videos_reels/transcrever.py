import sys, json, time, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[1], device="cpu", compute_type="int8", cpu_threads=4)
for name in sys.argv[2:]:
    t=time.time()
    raw=subprocess.run(["ffmpeg","-v","error","-i",f"audio/{name}.m4a","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
    audio=np.frombuffer(raw,dtype=np.float32)
    segs, info = m.transcribe(audio, language="pt", word_timestamps=True, vad_filter=False, beam_size=5,
        initial_prompt="Dra. Tatiane Aislan, cirurgiã-dentista, Salvador e Lauro de Freitas. Faceta em resina, siso, cárie, WhatsApp, link na bio.")
    out=[]
    for s in segs:
        out.append({"start":s.start,"end":s.end,"text":s.text,"words":[{"w":w.word,"s":w.start,"e":w.end,"p":w.probability} for w in s.words]})
    json.dump(out, open(f"trans/{name}.json","w"), ensure_ascii=False, indent=1)
    print(name, round(time.time()-t), "s", flush=True)
