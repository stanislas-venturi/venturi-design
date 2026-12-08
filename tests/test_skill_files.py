import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "plugins" / "venturi-design" / "skills" / "venturi-design"
DOCTRINE = ROOT / "doctrine"
PLUGIN = ROOT / "plugins" / "venturi-design"
AGENT = PLUGIN / "agents" / "venturi-design-reviewer.md"

HAND_WRITTEN = [
    "SKILL.md",
    "modes/build.md",
    "modes/review.md",
    "modes/client-charter.md",
    "references/surfaces/app-weweb.md",
    "references/surfaces/prototype-html.md",
    "references/surfaces/site.md",
    "references/surfaces/visual-asset.md",
    "references/weweb-limits.md",
    "references/libraries.md",
    "templates/DESIGN.md",
]

PRINCIPLE_KEY = re.compile(r"\b(?:[A-F]|L|M|K|NM|FO|TB|AC|ST)-\d{2}\b")
DECISION_KEY = re.compile(r"\bD\d{1,2}\b")
MD_LINK = re.compile(r"\]\(([^)\s]+)\)")
SKILL_PATH = re.compile(r"(?<![\w./-])((?:modes|references|templates|scripts)/[\w./-]+\.(?:md|mjs))")
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️]")
SHOUTING = re.compile(r"\b(?:BANNED|FORBIDDEN|NEVER|ALWAYS|MUST|CRITICAL|IMPORTANT)\b|\b[A-Z]{3,}(?: [A-Z]{3,}){2,}\b")
META_DECISIONS = {"D21", "D23", "D24", "D25", "D46", "D47", "D55", "D57"}


def skill_files():
    return sorted(SKILL.rglob("*.md"))


def checked_files():
    return skill_files() + [AGENT]


def rel(path):
    base = SKILL if path.is_relative_to(SKILL) else PLUGIN
    return path.relative_to(base).as_posix()


def frontmatter(text):
    assert text.startswith("---\n"), "SKILL.md must open with frontmatter"
    block = text.split("---\n", 2)[1]
    fields = {}
    for line in block.splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def doctrine_keys():
    keys = set()
    for path in (DOCTRINE / "principles").glob("*.jsonl"):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                keys.add(json.loads(line)["key"])
    levels = json.loads((DOCTRINE / "levels.json").read_text(encoding="utf-8"))
    return keys, set(levels["decisions"])


def test_hand_written_files_exist():
    missing = [name for name in HAND_WRITTEN if not (SKILL / name).is_file()]
    assert missing == []
    assert AGENT.is_file()


def test_skill_frontmatter():
    fields = frontmatter((SKILL / "SKILL.md").read_text(encoding="utf-8"))
    assert fields["name"] == "venturi-design"
    description = fields["description"]
    assert 200 <= len(description) <= 1024, len(description)
    assert "WeWeb" in description
    assert "review" in description


def test_skill_md_line_limit():
    lines = (SKILL / "SKILL.md").read_text(encoding="utf-8").splitlines()
    assert len(lines) <= 120, len(lines)


def test_reference_line_limits():
    too_long = {
        rel(path): count
        for path in skill_files()
        if path != SKILL / "SKILL.md"
        if (count := len(path.read_text(encoding="utf-8").splitlines())) > 300
    }
    assert too_long == {}


def test_relative_links_resolve():
    broken = []
    for path in skill_files():
        text = path.read_text(encoding="utf-8")
        for target in MD_LINK.findall(text):
            if re.match(r"^(?:[a-z]+:|#)", target):
                continue
            if not (path.parent / target.split("#")[0]).exists():
                broken.append(f"{rel(path)} -> {target}")
        for target in SKILL_PATH.findall(text):
            if not (SKILL / target).exists():
                broken.append(f"{rel(path)} -> {target}")
    assert broken == []


BARE_NAME = re.compile(r"(?<![\w./-])([\w-]+\.md)\b")
BARE_NAME_DIRS = ["", "modes", "references", "references/topics", "references/surfaces", "templates"]


def test_bare_file_names_in_skill_md_resolve():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    names = set(BARE_NAME.findall(text))
    assert {"floor.md", "copy.md"} <= names
    missing = sorted(n for n in names if not any((SKILL / d / n).is_file() for d in BARE_NAME_DIRS))
    assert missing == []


def test_cited_keys_exist():
    principles, decisions = doctrine_keys()
    unknown = []
    for path in checked_files():
        text = path.read_text(encoding="utf-8")
        unknown += [f"{rel(path)}: {k}" for k in PRINCIPLE_KEY.findall(text) if k not in principles]
        unknown += [f"{rel(path)}: {k}" for k in DECISION_KEY.findall(text) if k not in decisions]
    assert unknown == []


def test_meta_decisions_not_cited():
    cited = [
        f"{rel(path)}: {k}"
        for path in checked_files()
        for k in DECISION_KEY.findall(path.read_text(encoding="utf-8"))
        if k in META_DECISIONS
    ]
    assert cited == []


def test_style_rules():
    offences = []
    for path in checked_files():
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if "—" in line:
                offences.append(f"{rel(path)}:{number} em dash")
            if EMOJI.search(line):
                offences.append(f"{rel(path)}:{number} emoji")
            if SHOUTING.search(line):
                offences.append(f"{rel(path)}:{number} all-caps marker")
    assert offences == []


def test_review_rubric_values():
    text = (SKILL / "modes" / "review.md").read_text(encoding="utf-8")
    rows = dict(re.findall(r"^\| (P[0-3]) \| (-[\d.]+) \|$", text, re.MULTILINE))
    assert rows == {"P0": "-3", "P1": "-2", "P2": "-1", "P3": "-0.5"}
    for verdict in ["shippable", "shippable with reservations", "to rework"]:
        assert f'"{verdict}"' in text


REVIEW = SKILL / "modes" / "review.md"
AGENT_RUBRIC_PATH = "skills/venturi-design/modes/review.md"


def review_axes():
    text = REVIEW.read_text(encoding="utf-8")
    table = text.split("## Axes", 1)[1].split("## Severity", 1)[0]
    return re.findall(r"^\| ([^|]+?) \| .+ \|$", table, re.MULTILINE)[1:]


def test_agent_frontmatter():
    fields = frontmatter(AGENT.read_text(encoding="utf-8"))
    assert fields["name"] == "venturi-design-reviewer"
    assert 100 <= len(fields["description"]) <= 1024, len(fields["description"])
    assert fields["model"] == "inherit"
    tools = [t.strip() for t in fields["tools"].split(",")]
    assert tools == ["Read", "Grep", "Glob"]
    assert not [t for t in tools if re.search(r"browser|chrome|computer", t, re.IGNORECASE)]


def test_agent_points_to_rubric():
    text = AGENT.read_text(encoding="utf-8")
    assert AGENT_RUBRIC_PATH in text
    axes = review_axes()
    assert len(axes) == 6, axes
    assert [a for a in axes if a not in text] == []
    for verdict in ["shippable", "shippable with reservations", "to rework"]:
        assert f'"{verdict}"' in text
    for level, deduction in {"P0": "-3", "P1": "-2", "P2": "-1", "P3": "-0.5"}.items():
        assert re.search(rf"\b{level}\b.*{re.escape(deduction)}\b", text), level
    header = "| Severity | Axis | Key | Location | Issue | Fix |"
    assert header in text
    assert header in REVIEW.read_text(encoding="utf-8")
    assert "absolute path of the venturi-design skill directory" in text
    assert "absolute path of the venturi-design skill directory" in REVIEW.read_text(encoding="utf-8")
    assert '"n/a"' in text and '"provisional"' in text


def test_agent_paths_resolve():
    text = AGENT.read_text(encoding="utf-8")
    paths = set(re.findall(r"skills/venturi-design/[\w./*-]+\.md", text))
    assert AGENT_RUBRIC_PATH in paths
    missing = sorted(p for p in paths if "*" not in p and not (PLUGIN / p).is_file())
    assert missing == []
