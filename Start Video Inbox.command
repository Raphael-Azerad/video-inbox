#!/bin/zsh
cd "$HOME/Library/Application Support/VideoInbox" || exit 1
echo "Video Inbox • Leave this window open. Press Control-C to stop."
while /usr/bin/python3 inbox.py; do
 echo "Checked at $(date)"
 sleep 60
done
