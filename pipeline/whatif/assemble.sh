#!/usr/bin/env bash
# Assemble AI clips (each stretched to its slot + 0.4 s overlap), crossfade, overlay captions, add mix, encode.
set -euo pipefail
X=0.4
# slot lengths (s): S1 0-3.0, S2 3.0-8.5, S3 8.5-11.6, S4 11.6-15.0, S5 15.0-21.6, S6 21.6-30
D=(3.0 5.5 3.1 3.4 6.6 8.4)
mkdir -p seg
for i in 1 2 3 4 5 6; do
  d=${D[$((i-1))]}; L=$(python3 -c "print($d + ($X if $i < 6 else 0))")
  SRC=$(ffprobe -v error -show_entries format=duration -of csv=p=0 clips/s$i.mp4)
  F=$(python3 -c "print(max(1.0, min(1.35, $L / ($SRC - 0.05))))")      # slow down at most 1.35x
  ffmpeg -v error -y -i clips/s$i.mp4 -an -vf "setpts=$F*PTS,fps=24,scale=1080:1920:flags=lanczos,tpad=stop_mode=clone:stop_duration=6,trim=duration=$L,setpts=PTS-STARTPTS,format=yuv420p" -c:v libx264 -crf 14 -preset veryfast seg/s$i.mp4
done
# crossfade chain
ffmpeg -v error -y -i seg/s1.mp4 -i seg/s2.mp4 -i seg/s3.mp4 -i seg/s4.mp4 -i seg/s5.mp4 -i seg/s6.mp4 -filter_complex "
[0][1]xfade=transition=fade:duration=$X:offset=3.0[a];
[a][2]xfade=transition=fade:duration=$X:offset=8.5[b];
[b][3]xfade=transition=fade:duration=$X:offset=11.6[c];
[c][4]xfade=transition=fade:duration=$X:offset=15.0[d];
[d][5]xfade=transition=fade:duration=$X:offset=21.6,trim=duration=30,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 14 -preset veryfast base.mp4
# overlay + audio, loudnorm -14 LUFS / TP -2
J=$(ffmpeg -hide_banner -i mix.wav -af loudnorm=I=-14:TP=-2.0:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
MI=$(echo "$J" | python3 -c "import json,sys;d=json.load(sys.stdin);print(f\"measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}\")")
ffmpeg -v error -y -i base.mp4 -framerate 24 -i ovl/%04d.png -i mix.wav -filter_complex "[0][1]overlay=0:0:format=auto,format=yuv420p[v]" -map "[v]" -map 2:a \
  -af "loudnorm=I=-14:TP=-2.0:LRA=11:$MI:linear=true,aresample=48000" \
  -c:v libx264 -preset veryfast -crf 20 -profile:v high -pix_fmt yuv420p -g 48 -keyint_min 48 -sc_threshold 0 \
  -maxrate 3.5M -bufsize 3M -movflags +faststart -c:a aac -b:a 128k -ac 2 -t 30 out_whatif.mp4
echo done
