# Research Proposal Modeling

A guided workflow by Jason G. Karlin for modeling a master's thesis or doctoral dissertation proposal in the humanities and social sciences. Version **1.1.3** covers nine approved sections and an annotated chapter outline. No ChatGPT Project is required. For the installation methods documented here, use the ChatGPT desktop app. Regular ChatGPT on the web can run the files without installing the plugin.

## Use in regular ChatGPT

1. Download the [workflow instructions](Research-Proposal-Modeling-ChatGPT.txt) and the [ITASIA Style Guidelines PDF](../../plugins/research-proposal-modeling/skills/model-research-proposal/references/ITASIA%20Style%20Guidelines.pdf). The instruction file already includes the full Proposal Section Reference; you do not need to attach it separately.
2. Start a new, private ChatGPT conversation and attach both files. If ChatGPT cannot read the instruction file, paste its full text into the chat instead. Keep working in that same chat.
3. Send: “Read the attached Research Proposal Modeling workflow and ITASIA Style Guidelines, then follow the workflow. My name is [name].”
4. Answer the onboarding questions, approve the research focus and search terms, then review and approve one section at a time. The outline is a separate final approval.

### Connect the research and saving tools

- **Research:** Enable web search and connect [Consensus](https://chatgpt.com/plugins/plugin_asdk_app_6943e6f4a928819195962de16fb9ffe4) and [SciSpace](https://chatgpt.com/plugins/plugin_asdk_app_69439d715a7c8191aed9e2f6649e105f) separately. Actual app availability and limits depend on the account, model, and workspace. Check that both can return results in the chat; a listing or icon is not enough.
- **Section 2:** Each approved term is searched separately in all three channels. Five terms means at least 15 traceable searches. The workflow also requires relevant local-language searches, backward and forward citation checks, and source verification. Paid citation-graph features are not required; the workflow uses original reference lists and accessible citing-work indexes. Only documented, completed searches count toward approval. Built-in Python may reconcile and count search results; the reply shows a single coverage line rather than raw search or code output. It reports missing searches and stops before drafting if a requirement is unmet. Section 9 consolidates verified references.
- **Saving:** [Connect Google Drive](#set-up-google-drive-for-automatic-saving) for automatic appends, or choose manual saving.

### Set up Google Drive for automatic saving

Google Drive is optional and connects separately from Research Proposal Modeling. You can connect it in ChatGPT on the web or in the desktop app where you’ll run the workflow, if it’s available to your account. No Google Drive desktop sync app, separate Google Docs plugin, or ChatGPT Project is needed.

1. **Find the app.** Open the [Google Drive plugin listing](https://chatgpt.com/plugins/plugin_connector_1p_ab21a553bfbc81919ea8fd1858e3ffa7), or search for **Google Drive** in ChatGPT’s Plugins directory. Select **Install** if offered, then **Connect** when prompted. If it’s already connected, check the account in **Settings → Apps**.
2. **Authorize the right Google account.** Sign in to the account where you want the proposal saved. Review the requested permissions and complete Google’s authorization. The workflow needs permission to **create and edit Google Docs**, not just find or read Drive files. If ChatGPT asks to confirm a write, check the destination before approving it.
3. **Verify write access before drafting (optional).** In a separate test chat using the same ChatGPT workspace and Google account, ask: “Use Google Drive to create a private Google Doc titled ‘Proposal Drive test’ with the text ‘Test line 1.’ Give me its link.” Then ask it to append “Test line 2” to that same document without replacing the first line. Open the link in Google Docs and check that both lines appear once, in order. Being able to search Drive doesn’t prove that writes work.
4. **Use one document for the proposal.** In the proposal chat, choose automatic Google Docs saving when prompted. After you approve Section 1, open the returned Google Docs link and check the text and formatting. Later approved sections and the chapter outline should append to that same document, not create new ones. Automatic ITASIA formatting also depends on the available Google Docs actions.

**If Drive is missing, read-only, or blocked:** Check that the correct Google account is connected and that your ChatGPT workspace allows Docs write actions. A school or employer may also block the required Google permissions. See [OpenAI’s Google Drive setup and troubleshooting guide](https://help.openai.com/en/articles/10929079-google-drive-app-and-setup-in-chatgpt). If an append reports an error or its outcome is unclear, open the document and check before retrying to avoid duplicates.

**Manual fallback:** Choose manual saving and paste each approved section and the outline into the same Word or Google Docs document. Ask for a copy box if you want plain text. Manual saving does not change the research or section-approval requirements.

## Install the marketplace plugin

In the ChatGPT desktop app, add or refresh `JGKarlin/plugins-and-workflows` on `main` using the [marketplace instructions](../../README.md#install-plugins-from-the-same-marketplace). Install **Research Proposal Modeling**. In a new Work chat, use **@** to select it and give the name to use on the proposal. The plugin contains the `model-research-proposal` skill. In Codex, select the skill from the skill picker. The academic apps and Drive are still separate; installing the workflow does not add or authorize them.

## Import the plugin ZIP where supported

Download [Research Proposal Modeling 1.1.3 ZIP](Research-Proposal-Modeling-1.1.3.zip). It contains the skill, Proposal Section Reference, and the ITASIA Style Guidelines PDF. In the **ChatGPT desktop app**, open **Plugins**. If your account or workspace offers a **plugin ZIP upload** option there, upload the ZIP without unzipping it. Do not look for this installation option in the web Plugins menu. Save the imported plugin, then enable or select it in a new chat. Upload access depends on your account or workspace permissions; see [OpenAI’s plugin controls](https://learn.chatgpt.com/docs/enterprise/apps-and-connectors#choose-what-members-can-do-with-plugins). If no upload entry is available, use the desktop marketplace or the two-file regular-chat route above. Attaching the ZIP to an ordinary conversation does not install a plugin.

### Install in Claude

The existing Claude marketplace entry is still available. In Claude, open **Customize → Plugins**, add the marketplace from `JGKarlin/plugins-and-workflows`, then install **Research Proposal Modeling** and select **model-research-proposal**. The complete workflow described here is designed for ChatGPT; do not assume ChatGPT's Consensus, SciSpace, or Google Drive actions are available in Claude. See [Claude’s marketplace instructions](https://support.claude.com/en/articles/13837440-use-plugins-in-claude).

## Research integrity

Use the model to plan and critique research, not as submission-ready scholarship. Read and cite original sources, verify claims, don't upload confidential material, and follow your institution’s rules on AI use, ethics, style, and submission. The bundled ITASIA PDF is the University of Tokyo ITASIA *Style Guidelines for Thesis Writing*, dated March 23, 2026. See the [official PDF](https://drive.google.com/file/d/1zs16_JU3gaM5t5PTEn1kMKRGWJd0m6ku/view) and follow any later revisions published by the program.

[Plugin source](../../plugins/research-proposal-modeling/) · [Proposal Section Reference](../../plugins/research-proposal-modeling/skills/model-research-proposal/references/Proposal%20Section%20Reference.md)
