import copy
import io
import json
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch
import workbench as w

class Sources(unittest.TestCase):
    def setUp(self):self.data=w.load()
    def test_count(self):self.assertEqual(len(self.data['items']),3)
    def test_wrong_sha(self):
        self.data['items'][0]['commit']='main'
        with self.assertRaises(w.ReviewError):w.validate(self.data)
    def test_url(self):
        self.data['items'][0]['url']='https://elsewhere.invalid'
        with self.assertRaises(w.ReviewError):w.validate(self.data)
    def test_readme(self):
        self.data['items'][0]['readme']='../README.md'
        with self.assertRaises(w.ReviewError):w.validate(self.data)
    def test_duplicate(self):
        self.data['items'][1]=self.data['items'][0]
        with self.assertRaises(w.ReviewError):w.validate(self.data)
    def test_unverified(self):
        self.data['items'][0]['verification']='executed'
        with self.assertRaises(w.ReviewError):w.validate(self.data)
    def test_release(self):
        self.data['items'][0]['release']['prerelease']=True
        with self.assertRaises(w.ReviewError):w.validate(self.data)
    def test_motion_missing_release(self):self.assertIsNone(self.data['items'][1]['release'])
    def test_catalog_pins(self):
        doc=(w.ROOT/'docs/CATALOG.md').read_text(encoding='utf8')
        for r in self.data['items']:self.assertIn(r['commit'],doc)
class Plans(unittest.TestCase):
    def test_full(self):self.assertEqual(len(w.plan(w.load(),'full-review')['components']),3)
    def test_motion(self):self.assertEqual([x['id'] for x in w.plan(w.load(),'motion-review')['components']],['motion','studio'])
    def test_all_gates(self):self.assertEqual([r['id'] for r in w.plan(w.load(),'full-review')['gates']],list(w.GATES))
    def test_no_exec(self):
        with patch('socket.socket',side_effect=AssertionError),patch('subprocess.Popen',side_effect=AssertionError),redirect_stdout(io.StringIO()) as out:
            self.assertEqual(w.main(['plan','--profile','full-review']),0)
            self.assertEqual(json.loads(out.getvalue())['mode'],'review-only')
class Receipt(unittest.TestCase):
    def setUp(self):self.r=w.receipt_template('full-review')
    def complete(self):
        for k in ('target_revision','platform','browser_version','viewport','theme'):self.r[k]='synthetic-test-field'
        for x in self.r['gates']:x.update(status='observed',note='synthetic-test-note',evidence=['not-a-real-artifact'])
    def test_empty(self):self.assertEqual(w.check(self.r)['state'],'incomplete-or-failed')
    def test_complete_is_structure_only(self):
        self.complete();x=w.check(self.r);self.assertEqual(x['state'],'receipt-fields-complete');self.assertIn('not verified',x['warning'])
    def test_missing_field(self):
        self.complete();self.r['viewport']=' '
        self.assertIn('viewport',w.check(self.r)['missing_fields'])
    def test_missing_gate(self):
        self.complete();self.r['gates'].pop();self.assertIn('release',w.check(self.r)['blocked_gates'])
    def test_duplicate(self):
        self.r['gates'].append(copy.deepcopy(self.r['gates'][0]))
        with self.assertRaises(w.ReviewError):w.check(self.r)
    def test_failed_gate(self):
        self.complete();self.r['gates'][0]['status']='fail';self.assertIn('baseline',w.check(self.r)['blocked_gates'])
    def test_empty_evidence(self):
        self.complete();self.r['gates'][0]['evidence']=[];self.assertIn('baseline',w.check(self.r)['blocked_gates'])
    def test_empty_note(self):
        self.complete();self.r['gates'][0]['note']='';self.assertIn('baseline',w.check(self.r)['blocked_gates'])
if __name__=='__main__':unittest.main()
