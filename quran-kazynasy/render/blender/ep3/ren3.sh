# renders every shot of episode 3, two shots at a time; finished frames are kept
cd /tmp/claude-0/s/755234249826/scratchpad/film
for s in ${SHOTS:-208 226 217 207 239 242 215 233 218 225 219 209 210 240 214 236 237 202 203 204 205 206 211 231 212 213 234 235 216 238 220 241 221 222 223 224}; do echo $s; done | xargs -P 2 -I{} bash -c 'TH=2 FPS=12 W=960 SPP=6 ../bv/bin/python ep3/e3s.py {} part 0 1 > ep3/log/{}.txt 2>&1; echo {} $(ls f{} | grep -c "^[0-9]*\.png") $(tail -1 ep3/log/{}.txt)'
