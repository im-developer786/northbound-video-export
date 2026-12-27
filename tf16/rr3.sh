#!/bin/bash
# second pass: waits for the first queue, then renders again the pieces listed in jobs3.txt
while pgrep -f "bash rr.sh" >/dev/null; do sleep 2; done
xargs -a /dev/shm/jobs3.txt -P2 -L1 bash -c 'OMP_NUM_THREADS=1 python3 tf16.py r $0 $1 $2.tmp.mp4 >$2.log 2>&1 && mv $2.tmp.mp4 $2.mp4'
