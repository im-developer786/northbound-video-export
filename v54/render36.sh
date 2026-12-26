#!/bin/bash
# jobs.txt: startframe endframe outbase ; two at a time
mkdir -p /dev/shm/p
xargs -a /dev/shm/jobs.txt -P2 -L1 bash -c 'OMP_NUM_THREADS=1 python3 nb36.py r $0 $1 $2.tmp.mp4 >$2.log 2>&1 && mv $2.tmp.mp4 $2.mp4'
