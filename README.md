# Academic Plugins and Workflows

**Jason G. Karlin · Academic research design and writing in the humanities and social sciences**

Three complementary academic tools support research design, evidence verification, questionnaire development, and thesis writing. Use Research Proposal Modeling to establish a research design, Survey Designer to develop an instrument, and ITASIA Style Guidelines to check thesis formatting and academic conventions. Each tool can also be used independently.

## Choose an academic tool

| Tool | Use it to | Guide and installation | Use in ChatGPT on the web |
| --- | --- | --- | --- |
| <img src="docs/images/survey-designer.svg" width="24" height="24" alt=""> **Survey Designer** | Design, review, and export an academic questionnaire | [Survey Designer guide](docs/survey-designer.md) | [Survey Designer instruction file](students/survey-designer/Survey-Designer-ChatGPT.txt) |
| <img src="plugins/research-proposal-modeling/assets/icon.svg" width="24" height="24" alt=""> **Research Proposal Modeling** | Develop a graduate research proposal, verify scholarship, and outline chapters | [Workflow guide](workflows/research-proposal-modeling/README.md) · [Install the marketplace plugin](workflows/research-proposal-modeling/README.md#install-the-marketplace-plugin) | [Use the standalone workflow](workflows/research-proposal-modeling/README.md#use-in-regular-chatgpt) |
| <img src="plugins/itasia-style-guidelines/assets/icon.svg" width="24" height="24" alt=""> **ITASIA Style Guidelines** | Check thesis formatting, Chicago citations, romanization, research ethics, and AI use | [ITASIA Style Guidelines guide](plugins/itasia-style-guidelines/README.md) | [Open the ITASIA Style Guidelines ChatGPT Project](https://chatgpt.com/g/g-p-6b1b92a3b65c8191a3e1ee1919bd294e-itasia-style-guidelines/project) |

## Two ways to install

**Use the ChatGPT desktop app for both installation methods below.** The web Plugins page is not the setup path for these GitHub downloads. To use the workflows in a browser without installing a plugin, follow the separate instructions below.

1. **Recommended: [Add the GitHub marketplace](#install-plugins-from-the-same-marketplace).** In the ChatGPT desktop app, add this repository once, then install any of the three plugins from its catalog. **You cannot add this GitHub marketplace yourself from ChatGPT on the web.** No ZIP download needed.
2. **[Download an individual plugin ZIP](#install-an-individual-plugin-zip).** Choose just the plugin you want. Direct ZIP import in the desktop app depends on what your account or workspace allows.

Just want to run a workflow in an ordinary chat without installing a plugin? See [Use the workflows in ChatGPT on the web](#use-the-workflows-in-chatgpt-on-the-web).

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

Adding a GitHub marketplace yourself is a desktop-app feature. ChatGPT on the web does not offer this personal marketplace setup. A workspace admin can separately import the marketplace for their workspace; its plugins may then appear for members on the web. For workspace deployment, import `https://github.com/JGKarlin/plugins-and-workflows` with **Path** empty and **Branch, tag, or commit** set to `main`. See the [OpenAI workspace import instructions](https://learn.chatgpt.com/docs/enterprise/plugin-management#configure-a-marketplace-sync).

## Install an individual plugin ZIP

| Plugin | Download | Guide |
| --- | --- | --- |
| Survey Designer | [Survey Designer 1.0.1 ZIP](https://github.com/JGKarlin/plugins-and-workflows/releases/download/survey-designer-v1.0.1/Survey-Designer-1.0.1.zip) | [Survey Designer guide](docs/survey-designer.md#install-from-the-zip-download) |
| ITASIA Style Guidelines | [ITASIA Style Guidelines 1.0.0 ZIP](https://github.com/JGKarlin/plugins-and-workflows/releases/download/itasia-style-guidelines-v1.0.0/ITASIA-Style-Guidelines-1.0.0.zip) | [Style Guidelines guide](plugins/itasia-style-guidelines/README.md) |
| Research Proposal Modeling | [Research Proposal Modeling 1.1.0 ZIP](https://github.com/JGKarlin/plugins-and-workflows/raw/main/workflows/research-proposal-modeling/Research-Proposal-Modeling-1.1.0.zip) | [Proposal workflow guide](workflows/research-proposal-modeling/README.md#import-the-plugin-zip-where-supported) |

In the **ChatGPT desktop app**, open **Plugins** and choose the ZIP upload option if your account or workspace offers it. Upload the selected archive without unzipping, save the imported plugin, and select or enable it in a new chat. If ZIP upload is missing or disabled, use the recommended desktop marketplace instead of looking for ZIP import on the web. Survey Designer's guide also documents its extracted local marketplace setup for Codex. See [OpenAI’s plugin permissions guide](https://learn.chatgpt.com/docs/enterprise/apps-and-connectors#choose-what-members-can-do-with-plugins). Attaching a ZIP to an ordinary chat does not install it.

## Start using a plugin

In the desktop app, start a new **Work** chat after installation. Type `@` and select the skill from the suggestions. In **Codex**, select the skill from the skill picker. You can also use the prompts below with the standalone instruction files in a browser.

| Plugin | Skill | Try this in your first chat |
| --- | --- | --- |
| **Survey Designer** | `design-survey` (use `export-survey` after review) | “Help me design an academic survey about [topic] for [population]. Begin with the most important design question.” You can also bring a draft questionnaire for review. Review the complete instrument before choosing an export format. |
| **Research Proposal Modeling** | `model-research-proposal` | “I’m preparing a Master’s thesis or doctoral dissertation on [topic]. Help me define the research focus before drafting.” Approve the focus, title, and search terms first. Review each of the nine sections before moving on to the chapter outline. |
| **ITASIA Style Guidelines** | `itasia-style-guidelines` | “Check this citation against ITASIA’s Chicago 17 author-date rules and explain any corrections.” You can also ask about notes and bibliography, page layout, romanization, or the program’s AI-use rules. |

### Connect SciSpace and Consensus for Research Proposal Modeling

Install and connect these two academic research services separately. Open the Plugins directory in the ChatGPT app or browser where you will run the workflow.

<a href="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-menu.svg"><img src="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-menu.svg" alt="Customize sidebar: Plugins circled in red" width="540"></a>

Find both plugins in Education or search for them by name.

<a href="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-directory.svg"><img src="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-directory.svg" alt="SciSpace and Consensus circled in the Education plugin directory" width="540"></a>

Open [SciSpace](https://chatgpt.com/plugins/plugin_asdk_app_69439d715a7c8191aed9e2f6649e105f) and [Consensus](https://chatgpt.com/plugins/plugin_asdk_app_6943e6f4a928819195962de16fb9ffe4). Select **Install plugin** on each listing and complete its connection prompts. The workflow uses both services alongside web search to find and cross-check scholarship for the literature review and bibliography. If a required search is unavailable, the workflow reports the missing coverage and pauses before drafting the literature review.

<details>
<summary>Install with the Codex command line</summary>

```sh
codex plugin marketplace add JGKarlin/plugins-and-workflows --ref main
codex plugin add survey-designer@jgkarlin-workflows
codex plugin add research-proposal-modeling@jgkarlin-workflows
codex plugin add itasia-style-guidelines@jgkarlin-workflows
```

For an existing marketplace, run `codex plugin marketplace upgrade jgkarlin-workflows`. Verify the installed plugins with `codex plugin list --marketplace jgkarlin-workflows`.

</details>

## Use the workflows in ChatGPT on the web

<a id="use-the-tools-in-regular-chatgpt-no-marketplace-required"></a>

These are ways to use the workflows without installing their plugins. For installation, use one of the two options above.

### Survey Designer

Attach or paste the [standalone instruction file](students/survey-designer/Survey-Designer-ChatGPT.txt) in a new chat and ask ChatGPT to follow it. Continue in that chat so your decisions carry forward.

Survey Designer connects research objectives and hypotheses to measures, questions, response options, sampling limitations and interpretation. Review the instrument before selecting an export format. Supported workflows include Word, PDF, Google Forms scripts, Qualtrics, XLSForm, LimeSurvey and CSV codebooks. Test the actual instrument before collecting data.

[Full instructions and examples](docs/survey-designer.md) · [Standalone student edition](students/survey-designer/README.md) · [Survey Designer ZIP 1.0.1](https://github.com/JGKarlin/plugins-and-workflows/releases/download/survey-designer-v1.0.1/Survey-Designer-1.0.1.zip)

### Research Proposal Modeling

- **Regular ChatGPT:** Start a new private chat and attach the [workflow instructions](workflows/research-proposal-modeling/Research-Proposal-Modeling-ChatGPT.txt) and the [ITASIA Style Guidelines PDF](plugins/research-proposal-modeling/skills/model-research-proposal/references/ITASIA%20Style%20Guidelines.pdf). The instructions include the Proposal Section Reference. Ask ChatGPT to follow the workflow and start by giving the name to use on the proposal.
- **Installable plugin:** Use the [desktop marketplace](workflows/research-proposal-modeling/README.md#install-the-marketplace-plugin) or download the [1.1.0 plugin ZIP](workflows/research-proposal-modeling/Research-Proposal-Modeling-1.1.0.zip) if your account supports plugin ZIP upload. No ChatGPT Project is required.
- **Research and saving:** Section 2 runs every approved term through web search, Consensus, and SciSpace before drafting. Connect the research apps separately. Connect Google Drive for automatic appends, or choose manual saving.

[Full instructions and setup](workflows/research-proposal-modeling/README.md)

### ITASIA Style Guidelines

Open the [ITASIA Style Guidelines ChatGPT Project](https://chatgpt.com/g/g-p-6b1b92a3b65c8191a3e1ee1919bd294e-itasia-style-guidelines/project), sign in to ChatGPT, and join the Project if prompted. Start a chat in the Project. The guidelines are built in. There’s nothing to install. The Project replaces the old ITASIA Style Guidelines Custom GPT.

Ask the Project to check a citation or bibliography entry against Chicago style (17th edition), or check your thesis formatting against the March 23, 2026 ITASIA guidelines. The Project also covers romanization, research ethics, copyright, and permitted AI use.

Other Project members can see its chats and files. For private work, attach the [standalone instruction file](workflows/itasia-style-guidelines/ITASIA-Style-Guidelines-ChatGPT.txt) to a new chat outside the Project.

[Full instructions and reference digest](plugins/itasia-style-guidelines/README.md) · [Release downloads](https://github.com/JGKarlin/plugins-and-workflows/releases/tag/itasia-style-guidelines-v1.0.0)

## Research integrity and limitations

These workflows support research-design modeling, not automated submission-ready scholarship. Verify citations, evidence, methodological decisions and ethics requirements independently. Follow institutional AI-use rules. Survey validation scripts check structure, not methodological validity; proposal modeling does not guarantee source access or scholarly accuracy. None of the plugins automatically installs external services.

## Repository structure

```text
.agents/plugins/marketplace.json          ChatGPT desktop and Codex marketplace
.claude-plugin/marketplace.json           Claude marketplace
plugins/survey-designer/                  Survey Designer plugin
plugins/research-proposal-modeling/       Research Proposal Modeling plugin
plugins/itasia-style-guidelines/          ITASIA Style Guidelines plugin
students/survey-designer/                 Standalone Survey Designer guide
workflows/research-proposal-modeling/     Standalone proposal guide
workflows/itasia-style-guidelines/         Standalone style guide
docs/                                    Detailed documentation and test reports
tests/                                   Package and script tests
```

[Releases](https://github.com/JGKarlin/plugins-and-workflows/releases) · [Issues](https://github.com/JGKarlin/plugins-and-workflows/issues)
