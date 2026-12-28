# Diligent4 Plugin for Claude Code

Connect Claude Code to [Diligent4](https://diligent4.com) (formerly Flingoos) — a context platform for workflows and knowledge bases.

## What's included

- **Diligent4 MCP server** — a single unified server that exposes workflows, knowledge bases, and business integrations (Priority ERP, Shopify, Salesforce, TASE) directly from Claude Code
- **Diligent4 skill** — list, search, get, modify, and generate workflows and knowledge; query and act on connected integrations
- **Automations skill** — run a workflow's automation script, test and fix it as a draft, publish it, and undo a change
- **Record skill** — start a workflow recording session from Claude Code with `/record`

## Installation

### Claude Code CLI (all plans)

```
/plugin marketplace add Diligent4/flingoos-plugin
/plugin install flingoos
```

### Claude Cowork (Max, Team, and Enterprise plans)

1. Open the **Plugins** panel in Cowork
2. Go to the **Personal** tab and click **Add marketplace**
3. Enter `Diligent4/flingoos-plugin` and click **Sync**
4. Install the Diligent4 plugin (listed as `flingoos`) from the marketplace list
