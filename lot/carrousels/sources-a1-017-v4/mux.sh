cd /tmp/nc; rm -f seg*.mp4; 
one(){ n=$1; end=1.5; [ $n = 9 ] && end=15; [ $n = 11 ] && end=2.5; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $n.wav); T=$(python3 -c "print(round($d+0.6+$end,2))"); ffmpeg -v error -y -loop 1 -framerate 30 -i img/$n.png -i $n.wav -filter_complex "[1:a]adelay=600,apad,aresample=48000[a]" -map 0:v -map "[a]" -t $T -c:v libx264 -tune stillimage -preset fast -crf 19 -pix_fmt yuv420p -r 30 -c:a pcm_s16le seg$n.mov; echo $n $T; }
export -f one; seq 11 | xargs -P4 -I{} bash -c 'one {}'
for n in $(seq 11); do echo "file 'seg$n.mov'"; done > l.txt
ffmpeg -v error -y -f concat -safe 0 -i l.txt -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart carrousel.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 carrousel.mp4; ffmpeg -hide_banner -i carrousel.mp4 -af ebur128 -f null - 2>&1 | grep "I:" | tail -1
