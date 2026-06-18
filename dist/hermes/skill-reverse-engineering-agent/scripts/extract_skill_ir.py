#!/usr/bin/env python3
"""
Extract a unified Skill IR JSON from a skill directory.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Dict, List, Tuple

from detect_skill import detect_platform


RISK_PATTERNS: List[Tuple[str, str, str]] = [
    (r"\brm\s+-rf\b", "high", "检测到删除命令 rm -rf"),
    (r"\bgit\s+reset\s+--hard\b", "high", "检测到 git reset --hard"),
    (r"\bgit\s+push\s+--force\b", "high", "检测到 git push --force"),
    (r"\b(token|secret|api[_-]?key|password)\b", "medium", "检测到敏感字段关键词"),
]


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def parse_frontmatter(text: str) -> Tuple[Dict[str, str], str]:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return {}, text
    metadata: Dict[str, str] = {}
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
        if ":" in lines[i]:
            k, v = lines[i].split(":", 1)
            metadata[k.strip()] = v.strip().strip('"').strip("'")
    if end_idx is None:
        return {}, text
    body = "\n".join(lines[end_idx + 1 :]).strip()
    return metadata, body


def collect_files(root: Path) -> Dict[str, List[str]]:
    refs: List[str] = []
    scripts: List[str] = []
    templates: List[str] = []
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        lower = rel.lower()
        if lower == "skill.md":
            continue
        if lower.startswith("scripts/"):
            scripts.append(rel)
        elif lower.startswith("templates/"):
            templates.append(rel)
        else:
            refs.append(rel)
    return {"references": sorted(refs), "scripts": sorted(scripts), "templates": sorted(templates)}


def extract_steps(body: str) -> List[Dict[str, object]]:
    steps: List[Dict[str, object]] = []
    step_id = 1
    for line in body.splitlines():
        striped = line.strip()
        if re.match(r"^#{2,4}\s+", striped):
            title = re.sub(r"^#{2,4}\s+", "", striped).strip()
            steps.append(
                {
                    "id": f"S{step_id:02d}",
                    "title": title,
                    "description": f"章节步骤：{title}",
                    "input": [],
                    "output": [],
                }
            )
            step_id += 1
        elif re.match(r"^\d+\.\s+", striped):
            title = re.sub(r"^\d+\.\s+", "", striped).strip()
            steps.append(
                {
                    "id": f"S{step_id:02d}",
                    "title": title[:80],
                    "description": f"编号步骤：{title}",
                    "input": [],
                    "output": [],
                }
            )
            step_id += 1
    if not steps:
        steps.append(
            {
                "id": "S01",
                "title": "主流程",
                "description": "未识别到明确步骤，按主流程处理",
                "input": [],
                "output": [],
            }
        )
    return steps


def extract_tools(text: str, files: Dict[str, List[str]]) -> List[Dict[str, str]]:
    tools: List[Dict[str, str]] = []
    seen = set()
    for cmd in re.findall(r"`([^`]+)`", text):
        lowered = cmd.lower()
        if any(k in lowered for k in ["python ", "bash ", "sh ", "openclaw ", "gh ", "git "]):
            name = cmd.split()[0]
            key = (name, cmd)
            if key in seen:
                continue
            seen.add(key)
            risk = "medium" if any(x in lowered for x in ["rm ", "reset", "force"]) else "low"
            tools.append(
                {
                    "name": name,
                    "kind": "shell",
                    "source": cmd,
                    "risk_level": risk,
                }
            )
    for script in files["scripts"]:
        key = ("script", script)
        if key in seen:
            continue
        seen.add(key)
        tools.append(
            {
                "name": Path(script).name,
                "kind": "script",
                "source": script,
                "risk_level": "medium",
            }
        )
    return tools


def extract_risks(text: str) -> List[Dict[str, str]]:
    risks: List[Dict[str, str]] = []
    idx = 1
    for pattern, level, summary in RISK_PATTERNS:
        if re.search(pattern, text, flags=re.IGNORECASE):
            risks.append(
                {
                    "id": f"R-{idx:02d}",
                    "level": level,
                    "summary": summary,
                    "evidence": f"命中规则: {pattern}",
                    "mitigation": "执行前增加人工确认，并限制危险参数。",
                }
            )
            idx += 1
    return risks


def extract_customization_points(skill_text: str) -> List[Dict[str, str]]:
    points: List[Dict[str, str]] = []
    if "description:" in skill_text:
        points.append(
            {
                "id": "CP-01",
                "type": "trigger",
                "location": "SKILL.md frontmatter.description",
                "change_goal": "按业务改触发语义和适用场景",
                "risk_note": "描述过泛可能误触发，过窄可能不触发。",
            }
        )
    points.append(
        {
            "id": "CP-02",
            "type": "workflow",
            "location": "SKILL.md markdown body",
            "change_goal": "调整步骤顺序、确认点和失败处理",
            "risk_note": "流程改动可能破坏原有成功路径。",
        }
    )
    points.append(
        {
            "id": "CP-03",
            "type": "template",
            "location": "templates/* 或正文示例块",
            "change_goal": "替换输出格式为业务需要的模板",
            "risk_note": "模板字段不一致会导致下游解析失败。",
        }
    )
    return points


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract unified IR from skill files.")
    parser.add_argument("--path", required=True, help="Skill root path")
    parser.add_argument("--output", help="Output JSON file path")
    parser.add_argument("--pretty", action="store_true", help="Pretty-print JSON")
    args = parser.parse_args()

    root = Path(args.path).expanduser().resolve()
    if not root.exists() or not root.is_dir():
        raise SystemExit(f"Invalid skill directory: {root}")

    skill_file = root / "SKILL.md"
    if not skill_file.exists():
        skill_file = root / "skill.md"
    if not skill_file.exists():
        raise SystemExit("No SKILL.md or skill.md found in skill directory.")

    skill_text = read_text(skill_file)
    frontmatter, body = parse_frontmatter(skill_text)
    platform, confidence, _ = detect_platform(root)
    files = collect_files(root)
    steps = extract_steps(body)
    tools = extract_tools(skill_text, files)
    risks = extract_risks(skill_text)
    custom_points = extract_customization_points(skill_text)

    description = frontmatter.get("description", "").strip()
    trigger_terms = []
    if "use when" in description.lower():
        trigger_terms.append("use when")
    trigger_terms.extend(re.findall(r'"([^"]+)"', description))

    ir = {
        "ir_version": "1.0.0",
        "source": {
            "path": str(root),
            "platform": platform,
            "detected_by": "scripts/detect_skill.py",
            "detected_confidence": confidence,
        },
        "metadata": {
            "name": frontmatter.get("name", root.name),
            "description": description or "未提供 description",
            "version": frontmatter.get("version", "0.0.0"),
            "author": frontmatter.get("author", ""),
            "trigger_terms": sorted(set(trigger_terms)),
            "invocation_mode": "manual"
            if frontmatter.get("disable-model-invocation", "").lower() == "true"
            else "mixed",
        },
        "capabilities": {
            "can_do": [
                "逆向理解 skill 结构",
                "输出可改点和风险",
                "生成改造方案和测试方案",
            ],
            "cannot_do": [
                "在未确认情况下自动改动高风险文件",
                "保证所有第三方平台完全兼容",
            ],
            "requires_user_confirmation": [
                "执行自动修改前",
                "命中高风险操作时",
            ],
        },
        "workflow": {
            "steps": steps,
            "branches": [],
            "confirmation_points": [
                "方案确认",
                "高风险命令确认",
            ],
            "stop_conditions": [
                "缺少 SKILL.md",
                "关键校验失败",
            ],
        },
        "tools": tools,
        "files": {
            "entry": skill_file.relative_to(root).as_posix(),
            "references": files["references"],
            "scripts": files["scripts"],
            "templates": files["templates"],
        },
        "prompts": {
            "role_definition": "逆向分析与改造助手",
            "output_constraints": [
                "中文输出",
                "先方案后执行",
                "包含风险说明",
            ],
            "critical_instructions": [
                "优先局部修改",
                "修改前询问确认",
                "禁止危险命令直出",
            ],
        },
        "risks": risks,
        "customization_points": custom_points,
    }

    indent = 2 if args.pretty else None
    payload = json.dumps(ir, ensure_ascii=False, indent=indent)

    if args.output:
        out = Path(args.output).expanduser().resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload + ("\n" if args.pretty else ""), encoding="utf-8")
    else:
        print(payload)


if __name__ == "__main__":
    main()
