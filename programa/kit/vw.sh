i="";k=0;f="";l="";for n in "$@";do i="$i -i sA/$n.jpg";f="$f[$k]scale=270:-1[a$k];";l="$l[a$k]";k=$((k+1));done
ffmpeg -v error -y $i -filter_complex "$f${l}hstack=$k" -q:v 4 z2.jpg
