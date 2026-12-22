"""Read direct declarations in isolation and exercise their use with fictional sources."""
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'skills'
REPOSITORY = 'https://github.com/SaKaNa-Y/skills'
DECLARATION = 'references/dependencies.json'


def unique_keys(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError('duplicate declaration field')
    return fields


def local_text(skill, file):
    path = skill / file
    if path.resolve() != path or not path.is_relative_to(skill):
        raise ValueError('expected a file in this skill')
    return path.read_text(encoding='utf-8')


def read_copy(skill):
    # Only the simple metadata layout shipped here. No discovery or YAML dependency.
    entry = local_text(skill, 'SKILL.md')
    header = entry.split('---\n', 2)[1]
    metadata = re.findall(r'^metadata:\n((?:  .+\n)*)', header, re.M)
    pointers = re.findall(r'^  dependencies: (.+)$', ''.join(metadata), re.M)
    if not pointers:
        return entry, None
    if len(metadata) != 1 or pointers != [DECLARATION]:
        raise ValueError('unexpected dependency pointer')
    return entry, json.loads(local_text(skill, DECLARATION), object_pairs_hook=unique_keys)


def match(rule, sources):
    """Example consumer. Each source supplies {path: skill name} or None for denied access."""
    wanted = rule.get('provider')
    candidates = set()
    incomplete = False
    for repo, files in sources.items():
        if wanted and wanted['repository'] != repo:
            continue
        if files is None:
            incomplete = True
            continue
        for path, name in files.items():
            if name == rule['name'] and (not wanted or wanted['path'] == path):
                candidates.add((repo, path))
    if incomplete:
        return 'unverified', candidates
    if not candidates:
        return 'missing', candidates
    if wanted:
        return 'confirmed', candidates
    return 'possible' if len(candidates) == 1 else 'ambiguous', candidates


class SkillDependencies(unittest.TestCase):
    def check_rule(self, skill, rule):
        name = rule['name']
        self.assertEqual(set(rule) - {'provider', 'when'}, {'name', 'required', 'unavailable', 'evidence'})
        self.assertRegex(name, r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
        self.assertNotEqual(name, skill.name)
        self.assertIsInstance(rule['required'], bool)
        self.assertTrue(rule['unavailable'].strip())
        if 'when' in rule:
            self.assertTrue(rule['when'].strip())
        if name == 'simple-english':
            self.assertNotIn('provider', rule)
        else:
            self.assertEqual(rule['provider'], {'repository': REPOSITORY, 'path': 'skills/' + name})
            self.assertTrue((SKILLS / name / 'SKILL.md').is_file())
        evidence = rule['evidence']
        self.assertEqual(set(evidence), {'file', 'quote'})
        self.assertRegex(evidence['file'], r'^(SKILL|references/[a-z0-9-]+)\.md$')
        passage = ' '.join(local_text(skill, evidence['file']).split())
        self.assertTrue(evidence['quote'].strip())
        self.assertEqual(passage.count(evidence['quote']), 1, evidence)

    def test_each_skill_carries_its_own_instructions(self):
        entries = sorted(SKILLS.glob('*/SKILL.md'))
        self.assertTrue(entries)
        for entry in entries:
            skill = entry.parent
            with self.subTest(skill=skill.name):
                text, data = read_copy(skill)
                self.assertIsNotNone(data)
                self.assertEqual(re.findall(r'^name: (.*)$', text.split('---\n', 2)[1], re.M), [skill.name])
                self.assertEqual(set(data), {'schemaVersion', 'dependencies'})
                self.assertIs(type(data['schemaVersion']), int)
                self.assertEqual(data['schemaVersion'], 1)
                self.assertIsInstance(data['dependencies'], list)
                seen = set()
                for rule in data['dependencies']:
                    key = rule['name'], rule.get('when')
                    with self.subTest(target=key[0], when=key[1]):
                        self.check_rule(skill, rule)
                        self.assertNotIn(key, seen)
                        seen.add(key)

    def rules(self, skill, name):
        rules = read_copy(SKILLS / skill)[1]['dependencies']
        return [rule for rule in rules if rule['name'] == name]

    def test_optional_review_and_comparison_but_required_drafting(self):
        reviews = self.rules('implement-change', 'review-change')
        self.assertEqual(len(reviews), 2)
        for rule in reviews:
            self.assertFalse(rule['required'])
            self.assertIn('inline', rule['unavailable'])
        writing = self.rules('implement-change', 'write-pr')
        self.assertCountEqual([rule['required'] for rule in writing], [False, True])
        comparison, draft = sorted(writing, key=lambda rule: rule['required'])
        self.assertIn('Comparing behavior', comparison['when'])
        self.assertIn('same input', comparison['unavailable'])
        self.assertIn('PR title or description', draft['when'])
        self.assertIn('pending', draft['unavailable'])

    def test_english_drafting_and_ordinary_prose(self):
        for entry in SKILLS.glob('*/SKILL.md'):
            skill = entry.parent.name
            with self.subTest(skill=skill):
                rules = self.rules(skill, 'simple-english')
                if 'simple-english' in entry.read_text(encoding='utf-8'):
                    self.assertTrue(rules)
                for rule in rules:
                    self.assertEqual(rule['required'], skill == 'write-pr')
        draft, = self.rules('write-pr', 'simple-english')
        self.assertEqual(draft['evidence']['file'], 'references/pr-writing.md')
        self.assertIn('unchanged', draft['unavailable'])
        browse, = self.rules('browse-records', 'simple-english')
        self.assertIn('continue normally', browse['unavailable'])
        other, = self.rules('implement-change', 'simple-english')
        self.assertIn('outside PR', other['when'])

    def test_selected_companions_supply_required_methods_only_for_joint_work(self):
        for caller, companion in (('explore-new-capabilities', 'just-use-it'),
                                  ('just-use-it', 'yak-shaving-triage')):
            rule, = self.rules(caller, companion)
            self.assertTrue(rule['required'])
            self.assertIn('also', rule['when'])
            self.assertIn('pending', rule['unavailable'])

    def test_install_sets_include_indirect_methods(self):
        guide = (ROOT / 'docs/guide.md').read_text(encoding='utf-8')
        for source in ('just-use-it', 'explore-new-capabilities', 'yak-shaving-triage'):
            self.assertTrue(self.rules(source, 'assess-findings'))
            self.assertFalse(self.rules(source, 'investigate-with-evidence'))
        for source in ('assess-findings', 'challenge-the-claim', 'expand-the-frame',
                       'review-change', 'implement-change', 'setup-sakana-skills'):
            self.assertTrue(any(r['required'] for r in self.rules(source, 'investigate-with-evidence')), source)
        access, = self.rules('investigate-with-evidence', 'assess-findings')
        self.assertTrue(access['required'])
        self.assertIn('Records', access['when'])
        for source in ('just-use-it', 'explore-new-capabilities'):
            self.assertIn('--skill ' + source + ' assess-findings investigate-with-evidence', guide)
        self.assertFalse(self.rules('expand-the-frame', 'domain-modeling'))
        self.assertFalse(self.rules('evolve-skills', 'grilling'))

    def test_installed_copy_and_legacy_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp).resolve() / 'write-pr'
            shutil.copytree(SKILLS / 'write-pr', copy, symlinks=True)
            body, data = read_copy(copy)
            self.assertIn('PR writing instructions', body)
            rule, = [rule for rule in data['dependencies'] if rule['name'] == 'simple-english']
            self.assertTrue(rule['required'])
            self.check_rule(copy, rule)
            (copy / DECLARATION).write_text('{"schemaVersion": 1, "dependencies": []}', encoding='utf-8')
            self.assertEqual(read_copy(copy)[1]['dependencies'], [])
            legacy = '---\nname: print-calendar\n---\nUse page-layout for printing.\n'
            (copy / 'SKILL.md').write_text(legacy, encoding='utf-8')
            self.assertEqual(read_copy(copy), (legacy, None))

    def test_provider_evidence_and_incomplete_search(self):
        draft, = [r for r in self.rules('implement-change', 'write-pr') if r['required']]
        other = 'https://example.org/publishing'
        sources = {other: {'skills/write-pr': 'write-pr'}, REPOSITORY: {'other': 'write-pr'}}
        self.assertEqual(match(draft, sources), ('missing', set()))
        sources[REPOSITORY]['skills/write-pr'] = 'write-pr'
        self.assertEqual(match(draft, sources), ('confirmed', {(REPOSITORY, 'skills/write-pr')}))
        english, = self.rules('write-pr', 'simple-english')
        self.assertEqual(match(english, {}), ('missing', set()))
        first = {other: {'style': 'simple-english'}}
        self.assertEqual(match(english, first), ('possible', {(other, 'style')}))
        second = 'https://example.org/editing'
        self.assertEqual(match(english, {**first, second: None}), ('unverified', {(other, 'style')}))
        both = {**first, second: {'plain': 'simple-english'}}
        self.assertEqual(match(english, both), ('ambiguous', {(other, 'style'), (second, 'plain')}))
        self.assertTrue(english['required'])
