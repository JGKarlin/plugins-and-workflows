# Research Proposal Modeling

A guided plugin by Jason G. Karlin for modeling a master’s thesis or doctoral dissertation proposal in the humanities and social sciences. Version **1.1.4** covers nine proposal sections and an annotated chapter outline.

<a id="install-the-marketplace-plugin"></a>

## Install from the marketplace (recommended)

In the **ChatGPT desktop app**, follow the [shared marketplace setup](../../README.md#install-plugins-from-the-same-marketplace), then install and enable **Research Proposal Modeling**. If you’ve already added the marketplace, refresh it in the desktop Plugins manager.

<a id="import-the-plugin-zip-where-supported"></a>

## Install from the ZIP download

Download the [Research Proposal Modeling plugin ZIP](Research-Proposal-Modeling-1.1.4.zip). In the **ChatGPT desktop app**, open **Plugins** and choose ZIP upload if your account or workspace offers it. Upload the ZIP without extracting it, save the imported plugin, and enable it. If ZIP upload isn’t available, use the marketplace instead.

Both installation methods use the **ChatGPT desktop app**, not ChatGPT on the web.

## Start using the plugin

Open a new **Work** chat in the desktop app, type `@`, and select the installed **Research Proposal Modeling** workflow. Give the name to use on the proposal, answer the onboarding questions, and approve the focus and search terms. Review and approve one section at a time, then review the chapter outline separately.

### Connect the research and saving tools

- **Research:** Enable web search and connect [Consensus](https://chatgpt.com/plugins/plugin_asdk_app_6943e6f4a928819195962de16fb9ffe4) and [SciSpace](https://chatgpt.com/plugins/plugin_asdk_app_69439d715a7c8191aed9e2f6649e105f) separately. Actual app availability and limits depend on the account, model, and workspace. Check that both can return results in the chat; a listing or icon is not enough.
- **Section 2:** Each approved term is searched separately in all three channels. Five terms means at least 15 traceable searches. The workflow also requires relevant local-language searches, backward and forward citation checks, and source verification. Paid citation-graph features are not required; the workflow uses original reference lists and accessible citing-work indexes. Only documented, completed searches count toward approval. Built-in Python may reconcile and count search results; the reply shows a single coverage line rather than raw search or code output. It reports missing searches and stops before drafting if a requirement is unmet. Section 2 saves a separate verified reference list. Section 9 reopens that list and adds verified sources used in later sections, without rerunning the literature search.
- **Saving:** [Connect Google Drive](#set-up-google-drive-for-automatic-saving) for automatic appends, or choose manual saving. With Drive, the plugin also saves and verifies a private working reference list separate from the proposal. Without Drive, save that list separately when prompted and keep it available for Section 9.

### Set up Google Drive for automatic saving

Google Drive is optional and connects separately from Research Proposal Modeling. Connect it in the ChatGPT desktop app if it’s available to your account. No Google Drive desktop sync app, separate Google Docs plugin, or ChatGPT Project is needed.

1. **Find the app.** Open the [Google Drive plugin listing](https://chatgpt.com/plugins/plugin_connector_1p_ab21a553bfbc81919ea8fd1858e3ffa7), or search for **Google Drive** in ChatGPT’s Plugins directory. Select **Install** if offered, then **Connect** when prompted. If it’s already connected, check the account in **Settings → Apps**.
2. **Authorize the right Google account.** Sign in to the account where you want the proposal saved. Review the requested permissions and complete Google’s authorization. The workflow needs permission to **create and edit Google Docs**, not just find or read Drive files. If ChatGPT asks to confirm a write, check the destination before approving it.
3. **Verify write access before drafting (optional).** In a separate test chat using the same ChatGPT workspace and Google account, ask: “Use Google Drive to create a private Google Doc titled ‘Proposal Drive test’ with the text ‘Test line 1.’ Give me its link.” Then ask it to append “Test line 2” to that same document without replacing the first line. Open the link in Google Docs and check that both lines appear once, in order. Being able to search Drive doesn’t prove that writes work.
4. **Use one submission document for the proposal.** In the proposal chat, choose automatic Google Docs saving when prompted. After you approve Section 1, open the returned Google Docs link and check the text and formatting. Later approved sections and the chapter outline should append to that same document, not create new ones. Automatic ITASIA formatting also depends on the available Google Docs actions.

**If Drive is missing, read-only, or blocked:** Check that the correct Google account is connected and that your ChatGPT workspace allows Docs write actions. A school or employer may also block the required Google permissions. See [OpenAI’s Google Drive setup and troubleshooting guide](https://help.openai.com/en/articles/10929079-google-drive-app-and-setup-in-chatgpt). If an append reports an error or its outcome is unclear, open the document and check before retrying to avoid duplicates.

**Manual fallback:** Choose manual saving and paste each approved section and the outline into the same Word or Google Docs document. Ask for a copy box if you want plain text. Manual saving does not change the research or section-approval requirements.

## Research integrity

Use the model to plan and critique research, not as submission-ready scholarship. Read and cite original sources, verify claims, don't upload confidential material, and follow your institution’s rules on AI use, ethics, style, and submission. The bundled ITASIA PDF is the University of Tokyo ITASIA *Style Guidelines for Thesis Writing*, dated March 23, 2026. Follow any later revisions published by the program.
