#!/bin/bash
# re-renders only the frames where a youth's mouth moves, with the English envelopes; two workers
cd /tmp/claude-0/s/755234249826/scratchpad/film
for n in 6 8 12 19 20; do
  for k in 0 1; do FPS=24 STEMS=en1/stems.npz OUT=en1/ ../bv/bin/python en1/r/nur.py $n list $k 2 > en1/r/log_$n$k.txt 2>&1 & done; wait
  echo "shot $n rendered $(ls en1/$(printf n%02d $n) | grep -c '^[0-9]*\.png') $(grep -h Error en1/r/log_$n?.txt | tail -2)"
done
echo ALL
