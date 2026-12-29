# renders the re-made scenes of episode 1; safe to restart, finished frames are kept
cd "$(dirname "$0")"
for q in "11 24" "9 24" "10 24" "21 24" "18 24" "3 24" "15 24" "13 12" "14 12" "17 12" "1 12" "2 12" "25 12" "27 12" "26 24" "4 24" "5 24"; do
 set -- $q; n=$(printf %02d $1); [ -s new_$n ] && continue
 for k in 0 1; do FPS=$2 ../bv/bin/python nur.py $1 part $k 2 > r_$1$k.txt 2>&1 & done; wait
 bad=$(python3 -c "
import json,os
a,b=json.load(open('cut.json'))['$1'];f=$2
print(sum(not os.path.exists('n$n/%04d.png'%i) for i in range(round(a*f),round(b*f))))")
 if [ $bad = 0 ]; then echo $2 > new_$n; echo "DONE $n $(date +%H:%M)"; else echo "INCOMPLETE $n $bad"; grep -hE "Error" r_$1?.txt|tail -2; fi
done; echo ALL
