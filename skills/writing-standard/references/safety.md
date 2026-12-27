# safety: reader-first security floor

Contents:

- [7 Credentials and safety](#7-credentials-and-safety)
- [11.4 Rules only an agent needs](#114-rules-only-an-agent-needs)

---

## 7 Credentials and safety

> [!IMPORTANT]
> Read each credential from a secret store at the point of use, and never echo, save or commit it.

- Read each credential from the operating system's secret store, or the team's secret manager, when the command needs it.
- Treat a short-lived signed URL as a credential, such as a download redirect that carries a signature.
- Give a research agent read tools only. Hide each write tool where reads are enough.
- From chat tools, use public channels only. Never use a direct message, a group message or a private channel.
- Keep personal data out of evidence.

### 11.4 Rules only an agent needs

- Keep each document local. Publish only when the owner asks, and replace each local link first, as [Versions, quotes and local links](../../publish-doc/references/publish.md#63-versions-quotes-and-local-links) sets out.
- Before a publish, name the target, and the custom file or the owner's request that set it. Publish only after the owner approves that target, even when the owner asked to publish.
- A push to a remote, a copy to a site or a wiki, and an upload each count as a publish.
