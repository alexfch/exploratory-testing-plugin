import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class CodexFilesTest(unittest.TestCase):
    def test_manifests_agree(self):
        claude, codex = load(".claude-plugin/plugin.json"), load(".codex-plugin/plugin.json")
        for key in ("name", "version", "description", "author"):
            self.assertEqual(claude[key], codex[key], key)

    def test_mcp_servers_agree(self):
        claude, codex = load(".mcp.json")["mcpServers"], load(".mcp.codex.json")["mcpServers"]
        self.assertEqual(claude.keys(), codex.keys())
        for name, server in claude.items():
            args = [a.replace("${CLAUDE_PLUGIN_ROOT}/", "") for a in server["args"]]
            self.assertEqual(args, codex[name]["args"], name)
            self.assertEqual(server["command"], codex[name]["command"], name)


if __name__ == "__main__":
    unittest.main()
