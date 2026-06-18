#!/usr/bin/env python3
"""
Detect likely skill platform by directory signals.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List, Tuple


def _safe_read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def _collect_file_list(root: Path) -> List[str]:
    files: List[str] = []
    for p in root.rglob("*"):
        if p.is_file():
            files.append(p.relative_to(root).as_posix().lower())
    return files


def _score_platform(files: List[str], skill_text: str, root: Path) -> Dict[str, float]:
    joined = "\n".join(files)
    scores: Dict[str, float] = {
        "cursor": 0.0,
        "openclaw": 0.0,
        "claude-code": 0.0,
        "codex": 0.0,
        "hermes": 0.0,
        "generic": 0.1,
    }

    if "skill.md" in joined:
        scores["generic"] += 0.3

    lower_text = skill_text.lower()
    root_name = root.name.lower()

    if "disable-model-invocation" in lower_text:
        scores["cursor"] += 0.25
        scores["claude-code"] += 0.15

    if "metadata.openclaw" in lower_text or '"openclaw"' in lower_text:
        scores["openclaw"] += 0.45
    if "user-invocable" in lower_text or "requires.bins" in lower_text:
        scores["openclaw"] += 0.2

    if ".claude/" in joined or "plugin" in lower_text:
        scores["claude-code"] += 0.35

    if ".cursor/" in joined or "cursor" in lower_text:
        scores["cursor"] += 0.3

    if "codex" in lower_text or ".codex/" in joined:
        scores["codex"] += 0.35

    if "hermes" in lower_text or "hermes" in root_name:
        scores["hermes"] += 0.35

    # Common skill shape boosts generic fallback.
    if "scripts/" in joined:
        scores["generic"] += 0.1
    if "reference.md" in joined or "references/" in joined:
        scores["generic"] += 0.1

    return scores


def detect_platform(path: Path) -> Tuple[str, float, Dict[str, float]]:
    files = _collect_file_list(path)
    skill_file = path / "SKILL.md"
    if not skill_file.exists():
        # Try lowercase variant
        skill_file = path / "skill.md"
    skill_text = _safe_read_text(skill_file) if skill_file.exists() else ""

    scores = _score_platform(files, skill_text, path)
    ranked = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
    platform, score = ranked[0]
    total = sum(scores.values()) or 1.0
    confidence = max(0.0, min(1.0, score / total * 1.5))
    return platform, round(confidence, 3), scores


def main() -> None:
    parser = argparse.ArgumentParser(description="Detect skill platform by repo signals.")
    parser.add_argument("--path", required=True, help="Skill root path")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    root = Path(args.path).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise SystemExit(f"Invalid skill directory: {root}")

    platform, confidence, scores = detect_platform(root)
    result = {
        "path": str(root),
        "platform": platform,
        "confidence": confidence,
        "score_breakdown": scores,
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Path: {result['path']}")
        print(f"Platform: {result['platform']}")
        print(f"Confidence: {result['confidence']}")
        print("Scores:")
        for key, val in sorted(scores.items(), key=lambda kv: kv[1], reverse=True):
            print(f"  - {key}: {val:.2f}")


if __name__ == "__main__":
    main()
