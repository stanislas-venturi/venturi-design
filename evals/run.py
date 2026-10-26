"""Run one behavioural eval scenario with or without the venturi-design plugin.

Usage: python3 evals/run.py <scenario-id> <with|without> [--label NAME]

The scenario (prompt, fixture, tools) is read from evals/scenarios.md. The fixture is copied
into a fresh temporary directory initialised as a git repository, `claude -p` runs there, and
the tool trace plus the final answer are written to evals/runs/<id>-<label>.md.
"""

import argparse
import datetime
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EVALS = Path(__file__).resolve().parent
ROOT = EVALS.parent
PLUGIN = ROOT / "plugins" / "venturi-design"
REVIEW_EXTRA_TOOLS = "Task,Agent"
TIMEOUT_SECONDS = 900
HOME = str(Path.home())


def sanitize(text, work=None):
    """Replace local absolute paths by placeholders: <repo>, <work>, <scratch>, ~."""
    if work is not None:
        for form in {str(work), str(Path(work).resolve())}:
            text = text.replace(form, "<work>")
    text = text.replace(str(ROOT), "<repo>")
    text = re.sub(r"/private/tmp/claude-\d+/[^\s`'\")\]]*", "<scratch>", text)
    text = re.sub(r"(?:/private)?/var/folders/[^\s`'\")\]]*?venturi-eval-[A-Za-z0-9_]+", "<work>", text)
    text = re.sub(r"(?:/private)?/var/folders/[^\s`'\")\]]*", "<work>", text)
    text = text.replace(HOME, "~")
    return re.sub(r"/Users/[^/\s`'\")\]]*", "~", text)


def load_scenario(scenario_id):
    text = (EVALS / "scenarios.md").read_text(encoding="utf-8")
    for section in re.split(r"^## ", text, flags=re.M)[1:]:
        if section.split()[0] != scenario_id:
            continue
        fixture = re.search(r"^- Fixture: (.+)$", section, re.M)
        tools = re.search(r"^- Tools: ([^;\n]+)", section, re.M)
        prompt = re.search(r"```prompt\n(.*?)\n```", section, re.S)
        missing = [name for name, m in (("Fixture", fixture), ("Tools", tools), ("prompt", prompt)) if not m]
        if missing:
            sys.exit(f"scenario {scenario_id} in scenarios.md lacks: {', '.join(missing)}")
        fixture, tools, prompt = fixture.group(1), tools.group(1).strip(), prompt.group(1).strip()
        path = re.search(r"`([^`]+)`", fixture)
        return {"fixture": path.group(1) if path else None, "tools": tools, "prompt": prompt}
    sys.exit(f"unknown scenario {scenario_id}")


def prepare_workdir(fixture):
    work = Path(tempfile.mkdtemp(prefix="venturi-eval-"))
    if fixture:
        source = EVALS / "fixtures" / fixture
        if source.is_dir():
            shutil.copytree(source, work, dirs_exist_ok=True)
        else:
            shutil.copy2(source, work / source.name)
    subprocess.run(["git", "init", "-q"], cwd=work, check=True)
    return work


def summarize_input(name, data):
    for key in ("skill", "file_path", "pattern", "command", "subagent_type", "description", "path"):
        if key in data:
            return f"{key}={str(data[key])[:160]}"
    return json.dumps(data, ensure_ascii=False)[:160]


def render(events, stderr):
    trace, result = [], None
    for event in events:
        if event.get("type") == "assistant":
            depth = "  " if event.get("parent_tool_use_id") else ""
            for item in event["message"].get("content", []):
                if item.get("type") == "tool_use":
                    trace.append(f"{depth}- {item['name']}: {summarize_input(item['name'], item.get('input', {}))}")
        elif event.get("type") == "user":
            content = event.get("message", {}).get("content", [])
            for item in content if isinstance(content, list) else []:
                if item.get("type") == "tool_result" and item.get("is_error"):
                    text = item.get("content")
                    text = text if isinstance(text, str) else json.dumps(text, ensure_ascii=False)
                    trace.append(f"  - error: {text[:200]}")
        elif event.get("type") == "result":
            result = event
    answer = (result or {}).get("result") or "(no final answer)"
    if stderr.strip():
        answer += f"\n\n## stderr\n\n```\n{stderr.strip()}\n```"
    return trace, answer, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("scenario")
    parser.add_argument("variant", choices=["with", "without"])
    parser.add_argument("--label")
    args = parser.parse_args()

    scenario = load_scenario(args.scenario)
    tools = scenario["tools"]
    command = ["claude", "-p", "--output-format", "stream-json", "--verbose"]
    if args.variant == "with":
        command += ["--plugin-dir", str(PLUGIN)]
        if args.scenario.startswith("R"):
            tools += "," + REVIEW_EXTRA_TOOLS
    command += ["--allowedTools", tools]

    work = prepare_workdir(scenario["fixture"])
    try:
        run = subprocess.run(command, cwd=work, input=scenario["prompt"], capture_output=True,
                             text=True, timeout=TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired:
        sys.exit(f"{args.scenario} {args.variant}: claude -p did not finish within {TIMEOUT_SECONDS} s")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    events = []
    for line in run.stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            events.append({"type": "raw", "text": line})
    trace, answer, result = render(events, run.stderr + "".join(
        e["text"] + "\n" for e in events if e.get("type") == "raw"))

    label = args.label or args.variant
    out = EVALS / "runs" / f"{args.scenario}-{label}.md"
    out.parent.mkdir(exist_ok=True)
    version = subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip()
    header = [
        f"# {args.scenario} {label}",
        "",
        f"- Date: {datetime.datetime.now().isoformat(timespec='minutes')}",
        f"- Claude Code: {version}",
        f"- Plugin: {'loaded with --plugin-dir' if args.variant == 'with' else 'not loaded'}",
        f"- Allowed tools: {tools}",
        f"- Fixture: {scenario['fixture'] or 'none'}",
        f"- Exit code: {run.returncode}; turns: {(result or {}).get('num_turns')}",
        "",
        "## Prompt",
        "",
        scenario["prompt"],
        "",
        "## Tool trace",
        "",
        *(trace or ["(no tool call)"]),
        "",
        "## Final answer",
        "",
        answer,
        "",
    ]
    out.write_text(sanitize("\n".join(header), work), encoding="utf-8")
    print(f"{out.relative_to(ROOT)} (exit {run.returncode})")


if __name__ == "__main__":
    main()
