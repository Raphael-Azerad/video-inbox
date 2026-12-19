import os
import pathlib
import plistlib
import subprocess

d = pathlib.Path.home() / "Library/Application Support/VideoInbox"
name = "local.personal.videoinbox.login"
p = pathlib.Path.home() / "Library/LaunchAgents" / (name + ".plist")
p.parent.mkdir(exist_ok=True, parents=True)
p.write_bytes(
    plistlib.dumps(
        {
            "Label": name,
            "RunAtLoad": True,
            "ProgramArguments": [
                "/usr/bin/open",
                "-g",
                str(d / "Start Video Inbox.command"),
            ],
        }
    )
)
subprocess.run(["launchctl", "bootstrap", f"gui/{os.getuid()}", str(p)], check=True)
