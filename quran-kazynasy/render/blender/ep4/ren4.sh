# renders every shot of episode 3, two shots at a time; finished frames are kept
cd /tmp/claude-0/s/755234249826/scratchpad/film
for s in ${SHOTS:-424 402 406 407 408 403 404 405 410 430 411 412 413 414 415 416 417 418 431 419 420 432 421 433 422 423 425 426 427 409}; do echo $s; done | xargs -P 2 -I{} bash -c 'TH=2 FPS=12 W=960 SPP=6 ../bv/bin/python ep4/e4s.py {} part 0 1 > ep4/log/{}.txt 2>&1; echo {} $(ls f{} | grep -c "^[0-9]*\.png") $(tail -1 ep4/log/{}.txt)'
