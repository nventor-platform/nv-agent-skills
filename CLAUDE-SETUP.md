# Use NVENTOR in Claude

## Choose a connection

| Name | Server URL | Best for |
| --- | --- | --- |
| NVENTOR Patent Research | `https://api.nventor.io/mcp` | Your Claude subscription, in-chat research and patent details |
| NVENTOR Agent | `https://nventor.io/mcp` | A saved report from NVENTOR's own agent |

If you already use `https://api.nventor.io/mcp`, keep it. Replace an older, manually uploaded `prior-art` skill separately. Start a new chat. If the tool descriptions still say to start every search with `tac`, refresh the connector's tool list or reconnect. Add the second URL as its own connector if you want saved assessments.

1. Open [Claude Connectors](https://claude.ai/customize/connectors), choose **Add custom connector** and enter the exact URL above. On a managed workspace, an owner may need to add it first.
2. Check the connector name. Choose **OAuth** and **Automatic registration (DCR)** if prompted. Add the connector, select **Connect** and sign in to NVENTOR. Do not enter API keys or passwords in chat.
3. Review the permissions. The Agent connection can save drafts and read reports created through that connection. It cannot approve a search for you.
4. In a new chat, enable the connection you want. If both are enabled, say **Patent Research** or **NVENTOR Agent** to choose. Disable the host's web tools for the chat if you want an enforced no-browsing session.

## Check without spending a search

**Patent Research**

> Use only NVENTOR's validate_query to check `ab_en:(bicycle OR cycle) AND ab_en:(brake OR braking)`. Tell me whether it is valid. Do not run a search.

Look for a tool response with `valid: true`. This tests access and field validation.

**Agent**

> List the tools on NVENTOR Agent without running them or saving anything.

Look for `prepare_assessment` and `get_assessment`. If Claude hasn't loaded the tools, check the connector toggle and sign-in.

## Try each workflow

> Use NVENTOR Patent Research to look up US 2015/0241849 A1. Read the claims and description with NVENTOR and tell me how the mechanism works.

> Use NVENTOR Agent to save this idea for review. A car-door shade extends from a spring-loaded roller when the door opens.

Follow the review link yourself. You can edit the text, see your balance and decide whether to select **Generate report**. To read the result in the same conversation, ask “Check my NVENTOR assessment.” In a new chat, provide the NVENTOR review or results link using the same account and connection.

## Optional skills

Download [prior-art.zip](https://github.com/nventor-platform/nv-agent-skills/releases/download/v1.1.0/prior-art.zip) for the research workflow, [nventor-agent.zip](https://github.com/nventor-platform/nv-agent-skills/releases/download/v1.1.0/nventor-agent.zip) for the saved workflow, or both. In [Claude Plugins](https://claude.ai/plugins), choose **Add → Upload plugin**. If your version shows **Customize → Skills**, use its skill upload option instead. Upload each ZIP separately. Enable the new copy and disable any older duplicate. Uploading the instructions and authorizing the connector are separate steps.

[Claude custom connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) · [Claude skill uploads](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
