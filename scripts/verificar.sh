# Comprueba el contenedor y conserva seis PNG de control fuera de Git.
set -eu
v=diamantes-de-choque-9x16-v100.mp4
mkdir -p frames
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration,sample_rate,channels -of json "$v" > resultados/ffprobe.json
ffmpeg -hide_banner -i "$v" -af volumedetect -f null - 2>&1 | grep -E 'mean_volume|max_volume' > resultados/volumen.txt
for t in 0 6 22 30 39 43.5; do
    ffmpeg -loglevel error -y -ss "$t" -i "$v" -frames:v 1 "frames/$t.png"
done
md5sum "$v"
cat resultados/ffprobe.json resultados/volumen.txt
