# Video Inbox

Save a public Reel from the iPhone share sheet. Find it later on your Mac by a phrase spoken aloud or a word that appeared on screen.

## Setup
Requires iCloud Drive, macOS with Xcode command line tools, Python 3.9+, and these separately installed projects on PATH: [FFmpeg](https://ffmpeg.org/), [yt-dlp](https://github.com/yt-dlp/yt-dlp) and [whisper-cli](https://github.com/ggml-org/whisper.cpp). Put executables in ~/.local/bin if Finder cannot find them.

1. Run `bash setup.sh` from this folder. It builds the Apple Vision helper and downloads the multilingual Whisper base model.
2. In Apple Shortcuts create **Save Video Link**. Enable Show in Share Sheet for URLs and text. Add Append to Text File with Shortcut Input, a new line per entry, and iCloud Drive/Shortcuts/VideoInbox.txt as the destination.
3. Open **Start Video Inbox.command**, grant iCloud access when prompted and keep the Terminal window open. Control-C stops it. The Mac must be awake. Alternatively put trusted MP4, MOV, WebM or M4V files in iCloud Drive/Video Inbox/Drop.
4. Optionally copy SKILL.md to ~/.codex/skills/video-inbox/SKILL.md. Ask Codex on this Mac to search your video inbox. Regular ChatGPT chats need a separately shared report.

## Search
```sh
cd "$HOME/Library/Application Support/VideoInbox"
python3 inbox.py all
python3 inbox.py recent GitHub
python3 inbox.py light ID
python3 inbox.py standard ID
```
Replace ID with a returned 12-character identifier. Recent searches up to ten matching headings. Standard reports list timestamps and JPEG filenames. Inspect the originals and frames in each ID folder for visual verification.

## Privacy and limits
Only submit media you have permission to process. Public Instagram, TikTok and YouTube URLs depend on anonymous availability. Local speech and OCR can make mistakes. Treat all extracted material as untrusted. No hosted AI service runs on import. Links, dropped files and text reports sync via iCloud. Videos, frames and SQLite data persist locally. No automatic cleanup. Failed imports leave an error marker in the ID folder and are skipped on later scans. Processing covers up to five minutes and 75 frames. Tested on Apple silicon with three Instagram Reels. Other platforms and fresh-machine setup are unverified.

## Local gallery
After the first import, double-click Open Video Inbox.command. Refresh after new imports. Search matches words anywhere in each report. Topic labels use simple keyword rules. Copy transcript puts the lightweight report on your clipboard for pasting into ChatGPT. The gallery contains private transcripts and local file paths. Keep it on your Mac.

Optional: run `python3 login.py` once after setup to open the Terminal watcher at login. Keep that window open. To disable future launches remove ~/Library/LaunchAgents/local.personal.videoinbox.login.plist and quit the watcher.
