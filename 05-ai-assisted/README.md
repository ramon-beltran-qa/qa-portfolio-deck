# Module 5: AI-assisted testing (Cline + MCP)

How AI agents help write and maintain this portfolio, and what keeps them in check.

## Setup
- **Agent:** [Cline](https://github.com/cline/cline) inside a self-hosted code-server container (Docker).
- **Model:** local LLM through Ollama (Qwen3 14B, 32k context), no cloud calls needed.
- **MCP servers:**
  - `@playwright/mcp`: the agent can open and inspect the app under test in a real browser
  - `@modelcontextprotocol/server-filesystem`: read/write limited to the projects folder

## Rules the agent must follow ([`clinerules/`](clinerules/))
| File | What it enforces |
|---|---|
| `01-qa-standards.md` | Test case and bug report format, naming |
| `02-playwright-python.md` | pytest-playwright fixtures, Page Object Model, `expect()` assertions, TC/REQ in docstrings |
| `03-git-workflow.md` | No direct push to main, commit format, tests must pass first |
| `memory-bank.md` | The agent keeps project context in files; if they contradict the code, the code wins |

## Workflows ([`clinerules/workflows/`](clinerules/workflows/))
Repeatable tasks the agent runs step by step: `new-playwright-test`, `bug-report`, `run-tests`,
`ci-check`, `performance-test`, `update-portfolio`. Each one stops and reports on the first failure.

## Hooks ([`clinerules/hooks/`](clinerules/hooks/))
Every agent event (prompt, tool use, task start/complete/cancel) is appended to an **audit log**
(`hooks.log`), so every change the agent made can be reviewed afterwards.

## Human review gate
AI output is never trusted as is. Example: the first k6 script the local model wrote had three errors
(an import that does not exist in k6, wrong threshold syntax, wrong rate syntax); they were caught in
review and fixed before commit. The final gate is CI: nothing is considered done until the three
GitHub Actions jobs are green.
