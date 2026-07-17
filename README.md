# Video → Images

Extract frames from a video into a timestamped output folder.

## Setup (one time)

```powershell
py -m pip install -r requirements.txt
```

## Use

1. Drop a video file into the **`input/`** folder.
2. Run:

   ```powershell
   py extract.py
   ```

3. Your frames appear in **`output/<date_time>/`**, e.g. `output/2026-07-17_14-30-05/`.

Each run creates a new timestamped folder, so previous extractions are never overwritten.

## Settings

Open `extract.py` and edit the block near the top:

| Setting | Meaning |
|---------|---------|
| `FRAMES_PER_SECOND` | How many images per second of video. `1` = one per second. Set to `None` to extract **every** frame. |
| `IMAGE_FORMAT` | `"jpg"` or `"png"`. |
| `JPG_QUALITY` | JPEG quality, 0–100 (only for jpg). |

## Notes

- Supported input formats: mp4, mov, avi, mkv, wmv, flv, webm, m4v, mpg, mpeg.
- If you put **multiple** videos in `input/`, each gets its own subfolder inside the run folder.
