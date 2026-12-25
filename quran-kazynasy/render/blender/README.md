# Blender (Cycles) film look

    python3 -m venv bv && bv/bin/pip install bpy scikit-image scipy
    bv/bin/python scene.py <A|B|C|D> <trio|close> <samples> <width>

A family film, B closer to realistic proportions, C felt puppets, D golden sunset.

Also E big-head heroes, F clay film, G pastel toy, H lantern night, I wooden puppets.
`oil.py` turns a finished frame (`A_trio_hi.png`) into an oil painting.

Style `N` (`doll.py`): faceless figures with glowing eyes; run `bloom.sh` on the frames for the glow.

## Glowing-eye episode

`nur.py <shot> still <t>` or `bash rs.sh <shot> [fps]` renders one shot of episode 1; `nur_lib.py` holds sets, actors, mouth and gestures; `nur_shots.json` the narration and durations. Needs the narration clips `../render/nNN.wav` and `nur_audio.wav`.

## Nature and voices (episode 1)
- `nature.py`: soft storybook scenery (heart-shaped veined leaves, blossom, smooth boulders, hazy mountains, vines, night sky, blurred leaf frame). `nur_lib.py` loads it last.
- `nur_audio.py`: mixes the narrator with one voice per character (`vA.wav`, `vB.wav`, `vC.wav`) and writes `stems.npz`, which drives the mouths. Run it before rendering talking scenes.
- The characters' lines give the meaning of Kahf 10, 14, 16 and 19. They are not a verbatim translation; have a knowledgeable person check them.

## Қозғалыс пен дыбыс (түзетілген нұсқа)

- `moves.py` – адам жүрісі: қадам жүрген жолға сай басылады, қол қарама-қарсы сермеледі, етек аяқпен қозғалады; ит төрт аяғын кезек басады; көрпе жамылып, қырынан ұйықтау және одан тұру.
- `foley.py` – желдің шуы жоқ дыбыс жолы. Қадам, киім, тиын дыбыстары `python nur.py <көрініс> steps` шығарған қозғалыс жазбасынан дәл уақытымен қойылады.
- `cut.json` – әр көріністен қай секундтар алынатыны (сөз арасындағы паузалар осы жерде қысқарады).
- `queue2.sh` кадрларды шығарады, `join.sh 1 2 3 …` дайын көріністерді қосады.

Қадам жазбалары (`fs/`, репоға салынбаған) Ubuntu-дың `cdogs-sdl-data` пакетінен алынған: `gravel` – Ali_6868, CC0; `boots` – swuing, freesound.org/s/38873, CC BY 3.0 (`STEP=boots`, `sandal`, `earth` – swuing; `stone` – swuing және ceberation, freesound.org/s/235524; екеуі де CC BY 3.0, видеоның сипаттамасында авторын көрсету керек).

1-серия: `STEP=sandal WAV=ep_audio.wav python foley.py`, сосын `OUT=1-seriya.mp4 bash join.sh $(seq 1 27)`. 17-көрініске (жыл мезгілдері) камераның баяу жақындауы бөлек қосылған: `scale=7680:-1,zoompan=z='1+0.09*on/214':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*0.62':d=1:s=1920x1080:fps=24`.

Диктор: 1-серия – ElevenLabs «Adi» (`wbGUrCE6cHpRbU9idaMy`, eleven_v4). `nar_split.py` оқылған мәтінді көріністерге бөледі, сосын `CUT=cut_adi.json NAR=nar/full STEP=sandal python foley.py` және `CUT=cut_adi.json OUT=1-seriya-adi.mp4 bash join.sh $(seq 1 27)`.

## Кіріспе, қорытынды, мұқаба
- `intro.py 2 part 0 1` (FPS=24): кітап ашылатын кіріспе; `ending.py 24 part 0 1` (FPS=12): қорытынды сұрақ және қоштасу; `cover.py 24 still 1`: мұқаба.
- `title.html` + `title.js`, `title2.js`: жазулар (Yeseva One, Nunito, екеуі де OFL).
- `playlist.json`: көріністер реті, `foley2.py`: дыбыс, `enc2.sh`: көріністі кодтау, `fin.sh`: жинау және тексеру.
