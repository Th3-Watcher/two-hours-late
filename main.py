"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Google Maps said 4 minutes. Google Maps has never met traffic, weather, or my inability to leave."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
