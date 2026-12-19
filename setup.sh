#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$HOME/.local/bin:$PATH"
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
echo '465707469ff3a37a2b9b8d8f89f2f99de7299dac  base.tmp' | shasum -c -
mv base.tmp base.bin
cd - >/dev/null
cp inbox.py "$dir/"
cp gallery.py "Start Video Inbox.command" "$dir/"
