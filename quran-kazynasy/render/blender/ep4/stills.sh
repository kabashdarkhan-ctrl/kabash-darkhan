# stills.sh shot:t[,t] ...   quick look, four at a time
cd /tmp/claude-0/s/755234249826/scratchpad/film
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 's={}; n=${s%%:*}; t=${s##*:}; TH=${TH:-1} W=${W:-480} SPP=${SPP:-8} timeout 500 ../bv/bin/python ep4/e4s.py $n still ${t//,/ } > ep4/log/s$n.txt 2>&1 || { echo FAIL $n; grep -A0 -E "Error|error" ep4/log/s$n.txt | tail -2; grep "line" ep4/log/s$n.txt | tail -2; }'
