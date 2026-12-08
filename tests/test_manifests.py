import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
PLUGIN = ROOT / "plugins" / "venturi-design" / ".claude-plugin" / "plugin.json"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_marketplace_lists_plugin():
    marketplace = load(MARKETPLACE)
    assert marketplace["name"] == "venturi-design"
    assert marketplace["owner"]["name"] == "Venturi AI"
    assert len(marketplace["plugins"]) == 1
    entry = marketplace["plugins"][0]
    assert entry["name"] == "venturi-design"
    assert entry["source"] == "./plugins/venturi-design"
    assert entry["version"] == "1.2.0"
    assert entry["category"] == "design"


def test_plugin_manifest():
    plugin = load(PLUGIN)
    entry = load(MARKETPLACE)["plugins"][0]
    assert plugin["name"] == "venturi-design"
    assert plugin["version"] == "1.2.0"
    assert plugin["version"] == entry["version"]
