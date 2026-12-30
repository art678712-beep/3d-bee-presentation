# сборка вступления: ночь -> чернота -> крупные планы -> чернота -> по кругу
cd /tmp/claude-0/s/494463264374/scratchpad/f/kino; O=../../site/i/kino; mkdir -p $O
m(){ ffmpeg -v error -y -framerate 12 -i $1%03d.png -vf "minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:vsbmc=1,$2,fade=in:0:5,fade=out:st=1.28:d=0.25,format=yuv420p" -t 1.55 -c:v libx264 -crf 12 $3; }
one(){ # буква ночных кадров, обрезка макро, имя, размер
 ffmpeg -v error -y -framerate 24 -i $1%03d.png -vf "scale=$4,fade=in:0:9,fade=out:st=2.7:d=0.3,format=yuv420p" -c:v libx264 -crf 12 $3-a.mp4
 for x in b c d; do case $x in b) X=640;; c) X=437;; d) X=500;; esac; m $x "${2//XX/$X}" $3-$x.mp4 & done; wait
 printf "file '%s'\n" $3-a.mp4 $3-b.mp4 $3-c.mp4 $3-d.mp4 > $3.txt; ffmpeg -v error -y -f concat -safe 0 -i $3.txt -c:v libx264 -crf 12 $3-all.mp4
 ffmpeg -v error -y -i $3-all.mp4 -an -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -movflags +faststart $O/$3.mp4
 ffmpeg -v error -y -i $3-all.mp4 -an -c:v libvpx-vp9 -crf 34 -b:v 0 -row-mt 1 -cpu-used 3 $O/$3.webm
 ffmpeg -v error -y -ss 1.6 -i $3-all.mp4 -frames:v 1 -quality 82 $O/$3.webp; }
[ -z "$TEL" ] && one a "scale=1280:720" noch 1280:720; [ -f p071.png ] && one p "crop=ih*9/16:ih:XX:0,scale=720:1280" nochp 720:1280; ls -la $O
