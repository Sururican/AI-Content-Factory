"""Render and decode synthetic media with the FFmpeg features the pilot needs."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


def executable(name):
    path = shutil.which(name)
    if path is None:
        raise SystemExit(f"Unable to locate {name}. Supply its path or add it to PATH.")
    return str(Path(path).resolve())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ffmpeg", default="ffmpeg")
    parser.add_argument("--ffprobe", default="ffprobe")
    args = parser.parse_args()
    ffmpeg, ffprobe = executable(args.ffmpeg), executable(args.ffprobe)
    with TemporaryDirectory() as temp:
        Path(temp, "fixture.srt").write_text(
            "1\n00:00:00,000 --> 00:00:01,400\nHallo! Ich hätte gern einen Kaffee.\n",
            encoding="utf-8",
        )
        filters = (
            "[0:v]zoompan=z='min(zoom+0.002,1.2)':d=24:s=180x320:fps=24,format=yuv420p[a];"
            "[1:v]zoompan=z=1.1:d=24:s=180x320:fps=24,format=yuv420p[b];"
            "[a][b]xfade=transition=fade:duration=0.5:offset=0.5,"
            "subtitles=fixture.srt,format=yuv420p[v]"
        )
        subprocess.run([
            ffmpeg, "-hide_banner", "-v", "error", "-filter_complex_threads", "1",
            "-f", "lavfi", "-i", "testsrc2=size=180x320:rate=1:duration=1",
            "-f", "lavfi", "-i", "color=navy:size=180x320:rate=1:duration=1",
            "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=1.5",
            "-filter_complex", filters, "-map", "[v]", "-map", "2:a",
            "-c:v", "libx264", "-c:a", "aac", "fixture.mp4",
        ], cwd=temp, check=True)
        result = subprocess.check_output([
            ffprobe, "-v", "error", "-show_entries",
            "stream=codec_name,width,height:format=duration", "-of", "json", "fixture.mp4",
        ], cwd=temp, text=True)
        metadata = json.loads(result)
        video, audio = metadata["streams"]
        if (video["codec_name"], video["width"], video["height"], audio["codec_name"]) != (
            "h264", 180, 320, "aac"
        ) or abs(float(metadata["format"]["duration"]) - 1.5) > 0.05:
            raise SystemExit(f"Unexpected fixture metadata: {metadata}")
        subprocess.run(
            [ffmpeg, "-v", "error", "-xerror", "-i", "fixture.mp4", "-f", "null", "-"],
            cwd=temp, check=True,
        )
        print("Passed libass subtitles, zoompan, xfade, H.264/AAC encoding and decoding.")
        print(result.strip())


if __name__ == "__main__":
    main()
