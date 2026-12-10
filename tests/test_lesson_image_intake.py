import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec=importlib.util.spec_from_file_location('attach',Path(__file__).parents[1]/'tools/attach_lesson_images.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)

class AttachmentTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
        self.ref='sha256:'+'a'*64;self.hash='b'*64;self.source=self.root/'data';self.source.mkdir()
        self.key={'entry':'I1','manifest':self.ref};self.occ={'artifact_id':'artifact:sha256:'+self.hash,'path':'menu#BITD:1'}
        self.card={'entry':'I1','source_context':{'key':self.key},'software':[{'version':'preserved'}],'curation_status':'approved','source_documents':[{'text':'preserved'}],'assets':[{'kind':'icon'}],'occurrences':[]}
        self.write(self.source/'i1.json',self.card);self.write(self.source/'index.json',{'entries':[{'entry':'I1','icon':{'kind':'icon'}}]})
        self.catalog=[{**self.card,'occurrences':[self.occ]}]
        self.asset={'entry_source_id':'I1','kind':'screenshot','source_ref':self.key,'source_path':'menu#BITD:1','original':{'sha256':self.hash},'derivatives':[]}
        self.coverage={'manifest':self.ref,'entries':[{'entry':'I1','status':'selected'}]}
    def write(self,p,data):p.write_text(json.dumps(data))
    def run_attach(self,assets=None):
        self.write(self.root/'catalog.json',self.catalog);self.write(self.root/'published.json',{'assets':[self.asset] if assets is None else assets});self.write(self.root/'coverage.json',self.coverage)
        return module.attach(self.source,self.root/'catalog.json',self.root/'published.json',self.root/'coverage.json',self.root/'out',lambda a:{'kind':a['kind'],'original':a['original']})
    def test_icon_and_decisions_preserved_while_screenshot_added(self):
        self.assertEqual(self.run_attach(),1);d=json.loads((self.root/'out/i1.json').read_text())
        for key in ['software','curation_status','source_documents','source_context']:self.assertEqual(d[key],self.card[key])
        self.assertEqual([a['kind'] for a in d['assets']],['icon','screenshot'])
        self.assertEqual(json.loads((self.root/'out/index.json').read_text())['entries'][0]['icon'],{'kind':'icon'})
    def test_dropped_image_blocks_projection(self):
        with self.assertRaisesRegex(ValueError,'coverage mismatch'):self.run_attach([])
        self.assertFalse((self.root/'out').exists())
    def test_unverified_catalog_occurrence_rejected(self):
        self.catalog[0]['occurrences']=[]
        with self.assertRaisesRegex(ValueError,'verified by Catalog'):self.run_attach()
    def test_wrong_manifest_rejected(self):
        self.asset['source_ref']={'entry':'I1','manifest':'wrong'}
        with self.assertRaisesRegex(ValueError,'reference mismatch'):self.run_attach()
    def test_existing_screenshot_not_replaced(self):
        self.card['assets'].append({'kind':'screenshot'});self.write(self.source/'i1.json',self.card)
        with self.assertRaisesRegex(ValueError,'existing screenshot'):self.run_attach()

class FinalGateTests(unittest.TestCase):
    def setUp(self):
        spec=importlib.util.spec_from_file_location('intake_gate',Path(__file__).parents[1]/'tools/intake.py');self.i=importlib.util.module_from_spec(spec);spec.loader.exec_module(self.i)
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
        self.groups=[{'manifest':'m1','entries':[{'entry':'I1','status':'selected'}]}]
    def card(self,kinds,manifest='m1'):
        (self.root/'disc--i1.json').write_text(json.dumps({'source_manifest':manifest,'assets':[{'kind':k} for k in kinds]}))
    def test_icon_cannot_satisfy_screenshot_after_combine(self):
        self.card(['icon'])
        with self.assertRaises(self.i.IntakeError):self.i.check_screenshot_coverage(self.root,self.groups,'disc')
    def test_other_manifest_cannot_satisfy_screenshot(self):
        self.card(['screenshot'],'other')
        with self.assertRaises(self.i.IntakeError):self.i.check_screenshot_coverage(self.root,self.groups,'disc')
    def test_correct_screenshot_survives(self):
        self.card(['icon','screenshot']);self.i.check_screenshot_coverage(self.root,self.groups,'disc')
    def test_unresolved_is_explicit_not_a_fake_screenshot(self):
        self.groups[0]['entries'][0]['status']='unresolved';self.i.check_screenshot_coverage(self.root,self.groups,'disc')
