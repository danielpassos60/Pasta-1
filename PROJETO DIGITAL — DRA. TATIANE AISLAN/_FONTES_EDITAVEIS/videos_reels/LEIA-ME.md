# Vídeos Reels/TikTok — arquivos-fonte
1. `transcrever.py`: transcreve os áudios da Dra. (Whisper medium, palavra a palavra).
2. `editar_audio.py`: corta silêncios e a frase repetida, corrige palavras mal reconhecidas e trata o áudio (ruído, compressão, −14 LUFS).
3. `sons.py`: gera a trilha e os efeitos (whoosh, pop, ding) por síntese, sem direitos autorais de terceiros.
4. `roteiros.js`: cenas de cada vídeo, ancoradas nas palavras faladas.
5. `motor.js` + `produzir.js`: renderização quadro a quadro (1080×1920, 30 fps) e mixagem final.
