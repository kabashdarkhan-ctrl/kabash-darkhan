# st.sh "<shot> t t" ... : small stills, 2 at a time
printf '%s\n' "$@" | xargs -P ${J:-2} -L1 sh -c 'W=640 SPP=${SPP:-6} timeout 400 python nur.py $0 still "$@" >o_$0.txt 2>&1; echo "$0: $(grep -hE "^F|Error|line [0-9]+, in" o_$0.txt | tail -4 | tr "\n" " ")"'
