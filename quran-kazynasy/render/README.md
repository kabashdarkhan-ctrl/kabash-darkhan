# 1-серияны қайта жасау (тегін, кредитсіз)

Керек: Node.js, Playwright (Chromium), ffmpeg, `npm i three@0.160`, `pip install piper-tts soundfile numpy`.
Дауыс моделі: `vits-piper-kk_KZ-issai-high` (github.com/k2-fsa/sherpa-onnx, `tts-models` релизі), ISSAI KazakhTTS, CC BY 4.0.
Модельді `../tts/` қалтасына ашыңыз; `tts.py` ішіндегі раскадровка жолын тексеріңіз.

1. `python3 tts.py` — диктор және кадр ұзақтықтары (`shots.json`)
2. `node render.js video $(seq 1 27)` — 3D кадрлар
3. `python3 audio.py` — дыбыс
4. `v01.mp4…v27.mp4` файлдарын ffmpeg `concat` арқылы `audio.wav`-пен біріктіріңіз.
