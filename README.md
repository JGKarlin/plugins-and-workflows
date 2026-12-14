# Academic Plugins and Workflows

**Jason G. Karlin · Academic research design and writing in the humanities and social sciences**

Three complementary academic tools support research design, evidence verification, questionnaire development, and thesis writing. Use Research Proposal Modeling to establish a research design, Survey Designer to develop an instrument, and ITASIA Style Guidelines to check thesis formatting and academic conventions. Each tool can also be used independently.

## Choose an academic tool

| Tool | Use it to | Guide and installation |
| --- | --- | --- |
| <img src="docs/images/survey-designer.svg" width="24" height="24" alt=""> **Survey Designer** | Design, review, and export an academic questionnaire | [Survey Designer guide](docs/survey-designer.md) | 
| <img src="plugins/research-proposal-modeling/assets/icon.svg" width="24" height="24" alt=""> **Research Proposal Modeling** | Develop a graduate research proposal, verify scholarship, and outline chapters | [Workflow guide](workflows/research-proposal-modeling/README.md) | 
| <img src="plugins/itasia-style-guidelines/assets/icon.svg" width="24" height="24" alt=""> **ITASIA Style Guidelines** | Check thesis formatting, Chicago citations, romanization, research ethics, and AI use | [ITASIA Style Guidelines guide](plugins/itasia-style-guidelines/README.md) | 

## Two ways to install

**Use the ChatGPT desktop app for both installation methods below.** The web Plugins page is not the setup path for these GitHub downloads.

1. **Recommended: [Add the GitHub marketplace](#install-plugins-from-the-same-marketplace).** In the ChatGPT desktop app, add this repository once, then install any of the three plugins from its catalog. **You cannot add this GitHub marketplace yourself from ChatGPT on the web.** No ZIP download needed.
2. **[Download an individual plugin ZIP](#install-an-individual-plugin-zip).** Choose just the plugin you want. Direct ZIP import in the desktop app depends on what your account or workspace allows.

## Install plugins from the same marketplace

<a id="install-both-plugins-from-the-same-marketplace"></a>

1. In the **ChatGPT desktop app**, open **Plugins** from the Chat view. If your sidebar has **Customize**, open **Customize → Plugins**.
2. In the Plugins manager, choose **Add → Add plugin marketplace**. Enter these settings and select **Add marketplace**.

   <img src="docs/images/add-plugin-marketplace.svg" alt="Add plugin marketplace dialog filled in for JGKarlin/plugins-and-workflows on main with sparse paths empty" width="540">

   *The desktop marketplace dialog with the repository settings filled in.*

   | Field | Enter |
   | --- | --- |
   | Source | `JGKarlin/plugins-and-workflows` |
   | Git ref | `main` |
   | Sparse paths | Leave empty |

3. Open **Browse directory** and choose **Jason Karlin's Plugins and Workflows**. Open each plugin you want and select **Install**, or use the **+** next to its name. Return to the Plugins manager to check that the installed plugins are enabled. If the marketplace is missing from the directory, restart the desktop app and reopen the directory from **Work** or **Codex**.

If you already added the repo, use the **Marketplace** tab in the desktop Plugins manager to refresh the source, then reopen its listing in the directory. All three plugins use the same marketplace.


## Install an individual plugin ZIP

| Plugin | Download | Guide |
| --- | --- | --- |
| Survey Designer | [Survey Designer 1.0.1 ZIP](https://github.com/JGKarlin/plugins-and-workflows/releases/download/survey-designer-v1.0.1/Survey-Designer-1.0.1.zip) | [Survey Designer guide](docs/survey-designer.md#install-from-the-zip-download) |
| ITASIA Style Guidelines | [ITASIA Style Guidelines 1.0.0 ZIP](https://github.com/JGKarlin/plugins-and-workflows/releases/download/itasia-style-guidelines-v1.0.0/ITASIA-Style-Guidelines-1.0.0.zip) | [Style Guidelines guide](plugins/itasia-style-guidelines/README.md#install-from-the-zip-download) |
| Research Proposal Modeling | [Research Proposal Modeling 1.1.3 ZIP](https://github.com/JGKarlin/plugins-and-workflows/raw/main/workflows/research-proposal-modeling/Research-Proposal-Modeling-1.1.3.zip) | [Proposal workflow guide](workflows/research-proposal-modeling/README.md#install-from-the-zip-download) |

In the **ChatGPT desktop app**, open **Plugins** and choose the ZIP upload option if your account or workspace offers it. Upload the selected archive without unzipping, save the imported plugin, and select or enable it in a new chat. If ZIP upload is missing or disabled, use the recommended desktop marketplace instead of looking for ZIP import on the web. See [OpenAI’s plugin permissions guide](https://learn.chatgpt.com/docs/enterprise/apps-and-connectors#choose-what-members-can-do-with-plugins). Attaching a ZIP to an ordinary chat does not install it.

## Start using a plugin

In the desktop app, start a new **Work** chat after installation. Type `@` and select the installed plugin or its workflow from the suggestions.

| Plugin | Try this in your first chat |
| --- | --- |
| **Survey Designer** | “Help me design an academic survey about [topic] for [population]. Begin with the most important design question.” You can also bring a draft questionnaire for review. Review the complete instrument before choosing an export format. |
| **Research Proposal Modeling** | “I’m preparing a Master’s thesis or doctoral dissertation on [topic]. Help me define the research focus before drafting.” Approve the focus, title, and search terms first. Review each of the nine sections before moving on to the chapter outline. |
| **ITASIA Style Guidelines** | “Check this citation against ITASIA’s Chicago 17 author-date rules and explain any corrections.” You can also ask about notes and bibliography, page layout, romanization, or the program’s AI-use rules. |

### Connect SciSpace and Consensus for Research Proposal Modeling

Install and connect these two academic research services separately. Open the Plugins directory in the ChatGPT desktop app.

<a href="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-menu.svg"><img src="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-menu.svg" alt="Customize sidebar: Plugins circled in red" width="540"></a>

Find both plugins in Education or search for them by name.

<a href="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-directory.svg"><img src="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-directory.svg" alt="SciSpace and Consensus circled in the Education plugin directory" width="540"></a>

Open [SciSpace](https://chatgpt.com/plugins/plugin_asdk_app_69439d715a7c8191aed9e2f6649e105f) and [Consensus](https://chatgpt.com/plugins/plugin_asdk_app_6943e6f4a928819195962de16fb9ffe4). Select **Install plugin** on each listing and complete its connection prompts. The workflow uses both services alongside web search to find and cross-check scholarship for the literature review and bibliography. If a required search is unavailable, the workflow reports the missing coverage and pauses before drafting the literature review.

See the [Research Proposal Modeling guide](workflows/research-proposal-modeling/README.md#set-up-google-drive-for-automatic-saving) for optional Google Drive setup.

## Research integrity and limitations

These workflows support research-design modeling, not automated submission-ready scholarship. Verify citations, evidence, methodological decisions and ethics requirements independently. Follow institutional AI-use rules. Survey validation scripts check structure, not methodological validity; proposal modeling does not guarantee source access or scholarly accuracy. None of the plugins automatically installs external services.

## Repository structure

```text
.agents/plugins/marketplace.json          Desktop plugin marketplace
plugins/survey-designer/                  Survey Designer plugin
plugins/research-proposal-modeling/       Research Proposal Modeling plugin
plugins/itasia-style-guidelines/          ITASIA Style Guidelines plugin
workflows/research-proposal-modeling/     Research Proposal Modeling setup guide
docs/                                    Detailed documentation and test reports
tests/                                   Package and script tests
```

[Releases](https://github.com/JGKarlin/plugins-and-workflows/releases) · [Issues](https://github.com/JGKarlin/plugins-and-workflows/issues)
