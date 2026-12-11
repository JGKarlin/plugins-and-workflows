# Research Proposal Modeling

A guided workflow for Master's thesis and doctoral dissertation **research-design modeling** in the humanities and social sciences. Designed by Jason G. Karlin.

The workflow takes a researcher from a tentative topic through a defensible research focus, searchable title, verified academic literature, research questions, hypotheses or interpretive propositions, methodology, significance, ethics, limitations, bibliography, and an annotated thesis chapter plan.

- **Open the ChatGPT Project.** Sign in, join if prompted, and start a chat. The workflow is built in. [Open Research Proposal Modeling](https://chatgpt.com/g/g-p-6b14fb7645c481918ea6598757893e86-research-proposal-modeling/project)
- **Install the marketplace plugin.** The **Research Proposal Modeling** plugin contains the `model-research-proposal` skill. Install it once and select the skill when you want to start a proposal. [Installation steps](#install-the-marketplace-plugin)

Project members can see its chats and files. For private work, use the [standalone workflow in a regular chat](#use-in-regular-chatgpt).

## Use in regular ChatGPT

Open a new ChatGPT chat and send the [direct GitHub workflow link](https://raw.githubusercontent.com/JGKarlin/plugins-and-workflows/main/workflows/research-proposal-modeling/Research-Proposal-Modeling-ChatGPT.txt) with this prompt:

> Read the file at this link and follow the Research Proposal Modeling workflow. I'm preparing a [Master's thesis or doctoral dissertation] about [topic]. Help me define the research focus before drafting.

If ChatGPT cannot open the link, attach the [standalone instruction file](Research-Proposal-Modeling-ChatGPT.txt) or paste its full contents and ask ChatGPT to follow it.

### Connect SciSpace and Consensus in ChatGPT

Sign in to ChatGPT. A free account is sufficient to begin, subject to account-specific plugin access and usage limits.

1. In the sidebar, open **Customize**, then choose **Plugins**.

   <a href="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-menu.svg"><img src="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-menu.svg" alt="ChatGPT Customize sidebar with the Plugins icon circled in red" width="540"></a>

   *Open Customize in the sidebar and select Plugins.*

2. Search for **SciSpace** and **Consensus**, or locate both in the **Education** category.

   <a href="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-directory.svg"><img src="https://itasia.jgkarlin.chatgpt.site/assignment-guides/chatgpt-plugins-directory.svg" alt="SciSpace and Consensus circled in red in the Education section of the Plugins directory" width="540"></a>

   *Find SciSpace and Consensus in the Education section of the Plugins directory.*

3. Open each listing, select **Install plugin**, and complete any connection or authorization prompts.

The workflow uses web search together with SciSpace and Consensus to locate and cross-check scholarship, particularly before drafting the literature review and bibliography. Installing them does not guarantee access to full-text articles or eliminate the need for independent verification. If either is unavailable, tell ChatGPT and follow the guide's source-verification fallback.

The annotated screenshots above come from the ITASIA course website. Select either image to open the original. Interface labels may change.

## Install the marketplace plugin

Use `JGKarlin/plugins-and-workflows` as the marketplace source. In ChatGPT desktop or Codex, follow the [desktop marketplace instructions](../../README.md#install-plugins-from-the-same-marketplace) and install **Research Proposal Modeling**. Then select `model-research-proposal` in a new chat.

### Install in Claude

1. In Claude, open **Customize → Plugins**. Choose **Add → Add marketplace → Add from a repository**.
2. Enter `JGKarlin/plugins-and-workflows` and add the marketplace.
3. In **Discover**, select **Research Proposal Modeling**, then click **Add** to install it.
4. Start a new chat. Type `/` and choose **model-research-proposal**, then give your degree level and a short description of your topic.

See [Claude's marketplace instructions](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) for account and workspace requirements.

#### Install from the Claude Code command line

```sh
claude plugin marketplace add JGKarlin/plugins-and-workflows
claude plugin install research-proposal-modeling@jgkarlin-workflows
```

In a new Claude Code session, run `/research-proposal-modeling:model-research-proposal` with your degree level and topic.

## Work through the proposal

The workflow requests explicit approval of the scope, proposed title, search terms, and each of nine sections. It models one section at a time, retaining previous approvals; it appends a chapter outline after the ninth section.

Use web search alongside Consensus and SciSpace for the literature review and bibliography when those services are available in your chat. If a service is unavailable, follow the workflow's source-verification fallback. Check citations and evidence yourself. Editing and document export depend on the tools available in your chat.

## Research integrity

This public edition is intended for general academic research design. It adapts a research-proposal modeling sequence developed for graduate instruction; it is **not** a substitute for a graduate program's style guide, assignment rules, or ethics review. Users should not submit AI-generated thesis prose as their own work, disclose confidential research data, or treat AI-generated citations as verified. Final scholarship remains the researcher's responsibility.

The [plugin source](../../plugins/research-proposal-modeling/) contains the same workflow used by the standalone guide. Connect any third-party research services separately. The [Survey Designer](../../plugins/survey-designer/) is a complementary instrument-design plugin in this repository.
