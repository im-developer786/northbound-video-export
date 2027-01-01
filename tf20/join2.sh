#!/bin/bash
# join2.sh part startframe endframe out : pieces of one part + its audio, picture not re-encoded
J=/home/claude/tf20w/j_$1; rm -rf $J; mkdir -p $J; n=0
for f in /home/claude/tf20w/rp/$1_??.mp4; do o=$(python3 -c "print(10+$n/30)"); ffmpeg -nostdin -v error -i $f -c copy -muxdelay 0 -muxpreload 0 -output_ts_offset $o -f mpegts -mpegts_flags +resend_headers - >> $J/v.ts || exit 1; n=$((n+$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $f | tr -d ,))); done
s=$(python3 -c "print($2/30)"); d=$(python3 -c "print(($3-$2)/30)")
ffmpeg -nostdin -v error -y -fflags +genpts -i $J/v.ts -ss $s -t $d -i /home/claude/tf20w/t/audio.flac -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart $4; rm -rf $J; echo $n frames, want $(($3-$2)); ls -l $4 | awk '{print $5/1048576" MiB"}'
