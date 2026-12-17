import copy,json,subprocess,sys,tempfile,unittest
from pathlib import Path
from core import audit
ROOT=Path(__file__).resolve().parent
EX=json.loads((ROOT/"example.json").read_text())
CASES=json.loads('[["target", {}, true], ["unchanged", {"after": [{"id": "intro", "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}, {"id": "body", "sha256": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"}]}, false], ["extra", {"after": [{"id": "intro", "sha256": "dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd"}, {"id": "body", "sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc"}]}, false], ["remove", {"after": [{"id": "body", "sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc"}]}, false], ["order", {"after": [{"id": "body", "sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc"}, {"id": "intro", "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}]}, false], ["added", {"after": [{"id": "intro", "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}, {"id": "body", "sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc"}, {"id": "outro", "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}]}, false]]')
INVALID=json.loads('[{"expected_changes": ["missing"]}, {"before": []}]')
FIELD='allowed'
class AuditTests(unittest.TestCase):
    def test_valid_cases(self):
        for name,patch,expected in CASES:
            with self.subTest(name=name):
                obj=copy.deepcopy(EX); obj.update(patch)
                self.assertEqual(audit(obj)[FIELD],expected)
    def test_invalid_cases(self):
        for patch in INVALID:
            with self.subTest(patch=patch):
                obj=copy.deepcopy(EX); obj.update(patch)
                with self.assertRaises((ValueError,KeyError,TypeError)):
                    audit(obj)
    def test_deterministic_no_mutation(self):
        obj=copy.deepcopy(EX); result=audit(obj)
        self.assertEqual(obj,EX);self.assertEqual(result,audit(obj))
    def test_cli(self):
        p=subprocess.run([sys.executable,str(ROOT/"tool.py"),str(ROOT/"example.json")],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(p.stdout),audit(EX))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"invalid.json";path.write_text("[]")
            p=subprocess.run([sys.executable,str(ROOT/"tool.py"),str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)

def _case_0(self):
    obj=copy.deepcopy(EX); obj.update(CASES[0][1]); self.assertEqual(audit(obj)[FIELD],CASES[0][2])
AuditTests.test_case_target = _case_0
def _case_1(self):
    obj=copy.deepcopy(EX); obj.update(CASES[1][1]); self.assertEqual(audit(obj)[FIELD],CASES[1][2])
AuditTests.test_case_unchanged = _case_1
def _case_2(self):
    obj=copy.deepcopy(EX); obj.update(CASES[2][1]); self.assertEqual(audit(obj)[FIELD],CASES[2][2])
AuditTests.test_case_extra = _case_2
def _case_3(self):
    obj=copy.deepcopy(EX); obj.update(CASES[3][1]); self.assertEqual(audit(obj)[FIELD],CASES[3][2])
AuditTests.test_case_remove = _case_3
def _case_4(self):
    obj=copy.deepcopy(EX); obj.update(CASES[4][1]); self.assertEqual(audit(obj)[FIELD],CASES[4][2])
AuditTests.test_case_order = _case_4
def _case_5(self):
    obj=copy.deepcopy(EX); obj.update(CASES[5][1]); self.assertEqual(audit(obj)[FIELD],CASES[5][2])
AuditTests.test_case_added = _case_5
