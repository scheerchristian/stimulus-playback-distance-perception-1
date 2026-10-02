import json
from pathlib import Path

videos_dir = Path(__file__).resolve().parent / "videos"
manifest_path = videos_dir / "manifest.json"

videos = sorted(p.name for p in videos_dir.glob("*.mp4"))

manifest_path.write_text(
    json.dumps(videos, indent=4, ensure_ascii=False) + "\n",
    encoding="utf-8",
)

print(f"Wrote {len(videos)} videos to {manifest_path.relative_to(Path(__file__).resolve().parent)}")
for name in videos:
    print(f"  - {name}")
