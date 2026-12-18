import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

def require(ok, message):
    if not ok:
        raise SystemExit(message)

def read(name):
    return Path(name).read_bytes().decode("utf-8-sig")

data = json.loads(read("timeline.json"))
fps, frames, cues = data["fps"], data["frames"], data["cues"]
require(fps == 30 and frames > 0 and cues, "Invalid timeline")
require("".join(c["text"] for c in cues) == read("script.txt"), "Script mismatch")

def stamp(frame):
    seconds, ms = divmod(round(frame * 1000 / fps), 1000)
    hours, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02},{ms:03}"

blocks = []
last = 0
for i, cue in enumerate(cues, 1):
    a, b = cue["start"], cue["end"]
    require(type(a) is type(b) is int and last <= a < b <= frames, f"Invalid cue {i}")
    last = b
    line = "".join(cue["text"].splitlines())
    require(line.strip(), f"Empty cue {i}")
    blocks.append(f"{i}\n{stamp(a)} --> {stamp(b)}\n{line}\n\n")
srt = "".join(blocks)
if sys.argv[1:] == ["--srt"]:
    Path("film.srt").write_bytes(srt.encode())
    sys.exit(0)
require(read("film.srt").replace("\r\n", "\n") == srt, "SRT mismatch")
streams = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_streams", "-of", "json", "film.mp4"
]))["streams"]
video = next(s for s in streams if s["codec_type"] == "video")
audio = next(s for s in streams if s["codec_type"] == "audio")
require((video["width"], video["height"], video["codec_name"], video["pix_fmt"])
        == (1920, 1080, "h264", "yuv420p"), "Video format mismatch")
require(Fraction(video["avg_frame_rate"]) == fps and int(video["nb_frames"]) == frames,
        "Frame mismatch")
require(audio["codec_name"] == "aac", "Audio format mismatch")
times = [float(s["duration"]) for s in (video, audio)] + [frames / fps]
require(max(times) - min(times) <= 1 / fps + 1e-6, "Duration mismatch")
print("OK", frames, "frames", times, "seconds")
