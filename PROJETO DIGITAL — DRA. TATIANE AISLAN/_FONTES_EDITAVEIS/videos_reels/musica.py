# Trilhas calmas originais (síntese), uma por vídeo. Uso: python3 musica.py
import numpy as np, wave
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
SR = 48000
rng = np.random.default_rng(42)
mtof = lambda m: 440.0 * 2 ** ((m - 69) / 12)

def save(name, st):
    st = st / (np.abs(st).max() + 1e-9) * 0.9
    d = (np.clip(st, -1, 1) * 32767).astype(np.int16)
    with wave.open(f'sons/{name}.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.T.reshape(-1).tobytes() if False else np.ascontiguousarray(d).tobytes())

def lp(x, fc, order=2):
    return sosfilt(butter(order, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, order=2):
    return sosfilt(butter(order, fc, 'high', fs=SR, output='sos'), x)

def reverb(st, seg=2.8, wet=0.32, bright=5000, seed=1):
    n = int(seg * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed)
    out = np.zeros_like(st)
    for c in range(2):
        ir = r.standard_normal(n) * np.exp(-t * 6.9 / seg)
        ir = lp(ir, bright); ir[: int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR)); ir /= np.sqrt((ir ** 2).sum())
        out[:, c] = fftconvolve(st[:, c], ir)[: len(st)]
    return st * (1 - wet) + out * wet * 1.4

def add(buf, x, t0, pan=0.5, g=1.0):
    i = max(0, int(t0 * SR))
    if i >= len(buf): return
    x = x[: len(buf) - i]
    buf[i:i + len(x), 0] += x * g * np.sqrt(1 - pan); buf[i:i + len(x), 1] += x * g * np.sqrt(pan)

def piano(f, dur, vel=0.6):
    n = int((dur + 2.5) * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for k, a in enumerate([1, .55, .32, .18, .1, .06], 1):
        fk = f * k * np.sqrt(1 + 0.0004 * k * k)
        y += a * np.sin(2 * np.pi * fk * t) * np.exp(-t * (0.9 + 0.55 * k) * (f / 400) ** 0.35)
    rel = np.ones(n); off = int(dur * SR); rel[off:] = np.exp(-(t[off:] - dur) * 6)
    y *= rel * np.minimum(1, t / 0.004) * vel
    return lp(y, 2200 + 3000 * vel)

def epiano(f, dur, vel=0.6):  # piano elétrico (FM)
    n = int((dur + 1.8) * SR); t = np.arange(n) / SR
    idx = 1.6 * vel * np.exp(-t * 3.2) + 0.15
    y = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t))
    y += 0.12 * np.sin(2 * np.pi * 14 * f * t) * np.exp(-t * 22)  # "tine"
    rel = np.ones(n); off = int(dur * SR); rel[off:] = np.exp(-(t[off:] - dur) * 5)
    y *= np.exp(-t * 0.7) * rel * np.minimum(1, t / 0.003) * vel
    return y * (1 + 0.04 * np.sin(2 * np.pi * 5.2 * t))  # trêmolo leve

def pad(freqs, dur, att=1.6, rel=2.2, bright=1400, g=0.18):
    n = int((dur + rel) * SR); t = np.arange(n) / SR; y = np.zeros(n)
    for f in freqs:
        for d in (-0.08, 0.0, 0.09):
            ph = rng.uniform(0, 1)
            saw = 2 * ((f * (1 + d / 100) * t + ph) % 1) - 1
            y += saw
    env = np.minimum(1, t / att); off = int(dur * SR); env[off:] *= np.exp(-(t[off:] - dur) * 3 / rel)
    y = lp(y * env, bright, 2)
    return y * g / max(1, len(freqs))

def bell(f, vel=0.5):
    n = int(4.5 * SR); t = np.arange(n) / SR
    y = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * dc) for r, a, dc in [(1, 1, .8), (2.76, .45, 1.6), (5.4, .2, 3), (8.93, .08, 5)])
    return y * np.minimum(1, t / 0.002) * vel

def crackle(dur, g=0.02):
    n = int(dur * SR); x = np.zeros(n)
    idx = rng.integers(0, n, int(dur * 9)); x[idx] = rng.uniform(-1, 1, len(idx))
    hiss = lp(rng.standard_normal(n), 6000) * 0.04
    return hp(x + hiss, 700) * g

def shaker(vel=0.3):
    n = int(0.09 * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 6000, 4) * np.exp(-t * 55) * vel

def fim(buf, fade_in=1.2, fade_out=3.0):
    n = len(buf); a = int(fade_in * SR); b = int(fade_out * SR)
    buf[:a] *= np.linspace(0, 1, a)[:, None]; buf[-b:] *= np.linspace(1, 0, b)[:, None] ** 1.5
    return buf

def chord(root, kind):
    iv = {'maj9': [0, 4, 7, 11, 14], 'm9': [0, 3, 7, 10, 14], 'm7': [0, 3, 7, 10], 'maj7': [0, 4, 7, 11], '6': [0, 4, 7, 9], 'sus2': [0, 2, 7, 14], 'm11': [0, 3, 7, 10, 17], 'maj7s11': [0, 4, 7, 11, 18]}[kind]
    return [root + i for i in iv]

DUR = 86.0

# ---------- A · FACETAS: piano suave + pad (Fá maior, 70 bpm)
def trilha_facetas():
    bpm = 70; beat = 60 / bpm; bar = 4 * beat
    prog = [(53, 'maj9'), (57, 'm7'), (50, 'm9'), (46, 'maj7'), (53, 'maj9'), (45, 'm7'), (50, 'm9'), (48, 'sus2')]
    buf = np.zeros((int(DUR * SR) + SR * 4, 2)); nb = int(DUR / bar) + 1
    for b in range(nb):
        r, k = prog[b % len(prog)]; t0 = b * bar; ch = chord(r, k)
        add(buf, pad([mtof(n) for n in ch[:4]], bar, bright=1100, g=0.16), t0, 0.5)
        add(buf, piano(mtof(r - 12), bar * 0.95, 0.42), t0, 0.42)
        if b >= 1:  # arpejo a partir do 2º compasso
            notas = [ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[-1] + 12, ch[3] + 12, ch[2] + 12, ch[1] + 12, ch[2] + 12]
            for j, nt in enumerate(notas):
                if b % 4 == 3 and j % 2: continue  # respiros
                hum = rng.normal(0, 0.012); vel = 0.32 + 0.12 * (j == 0) + rng.uniform(-0.05, 0.05)
                add(buf, piano(mtof(nt), beat * 0.9, vel), t0 + j * beat / 2 + hum, 0.35 + 0.3 * (j % 3) / 2)
        if b % 2 == 1 and b > 2:  # frase de melodia ocasional
            add(buf, piano(mtof(ch[-1] + 12), beat * 1.5, 0.3), t0 + 2.5 * beat, 0.6)
    buf = reverb(buf, 3.2, 0.38, 4500, 3)
    return fim(buf[: int(DUR * SR)])

# ---------- B · SISO: lo-fi calmo com piano elétrico (Mi♭ maior, 72 bpm)
def trilha_siso():
    bpm = 72; beat = 60 / bpm; bar = 4 * beat
    prog = [(51, 'maj9'), (48, 'm9'), (44, 'maj7'), (46, '6')]
    buf = np.zeros((int(DUR * SR) + SR * 4, 2)); nb = int(DUR / bar) + 1
    for b in range(nb):
        r, k = prog[b % len(prog)]; t0 = b * bar; ch = chord(r, k)
        voic = [ch[1] + 12, ch[2] + 12, ch[3] + 12] + ([ch[4] + 12] if len(ch) > 4 else [])
        for hit, dur_, vel in [(0, beat * 1.4, 0.45), (1.5, beat * 0.9, 0.32), (2.5, beat * 1.3, 0.38)] if b > 0 else [(0, bar, 0.4)]:
            for i, nt in enumerate(voic):
                add(buf, epiano(mtof(nt), dur_, vel * (0.9 - 0.1 * i)), t0 + hit * beat + i * 0.012 + rng.normal(0, 0.008), 0.35 + 0.1 * i)
        n = int(bar * SR); tt = np.arange(n) / SR  # baixo macio
        add(buf, 0.16 * np.sin(2 * np.pi * mtof(r - 24) * tt) * np.exp(-tt * 0.5) * np.minimum(1, tt / 0.02), t0, 0.5)
        if b >= 2:
            for e in range(8):
                if e % 2: add(buf, shaker(0.18 + rng.uniform(-0.04, 0.04)), t0 + e * beat / 2 + rng.normal(0, 0.01), 0.65)
    buf[:, 0] += crackle(buf.shape[0] / SR, 0.25)[: buf.shape[0]]; buf[:, 1] += crackle(buf.shape[0] / SR, 0.25)[: buf.shape[0]]
    buf = np.stack([lp(buf[:, 0], 4200), lp(buf[:, 1], 4200)], 1)
    buf = reverb(buf, 2.2, 0.26, 4000, 5)
    return fim(buf[: int(DUR * SR)])

# ---------- C · CÁRIE: ambiente etéreo (Ré maior, pads longos e sinos)
def trilha_carie():
    seg = 6.4
    prog = [(50, 'maj9'), (47, 'm11'), (43, 'maj7s11'), (45, 'sus2')]
    buf = np.zeros((int(DUR * SR) + SR * 6, 2)); n = int(DUR / seg) + 1
    for b in range(n):
        r, k = prog[b % len(prog)]; t0 = b * seg; ch = chord(r, k)
        add(buf, pad([mtof(x) for x in ch], seg + 1.2, att=2.6, rel=3.0, bright=1600, g=0.2), t0 - 0.6, 0.45)
        add(buf, pad([mtof(r - 12)], seg + 1.2, att=2.0, rel=3.0, bright=400, g=0.22), t0 - 0.6, 0.55)
    penta = [74, 76, 78, 81, 83, 86, 88, 90]
    t = 2.0
    while t < DUR - 4:
        add(buf, bell(mtof(rng.choice(penta)), 0.12 + rng.uniform(0, 0.08)), t, rng.uniform(0.2, 0.8))
        t += rng.uniform(1.4, 3.2)
    buf = reverb(buf, 4.5, 0.45, 5500, 7)
    return fim(buf[: int(DUR * SR)], 2.0, 3.5)

for nome, fn in [('trilha_facetas', trilha_facetas), ('trilha_siso', trilha_siso), ('trilha_carie', trilha_carie)]:
    st = fn()
    st = st / (np.sqrt((st ** 2).mean()) + 1e-9) * 0.1  # ~ -20 dBFS RMS
    save(nome, st); print(nome, 'ok', round(len(st) / SR, 1), 's')
