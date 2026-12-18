"""Keep the published Research Proposal Modeling ZIP in sync with its source."""
import json
from pathlib import Path
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugins/research-proposal-modeling'
WORKFLOW = ROOT / 'workflows/research-proposal-modeling'


class ResearchProposalReleaseTests(unittest.TestCase):
    def test_both_starters_follow_name_first_onboarding(self):
        manifest = json.loads((PLUGIN / 'plugin.json').read_text())
        prompts = manifest['extensions']['com.openai']['interface']['defaultPrompt']
        self.assertEqual(prompts, [
            'Start the Research Proposal Modeling workflow. Ask me for my name first.'
        ])
        skill_prompt = (PLUGIN / 'skills/model-research-proposal/agents/openai.yaml').read_text()
        self.assertIn('Ask me for my name first.', skill_prompt)
        self.assertNotIn('define my research focus', skill_prompt)

    def test_current_download_matches_marketplace_plugin(self):
        version = json.loads((PLUGIN / 'plugin.json').read_text())['version']
        claude = json.loads((PLUGIN / '.claude-plugin/plugin.json').read_text())
        self.assertEqual(claude['version'], version)
        archive = f'Research-Proposal-Modeling-{version}.zip'
        for guide in [ROOT / 'README.md', WORKFLOW / 'README.md']:
            self.assertIn(archive, guide.read_text())
        source = {p.relative_to(PLUGIN).as_posix(): p for p in
                  [PLUGIN / 'plugin.json', *PLUGIN.glob('assets/**/*'),
                   *PLUGIN.glob('skills/**/*')] if p.is_file()}
        with ZipFile(WORKFLOW / archive) as package:
            self.assertIsNone(package.testzip())
            files = [item.filename for item in package.infolist() if not item.is_dir()]
            self.assertCountEqual(files, source.keys())
            for name, path in source.items():
                self.assertEqual(package.read(name), path.read_bytes(), name)

    def test_standalone_copies_include_the_current_search_workflow(self):
        name = 'Research-Proposal-Modeling-ChatGPT.txt'
        standalone = (WORKFLOW / name).read_text()
        self.assertEqual(standalone, (PLUGIN / 'references' / name).read_text())
        version = json.loads((PLUGIN / 'plugin.json').read_text())['version']
        self.assertIn(f'Version: {version}\n', standalone)
        skill = (PLUGIN / 'skills/model-research-proposal/SKILL.md').read_text()
        marker = '### Section 2 search and bibliography\n'
        section = skill.split(marker, 1)[1].split('\nSection 9 checks', 1)[0].strip()
        self.assertIn(section, standalone)
