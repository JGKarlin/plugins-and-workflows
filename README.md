# Academic Plugins and Workflows

**Jason G. Karlin · Academic research design and writing in the humanities and social sciences**

Three complementary academic tools support research design, evidence verification, questionnaire development, and thesis writing. Use Research Proposal Modeling to establish a research design, Survey Designer to develop an instrument, and ITASIA Style Guidelines to check thesis formatting and academic conventions. Each tool can also be used independently.

## Choose an academic tool

| Tool | Use it to | Guide and installation | Use in ChatGPT on the web |
| --- | --- | --- | --- |
| <img src="docs/images/survey-designer.svg" width="24" height="24" alt=""> **Survey Designer** | Design, review, and export an academic questionnaire | [Survey Designer guide](docs/survey-designer.md) | [Survey Designer instruction file](students/survey-designer/Survey-Designer-ChatGPT.txt) |
| <img src="plugins/research-proposal-modeling/assets/icon.svg" width="24" height="24" alt=""> **Research Proposal Modeling** | Develop a graduate research proposal, verify scholarship, and outline chapters | [Workflow guide](workflows/research-proposal-modeling/README.md) · [Install the marketplace plugin](workflows/research-proposal-modeling/README.md#install-the-marketplace-plugin) | [Open the Research Proposal Modeling ChatGPT Project](https://chatgpt.com/g/g-p-6b14fb7645c481918ea6598757893e86-research-proposal-modeling/project) |
| <img src="plugins/itasia-style-guidelines/assets/icon.svg" width="24" height="24" alt=""> **ITASIA Style Guidelines** | Check thesis formatting, Chicago citations, romanization, research ethics, and AI use | [ITASIA Style Guidelines guide](plugins/itasia-style-guidelines/README.md) | [Open the ITASIA Style Guidelines ChatGPT Project](https://chatgpt.com/g/g-p-6b1b92a3b65c8191a3e1ee1919bd294e-itasia-style-guidelines/project) |

Both ChatGPT Projects have their workflows built in. Sign in, join if prompted, and start a chat. There’s nothing to install to get started.

[Install the plugins in the desktop app](#install-plugins-from-the-same-marketplace) · [Start using a plugin](#start-using-a-plugin) · [Use the workflows in a browser](#use-the-workflows-in-chatgpt-on-the-web)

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

These instructions use the desktop app’s GitHub marketplace. ChatGPT on the web can show plugins imported by a workspace admin. For workspace deployment, import `https://github.com/JGKarlin/plugins-and-workflows` with **Path** empty and **Branch, tag, or commit** set to `main`. See the [OpenAI workspace import instructions](https://learn.chatgpt.com/docs/enterprise/plugin-management#configure-a-marketplace-sync).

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

Open [SciSpace](https://chatgpt.com/plugins/plugin_asdk_app_69439d715a7c8191aed9e2f6649e105f) and [Consensus](https://chatgpt.com/plugins/plugin_asdk_app_6943e6f4a928819195962de16fb9ffe4). Select **Install plugin** on each listing and complete its connection prompts. The workflow uses both services alongside web search to find and cross-check scholarship for the literature review and bibliography. If one is unavailable, tell ChatGPT and follow the guide’s source verification steps.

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

### Survey Designer

Attach or paste the [standalone instruction file](students/survey-designer/Survey-Designer-ChatGPT.txt) in a new chat and ask ChatGPT to follow it. Continue in that chat so your decisions carry forward.

Survey Designer connects research objectives and hypotheses to measures, questions, response options, sampling limitations and interpretation. Review the instrument before selecting an export format. Supported workflows include Word, PDF, Google Forms scripts, Qualtrics, XLSForm, LimeSurvey and CSV codebooks. Test the actual instrument before collecting data.

[Full instructions and examples](docs/survey-designer.md) · [Standalone student edition](students/survey-designer/README.md) · [Survey Designer ZIP 1.0.1](https://github.com/JGKarlin/plugins-and-workflows/releases/download/survey-designer-v1.0.1/Survey-Designer-1.0.1.zip)

### Research Proposal Modeling

- **Open the ChatGPT Project.** Sign in, join if prompted, and start your own chat. The workflow is built in, so there’s nothing to install. [Open Research Proposal Modeling](https://chatgpt.com/g/g-p-6b14fb7645c481918ea6598757893e86-research-proposal-modeling/project)
- **Install the marketplace plugin.** Add `JGKarlin/plugins-and-workflows` in ChatGPT desktop, Codex, or Claude on the web and install **Research Proposal Modeling**. The plugin contains the `model-research-proposal` skill. Select it in a new chat to start. [Installation steps](workflows/research-proposal-modeling/README.md#install-the-marketplace-plugin)

1. Say whether you’re preparing a Master’s thesis or a doctoral dissertation, and paste a short topic description or abstract.
2. Review and approve the research focus first, then approve the proposed title and 3–5 academic search terms before drafting begins.
3. Review and approve one section at a time. The workflow covers nine sections, from the introduction and literature review through the bibliography, and adds an annotated chapter outline at the end.

Connect SciSpace and Consensus separately when available to help verify sources for the literature review and bibliography. Follow the [connection steps above](#connect-scispace-and-consensus-for-research-proposal-modeling).

The shared ChatGPT Project includes ITASIA 201 course materials and assignment directions. Other Project members can see its chats and files. For private work, send the [direct GitHub workflow link](https://raw.githubusercontent.com/JGKarlin/plugins-and-workflows/main/workflows/research-proposal-modeling/Research-Proposal-Modeling-ChatGPT.txt) in a new regular ChatGPT chat and ask ChatGPT to read and follow it. If the link cannot be opened, attach or paste the [standalone instruction file](workflows/research-proposal-modeling/Research-Proposal-Modeling-ChatGPT.txt).

[Full instructions](workflows/research-proposal-modeling/README.md) · [Install in Claude](workflows/research-proposal-modeling/README.md#install-in-claude) · [Release downloads](https://github.com/JGKarlin/plugins-and-workflows/releases/tag/research-proposal-modeling-v1.0.0)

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
