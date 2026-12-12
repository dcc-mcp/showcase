"""Encode the orbit first, then extract every 30 degrees from its H.264 stream."""
import json
import subprocess
import tempfile
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def encode(revision, take):
    source = ROOT / "build" / revision / take
    target = ROOT / "qa" / revision
    target.mkdir(parents=True, exist_ok=True)
    video = target / f"{take}.mp4"
    ffmpeg("-framerate", "12", "-i", str(source / "%03d.jpg"), "-frames:v", "72",
           "-c:v", "libx264", "-threads", "6", "-crf", "16", "-pix_fmt", "yuv420p",
           "-movflags", "+faststart", "-an", str(video))
    extract(video, source, target)


def extract(video, source, target):
    take = video.stem
    probe = subprocess.check_output(["ffprobe", "-v", "error", "-count_frames", "-show_streams",
                                     "-of", "json", str(video)])
    stream, = json.loads(probe)["streams"]
    assert (stream["codec_name"], stream["width"], stream["height"], stream["nb_read_frames"],
            stream["r_frame_rate"]) == ("h264", 1280, 720, "72", "12/1")
    # The twelve originals remain in the local cache. The pages contain six views each.
    ffmpeg("-i", str(video), "-vf", r"select=not(mod(n\,6))", "-fps_mode", "vfr",
           "-start_number", "0", str(source / "sample-%02d.png"))
    ffmpeg("-i", str(source / "sample-%02d.png"), "-vf",
           "scale=768:432:flags=lanczos,tile=2x3:padding=4:color=0x102544",
           "-frames:v", "2", "-q:v", "2", str(target / f"{take}-%d.jpg"))
    samples = {p.read_bytes() for p in source.glob("sample-*.png")}
    assert len(samples) == 12, "Missing or duplicate sampled views"
    print("Decoded 72 frames, sampled every sixth frame:", video.parent.name, take)


def check():
    # Compare decoded pages using the production FFmpeg build for byte identity.
    for revision in ("before", "after"):
        for take in ("stage", "cast"):
            source = ROOT / "qa" / revision
            with tempfile.TemporaryDirectory() as directory:
                temp = Path(directory)
                extract(source / f"{take}.mp4", temp, temp)
                for index in (1, 2):
                    page = f"{take}-{index}.jpg"
                    assert (temp / page).read_bytes() == (source / page).read_bytes(), page


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    else:
        encode(*sys.argv[1:])
