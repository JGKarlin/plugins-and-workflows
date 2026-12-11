# Academic Plugins and Workflows

**Jason G. Karlin · Research design in the humanities and social sciences**

Two complementary academic workflows help researchers make informed design decisions, verify evidence, and develop research instruments and proposals. Use either independently or use Research Proposal Modeling to establish the research design before developing a questionnaire with Survey Designer.

## Choose a workflow

| | Survey Designer | Research Proposal Modeling |
| --- | --- | --- |
| Purpose | Design, review and export an academic questionnaire | Develop a Master's thesis or doctoral dissertation proposal |
| Process | Research objectives, measurement, question design, review, pilot planning and export | Scope, title, scholarly search, nine reviewed sections and chapter outline |
| Installable plugin | [Survey Designer](plugins/survey-designer/) | [Research Proposal Modeling](plugins/research-proposal-modeling/) |
| Regular ChatGPT | [Download guide](https://github.com/JGKarlin/plugins-and-workflows/releases/download/survey-designer-chatgpt-v1.0.0/Survey-Designer-ChatGPT.txt) | [Download guide](https://raw.githubusercontent.com/JGKarlin/plugins-and-workflows/main/workflows/research-proposal-modeling/Research-Proposal-Modeling-ChatGPT.txt) |
| Detailed instructions | [Survey Designer guide](docs/survey-designer.md) | [Research Proposal Modeling guide](workflows/research-proposal-modeling/README.md) |

## Install both plugins from the same marketplace

Use this method if your ChatGPT or Codex client supports adding GitHub plugin marketplaces.

Open **Customize → Plugins**, select **Add** in the upper-right corner, then **Add plugin marketplace**. Enter the values shown in this illustrated example of the dialog:

![Completed Add plugin marketplace dialog: Source JGKarlin/plugins-and-workflows; Git ref main; Sparse paths empty; select Add marketplace](docs/images/add-plugin-marketplace.svg)

*Illustration based on the supplied ChatGPT screenshot, with the repository settings filled in.*

| Field | Enter |
| --- | --- |
| Source | `JGKarlin/plugins-and-workflows` |
| Git ref | `main` |
| Sparse paths | Leave empty |

Select **Add marketplace**. In the marketplace named **Jason Karlin's Plugins and Workflows**, install **Survey Designer** and/or **Research Proposal Modeling**. Enable the desired plugin and start a new chat. If the marketplace is already registered, refresh it to discover the second plugin.

For Research Proposal Modeling, also install **SciSpace** and **Consensus** separately from the Plugins directory. These are academic research services, not components bundled with this marketplace.

### Install SciSpace and Consensus

Open Customize and choose Plugins.

[![Customize sidebar: Plugins circled in red](https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-menu.svg)](https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-menu.svg)

Find both plugins in Education or search for them by name.

[![SciSpace and Consensus circled in the Education plugin directory](https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-directory.svg)](https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-directory.svg)

Open each listing, select **Install plugin**, and complete connection prompts. Research Proposal Modeling uses both services together with web search to locate and cross-check scholarship for the literature review and bibliography. Account limits and source access vary; verify original scholarship independently.

### Alternative: Codex command line

```sh
codex plugin marketplace add JGKarlin/plugins-and-workflows
codex plugin add survey-designer@jgkarlin-workflows
codex plugin add research-proposal-modeling@jgkarlin-workflows
```

For an existing marketplace, use `codex plugin marketplace upgrade jgkarlin-workflows` first. Marketplace availability depends on the client. The second plugin has been packaged following the existing repository convention but has not been tested in a live installation.

## Use either workflow in regular ChatGPT (no marketplace required)

Download the corresponding plain-text guide from the comparison table, attach it in a new chat, and ask ChatGPT to follow it. You can also paste the complete guide into the conversation. Keep working in the same conversation. Users of an instructor-configured shared Project should follow that Project's directions; never upload confidential or identifying participant information.

### Survey Designer

> Follow the attached Survey Designer guide. Help me design an academic survey about [topic]. Begin with the most important research-design question.

Survey Designer connects research objectives and hypotheses to measures, questions, response options, sampling limitations and interpretation. Review the instrument before selecting an export format. Supported workflows include Word, PDF, Google Forms scripts, Qualtrics, XLSForm, LimeSurvey and CSV codebooks. Test the actual instrument before collecting data.

[Full instructions and examples](docs/survey-designer.md) · [Standalone student edition](students/survey-designer/README.md) · [Survey Designer ZIP 1.0.1](https://github.com/JGKarlin/plugins-and-workflows/releases/download/survey-designer-v1.0.1/Survey-Designer-1.0.1.zip)

### Research Proposal Modeling

> Follow the Research Proposal Modeling workflow. I am preparing a [Master's thesis/doctoral dissertation] about [topic]. Help me clarify and approve my research focus before drafting.

Approve the focus, title and search terms before drafting. The workflow develops the introduction, literature review, research questions, hypotheses or working propositions, methodology, significance, ethics, limitations and bibliography one section at a time. Explicitly approve each section before continuing. After the ninth section, develop an annotated chapter outline. Install and connect SciSpace and Consensus using the instructions above.

[Full instructions](workflows/research-proposal-modeling/README.md) · [Standalone instruction file](workflows/research-proposal-modeling/Research-Proposal-Modeling-ChatGPT.txt)

## Research integrity and limitations

These workflows support research-design modeling, not automated submission-ready scholarship. Verify citations, evidence, methodological decisions and ethics requirements independently. Follow institutional AI-use rules. Survey validation scripts check structure, not methodological validity; proposal modeling does not guarantee source access or scholarly accuracy. Neither plugin automatically installs external services.

## Repository structure

```text
.agents/plugins/marketplace.json          Shared marketplace catalog
plugins/survey-designer/                  Survey Designer plugin
plugins/research-proposal-modeling/       Research Proposal Modeling plugin
students/survey-designer/                 Standalone Survey Designer guide
workflows/research-proposal-modeling/     Standalone proposal guide
docs/                                    Detailed documentation and test reports
tests/                                   Package and script tests
```

[Releases](https://github.com/JGKarlin/plugins-and-workflows/releases) · [Issues](https://github.com/JGKarlin/plugins-and-workflows/issues)
