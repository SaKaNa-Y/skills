"""Check the invocation policy in both entry points shipped with each skill."""

from pathlib import Path
import re
import unittest


SKILLS = Path(__file__).resolve().parents[1] / 'skills'


class SkillEntrypoints(unittest.TestCase):
    def test_explicit_selection_matches_client_policy(self):
        for entry in SKILLS.glob('*/SKILL.md'):
            with self.subTest(skill=entry.parent.name):
                header = entry.read_text(encoding='utf-8').split('---\n', 2)[1]
                client = (entry.parent / 'agents/openai.yaml').read_text(encoding='utf-8')
                implicit = re.findall(r'^  allow_implicit_invocation: (.+)$', client, re.M)
                self.assertIn(implicit, (['true'], ['false']))
                disabled = re.findall(r'^disable-model-invocation: (.+)$', header, re.M)
                self.assertEqual(disabled, ['true'] if implicit == ['false'] else [])
