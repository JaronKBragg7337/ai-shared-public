#!/bin/sh
# usage: contact.sh video.mp4 prefix  -> prefix-1.jpg, prefix-2.jpg ... (one frame every 0.5 s, 9 per row = 4.5 s per row)
ffmpeg -y -loglevel error -i "$1" -vf "fps=2,scale=270:-1,tile=9x4" -q:v 4 "$2-%d.jpg"
