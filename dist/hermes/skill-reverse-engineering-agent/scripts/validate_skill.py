#!/usr/bin/env python3
"""
Validate skill structure and detect common risks.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Dict, List, Tuple


DANGEROUS_COMMANDS = [
    r"\brm\s+-rf\b",
    r"\bgit\s+reset\s+--hard\b",
    r"\bgit\s+push\s+--force\b",
]

SENSITIVE_PATTERNS = [
    r"api[_-]?key",
    r"token",
    r"secret",
    r"password",
]


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def parse_frontmatter(text: str) -> Dict[str, str]:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return {}
    meta: Dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta


def detect_missing_refs(root: Path, skill_text: str) -> List[str]:
    missing: List[str] = []
    refs = re.findall(r"\[.*?\]\((.*?)\)", skill_text)
    refs.extend(re.findall(r"`([^`]+(?:\.md|\.py|\.sh|\.json))`", skill_text))

    for ref in refs:
        cleaned = ref.strip()
        if should_ignore_reference(cleaned):
            continue
        cleaned = cleaned.lstrip("./")
        candidate = root / cleaned
        if not candidate.exists() and not reference_exists_by_basename(root, cleaned):
            missing.append(cleaned)
    return sorted(set(missing))


def should_ignore_reference(ref: str) -> bool:
    if not ref:
        return True
    if ref.startswith(("http://", "https://", "#", "mailto:")):
        return True
    if any(marker in ref for marker in ["<", ">", "*", "{", "}", "[", "]"]):
        return True
    if ref.startswith(("garden-", "dist/", "out/", "output/", "review/", "plan/", "source/")):
        return True
    # Inline code often contains runnable commands, not pure file references.
    if re.match(r"^(bash|sh|python|python3|node|npm|npx|curl|git)\s+", ref):
        return True
    if " " in ref and not Path(ref).suffix:
        return True
    return False


def reference_exists_by_basename(root: Path, ref: str) -> bool:
    name = Path(ref).name
    if not name:
        return False
    try:
        return any(p.is_file() and p.name == name for p in root.rglob(name))
    except OSError:
        return False


def scan_patterns(text: str, patterns: List[str]) -> List[str]:
    hits: List[str] = []
    for p in patterns:
        if re.search(p, text, flags=re.IGNORECASE):
            hits.append(p)
    return hits


def classify_level(errors: List[str], warnings: List[str]) -> str:
    if errors:
        return "failed"
    if warnings:
        return "warning"
    return "passed"


def validate_skill(path: Path) -> Dict[str, object]:
    errors: List[str] = []
    warnings: List[str] = []

    skill_file = path / "SKILL.md"
    if not skill_file.exists():
        skill_file = path / "skill.md"
    if not skill_file.exists():
        errors.append("缺少 SKILL.md 或 skill.md")
        return {
            "status": "failed",
            "errors": errors,
            "warnings": warnings,
            "checks": {},
        }

    skill_text = read_text(skill_file)
    meta = parse_frontmatter(skill_text)
    checks: Dict[str, object] = {
        "entry_file": skill_file.name,
        "has_frontmatter": bool(meta),
        "has_name": bool(meta.get("name")),
        "has_description": bool(meta.get("description")),
    }

    if not checks["has_frontmatter"]:
        errors.append("frontmatter 解析失败，需使用 --- 包裹 YAML")
    if not checks["has_name"]:
        errors.append("frontmatter 缺少 name")
    if not checks["has_description"]:
        errors.append("frontmatter 缺少 description")

    missing_refs = detect_missing_refs(path, skill_text)
    checks["missing_references"] = missing_refs
    if missing_refs:
        warnings.append(f"检测到缺失引用文件: {', '.join(missing_refs)}")

    danger_hits = scan_patterns(skill_text, DANGEROUS_COMMANDS)
    checks["dangerous_command_patterns"] = danger_hits
    if danger_hits:
        warnings.append("检测到危险命令模式，建议增加人工确认和白名单控制。")

    sensitive_hits = scan_patterns(skill_text, SENSITIVE_PATTERNS)
    checks["sensitive_keyword_patterns"] = sensitive_hits
    if sensitive_hits:
        warnings.append("检测到敏感字段关键词，请确认没有明文密钥。")

    scripts_dir = path / "scripts"
    checks["scripts_dir_exists"] = scripts_dir.exists() and scripts_dir.is_dir()
    if checks["scripts_dir_exists"]:
        checks["script_files"] = [p.name for p in scripts_dir.iterdir() if p.is_file()]

    status = classify_level(errors, warnings)
    return {
        "status": status,
        "errors": errors,
        "warnings": warnings,
        "checks": checks,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate skill structure and risk patterns.")
    parser.add_argument("--path", required=True, help="Skill root path")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as failure")
    args = parser.parse_args()

    root = Path(args.path).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise SystemExit(f"Invalid skill directory: {root}")

    result = validate_skill(root)
    if args.strict and result["warnings"]:
        result["status"] = "failed"
        result["errors"].append("strict 模式下 warning 被视为失败。")

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Status: {result['status']}")
        if result["errors"]:
            print("Errors:")
            for item in result["errors"]:
                print(f"  - {item}")
        if result["warnings"]:
            print("Warnings:")
            for item in result["warnings"]:
                print(f"  - {item}")
        print("Checks:")
        for key, value in result["checks"].items():
            print(f"  - {key}: {value}")

    if result["status"] == "failed":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
