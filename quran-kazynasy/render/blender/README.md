# Blender (Cycles) film look

    python3 -m venv bv && bv/bin/pip install bpy scikit-image scipy
    bv/bin/python scene.py <A|B|C|D> <trio|close> <samples> <width>

A family film, B closer to realistic proportions, C felt puppets, D golden sunset.

Also E big-head heroes, F clay film, G pastel toy, H lantern night, I wooden puppets.
`oil.py` turns a finished frame (`A_trio_hi.png`) into an oil painting.

Style `N` (`doll.py`): faceless figures with glowing eyes; run `bloom.sh` on the frames for the glow.

## Glowing-eye episode

`nur.py <shot> still <t>` or `bash rs.sh <shot> [fps]` renders one shot of episode 1; `nur_lib.py` holds sets, actors, mouth and gestures; `nur_shots.json` the narration and durations. Needs the narration clips `../render/nNN.wav` and `nur_audio.wav`.
