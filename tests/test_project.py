import json,unittest,sys,subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'tools'))
from project import validate
class PlanTests(unittest.TestCase):
    def setUp(self):
        self.plan=json.loads((root/'projects/welcome/story.json').read_text())
    def test_example(self):
        self.assertAlmostEqual(validate(self.plan),5.2)
    def test_missing_motion(self):
        self.plan['shots'][0]['actors'][0]['motion']='bad'
        with self.assertRaises(ValueError):validate(self.plan)
    def test_bad_sound(self):
        self.plan['shots'][0]['effects']=[[99,'magic']]
        with self.assertRaises(ValueError):validate(self.plan)
    def test_invalid_project_path(self):
        result=subprocess.run([str(root/'studio'),'new','../outside'],capture_output=True)
        self.assertNotEqual(result.returncode,0)
    def test_kind(self):
        self.plan['shots'][0]['set']='an'
        with self.assertRaises(ValueError):validate(self.plan)
if __name__=='__main__':unittest.main()
