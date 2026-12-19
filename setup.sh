#!/bin/bash
set -euo pipefail
umask 077
cd "$(dirname "$0")"
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
for tool in swiftc ffmpeg ffprobe yt-dlp whisper-cli; do
 command -v "$tool" >/dev/null || { echo "Install $tool first"; exit 1; }
done
dir="$HOME/Library/Application Support/VideoInbox"
box="$HOME/Library/Mobile Documents/com~apple~CloudDocs/Video Inbox"
mkdir -p "$dir" "$box/Drop" "$box/Reports"
swiftc ocr.swift -o "$dir/ocr"
ln -sf "$(command -v whisper-cli)" "$dir/whisper-cli"
curl -fLsS https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin -o "$dir/base.tmp"
cd "$dir"
echo '60ed5bc3dd14eea856493d334349b405782ddcaf0028d4b5df4088345fba2efe  base.tmp' | shasum -a 256 -c -
mv base.tmp base.bin
cd - >/dev/null
cp inbox.py "$dir/"
cp gallery.py "Start Video Inbox.command" "$dir/"
