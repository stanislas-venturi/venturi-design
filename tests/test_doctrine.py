import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCTRINE = ROOT / "doctrine"
PRINCIPLE_FILES = ["tim-gabe", "reels", "b2b", "negoflow-marketing"]
REQUIRED = ["key", "title", "principle", "category", "scope", "sources"]
LEVELS = {"floor", "default", "finish", "platform-limit", "meta"}
ALL_DECISIONS = [f"D{n}" for n in range(1, 45)]


def load_principles():
    records = []
    for name in PRINCIPLE_FILES:
        path = DOCTRINE / "principles" / f"{name}.jsonl"
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                records.append(json.loads(line))
    return records


def principles_by_key():
    return {record["key"]: record for record in load_principles()}


def test_keys_unique_across_files():
    keys = [record["key"] for record in load_principles()]
    duplicates = sorted({key for key in keys if keys.count(key) > 1})
    assert duplicates == []


def test_required_fields_present():
    for record in load_principles():
        for field in REQUIRED:
            assert record.get(field), f"{record.get('key')} lacks {field}"


def test_duplicates_point_to_existing_keys():
    by_key = principles_by_key()
    for record in by_key.values():
        target = record.get("duplicate_of")
        if target:
            assert target in by_key, f"{record['key']} -> {target}"
            assert target != record["key"]


def test_contradictions_have_tiebreak_or_decision():
    for record in load_principles():
        if "contradiction" in (record.get("flags") or []):
            assert record.get("tiebreak") or record.get("decision"), record["key"]


def test_tiebreaks_are_non_empty_strings():
    for record in load_principles():
        if "tiebreak" in record:
            tiebreak = record["tiebreak"]
            assert isinstance(tiebreak, str) and tiebreak.strip(), record["key"]


def test_decisions_table_complete():
    text = (DOCTRINE / "decisions.md").read_text(encoding="utf-8")
    ids = re.findall(r"^\| (D\d+) \|", text, flags=re.MULTILINE)
    assert sorted(ids, key=lambda d: int(d[1:])) == ALL_DECISIONS


def test_levels_cover_all_decisions():
    levels = json.loads((DOCTRINE / "levels.json").read_text(encoding="utf-8"))
    assert sorted(levels["decisions"], key=lambda d: int(d[1:])) == ALL_DECISIONS
    assert set(levels["decisions"].values()) <= LEVELS
    expected_en = {d for d, level in levels["decisions"].items() if level != "meta"}
    assert set(levels["decisions_en"]) == expected_en
    for decision_id, text in levels["decisions_en"].items():
        assert text.strip(), decision_id
        assert "\u2014" not in text, decision_id
        assert len(text) <= 220, f"{decision_id}: {len(text)} chars"
    by_key = principles_by_key()
    floor_keys = levels["floor_principles"]
    weweb_keys = levels["platform_limits"]["weweb"]
    assert len(floor_keys) == len(set(floor_keys))
    assert len(weweb_keys) == len(set(weweb_keys))
    referenced = floor_keys + weweb_keys
    for key in referenced:
        assert key in by_key, key
        assert not by_key[key].get("duplicate_of"), key


def test_weweb_limits_match_review_findings():
    levels = json.loads((DOCTRINE / "levels.json").read_text(encoding="utf-8"))
    # A visible label is natively feasible in WeWeb; only the programmatic link (FO-39) is a limit.
    assert "FO-01" not in levels["platform_limits"]["weweb"]
    assert "FO-39" in levels["platform_limits"]["weweb"]
    assert "references/weweb-limits.md" in levels["decisions_en"]["D35"]
