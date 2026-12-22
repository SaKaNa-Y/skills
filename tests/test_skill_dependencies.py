"""Check the instructions an installed reader can reach through Markdown."""

from pathlib import Path
import re
import shutil
import tempfile
import unittest

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'skills'


def linked_passages(entry, target):
    """Find prose and list items that link to this method, including anchored links."""
    for block in MarkdownIt().parse(entry.read_text(encoding='utf-8')):
        for token in block.children or []:
            if token.type == 'link_open' and token.attrGet('href').split('#')[0] == target:
                yield ' '.join(block.content.split())
                break


class SkillDependencies(unittest.TestCase):
    def test_each_entry_identifies_its_skill(self):
        entries = sorted(SKILLS.glob('*/SKILL.md'))
        self.assertTrue(entries)
        for entry in entries:
            with self.subTest(skill=entry.parent.name):
                header = entry.read_text(encoding='utf-8').split('---\n', 2)[1]
                self.assertEqual(re.findall(r'^name: (.*)$', header, re.M), [entry.parent.name])

    def test_comparison_and_writing_have_different_requirements(self):
        entry = SKILLS / 'implement-change/SKILL.md'
        comparison, = linked_passages(entry, '../write-pr/references/comparison-evidence.md')
        self.assertIn('when available', comparison)
        self.assertIn('same input', comparison)
        writing, = linked_passages(entry, '../write-pr/references/pr-writing.md')
        self.assertIn('PR title or description', writing)
        self.assertIn('pending', writing)
        reviews = list(linked_passages(entry, '../review-change/SKILL.md'))
        self.assertEqual(len(reviews), 2)
        initial, follow_up = reviews
        self.assertIn('Standards and Spec', initial)
        self.assertIn('#5-review-a-revision', follow_up)
        for step in reviews:
            self.assertIn('when available', step)
            self.assertIn('inline', step)

    def test_english_support_in_standalone_copies(self):
        with tempfile.TemporaryDirectory() as tmp:
            writing = Path(tmp) / 'write-pr'
            shutil.copytree(SKILLS / 'write-pr', writing, symlinks=True)
            method = 'references/pr-writing.md'
            self.assertTrue(list(linked_passages(writing / 'SKILL.md', method)))
            instructions = ' '.join((writing / method).read_text(encoding='utf-8').split())
            self.assertIn('simple-english/SKILL.md', instructions)
            self.assertIn('Leave the existing English text intact', instructions)
            browse = Path(tmp) / 'browse-records'
            shutil.copytree(SKILLS / 'browse-records', browse, symlinks=True)
            self.assertIn('`simple-english` is optional',
                          (browse / 'SKILL.md').read_text(encoding='utf-8'))

    def test_joint_work_has_a_condition_and_a_missing_method_outcome(self):
        entry = SKILLS / 'explore-new-capabilities/SKILL.md'
        usage, = linked_passages(entry, '../just-use-it/SKILL.md')
        self.assertIn('also selects', usage)
        self.assertIn('usage audit pending', usage)
        audit = SKILLS / 'just-use-it'
        packets = 'references/finding-packets.md'
        self.assertTrue(list(linked_passages(audit / 'SKILL.md', packets)))
        reporting, = linked_passages(audit / packets, '../../yak-shaving-triage/references/issue-capture.md')
        self.assertIn('co-active', reporting)
        self.assertIn('findings section pending', reporting)

    def test_install_sets_include_the_indirect_investigation_method(self):
        guide = (ROOT / 'docs/guide.md').read_text(encoding='utf-8')
        assessment = SKILLS / 'assess-findings/SKILL.md'
        self.assertTrue(list(linked_passages(assessment, '../investigate-with-evidence/SKILL.md')))
        for source in ('just-use-it', 'explore-new-capabilities'):
            with self.subTest(skill=source):
                entry = SKILLS / source / 'SKILL.md'
                self.assertTrue(list(linked_passages(entry, '../assess-findings/SKILL.md')))
                self.assertIn('--skill ' + source + ' assess-findings investigate-with-evidence', guide)
