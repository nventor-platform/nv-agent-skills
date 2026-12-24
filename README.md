# NVENTOR connectors

Choose who does the search and where the results go. Both connectors work independently.

| | NVENTOR Patent Research | NVENTOR Agent |
| --- | --- | --- |
| URL | `https://api.nventor.io/mcp` | `https://nventor.io/mcp` |
| Analysis | Your chat model, using your AI subscription | NVENTOR's report agent |
| Result | In your conversation | Saved in your personal NVENTOR account, with up to five matches in chat |
| Usage | No NVENTOR report credit. Patent data services may be metered. | An included search or one existing report credit after you confirm in NVENTOR |
| Optional skill | [prior-art](skills/prior-art/SKILL.md) | [nventor-agent](agent/skills/nventor-agent/SKILL.md) |
| Example | “Use NVENTOR Patent Research to compare this idea with US patents in chat.” | “Use NVENTOR Agent to save this idea and prepare a report for review.” |

[Connect in Claude](CLAUDE-SETUP.md) · [Install in a coding agent](INSTALL.md)

For manual skill uploads, download [prior-art.zip](https://github.com/nventor-platform/nv-agent-skills/releases/download/v1.1.0/prior-art.zip) or [nventor-agent.zip](https://github.com/nventor-platform/nv-agent-skills/releases/download/v1.1.0/nventor-agent.zip). Keep each ZIP intact. If you already uploaded an earlier skill, replace it and start a new chat.

## What to expect

**Patent Research** uses NVENTOR's search, lookup, patent text, citations and query validation tools. The chat model clarifies your idea, searches by essential concepts, compares the closest documents and explains the evidence. It can also examine a specific publication or compare claims. It builds links for you to open. By default all patent research stays within NVENTOR. Other tools the chat host offers remain under your control.

**Agent** saves an idea draft when you ask. Review the wording and cost in NVENTOR and select **Generate report** to start. You can return to chat for status, the main findings and a link to the full report. Connecting, saving, reviewing and checking status don't spend a report credit. If an assessment fails, retry from its original review link.

The two workflows follow similar research steps. Their rankings can differ because the chat model does its own comparison while the saved report uses NVENTOR's ranking pipeline. Neither provides legal advice or establishes patentability. Share only material you are authorized to submit.
