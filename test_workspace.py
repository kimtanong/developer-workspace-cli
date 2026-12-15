import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from workspace import inspect

class WorkspaceTests(unittest.TestCase):
    def test_readiness(self):
        with TemporaryDirectory() as t:
            root=Path(t); (root/'README.md').touch()
            self.assertTrue(inspect(root,['README.md'],[])['ready'])
            self.assertFalse(inspect(root,['LICENSE'],[])['ready'])
    def test_escape(self):
        with TemporaryDirectory() as t:
            with self.assertRaises(ValueError): inspect(Path(t),['../secret'],[])
    def test_no_execution(self):
        with TemporaryDirectory() as t:
            self.assertFalse(inspect(Path(t),[],['unlikely-no-such-tool-xyz'])['ready'])
