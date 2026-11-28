import json
from pathlib import Path
import tempfile
import unittest
from wikidata_validation_claim_audit.audit import audit, claims, evidence, main, prose
from wikidata_validation_claim_audit.phrases import YES, NO, GENERIC


class AuditTests(unittest.TestCase):
    def test_phrases(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        self.assertEqual(claims(prose('```\nvalidate wikidata\n```')), (False, False))

    def test_routes(self):
        routes = ['import idutils\nidutils.is_wikidata(x)', 'import idutils as iu\niu.is_wikidata(x)', 'from idutils import is_wikidata as check\ncheck(x)']
        for name in GENERIC:
            routes.extend(['obj.' + name + '(x)', 'from other import ' + name + ' as check\ncheck(x)'])
        for source in routes:
            with self.subTest(source=source):
                self.assertTrue(evidence(source))

    def test_non_evidence(self):
        cases = ['import idutils', 'is_wikidata(x)', 'obj.is_wikidata(x)', 'validate_wikidata(x)', 'import idutils\nidutils.normalize_pid(x, "wikidata")', 'import idutils\nidutils.to_url(x, "wikidata")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'import idutils\nidutils.qid_regexp.match(x)', 'import wikidata\nwikidata.client(x)', 'import entityshape\nentityshape.validate(x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.ean.validate(x)', 'import re\nre.match("Q", x)', 'x.isdigit()', 'x.startswith("Q")', 'len(x)', '"validate wikidata"', 'from idutils import is_wikidata\nis_wikidata = x\nis_wikidata(x)', 'import idutils\nwith x as idutils: pass\nidutils.is_wikidata(x)', 'def validate_wikidata(x): pass\nobj.validate_wikidata(x)', 'broken (']
        cases += ['import idutils\nidutils.is_' + n + '(x)' for n in ('handle doi ror ark urn orcid isni istc cstr openalex viaf gnd hal swh rrid pmid pmcid arxiv ean email url').split()]
        for source in cases:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))

    def test_findings(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate wikidata')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_a.py').write_text('import idutils\nidutils.is_wikidata(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'a.py').write_text('import idutils\nidutils.is_wikidata(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('no wikidata validation')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            self.assertFalse(audit(root, ['a.py'])['findings'])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(main(['audit', d, '--json']), 0)
            self.assertEqual(main(['audit', d, '--fail-on', 'medium']), 0)
            self.assertEqual(main(['audit', d + '/missing']), 1)

    def test_self_audit(self):
        root = Path(__file__).resolve().parents[1]
        self.assertFalse(audit(root)['findings'])
        text = prose((root / 'README.md').read_text())
        self.assertEqual(claims(text), (False, False))
        for value in ('wikidata-validation-claim-audit', 'documented-wikidata-validation-claim-false', 'documented-no-wikidata-validation-claim-false', 'the phrase', 'a tool that'):
            self.assertNotIn(value, text)
