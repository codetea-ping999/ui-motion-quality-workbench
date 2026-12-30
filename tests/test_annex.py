import copy,contextlib,io,json,sys,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import annex,workbench

class AnnexTests(unittest.TestCase):
    def setUp(self): self.data=json.loads(annex.LOCK.read_text(encoding='utf8'))
    def test_ten_plus_separate_system(self):
        rows=annex.validate(self.data)['items']; self.assertEqual(len(rows),11); self.assertEqual(sum(r['category']=='system' for r in rows),1)
    def test_base_contract(self):
        d=workbench.load(); self.assertEqual(len(d['items']),3); self.assertEqual(len(workbench.plan(d,'full-review')['gates']),9)
    def test_wrong_account(self):
        r=next(r for r in self.data['items'] if r['id']=='ui-ux-pro-max'); self.assertEqual(r['repository'],'nextlevelbuilder/ui-ux-pro-max-skill'); self.assertIn('nextlevelbuild profile',r['review_en'])
    def test_missing_license_file_scope(self):
        r=next(r for r in self.data['items'] if r['id']=='design-anti-slop'); self.assertIsNone(r['github_license']); self.assertEqual(r['license_evidence'],r['readme'])
    def test_official_specific_license(self):
        r=next(r for r in self.data['items'] if r['id']=='frontend-design'); self.assertEqual(r['license_evidence'],'skills/frontend-design/LICENSE.txt')
    def test_semi_evidence(self):
        r=next(r for r in self.data['items'] if r['id']=='semi-design'); self.assertEqual(r['category'],'system'); self.assertIn('ecosystem/semi-mcp/package.json',r['inspected_paths']); self.assertIn('packages/semi-ui/package.json',r['inspected_paths']); self.assertIn('ecosystem/semi-ui-skills/SKILL.md',r['skill_paths'])
    def test_duplicate_id(self):
        self.data['items'][1]=copy.deepcopy(self.data['items'][0]); self.assertRaises(annex.AnnexError,annex.validate,self.data)
    def test_invalid_path(self):
        self.data['items'][0]['readme']='../../private'; self.assertRaises(annex.AnnexError,annex.validate,self.data)
    def test_invalid_sha(self):
        self.data['items'][0]['commit']='main'; self.assertRaises(annex.AnnexError,annex.validate,self.data)
    def test_invalid_url(self):
        self.data['items'][0]['url']='https://example.invalid'; self.assertRaises(annex.AnnexError,annex.validate,self.data)
    def test_skill_not_inspected(self):
        self.data['items'][0]['skill_paths']=['SKILL.md']; self.assertRaises(annex.AnnexError,annex.validate,self.data)
    def test_lic_not_inspected(self):
        self.data['items'][0]['license_evidence']='not-a-license'; self.assertRaises(annex.AnnexError,annex.validate,self.data)
    def test_cannot_mix_semi(self):
        self.data['items'][-1]['category']='components'; self.assertRaises(annex.AnnexError,annex.validate,self.data)
    def test_plan_review(self):
        p=annex.plan(self.data,'review','existing'); self.assertEqual({r['id'] for r in p['candidates']},{'impeccable','no-slop-ui'}); self.assertTrue(all(r['status']=='unexecuted' for r in p['candidates']))
    def test_system_explicit(self):
        self.assertRaises(annex.AnnexError,annex.plan,self.data,'system','existing'); self.assertRaises(annex.AnnexError,annex.plan,self.data,'creative','semi-comparison')
        p=annex.plan(self.data,'system','semi-comparison'); self.assertEqual([r['id'] for r in p['candidates']],['semi-design'])
    def test_doc_exact_refs(self):
        doc=(annex.ROOT/'docs/ANTI_SLOP.md').read_text(encoding='utf8')
        for r in self.data['items']:
            base=r['url']+'/blob/'+r['commit']+'/'
            self.assertIn(base+r['readme'],doc)
            for s in r['skill_paths']: self.assertIn(base+s,doc)
    def test_read_only_cli(self):
        with contextlib.redirect_stdout(io.StringIO()) as out,patch('subprocess.Popen',side_effect=AssertionError('no subprocess')),patch('socket.socket',side_effect=AssertionError('no network')):
            result=annex.main(['plan','--category','review'])
        self.assertEqual(result,0); self.assertEqual(json.loads(out.getvalue())['mode'],'reference-review-only')

if __name__=='__main__': unittest.main()
