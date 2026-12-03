# Running under OpenAI Codex

The skills and agent files are written with Claude Code names. Under Codex, translate them as below. Everything else applies unchanged.

## Paths
Codex does not fill in path variables. Resolve them yourself, as absolute paths, and substitute them into every command before running it:
- `CLAUDE_SKILL_DIR`: the folder of the `SKILL.md` you are following.
- `CLAUDE_PLUGIN_ROOT`: two levels above that folder. It must contain `.codex-plugin/plugin.json`; if it does not, stop and tell the user.
- `CLAUDE_PROJECT_DIR`: the output of `git rev-parse --show-toplevel`, or the working directory outside a git repository. Never a folder inside the plugin.

The "Path check" in a skill does not apply once you have resolved all three this way.

## Skills
"Invoke the `exploratory-testing:<name>` skill" means read `<plugin root>/skills/<name>/SKILL.md`, then only the reference files the task needs. `/exploratory-testing:setup` is the `setup` skill of this plugin; tell the user to ask for it by name.

## Agents
Codex plugins cannot ship agents. "Spawn the `exploratory-testing:<agent>` agent" means spawn a new `default` subagent, without the parent's conversation history, whose task is these lines followed by the delegation prompt:

```
You are the <agent> agent of the exploratory-testing plugin.
Read <plugin root>/agents/<agent>.md and follow it as your instructions (ignore its front matter).
Plugin root: <plugin root>
Read <plugin root>/skills/shared-context/references/codex.md to translate tool and skill names.
```

- The user asking for an engagement is the request to delegate: use subagents, one at a time, never in parallel.
- "Resume the agent" means send a message to the same subagent. If that fails, spawn a new one as the skill describes.
- If you cannot spawn subagents, stop and tell the user. Do not run the agent's work in the main thread.

## Tools
- `AskUserQuestion`: ask in a plain message and wait for the answer.
- `Read`, `Grep`, `Glob`, `Write`, `Edit`: use the shell and file editing tools you have.
- `WebSearch`, `WebFetch`: your web search tool, if enabled.
- MCP servers are `playwright`, `appium-mcp` and `xcodebuild`; the tool names (`browser_type`, `appium_set_value`, ...) are the same. Use only the servers the agent's `tools` line lists: Codex does not enforce it.
- Pass absolute paths to MCP tools. The servers do not start in the project folder.

## Safety
Never open, read or search `~/exploratory-testing/secrets.env`. Do not rely on the sandbox to stop you.
