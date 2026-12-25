# Contributing to Awesome mcpservers.sh

Thanks for helping keep this list useful. This repository is the community-maintained awesome list for [mcpservers.sh](https://mcpservers.sh).

**Add our badge to any public page on your official website or docs domain (for example a docs page, an /mcp or integrations page, a partners or about page, or the footer; a GitHub README alone does not qualify) before opening your PR to get listed for free (Verified Fast-Track).** Make sure the badge is live before you submit, and include the live page URL in the PR description so we can verify it and merge right away.

Standard community review stays open as a secondary path: established major vendors and open-source MCP servers with broad adoption, meaning 100 or more GitHub stars, can still submit without a badge.

## Scope

Only actual Model Context Protocol servers are listed. MCP directories, registries, hosting platforms, and MCP builder tools are not MCP servers and are declined.

## Quality bar

- The server implements the Model Context Protocol and is publicly available (open-source repository, official package, or hosted remote endpoint).
- It is maintained, documented, and installable or reachable using the instructions in its repository or docs.
- Official vendor servers and well-maintained community servers are both welcome.
- One entry per server; no duplicates, affiliate links, URL shorteners, or tracking parameters.
- Descriptions are one factual sentence in plain English.

**Submissions are reviewed by a maintainer, and listing is not guaranteed.**

## Review paths

There are two review paths. Verified Fast-Track comes first.

| Path | Who it is for | Review |
| --- | --- | --- |
| **Verified Fast-Track** (free, with badge) | Any submission, including newer and early-stage servers | Fast-track review, inclusion, and Verified status on mcpservers.sh |
| **Standard community review** (secondary) | Established major vendors and open-source MCP servers with broad adoption, meaning 100 or more GitHub stars | Free, reviewed in the normal queue |

- **Verified Fast-Track (free, with badge):** Newer or early-stage MCP servers with fewer than 100 GitHub stars get fast-track review, inclusion, and Verified status by placing the monochrome **Listed on mcpservers.sh** badge on any public page on your project's official website or docs domain, for example a docs page, an /mcp or integrations page, a partners or about page, or the footer (not a GitHub README), and including the live URL of that page in the pull request or issue.
- **Standard community review (secondary)** is for established major vendors and open-source MCP servers with broad adoption, meaning 100 or more GitHub stars. No badge is needed for this path.

The badge can go on any public page of your official website or docs domain.

## Add a server by pull request

1. Fork this repository and create a branch.
2. Add your entry to the right category in `README.md`, in alphabetical order, using this format:

   ```md
   - [Name](https://example.com) - One factual sentence describing what it does.
   ```

   Do not add an `mcpservers.sh` listing page link to a new entry. Listing pages can return 404 until the listing is published on mcpservers.sh, so maintainers add that link.
3. Categories currently used: Developer Tools, Databases, Browser & Scraping, Cloud & DevOps, Productivity & Docs, Search & Web, AI & Memory, Payments & Commerce.
4. Open a pull request using the PR template and complete the checklist, including the official website or docs URL and, for the Verified badge path, the live badge page URL.

## Add a server by issue

Prefer not to open a PR? Use the [submission form](https://github.com/mcpservers-sh/awesome-mcp-servers/issues/new?template=submit.yml) with the name, URL, category, and a one-line description. You can also submit directly on [mcpservers.sh](https://mcpservers.sh/submit).

## Verified badge

Add the badge before opening your PR to get listed for free (Verified Fast-Track). Preview:

Place the monochrome **Listed on mcpservers.sh** badge on any public page on your project's official website or docs domain, for example a docs page, an /mcp or integrations page, a partners or about page, or the footer. A GitHub README alone does not qualify for fast-track review or Verified status.

<p>
  <img src="badges/listed-light.svg" alt="MCPServers" width="154" height="38">
  &nbsp;&nbsp;
  <img src="badges/listed-dark.svg" alt="MCPServers" width="154" height="38">
</p>

```md
<a href="https://mcpservers.sh">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mcpservers-sh/awesome-mcp-servers/main/badges/listed-dark.svg">
    <img alt="MCPServers" src="https://raw.githubusercontent.com/mcpservers-sh/awesome-mcp-servers/main/badges/listed-light.svg" width="154" height="38">
  </picture>
</a>
```

Keep the badge linked to `https://mcpservers.sh`. After adding the badge, include the live URL of the page that hosts it in your pull request or issue (or in the **Badge URL** field of the submission form).

## Automated checks

Maintainers run a read-only check (`scripts/validate_pr.py`). It confirms that new `README.md` entries follow the list format, that no new mcpservers.sh listing page links are added, that badge snippets keep linking to `https://mcpservers.sh`, and that no banned words are introduced.

## Review process

- Maintainers check that links work, the server is in scope, it fits a category, and the description is accurate.
- Submissions that are out of scope, such as directories or products that are not actual servers, are declined publicly with a short explanation and closed.
- Entries with spam, dead links, or misleading descriptions are closed with a short explanation.
- Verified listings are expected to keep the badge live on the submitted page.
- Suggest corrections to existing entries the same way, by pull request or issue.

## Code of conduct

Be respectful and constructive. Keep discussions focused on improving the list.
