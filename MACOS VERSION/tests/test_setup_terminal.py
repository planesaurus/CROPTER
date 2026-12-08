"""Setup and terminal regression checks; package installs are mocked."""
import contextlib
import hashlib
import io
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
os.environ["MPLCONFIGDIR"]=str(ROOT/".mplconfig")
import setup_environment as setup
import main
import image_utils

class ExtraTests(unittest.TestCase):
    def test_only_missing_package_requested(self):
        folder=ROOT/"tests"/"setup_mock"
        folder.mkdir(exist_ok=True)
        def imports(name):
            if name=="numpy":
                error=ModuleNotFoundError("numpy missing"); error.name="numpy"; raise error
        with patch.object(setup,"ROOT",folder), patch.object(setup.importlib,"import_module",side_effect=imports), patch.object(setup.subprocess,"run") as run:
            setup.setup()
        self.assertEqual(run.call_args_list[-1].args[0],[sys.executable,"-m","pip","install","numpy"])
        self.assertEqual((folder/"python_path.txt").read_text().strip(),sys.executable)

    def test_verification_failure_does_not_mark_setup_complete(self):
        folder=ROOT/"tests"/"failed_setup_mock"
        folder.mkdir(exist_ok=True)
        with patch.object(setup,"ROOT",folder), patch.object(setup,"verify",side_effect=RuntimeError("broken Tk canvas")):
            with self.assertRaises(RuntimeError): setup.setup()
        self.assertFalse((folder/"python_path.txt").exists())

    def test_broken_library_does_not_trigger_package_install(self):
        with patch.object(setup.importlib,"import_module",side_effect=ImportError("broken binary")), patch.object(setup.subprocess,"run") as run:
            with self.assertRaises(ImportError): setup.setup()
        run.assert_not_called()

    def test_terminal_defaults_and_original_protection(self):
        folder=ROOT/"tests"/"generated"
        original=folder/"photo.PNG"
        digest=hashlib.sha256(original.read_bytes()).digest()
        answers=[str(original),"1","0","60","abc","40","2","999","-10","3","Caption","4","7",str(original),"7","","8"]
        with patch("builtins.input",side_effect=answers), patch.object(image_utils,"BASE_DIR",str(folder)), contextlib.redirect_stdout(io.StringIO()):
            main.terminal_main()
        self.assertEqual(hashlib.sha256(original.read_bytes()).digest(),digest)
        output=folder/"outputs"/"photo_updated.PNG"
        self.assertEqual(image_utils.load_image(str(output)).shape,(40,60,3))

if __name__=="__main__": unittest.main(verbosity=2)
