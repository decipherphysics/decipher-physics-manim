#!/bin/bash
for file in *.mp4; do
  echo "Processing $file..."
  
  # Get video duration in seconds
  duration=$(ffprobe -v error -select_streams v:0 -show_entries stream=duration \
    -of default=noprint_wrappers=1:nokey=1 "$file")
  
  # Round duration to 3 decimal places
  duration=$(printf "%.3f" "$duration")
  
  ffmpeg -y -i "$file" -filter_complex \
    "[0:a]apad=pad_dur=$duration[a];[0:v]trim=duration=$duration[v]" \
    -map "[v]" -map "[a]" \
    -c:v libx264 -crf 18 -preset slow \
    -c:a aac -b:a 192k -shortest "padded_$file"
done

