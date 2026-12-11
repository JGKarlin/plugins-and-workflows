# Publication audit — December 11, 2026

## Web directory and registration

Checked the signed-in personal Pro account using the ChatGPT web interface. Its Add menu offers Create plugin, Upload plugin archive, and Add custom MCP server. The account switcher lists a personal account; no workspace administration entry was available.

The supplied URL, <https://chatgpt.com/plugins/plugin_54816cb7250081918d068168aa98d4d7>, resolves to **ITASIA Style Guidelines**, by Jason Karlin, version **0.112.0**, marked **Your cloud plugin**. It shows a migration notice and Try in chat, Settings, and Edit plugin controls. It is not evidence that the repository's version 1.0.0 is published. No public install control for another user was verified.

Searching the web directory for Survey Designer did not return that plugin. The selected JGKarlin organization in <https://platform.openai.com/plugins> showed the submission onboarding page, with no existing plugin submissions. Choosing Upload new or existing plugin produced: “You need a verified developer identity before you can create or upload a plugin.” No archive was uploaded there.

The user confirmed that the existing style plugin was converted from a CustomGPT. Its web editor offers Edit with ChatGPT, Download ZIP, and Upload new version. This provides a supported update path for the existing identity, but no GitHub marketplace synchronization control was shown. The converted plugin was not overwritten or duplicated during this audit.

The repository catalog is an authoring and distribution source, not proof of public publication. The immediate confirmed blocker to new public registration through OpenAI Platform is developer identity verification. No server-side marketplace sync report was accessible, so no synchronization failure or manifest rejection has been established.

Official routes:

- [Workspace GitHub import](https://learn.chatgpt.com/docs/enterprise/plugin-management): workspace admin, Admin → Plugins → Add → Import marketplace; source repository URL, empty Path, branch main. Review import results, then Marketplaces → Sync now. This distributes within the workspace.
- [Public directory publication](https://developers.openai.com/plugins/deploy/submission): verified developer identity, ZIP upload, checks, applicable review, then Publish plugin. This is separate from GitHub commits and local marketplace registration.
- [Package formats](https://developers.openai.com/plugins/build/plugins): portable root plugin.json and automatic discovery of skills/ are supported. All three packages use this format. No manifest-format difference was found that explains the reported visibility difference.

## Package and academic review

Research Proposal Modeling's packaged workflow and standalone edition require web search, SciSpace, and Consensus for the literature review and bibliography when available. They disclose unavailable services and require verification against source records. Neither external service is bundled or automatically connected.

The official ITASIA PDF was read through its [Drive source](https://drive.google.com/file/d/1zs16_JU3gaM5t5PTEn1kMKRGWJd0m6ku/view). It identifies the March 23, 2026 revision. The digest's ten sections were compared with the source text: formatting, Chicago 17th edition, title formatting, romanization, ethics, AI restrictions, copyright, errata, page order, and recommended readings. Added the source's exception allowing italics on individual title words for emphasis or foreign terms. The PDF itself distinguishes mandatory Chicago 17th-edition documentation from its 18th-edition further-reading recommendation; the digest preserves that distinction.

No explicit license granting redistribution of the complete institutional PDF was identified in the reviewed text. Keep a link to the original rather than redistributing the full PDF in GitHub release assets. The digest remains a summary; consult the original for specimens and unabridged examples. No course grading rules or assignment deadlines were added.

The two new packages include square SVG icons and subtitles within the public submission limit of 30 characters. These changes prepare packages for submission; they do not establish portal acceptance.

## GitHub releases

Release tags: research-proposal-modeling-v1.0.0 and itasia-style-guidelines-v1.0.0. Each release provides a plugin ZIP plus a standalone instruction/reference download. Existing Survey Designer releases remain intact. GitHub release availability and ChatGPT publication must be tracked separately.

## Validation

All three manifests passed check-jsonschema against the canonical Agent Plugins 1.0.0 schema. Catalog names and paths, skill resource paths, and the two new packages' icon files, subtitle lengths, display names, and starter lengths were checked. The two new ZIPs passed zip -T. Packaged and standalone proposal instructions are byte-identical. The existing repository suite passed all nine tests. These local checks do not replace OpenAI's metadata and skill scans or web installation testing.

## Remaining completion requirements

Complete developer identity verification in the publisher account, upload and validate the packages, resolve any portal findings, complete applicable review and publication, then verify each public ChatGPT listing and installation. Replace pending table entries with actual verified listing URLs. A personal draft or local installation does not satisfy these requirements.
