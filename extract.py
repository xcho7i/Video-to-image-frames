"""
Video -> frames extractor.

Usage:
    1. Put one or more video files in the `input/` folder.
    2. Run:  python extract.py
    3. Find your frames in `output/<YYYY-MM-DD_HH-MM-SS>/`.

Configure the settings below to change how many frames are extracted.
"""

from datetime import datetime
from pathlib import Path

import cv2

# ---------------------------------------------------------------------------
# Settings — edit these to taste
# ---------------------------------------------------------------------------
# How many frames to grab per second of video. 1 = one image every second.
# Set to None to extract EVERY frame instead.
FRAMES_PER_SECOND = 1

# Output image format: "jpg" or "png".
IMAGE_FORMAT = "jpg"

# JPEG quality (0-100). Only used when IMAGE_FORMAT == "jpg".
JPG_QUALITY = 70

# Video file extensions we look for in the input folder.
VIDEO_EXTENSIONS = {".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm", ".m4v", ".mpg", ".mpeg"}
# ---------------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"


def find_videos() -> list[Path]:
    """Return all video files sitting in the input folder."""
    if not INPUT_DIR.exists():
        return []
    return sorted(
        p for p in INPUT_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in VIDEO_EXTENSIONS
    )


def extract_frames(video_path: Path, dest_dir: Path) -> int:
    """Extract frames from one video into dest_dir. Returns number saved."""
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        print(f"  !! Could not open video: {video_path.name}")
        return 0

    fps = cap.get(cv2.CAP_PROP_FPS)
    if not fps or fps <= 0:
        fps = 30.0  # sensible fallback if the file doesn't report its fps
        print(f"  (fps unknown, assuming {fps:g})")

    # Take every Nth frame. If FRAMES_PER_SECOND is None, take all frames.
    if FRAMES_PER_SECOND is None:
        step = 1
    else:
        step = max(1, round(fps / FRAMES_PER_SECOND))

    ext = IMAGE_FORMAT.lower().lstrip(".")
    save_params = []
    if ext in ("jpg", "jpeg"):
        save_params = [cv2.IMWRITE_JPEG_QUALITY, JPG_QUALITY]

    frame_index = 0
    saved = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if frame_index % step == 0:
            saved += 1
            out_path = dest_dir / f"frame_{saved:06d}.{ext}"
            cv2.imwrite(str(out_path), frame, save_params)
        frame_index += 1

    cap.release()
    print(f"  saved {saved} frame(s) from {frame_index} total (fps {fps:g}, every {step} frame)")
    return saved


def main() -> None:
    INPUT_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    videos = find_videos()
    if not videos:
        print(f"No video files found in: {INPUT_DIR}")
        print(f"Put a video there and run again. Supported: {', '.join(sorted(VIDEO_EXTENSIONS))}")
        return

    # One timestamped folder per run.
    run_stamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    run_dir = OUTPUT_DIR / run_stamp
    run_dir.mkdir(parents=True, exist_ok=True)

    print(f"Found {len(videos)} video(s). Output -> {run_dir}\n")

    total = 0
    for video in videos:
        print(f"Processing: {video.name}")
        # If there are multiple videos, keep each one's frames in its own subfolder.
        if len(videos) > 1:
            dest = run_dir / video.stem
            dest.mkdir(exist_ok=True)
        else:
            dest = run_dir
        total += extract_frames(video, dest)

    print(f"\nDone. {total} frame(s) written to {run_dir}")


if __name__ == "__main__":
    main()
