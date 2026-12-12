"""Encode one silent loop from Blender's even-numbered Cycles frames."""
from pathlib import Path
from subprocess import run, PIPE

root = Path(__file__).resolve().parents[1]
frames = [root / "build" / "frames" / f"f{i:04d}.png" for i in range(0, 48, 2)]
assert all(p.is_file() for p in frames)
out = root / "loop.mp4"
run(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", "12",
     "-i", "-", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-an",
     "-movflags", "+faststart", str(out)], input=b"".join(p.read_bytes() for p in frames),
    check=True)
data = run(["ffprobe", "-v", "error", "-count_frames", "-show_entries",
            "stream=codec_name,width,height,nb_read_frames,duration", "-of", "csv=p=0",
            str(out)], check=True, stdout=PIPE, text=True).stdout.strip()
assert data == "h264,1280,720,2.000000,24", data
print(data)
