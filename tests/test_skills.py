from pathlib import Path
import unittest
root=Path(__file__).resolve().parents[1]
class Skills(unittest.TestCase):
    def test_discovery(self):
        skills=list((root/'.agents/skills').glob('*/SKILL.md'))
        self.assertGreaterEqual(len(skills),8)
        for path in skills:
            prefix,meta,body=path.read_text().split('---',2)
            name=path.parent.name
            self.assertFalse(prefix.strip())
            self.assertIn('name: '+name,meta)
            self.assertIn('description: ',meta)
            self.assertIn(name,(root/'AGENTS.md').read_text())
            self.assertNotIn('TODO',body)
            self.assertIn('$'+name,(path.parent/'agents/openai.yaml').read_text())
            self.assertTrue((root/'skills'/name/'SKILL.md').samefile(path))
if __name__=='__main__':unittest.main()
