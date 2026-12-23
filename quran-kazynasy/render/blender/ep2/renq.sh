# renders every shot of episode 2, two shots at a time
cd /tmp/claude-0/s/755234249826/scratchpad/film
for s in ${SHOTS:-111 107 115 116 109 124 104 106 112 114 119 113 121 102 103 105 108 110 117 118 120 122 123}; do echo $s; done | xargs -P 2 -I{} bash -c 'q=6; case {} in 116|122) q=9;; esac; TH=2 FPS=12 W=960 SPP=$q ../bv/bin/python e2s.py {} part 0 1 > ep2w/log/{}.txt 2>&1; echo {} $(ls e{} | grep -c "^[0-9]*\.png") $(tail -1 ep2w/log/{}.txt)'
