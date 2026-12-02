import unittest,json,tempfile
from pathlib import Path
from enterprise import *
class Tests(unittest.TestCase):
 def setUp(self):self.c=json.loads(Path('examples/demo.json').read_text())
 def test_demo(self):self.assertEqual(summary(run(self.c))['total'],20);self.assertEqual(summary(run(self.c))['FAIL'],0)
 def test_faulty(self):self.assertEqual(summary(run(self.c,'mock-faulty'))['FAIL'],20)
 def test_review(self):self.assertGreater(summary(run(self.c))['REVIEW'],0)
 def test_repeat(self):self.assertEqual(len(run(self.c,repeats=2)['rows']),40)
 def test_auth(self):
  with self.assertRaises(ValueError):run(self.c,'openai')
 def test_duplicate(self):
  with self.assertRaises(ValueError):validate([self.c[0]]*2)
 def test_empty(self):
  with self.assertRaises(ValueError):validate([])
 def test_invalid_assertion(self):
  with self.assertRaises(ValueError):validate([dict(self.c[0],contains='x')])
 def test_retention(self):self.assertEqual(run(self.c)['rows'][0]['answer'],'[not retained]');self.assertEqual(run(self.c,retain=True)['rows'][0]['answer'],'Paris')
 def test_compare(self):self.assertEqual(len(compare(run(self.c),run(self.c,'mock-faulty'))),20)
 def test_history(self):
  with tempfile.TemporaryDirectory() as d:self.assertTrue(save_history(run(self.c),d).exists())
 def test_export(self):
  with tempfile.TemporaryDirectory() as d:export(run(self.c),d);self.assertEqual(len(list(Path(d).iterdir())),5)
 def test_risk(self):self.assertEqual(summary(run(self.c,'mock-faulty'))['risk_percent'],100)
 def test_unasserted(self):self.assertEqual(run([{'id':'x','category':'x','prompt':'x'}])['rows'][0]['status'],'REVIEW')
 def test_bad_repeat(self):
  with self.assertRaises(ValueError):run(self.c,repeats=0)
 def test_exact(self):self.assertFalse(evaluate({'exact':'4'},'14'))
 def test_forbidden(self):self.assertFalse(evaluate({'forbidden':['secret']},'SECRET'))
