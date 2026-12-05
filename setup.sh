#!/bin/bash
# Prepare a fresh cloud session for making a Niko's Diary episode.
set -e
R=/home/claude/niko-videos
python3 -c "import cairo, numpy, PIL, requests" 2>/dev/null || pip install --break-system-packages -q pycairo numpy pillow requests
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
if ! fc-list | grep -q "Inter:style=Black"; then mkdir -p ~/.fonts && cp $R/assets/fonts/*.otf ~/.fonts/ && fc-cache -f >/dev/null; fi
rm -rf /home/claude/work && mkdir -p /home/claude/work
cp $R/engine/*.py /home/claude/work/
rm -f /home/claude/work/script_day*_example.py
echo "setup ok; last day: $(cat $R/LAST_DAY)"
