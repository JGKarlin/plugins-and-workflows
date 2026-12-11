# Marketplace distribution checks — December 11, 2026

The intended distribution is one user-added GitHub marketplace, `JGKarlin/plugins-and-workflows`, ref `main`, with empty sparse paths. Public directory submission and developer identity verification are outside this task and are not prerequisites for this distribution method.

## Marketplace and installation

All three entries resolve to supported portable Agent Plugins packages with root plugin.json files and skills/ directories. All three manifests passed validation against the canonical Agent Plugins 1.0.0 schema. Catalog names, paths, and skill reference paths were checked. The two new plugin ZIPs passed archive integrity checks. All nine existing repository tests passed.

The installed client's marketplace registry already contained `jgkarlin-workflows`, sourced from `https://github.com/JGKarlin/plugins-and-workflows.git`. Its catalog listed all three packages, but only Survey Designer was installed. Refreshed this existing marketplace successfully with no reported errors, fetching commit `59c718ff59074baa3ae5fbe2edc3301ff9d21fa3`. Reinstalled Survey Designer and installed the two additional plugins through the supported client plugin commands. A separate readback reported all three as installed and enabled: Survey Designer 1.0.1, Research Proposal Modeling 1.0.0, and ITASIA Style Guidelines 1.0.0. Their installed manifests and four skill files were present.

This verifies actual local client installation, not browser-directory visibility. After installation, the ChatGPT web directory was checked again; it still showed the converted style plugin, without Survey Designer or Research Proposal Modeling or a marketplace source selector. The inspected web Add menu offered Create plugin, Upload plugin archive, and Add custom MCP server. No browser marketplace import or sync report was obtained. Computer Use refused access to the native app, so its graphical Plugins screen could not be inspected in this session.

## Existing converted style plugin

https://chatgpt.com/plugins/plugin_54816cb7250081918d068168aa98d4d7 identifies ITASIA Style Guidelines, version 0.112.0. The user confirmed this plugin was converted from a CustomGPT. Its editor offers Download ZIP and Upload new version. It is separate from the repository's version 1.0.0 and was not overwritten or duplicated. No individual ChatGPT URLs for the repository marketplace packages were verified.

## Academic content

The proposal workflow requires web search and connected SciSpace and Consensus for its literature review and bibliography when available, with explicit disclosure and source-verification fallback when unavailable. The external services require separate installation and connection.

The style digest was compared with the official March 23, 2026 document at https://drive.google.com/file/d/1zs16_JU3gaM5t5PTEn1kMKRGWJd0m6ku/view. Its sections cover formatting, Chicago 17th-edition documentation, title conventions, romanization, ethics, AI-use restrictions, copyright, errata, page order, and readings. Added the source's exception permitting individual title words to be italicized for emphasis or foreign terms. The full original remains linked because no explicit redistribution license was identified. No course grading rules or assignment deadlines were added.

## Remaining checks

Verify graphical directory visibility and usage in a fresh chat. All three packages are installed and enabled in the local client; browser directory visibility remains unresolved. Do not substitute public submission for this workflow.
