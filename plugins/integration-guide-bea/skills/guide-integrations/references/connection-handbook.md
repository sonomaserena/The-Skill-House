# MCP and API Connection Handbook

A reusable setup and troubleshooting guide for Serena Sonoma

Use this handbook to connect future plugins with less repeated setup. Start with the checklist, complete the worksheet, and verify each stage before moving on. Research Architect supplies the worked example; other projects may use different providers and authentication methods.

## Quick start checklist

- [ ] Define one useful first action and the result that will prove it worked.

- [ ] Choose a route: existing plugin, existing MCP server, API integration, or custom MCP gateway. See section 1.

- [ ] Record the exact URLs, permissions, accounts, and secret locations. See section 2.

- [ ] If building a gateway, test one upstream API request and one MCP tool locally. See section 3.

- [ ] For protected access, configure the identity provider, user access, and application access. Auth0 example: section 4.

- [ ] Deploy and inspect startup logs. Then verify discovery and rejection of unauthenticated requests. See section 5.

- [ ] Connect from the target app, discover tools, and execute a real request. Record the result. See section 5.

- [ ] Attach the connection to the intended plugin and verify its original workflow still works. See section 8.

- [ ] Save the working version, test evidence, and next maintenance action. See sections 8 and 9.

**If something fails:** stop at that stage, collect the exact error, make one targeted change, and repeat the failed check. The troubleshooting guide is in section 6.

## Find what you need

- 1 Choose the connection
- 2 Record configuration before setup
- 3 Build and deploy only what you need
- 4 Configure protected access with Auth0
- 5 Verify the connection in stages
- 6 Troubleshoot the earliest failed stage
- 7 Research Architect worked example
- 8 Integrate and maintain the plugin
- 9 Copyable handoff and resume templates
- 10 Sources and scope

Version 1.0 • Prepared October 22, 2026. Interface labels and compatibility can change. Check the linked official documentation before each new build. Historical results in this guide come from the supplied setup conversation; they were not re-tested while writing the handbook.

## 1 Choose the connection

An API is a service interface that software can call. MCP gives an AI client a standard way to discover and use tools. A gateway can expose MCP tools while calling several APIs behind the scenes.

| Part | Purpose | Research Architect example |
| --- | --- | --- |
| Plugin instructions | Define the workflow and how to use results. | Research method and Bastien interface. |
| MCP server | Describes tools and handles their requests. | Research Architect MCP Gateway. |
| Upstream API | Provides the external data or action. | OpenAlex, Crossref, Europe PMC. |
| Hosting | Runs your server at a reachable address. | Render; source maintained in GitHub. |
| Identity provider | Signs users in and issues access tokens. | Auth0. |

### Pick the shortest suitable route

| Your situation | Recommended starting point |
| --- | --- |
| An installed plugin already provides the action | Connect it and test the exact task. |
| The provider offers a compatible hosted MCP server | Use its documented endpoint and sign-in flow. |
| Only an API exists and your host supports direct API actions | Use the host’s supported schema and authentication setup. |
| You need custom tools or several data sources | Build or extend an MCP gateway around the APIs. |
| The tool only needs to run on your computer | Consider local MCP if the chosen client supports it. |

A local STDIO server runs as a process on a machine. A remote HTTP server is reached through a URL. Hosted ChatGPT use and local desktop configuration have different connection paths; confirm support in the exact app you will use. [S2]

### Keep the two authentication layers clear

ChatGPT authenticates to your gateway using the gateway’s configured access method. Separately, the gateway authenticates to an upstream provider using that provider’s key or OAuth credentials. An OpenAlex API key belongs to the second layer.

For OAuth, access tokens must be intended for the receiving service. Do not forward a gateway access token unchanged to another API. Use a separate upstream credential or a provider-supported delegated flow. [S8]

**Decision to record:** “My plugin will let me ______ using ______. I will prove it works by ______.”

## 2 Record configuration before setup

Create one worksheet per integration. Copy exact values from the provider and your application configuration. Keep secret values in a password manager or deployment secret store; record only their names and locations here.

| Field | What to record |
| --- | --- |
| Project and target app | Plugin name, owner, app surface, personal or shared use. |
| Source and deployment | Repository, branch, hosting service, runtime and dependency versions. |
| MCP endpoint | Complete tool URL, for example https://tools.example.com/mcp |
| Resource identifier | Exact canonical identifier advertised in protected resource metadata. |
| Expected audience | Token audience your gateway validates; align with provider registration. |
| Issuer | Exact authorization-server identifier, including its trailing slash if present. |
| Discovery URLs | Protected resource metadata and authorization-server metadata URLs. |
| Client registration | CIMD, DCR, or pre-registered client; record ID when available. |
| Callback URL | Copy from the target client’s actual setup flow; never guess it. |
| Access | Required scopes, user role, application grants, read or write actions. |
| Upstream provider | API base URL, docs, authentication method, quota and cost constraints. |
| Secrets | Variable names, storage locations, owner and rotation date only. |

### Check URL relationships

The endpoint is where requests go. The resource identifier identifies what access is requested. The audience identifies whom the token is for. For our Auth0 gateway, these used the same full URL ending in /mcp. Other architectures can differ; verify the advertised resource and issued audience together. [S1, S4]

The issuer and callback are different addresses with different jobs. Preserve exact strings. A hostname allowlist typically has its own format; use the server’s parser and documentation to determine it.

### Example environment template

```dotenv
MCP_PUBLIC_URL=https://tools.example.com/mcp
AUTH0_AUDIENCE=https://tools.example.com/mcp
AUTH0_ISSUER=https://YOUR-TENANT.auth0.com/
MCP_ALLOWED_HOSTS=tools.example.com
UPSTREAM_API_KEY=SET_IN_HOST_SECRET_STORE
```

This template mirrors our gateway’s naming pattern. Environment variable names are application-specific. Confirm what the new code actually reads; these values alone do not implement authentication.

## 3 Build and deploy only what you need

### When connecting directly to an API

1. **Read the provider contract.** Identify the endpoint, method, required parameters, authentication method, response fields, pagination, usage limits and permitted uses.

2. **Test one small request.** Use the provider’s documented example in a trusted local tool. Confirm the status and actual data. Keep keys out of screenshots, shared URLs and source files.

3. **Configure the target host.** If it supports direct API actions, supply its required schema and secure credential configuration. A REST URL cannot be assumed to work in an MCP server URL field.

4. **Verify the action in context.** Run the intended plugin task. Check required fields, empty results, denied access and a provider error. Record what happened.

Use this path only when the selected host supports it. If it requires MCP, wrap the API in a gateway or use a provider’s existing MCP integration.

### When building or extending a gateway

1. **Prepare a small source package.** Include server code, pinned dependencies or a lockfile, startup instructions, an example environment file with placeholders, and a README with verification steps. Exclude live secrets from Git.

2. **Implement one tool first.** Give it a specific name, clear input schema, bounded result count and predictable output. Include source identifiers where needed. Separate read actions from changes to external data.

3. **Add useful failure handling.** Set timeouts, handle missing fields and pagination, report upstream failures clearly, and use bounded retries that respect provider guidance. Avoid automatic repetition of writes unless duplicates are prevented.

4. **Protect the service.** Use the SDK’s supported authentication integration. Enforce permissions in server code. Include tests for valid access, missing credentials, expired or invalid tokens, wrong audience and insufficient permission.

5. **Run the real startup command.** Use the intended runtime and configuration shape. Unit tests can pass even when the deployed application fails to start.

### Deploy to Render or an equivalent host

On Render, create a Web Service from the repository or Docker image, select the intended branch, and supply the build and start configuration. Bind the HTTP server to 0.0.0.0 and the configured port, normally supplied through PORT. Add environment variables through the host’s settings. [S7]

Record the assigned public URL, then update all dependent identifiers before attempting OAuth. Inspect build logs and runtime logs separately. Record the deployed commit and successful startup evidence.

**Completion check:** one upstream request works, one MCP tool works locally, and the deployed service starts successfully.

## 4 Configure protected access with Auth0

This is the Auth0 route used for Research Architect. Apply it when the new project uses a comparable user sign-in design. A different provider or service-account workflow needs its own configuration.

1. **Choose the canonical resource.** For our pattern, use the complete HTTPS MCP endpoint without an extra trailing slash. Create the Auth0 API with that exact identifier and configure the gateway’s expected audience to match. [S4]

2. **Configure tenant compatibility.** Auth0’s MCP quickstart calls for Resource Parameter Compatibility Profile and Include Issuer in Authorization Responses. Review their tenant-wide effect before enabling them. [S3, S4]

3. **Define the API permission.** Choose a narrow scope, such as read:research. For our gateway, use RS256 and enable RBAC. Add the permission to a role and assign the role to the intended user. [S3, case record]

4. **Match token claims to the server.** Auth0 RBAC affects the scope claim. Add Permissions in the Access Token adds a separate permissions claim. Our setup enabled both switches; future servers should request and enforce the claims their authorization implementation expects. [S5]

5. **Register or approve the client.** Choose a method supported by both client and provider: CIMD uses a client metadata document; DCR registers a client dynamically; a pre-registered client uses a previously created application. Follow current provider instructions. [S1]

6. **Grant application access.** With per-app authorization, grant the correct ChatGPT client the required user-delegated permissions for this API. Match its client ID or metadata identity, since display names can repeat. [S6]

7. **Enable an appropriate login connection.** Auth0 third-party clients need an eligible domain-level connection. Promote only the intended database or social connection. This makes that login connection usable by third-party clients in the tenant; API grants still control API access. [S3]

8. **Save and test.** Apply issuer, audience and public URL configuration to the gateway. Redeploy if its environment changed. Verify discovery before starting the client connection.

### Choose access according to the workflow

| Access type | Use it when |
| --- | --- |
| User-delegated access | A person signs in and authorizes the app. This was our ChatGPT route. |
| Client access | A separate machine-to-machine workflow needs service credentials. |
| Anonymous access | The service is intentionally public and permits unauthenticated use. |

For our private research connection, client and anonymous access stayed disabled. Enabling client access would not have fixed the missing login connection. Decide separately whether public user registration is appropriate. [S6, case record]

## 5 Verify the connection in stages

Use the next check only after the preceding one passes. Record the result and time. Treat an untested stage as pending.

1. **Check startup.** Confirm the deployed version is running. A completed image build is only the build checkpoint.

2. **Check discovery.** Fetch the advertised protected resource metadata. Confirm the resource, authorization server and intended scopes. Open the authorization-server metadata and compare its issuer and endpoints. [S1]

    For the /mcp route in our example, these Bash commands inspect metadata and make an unauthenticated request. Replace the example host first. A different server may advertise another metadata URL.

    ```bash
    MCP_ORIGIN='https://tools.example.com'
    curl -sS --max-time 30 \
      "$MCP_ORIGIN/.well-known/oauth-protected-resource/mcp"
    curl -i --max-time 30 "$MCP_ORIGIN/mcp"
    ```

    For a protected endpoint, expect an authentication challenge on an unauthenticated protected request. Our GET returned HTTP 401 with WWW-Authenticate. A single GET does not establish authorization for every tool or method.

3. **Test the protocol.** Use a compatible MCP client or MCP Inspector to connect, inspect the tool list and invoke one read tool. Follow the installed SDK’s protocol version and transport requirements. [S9]

    ```bash
    npx @modelcontextprotocol/inspector
    ```

    Run Inspector in a trusted development environment with its documented Node version. Its launch URL can contain a token; keep it private. The documentation explains credential storage. [S9]

4. **Connect in ChatGPT.** Open Plugins and choose Add custom MCP server where available. Enter the endpoint and supported authentication settings. Complete sign-in and consent. App surfaces and administrative restrictions can change the visible controls. [S2, S10]

5. **Run a real task.** Ask for a small result through the named tool or gateway. Inspect actual returned records, source links and errors. Repeat one representative request for each upstream provider.

6. **Check access boundaries.** Use automated tests or controlled test accounts to verify invalid or expired tokens and wrong audiences are denied, and insufficient permissions cannot execute protected actions. OAuth HTTP failures ordinarily use 401 for invalid tokens and 403 for insufficient scope. [S8]

### Reusable task test

“Using [plugin or gateway], perform [small read action] against [provider]. Return [required fields] and source identifiers. Use the connected tool. State any unavailable fields or retrieval errors.”

**Completion check:** the app connects, expected tools appear, real data returns, and relevant denied-access tests pass. Then verify the intended plugin workflow in section 8.

## 6 Troubleshoot the earliest failed stage

Capture the exact error, timestamp, failing screen or request, and last change. Check the relevant logs before editing settings. The entries below combine our case history with diagnostic starting points; an error may have more than one cause.

### Build succeeds but startup fails

Look in runtime logs for the final exception and its surrounding traceback. In our case, MCP_PUBLIC_URL failed validation. Correct that variable according to the code, redeploy, and check startup again. Also check missing variables, dependency versions and the entry point.

### Auth0 reports Service not found

Compare the resource requested by the client with the API identifier in the correct tenant. Our API identifier lacked /mcp. We created a replacement API, transferred permissions and application grants, and updated AUTH0_AUDIENCE. Verify compatibility settings and any explicit audience override. [S4, case record]

### Auth0 reports no connections enabled for the client

Inspect the login connection available to that client. Our ChatGPT third-party client needed the intended database connection promoted to domain level. User-delegated API permission alone did not enable login. [S3, case record]

### Oops or an endless connection spinner

Open the provider’s technical details or Monitoring → Logs. Match the failure time to the attempt. A saved plugin entry confirms registration, while an error still needs diagnosis. In our case, the logs revealed the resource mismatch; changing registration methods was unnecessary.

### Login works but tools are missing or return 401 or 403

Check whether requests reach the gateway. Compare issuer, audience, expiration and required scope using safe diagnostic logs. Review user-role and application grants, then request a fresh token after changes. If authentication passes, inspect tool discovery, schemas and protocol compatibility. [S5, S6, S8]

### Callback or client registration error

Compare the exact callback shown by the client with the provider’s registered redirect URI. Check the selected registration method and token endpoint authentication method. Use the provider’s actual metadata; an example URL shown as placeholder text is not a value to submit. [S1, S8]

### 404 or 405 or 406 at the MCP endpoint

Check the route, HTTP method, transport and required headers with a compatible MCP client. A browser GET is a limited probe. Review the SDK’s handling of paths and redirects before changing the public URL.

### Tools appear but an upstream request fails

Check provider credentials, quota, timeouts and response validation. Identify which service returned the error. An upstream 401 does not automatically mean ChatGPT’s OAuth failed. Respect retry guidance for rate limits. For icon-only validation errors, use the form’s current format and size rules; our form required PNG at no more than 10 KB.

## 7 Research Architect worked example

Historical configuration from the successful October 22, 2026 setup. These identifiers are examples for this project. Keep future projects’ values separate.

| Setting | Value recorded after correction |
| --- | --- |
| Render service | research-architect-mcp |
| MCP_PUBLIC_URL | https://research-architect-mcp.onrender.com/mcp |
| AUTH0_AUDIENCE | https://research-architect-mcp.onrender.com/mcp |
| Auth0 API identifier | https://research-architect-mcp.onrender.com/mcp |
| AUTH0_ISSUER | https://dev-a1qd2lgaa021an65.us.auth0.com/ |
| MCP_ALLOWED_HOSTS | research-architect-mcp.onrender.com |
| Scope and role | read:research • Research Architect User |
| Replacement Auth0 API | Research Architect MCP v2 • RS256 |
| Access settings | User-delegated research access granted; client and anonymous access disabled. |
| Login and client method | Domain-level database connection enabled; CIMD retained. |
| Provider secret | OPENALEX_API_KEY stored in deployment configuration; value omitted. |

### Corrections that resolved the failures

1. **Startup URL.** Set MCP_PUBLIC_URL to the HTTPS endpoint ending in /mcp, with no slash after mcp.

2. **Resource mismatch.** Replace the Auth0 API identifier that omitted /mcp. Add the new API permission to the existing role, authorize ChatGPT for that API, and update Render’s audience.

3. **Login connection.** Promote the intended database connection to domain level. Reconnect and complete sign-in.

### Evidence preserved from the conversation

The supplied record reports successful deployment of commit 7621c18, discovery metadata, an unauthenticated HTTP 401, and a successful ChatGPT connection. The user pasted a five-record OpenAlex result for language and social identity. The earlier assistant also reported Crossref and Europe PMC checks and seven available tools; the underlying tool traces are not included in the supplied record.

**Interpretation:** the conversation documents a working connection and retrieval workflow. It is not a current security audit or a fresh test of every tool. Keep raw test results with future deployments. The gateway’s metadata also did not establish article-level peer-review status.

## 8 Integrate and maintain the plugin

### Attach the tools to the intended experience

A gateway connection and a plugin’s research or creative instructions are separate components. For a unified plugin, preserve its instructions and references, add the supported MCP dependency or registered connection mapping, and verify the combined behavior. [S10]

1. **Preserve the source package.** Keep a versioned copy of the existing instructions, knowledge files and plugin metadata.

2. **Wire the correct connection.** Use the current plugin tooling and actual connection ID. Confirm the mapping resolves to the intended gateway. Renaming a plugin alone does not transfer its files or connections.

3. **Make tool use explicit.** Describe when to use each tool, what evidence to return and how to report a failed or unavailable lookup. Keep the original workflow and tone requirements intact.

4. **Test in a fresh conversation.** Invoke the intended plugin alone. Run a task requiring both its instructions and the connected service. Confirm actual tool execution and the expected output format.

Packaging changes over time. OpenAI documents both portable and compatibility layouts. Ask the builder to inspect the current schema and package before editing manifests. Keep secret credentials outside the distributable package. [S10]

### Add another API without rebuilding everything

First test the new provider independently. Then add a small adapter and tool, its own secret if required, and provider-specific error handling. If the new tool needs a new scope, update discovery, API permissions, user roles, application grants and client consent together. Re-run the existing tools as regression checks.

Reuse a gateway when its users, permissions and maintenance needs align. Consider a separate service when the new plugin handles different private data, has different users, or needs an independent failure and deployment boundary.

### Reconnect or rotate credentials

For an expired or revoked connection, check the provider and gateway logs, then reauthorize the existing connection. For an upstream API-key change, update the gateway’s secret and retest that provider. Rotate credentials at their owning service; revoke the old credential after verifying the replacement, unless exposure requires immediate revocation.

### Recover from a failed update

Record the last working commit and nonsecret configuration before changing code, scopes or identifiers. If an update fails, restore compatible code and configuration, then repeat the affected checks. A code rollback alone may leave changed identity-provider settings in place.

**After each successful change:** update the worksheet, package version, test evidence and change log. Before each new project: recheck current documentation, supported transports, SDK versions, quotas and hosting behavior. Retire obsolete APIs or clients only after confirming nothing still depends on them.

## 9 Copyable handoff and resume templates

### Prompt for your next AI assistant

Help me connect [plugin name] to [service or data source] in [target app]. The first action I need is [specific action], and a successful result will contain [fields or outcome]. I am attaching my source package and nonsecret configuration worksheet.

Use this handbook as a starting point. Inspect the supplied package and current setup before proposing changes. Verify relevant official documentation and compatibility for the exact host, SDK and identity provider. Recommend the simplest supported connection route.

Work in manageable stages. For each stage, state where the action happens, the exact values or commands when known, the expected result, and how to verify it. Continue authorized work you can perform. Ask me only for missing information or actions requiring my account access. Do not ask me to paste secrets into the conversation.

Keep one configuration worksheet for endpoint, resource, audience, issuer, callback, scopes and secret locations. Distinguish general requirements from this project’s settings. When an error occurs, inspect the exact error and logs before changing unrelated settings. Make one targeted change, then repeat the failed check.

Track deployment, authentication, tool discovery, real execution and plugin integration separately. Preserve the original plugin instructions and references. Do not treat installation, a spinner, or a successful build as evidence that a tool works. End with the working configuration, test results, remaining limitations and a resume note.

### Pause and resume note

```text
Project and target app:
Date and time zone:
Source package version and deployed commit:
Last verified stage and evidence:
Current failure and redacted error:
Last change made:
Next single action:
Values or permissions still unknown:
Secret locations only:
Known working rollback point:
```

### Completion record

| Check | Evidence to save |
| --- | --- |
| Deployment | Commit, service URL and successful startup time. |
| Authentication | Discovery result, successful sign-in and denied-access test results. |
| Execution | Actual tool names, provider, small test input and returned identifiers. |
| Plugin workflow | Fresh-chat task and evidence that instructions and tools worked together. |
| Handoff | Updated worksheet, package version, owner and pending maintenance. |

Use “pending” wherever evidence is missing. Redact credentials, tokens, session cookies and sensitive personal data before sharing logs or screenshots.

## 10 Sources and scope

Official documentation consulted October 22, 2026. Bracketed source codes identify the references behind technical guidance. Open the links again before a future integration, especially if the interface or authentication flow differs.

- [\[S1\] OpenAI — Authentication](https://developers.openai.com/plugins/build/auth)

  OAuth discovery, resource identifiers and client registration methods.

- [\[S2\] OpenAI — Model Context Protocol](https://learn.chatgpt.com/docs/extend/mcp)

  Host-specific connection routes, including hosted and local environments.

- [\[S3\] Auth0 — Authorization for Your MCP Server](https://auth0.com/ai/docs/mcp/get-started/authorization-for-your-mcp-server)

  Tenant setup, domain-level connections, roles and protected MCP access.

- [\[S4\] Auth0 — Resource Parameter Compatibility Profile](https://auth0.com/ai/docs/mcp/guides/resource-param-compatibility-profile)

  How resource and audience parameters are interpreted. When both are present, Auth0 documents audience precedence; inspect explicit overrides.

- [\[S5\] Auth0 — Enable Role Based Access Control for APIs](https://auth0.com/docs/get-started/apis/enable-role-based-access-control-for-apis)

  The scope claim and optional permissions claim.

- [\[S6\] Auth0 — Application Access to APIs and Client Grants](https://auth0.com/docs/get-started/applications/application-access-to-apis-client-grants)

  User-delegated grants, machine-to-machine access and application permission limits.

- [\[S7\] Render — Web Services](https://render.com/docs/web-services)

  Service deployment, build and start configuration, environment settings and port binding.

- [\[S8\] MCP — Authorization specification dated June 18 2025](https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization)

  Token audience validation, separate upstream credentials and authorization errors. This is a versioned reference; use the version supported by the current client and SDK.

- [\[S9\] MCP — Inspector](https://modelcontextprotocol.io/docs/tools/inspector)

  Protocol inspection, client tools, runtime requirements and credential-storage details.

- [\[S10\] OpenAI — Package your plugin](https://developers.openai.com/plugins/build/plugins)

  Plugin instructions, MCP connections, package layouts and connection registration.

### How to use the historical example

The Research Architect case and error messages are taken from the conversation supplied for this handbook. Its successful configuration is a reference for that implementation. The general checklists, worksheets and handoff prompt are recommended practices synthesized for future projects. This guide creates no new connections and changes no existing accounts.
