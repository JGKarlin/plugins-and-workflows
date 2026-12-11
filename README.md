# Academic Plugins and Workflows

**Jason G. Karlin · Academic research design and writing in the humanities and social sciences**

Three complementary academic tools support research design, evidence verification, questionnaire development, and thesis writing. Use Research Proposal Modeling to establish a research design, Survey Designer to develop an instrument, and ITASIA Style Guidelines to check thesis formatting and academic conventions. Each tool can also be used independently.

## Choose an academic tool

| Tool | Purpose | Plugin and standalone instructions |
| --- | --- | --- |
| **Survey Designer** | Design, review and export academic questionnaires | Public ChatGPT listing pending · [Package](plugins/survey-designer/) · [Guide](docs/survey-designer.md) · [ChatGPT edition](students/survey-designer/README.md) |
| **Research Proposal Modeling** | Develop Master's and doctoral research proposals, verify scholarship and plan chapters | Public ChatGPT listing pending · [Package](plugins/research-proposal-modeling/) · [Guide and ChatGPT edition](workflows/research-proposal-modeling/README.md) |
| **ITASIA Style Guidelines** | Check thesis formatting, Chicago citations, foreign-language conventions, research ethics and AI-use requirements | [Existing personal ChatGPT plugin](https://chatgpt.com/plugins/plugin_54816cb7250081918d068168aa98d4d7) (version 0.112.0; separate from this package) · [Package and guide](plugins/itasia-style-guidelines/README.md) · [Standalone digest](plugins/itasia-style-guidelines/references/ITASIA-Style-Guidelines.md) |

**Web publication status (December 11, 2026):** The GitHub catalog contains all three packages, but this does not publish them to ChatGPT's public directory. New public registration through OpenAI Platform is blocked by the publisher account's developer identity verification. No verified public listing URL is available yet for Survey Designer or Research Proposal Modeling. The existing style plugin was converted from a CustomGPT and is accessible to its owner; public installation by others has not been verified. See the [publication audit](docs/publication-audit.md).

## Install plugins from the same marketplace

<a id="install-both-plugins-from-the-same-marketplace"></a>

This graphical installation method applies to clients that expose **Add plugin marketplace**. It is not a public ChatGPT web publication procedure. In the personal ChatGPT web account checked on December 11, 2026, Add offered **Create plugin**, **Upload plugin archive**, and **Add custom MCP server**, with no GitHub marketplace import control.

Open **Customize → Plugins**, select **Add** in the upper-right corner, then **Add plugin marketplace**. Enter the values shown in this illustrated example of the dialog:

<img src="docs/images/add-plugin-marketplace.svg" alt="Completed Add plugin marketplace dialog: Source JGKarlin/plugins-and-workflows; Git ref main; Sparse paths empty; select Add marketplace" width="540">

*Illustration based on the supplied ChatGPT screenshot, with the repository settings filled in.*

| Field | Enter |
| --- | --- |
| Source | `JGKarlin/plugins-and-workflows` |
| Git ref | `main` |
| Sparse paths | Leave empty |

Select **Add marketplace**. In the marketplace named **Jason Karlin's Plugins and Workflows**, install **Survey Designer**, **Research Proposal Modeling**, and/or **ITASIA Style Guidelines**. Enable the desired plugin and start a new chat. If the marketplace is already registered, refresh it to discover newly added plugins.

For Research Proposal Modeling, also install **SciSpace** and **Consensus** separately from the Plugins directory. These are academic research services, not components bundled with this marketplace.

### Install SciSpace and Consensus

Open Customize and choose Plugins.

<a href="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-menu.svg"><img src="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-menu.svg" alt="Customize sidebar: Plugins circled in red" width="540"></a>

Find both plugins in Education or search for them by name.

<a href="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-directory.svg"><img src="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-directory.svg" alt="SciSpace and Consensus circled in the Education plugin directory" width="540"></a>

Open each listing, select **Install plugin**, and complete connection prompts. Research Proposal Modeling uses both services together with web search to locate and cross-check scholarship for the literature review and bibliography. Account limits and source access vary; verify original scholarship independently.

### Alternative: Codex command line

```sh
codex plugin marketplace add JGKarlin/plugins-and-workflows
codex plugin add survey-designer@jgkarlin-workflows
codex plugin add research-proposal-modeling@jgkarlin-workflows
codex plugin add itasia-style-guidelines@jgkarlin-workflows
```

For an existing marketplace, use `codex plugin marketplace upgrade jgkarlin-workflows` first. These commands configure the client marketplace; they do not register public ChatGPT listings. Live web installation of these repository packages has not been verified.

Workspace administrators can instead use **Admin → Plugins → Add → Import marketplace**, with source `https://github.com/JGKarlin/plugins-and-workflows`, an empty Path, and branch `main`. Review import results and use **Marketplaces → Sync now** for updates. This requires workspace-admin access. Public directory publication uses the [OpenAI submission portal](https://platform.openai.com/plugins), developer identity verification, package checks, review, and publication. See [official import instructions](https://learn.chatgpt.com/docs/enterprise/plugin-management) and [public submission instructions](https://developers.openai.com/plugins/deploy/submission).

## Use the tools in regular ChatGPT (no marketplace required)

Download the corresponding guide or reference digest from the comparison table, attach it in a new chat, and ask ChatGPT to follow it. You can also paste the complete guide into the conversation. Keep working in the same conversation. Users of an instructor-configured shared Project should follow that Project's directions; never upload confidential or identifying participant information.

### Survey Designer

> Follow the attached Survey Designer guide. Help me design an academic survey about [topic]. Begin with the most important research-design question.

Survey Designer connects research objectives and hypotheses to measures, questions, response options, sampling limitations and interpretation. Review the instrument before selecting an export format. Supported workflows include Word, PDF, Google Forms scripts, Qualtrics, XLSForm, LimeSurvey and CSV codebooks. Test the actual instrument before collecting data.

[Full instructions and examples](docs/survey-designer.md) · [Standalone student edition](students/survey-designer/README.md) · [Survey Designer ZIP 1.0.1](https://github.com/JGKarlin/plugins-and-workflows/releases/download/survey-designer-v1.0.1/Survey-Designer-1.0.1.zip)

### Research Proposal Modeling

> Follow the Research Proposal Modeling workflow. I am preparing a [Master's thesis/doctoral dissertation] about [topic]. Help me clarify and approve my research focus before drafting.

Approve the focus, title and search terms before drafting. The workflow develops the introduction, literature review, research questions, hypotheses or working propositions, methodology, significance, ethics, limitations and bibliography one section at a time. Explicitly approve each section before continuing. After the ninth section, develop an annotated chapter outline. Install and connect SciSpace and Consensus using the instructions above.

[Full instructions](workflows/research-proposal-modeling/README.md) · [Standalone instruction file](workflows/research-proposal-modeling/Research-Proposal-Modeling-ChatGPT.txt) · [Release downloads](https://github.com/JGKarlin/plugins-and-workflows/releases/tag/research-proposal-modeling-v1.0.0)

### ITASIA Style Guidelines

> Answer my question using the ITASIA Style Guidelines for Thesis Writing. Check this citation or formatting example against the applicable rule.

Consult the March 23, 2026 ITASIA guidelines for Master's and doctoral thesis formatting, Chicago 17th-edition documentation, romanization, research ethics, copyright and permitted AI assistance. The plugin includes a source-derived reference digest with page references and a link to the official PDF. It does not require SciSpace or Consensus.

[Full instructions and reference digest](plugins/itasia-style-guidelines/README.md) · [Standalone ChatGPT edition](workflows/itasia-style-guidelines/ITASIA-Style-Guidelines-ChatGPT.txt) · [Release downloads](https://github.com/JGKarlin/plugins-and-workflows/releases/tag/itasia-style-guidelines-v1.0.0)

## Research integrity and limitations

These workflows support research-design modeling, not automated submission-ready scholarship. Verify citations, evidence, methodological decisions and ethics requirements independently. Follow institutional AI-use rules. Survey validation scripts check structure, not methodological validity; proposal modeling does not guarantee source access or scholarly accuracy. None of the plugins automatically installs external services.

## Repository structure

```text
.agents/plugins/marketplace.json          Shared marketplace catalog
plugins/survey-designer/                  Survey Designer plugin
plugins/research-proposal-modeling/       Research Proposal Modeling plugin
plugins/itasia-style-guidelines/          ITASIA Style Guidelines plugin
students/survey-designer/                 Standalone Survey Designer guide
workflows/research-proposal-modeling/     Standalone proposal guide
docs/                                    Detailed documentation and test reports
tests/                                   Package and script tests
```

[Releases](https://github.com/JGKarlin/plugins-and-workflows/releases) · [Issues](https://github.com/JGKarlin/plugins-and-workflows/issues)
