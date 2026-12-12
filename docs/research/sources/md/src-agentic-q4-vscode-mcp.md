AI agents: See [llms.txt](https://code.visualstudio.com/llms.txt) for documentation discovery and navigation. Documentation articles are also available as Markdown by appending `.md` to the article URL.

[🧹 Read how we used AI to review 25,000 VS Code issues.](https://code.visualstudio.com/blogs/2026/12/10/vscode-sweeper?source=vsc-website-banner)

[🎬 Watch the VS Code session recordings from Microsoft Ignite.](https://ignite.microsoft.com/sessions?source=vsc-website-banner)

[💡 Join us live on December 15 for GitHub Copilot Day.](http://aka.ms/githubcopilotday?source=vsc-website-banner)

Dismiss this update

# Add and use MCP servers in VS Code

Copy as Markdown

- Copy as Markdown
- [View as Markdown](https://code.visualstudio.com/docs/agent-customization/mcp-servers.md)
- [Ask in VS Code](vscode://GitHub.Copilot-Chat/chat?prompt=Read%20https%3A%2F%2Fcode.visualstudio.com%2Fdocs%2Fagent-customization%2Fmcp-servers%20and%20answer%20questions%20about%20the%20content.&windowId=_blank)
- [Ask in VS Code Insiders](vscode-insiders://GitHub.Copilot-Chat/chat?prompt=Read%20https%3A%2F%2Fcode.visualstudio.com%2Fdocs%2Fagent-customization%2Fmcp-servers%20and%20answer%20questions%20about%20the%20content.&windowId=_blank)

---

Add an MCP server when Copilot needs tools or data that aren't already available, such as querying a database or searching a documentation service. [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) connects agents to these tools and data sources.

Choose how to add the capability you need:

- **Connect a supported service:** use a [Copilot connector](https://code.visualstudio.com/docs/agent-customization/copilot-connectors) **Copilot connectors** is in preview and might change before it becomes generally available. . GitHub manages configuration and authentication without local server setup.
- **Find a published integration:** [browse servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers#_find-and-install-a-server) or [install an agent plugin](https://code.visualstudio.com/docs/agent-customization/agent-plugins#_discover-and-install-plugins) that bundles MCP tools.
- **Add a server directly:** [use a publisher's URL or launch command](https://code.visualstudio.com/docs/agent-customization/mcp-servers#_add-a-server-by-url-or-command).

## Before you start

- [Enable AI features](https://code.visualstudio.com/docs/getstarted/overview#_enable-ai-features) and open a local project folder in VS Code.
- Select **Copilot** in the **Session Target** dropdown. The connection example below uses a personal configuration.

Caution

Local MCP servers can run code on your machine, and tools can access services using your permissions. Review the publisher, command or endpoint, and requested access before installing or starting a server. Learn about [MCP server trust](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers#_mcp-server-trust).

## Find and install a server

### Discover servers in the Customization Marketplace (Preview)

Use the [Customization Marketplace](https://code.visualstudio.com/docs/agent-customization/overview#_discover-and-install-existing-customizations-preview) to find existing server integrations:

1. Run **Chat: Open Customizations** from the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) and select **Browse**.
2. Select **GitHub Feed** from the source menu and search by name or with `@type:mcp`.
3. Review the publisher, server capabilities, and setup requirements, then select **Install** when available.
4. Complete the publisher's setup and [use the server's tools](https://code.visualstudio.com/docs/agent-customization/mcp-servers#_use-your-servers-tools).

GitHub Feed is Experimental and requires a harness that provides marketplace search. Availability also depends on organization policy. If discovery or automatic installation isn't available, [add the publisher's URL or command](https://code.visualstudio.com/docs/agent-customization/mcp-servers#_add-a-server-by-url-or-command) instead.

You can also select a plugin marketplace and [install a plugin that bundles MCP servers](https://code.visualstudio.com/docs/agent-customization/agent-plugins#_install-a-plugin-from-a-marketplace). Adding a marketplace makes its plugins available to browse but doesn't install them.

**Other discovery and installation options**

- Run **MCP: Browse MCP Servers** to open server discovery.
- To import configuration from another application, run **MCP: Add Server** and choose **Add from another application**. See [supported discovery sources](https://code.visualstudio.com/docs/agents/reference/mcp-configuration#_automatic-mcp-server-discovery).
- If you have a package or image name, run **MCP: Add Server** and choose **NPM Package**, **Pip Package**, or **Docker Image** when available. Model assistance generates a configuration. Review its command, publisher, and credential requirements before accepting it, and install the required runtime.

## Add a server by URL or command

Provide the publisher's URL or launch command so Copilot knows how to access an existing MCP server. Use a URL for a remote server or a command to start a local server process.

If you already installed a server or connected a connector, continue to [use its tools](https://code.visualstudio.com/docs/agent-customization/mcp-servers#_use-your-servers-tools).

For a first server, try the [Microsoft Learn MCP server](https://learn.microsoft.com/en-us/training/support/mcp). It searches official Microsoft documentation and requires no authentication or local runtime.

1. With **Copilot** selected, run **Chat: Open Customizations** and select **MCP Servers**. Select **Add Server** (**+**) in the **User** group.
2. Choose **HTTP (HTTP or Server-Sent Events)** and enter the server endpoint. For the Microsoft Learn MCP server, use `https://learn.microsoft.com/api/mcp`.
3. Enter a unique server ID, such as `microsoftLearn`.
4. Select **Global**, then **Copilot Global**. This personal configuration is shared across your workspaces and compatible Copilot experiences on the same host, including Copilot CLI. For sharing within a workspace, see [Choose a configuration destination](https://code.visualstudio.com/docs/agent-customization/mcp-servers#_choose-a-configuration-destination).

   If **Copilot Global** isn't available, check the [Copilot harness requirements](https://code.visualstudio.com/docs/agents/run/agent-harnesses#_copilot).
5. Review any server trust requests before accepting them.

For another HTTP server, substitute the publisher's endpoint and follow its authentication instructions. Don't paste credentials into chat or put them in shared configuration. For API keys or configuration copied from another client, check the [authentication and compatibility guidance](https://code.visualstudio.com/docs/agents/reference/mcp-configuration#_authentication-and-secrets).

**Add a server with a launch command (stdio)**

For a server that runs as a local process, choose **Command (stdio)** instead of HTTP and enter the publisher's launch command. Install its runtime where the server runs.

For example, the [Playwright MCP server](https://github.com/microsoft/playwright-mcp) requires Node.js 18 or newer with `npx` available:

```bash
npx -y @playwright/mcp@latest
```

Use `playwright` as the server ID and follow the remaining connection steps. For browser tasks that don't require an MCP server, consider the [built-in browser tools](https://code.visualstudio.com/docs/agents/run/browser-tools).

As an alternative to the Agent Customizations editor, run **MCP: Add Server** from the Command Palette to start the guided flow.

## Use your server's tools

Ask Copilot for a task that needs the connected service, such as finding official documentation for an API. Copilot selects relevant tools, so you don't need to name the server in every request. Naming it explicitly can help when testing a connection or directing a request to a specific service.

Review startup, sign-in, or tool approval requests as they appear. Approve only actions you understand. Depending on the server, you might also encounter:

- **Input requests:** the server asks for missing information, such as a filter or date range. Don't enter passwords or API keys in these forms. Learn about [server input requests](https://code.visualstudio.com/api/extension-guides/ai/mcp#elicitation).
- **Interactive results (Experimental):** [MCP Apps](https://code.visualstudio.com/api/extension-guides/ai/mcp#mcp-apps) display forms, visualizations, or other controls alongside a tool result.

### Verify the first tool call

To check your setup, name the server and a low-impact task. For Microsoft Learn:

```prompt
Use the Microsoft Learn MCP tools to find the official documentation for the Kusto Query Language where operator. Summarize its syntax and link to the documentation. Do not change files.
```

Expand the tool call in the conversation. Confirm that it used Microsoft Learn and returned documentation for the Kusto `where` operator, not a similarly named operator in another language. The answer should reflect that result. A plausible answer without a tool call doesn't verify the connection.

For another server, choose a low-impact task supported by its tools and inspect the result in the same way.

## If the server does not work

| What you observe | Next step |
| --- | --- |
| The server doesn't appear or cannot start. | Check its configuration scope, runtime requirements, and [server output](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers#_view-server-output). |
| Sign-in or a connection fails. | Check the publisher's authentication instructions and your organization's access restrictions. See [MCP troubleshooting](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers#_troubleshoot-mcp-servers). |
| The server runs, but no tool from it is called. | Check [tool availability and invocation](https://code.visualstudio.com/docs/agents/agent-troubleshooting/chat-debug-view#_an-mcp-tool-is-not-being-invoked). |

After correcting the problem, repeat the request and inspect the tool output again.

## Choose a configuration destination

The connection example uses a personal configuration. Choose a different destination when you need to share a server:

| Your goal | Destination |
| --- | --- |
| Use a server across your workspaces and compatible Copilot experiences, including Copilot CLI. | **Global** > **Copilot Global** on the same host. |
| Share server configuration with teammates working in the same workspace. | Workspace-root `.mcp.json`, when offered in the guided flow. Share the file with the workspace, for example through source control. |

**Copilot Global** applies to clients that read the same personal Copilot configuration. It doesn't synchronize configuration across machines or guarantee shared authentication credentials.

See the [configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration#_configuration-file) for workspace setup availability, file locations, supported fields, and authentication. For remote hosts or containers, follow the [remote setup guidance](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers#_remote-workspaces-and-dev-containers).

For existing Local harness The Local harness is deprecated and will be removed in February 2027. Move your workflows to the Copilot harness before then. [Learn more about Local harness deprecation](https://code.visualstudio.com/docs/agents/run/move-to-copilot). configurations, use the [compatibility reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration#_editor-managed-configuration-for-local-harness-compatibility) instead of copying their settings into a new configuration.

## Manage an existing server

Open **Chat: Open Customizations** > **MCP Servers** to manage your servers. If you only wanted to try a server, use its ellipsis (**...**) menu to **Disable** or **Uninstall** it. Stopping a server only ends its current run, and a later request can start it again.

For connectors, [disconnect the service](https://code.visualstudio.com/docs/agent-customization/copilot-connectors#_disconnect-a-service) instead. If **Uninstall** isn't available for another server, follow the [removal instructions for its configuration source](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers#_control-or-remove-a-server).

For editing connections, server output, and sharing configuration, see [Manage and troubleshoot MCP servers](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers). To control which tools the agent can use, see [Manage available tools](https://code.visualstudio.com/docs/agents/run/tools#_manage-available-tools).

## Related resources

- [Use tools with agents](https://code.visualstudio.com/docs/agents/run/tools)
- [MCP configuration reference](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

12/9/2026