# Video Inbox

Save a short video from your iPhone and find it later on your Mac by something you heard or saw on screen.

Video Inbox watches an iCloud Drive folder, transcribes speech with Whisper, reads selected frames with Apple Vision and indexes both in SQLite. Open the local gallery to browse thumbnails, play originals or copy a timestamped transcript. No AI API key or web server required.

**Status** · Personal macOS prototype. Tested with three public Instagram Reels on Apple silicon. TikTok and YouTube links depend on anonymous access through yt-dlp and remain unverified.

## Install on macOS

Enable iCloud Drive and install Xcode Command Line Tools, Python 3.9+, [FFmpeg](https://ffmpeg.org/) (including ffprobe), [yt-dlp](https://github.com/yt-dlp/yt-dlp) and [whisper.cpp](https://github.com/ggml-org/whisper.cpp) (whisper-cli). Keep executables in a Homebrew bin directory or ~/.local/bin.

```sh
git clone https://github.com/Raphael-Azerad/video-inbox.git
cd video-inbox
bash setup.sh
open "Start Video Inbox.command"
```

Setup compiles the OCR helper and verifies the downloaded multilingual Whisper base model (about 142 MiB) against a pinned SHA-256 digest. Allow Terminal access to iCloud Drive if prompted. The watcher checks every minute while your Mac is awake. Keep its window open. Press Control-C to stop.

## Save your first clip

1. On iPhone, create a Shortcut called **Save Video Link**. Enable **Show in Share Sheet** for URLs and text.
2. Add **Append to Text File**. Append **Shortcut Input** on a new line in iCloud Drive → Shortcuts → VideoInbox.txt.
3. Share a public video you have permission to process. You can also put a trusted MP4, MOV, M4V or WebM file in iCloud Drive → Video Inbox → Drop.
4. After the first successful import, open **Open Video Inbox.command** from this repository. Refresh the gallery to see new imports.

The watcher needs 8 GB of free space. Processing covers up to five minutes and 75 frames. Local inputs are limited to 160 MB. Failed imports create a failure report and are skipped on later scans. Check availability and disk space before removing the corresponding ID folder’s error marker to retry.

## Search from Terminal or Codex

```sh
cd "$HOME/Library/Application Support/VideoInbox"
python3 inbox.py all
python3 inbox.py recent GitHub
python3 inbox.py light ID
python3 inbox.py standard ID
```

Replace ID with a 12-character identifier from the list. Recent returns up to ten matches. Light gives the transcript. Standard adds timestamped OCR and frame filenames. Topic labels use keyword rules. Check original frames when names or details matter.

For Codex, copy SKILL.md into ~/.codex/skills/video-inbox/ on the same Mac. In regular ChatGPT chats, paste a copied transcript or attach a report. Chats have no automatic access to this library.

## Privacy and storage

| Location | Contents |
| --- | --- |
| Mac · ~/Library/Application Support/VideoInbox | Originals, frames, database, gallery, reports and model |
| iCloud Drive · Shortcuts | Shared URLs, potentially including tracking parameters |
| iCloud Drive · Video Inbox | Drop files and text reports, including transcripts and local paths |

Media stays until you remove it. Keep the gallery, database, logs and reports private. Treat imported text and images as untrusted data. Use only authorized sources. The importer does not use browser cookies. Avoid sharing private or signed links.

## Optional login startup

Run `python3 login.py` once from the repository after setup. This launches a Terminal watcher at login. To disable future launches, remove ~/Library/LaunchAgents/local.personal.videoinbox.login.plist and stop the watcher.

## Development

Run `python3 -m unittest -v` for offline tests in temporary folders. Run `bash -n setup.sh` to check shell syntax. Keep sample data synthetic and omit personal media, local paths and credentials from issues and patches.

Known limitation: Swift warns that usesCPUOnly is deprecated. OCR worked during initial Reel tests, but repeat smoke tests stalled on this Mac. The importer times out after six minutes per subprocess.
