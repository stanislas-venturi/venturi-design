import json
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_references as br  # noqa: E402

FIXTURE = ROOT / "tests" / "fixtures" / "doctrine"
REAL = ROOT / "doctrine"


@pytest.fixture
def levels():
    return json.loads((FIXTURE / "levels.json").read_text(encoding="utf-8"))


@pytest.fixture
def decisions():
    return br.load_decisions(FIXTURE / "decisions.md")


@pytest.fixture
def principles():
    return br.load_principles(FIXTURE)


def line_of(text, key):
    return next(line for line in text.splitlines() if line.startswith(f"- {key} "))


def copy_fixture(tmp_path):
    target = tmp_path / "doctrine"
    shutil.copytree(FIXTURE, target)
    return target


def write_principles(doctrine, records):
    path = doctrine / "principles" / "sample.jsonl"
    path.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")


def test_load_decisions(decisions):
    assert sorted(decisions) == ["D1", "D29", "D30"]
    assert decisions["D29"]["subject"] == "Lexique des actions"
    assert set(decisions["D29"]) == {"subject", "decision", "keys"}


def test_invalid_principle_raises(tmp_path):
    doctrine = copy_fixture(tmp_path)
    base = {"key": "X-01", "title": "t", "principle": "p", "category": "forms-input", "scope": "all"}
    broken = {k: v for k, v in base.items() if k != "category"}
    write_principles(doctrine, [broken])
    with pytest.raises(ValueError, match="X-01: missing category"):
        br.load_principles(doctrine)
    write_principles(doctrine, [{**base, "decision": ["D99: nope"]}])
    with pytest.raises(ValueError, match="X-01: unknown decision D99"):
        br.load_principles(doctrine)
    write_principles(doctrine, [{**base, "decision": ["D29/D98: nope"]}])
    with pytest.raises(ValueError, match="unknown decision D98"):
        br.load_principles(doctrine)


def test_duplicates_excluded(levels, decisions, principles):
    assert "T-05" in {p["key"] for p in principles}
    outputs = [br.render_topic(t, principles) for t in br.TOPICS]
    outputs.append(br.render_floor(levels, decisions, principles))
    assert not any("T-05" in text for text in outputs)


@pytest.mark.parametrize(
    "category,topic",
    [
        ("spacing-layout", "layout"),
        ("visual-hierarchy", "layout"),
        ("navigation-ia", "layout"),
        ("typography", "typography-color"),
        ("color", "typography-color"),
        ("components-states", "components-states"),
        ("motion-feedback", "motion"),
        ("forms-input", "forms"),
        ("data-tables", "tables-dense"),
        ("dense-screens", "tables-dense"),
        ("accessibility", "accessibility"),
        ("copy-microcopy", "copy"),
        ("onboarding-activation", "onboarding-retention"),
        ("retention-habit", "onboarding-retention"),
        ("gamification", "onboarding-retention"),
        ("emotion-delight", "onboarding-retention"),
        ("trust-premium", "trust-pricing"),
        ("paywall-pricing", "trust-pricing"),
        ("business-strategy", "trust-pricing"),
        ("process-craft", "process"),
        ("ai-design-pitfalls", "ai-pitfalls"),
    ],
)
def test_topic_map(category, topic):
    assert br.topic_for({"key": "X", "category": category, "scope": "all"}) == topic


def test_topic_map_marketing_asset_override_and_unknown():
    p = {"key": "X", "category": "process-craft", "scope": "marketing-asset"}
    assert br.topic_for(p) == "visuals-generation"
    with pytest.raises(ValueError):
        br.topic_for({"key": "X", "category": "nope", "scope": "all"})


def test_line_format(principles):
    text = br.render_topic("forms", principles)
    line = line_of(text, "T-01")
    assert line == (
        "- T-01 Label every field. Do: Label above; Legend on groups. "
        "Avoid: Placeholder only. Values: max 6 fields. [unverified] [ethics] Decision: D29 (lexicon applies)."
    )
    assert text.startswith(br.HEADER + "\n")


def test_tiebreak_appended_and_empty_numbers_skipped(principles):
    text = br.render_topic("forms", principles)
    assert line_of(text, "T-04").endswith("When in conflict: Use submit validation in long forms.")
    assert "Values" not in line_of(text, "T-03")


def test_pricing_prefix_and_badge(principles):
    line = line_of(br.render_topic("trust-pricing", principles), "T-06")
    assert line.startswith("- T-06 B2C/pricing pages only (D12). Show annual price first.")
    assert "[taste]" in line


def test_multi_decision_entry(principles):
    line = line_of(br.render_topic("forms", principles), "T-02")
    assert line.endswith("Decision: D29, D30 (both apply).")


def test_ordering(principles):
    keys = [
        line.split()[1]
        for line in br.render_topic("forms", principles).splitlines()
        if line.startswith("- ")
    ]
    # P1, P2, then no priority by n_videos desc (T-03 has 5, T-04 has 2)
    assert keys == ["T-01", "T-02", "T-03", "T-04"]


def test_ordering_confidence_then_key():
    base = {"title": "t", "category": "forms-input", "scope": "all", "principle": "p"}
    items = [
        {**base, "key": "B", "n_videos": 1, "confidence": "low"},
        {**base, "key": "C", "n_videos": 1, "confidence": "high"},
        {**base, "key": "A", "n_videos": 1, "confidence": "high"},
    ]
    keys = [line.split()[1] for line in br.render_topic("forms", items).splitlines() if line.startswith("- ")]
    assert keys == ["A", "C", "B"]


def test_floor_contains_floor_decisions_and_principles(levels, decisions, principles):
    text = br.render_floor(levels, decisions, principles)
    assert "- D29 Action lexicon: Save means edit." in text
    assert "- D30 " in text
    assert "- D1 " not in text
    assert "- T-01 " in text and "- T-03 " not in text


def test_defaults_excludes_floor(levels, decisions):
    text = br.render_defaults(levels, decisions)
    assert "- D1 Short onboarding" in text
    assert "- D29 " not in text and "- D30 " not in text


def test_defaults_skip_meta_and_group_finish(decisions):
    levels = {
        "decisions": {"D1": "default", "D29": "finish", "D30": "meta"},
        "decisions_en": {"D1": "One: a.", "D29": "Two: b."},
    }
    text = br.render_defaults(levels, decisions)
    assert text.index("## Defaults") < text.index("- D1 ") < text.index("## Finish") < text.index("- D29 ")
    assert "D30" not in text


def test_floor_marks_platform_limits(levels, decisions, principles):
    text = br.render_floor(levels, decisions, principles)
    mark = " [WeWeb: platform-limit, see references/weweb-limits.md]"
    assert line_of(text, "T-02").endswith(mark)
    assert mark not in line_of(text, "T-01")


def test_floor_marks_spec_rules(levels, decisions, principles):
    mark = " [spec rule: judged once per spec, see modes/review.md]"
    levels = {**levels, "spec_rules": ["D30", "T-01"]}
    text = br.render_floor(levels, decisions, principles)
    assert line_of(text, "D30").endswith(mark)
    assert line_of(text, "T-01").endswith(mark)
    assert mark not in line_of(text, "D29")
    assert mark not in line_of(text, "T-02")
    topic = br.render_topic("forms", principles, spec_keys={"T-01"})
    assert line_of(topic, "T-01").endswith(mark)


def test_spec_rule_must_be_floor(levels, decisions, principles):
    levels = {**levels, "spec_rules": ["D1"]}
    with pytest.raises(ValueError, match="D1: spec rule is not a floor rule"):
        br.render_floor(levels, decisions, principles)


def test_topic_lines_mark_platform_limits(principles):
    mark = " [WeWeb: platform-limit, see references/weweb-limits.md]"
    text = br.render_topic("forms", principles, weweb_keys={"T-02", "T-03"})
    assert line_of(text, "T-02").endswith(mark)
    assert line_of(text, "T-03").endswith(mark)
    assert mark not in line_of(text, "T-01")


def test_build_marks_non_floor_weweb_keys_in_topics(tmp_path):
    doctrine = copy_fixture(tmp_path)
    levels_path = doctrine / "levels.json"
    levels = json.loads(levels_path.read_text(encoding="utf-8"))
    levels["platform_limits"]["weweb"].append("T-03")
    levels_path.write_text(json.dumps(levels), encoding="utf-8")
    out = tmp_path / "out"
    br.build(doctrine, out)
    forms = (out / "references" / "topics" / "forms.md").read_text(encoding="utf-8")
    assert line_of(forms, "T-03").endswith("see references/weweb-limits.md]")
    assert "T-01" in forms and not line_of(forms, "T-01").endswith("]")


def render_one(**fields):
    base = {"key": "X-01", "title": "Title", "principle": "p", "category": "forms-input", "scope": "all"}
    return line_of(br.render_topic("forms", [{**base, **fields}]), "X-01")


def test_do_avoid_deduped_and_capped():
    line = render_one(
        do=["Keep it short.", "keep it short", "Second one", "Third one"],
        dont=["No way", "NO WAY!", "Other", "Another"],
    )
    assert line == "- X-01 Title. Do: Keep it short; Second one. Avoid: No way; Other."


def test_numbers_truncated_on_word_boundary():
    long = "alpha " * 30
    line = render_one(numbers=long)
    values = line.split("Values: ")[1]
    assert values.endswith("...") and len(values) <= 80
    assert "alph..." not in values
    assert render_one(numbers="short value").endswith("Values: short value.")


def test_long_bullet_degrades_but_keeps_tiebreak():
    tiebreak = "Keep this arbitration whole. " * 8
    line = render_one(
        do=["a" * 60 + " x", "b" * 60 + " y"],
        dont=["c" * 60 + " x", "d" * 60 + " y"],
        numbers="n " * 60,
        tiebreak=tiebreak,
    )
    assert len(line) <= br.MAX_BULLET
    assert line.rstrip(".").endswith(tiebreak.strip().rstrip("."))
    assert "Values" not in line


def test_every_decision_token_is_attached_and_validated(tmp_path):
    line = render_one(decision=["D29: refines D30 and D1"])
    assert line.endswith("Decision: D29 (refines D30 and D1).")


D10_PREFIX = "Do not use (D10, borderline mechanic; banned in B2B):"


def test_decision_text_is_rendered():
    line = render_one(
        title="Close the modal on outside click",
        decision=["D35: never close on outside click when the modal holds a modified form"],
    )
    assert line.endswith(
        "Decision: D35 (never close on outside click when the modal holds a modified form)."
    )


def test_several_decisions_keep_each_text():
    line = render_one(decision=["D35: second text", "D29/D30: shared text"])
    assert line.endswith("Decision: D29, D30 (shared text); D35 (second text).")


def test_d10_principle_is_rendered_as_do_not_use():
    line = render_one(
        title="Use streaks",
        do=["Show a streak counter", "Punish missed days"],
        dont=["Hide the streak"],
        decision=["D10: anti-pattern, list as don't, with the reason"],
    )
    assert line.startswith(f"- X-01 {D10_PREFIX} Use streaks.")
    assert "Do:" not in line
    assert "Avoid:" not in line
    assert "streak counter" not in line
    assert "Hide the streak" not in line
    assert line.endswith("Decision: D10 (anti-pattern, list as don't, with the reason).")


def test_d10_pricing_principle_keeps_both_prefixes():
    base = {"key": "X-02", "title": "Hard wall", "principle": "p", "scope": "website"}
    p = {**base, "category": "paywall-pricing", "do": ["Wall"], "decision": ["D10: no", "D12: B2C only"]}
    line = line_of(br.render_topic("trust-pricing", [p]), "X-02")
    assert line.startswith(f"- X-02 {D10_PREFIX} {br.PRICING_PREFIX} Hard wall.")
    assert "Do:" not in line
    assert "Avoid:" not in line


def test_long_bullet_drops_items_before_decision_text():
    decision = "D35: " + "keep this decision text " * 3
    line = render_one(
        do=["a" * 90 + " x", "b" * 90 + " y"],
        dont=["c" * 90 + " x", "d" * 90 + " y"],
        numbers="n " * 60,
        decision=[decision],
        tiebreak="Keep this arbitration whole.",
    )
    assert len(line) <= br.MAX_BULLET
    assert "Values" not in line
    assert "(keep this decision text keep this decision text keep this decision text)" in line
    assert line.endswith("When in conflict: Keep this arbitration whole.")


def test_long_d10_bullet_keeps_prefix_and_tiebreak():
    line = render_one(
        title="T " * 60,
        do=["a" * 90 + " x", "b" * 90 + " y"],
        decision=["D10: " + "reason " * 30],
        tiebreak="Keep this arbitration whole.",
    )
    assert len(line) <= br.MAX_BULLET
    assert line.startswith(f"- X-01 {D10_PREFIX} ")
    assert "Do:" not in line
    assert "Avoid:" not in line
    assert line.endswith("When in conflict: Keep this arbitration whole.")


def test_free_text_unknown_decision_raises(tmp_path):
    doctrine = copy_fixture(tmp_path)
    base = {"key": "X-01", "title": "t", "principle": "p", "category": "forms-input", "scope": "all"}
    write_principles(doctrine, [{**base, "decision": ["D29: see D77"]}])
    with pytest.raises(ValueError, match="X-01: unknown decision D77"):
        br.load_principles(doctrine)


def test_floor_duplicate_raises_duplicate_message(levels, decisions, principles):
    bad = {**levels, "floor_principles": ["T-01", "T-05"]}
    with pytest.raises(ValueError, match="T-05: floor principle is a duplicate"):
        br.render_floor(bad, decisions, principles)


def test_build_removes_stale_topics(tmp_path):
    out = tmp_path / "out"
    stale = out / "references" / "topics" / "old-topic.md"
    stale.parent.mkdir(parents=True)
    stale.write_text("stale", encoding="utf-8")
    paths = br.build(FIXTURE, out)
    assert not stale.exists()
    assert all(p.exists() for p in paths)


def test_build_is_deterministic(tmp_path):
    first = br.build(FIXTURE, tmp_path / "a")
    second = br.build(FIXTURE, tmp_path / "b")
    assert [p.relative_to(tmp_path / "a") for p in first] == [p.relative_to(tmp_path / "b") for p in second]
    for a, b in zip(first, second):
        assert a.read_bytes() == b.read_bytes()
    names = {p.name for p in first}
    assert {"floor.md", "defaults.md", "forms.md", "trust-pricing.md"} <= names
    assert "layout.md" not in names


def test_real_doctrine_respects_size_limits(tmp_path):
    paths = br.build(REAL, tmp_path)
    topics = [p for p in paths if p.parent.name == "topics"]
    assert len(topics) == 13
    for path in paths:
        text = path.read_text(encoding="utf-8")
        assert text.startswith(br.HEADER)
        assert "—" not in text, path.name
        limit = 200 if path.name == "floor.md" else 300
        assert len(text.splitlines()) <= limit, path.name
        if path.name != "defaults.md":
            assert len(text.encode("utf-8")) <= 32 * 1024, path.name
        for line in text.splitlines():
            if line.startswith("- "):
                assert len(line) <= 400, f"{path.name}: {line[:40]} ({len(line)})"
    expected = {p["key"] for p in br.load_principles(REAL) if not p.get("duplicate_of")}
    rendered = [
        line.split()[1]
        for path in topics
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.startswith("- ")
    ]
    assert sorted(rendered) == sorted(expected)
    assert len(rendered) == len(set(rendered))


def test_real_d10_principles_render_as_do_not_use(tmp_path):
    d10 = {
        p["key"]
        for p in br.load_principles(REAL)
        if not p.get("duplicate_of")
        and any(entry.startswith("D10:") for entry in p.get("decision") or [])
    }
    assert len(d10) >= 15
    assert not d10 & {"F-64", "E-40"}
    paths = br.build(REAL, tmp_path)
    seen = set()
    for path in paths:
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("- ") and line.split()[1] in d10:
                key = line.split()[1]
                assert line.startswith(f"- {key} {D10_PREFIX} "), line[:80]
                assert "Do:" not in line, key
                assert "Avoid:" not in line, key
                seen.add(key)
    assert seen == d10


def test_guard_form_principles_left_d10(tmp_path):
    lines = {}
    for path in br.build(REAL, tmp_path):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("- F-64 ") or line.startswith("- E-40 "):
                lines[line.split()[1]] = line
    assert set(lines) == {"F-64", "E-40"}
    for line in lines.values():
        assert "Do not use (D10" not in line
    assert "Do: Show users what they have spent" in lines["F-64"]


def test_generated_files_match_doctrine(tmp_path):
    skill = ROOT / br.SKILL_DIR
    paths = br.build(REAL, tmp_path)
    for path in paths:
        committed = skill / path.relative_to(tmp_path)
        assert committed.read_bytes() == path.read_bytes(), committed.name
    generated = sorted(p.name for p in paths if p.parent.name == "topics")
    committed_topics = sorted(p.name for p in (skill / "references" / "topics").glob("*.md"))
    assert committed_topics == generated


def test_real_floor_never_renders_meta(tmp_path):
    levels = json.loads((REAL / "levels.json").read_text(encoding="utf-8"))
    br.build(REAL, tmp_path)
    for name in ("floor.md", "defaults.md"):
        text = (tmp_path / name).read_text(encoding="utf-8")
        for decision_id, level in levels["decisions"].items():
            if level == "meta":
                assert f"- {decision_id} " not in text
